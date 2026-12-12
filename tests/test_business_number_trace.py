"""Exercise the installed-style CLI against small, local manuscript projects."""

import os
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/business-number-audit/scripts/verify_numbers.py"
SOURCE = "code/02_analysis/01_main_model.R"
HEADER = '"name","value","source"\n'
KIT = HEADER + f'"n_obs",200,"{SOURCE}"\n"treated_estimate",0.439,"{SOURCE}"\n'
PAPER = "We observed 200 firms.\nThe estimate was 0.439.\n"
CLAIMS = ("--claim", "n_obs=1", "--claim", "treated_estimate=2")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def project(root, layout="output/tables", csv=KIT):
    write(root / SOURCE, "# Synthetic source, never executed.\n")
    write(root / "paper.md", PAPER)
    return write(root / layout / "in_text_numbers.csv", csv)


def check(root, *args, paper="paper.md", code=0):
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--project", ".", "--paper", paper, *args],
        cwd=root, capture_output=True, text=True,
    )
    assert result.returncode == code, result.stderr + result.stdout
    assert "Traceback" not in result.stderr
    return result.stdout + result.stderr


@pytest.mark.parametrize("layout", ["output/tables", "analysis/output/tables", "tables"])
def test_named_trace_in_kit_and_suite(tmp_path, layout):
    project(tmp_path, layout, "\ufeff" + KIT)
    report = check(tmp_path, *CLAIMS)
    assert report.count("Exact match") == 2
    assert f"n_obs | 1 | 200 | 200 | {SOURCE} | {layout}/in_text_numbers.csv:2" in report
    assert f"treated_estimate | 2 | 0.439 | 0.439 | {SOURCE} | {layout}/in_text_numbers.csv:3" in report


def test_no_blanket_match_and_no_fallback_for_mismatched_claims(tmp_path):
    project(tmp_path)
    screen = check(tmp_path, code=1)
    assert "Unmatched: 2" in screen and "Named values awaiting trace" in screen
    write(tmp_path / "paper.md", "We observed 201 firms.\nThe estimate was 0.438.\n" + PAPER)
    write(tmp_path / "output/logs/other.log", "201 0.438 200 0.439")
    assert "Matched: 4" in check(tmp_path)
    report = check(tmp_path, *CLAIMS, "--allow-unmatched", "--tolerance", "1", code=1)
    assert report.count("Mismatch") == 2
    assert "201 | 200" in report and "0.438 | 0.439" in report
    assert "Exact match" not in report


@pytest.mark.parametrize("value", ["43.9%", "0.439%", "0.439 ％", "−0.439", "0.43900000000000001"])
def test_trace_keeps_scale_sign_and_precision(tmp_path, value):
    project(tmp_path)
    write(tmp_path / "paper.md", f"Estimate {value}.\n")
    assert "Mismatch" in check(tmp_path, "--claim", "treated_estimate=1", code=1)


def test_target_uses_physical_lines_and_all_number_positions(tmp_path):
    project(tmp_path)
    write(tmp_path / "paper.tex", (
        "\\documentclass{article}\n\\begin{document}\n"
        "In 2021, Table 1 reports 200 observations and .439. % 0.432\n"
    ))
    assert "Ambiguous" in check(tmp_path, "--claim", "n_obs=3", paper="paper.tex", code=1)
    assert "Missing occurrence" in check(tmp_path, "--claim", "n_obs=3:5", paper="paper.tex", code=1)
    report = check(tmp_path, "--claim", "n_obs=3:3", "--claim", "treated_estimate=3:4", paper="paper.tex")
    assert report.count("Exact match") == 2
    assert "expected NAME" in check(tmp_path, "--claim", "n_obs=0", code=2)


def test_two_keys_can_share_a_value_but_not_an_occurrence(tmp_path):
    project(tmp_path, csv=KIT + f"firms,200,{SOURCE}\n")
    write(tmp_path / "paper.md", "200 observations.\n200 firms.\n")
    report = check(tmp_path, "--claim", "n_obs=1", "--claim", "firms=1:1", code=1)
    assert report.count("Duplicate occurrence") == 2
    assert "200 observations" in report
    assert check(tmp_path, "--claim", "n_obs=1", "--claim", "firms=2").count("Exact match") == 2


def test_trace_includes_zero_and_explicit_percent_units(tmp_path):
    project(tmp_path, csv=HEADER + f"delta,0,{SOURCE}\nshare,43.9%,{SOURCE}\n")
    write(tmp_path / "paper.tex", "The change was 0 and the share was 43.90\\%.\n")
    report = check(tmp_path, "--claim", "delta=1:1", "--claim", "share=1:2", paper="paper.tex")
    assert report.count("Exact match") == 2


