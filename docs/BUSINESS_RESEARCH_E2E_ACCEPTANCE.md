# Business Research End-to-End Acceptance

This matrix is the release gate for the Codex business empirical-research suite. The model selected inside Codex does not create a separate runtime, Skill package, or browser adapter.

## Evidence Rules

1. Use the same small representative research slice where practical.
2. Preserve redacted commands, Codex receipts, local artifact paths, sizes, SHA-256 hashes, schemas, and timestamps.
3. Keep licensed PDFs and vendor data local; commit only non-sensitive manifests and derived test fixtures.
4. Mark a gate `pass` only from current artifacts or traces. Use `blocked` for a real login, subscription, network, or human-challenge blocker.
5. Protected-site actions must use the host CLI's trusted binding: native Chrome through the current Computer Use tools under Codex, or the legacy `chrome:control-chrome` binding when it is actually available; `kimi-webbridge` under Kimi Code. Discover the callable binding and follow its current documentation. Another browser backend or profile cannot substitute for acceptance.

## Acceptance Matrix

| Gate | Codex evidence | Artifact gate |
|---|---|---|
| Browser adapter | Host-native browser execution receipt with a trusted `client_runtime`/`adapter` pair (`codex` + `codex_native_chrome`, or `kimi` + `kimi_webbridge`) | Redacted receipt and deterministic file verification |
| P3 open-access baseline | Search result, downloaded local PDF, method card | Correct PDF, size/hash, method claims grounded in fulltext |
| P3 CNKI | Search → article detail → PDF button in the authorized Chrome session | PDF not CAJ/HTML; title match; manifest; method card |
| P3 SSRN | Abstract page → passive Cloudflare wait when shown → current PDF download | Correct paper identity, local PDF, manifest, and browser receipt |
| P3 ScienceDirect | Article page and entitled PDF or an explicit current access blocker | Correct PDF and manifest; no API-only false pass |
| P3 Wiley | DOI landing page → entitled PDF route in the signed-in session | Correct DOI/title PDF, manifest, and browser receipt |
| P3 fulltext literature synthesis | Verified PDFs → page renders → method cards → evidence matrix → grounded review | Exact variable construction, design, inference, results, source locations, conflicts, and claim ceilings are traceable |
| P1 WRDS R/Postgres | Real minimal query and immutable extract | Query/filter record, schema, rows, hash, missingness |
| P1 WRDS SAS Cloud | Real SAS program submit, remote completion, transfer back | SAS log, output file, schema/rows/hash, handoff note |
| P4 CSMAR | Minimal named table/field/date export from the authorized session/network | Valid vendor file, required fields, filters, hash, manifest |
| P4 CNRDS | Minimal named dataset/indicator/date export from the signed-in session | Valid vendor file, required fields, filters, hash, manifest |
| P2 analysis-to-Word | Generator produces a current results document | Tables/figures checked and OOXML identity normalized to the configured author |
| P5 discovery/routing | Codex discovers and routes the focused business Skills | Catalog, mirror, and OS-specific installer tests pass |
| Full chain | Literature → method → data → analysis → claims → Word receipt | Passport and manifests link every accepted artifact |

## Browser Receipt

One of the two trusted host combinations, with its binding fields:

- Codex: `client_runtime = codex`, `adapter = codex_native_chrome`, `profile_mode = existing_user_chrome`; record the actual `mcp_server` and `implementation` for the current Computer Use or available legacy binding, and follow that binding's returned documentation. Do not copy identifiers from another binding. See the [Codex Chrome adapter](../skills/skills-codex/browser-session-bridge/references/codex-chrome.md).
- Kimi Code: `client_runtime = kimi`, `adapter = kimi_webbridge`, `mcp_server = local_daemon`, `implementation = kimi_webbridge`, `profile_mode = user_browser`; current `kimi-webbridge` instructions were used
- existing browser session or tab was reused when login state mattered
- no external browser backend produced the protected-site artifact

For Codex downloads, record an observed download event separately from file completion. When the binding has no documented file-saving/path API, or an event times out, verify the newly completed file in the actual download directory. If no file arrives, inspect the same browser's download panel and native controls, including any conditional warning, before retrying. Apply the [download recovery contract](../skills/skills-codex/browser-session-bridge/references/browser-session-contract.md#native-download-recovery); a click or notification alone is not acceptance evidence.

## Kimi Gate Group

`scripts/verify_business_e2e.py` builds an independent `kimi` gate group alongside `codex`. Select it with `--runtime {codex,kimi,all}`; the default `codex` keeps the legacy layout and report unchanged, and `all` verifies both runtime trees and lists their passed/failed gates separately under `runtimes.codex` and `runtimes.kimi`.

- Evidence tree: Kimi runs live in a runtime subdirectory, `.aris/business-e2e/kimi/<run-id>/`, with the same internal layout as a Codex run (`receipts/`, `manifests/`, `cn-data/`, ...). Codex evidence stays at `.aris/business-e2e/<run-id>/`; latest-run selection ignores runtime subdirectories.
- Receipt contract: every Kimi browser receipt must declare `client_runtime = kimi`, `adapter = kimi_webbridge`, and the bindings `mcp_server = local_daemon`, `implementation = kimi_webbridge`, `profile_mode = user_browser`. Crossed runtime/adapter pairs are rejected, and a receipt declaring another runtime is not Kimi evidence.
- Download evidence: kimi-webbridge exposes no browser download-event hook. A Kimi receipt must record `download_transport.completion = fallback_directory_increment` (directory-increment fallback) and must not claim `browser_download_event_observed = true`. The gate re-checks the landed artifact with `skills/browser-session-bridge/scripts/verify_download.py` and matches its SHA-256/size against the receipt; P4 extracts are additionally re-verified by `verify_cn_extract.py --runtime kimi`.

## Operating Systems

The release contains one Codex Skill package with separate installation paths for macOS, native Linux, native Windows PowerShell, and WSL 2. OS-specific link and path handling do not create different Skill semantics.

## Artifact Evidence Layout

Keep local acceptance evidence under an ignored directory such as:

```text
acceptance/business-e2e/<run-id>/
  ACCEPTANCE_SUMMARY.md
  receipts/
  manifests/
  logs/
  derived/
```

The summary must state `pass`, `fail`, `blocked`, or `not_run` for every row and link to the evidence. Release requires all required rows to be `pass`; access-dependent blockers remain visible until resolved.


## Discovery evidence by release

P5 verifies the installed skill names from the hashed installer manifest against the installation receipt and each runtime's actual discovery list. Include the `suite_version` or `release_tag` for new runs and keep the version's catalog with its source hashes. Counts alone do not establish membership. A July 2026 receipt covers only the skills in that run. A current full business group contains 28 skills plus shared support. Record add-ons separately from the default group test.

For an empirical package, follow the [replication procedure](../skills/data-analysis-bridge/references/replication.md). The output checker records whether each file was produced by this execution. Preserve the data scope and separately compare table cells, figures and named manuscript values with the intended specification. Synthetic checks cannot verify the study's results.
