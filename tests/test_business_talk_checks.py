import subprocess
import sys
from pathlib import Path

import pytest

CHECK = Path(__file__).resolve().parents[1] / "skills/business-research-talk/scripts/check_beamer_log.py"


@pytest.mark.parametrize("line", [
    "", "Missing character: There is no β in font cmr10!", "LaTeX Warning: There were undefined references.",
    "Package natbib Warning: Citation `model' on page 1 undefined on input line 4.",
    "! Undefined control sequence.", None,
])
def test_final_pass(tmp_path, line):
    path = tmp_path / "deck.log"
    path.write_text((line + "\nOutput written on deck.pdf (1 page, 321 bytes).\n") if line is not None else "Partial log")
    result = subprocess.run([sys.executable, str(CHECK), str(path)], capture_output=True)
    assert result.returncode == (0 if line == "" else 1)
