"""Executable checks for the streaming panel structure helper."""

from __future__ import annotations

import gzip
import json
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "skills/data-analysis-bridge/scripts/check_panel_structure.py"


def invoke(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(CHECK), *args],
        capture_output=True,
        text=True,
    )


def test_balanced_panel_passes_text_json_and_md(tmp_path: Path) -> None:
    panel = tmp_path / "balanced.csv"
    panel.write_text(
        "firm,year,roa\n"
        "A,2020,0.05\n"
        "A,2021,0.06\n"
        "B,2020,0.04\n"
        "B,2021,0.03\n",
        encoding="utf-8",
    )
    res_json = invoke(str(panel), "--unit", "firm", "--time", "year", "--json")
    assert res_json.returncode == 0
    data = json.loads(res_json.stdout)
    assert data["ok"] is True
    assert data["balanced"] is True
    assert data["fill_rate"] == 1.0
    assert data["n_units"] == 2 and data["n_times"] == 2
    assert data["singleton_units"] == 0
    assert data["units_with_internal_gaps"] == 0

    res_text = invoke(str(panel), "--unit", "firm", "--time", "year")
    assert res_text.returncode == 0 and "OK  panel passed all structural checks" in res_text.stdout

    res_md = invoke(str(panel), "--unit", "firm", "--time", "year", "--md")
    assert res_md.returncode == 0 and "**result:** PASS" in res_md.stdout


def test_unbalanced_panel_passes_by_default_and_fails_when_required(tmp_path: Path) -> None:
    panel = tmp_path / "unbalanced.csv"
    # Firm A: 2019, 2020, 2021 (complete)
    # Firm B: 2019, 2021 (internal gap at 2020)
    # Firm C: 2021 only (singleton, late entry, no internal gap)
    panel.write_text(
        "firm,year,roa\n"
        "A,2019,0.05\n"
        "A,2020,0.06\n"
        "A,2021,0.07\n"
        "B,2019,0.02\n"
        "B,2021,0.03\n"
        "C,2021,0.01\n",
        encoding="utf-8",
    )
    missing_csv = tmp_path / "missing.csv"
    res = invoke(
        str(panel),
        "--unit", "firm",
        "--time", "year",
        "--write-missing", str(missing_csv),
        "--json",
    )
    assert res.returncode == 0
    data = json.loads(res.stdout)
    assert data["ok"] is True
    assert data["balanced"] is False
    assert data["n_observed"] == 6 and data["n_expected"] == 9 and data["n_missing"] == 3
    assert data["singleton_units"] == 1
    assert data["singleton_unit_share"] == pytest.approx(1 / 3)
    assert data["singleton_obs_share"] == pytest.approx(1 / 6)
    assert data["units_with_internal_gaps"] == 1
    assert data["internal_gap_cells"] == 1
    assert any("B (2019..2021, missing 1: 2020)" in ex for ex in data["internal_gap_examples"])
    codes = {f["code"]: f["level"] for f in data["findings"]}
    assert codes["unbalanced"] == "INFO"
    assert codes["singleton_units"] == "WARN"
    warning = next(f["message"] for f in data["findings"] if f["code"] == "singleton_units")
    assert "no within-unit variation" in warning and "estimation sample" in warning
    assert "dropped under unit fixed effects" not in warning
    assert codes["internal_time_gaps"] == "WARN"
    assert missing_csv.read_text(encoding="utf-8").splitlines() == [
        "firm,year",
        "B,2020",
        "C,2019",
        "C,2020",
    ]

    strict = invoke(str(panel), "--unit", "firm", "--time", "year", "--require-balanced", "--json")
    assert strict.returncode == 1
    strict_data = json.loads(strict.stdout)
    assert strict_data["ok"] is False
    assert {f["code"]: f["level"] for f in strict_data["findings"]}["unbalanced"] == "FAIL"

    min_t = invoke(str(panel), "--unit", "firm", "--time", "year", "--min-t", "2", "--json")
    assert min_t.returncode == 1
    min_t_data = json.loads(min_t.stdout)
    assert min_t_data["min_t_failed"] == 1
    assert {f["code"]: f["level"] for f in min_t_data["findings"]}["min_t"] == "FAIL"


@pytest.mark.parametrize("target", ["direct", "symlink", "hardlink", "directory"])
def test_missing_output_protects_input(tmp_path: Path, target: str) -> None:
    panel = tmp_path / "panel.csv"
    original = b"id,year\nA,2019\nA,2020\nB,2020\n"
    panel.write_bytes(original)
    dest = tmp_path / "missing.csv"
    if target == "direct":
        dest = panel
    elif target == "symlink":
        dest.symlink_to(panel)
    elif target == "hardlink":
        dest.hardlink_to(panel)
    else:
        dest.mkdir()
    res = invoke(str(panel), "--unit", "id", "--time", "year", "--write-missing", str(dest))
    assert panel.read_bytes() == original
    assert res.returncode == 2
    assert "--write-missing" in res.stderr and "Traceback" not in res.stderr


