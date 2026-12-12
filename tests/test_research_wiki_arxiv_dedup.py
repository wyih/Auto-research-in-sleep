"""arXiv-id dedup in ingest_paper must match the whole id.

A 4-digit `YYMM.NNNN` is a prefix of the 5-digit ids that share its `YYMM`, so
an unanchored match takes a truncated id for the paper it was cut from.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import research_wiki as rw  # noqa: E402

LOST_IN_THE_MIDDLE = {
    "arxiv_id": "2307.03172",
    "title": "Lost in the Middle: How Language Models Use Long Contexts",
    "authors": ["Nelson F. Liu", "Kevin Lin"],
    "year": 2023,
    "venue": "arXiv",
}


def _wiki_with_one_paper(tmp_path: Path) -> tuple[Path, Path]:
    root = tmp_path / "research-wiki"
    rw.init_wiki(str(root))
    page = rw.ingest_paper(str(root), arxiv_id="2307.03172", prefetched_meta=dict(LOST_IN_THE_MIDDLE))
    return root, page


def test_truncated_id_does_not_match_existing_page(tmp_path: Path) -> None:
    root, page = _wiki_with_one_paper(tmp_path)

    assert rw._find_existing_page_by_arxiv(root, "2307.03172") == page
    assert rw._find_existing_page_by_arxiv(root, "2307.0317") is None


def test_header_url_matches_whole_id_with_optional_version(tmp_path: Path) -> None:
    root = tmp_path / "research-wiki"
    rw.init_wiki(str(root))
    page = root / "papers" / "hand_written.md"
    page.write_text("---\narxiv: https://arxiv.org/abs/2307.03172v2\n---\n# Notes\n", encoding="utf-8")

    assert rw._find_existing_page_by_arxiv(root, "2307.03172") == page
    assert rw._find_existing_page_by_arxiv(root, "2307.0317") is None


def test_update_on_exist_with_truncated_id_leaves_the_real_page_alone(tmp_path: Path, monkeypatch) -> None:
    root, page = _wiki_with_one_paper(tmp_path)
    before = page.read_text(encoding="utf-8")

    def no_entry(aid: str, timeout: float = 15.0) -> dict:
        raise RuntimeError(f"arXiv API returned no entry for {aid}")

    monkeypatch.setattr(rw, "fetch_arxiv_metadata", no_entry)
    other = rw.ingest_paper(
        str(root), arxiv_id="2307.0317", title="Some Other Paper",
        authors=["A. Nobody"], year=2023, update_on_exist=True,
    )

    assert other != page
    assert page.read_text(encoding="utf-8") == before


ATTENTION = {
    "arxiv_id": "1706.03762",
    "title": "Attention Is All You Need",
    "authors": ["Ashish Vaswani"],
    "year": 2017,
    "venue": "arXiv",
}


def _link_another_paper(page: Path) -> None:
    text = page.read_text(encoding="utf-8").replace(
        "## Key Results\n",
        "## Key Results\n\nAs in the Transformer baseline (https://arxiv.org/abs/1706.03762).\n",
        1,
    )
    page.write_text(text, encoding="utf-8")


def test_a_paper_linked_from_another_page_is_still_ingested(tmp_path: Path) -> None:
    root, page = _wiki_with_one_paper(tmp_path)
    _link_another_paper(page)

    assert rw._find_existing_page_by_arxiv(root, "1706.03762") is None
    new = rw.ingest_paper(str(root), arxiv_id="1706.03762", prefetched_meta=dict(ATTENTION))

    assert new != page
    assert rw._find_existing_page_by_arxiv(root, "1706.03762") == new


def test_update_on_exist_leaves_the_page_that_links_the_paper_alone(tmp_path: Path) -> None:
    root, page = _wiki_with_one_paper(tmp_path)
    _link_another_paper(page)
    before = page.read_text(encoding="utf-8")

    new = rw.ingest_paper(
        str(root), arxiv_id="1706.03762", prefetched_meta=dict(ATTENTION), update_on_exist=True,
    )

    assert new != page
    assert page.read_text(encoding="utf-8") == before


def test_update_on_exist_ignores_citation_in_title(tmp_path: Path) -> None:
    root = tmp_path / "research-wiki"
    rw.init_wiki(str(root))
    comment = dict(LOST_IN_THE_MIDDLE, title="Comment on https://arxiv.org/abs/1706.03762")
    page = rw.ingest_paper(str(root), arxiv_id=comment["arxiv_id"], prefetched_meta=comment)
    before = page.read_bytes()

    new = rw.ingest_paper(
        str(root), arxiv_id=ATTENTION["arxiv_id"], prefetched_meta=ATTENTION, update_on_exist=True,
    )

    assert new != page
    assert page.read_bytes() == before


def test_versioned_frontmatter_id_identifies_the_paper(tmp_path: Path) -> None:
    root, page = _wiki_with_one_paper(tmp_path)
    page.write_text(
        page.read_text(encoding="utf-8").replace('arxiv: "2307.03172"', 'arxiv: "2307.03172v2"'),
        encoding="utf-8",
    )
    assert rw._find_existing_page_by_arxiv(root, "2307.03172") == page


def test_handwritten_citation_never_owns_an_id_or_loses_a_slug(tmp_path):
    root, page = _wiki_with_one_paper(tmp_path)
    old = "# Reading notes\nSee https://arxiv.org/abs/2307.03172v2.\narxiv: 2307.03172\n"
    page.write_text(old, encoding="utf-8")
    for update in (False, True):
        other = rw.ingest_paper(str(root), arxiv_id="2307.03172",
                                prefetched_meta=LOST_IN_THE_MIDDLE, update_on_exist=update)
        assert other != page
        assert page.read_text(encoding="utf-8") == old
    assert len(list((root / "papers").glob("*.md"))) == 2


def test_different_id_same_slug_and_matching_update_preserve_notes(tmp_path):
    root, page = _wiki_with_one_paper(tmp_path)
    old = page.read_bytes() + b"\nMy own notes\n"
    page.write_bytes(old)
    other = dict(LOST_IN_THE_MIDDLE, arxiv_id="2307.03173")
    new = rw.ingest_paper(str(root), arxiv_id=other["arxiv_id"], prefetched_meta=other,
                          update_on_exist=True)
    assert new != page and page.read_bytes() == old
    refreshed = rw.ingest_paper(str(root), arxiv_id="2307.03172",
                                prefetched_meta=LOST_IN_THE_MIDDLE, update_on_exist=True)
    assert refreshed == page
    assert [p.read_bytes() for p in (root / "history/papers" / page.stem).glob("*.md")] == [old]


def test_mismatched_feed_and_prefetch_cannot_overwrite(tmp_path, monkeypatch):
    import pytest
    root, page = _wiki_with_one_paper(tmp_path)
    old = page.read_bytes()
    monkeypatch.setattr(rw, "_arxiv_api_get", lambda *a, **k:
                        b'<feed xmlns="http://www.w3.org/2005/Atom"><entry>'
                        b'<id>https://arxiv.org/abs/2307.03173</id><title>Other</title></entry></feed>')
    for supplied in (None, ATTENTION):
        with pytest.raises(RuntimeError, match="match"):
            rw.ingest_paper(str(root), arxiv_id="2307.03172", prefetched_meta=supplied,
                            update_on_exist=True)
        assert page.read_bytes() == old


def test_coverage_ignores_body_citations(tmp_path):
    import json
    import subprocess
    root, page = _wiki_with_one_paper(tmp_path)
    with page.open("a", encoding="utf-8") as out:
        out.write("\narxiv: 1706.03762\n")
    refs = tmp_path / "refs.txt"
    refs.write_text("arxiv:1706.03762\narxiv:2307.03172v2\n")
    script = Path(rw.__file__).with_name("verify_wiki_coverage.sh")
    subprocess.run(["bash", str(script), str(root), "--scan", str(refs)], check=True)
    report = json.loads((root / ".wiki-coverage-report.json").read_text())
    assert report["ingested_arxiv_ids"] == 1
    assert report["missing_ids"] == ["1706.03762"]