@pytest.mark.parametrize("csv, issue", [
    ("name,value\nn_obs,200\n", "name,value,source"),
    (HEADER, "no data rows"),
    (HEADER + f",200,{SOURCE}\n", "invalid name"),
    (HEADER + f"n_obs,NaN,{SOURCE}\n", "invalid value"),
    (HEADER + f"n_obs,200,{SOURCE},extra\n", "wrong column count"),
    (HEADER + "n_obs,200,\n", "project-relative source"),
    (HEADER + "n_obs,200,missing.R\n", "missing or empty source"),
    (HEADER + "n_obs,200,../outside.R\n", "project-relative source"),
    (HEADER + "n_obs,200,output/tables/in_text_numbers.csv\n", "independent"),
    (KIT + f"n_obs,200,{SOURCE}\n", "duplicate name"),
])
def test_invalid_csv_blocks_even_with_allow_unmatched(tmp_path, csv, issue):
    project(tmp_path, csv=csv)
    assert issue in check(tmp_path, "--allow-unmatched", code=1)
    report = check(tmp_path, "--claim", "n_obs=1", "--allow-unmatched", code=1)
    assert issue in report and "Exact match" not in report


def test_missing_key_and_cross_file_collision(tmp_path):
    write(tmp_path / "paper.md", PAPER)
    assert "No in_text_numbers.csv" in check(tmp_path, *CLAIMS, code=1)
    project(tmp_path)
    assert "Missing or invalid key" in check(tmp_path, "--claim", "other=1", code=1)
    write(tmp_path / "tables/in_text_numbers.csv", HEADER + f"n_obs,210,{SOURCE}\n")
    report = check(tmp_path, "--claim", "n_obs=1", code=1)
    assert "duplicate name" in report and "Exact match" not in report


def test_newer_source_blocks_trace_and_cannot_be_overwritten(tmp_path):
    manifest = project(tmp_path)
    os.utime(manifest, (1_600_000_000, 1_600_000_000))
    report = check(tmp_path, "--claim", "treated_estimate=2", code=1)
    assert "possibly stale" in report and "Exact match" not in report
    for path in [tmp_path / "paper.md", tmp_path / SOURCE, manifest]:
        original = path.read_bytes()
        assert "overwrite" in check(tmp_path, "--output", str(path), code=2)
        assert path.read_bytes() == original


def test_symlink_cannot_make_an_external_source_local(tmp_path):
    root = tmp_path / "project"
    outside = write(tmp_path / "outside.R", "# outside\n")
    project(root, csv=HEADER + "n_obs,200,source.R\n")
    (root / "source.R").symlink_to(outside)
    report = check(root, "--claim", "n_obs=1", code=1)
    assert "inside the project" in report and "Exact match" not in report


def test_word_body_paragraphs_skip_tables_and_join_runs(tmp_path):
    project(tmp_path)
    with ZipFile(tmp_path / "paper.docx", "w") as doc:
        doc.writestr("word/document.xml", """
        <w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
          <w:body>
            <w:p><w:r><w:t>Sample 200</w:t></w:r></w:p>
            <w:tbl><w:tr><w:tc><w:p><w:r><w:t>999</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
            <w:p/>
            <w:p><w:del><w:r><w:delText>0.480</w:delText></w:r></w:del>
              <w:r><w:t>Estimate 0.</w:t></w:r><w:r><w:t>439</w:t></w:r></w:p>
          </w:body>
        </w:document>""")
    report = check(tmp_path, "--claim", "n_obs=1", "--claim", "treated_estimate=3", paper="paper.docx")
    assert report.count("Exact match") == 2
    assert "Missing occurrence" in check(tmp_path, *CLAIMS, paper="paper.docx", code=1)
    assert "Prose numbers found: 2" in check(tmp_path, "--allow-unmatched", paper="paper.docx")
    write(tmp_path / "invalid.docx", "bad zip")
    assert "ERROR" in check(tmp_path, paper="invalid.docx", code=2)


def test_old_screen_logs_tables_tolerance_and_output(tmp_path):
    write(tmp_path / "paper.md", "In 2020, 200 and 0.44, 65%, 321, 456, 780 and 9999.\n")
    write(tmp_path / "tables/model.csv", "n,estimate\n200,0.439\n")
    write(tmp_path / "logs/model.log", "ratio 0.65\n")
    write(tmp_path / "analysis/output/logs/model.log", "n 321\n")
    write(tmp_path / "analysis/output/tables/other.tex", "N & 456\n")
    write(tmp_path / "output/tables/other.csv", "n\n780\n")
    report = check(tmp_path, code=1)
    assert "Matched: 6" in report and "Unmatched: 1" in report
    assert "numeric candidates only" in report and "| 9999 |" in report
    check(tmp_path, "--allow-unmatched", "--tolerance", "0", "--output", "audit.md")
    assert "Unmatched: 2" in (tmp_path / "audit.md").read_text()