@pytest.mark.parametrize("second_unit", ["A", "B"])
def test_calendar_rejects_mixed_spellings_across_panel(tmp_path: Path, second_unit: str) -> None:
    panel = tmp_path / "mixed.csv"
    panel.write_text(f"id,t\nA,1\n{second_unit},01\nA,3\n", encoding="utf-8")
    res = invoke(str(panel), "--unit", "id", "--time", "t", "--time-step", "1", "--min-t", "3")
    assert res.returncode == 2
    assert "--time-step" in res.stderr and "'01'" in res.stderr and "'1'" in res.stderr


def test_missing_output_replaces_previous_report(tmp_path: Path) -> None:
    panel = tmp_path / "input.csv"
    panel.write_bytes(b"id,t\nA,1\nB,1\n")
    dest = tmp_path / "report.csv"
    dest.write_bytes(b"id,t\nA,1\nB,2\n")
    res = invoke(str(panel), "--unit", "id", "--time", "t", "--write-missing", str(dest))
    assert res.returncode == 0
    assert dest.read_text(encoding="utf-8") == "id,t\n"


@pytest.mark.parametrize("middle", ["2019.5", "0.20190000000000000001e4"])
def test_numeric_periods_share_one_order(tmp_path: Path, middle: str) -> None:
    panel = tmp_path / "decimal.csv"
    panel.write_text(f"id,t\nA,2019\nA,2020\nB,{middle}\n", encoding="utf-8")
    res = invoke(str(panel), "--unit", "id", "--time", "t", "--json")
    assert res.returncode == 0
    data = json.loads(res.stdout)
    assert data["units_with_internal_gaps"] == data["internal_gap_cells"] == 1
    assert data["internal_gap_examples"] == [f"A (2019..2020, missing 1: {middle})"]


def test_nonfinite_labels_do_not_enter_numeric_order(tmp_path: Path) -> None:
    panel = tmp_path / "labels.csv"
    panel.write_text("id,t\nA,1\nA,3\nB,NaN\nB,Infinity\nB,2\n", encoding="utf-8")
    res = invoke(str(panel), "--unit", "id", "--time", "t", "--json")
    assert res.returncode == 0
    assert json.loads(res.stdout)["missing_examples"] == [
        "A × 2", "A × Infinity", "A × NaN", "B × 1", "B × 3"
    ]


def test_duplicates_and_blanks_always_fail(tmp_path: Path) -> None:
    panel = tmp_path / "dirty.csv"
    panel.write_text(
        "stkcd,year,val\n"
        "000001,2020,10\n"
        "000001,2020,11\n"
        ",2020,12\n"
        "000002,,13\n",
        encoding="utf-8",
    )
    res = invoke(str(panel), "--unit", "stkcd", "--time", "year", "--json")
    assert res.returncode == 1
    data = json.loads(res.stdout)
    assert data["n_duplicates"] == 1
    assert data["n_blank_unit"] == 1
    assert data["n_blank_time"] == 1
    assert data["duplicate_examples"] == ["000001 × 2020 (×2)"]
    codes = {f["code"]: f["level"] for f in data["findings"]}
    assert codes["duplicate_keys"] == "FAIL"
    assert codes["blank_unit"] == "FAIL"
    assert codes["blank_time"] == "FAIL"


def test_gzip_skip_after_header_and_calendar_step(tmp_path: Path) -> None:
    panel = tmp_path / "csmar.csv.gz"
    content = (
        "Stkcd,Year,Assets\n"
        "证券代码,会计年度,资产总计\n"
        "000001,2019,100\n"
        "000001,2021,120\n"
        "000002,2019,200\n"
        "000002,2021,220\n"
    )
    with gzip.open(panel, "wt", encoding="utf-8-sig", newline="") as fh:
        fh.write(content)

    res = invoke(
        str(panel),
        "--unit", "Stkcd",
        "--time", "Year",
        "--skip-after-header", "1",
        "--time-step", "1",
        "--json",
    )
    assert res.returncode == 0
    data = json.loads(res.stdout)
    assert data["n_rows"] == 4
    assert data["balanced"] is True  # balanced on observed grid {2019, 2021}
    assert data["units_with_internal_gaps"] == 0
    assert data["missing_calendar_periods"] == ["2020"]
    assert data["units_with_calendar_gaps"] == 2
    codes = {f["code"]: f["level"] for f in data["findings"]}
    assert codes["missing_calendar_periods"] == "WARN"


