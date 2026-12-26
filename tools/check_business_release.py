"""Check Suite review coverage locally and optionally compare with a published release."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import date
from pathlib import Path
import re
import subprocess
import sys
import urllib.request

from sync_business_portable_mirror import PORTABLE_COMPONENTS, PORTABLE_SKILLS, REPO_ROOT

LATEST = "https://api.github.com/repos/wyih/Auto-research-in-sleep/releases/latest"
TAG = r"business-research-suite-v[0-9]+\.[0-9]+\.[0-9]+"
REVIEW = "docs/BUSINESS_SUITE_MAINTENANCE.tsv"
GUIDE = "docs/BUSINESS_SUITE_GUIDE_CN.md"


def validate(root: Path) -> list[str]:
    issues = []
    with (root / REVIEW).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    names = [row["skill"] for row in rows]
    if sorted(names) != sorted(PORTABLE_SKILLS):
        issues.append("Expected one maintenance record per default business skill")
    attribution = (root / "skills/shared-references/business-source-attribution.md").read_text(encoding="utf-8")
    for row in rows:
        name = row["skill"]
        try:
            date.fromisoformat(row["package_checked"])
            if row["behavior_checked"] != "-":
                date.fromisoformat(row["behavior_checked"])
        except (TypeError, ValueError):
            issues.append(f"{name}: invalid verification date")
        if not (root / "tests" / row["evidence"]).is_file() or not row["source_revisions"]:
            issues.append(f"{name}: missing check or source")
        for rev in (row["source_revisions"] or "").split(","):
            if rev != "suite" and (not re.fullmatch("[a-f0-9]{7,40}", rev) or rev not in attribution):
                issues.append(f"{name}: unknown source revision {rev}")
    for directory in ("skills", "skills/skills-codex", "skills/skills-kimi"):
        for name in PORTABLE_COMPONENTS:
            path = root / directory / "shared-references" / name
            source = root / "skills/shared-references" / name
            if not path.is_file() or not source.is_file() or path.read_bytes() != source.read_bytes():
                issues.append(f"{directory}: missing or changed shared component {name}")
        for name in PORTABLE_SKILLS:
            skill = root / directory / name / "SKILL.md"
            if not skill.is_file():
                issues.append(f"{directory}/{name}: missing SKILL.md")
                continue
            text = skill.read_text(encoding="utf-8")
            if not re.search(rf"^name: {re.escape(name)}\s*$", text, re.M):
                issues.append(f"{directory}/{name}: name mismatch")
            for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
                if ":" not in link and not (skill.parent / link).is_file():
                    issues.append(f"{directory}/{name}: missing {link}")
    return issues


def published_issues(root: Path, tag: str) -> list[str]:
    if not re.fullmatch(TAG, tag):
        return ["Unexpected release identifier"]
    guide = (root / GUIDE).read_text(encoding="utf-8")
    versions = re.findall(r"^git checkout (" + TAG + r")\s*$", guide, re.M)
    if not versions or set(versions) != {tag}:
        return [f"Published tag {tag} differs from the installation guide"]
    # A tag on main or an unrelated branch does not cover later Suite edits.
    files = ["skills", "overrides", "tools", "scripts/verify_business_e2e.py", REVIEW, GUIDE,
             "docs/BUSINESS_SUITE_UPSTREAM_REVIEW.md"]
    command = ["git", "-C", str(root)]
    result = subprocess.run(command + ["diff", "--name-only", "refs/tags/" + tag, "--", *files],
                            text=True, capture_output=True)
    if result.returncode:
        return [f"Cannot compare {tag}. Run from a Git checkout with this tag fetched."]
    new = subprocess.check_output(command + ["ls-files", "--others", "--exclude-standard", "--", *files],
                                  text=True)
    return [f"Not covered by {tag}: {path}" for path in (result.stdout + new).splitlines()]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--published-tag", help="compare with a known release tag in the local checkout")
    source.add_argument("--github-latest", action="store_true", help="read the public GitHub Latest release")
    args = parser.parse_args()
    try:
        issues = validate(REPO_ROOT)
        tag = args.published_tag
        if args.github_latest:
            with urllib.request.urlopen(LATEST, timeout=15) as response:
                tag = json.load(response)["tag_name"]
        if tag:
            issues.extend(published_issues(REPO_ROOT, tag))
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Check incomplete: {exc}", file=sys.stderr)
        return 2
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print(f"{len(PORTABLE_SKILLS)} business skills checked in three packages. " +
          (f"Matches {tag}." if tag else "No publication check requested."))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
