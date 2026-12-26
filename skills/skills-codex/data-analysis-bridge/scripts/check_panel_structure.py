#!/usr/bin/env python3
"""Streaming panel structure checker for empirical business datasets (stdlib only).

Checks key uniqueness, blank identifiers, singleton units, internal period gaps,
optional integer calendar continuity, minimum observations per unit, and panel
balance on CSV/TSV (plain or .gz) files without loading full rows into memory.

Default behavior fits unbalanced corporate/accounting/finance panels: duplicate
keys, blank unit/time identifiers, a header with no data rows, and --min-t
violations fail (exit 1). A zero-byte file, missing header, invalid arguments,
or read/write error results in exit 2. Unbalanced panels report balance and
fill rate without failing unless --require-balanced is specified.

Adapted from Antonio Mele's `panel-balance` (MIT License, commit dc58c6e).
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import os
import re
import sys
import zlib
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterator, Mapping, Sequence, TextIO


MAX_EXAMPLES = 12
MAX_CALENDAR_SPAN = 1_000_000
INT_RE = re.compile(r"^-?\d+$")
QUARTER_RE = re.compile(r"^(\d{4})[- ]?[Qq]([1-4])$")


@dataclass
class Finding:
    level: str
    code: str
    message: str
    count: int = 0
    examples: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Report:
    file: str
    unit_col: str
    time_col: str
    n_rows: int
    n_units: int
    n_times: int
    n_observed: int
    n_expected: int
    n_missing: int
    n_duplicates: int
    n_blank_unit: int
    n_blank_time: int
    balanced: bool
    require_balanced: bool
    fill_rate: float
    singleton_units: int
    singleton_unit_share: float
    singleton_obs_share: float
    incomplete_units: int
    incomplete_times: int
    units_with_internal_gaps: int
    internal_gap_cells: int
    time_step: int | None
    missing_calendar_periods: list[str]
    units_with_calendar_gaps: int
    min_t: int
    min_t_failed: int
    findings: list[Finding] = field(default_factory=list)
    missing_examples: list[str] = field(default_factory=list)
    duplicate_examples: list[str] = field(default_factory=list)
    internal_gap_examples: list[str] = field(default_factory=list)

    @property
    def n_fail(self) -> int:
        return sum(1 for f in self.findings if f.level == "FAIL")

    @property
    def n_warn(self) -> int:
        return sum(1 for f in self.findings if f.level == "WARN")

    @property
    def n_info(self) -> int:
        return sum(1 for f in self.findings if f.level == "INFO")

    @property
    def ok(self) -> bool:
        return self.n_fail == 0

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["n_fail"] = self.n_fail
        d["n_warn"] = self.n_warn
        d["n_info"] = self.n_info
        d["ok"] = self.ok
        return d


def _sort_key(value: str) -> tuple[int, Any, str]:
    s = value.strip()
    try:
        num = Decimal(s)
        if num.is_finite():
            return (0, num, s)
    except InvalidOperation:
        pass
    quarter = QUARTER_RE.match(s)
    if quarter:
        return (2, (int(quarter.group(1)), int(quarter.group(2))), s)
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m", "%Y%m%d"):
        try:
            return (3, datetime.strptime(s, fmt), s)
        except ValueError:
            continue
    return (4, s, s)


def _resolve_delimiter(path: Path, delimiter: str | None) -> str:
    if delimiter is not None:
        if len(delimiter) != 1:
            raise ValueError(f"--delimiter must be a single character, got {delimiter!r}")
        return delimiter
    suffixes = [s.lower() for s in path.suffixes]
    if ".tsv" in suffixes:
        return "\t"
    return ","


def _open_text(path: Path, encoding: str) -> TextIO:
    if path.suffix.lower() == ".gz":
        return gzip.open(path, mode="rt", encoding=encoding, newline="")
    return path.open(mode="r", encoding=encoding, newline="")


def _locate_column(header: Sequence[str], col: str, label: str) -> int:
    matches = [i for i, name in enumerate(header) if name == col]
    if not matches:
        raise KeyError(f"{label} column {col!r} not in header: {list(header)}")
    if len(matches) > 1:
        raise ValueError(f"{label} column {col!r} appears {len(matches)} times in header")
    return matches[0]


def _iter_missing_pairs(
    units: Sequence[str],
    times: Sequence[str],
    unit_times: Mapping[str, set[str]],
) -> Iterator[tuple[str, str]]:
    total_times = len(times)
    for u in units:
        present = unit_times[u]
        if len(present) == total_times:
            continue
        for t in times:
            if t not in present:
                yield (u, t)


def _write_missing_csv(
    source: Path,
    dest: Path,
    unit_col: str,
    time_col: str,
    pairs: Iterator[tuple[str, str]],
) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_dir():
        raise ValueError("--write-missing must name a file, not a directory")
    conflict = "--write-missing must not point to the input file"
    if dest.exists() and os.path.samefile(source, dest):
        raise ValueError(conflict)
    # Recheck the open file before truncation in case a link changed after the path check.
    with dest.open("a", newline="", encoding="utf-8") as fh:
        if os.path.samefile(source, fh.fileno()):
            raise ValueError(conflict)
        fh.seek(0)
        fh.truncate()
        writer = csv.writer(fh)
        writer.writerow([unit_col, time_col])
        for u, t in pairs:
            writer.writerow([u, t])


def check_panel(
    path: str | Path,
    unit_col: str,
    time_col: str,
    *,
    delimiter: str | None = None,
    encoding: str = "utf-8-sig",
    skip_after_header: int = 0,
    require_balanced: bool = False,
    min_t: int = 0,
    time_step: int | None = None,
    list_missing: int = 20,
    write_missing: str | Path | None = None,
) -> Report:
    if unit_col == time_col:
        raise ValueError("unit and time columns must be different")
    if skip_after_header < 0:
        raise ValueError("--skip-after-header must be >= 0")
    if min_t < 0:
        raise ValueError("--min-t must be >= 0")
    if list_missing < 0:
        raise ValueError("--list-missing must be >= 0")
    if time_step is not None and time_step <= 0:
        raise ValueError("--time-step must be a positive integer")

    file_path = Path(path)
    delim = _resolve_delimiter(file_path, delimiter)

    n_rows = 0
    n_blank_unit = 0
    n_blank_time = 0
    unit_times: dict[str, set[str]] = defaultdict(set)
    time_counts: Counter[str] = Counter()
    duplicate_counts: Counter[tuple[str, str]] = Counter()

    with _open_text(file_path, encoding) as fh:
        reader = csv.reader(fh, delimiter=delim, strict=True)
        header = next(reader, None)
        if header is None:
            raise ValueError("Input file has no header row")
        unit_idx = _locate_column(header, unit_col, "unit")
        time_idx = _locate_column(header, time_col, "time")

        for _ in range(skip_after_header):
            if next(reader, None) is None:
                break

        for row in reader:
            n_rows += 1
            u = row[unit_idx].strip() if unit_idx < len(row) else ""
            t = row[time_idx].strip() if time_idx < len(row) else ""
            if not u:
                n_blank_unit += 1
            if not t:
                n_blank_time += 1
            if not u or not t:
                continue
            present = unit_times[u]
            if t in present:
                duplicate_counts[(u, t)] += 1
            else:
                present.add(t)
                time_counts[t] += 1

    units = sorted(unit_times.keys(), key=_sort_key)
    times = sorted(time_counts.keys(), key=_sort_key)
    n_units = len(units)
    n_times = len(times)
    n_observed = sum(len(ts) for ts in unit_times.values())
    n_expected = n_units * n_times
    n_missing = n_expected - n_observed
    n_duplicates = sum(duplicate_counts.values())
    balanced = (
        n_rows > 0
        and n_missing == 0
        and n_duplicates == 0
        and n_blank_unit == 0
        and n_blank_time == 0
    )
    fill_rate = (n_observed / n_expected) if n_expected else 0.0

    singleton_units = sum(1 for u in units if len(unit_times[u]) == 1)
    singleton_unit_share = (singleton_units / n_units) if n_units else 0.0
    singleton_obs_share = (singleton_units / n_observed) if n_observed else 0.0
    incomplete_units = sum(1 for u in units if len(unit_times[u]) < n_times)
    incomplete_times = sum(1 for t in times if time_counts[t] < n_units)
    min_t_failed = sum(1 for u in units if min_t > 0 and len(unit_times[u]) < min_t)

    # Internal gaps relative to the observed time grid (distinguishes mid-spell
    # dropouts from late entry / early exit).
    time_index = {t: idx for idx, t in enumerate(times)}
    units_with_internal_gaps = 0
    internal_gap_cells = 0
    internal_gap_examples: list[str] = []
    for u in units:
        present = unit_times[u]
        if len(present) <= 1:
            continue
        idxs = [time_index[t] for t in present]
        lo = min(idxs)
        hi = max(idxs)
        gaps = (hi - lo + 1) - len(present)
        if gaps > 0:
            units_with_internal_gaps += 1
            internal_gap_cells += gaps
            if len(internal_gap_examples) < MAX_EXAMPLES:
                missing_in_span = [
                    times[i] for i in range(lo, hi + 1) if times[i] not in present
                ]
                sample = ", ".join(missing_in_span[:4])
                if len(missing_in_span) > 4:
                    sample += f", … (+{len(missing_in_span) - 4})"
                internal_gap_examples.append(
                    f"{u} ({times[lo]}..{times[hi]}, missing {gaps}: {sample})"
                )

    # Optional integer calendar continuity check.
    missing_calendar_periods: list[str] = []
    units_with_calendar_gaps = 0
    if time_step is not None and times:
        # Distinct strings with the same integer value are adjacent in numeric order.
        int_times: list[int] = []
        for index, t in enumerate(times):
            if not INT_RE.match(t):
                raise ValueError(
                    f"--time-step requires integer time values; found {t!r}"
                )
            value = int(t)
            if int_times and value == int_times[-1]:
                raise ValueError(
                    f"--time-step requires one spelling per integer period: "
                    f"{times[index - 1]!r} and {t!r} both represent {value}"
                )
            int_times.append(value)
        t_min = int_times[0]
        t_max = int_times[-1]
        for val in int_times:
            if (val - t_min) % time_step != 0:
                raise ValueError(
                    f"Time value {val} is not aligned with base {t_min} and --time-step={time_step}"
                )
        span_steps = (t_max - t_min) // time_step
        if span_steps > MAX_CALENDAR_SPAN:
            raise ValueError(
                f"Calendar span ({span_steps} steps) exceeds safety limit {MAX_CALENDAR_SPAN}"
            )
        observed_int = set(int_times)
        missing_calendar_periods = [
            str(val)
            for val in range(t_min, t_max + 1, time_step)
            if val not in observed_int
        ]
        for u in units:
            present = unit_times[u]
            if len(present) <= 1:
                continue
            u_ints = [int(t) for t in present]
            u_span = (max(u_ints) - min(u_ints)) // time_step + 1
            if u_span > len(present):
                units_with_calendar_gaps += 1

    sorted_dups = sorted(
        duplicate_counts.items(),
        key=lambda item: (_sort_key(item[0][0]), _sort_key(item[0][1])),
    )
    dup_examples = [
        f"{u} × {t} (×{extra + 1})" for (u, t), extra in sorted_dups[:MAX_EXAMPLES]
    ]

    miss_examples: list[str] = []
    if n_missing and list_missing > 0:
        for u, t in _iter_missing_pairs(units, times, unit_times):
            miss_examples.append(f"{u} × {t}")
            if len(miss_examples) >= list_missing:
                break

    if write_missing is not None:
        _write_missing_csv(
            file_path,
            Path(write_missing),
            unit_col,
            time_col,
            _iter_missing_pairs(units, times, unit_times),
        )

    findings: list[Finding] = []
    if n_rows == 0:
        findings.append(Finding("FAIL", "empty", "Input file has a header but no data rows", 0))
    if n_blank_unit:
        findings.append(
            Finding(
                "FAIL",
                "blank_unit",
                f"{n_blank_unit} row(s) have a blank unit id",
                n_blank_unit,
            )
        )
    if n_blank_time:
        findings.append(
            Finding(
                "FAIL",
                "blank_time",
                f"{n_blank_time} row(s) have a blank time value",
                n_blank_time,
            )
        )
    if n_duplicates:
        findings.append(
            Finding(
                "FAIL",
                "duplicate_keys",
                f"{n_duplicates} extra row(s) share a (unit, time) key",
                n_duplicates,
                dup_examples,
            )
        )
    if min_t_failed:
        findings.append(
            Finding(
                "FAIL",
                "min_t",
                f"{min_t_failed} unit(s) have fewer than --min-t={min_t} observation(s)",
                min_t_failed,
            )
        )
    if n_missing:
        findings.append(
            Finding(
                "FAIL" if require_balanced else "INFO",
                "unbalanced",
                f"panel is unbalanced: {n_missing} missing unit×time cell(s) on the observed grid "
                f"({n_observed}/{n_expected} observed, fill {fill_rate:.1%})",
                n_missing,
                miss_examples,
            )
        )
    if singleton_units and n_times > 1:
        findings.append(
            Finding(
                "WARN",
                "singleton_units",
                f"{singleton_units} unit(s) appear in only one period "
                f"({singleton_unit_share:.1%} of units, {singleton_obs_share:.1%} of unique unit×time obs). "
                "These units provide no within-unit variation. Check the estimation sample for actual exclusions.",
                singleton_units,
            )
        )
    if units_with_internal_gaps:
        findings.append(
            Finding(
                "WARN",
                "internal_time_gaps",
                f"{units_with_internal_gaps} unit(s) have {internal_gap_cells} internal missing period(s) "
                f"between their first and last observed period (check lags and event windows)",
                units_with_internal_gaps,
                internal_gap_examples,
            )
        )
    if missing_calendar_periods:
        findings.append(
            Finding(
                "WARN",
                "missing_calendar_periods",
                f"{len(missing_calendar_periods)} calendar period(s) absent across all units "
                f"at --time-step={time_step}",
                len(missing_calendar_periods),
                missing_calendar_periods[:MAX_EXAMPLES],
            )
        )

    return Report(
        file=str(file_path),
        unit_col=unit_col,
        time_col=time_col,
        n_rows=n_rows,
        n_units=n_units,
        n_times=n_times,
        n_observed=n_observed,
        n_expected=n_expected,
        n_missing=n_missing,
        n_duplicates=n_duplicates,
        n_blank_unit=n_blank_unit,
        n_blank_time=n_blank_time,
        balanced=balanced,
        require_balanced=require_balanced,
        fill_rate=fill_rate,
        singleton_units=singleton_units,
        singleton_unit_share=singleton_unit_share,
        singleton_obs_share=singleton_obs_share,
        incomplete_units=incomplete_units,
        incomplete_times=incomplete_times,
        units_with_internal_gaps=units_with_internal_gaps,
        internal_gap_cells=internal_gap_cells,
        time_step=time_step,
        missing_calendar_periods=missing_calendar_periods,
        units_with_calendar_gaps=units_with_calendar_gaps,
        min_t=min_t,
        min_t_failed=min_t_failed,
        findings=findings,
        missing_examples=miss_examples,
        duplicate_examples=dup_examples,
        internal_gap_examples=internal_gap_examples,
    )


def render_text(report: Report) -> str:
    lines = [
        f"panel-structure  {report.file}",
        f"  unit={report.unit_col!r}  time={report.time_col!r}",
        f"  rows={report.n_rows}  units={report.n_units}  times={report.n_times}",
        f"  observed={report.n_observed}  expected={report.n_expected}  "
        f"missing={report.n_missing}  fill={report.fill_rate:.1%}",
        f"  duplicates={report.n_duplicates}  blank_unit={report.n_blank_unit}  "
        f"blank_time={report.n_blank_time}",
        f"  incomplete_units={report.incomplete_units}  incomplete_times={report.incomplete_times}  "
        f"singletons={report.singleton_units} ({report.singleton_unit_share:.1%} units / {report.singleton_obs_share:.1%} obs)",
        f"  internal_gap_units={report.units_with_internal_gaps}  internal_gap_cells={report.internal_gap_cells}",
        *(
            [
                f"  calendar_step={report.time_step}  "
                f"missing_calendar_periods={len(report.missing_calendar_periods)}  "
                f"calendar_gap_units={report.units_with_calendar_gaps}"
            ]
            if report.time_step is not None
            else []
        ),
        f"  balanced={'yes' if report.balanced else 'no'}  require_balanced={'yes' if report.require_balanced else 'no'}",
        "",
    ]
    if not report.findings:
        lines.append("OK  panel passed all structural checks (balanced, unique keys, no blanks).")
        return "\n".join(lines) + "\n"
    for finding in report.findings:
        lines.append(f"{finding.level:4}  [{finding.code}] {finding.message}")
        for ex in finding.examples[:8]:
            lines.append(f"        · {ex}")
        extra = max(0, finding.count - min(len(finding.examples), 8)) if finding.examples else 0
        if extra:
            lines.append(f"        · … {extra} more")
    if report.ok:
        lines.append("")
        lines.append("OK  no hard panel-key failures.")
    return "\n".join(lines) + "\n"


def render_markdown(report: Report) -> str:
    status = "balanced" if report.balanced else "unbalanced"
    lines = [
        "# Panel structure report",
        "",
        f"- **file:** `{report.file}`",
        f"- **unit / time:** `{report.unit_col}` × `{report.time_col}`",
        f"- **balance:** {status} (fill {report.fill_rate:.1%}, {report.n_observed}/{report.n_expected})",
        f"- **rows / units / times:** {report.n_rows} / {report.n_units} / {report.n_times}",
        f"- **duplicates:** {report.n_duplicates}",
        f"- **blank unit / time:** {report.n_blank_unit} / {report.n_blank_time}",
        f"- **singletons:** {report.singleton_units} ({report.singleton_unit_share:.1%} of units, {report.singleton_obs_share:.1%} of obs)",
        f"- **internal gaps:** {report.units_with_internal_gaps} unit(s), {report.internal_gap_cells} cell(s)",
        *(
            [
                f"- **calendar step ({report.time_step}):** "
                f"{len(report.missing_calendar_periods)} missing period(s), "
                f"{report.units_with_calendar_gaps} unit(s) with calendar gaps"
            ]
            if report.time_step is not None
            else []
        ),
        f"- **result:** {'PASS' if report.ok else 'FAIL'}",
        "",
    ]
    if report.findings:
        lines.append("| level | code | message |")
        lines.append("| --- | --- | --- |")
        for finding in report.findings:
            msg = finding.message.replace("|", "\\|")
            lines.append(f"| {finding.level} | `{finding.code}` | {msg} |")
        lines.append("")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="check_panel_structure.py",
        description=(
            "Check unit×time panel structure (key uniqueness, blanks, singletons, "
            "internal gaps, balance, optional integer calendar continuity) on CSV/TSV or .gz files."
        ),
    )
    parser.add_argument("file", help="Path to a CSV/TSV (or .csv.gz/.tsv.gz) panel file")
    parser.add_argument("--unit", required=True, help="Unit / entity identifier column name")
    parser.add_argument("--time", required=True, help="Time / period column name")
    parser.add_argument(
        "--delimiter",
        default=None,
        help="Single-character field delimiter (default: ',' for CSV, '\\t' for TSV)",
    )
    parser.add_argument(
        "--encoding",
        default="utf-8-sig",
        help="Input file text encoding (default: utf-8-sig)",
    )
    parser.add_argument(
        "--skip-after-header",
        type=int,
        default=0,
        metavar="N",
        help="Skip N metadata/description rows immediately after header (e.g. 1 for CSMAR/CNRDS exports)",
    )
    parser.add_argument(
        "--require-balanced",
        action="store_true",
        help="Fail (exit 1) if the observed unit×time grid has any missing cells",
    )
    parser.add_argument(
        "--min-t",
        type=int,
        default=0,
        metavar="N",
        help="Fail (exit 1) if any unit has fewer than N distinct observed periods (default: 0 = off)",
    )
    parser.add_argument(
        "--time-step",
        type=int,
        default=None,
        metavar="K",
        help="Check calendar continuity with a positive integer step. Use one spelling per integer period.",
    )
    parser.add_argument(
        "--list-missing",
        type=int,
        default=20,
        metavar="N",
        help="Maximum missing (unit, time) examples to include in output (default: 20)",
    )
    parser.add_argument(
        "--write-missing",
        metavar="PATH",
        help="Stream missing (unit, time) pairs on the observed grid to a CSV separate from the input",
    )
    fmt = parser.add_mutually_exclusive_group()
    fmt.add_argument("--json", action="store_true", help="Print JSON report to stdout")
    fmt.add_argument("--md", action="store_true", help="Print Markdown report to stdout")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    file_path = Path(args.file)
    if not file_path.is_file():
        print(f"check_panel_structure: file not found: {file_path}", file=sys.stderr)
        return 2
    try:
        report = check_panel(
            file_path,
            args.unit,
            args.time,
            delimiter=args.delimiter,
            encoding=args.encoding,
            skip_after_header=args.skip_after_header,
            require_balanced=args.require_balanced,
            min_t=args.min_t,
            time_step=args.time_step,
            list_missing=args.list_missing,
            write_missing=args.write_missing,
        )
    except (LookupError, ValueError, OSError, EOFError, zlib.error, csv.Error) as exc:
        print(f"check_panel_structure: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))
    elif args.md:
        sys.stdout.write(render_markdown(report))
    else:
        sys.stdout.write(render_text(report))

    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
