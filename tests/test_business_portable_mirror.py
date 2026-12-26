from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG = REPO_ROOT / "tools" / "skill-groups.tsv"
INSTALLER = REPO_ROOT / "tools" / "install_aris_codex.sh"
PACKAGE_ROOT = REPO_ROOT / "skills" / "skills-codex"
TEST_SUITE_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "test-suite.yml"
sys.path.insert(0, str(REPO_ROOT))

from tools.sync_business_portable_mirror import (
    PORTABLE_REFERENCES,
    PORTABLE_SKILLS,
    check,
)
from tools import sync_business_portable_mirror as mirror


def test_portable_business_mirror_matches_sources_and_overrides() -> None:
    assert len(PORTABLE_SKILLS) == 28
    assert len(PORTABLE_REFERENCES) == 14
    assert check() == []


def test_codex_overrides_preserve_shared_updates(tmp_path: Path, monkeypatch) -> None:
    source = tmp_path / "skills"
    package = source / "skills-codex"
    overrides = tmp_path / "overrides" / "codex-business"
    for name, value in {
        "REPO_ROOT": tmp_path,
        "SKILLS_ROOT": source,
        "PACKAGE_ROOT": package,
        "OVERRIDES_ROOT": overrides,
        "PORTABLE_SKILLS": ("demo",),
        "PORTABLE_REFERENCES": ("routing.md",),
        "PORTABLE_COMPONENTS": ("lookup/run.py",),
    }.items():
        monkeypatch.setattr(mirror, name, value)

    files = {
        source / "demo/SKILL.md": "shared instructions",
        source / "demo/scripts/run.py": "shared helper v1",
        source / "shared-references/routing.md": "shared routing",
        source / "shared-references/lookup/run.py": "shared component",
        package / "shared-references/writing-principles.md": "upstream writing rules",
        overrides / "demo/SKILL.md": "Codex instructions",
        overrides / "shared-references/routing.md": "Codex routing",
    }
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)

    mirror.sync()
    assert mirror.check() == []
    assert (package / "demo/SKILL.md").read_text() == "Codex instructions"
    assert (package / "shared-references/routing.md").read_text() == "Codex routing"
    assert (package / "shared-references/lookup/run.py").read_text() == "shared component"
    assert (source / "demo/SKILL.md").read_text() == "shared instructions"

    (source / "demo/scripts/run.py").write_text("shared helper v2")
    assert mirror.check()  # A shared update must be detected and reach the package.
    mirror.sync()
    assert mirror.check() == []
    assert (package / "demo/scripts/run.py").read_text() == "shared helper v2"
    assert (package / "demo/SKILL.md").read_text() == "Codex instructions"
    assert (package / "shared-references/writing-principles.md").read_text() == "upstream writing rules"

    (package / "demo/SKILL.md").write_text("accidental package edit")
    assert mirror.check()  # Compare with overrides, not just shared sources.
    (overrides / "demo/SKILL.md").unlink()
    (overrides / "shared-references/routing.md").unlink()
    mirror.sync()
    assert mirror.check() == []
    assert (package / "demo/SKILL.md").read_text() == "shared instructions"
    assert (package / "shared-references/routing.md").read_text() == "shared routing"


