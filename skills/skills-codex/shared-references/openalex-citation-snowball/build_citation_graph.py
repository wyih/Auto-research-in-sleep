#!/usr/bin/env python3
"""Resolve a public work and sample its two citation directions in OpenAlex."""

import argparse
from http.client import HTTPException
import json
import re
import sys
import unicodedata
from urllib.error import HTTPError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen


class Gap(Exception):
    """An unavailable or inconsistent observation, never evidence of zero hits."""


def fetch(path="", **params):
    url = "https://api.openalex.org/works" + path
    if params:
        url += "?" + urlencode(params)
    try:
        request = Request(url, headers={"User-Agent": "BusinessResearchSuite/CitationGraph"})
        with urlopen(request, timeout=12) as response:
            data = json.load(response)
    except HTTPError as exc:
        raise Gap(f"HTTP {exc.code}") from None
    except (ValueError, OSError, HTTPException):
        raise Gap("network or invalid JSON response") from None
    if not isinstance(data, dict) or data.get("error"):
        raise Gap("unreadable response")
    return data


def work_id(value):
    m = re.fullmatch(r"(?:https?://(?:api\.)?openalex.org/(?:works/)?)?(W\d+)", str(value), re.I)
    return m[1].upper() if m else None


def doi(value):
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", str(value).strip(), flags=re.I)
    return value.lower() if re.fullmatch(r"10\.\d{4,9}/\S+", value) else None


def normalized(value):
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", value).casefold())


def record(work):
    if not isinstance(work, dict) or not work_id(work.get("id")):
        raise Gap("missing work identity")
    names = []
    for entry in work.get("authorships") or []:
        if isinstance(entry, dict) and isinstance(entry.get("author"), dict):
            names.append(str(entry["author"].get("display_name") or ""))
    return {"id": work_id(work["id"]), "doi": doi(work.get("doi")),
            "title": work.get("title") or work.get("display_name") or "",
            "authors": names, "year": work.get("publication_year"), "type": work.get("type")}


def page(**params):
    data = fetch(**params)
    meta = data.get("meta")
    rows, total = data.get("results"), meta.get("count") if isinstance(meta, dict) else None
    if (not isinstance(rows, list) or type(total) is not int or total < len(rows)
            or (total and not rows)):
        raise Gap("missing or inconsistent result list")
    return rows, total


def resolve(seed, year, author):
    wid, identifier = work_id(seed), doi(seed)
    if wid or identifier:
        key = wid or "https://doi.org/" + quote(identifier, safe="/")
        work = fetch("/" + key)
        row = record(work)
        if (wid and row["id"] != wid) or (identifier and row["doi"] != identifier):
            raise Gap("seed identifier mismatch")
        return work, {"status": "resolved", "via": "id" if wid else "doi"}
    if not normalized(seed) or re.match(r"^(?:https?://|doi:|10\.\d+/)", seed, re.I):
        raise Gap("invalid seed")
    rows, total = page(search=f'"{seed}"', per_page=25)
    candidates = {}
    for work in rows:
        row = record(work)
        if normalized(row["title"]) != normalized(seed):
            continue
        if year and row["year"] != year:
            continue
        if author and not any(normalized(author) == normalized(n) for n in row["authors"]):
            continue
        candidates[row["id"]] = work
    info = {"via": "title", "screened": len(rows), "total": total}
    if len(candidates) != 1 or total > len(rows):
        cause = "truncated" if total > len(rows) else "ambiguous" if candidates else "unmatched"
        return None, dict(info, status=cause, candidates=[record(w) for w in candidates.values()])
    return next(iter(candidates.values())), dict(info, status="resolved")


def neighbors(work, direction, limit):
    seed = work_id(work["id"])
    if direction == "references":
        raw = work.get("referenced_works")
        if not isinstance(raw, list) or any(not work_id(w) for w in raw):
            raise Gap("missing or malformed references")
        ids = list(dict.fromkeys(work_id(w) for w in raw))
        ids = [w for w in ids if w != seed]
        if not ids and (raw or work.get("referenced_works_count")):
            raise Gap("inconsistent reference count")
        total = len(ids)
        selected = ids[:limit]
        rows = page(filter="openalex:" + "|".join(selected), per_page=limit)[0] if selected else []
    else:
        rows, total = page(filter="cites:" + seed, per_page=limit, sort="publication_date:desc")
    found = {}
    for work_row in rows:
        node = record(work_row)
        if node["id"] == seed or (direction == "references" and node["id"] not in selected):
            continue
        found[node["id"]] = node
    expected = min(total, limit)
    status = "empty" if total == 0 else "ok" if len(found) == expected else "partial"
    return {"status": status, "indexed_count": total, "nodes": list(found.values())[:limit]}


def graph(seed, year=None, author=None, limit=5):
    try:
        work, resolution = resolve(seed.strip(), year, author)
    except Gap as exc:
        return {"resolution": {"status": "unavailable", "reason": str(exc)}}
    result = {"resolution": resolution}
    if work is None:
        return result
    result["seed"] = record(work)
    for direction in ("references", "citers"):
        try:
            result[direction] = neighbors(work, direction, limit)
        except Gap as exc:
            result[direction] = {"status": "unavailable", "reason": str(exc)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", required=True, help="DOI, OpenAlex W ID, or full title")
    parser.add_argument("--author", help="full author name for a title match")
    parser.add_argument("--year", type=int, help="publication year for a title match")
    parser.add_argument("--limit", type=int, default=5, choices=range(1, 21), help="nodes per direction")
    args = parser.parse_args()
    result = graph(**vars(args))
    code = 2 if "seed" not in result else int(any(
        result[k]["status"] not in ("ok", "empty") for k in ("references", "citers")))
    if code:
        result["next"] = ("Verify seed identity or inspect journal references and citing-paper lists "
                          "in another permitted index. Do not infer zero from missing data.")
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
