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


def test_consensus_and_local_source_checks_keep_the_claim_audit_separate() -> None:
    audit = (SKILLS / "business-claim-source-audit/SKILL.md").read_text(encoding="utf-8")
    inventory = section(audit, "### Step 1: Build Claim Inventory")
    assert "consensus" in inventory and "even without a citation" in inventory
    verify = section(audit, "### Step 2: Verify Support")
    assert "optional local identity check" in verify and "citation_source_precheck.py" in verify
    assert "cannot establish support" in verify and "UNVERIFIABLE_ACCESS" in verify
    for package in (SKILLS, SKILLS / "skills-codex", SKILLS / "skills-kimi"):
        contract = (package / "shared-references/integration-contract.md").read_text(encoding="utf-8")
        assert "| `citation_source_precheck.py` | B" in contract
        generic = (package / "citation-audit/SKILL.md").read_text(encoding="utf-8")
        assert "--local-sources" in generic and "Policy B" in generic
        assert "source-precheck.json" in generic and "every hashed candidate" in generic
        assert "Step 3 still applies" in generic


def test_final_checks_respect_editing_scope_and_journal_rules() -> None:
    writing = SKILLS / "business-paper-writing"
    draft = (writing / "SKILL.md").read_text(encoding="utf-8")
    final = section(draft, "### Step 5: Referee Pass")
    assert "breadth of agreement" in final and "hyphenation" in final
    assert "figure captions" in final and "table titles and notes" in final
    assert "natbib" in final and r"\citet" in final and r"\citep" in final
    assert "plain-text abstract" in final and "leave the working originals intact" in final
    assert "leave the manuscript unchanged" in section(draft, "## Output")
    # The Codex override replaces the entire file, including these shared sections.
    for package in (SKILLS / "skills-codex", SKILLS / "skills-kimi"):
        installed = (package / writing.name / "SKILL.md").read_text(encoding="utf-8")
        for heading in ("### Step 2: Apply Style Profile", "### Step 5: Referee Pass", "## Output"):
            assert section(installed, heading) == section(draft, heading)
    editing = (writing / "references/academic-prose-editing.md").read_text(encoding="utf-8")
    assert "same-session reread a self-check" in editing
    craft = (writing / "references/economics-writing-craft.md").read_text(encoding="utf-8")
    intro = section(craft, "## Introduction")
    assert "identifying comparison" in intro and "Data or Research Design" in intro


def test_appendix_and_exhibit_checks_require_verifiable_locations() -> None:
    numbers = (SKILLS / "business-number-audit/SKILL.md").read_text(encoding="utf-8")
    assert "both directions" in section(numbers, "### Step 2: Manual Claim Trace")
    assert "each cross-reference" in section(numbers, "### Step 3: Specification Audit")
    assert "Internet Appendix" in section(PREREVIEW, "## Evidence and evaluation")
    comments = section(PREREVIEW, "## Comments and revision plan")
    assert "searchable phrase" in comments and "scan, figure or omission" in comments
    figures = (SKILLS / "data-analysis-bridge/references/empirical-figures.md").read_text(encoding="utf-8")
    assert "original export" in figures and "100% zoom" in figures
    assert "tick intervals" in figures and "table title above and notes below" in figures


def test_panel_checker_and_latex_craft_rules_stay_synced_across_packages() -> None:
    for package in (SKILLS, SKILLS / "skills-codex", SKILLS / "skills-kimi"):
        bridge = (package / "data-analysis-bridge/SKILL.md").read_text(encoding="utf-8")
        assert "scripts/check_panel_structure.py" in bridge
        assert "--skip-after-header 1" in bridge and "--require-balanced" in bridge
        diagnostics = (package / "shared-references/business-empirical-diagnostics.md").read_text(encoding="utf-8")
        for guidance in (bridge, diagnostics):
            assert "no within-unit variation" in guidance
            assert "estimation sample for actual exclusions" in guidance
        assert (package / "data-analysis-bridge/scripts/check_panel_structure.py").is_file()
        craft = (package / "business-paper-writing/references/economics-writing-craft.md").read_text(encoding="utf-8")
        theory = section(craft, "## Theory, mixed, and structural papers")
        assert r"\eqref{}" in theory and "align" in theory and "corner solutions" in theory
        tables = section(craft, "## Tables, figures, and appendices")
        assert "booktabs" in tables and r"\input{}" in tables and "threeparttable" in tables
    guide = (ROOT / "docs/BUSINESS_SUITE_GUIDE_CN.md").read_text(encoding="utf-8")
    assert "### 先选一条最适合你的入口路径" in guide
    assert "check_panel_structure.py" in guide
    assert "单期单位不提供组内变异，实际删除数以估计样本为准" in guide


def test_new_setting_and_talk_v04_rules_stay_synced_across_packages() -> None:
    for package in (SKILLS, SKILLS / "skills-codex", SKILLS / "skills-kimi"):
        design = (package / "empirical-design-plan/SKILL.md").read_text(encoding="utf-8")
        assert "references/new-setting-audit.md" in design
        setting = (package / "empirical-design-plan/references/new-setting-audit.md").read_text(encoding="utf-8")
        assert "Production and non-appearance" in setting and "Rule on paper vs. in practice" in setting
        assert "Claim status:" in setting and "Source provenance:" in setting and "Data check:" in setting
        assert "descriptive work" in setting and "causal interpretation" in setting

        talk = (package / "business-research-talk/SKILL.md").read_text(encoding="utf-8")
        assert "When an existing deck for the paper exists, start from it" in talk
        assert "Block delivery only on audience-visible or factual faults" in talk
        assert "without requiring an audio recording first" in talk
        discuss = (package / "business-research-talk/references/exhibits-and-discussion.md").read_text(encoding="utf-8")
        assert "at most three consequential comments" in discuss
        assert "including the appendix/Internet Appendix" in discuss
        assert "Setup" in discuss and "label discussant calculations explicitly" in discuss

    audit_code = (SKILLS / "skills-codex/data-analysis-bridge/references/audit-code.md").read_text(encoding="utf-8")
    assert "do not open raw restricted data files" in audit_code
