#!/usr/bin/env python3
"""Screen manuscript numbers or trace selected occurrences to in_text_numbers.csv."""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import NamedTuple
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile


OUTPUT_ROOTS = ("", "analysis/output", "output")
MANIFEST = "in_text_numbers.csv"
KEY = r"\w[\w.-]*"
NUMBER_RE = re.compile(
    r"[+−-]?(?:(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?|\.\d+)(?:[eE][+-]?\d+)?"
    r"(?:[ \t\u00a0\u202f]*\\?[%％])?"
)
SKIP_COMMAND_RE = re.compile(
    r"\\(?:label|ref|input|includegraphics|cite[tp]?|citealp|hypersetup|bibliographystyle|bibliography)\{[^}]*\}"
)


def normalize(raw: str) -> str:
    return raw.replace(",", "").replace("−", "-").replace("％", "%").replace(r"\%", "%")


def numeric_value(raw: str) -> float | None:
    try:
        value = float(normalize(raw).rstrip("%"))
        return value if math.isfinite(value) else None
    except ValueError:
        return None


def should_skip(raw: str, value: float) -> bool:
    if re.match(r"^(19|20)\d{2}$", raw):
        return True
    if value == 0:
        return True
    return value == int(value) and 1 <= value <= 20 and "." not in raw and "," not in raw


def strip_markup(text: str) -> str:
    # Preserve physical line numbers for --claim, including preambles and fences.
    def blank(match: re.Match) -> str:
        return " " + "\n" * match.group().count("\n")

    doc_start = text.find(r"\begin{document}")
    if doc_start >= 0:
        text = "\n" * text[:doc_start].count("\n") + text[doc_start:]
    text = SKIP_COMMAND_RE.sub(blank, text)
    text = re.sub(r"\\begin\{tabular\}.*?\\end\{tabular\}", blank, text, flags=re.DOTALL)
    text = re.sub(r"\\(?:begin|end)\{[^}]*\}", blank, text)
    return re.sub(r"```.*?```", blank, text, flags=re.DOTALL)


def word_paragraphs(path: Path) -> list[str]:
    """Read direct body paragraphs in order, joining adjacent formatting runs."""
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    with ZipFile(path) as archive:
        document = archive.getinfo("word/document.xml")
        if document.file_size > 32 * 1024 * 1024:
            raise ValueError("Word document XML exceeds 32 MiB")
        root = ET.fromstring(archive.read(document))

    def content(node: ET.Element) -> str:
        if node.tag == w + "t":
            return node.text or ""
        if node.tag in (w + "p", w + "r", w + "hyperlink", w + "ins"):
            if node.find(f"{w}rPr/{w}vanish") is not None:
                return ""
            return "".join(content(child) for child in node)
        if node.tag in (w + "rPr", w + "pPr", w + "del", w + "proofErr"):
            return ""
        return " "

    paragraphs = [content(p) for p in root.findall(f"{w}body/{w}p")]
    if not any(line.strip() for line in paragraphs):
        raise ValueError("No readable Word body paragraphs")
    return paragraphs


def extract_prose_numbers(path: Path, *, targeted: bool = False) -> list[dict[str, object]]:
    if path.suffix.lower() == ".docx":
        lines = word_paragraphs(path)
    else:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        if path.suffix.lower() == ".tex":
            text = re.sub(r"(?<!\\)%[^\n]*", "", text)
        lines = strip_markup(text).splitlines()
    results: list[dict[str, object]] = []
    for line_no, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("%"):
            continue
        if re.match(r"^\s*\\(setcounter|renewcommand|newcommand|def\\)", line):
            continue
        for match in NUMBER_RE.finditer(line):
            raw = match.group()
            value = numeric_value(raw)
            if not targeted and (value is None or should_skip(raw, value)):
                continue
            start = max(0, match.start() - 50)
            end = min(len(line), match.end() + 50)
            results.append(
                {
                    "number": raw,
                    "value": value,
                    "line": line_no,
                    "context": line[start:end].strip(),
                }
            )
    return results


def extract_reference_numbers(project: Path, *, exclude: tuple[Path, ...] = ()) -> set[float]:
    project = project.resolve()
    patterns = ["analysis/output/*.md"]
    for root in OUTPUT_ROOTS:
        for pattern in ("logs/*.log", "logs/*.txt", "tables/*.tex", "tables/*.csv"):
            patterns.append(str(Path(root) / pattern))
    numbers: set[float] = set()
    for pattern in patterns:
        for path in project.glob(pattern):
            try:
                resolved = path.resolve()
                if path.name.lower() == MANIFEST or resolved.name.lower() == MANIFEST or resolved in exclude:
                    continue  # Skip named values, the manuscript and any previous report.
                if not resolved.is_relative_to(project) or not resolved.is_file():
                    continue
                with path.open(encoding="utf-8-sig", errors="replace", newline="") as stream:
                    rows = csv.reader(stream) if path.suffix.lower() == ".csv" else stream
                    for row in rows:
                        line = row if isinstance(row, str) else " ".join(row)
                        for match in NUMBER_RE.finditer(line):
                            value = numeric_value(match.group())
                            if value is not None and value != 0:
                                numbers.add(value)
            except (OSError, RuntimeError, csv.Error):
                continue
    return numbers


