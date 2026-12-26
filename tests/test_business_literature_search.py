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


def chinese_discovery(package):
    text = (package / SEARCH).read_text(encoding="utf-8")
    return text.split("## Chinese literature discovery\n", 1)[1].split("\n## ", 1)[0]


def test_chinese_discovery_resolves_packaged_recipe_and_authorized_bridge(package):
    route = chinese_discovery(package)
    links = re.findall(r"\]\((\.\./[^)]+)\)", route)
    for target in ("fulltext-acquire/references/cnki.md", "browser-session-bridge/SKILL.md"):
        path = package / target
        assert any(((package / SEARCH).parent / link).samefile(path) for link in links)
    bridge = (package / "browser-session-bridge/SKILL.md").read_text(encoding="utf-8")
    for reason in ("browser_required_reason", "authenticated_session", "protected_schema"):
        assert reason in route and reason in bridge
    assert "Skip external discovery for a closed corpus" in route
    assert "Try CNKI Advanced Search first when permitted" in route
    assert "current host adapter" in route
    assert not re.search(r"mcp__|browser_navigate|chrome_navigate|evaluate_script", route)


def test_chinese_metadata_search_ends_before_acquisition(package):
    route = chinese_discovery(package)
    recipe = package / "fulltext-acquire/references/cnki.md"
    text = recipe.read_text(encoding="utf-8")
    assert (recipe.parent / "../../shared-references/business-literature-search.md").samefile(package / SEARCH)
    for heading in ("Advanced Search", "Pagination And Sorting", "Challenge Detection", "Detail Verification"):
        assert heading in route and f"## {heading}" in text
    for field in ("主题", "篇名", "关键词", "摘要", "Boolean", "publication years", "degree theses"):
        assert field in route
    assert "No download, export or login submission" in route
    assert "metadata-only discovery" in text and "Do not enter PDF Download" in text
    assert "https://kns.cnki.net/kns8s/AdvSearch" in text
    assert "fresh rows or a visible zero-result message" in text
    assert "For acquisition, search the exact frozen title first" in text


def test_cnki_detail_verifies_the_destination_tab(package):
    recipe = (package / "fulltext-acquire/references/cnki.md").read_text(encoding="utf-8")
    detail = recipe.split("## Detail Verification", 1)[1].split("\n## ", 1)[0]
    assert "Wait for the results to refresh" in recipe
    steps = [
        "current tab IDs", "visible title link once", "List tabs again",
        "ID and matching title", "bind to that tab", "confirm the frozen title",
    ]
    positions = [detail.index(step) for step in steps]
    assert positions == sorted(positions)
    assert "search tab itself navigated" in detail
    assert "no unique destination" in detail and "Do not click the title again" in detail


def test_bundled_snowball_preserves_chinese_citation_checks(package):
    route = chinese_discovery(package)
    for signal in ("引文网络", "参考文献 (backward)", "引证文献 (forward)",
                   "explicit zero", "unreadable list", "failed access",
                   "OpenAlex alone cannot replace Chinese indexes"):
        assert signal in route
    procedure = (package / SEARCH).read_text(encoding="utf-8")
    trace = procedure.split("**Trace both directions.**", 1)[1].split("**Verify and consolidate.**", 1)[0]
    for signal in ("external search is permitted", "openalex-citation-snowball/README.md",
                   "build_citation_graph.py", "expand only a unique match",
                   "references and citers", "request fails", "graph is sparse",
                   "authorized Google Scholar", "Chinese citation checks"):
        assert signal in trace
    for name in ("README.md", "build_citation_graph.py"):
        rel = Path("shared-references/openalex-citation-snowball") / name
        assert (package / rel).read_bytes() == (SKILLS / rel).read_bytes()


def test_chinese_search_records_real_access_and_continues_independently(package):
    route = chinese_discovery(package)
    for evidence in (
        "static HTTP 403 concerns that request only", "site:cnki.net", "never a CNKI database search",
        "explicit empty result", "unavailable binding", "login gate", "access denial", "unapplied filter",
        "intersecting the viewport and blocking", "hidden or offscreen", "immediately continue",
        "Never bypass controls", "Redact account and session data", "even after success",
        "国家哲学社会科学文献中心", "万方", "维普", "official journal archives", "university thesis repositories",
        "Chinese references and citing papers", "native index query", "records screened",
        "citation-only lead", "retained evidence and exclusions",
    ):
        assert evidence in route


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
