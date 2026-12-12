"""Source contracts for manuscript pre-review and author style calibration."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
REVIEW = SKILLS / "business-prereview"
PREREVIEW = (REVIEW / "SKILL.md").read_text(encoding="utf-8")
STYLE = (SKILLS / "business-author-style-profile/SKILL.md").read_text(encoding="utf-8")
GUIDE = (SKILLS / "shared-references/business-style-calibration.md").read_text(encoding="utf-8")


def section(text: str, heading: str) -> str:
    """Limit checks to the relevant mode, even if another mode uses similar terms."""
    _, match, body = text.partition(heading + "\n")
    assert match, f"Missing section {heading}"
    return re.split(r"^##+ ", body, maxsplit=1, flags=re.MULTILINE)[0]


def test_student_questions_belong_to_teaching_only() -> None:
    teaching = section(PREREVIEW, "### MPAcc and teaching mode")
    questions = re.findall(r"^\d+\. (.+\?)$", teaching, re.MULTILINE)
    assert len(questions) == 3
    assert "finding" in questions[0] and "evidence" in questions[0]
    assert "least confident" in questions[1]
    assert "disagree" in questions[2] and "why" in questions[2]
    assert "Do not require it for faculty or journal reviews" in teaching
    assert "independently, in their own words" in teaching
    assert "each supplied advisor comment" in teaching
    assert "Never invent advisor comments or write the student's response" in teaching


def test_major_findings_get_verified_before_routing() -> None:
    assert not (ROOT / "overrides/codex-business/business-prereview/SKILL.md").exists()
    checks = section(PREREVIEW, "## Verify major findings before reporting")
    assert "every proposed P0 or P1" in checks
    assert "independent verification" in checks and "self-check" in checks
    assert set(re.findall(r"^- `(\w+)`", checks, re.MULTILINE)) == {
        "keep", "downgrade", "drop", "merge",
    }
    assert "Preserve unresolved `EVIDENCE_GAP`" in checks


def test_readiness_and_re_review_do_not_depend_on_an_automatic_score() -> None:
    rubric = (REVIEW / "references/mpacc_rubric.md").read_text(encoding="utf-8")
    assert "scores only when requested or required" in PREREVIEW
    assert "所有 P0 均已解决" in rubric and "P0 项 <= 1" not in rubric
    revisit = section(PREREVIEW, "## Re-review")
    assert "only the requested issues and affected claims" in revisit
    assert "unresolved P0 blocks" in revisit


def test_journal_contribution_questions_require_real_comparisons() -> None:
    rubric = (REVIEW / "references/journal_referee_rubric.md").read_text(encoding="utf-8")
    contribution = section(rubric, "## Contribution questions")
    assert "only when a journal review covers contribution" in contribution
    assert len(re.findall(r"^\d+\. .+\?$", contribution, re.MULTILINE)) == 6
    assert "published and working papers" in contribution
    assert "passage or exhibit" in contribution and "`EVIDENCE_GAP`" in contribution


def test_voice_rules_need_attributable_samples_and_verified_quotes() -> None:
    assert "../shared-references/business-style-calibration.md" in STYLE
    samples = section(GUIDE, "## Sample provenance")
    assert "coauthor-written" in samples and "AI-generated" in samples and "AI-rewritten" in samples
    scope = section(GUIDE, "## Evidence scope")
    assert "independent works" in scope and "Genre or section" in scope and "Isolated" in scope
    quotes = section(GUIDE, "## Quote checks")
    assert "every quotation" in quotes and "exact wording" in quotes
    assert "Remove any quote you cannot verify" in quotes


def test_learning_is_scoped_and_checking_is_read_only() -> None:
    learn = section(STYLE, "## Learn from a correction (`learn`)")
    assert "explicit user approval of the rule and scope" in learn
    assert "only the affected rule" in learn
    check = section(STYLE, "## Check a draft (`check`)")
    assert "read-only" in check
    assert "Do not edit the draft, create or update a profile" in check
