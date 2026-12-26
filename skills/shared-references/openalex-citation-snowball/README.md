# OpenAlex citation snowball

Use this bundled component for a small number of identified papers when external metadata discovery is allowed. It uses Python 3.9+ and the standard library. It reads no key files, personal account or browser state. It sends a public work identifier or title to the [OpenAlex works API](https://help.openalex.org/how-to/api-recipes/). Never submit unpublished manuscript text or private bibliographies.

Resolve this directory relative to the **installed** `business-literature-search.md` that linked here. Run the adjacent [build_citation_graph.py](build_citation_graph.py) with Python. For example, from this directory, using a public sample ID from the OpenAlex documentation:

```sh
python3 build_citation_graph.py --seed W2741809807 --limit 3
```

Use `py -3` on Windows. Prefer a DOI or OpenAlex work ID. A full title can take `--year` and `--author` (full name). Title matches require normalized equality, matching supplied hints, and a single candidate in a complete search of at most 25 results. If truncated or ambiguous, verify the candidates against journal metadata and retry with the confirmed ID. Never substitute the top hit.

The output is JSON. Read `resolution` before using `seed`, `references` or `citers`. One call expands one hop in both directions. Each list reports its indexed count and up to `--limit` nodes (1–20, default 5). References preserve the seed's first bounded set of IDs. Citers use the most recent indexed papers. Check the original citation context before treating a link as support. Keep a visited set across seeds, combine duplicate IDs and DOIs, and check publication versions before merging. Re-seed only a material new lead.

| Exit | Meaning | Next action |
|---|---|---|
| 0 | Both directions returned bounded lists or explicit indexed zeros | Screen the nodes. An empty index may have incomplete coverage. |
| 1 | A direction is partial or unavailable | Keep the other direction and document the missing evidence. |
| 2 | The seed did not resolve or the request was invalid | Verify the identifier or use an independent source. |

If Python is unavailable, access requires authentication, or a request is rate limited, record the gap and switch to permitted journal bibliographies, citing lists or scholarly indexes. Do not keep retrying a blocked route. For Chinese work always check the Chinese discovery procedure in [shared search](../business-literature-search.md). Sparse OpenAlex coverage cannot support a novelty claim.
