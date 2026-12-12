from __future__ import annotations

import os
import stat
import subprocess
from pathlib import Path

import pytest


REPO_ROOT = Path(__file__).resolve().parents[1]


pytestmark = pytest.mark.parametrize(
    ("installer_name", "installed_relative", "extra_args"),
    (
        (
            "install_aris.sh",
            Path(".claude/skills/results-to-docx"),
            (),
        ),
        (
            "install_aris_codex.sh",
            Path(".agents/skills/results-to-docx"),
            ("--no-global-pointer",),
        ),
        (
            "install_aris_copilot.sh",
            Path(".github/skills/results-to-docx"),
            (),
        ),
        (
            "install_aris_kimi.sh",
            Path(".agents/skills/results-to-docx"),
            ("--no-global-pointer",),
        ),
    ),
)


@pytest.fixture
def install(
    tmp_path: Path,
    installer_name: str,
    extra_args: tuple[str, ...],
    monkeypatch: pytest.MonkeyPatch,
):
    installer = REPO_ROOT / "tools" / installer_name
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("TMPDIR", str(tmp_path))
    for key in ("ARIS_OFFICE_AUTHOR_FILE", "ARIS_OFFICE_AUTHOR", "CLAUDE_CONFIG_DIR"):
        monkeypatch.delenv(key, raising=False)

    # Keep repeated negative cases independent of the full skill inventory.
    repo = tmp_path / "repo"
    (repo / "tools").mkdir(parents=True)
    for package in ("", "skills-codex", "skills-kimi"):
        for name in ("results-to-docx", "keenable-search"):
            skill = repo / "skills" / package / name
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("# test\n", encoding="utf-8")

    def run(project: Path, *args: str, source: Path = repo, quiet: bool = True):
        project.mkdir(exist_ok=True)
        options = ["--quiet"] if quiet else []
        return subprocess.run(
            [
                "bash", str(installer), str(project), "--aris-repo", str(source),
                "--no-doc", *options, *extra_args, *args,
            ],
            cwd=REPO_ROOT,
            input="y\n",
            text=True,
            capture_output=True,
            timeout=30,
        )

    return run


