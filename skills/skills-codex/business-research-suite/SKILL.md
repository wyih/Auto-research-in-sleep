---
name: business-research-suite
description: Choose and run the next stage of business, accounting, finance, management, or economics research. Use for workflow routing or an explicitly requested end-to-end research pipeline.
---

# Business Research Suite

Identify the user's material state and requested outcome, then load the focused skill for the next necessary stage. Routing alone does not require project files or a full pipeline.

## Routes

- Topic or research question: `business-idea-creator`
- Literature discovery or cross-paper synthesis: `business-lit-review`
- Supporting references for a specific manuscript sentence or paragraph: `business-lit-review` in `reference_match` mode
- Missing paper or publisher access: `fulltext-acquire`, then resume the requested reading or pipeline mode with the verified PDF or access gap
- Deep-read and study an external paper: `method-harvest` in `study` mode
- An answer about a specific table, method, measure, sample, or result: `method-harvest` in `focused_note` mode; use `method_card` when a pipeline consumer or the user requests a formal method card
- Novelty and closest-paper comparison: `business-novelty-check`
- Research design or feasibility: `empirical-design-plan`
- WRDS: `wrds-query-bridge` using R/Postgres by default; `wrds-sas-cloud` only after a documented escalation or explicit SAS request
- CSMAR/CNRDS variable resolution or export: `cn-data-bridge`
- Licensed/public data through Kimi Code: the `kimi-datasource` plugin when available
- Public SEC filings/XBRL or official macro series: `business-public-data`
- Financial/disclosure text measures and construct validation: `business-text-measures`
- Analysis or empirical figures: `data-analysis-bridge`, `r-analysis-bridge`, or `stata-analysis-bridge`
- Build or extend a research utility: `research-implement-feature` in the optional `implement-feature` branch
- Explain how an analysis change affects samples and results: `data-analysis-bridge` in `explain-change` mode
- Independently audit empirical code for correctness: `data-analysis-bridge` in `audit-code` mode
- Reproduce an empirical paper from its supplied code and compare outputs to the manuscript: `data-analysis-bridge` in `replication-check`
- Independently reimplement a key analysis from its specification: `data-analysis-bridge` in `independent-check` mode
- Standalone results Word document: `results-to-docx`
- Interpretation: `evidence-to-claim`
- Paper structure, voice, or writing: `business-paper-plan`, `business-author-style-profile`, or `business-paper-writing`
- Research presentations, discussant decks, or speaker scripts: `business-research-talk`
- Pre-review before defense or submission, including a supervisor's request for a student's draft: `business-prereview`
- Response to reviewers: `business-rebuttal`
- Requested number/source audits: `business-number-audit` or `business-claim-source-audit`
- Requested `.bib` author, year, venue, or identifier verification: optional `citation-crosscheck`
- Project continuity: `business-run-passport`
- Explicit end-to-end work: `business-research-pipeline`

Use `implement-feature` for a requested tool such as an annual-report parser, entity matcher, or variable-construction module. Use the supplied research design for sample, measurement, and identification choices; resolve missing definitions that change a result's meaning before coding. Ordinary estimation and figures use the analysis bridges. Complete this branch when the requested tool runs on representative inputs, its relevant checks pass, and consequential implementation choices are recorded.

Use `citation-crosscheck` for requested bibliographic field checks or a concrete metadata discrepancy. Compare the local `.bib` against independently retrieved records and retain the field-level evidence. Use publisher, Crossref, or verified working-paper records for business research, distinguishing working-paper and published versions. Evaluate whether a citation supports the manuscript claim through `business-claim-source-audit`. This is an optional branch; complete it when the requested entries have verified comparisons or specific access gaps.

Check that the focused skill is available before routing. If a listed skill is absent, complete the requested standalone work with available capabilities when possible; do not pretend the missing workflow ran. Report the specific gap only when a required method, access path, or downstream contract cannot be satisfied. Read [the mode registry](../shared-references/business-mode-registry.md) only when selection remains unclear.

## Project records and handoffs

Use the existing project workflow. Maintain `BUSINESS_RUN_PASSPORT.md` when that project already uses it, the user requests it, or an actual downstream stage needs it; directory access alone is not a reason to create it.

Read [handoff schemas](../shared-references/business-handoff-schemas.md) when producing artifacts for a consumer that requires them. Mark material missing fields rather than treating a light standalone result as pipeline-ready.

Check submission-facing numbers and source support. Produce separate `BUSINESS_NUMBER_AUDIT.md` and `SOURCE_CLAIM_AUDIT.md` files only when requested or required by the project's submission workflow.

## Research decisions

- Do not infer detailed methods from metadata or abstracts. Acquire the necessary fulltext, then extract supported details.
- Keep `browser-session-bridge` as transport for the protected-site producer, not the top-level research task.
- Before analysis, land the required data or identify the concrete access gap.
- Before expensive acquisition or adopting a hard go/no-go threshold, use a representative feasibility pilot and closest-study evidence, power/precision, measurement standards, or identification logic. Read [feasibility guidance](../shared-references/business-feasibility-gates.md) when that decision needs calibration; record it in the project's existing design artifact unless a specific file is required.
- A failed research branch does not by itself invalidate the project. Consider supported scope reductions; distinguish missing evidence from a failed test.
- Add QA only when it can change a research decision or protect a material handoff. Stop once the requested stage and its necessary evidence are complete.

For routing-only requests, state the selected skill, any blocking input, and expected result concisely. For an execution request, continue with the selected stage.