def number_matches(value: float, references: set[float], tolerance: float) -> bool:
    if value in references:
        return True
    for ref in references:
        if ref == 0:
            continue
        for candidate in (ref, ref * 100, ref / 100, ref * 1000, ref / 1000):
            denominator = abs(candidate) if candidate else 1.0
            if abs(value - candidate) / denominator <= tolerance:
                return True
    return False


class Record(NamedTuple):
    value: str
    source: str
    location: str


def exact_number(raw: str) -> tuple[Decimal, bool] | None:
    """Keep decimal precision and percent units separate from the loose screen."""
    if not NUMBER_RE.fullmatch(raw):
        return None
    clean = normalize(raw)
    try:
        return Decimal(clean.rstrip("%")), clean.endswith("%")
    except InvalidOperation:
        return None


def source_problem(project: Path, manifest: Path, paper: Path, source: str) -> str | None:
    if not source or Path(source).is_absolute() or ".." in Path(source).parts:
        return "expected a project-relative source path"
    try:
        path = (project / source).resolve()
        if not path.is_relative_to(project) or path.name.lower() == MANIFEST:
            return "source must be independent and inside the project"
        if not path.is_file() or not path.stat().st_size:
            return "missing or empty source"
        if path.samefile(paper) or path.samefile(manifest):
            return "source must be independent of the manuscript and CSV"
        if path.stat().st_mtime_ns > manifest.stat().st_mtime_ns:
            return "possibly stale, source is newer than the CSV"
    except (OSError, ValueError, RuntimeError):
        return "unreadable source"
    return None


def read_manifests(project: Path, paper: Path) -> tuple[dict[str, Record], list[str], set[Path]]:
    records: dict[str, Record] = {}
    seen: dict[str, str] = {}
    issues: list[str] = []
    inputs = {paper}
    for root in OUTPUT_ROOTS:
        path = project / root / "tables" / MANIFEST
        if not path.exists() and not path.is_symlink():
            continue
        label = path.relative_to(project)
        try:
            inputs.add(path)
            if not path.resolve().is_relative_to(project) or not path.is_file():
                raise ValueError("expected a CSV file inside the project")
            with path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream, strict=True)
                fields = [s.strip() for s in reader.fieldnames or []]
                if len(set(fields)) != len(fields) or not {"name", "value", "source"} <= set(fields):
                    raise ValueError("expected unique columns including name,value,source")
                reader.fieldnames = fields
                count = 0
                for row in reader:
                    count += 1
                    location = f"{label}:{reader.line_num}"
                    source = (row["source"] or "").strip()
                    if source:
                        inputs.add(project / source)
                    name = (row["name"] or "").strip()
                    if not re.fullmatch(KEY, name):
                        issues.append(f"{location} invalid name {name!r}")
                        continue
                    if name in seen:
                        records.pop(name, None)
                        issues.append(f"{location} duplicate name {name!r}, first seen at {seen[name]}")
                        continue
                    seen[name] = location
                    if None in row or None in row.values():
                        issues.append(f"{location} {name} wrong column count")
                        continue
                    value = row["value"].strip()
                    if exact_number(value) is None:
                        issues.append(f"{location} {name} invalid value {value!r}")
                        continue
                    problem = source_problem(project, path, paper, source)
                    if problem:
                        issues.append(f"{location} {name} {problem} ({source!r})")
                        continue
                    records[name] = Record(value, source, location)
                if not count:
                    issues.append(f"{label} no data rows")
        except (OSError, RuntimeError, ValueError, csv.Error) as exc:
            issues.append(f"{label} {exc}")
    return records, issues, inputs


class Claim(NamedTuple):
    name: str
    line: int
    index: int | None


def parse_claim(raw: str) -> Claim:
    match = re.fullmatch(rf"({KEY})=([1-9]\d*)(?::([1-9]\d*))?", raw)
    if not match:
        raise argparse.ArgumentTypeError("expected NAME=LINE[:INDEX], counting from 1")
    name, line, index = match.groups()
    return Claim(name, int(line), int(index) if index else None)


def trace_claims(
    claims: list[Claim], paper_numbers: list[dict[str, object]], records: dict[str, Record]
) -> tuple[str, int]:
    lines = [
        "## Claim Trace",
        "",
        "Exact comparison of selected occurrences only. Check the generating analysis separately.",
        "",
        "| Name | Line or paragraph | Prose | CSV value | Source | CSV row | Result | Context |",
        "|---|---|---|---|---|---|---|---|",
    ]
    by_line = defaultdict(list)
    for entry in paper_numbers:
        by_line[entry["line"]].append(entry)
    uses = Counter((c.line, c.index or 1) for c in claims)
    failed = 0
    for name, line, index in claims:
        candidates = by_line[line]
        position = f"{line}:{index}" if index else str(line)
        record = records.get(name)
        value, source, location = record or ("", "", "")
        prose = context = ""
        if len(candidates) > 1 and not index:
            status = "Ambiguous, specify :INDEX"
        elif (index or 1) > len(candidates):
            status = "Missing occurrence"
        else:
            entry = candidates[(index or 1) - 1]
            prose, context = str(entry["number"]), str(entry["context"])
            if uses[line, index or 1] > 1:
                status = "Duplicate occurrence"
            elif not record:
                status = "Missing or invalid key"
            elif exact_number(prose) != exact_number(value):
                status = "Mismatch"
            else:
                status = "Exact match"
        failed += status != "Exact match"
        cells = (name, position, prose, value, source, location, status, context)
        lines.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    return "\n".join(lines) + "\n", failed