def test_bash_installers_require_and_store_explicit_office_author(
    tmp_path: Path, install, installed_relative: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    identity_file = tmp_path / "user-config" / "office-author"
    monkeypatch.setenv("ARIS_OFFICE_AUTHOR_FILE", str(identity_file))

    missing_project = tmp_path / "missing-project"
    missing = install(missing_project, "--skills", "results-to-docx", source=REPO_ROOT)
    assert missing.returncode != 0
    assert "office-author NAME is required" in (missing.stdout + missing.stderr)
    assert not identity_file.exists()
    assert not (missing_project / installed_relative).exists()

    installed_project = tmp_path / "installed-project"
    applied = install(
        installed_project, "--skills", "results-to-docx",
        "--office-author", "  Installer Test Author  ", source=REPO_ROOT,
    )
    assert applied.returncode == 0, applied.stdout + applied.stderr
    assert (installed_project / installed_relative).is_symlink()
    assert identity_file.read_text(encoding="utf-8") == "Installer Test Author\n"
    assert stat.S_IMODE(identity_file.stat().st_mode) == 0o600
    assert not (installed_project / ".aris" / "office-author").exists()

    # First use in another project still requires consent, even on reconcile.
    for action in ((), ("--reconcile",)):
        if action:
            other = install(missing_project, "--skills", "keenable-search")
            assert other.returncode == 0, other.stderr
        result = install(missing_project, *action, "--skills", "results-to-docx")
        assert result.returncode != 0
        assert "office-author NAME is required" in result.stderr
        assert not (missing_project / installed_relative).exists()
        assert identity_file.read_bytes() == b"Installer Test Author\n"


def test_bash_add_on_and_reconcile_reuse_author_read_only(
    tmp_path: Path, install, installed_relative: Path,
) -> None:
    project = tmp_path / "project"
    identity = tmp_path / "home" / ".aris" / "office-author"
    name = "Private Test 名"
    initial = install(project, "--skills", "results-to-docx", "--office-author", name)
    assert initial.returncode == 0, initial.stderr
    assert identity.read_bytes() == (name + "\n").encode()
    identity.chmod(0o400)
    os.utime(identity, (1, 1))
    before = identity.stat()
    for args in (("--reconcile", "--skills", "keenable-search", "--skip-new"), ()):
        result = install(project, *args, quiet=False)
        output = result.stdout + result.stderr
        assert result.returncode == 0, output
        assert name not in output and "office author" not in output.lower()
        assert (project / installed_relative).is_symlink()
        assert (project / installed_relative.with_name("keenable-search")).is_symlink()
        assert not (project / ".aris" / "office-author").exists()
        assert identity.read_bytes() == (name + "\n").encode()
        assert identity.stat().st_ino == before.st_ino
        assert identity.stat().st_mtime_ns == before.st_mtime_ns
        assert identity.stat().st_mode == before.st_mode

    identity.chmod(0o600)
    for invalid in ("   ", "Private\nTest"):
        result = install(project, "--office-author", invalid)
        assert result.returncode != 0
        assert identity.read_bytes() == (name + "\n").encode()
    updated = install(project, "--office-author", "Replacement", quiet=False)
    assert updated.returncode == 0, updated.stderr
    assert "Replacement" not in updated.stdout + updated.stderr
    assert identity.read_bytes() == b"Replacement\n"


def test_bash_reuse_rejects_missing_malformed_or_linked_identity(
    tmp_path: Path, install, installed_relative: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    project = tmp_path / "project"
    identity = tmp_path / "config" / "office-author"
    monkeypatch.setenv("ARIS_OFFICE_AUTHOR_FILE", str(identity))
    monkeypatch.setenv("ARIS_OFFICE_AUTHOR", "No environment fallback")
    initial = install(project, "--skills", "results-to-docx", "--office-author", "Private")
    assert initial.returncode == 0, initial.stderr
    manifest = next((project / ".aris").glob("installed-skills*.txt"))
    before = manifest.read_bytes()
    identity.unlink()

    def refused(*args: str) -> None:
        result = install(project, "--reconcile", "--skills", "keenable-search", *args)
        assert result.returncode != 0
        assert "office-author" in result.stderr
        assert "Private" not in result.stdout + result.stderr
        assert not (project / installed_relative.with_name("keenable-search")).exists()
        assert manifest.read_bytes() == before

    refused()
    assert not identity.exists()
    for data in (
        b"", b"   \n", b"Private\nOther\n", b"Private\n\n", b"Private\tName",
        b"Private\x00Name", b"Private\xff", b"X" * 201,
    ):
        identity.write_bytes(data)
        refused()
        assert identity.read_bytes() == data

    repaired = install(project, "--office-author", "Private")
    assert repaired.returncode == 0, repaired.stderr
    assert identity.read_bytes() == b"Private\n"
    identity.write_bytes(b"Private\r\n")
    reused = install(project, "--reconcile")
    assert reused.returncode == 0, reused.stderr
    assert identity.read_bytes() == b"Private\r\n"

    before = manifest.read_bytes()
    borrowed = manifest.rename(tmp_path / "other-manifest")
    manifest.symlink_to(borrowed)
    refused()
    assert manifest.is_symlink()
    manifest.unlink()
    borrowed.rename(manifest)

    target = tmp_path / "other"
    identity.rename(target)
    identity.symlink_to(target)
    refused()
    refused("--office-author", "Replacement")
    assert identity.is_symlink() and target.read_bytes() == b"Private\r\n"
    identity.unlink()
    target.rename(identity)
    identity.parent.rename(tmp_path / "other-dir")
    identity.parent.symlink_to(tmp_path / "other-dir", target_is_directory=True)
    refused()
    assert identity.read_bytes() == b"Private\r\n"
