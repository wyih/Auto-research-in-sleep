# Business Mode Registry

Use this registry for the `business-research-suite` router and for staged pipeline work.

Named outputs describe full-stage artifacts. Standalone requests may use existing project files or a direct answer; produce formal handoffs only for consumers that require them.

| Mode | Use When | Primary Skill | Main Output |
|---|---|---|---|
| `scope` | Broad topic, unclear RQ, early business idea | `business-idea-creator` | candidate RQs |
| `lit-review` | Need field map, closest papers, journal conversation | `business-lit-review` | `BUSINESS_LIT_REVIEW.md` |
| `reference-match` | Need supporting literature for a specific manuscript sentence or paragraph | `business-lit-review` (`reference_match`) | claim map + verified reference matches and usable wording |
| `fulltext` | Need a verified local PDF from OA, CNKI, ScienceDirect, or another authorized channel | `fulltext-acquire` | verified PDF or access gap; manifest when requested or required by the project or its handoff |
| `paper-study` | Deep-read and learn from a supplied external paper (question, design, measures, critique, reusable assets) | `method-harvest` (`study`) | structured study note (reconstruction + identification assessment/claim ceiling + reusable variable/data dictionary & follow-up angles) |
| `method` | Need a specific answer or method extraction for a pipeline | `method-harvest` (`focused_note` or `method_card`) | direct answer or `*_METHOD_CARD.md` |
| `novelty` | Need closest-paper delta and risk framing | `business-novelty-check` | `BUSINESS_NOVELTY_CHECK.md` |
| `design` | Need sample, variables, model, tables | `empirical-design-plan` | `RESEARCH_DESIGN.md` |
| `feasibility-gates` | Need literature-calibrated sample benchmarks, a pilot, QA bounds, scope-down choices, or STOP rules | `empirical-design-plan` | `FEASIBILITY_AND_GATE_CALIBRATION.md` |
| `wrds` | Need WRDS data; R/Postgres is the default route | `wrds-query-bridge` | landed extract + `DATA_MANIFEST.md` |
| `wrds-sas` | Recorded R-path escalation or explicit SAS request | `wrds-sas-cloud` | SAS log + transferred extract + handoff |
| `cn-data` | Need CSMAR/CNRDS fields or a minimal authorized portal export | `cn-data-bridge` | `DOWNLOAD_SPEC` + raw extract + manifest |
| `public-data` | Need SEC filings/XBRL or official macro series | `business-public-data` | checked extracts and source/definition notes |
| `text-measures` | Need financial/disclosure text scores and construct validation | `business-text-measures` | score dataset, code, and validation notes |
| `figures` | Need publication figures from data or saved estimates | `data-analysis-bridge` | reproducible figures and source outputs |
| `replication-check` | Rerun an existing empirical package in a clean copy | `data-analysis-bridge` | execution evidence and manuscript discrepancies, with data scope |
| `analysis` | Need R/Stata/Python analysis execution | `data-analysis-bridge` | `RESULTS_SUMMARY.md` |
| `implement-feature` | Need to build or extend a research utility from a capability request | `research-implement-feature` | runnable tool, acceptance checks, and declared implementation assumptions |
| `explain-change` | Need to understand a code revision's effects on sample, estimates, and claims | `data-analysis-bridge` (`explain-change`) | evidence-backed before/after explanation |
| `audit-code` | Need an independent correctness audit of empirical code | `data-analysis-bridge` (`audit-code`) | confirmed findings and unresolved checks |
| `independent-check` | Need a separate implementation of a key analysis from its specification | `data-analysis-bridge` (`independent-check`) | separate code and aligned output comparison |
| `r-analysis` | R, Quarto, Rmd, fixest, tidyverse workflow | `r-analysis-bridge` | R outputs |
| `stata-analysis` | Stata, do-files, dta workflow | `stata-analysis-bridge` | Stata outputs |
| `results-docx` | Need standalone academic regression/descriptive tables in Word | `results-to-docx` | verified results `.docx` + manifest |
| `claims` | Need result interpretation and claim ceiling | `evidence-to-claim` | `CLAIMS_FROM_EVIDENCE.md` |
| `number-audit` | Need prose numbers checked against outputs | `business-number-audit` | `BUSINESS_NUMBER_AUDIT.md` |
| `source-claim-audit` | Need prose/citation claims checked against sources | `business-claim-source-audit` | `SOURCE_CLAIM_AUDIT.md` |
| `citation-crosscheck` | Requested `.bib` author, year, venue, DOI, or other identifier verification | `citation-crosscheck` | independent record comparisons, field discrepancies, and evidence |
| `paper-plan` | Need journal paper architecture | `business-paper-plan` | `BUSINESS_PAPER_PLAN.md` |
| `style-profile` | Need writing sample calibration | `business-author-style-profile` | `AUTHOR_STYLE_PROFILE.md` |
| `write` | Need manuscript section or full paper drafting | `business-paper-writing` | paper text |
| `research-talk` | Need an author/discussant deck or timed script | `business-research-talk` | editable deck/source, preview, and requested script |
| `rebuttal` | Reviews arrived | `business-rebuttal` | response plan or letter |
| `full-pipeline` | User wants staged end-to-end workflow | `business-research-pipeline` | staged artifacts |

## Routing Rules

- When the user has only a broad topic, start with `scope` or `lit-review`.
- When a passage needs supporting references, use `reference-match`. Checking existing citations uses `source-claim-audit`; a missing citation can return to `reference-match`. Standalone matching does not require the map/synthesis artifact set.
- Use `paper-study` (`study`) for broad reading of an external paper. Use `method-harvest` in `focused_note` mode for a narrow question about the paper, even when the user attaches the full PDF. Both standalone modes can return their result without a project passport or a method card.
- Route requests for a pre-defense or pre-submission review to `business-prereview`, including a supervisor's request to review a student's draft.
- When a design claim depends on a paper's method, route `fulltext` then `method`; metadata alone is insufficient.
- Before freezing a numerical gate, starting high-cost acquisition, or declaring STOP, route `feasibility-gates` and apply `business-feasibility-gates.md`.
- When a data plan names WRDS, route `wrds` first and use `wrds-sas` only after its escalation gate. Route CSMAR/CNRDS to `cn-data`.
- Route data requiring computation to `analysis`; route existing results requiring interpretation directly to `claims`.
- Route change-impact questions, empirical code audits, and independent reimplementation to their corresponding analysis modes before ordinary project inventory. They are optional focused tasks, not automatic pipeline gates. Independent-check implementers must not inherit the original code, results, or execution narrative.
- Route public-source extracts to `public-data`, text construct work to `text-measures`, and requested presentations to `research-talk`. Use the existing source/analysis stage when the project already supplies those artifacts.
- Route Word packaging to `results-docx` only after reproducible tidy outputs exist.
- Verify submission-facing numbers and source support. Run separate `number-audit` and `source-claim-audit` workflows when requested, required by the project's submission workflow, or needed to resolve a substantive verification gap.
- When the user asks for "which skill should I use", start with this registry and choose one mode.
- Use `implement-feature` for requested research-tool development. Keep sample, measurement, and identification definitions tied to the supplied design; resolve missing result-defining choices before building. Ordinary estimation and figures use the analysis bridges.
