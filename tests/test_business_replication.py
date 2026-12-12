"""Executable checks for the analysis bridge's optional output receipt."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / "skills/data-analysis-bridge/scripts/verify_run_outputs.py"


def invoke(project, code, *expected):
    args = [sys.executable, str(CHECK), "--project", str(project), "--data", "sample"]
    for name in expected:
        args.extend(["--expect", name])
    return subprocess.run(args + ["--", sys.executable, "-c", "from pathlib import Path; " + code],
                          capture_output=True, text=True)


def test_real_outputs_and_failed_exit(tmp_path):
    table = "Path('table.csv').write_text('key,value\\nN,200\\n')"
    result = invoke(tmp_path, table + "; print('run log')", "table.csv")
    receipt = json.loads(result.stdout)
    assert result.returncode == 0 and receipt["outputs_produced"]
    assert receipt["data"] == "sample" and len(receipt["outputs"]["table.csv"]["sha256"]) == 64
    assert "run log" in result.stderr
    failed = invoke(tmp_path, table + "; raise SystemExit(3)", "table.csv")
    assert failed.returncode == 1 and json.loads(failed.stdout)["exit_code"] == 3


@pytest.mark.parametrize(("code", "state"), [
    ("pass", "missing"),
    ("Path('table.csv').touch()", "empty"),
    ("Path('table.csv').write_text('a,b\\n,,\\n')", "empty"),
])
def test_empty_outputs_are_never_success(tmp_path, code, state):
    (tmp_path / "old.txt").write_text("old")
    result = invoke(tmp_path, code, "table.csv", "old.txt")
    assert result.returncode == 1
    files = json.loads(result.stdout)["outputs"]
    assert files["table.csv"]["state"] == state
    assert files["old.txt"]["state"] == "stale"


def test_outside_target_rejected_before_run(tmp_path):
    assert invoke(tmp_path, "Path('ran').touch()", "../outside").returncode == 2
    assert not (tmp_path / "ran").exists()