def build_report(
    paper: Path,
    project: Path,
    paper_numbers: list[dict[str, object]],
    references: set[float],
    tolerance: float,
) -> tuple[str, int]:
    matched: list[dict[str, object]] = []
    unmatched: list[dict[str, object]] = []
    for entry in paper_numbers:
        destination = matched if number_matches(float(entry["value"]), references, tolerance) else unmatched
        destination.append(entry)

    lines = [
        "# Business Number Audit",
        "",
        "## Automated Number Check",
        "",
        f"- Paper: `{paper}`",
        f"- Project: `{project}`",
        f"- Reference numbers found: {len(references)}",
        f"- Prose numbers found: {len(paper_numbers)}",
        f"- Matched: {len(matched)}",
        f"- Unmatched: {len(unmatched)}",
        "",
        "Matches are numeric candidates only. Use `--claim` to check a named occurrence.",
        "",
        "## Unmatched Numbers",
        "",
    ]
    if unmatched:
        lines.extend(("| Number | Line | Context |", "|--------|------|---------|"))
        for entry in unmatched:
            context = str(entry["context"]).replace("|", "\\|")
            lines.append(f"| {entry['number']} | {entry['line']} | {context} |")
    else:
        lines.append("None.")

    lines.extend(("", "## Matched Numbers", ""))
    if matched:
        lines.extend(("| Number | Line | Context |", "|--------|------|---------|"))
        for entry in matched:
            context = str(entry["context"]).replace("|", "\\|")
            lines.append(f"| {entry['number']} | {entry['line']} | {context} |")
    else:
        lines.append("None.")

    return "\n".join(lines) + "\n", len(unmatched)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", default=".", help="Project directory containing logs and tables")
    parser.add_argument("--paper", required=True, help="Manuscript file (.tex, .md, .qmd or .docx)")
    parser.add_argument(
        "--claim", action="append", type=parse_claim, metavar="NAME=LINE[:INDEX]",
        help="Trace only these CSV keys to text lines or Word paragraphs. Repeat for more claims. "
             "Count from 1 and specify the number index when a line contains several numbers.",
    )
    parser.add_argument("--output", help="Optional markdown report path")
    parser.add_argument("--tolerance", type=float, default=0.02, help="Screen only, relative tolerance (default 0.02)")
    parser.add_argument("--allow-unmatched", action="store_true", help="Ignore unmatched screen candidates only")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    project = Path(args.project).resolve()
    paper = Path(args.paper).resolve()
    if not paper.is_file():
        print(f"ERROR: paper file not found: {paper}", file=sys.stderr)
        return 2
    if not project.is_dir():
        print(f"ERROR: project directory not found: {project}", file=sys.stderr)
        return 2

    try:
        paper_numbers = extract_prose_numbers(paper, targeted=bool(args.claim))
        records, issues, inputs = read_manifests(project, paper)
        output = Path(args.output).resolve() if args.output else None
        if output and output.is_file() and any(p.is_file() and output.samefile(p) for p in inputs):
            raise ValueError("report path would overwrite a manuscript or provenance input")
        if output and (output.name.lower() == MANIFEST or output in inputs):
            raise ValueError("report path conflicts with a provenance input")
        if args.claim:
            trace, failures = trace_claims(args.claim, paper_numbers, records)
            report = f"# Business Number Audit\n\n- Paper: `{paper}`\n- Project: `{project}`\n\n{trace}"
            if not records and not issues:
                issues.append(f"No {MANIFEST} found in tables/, analysis/output/tables/ or output/tables/")
        else:
            references = extract_reference_numbers(project, exclude=(paper, output) if output else (paper,))
            report, failures = build_report(paper, project, paper_numbers, references, args.tolerance)
            if args.allow_unmatched:
                failures = 0
            if records:
                report += "\n## Named values awaiting trace\n\n"
                for name, entry in records.items():
                    report += f"- `{name}` = {entry.value} from `{entry.source}` (`{entry.location}`)\n"
        if issues:
            report += "\n## In-text number issues\n\n" + "".join(f"- {s}\n" for s in issues)
        if output:
            output.write_text(report, encoding="utf-8")
        else:
            sys.stdout.write(report)
    except (OSError, RuntimeError, ValueError, LookupError, BadZipFile, ET.ParseError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 1 if failures or issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