def test_portable_business_mirror_check_is_cli_runnable() -> None:
    result = subprocess.run(
        [sys.executable, "tools/sync_business_portable_mirror.py", "--check"],
        cwd=REPO_ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "28 skills, 14 references" in result.stdout


def test_business_research_catalog_group_is_exact_portable_set() -> None:
    catalog_names = {
        fields[1]
        for line in CATALOG.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
        if (fields := line.split("\t"))[0] == "skill" and fields[2] == "business-research"
    }

    assert catalog_names == set(PORTABLE_SKILLS)


def test_portable_package_documents_native_windows_and_wsl_separately() -> None:
    for readme_name in ("README.md", "README_CN.md"):
        text = (PACKAGE_ROOT / readme_name).read_text(encoding="utf-8")
        assert "--groups business-research --quiet" in text
        assert "install_aris.ps1" in text
        assert "-Platform codex" in text
        assert "-Groups business-research" in text
        assert "--office-author" in text
        assert "-OfficeAuthor" in text
        assert ".agents/skills" in text
        assert "release tag" in text
        assert "WSL 2" in text
        assert "WSLg" in text
        assert "/mnt/c" in text
        assert "Linux Chrome" in text
        assert "pdfinfo" in text
        assert "pdftotext" in text
        assert "poppler-utils" in text


def test_full_suite_ci_installs_pdf_verifiers_on_linux_and_macos() -> None:
    text = TEST_SUITE_WORKFLOW.read_text(encoding="utf-8")
    assert "if: runner.os == 'Linux'" in text
    assert "sudo apt-get update && sudo apt-get install -y poppler-utils" in text
    assert "if: runner.os == 'macOS'" in text
    assert "brew install poppler" in text



def test_business_group_install_is_exact_and_does_not_write_global_pointer(
    tmp_path: Path,
) -> None:
    project = tmp_path / "project"
    fake_home = tmp_path / "home"
    project.mkdir()
    fake_home.mkdir()
    env = os.environ.copy()
    env["HOME"] = str(fake_home)

    result = subprocess.run(
        [
            "bash",
            str(INSTALLER),
            str(project),
            "--aris-repo",
            str(REPO_ROOT),
            "--groups",
            "business-research",
            "--quiet",
            "--office-author",
            "Portable Test Author",
            "--no-doc",
            "--no-global-pointer",
        ],
        cwd=REPO_ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    manifest = project / ".aris" / "installed-skills-codex.txt"
    manifest_names = {
        fields[1]
        for line in manifest.read_text(encoding="utf-8").splitlines()
        if (fields := line.split("\t"))[0] == "skill"
    }
    assert manifest_names == set(PORTABLE_SKILLS)
    assert not (project / "AGENTS.md").exists()
    assert not (fake_home / ".aris" / "repo").exists()
    assert (fake_home / ".aris" / "office-author").read_text(
        encoding="utf-8"
    ) == "Portable Test Author\n"

    installed_root = project / ".agents" / "skills"
    assert (installed_root / "shared-references").resolve() == PACKAGE_ROOT / "shared-references"
    assert {
        entry.name for entry in installed_root.iterdir() if entry.name != "shared-references"
    } == set(PORTABLE_SKILLS)
    for name in PORTABLE_SKILLS:
        assert (installed_root / name).is_symlink()
        assert (installed_root / name).resolve() == PACKAGE_ROOT / name


def test_claude_code_business_install_resolves_project_helpers(tmp_path: Path) -> None:
    project = tmp_path / "project"
    fake_home = tmp_path / "home"
    project.mkdir()
    personal_copy = fake_home / ".claude" / "skills" / "business-research-suite"
    personal_copy.mkdir(parents=True)
    (personal_copy / "SKILL.md").write_text("---\nname: business-research-suite\n---\n", encoding="utf-8")
    env = os.environ.copy()
    env["HOME"] = str(fake_home)
    env.pop("ARIS_REPO", None)
    env.pop("ARIS_OFFICE_AUTHOR_FILE", None)
    env.pop("CLAUDE_CONFIG_DIR", None)

    result = subprocess.run(
        [
            "bash",
            str(REPO_ROOT / "tools" / "install_aris.sh"),
            str(project),
            "--platform",
            "claude",
            "--aris-repo",
            str(REPO_ROOT),
            "--groups",
            "business-research",
            "--quiet",
            "--office-author",
            "Portable Test Author",
            "--no-doc",
        ],
        cwd=REPO_ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stdout + result.stderr
    # Claude Code prefers a same-named personal skill, so the installer must say so.
    assert "1 selected skill(s) also exist in" in result.stderr
    assert "business-research-suite" in result.stderr
    installed_root = project / ".claude" / "skills"
    assert {
        entry.name for entry in installed_root.iterdir() if entry.name != "shared-references"
    } == set(PORTABLE_SKILLS)
    assert (installed_root / "shared-references").resolve() == REPO_ROOT / "skills" / "shared-references"

    # The documented resolver must pick the project's Claude Code install,
    # not fall through to the Codex package via the global pointer.
    doc = (REPO_ROOT / "skills" / "shared-references" / "business-helper-resolution.md").read_text(
        encoding="utf-8"
    )
    resolver = doc.split("```bash\n", 1)[1].split("```", 1)[0]
    probe = subprocess.run(
        ["bash", "-c", resolver + "\nresolve_business_skill_dir browser-session-bridge"],
        cwd=project,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    assert probe.returncode == 0, probe.stderr
    assert probe.stdout.strip() == ".claude/skills/browser-session-bridge"
