"""Offline checks of the packaged instructions. Live retrieval is tested separately."""

from pathlib import Path
import re

import pytest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
SEARCH = "shared-references/business-literature-search.md"


@pytest.fixture(params=[SKILLS, SKILLS / "skills-codex", SKILLS / "skills-kimi"],
                ids=["main", "codex", "kimi"])
def package(request):
    return request.param


def test_discovery_modes_reach_the_same_installed_rules(package):
    for entry in (
        "business-novelty-check/SKILL.md",
        "business-lit-review/SKILL.md",
        "business-lit-review/references/reference-match.md",
        "business-lit-review/references/source-policy.md",
    ):
        path = package / entry
        links = re.findall(r"\]\(([^)]+business-literature-search\.md)\)", path.read_text(encoding="utf-8"))
        assert len(links) == 1, entry
        assert (path.parent / links[0]).samefile(package / SEARCH), entry
    assert (package / SEARCH).read_bytes() == (SKILLS / SEARCH).read_bytes()


def test_sparse_search_expands_while_screening_keeps_original_comparison():
    search = (SKILLS / SEARCH).read_text(encoding="utf-8")
    for action in (
        "each side of a comparison", "local language and English", "Rerun searches",
        "working-paper route", "independent scholarly index", "alternative for a blocked route",
        "drop one incidental restriction at a time", "each comparison group separately",
        "Reapply the original comparison", "references (backward)", "later citations (forward)",
        "zero citations from an unavailable list", "Count one study once",
        "actual queries and sources", "why the search stopped",
    ):
        assert action in search


def test_closed_corpus_and_passage_matching_stay_scoped(package):
    search = (package / SEARCH).read_text(encoding="utf-8")
    match = (package / "business-lit-review/references/reference-match.md").read_text(encoding="utf-8")
    assert "follow links only inside it" in search
    assert "Do not expand an extraction or synthesis assignment" in search
    assert "claim IDs" in match
    assert "no minimum candidate" in match
    assert "Read the relevant citing text" in match


def test_material_leads_survive_screening_even_without_an_empirical_outcome(package):
    search = (package / SEARCH).read_text(encoding="utf-8")
    novelty = (package / "business-novelty-check/SKILL.md").read_text(encoding="utf-8")
    assert "systematic and bibliometric reviews" in search
    assert "Resolve abbreviated titles" in search
    assert "initial searches and citation lists" in search
    assert "exclusion reason or an unresolved evidence gap" in search
    assert "separate review and theory searches" in novelty.split("### Step 3:")[0]
    assert "## Theory and Reviews" in novelty.split("## Output")[1]
    assert "does not establish that the question remains open" in novelty


def test_coverage_is_assessed_by_research_line_not_seed_recall(package):
    search = (package / SEARCH).read_text(encoding="utf-8")
    novelty = (package / "business-novelty-check/SKILL.md").read_text(encoding="utf-8")
    assert "Never let a supplied checklist define completeness" in search
    assert "Do not use a paper count" in search
    assert "Distinguish convergence from restricted access" in search
    assert "omits seed titles, authors" in novelty
    assert "Rank by substantive overlap and evidence quality" in novelty
    assert "what they jointly establish" in novelty
    assert "Research line | Closest evidence or gap | Effect on novelty" in novelty
    assert "fresh search's effect" in novelty


def test_novelty_requires_evidence_before_a_positive_verdict(package):
    novelty = (package / "business-novelty-check/SKILL.md").read_text(encoding="utf-8")
    decision = novelty.split("### Step 4:", 1)[1].split("Verdicts:", 1)[0]
    assert decision.index("`blocked`") < decision.index("`uncertain`") < decision.index("`clear`")
    for condition in (
        "verified study", "empty search", "restricted corpus", "unresolved close substitute",
        "adequate coverage", "concrete, meaningful difference",
    ):
        assert condition in decision
    output = novelty.split("## Output", 1)[1]
    for field in ("Evidence Location", "## Search Coverage", "backward and forward", "## Search Gaps"):
        assert field in output


def test_pipeline_preserves_the_novelty_evidence_and_uncertainty(package):
    pipeline = (package / "business-research-pipeline/SKILL.md").read_text(encoding="utf-8")
    stage = pipeline.split("### Stage 4:", 1)[1].split("### Stage 5:", 1)[0]
    schemas = (package / "shared-references/business-handoff-schemas.md").read_text(encoding="utf-8")
    handoff = schemas.split("## BUSINESS_NOVELTY_CHECK.md", 1)[1].split("\n## ", 1)[0]
    assert "BUSINESS_NOVELTY_CHECK.md" in stage
    for text in (stage, handoff):
        assert "`uncertain`" in text
        assert "search coverage" in text
    assert "evidence locations" in handoff
    assert "citation trails" in handoff
