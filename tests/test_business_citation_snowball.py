"""Offline API fixtures exercise the shipped command without a private installation."""

import importlib.util
import json
from pathlib import Path
import sys
from urllib.error import HTTPError

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / (
    "skills/shared-references/openalex-citation-snowball/build_citation_graph.py"
)


@pytest.fixture
def api():
    spec = importlib.util.spec_from_file_location("citation_graph", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def work(n, **extra):
    return dict(id=f"https://openalex.org/W{n}", title="Test paper", **extra)


def page(*items):
    return {"results": list(items), "meta": {"count": len(items)}}


def test_verified_doi_follows_both_directions_with_bounds(api, monkeypatch):
    calls = []

    def fixture(path="", **params):
        calls.append(path or params["filter"])
        if path:
            return work(1, doi="https://doi.org/10.1234/Test", referenced_works=["W2", "W2", "W3"])
        assert params["per_page"] == 1
        return page(work(2 if params["filter"].startswith("openalex:") else 4))

    monkeypatch.setattr(api, "fetch", fixture)
    out = api.graph("doi:10.1234/test", limit=1)
    assert calls == ["/https://doi.org/10.1234/test", "openalex:W2", "cites:W1"]
    assert out["references"]["indexed_count"] == 2
    assert out["references"]["nodes"][0]["id"] == "W2"
    assert out["citers"]["nodes"][0]["id"] == "W4"


@pytest.mark.parametrize("seed", ["10.1234/wrong", "W7"])
def test_identity_mismatch_never_expands(api, monkeypatch, seed):
    monkeypatch.setattr(api, "fetch", lambda path: work(1, doi="10.1234/test"))
    out = api.graph(seed)
    assert out["resolution"]["reason"] == "seed identifier mismatch"
    assert "citers" not in out


def test_title_needs_unique_identity_and_complete_results(api, monkeypatch):
    hits = page(work(1, publication_year=2000), work(2, publication_year=2002))
    monkeypatch.setattr(api, "fetch", lambda **params: hits)
    assert api.graph("Test PAPER")["resolution"]["status"] == "ambiguous"
    assert api.graph("Another paper")["resolution"]["status"] == "unmatched"
    assert api.resolve("Test paper", 2002, None)[0]["id"].endswith("W2")
    hits["meta"]["count"] = 26
    assert api.graph("Test paper", year=2002)["resolution"]["status"] == "truncated"


def test_missing_direction_is_not_zero(api, monkeypatch, capsys):
    monkeypatch.setattr(api, "fetch", lambda path="", **kw: work(1) if path else page())
    monkeypatch.setattr(sys, "argv", ["graph", "--seed", "W1"])
    assert api.main() == 1
    result = json.loads(capsys.readouterr().out)
    assert result["references"]["status"] == "unavailable"
    assert result["citers"]["status"] == "empty"
    assert result["next"]


def test_anonymous_quota_error_has_safe_fallback(api, monkeypatch, capsys):
    def denied(request, timeout):
        assert "api_key" not in request.full_url
        raise HTTPError(request.full_url, 429, "private transport text", {}, None)

    monkeypatch.setattr(api, "urlopen", denied)
    monkeypatch.setattr(sys, "argv", ["graph", "--seed", "W1"])
    assert api.main() == 2
    raw = capsys.readouterr().out
    assert "private transport text" not in raw
    assert json.loads(raw)["resolution"]["reason"] == "HTTP 429"
    assert "next" in json.loads(raw)