def test_quarter_sorting_detects_internal_gap(tmp_path: Path) -> None:
    panel = tmp_path / "quarters.tsv"
    panel.write_text(
        "firm\tqtr\tsales\n"
        "A\t2019Q4\t10\n"
        "A\t2020Q1\t11\n"
        "A\t2020Q2\t12\n"
        "B\t2019Q4\t20\n"
        "B\t2020Q2\t22\n",
        encoding="utf-8",
    )
    res = invoke(str(panel), "--unit", "firm", "--time", "qtr", "--json")
    assert res.returncode == 0
    data = json.loads(res.stdout)
    assert data["units_with_internal_gaps"] == 1
    assert any("B (2019Q4..2020Q2, missing 1: 2020Q1)" in ex for ex in data["internal_gap_examples"])


@pytest.mark.parametrize("case", ["zero_bytes", "encoding", "truncated", "corrupt"])
def test_read_failure_has_no_traceback(tmp_path: Path, case: str) -> None:
    panel = tmp_path / "data.csv"
    data = b"id,year\nA,2020\n"
    options = []
    if case == "zero_bytes":
        data = b""
    elif case == "encoding":
        options = ["--encoding", "utff-8"]
    else:
        panel = panel.with_suffix(".csv.gz")
        compressed = gzip.compress(data)
        # Keep the gzip header but use a reserved DEFLATE block type.
        data = compressed[:-4] if case == "truncated" else compressed[:10] + b"\x07" + compressed[11:]
    panel.write_bytes(data)
    res = invoke(str(panel), "--unit", "id", "--time", "year", *options)
    assert res.returncode == 2
    assert res.stderr.startswith("check_panel_structure:") and "Traceback" not in res.stderr
    assert not res.stdout


def test_error_exit_codes_for_invalid_inputs(tmp_path: Path) -> None:
    missing = tmp_path / "nope.csv"
    assert invoke(str(missing), "--unit", "id", "--time", "year").returncode == 2

    empty = tmp_path / "header_only.csv"
    empty.write_text("id,year\n", encoding="utf-8")
    res_empty = invoke(str(empty), "--unit", "id", "--time", "year", "--json")
    assert res_empty.returncode == 1
    assert json.loads(res_empty.stdout)["findings"][0]["code"] == "empty"

    bad_col = invoke(str(empty), "--unit", "missing_col", "--time", "year")
    assert bad_col.returncode == 2

    same_col = invoke(str(empty), "--unit", "id", "--time", "id")
    assert same_col.returncode == 2

    non_int = tmp_path / "q.csv"
    non_int.write_text("id,qtr\nA,2020Q1\nA,2020Q2\n", encoding="utf-8")
    assert invoke(str(non_int), "--unit", "id", "--time", "qtr", "--time-step", "1").returncode == 2

    dup_header = tmp_path / "dup_h.csv"
    dup_header.write_text("id,year,id\nA,2020,A\n", encoding="utf-8")
    assert invoke(str(dup_header), "--unit", "id", "--time", "year").returncode == 2

    misaligned = tmp_path / "misaligned.csv"
    misaligned.write_text("id,year\nA,2019\nA,2020\n", encoding="utf-8")
    assert invoke(str(misaligned), "--unit", "id", "--time", "year", "--time-step", "2").returncode == 2

    huge_span = tmp_path / "huge_span.csv"
    huge_span.write_text("id,year\nA,2020\nA,99999999\n", encoding="utf-8")
    assert invoke(str(huge_span), "--unit", "id", "--time", "year", "--time-step", "1").returncode == 2


def test_cross_section_gb18030_and_zero_padded_codes(tmp_path: Path) -> None:
    cross_sec = tmp_path / "cs.csv"
    cross_sec.write_text("firm,year\n000001,2020\n1,2020\n", encoding="utf-8")
    res_cs = invoke(str(cross_sec), "--unit", "firm", "--time", "year", "--time-step", "1", "--json")
    assert res_cs.returncode == 0
    cs_data = json.loads(res_cs.stdout)
    assert cs_data["n_units"] == 2
    assert cs_data["balanced"] is True
    assert cs_data["findings"] == []

    gb_csv = tmp_path / "cnrds_gb.csv"
    gb_csv.write_bytes(
        "Scode,Year,Patents\n股票代码,会计年度,专利数\n000001,2019,5\n000001,2021,7\n".encode("gb18030")
    )
    res_gb = invoke(
        str(gb_csv),
        "--unit", "Scode",
        "--time", "Year",
        "--encoding", "gb18030",
        "--skip-after-header", "1",
        "--time-step", "1",
    )
    assert res_gb.returncode == 0
    assert "calendar_step=1" in res_gb.stdout
    assert "missing_calendar_periods=1" in res_gb.stdout

    res_gb_md = invoke(
        str(gb_csv),
        "--unit", "Scode",
        "--time", "Year",
        "--encoding", "gb18030",
        "--skip-after-header", "1",
        "--time-step", "1",
        "--md",
    )
    assert res_gb_md.returncode == 0
    assert "calendar step (1)" in res_gb_md.stdout
