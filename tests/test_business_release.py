import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_business_release as release


def test_maintenance_covers_all_default_skills():
    assert release.validate(ROOT) == []


def test_release_drift_in_clean_and_changed_checkout(tmp_path):
    def git(*args):
        subprocess.run(["git", "-C", str(tmp_path), *args], capture_output=True, check=True)

    tag = "business-research-suite-v0.13.0"
    guide = tmp_path / release.GUIDE
    guide.parent.mkdir()
    guide.write_text(f"git checkout {tag}\n")
    git("init", "-q")
    git("add", "docs")
    git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "-c", "commit.gpgsign=false", "commit", "-qm", "baseline")
    git("-c", "tag.gpgsign=false", "tag", tag)
    assert not release.published_issues(tmp_path, tag)
    assert release.published_issues(tmp_path, "business-research-suite-v0.12.0")
    files = tmp_path / "skills"
    files.mkdir()
    (files / "new.md").write_text("change")
    assert any("skills/new.md" in item for item in release.published_issues(tmp_path, tag))
    git("add", "skills")
    assert any("skills/new.md" in item for item in release.published_issues(tmp_path, tag))
