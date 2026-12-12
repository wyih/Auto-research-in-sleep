---
name: business-research-suite
description: Use when the user wants one entry point for business, accounting, finance, management, or economics research workflows, asks which business research skill to use, wants an end-to-end empirical paper route, or needs feasibility, gate, QA, scope-down, or STOP decisions calibrated before expensive research work.
---

# Business Research Suite

Request: $ARGUMENTS

## Purpose

Route business-school research work to the right focused skill while keeping the project passport, handoff schemas, and audit gates synchronized.

## Default Mode: Light Router

Default to a small-context route decision. Identify the current stage, then load one focused skill body. Load shared references only after the focused skill needs them.

Full-pipeline mode requires explicit user wording such as `full pipeline`, `end-to-end`, `all stages`, or `from topic to paper`.

## First Reads

Read these only as needed:

- `../shared-references/business-mode-registry.md` for mode routing
- `../shared-references/business-run-passport.md` when a project has no `BUSINESS_RUN_PASSPORT.md`
- `../shared-references/business-handoff-schemas.md` before handing artifacts between skills
- `../shared-references/business-feasibility-gates.md` before freezing any go/no-go threshold, starting high-cost acquisition, or declaring a branch or project STOP

## Routing

Use the most specific mode:

- broad topic or uncertain RQ: `business-idea-creator`
- literature discovery map or verified-card cross-paper synthesis: `business-lit-review`
- supporting references for a specific manuscript sentence or paragraph: `business-lit-review` in `reference_match` mode
- missing paper PDF or protected publisher access: `fulltext-acquire`, then resume the requested reading or pipeline mode with the verified PDF or access gap
- deep-read and study an external paper (question, design, measures, identification critique, reusable variable/data dictionary, and follow-up research angles): `method-harvest` in `study` mode
- an answer about a specific table, method, measure, sample, or result: `method-harvest` in `focused_note` mode; use `method_card` when a pipeline consumer or the user requests a formal method card
- novelty and closest-paper delta: `business-novelty-check`
- design, sample, variables, models, table shells, feasibility, or gate calibration; first-level method routing (archival, experiment, survey, field, case study, design science, normative); case-study design and protocols: `empirical-design-plan`
- public or licensed data under Kimi Code CLI (Wind, S&P, SEC EDGAR, Yahoo Finance, China NBS, FRED/IMF/World Bank macro, Tianyancha registry, Chinese standards/law, arXiv/Scholar, Xinhua/Caixin news): `kimi-datasource` plugin via `mcp__plugin-kimi-datasource_data__*`
- WRDS data through the default R/Postgres path: `wrds-query-bridge`
- WRDS SAS Cloud after a recorded escalation condition or explicit SAS request: `wrds-sas-cloud`
- CSMAR or CNRDS variable resolution and minimal portal export: `cn-data-bridge`
- public SEC filings/XBRL or official macro series: `business-public-data`
- financial/disclosure text measure construction and validation: `business-text-measures`
- independent rerun of an existing paper package and comparison to its manuscript: `data-analysis-bridge` in `replication-check` mode
- backend-neutral analysis coordination or empirical figures: `data-analysis-bridge`
- build or extend a research utility: `research-implement-feature` in the optional `implement-feature` branch
- R analysis: `r-analysis-bridge`
- Stata analysis: `stata-analysis-bridge`
- standalone academic results Word document: `results-to-docx`
- result interpretation: `evidence-to-claim`
- project spine and reproducibility state: `business-run-passport`
- manuscript number QA: `business-number-audit`
- source and citation claim QA: `business-claim-source-audit`
- requested `.bib` author, year, venue, or identifier verification: optional `citation-crosscheck`
- paper architecture: `business-paper-plan`
- author voice calibration: `business-author-style-profile`
- paper drafting or revision: `business-paper-writing`
- pre-review of a draft before defense or journal submission, including a supervisor's request for a student's draft: `business-prereview` in thesis or journal mode
- research presentations, discussant decks, or speaker scripts: `business-research-talk`
- response to reviewers: `business-rebuttal`
- staged end-to-end run: `business-research-pipeline`

Use `implement-feature` for a requested tool such as an annual-report parser, entity matcher, or variable-construction module. Use the supplied research design for sample, measurement, and identification choices; resolve missing definitions that change a result's meaning before coding. Ordinary estimation and figures use the analysis bridges. Complete this branch when the requested tool runs on representative inputs, its relevant checks pass, and consequential implementation choices are recorded.

Use `citation-crosscheck` for requested bibliographic field checks or a concrete metadata discrepancy. Compare the local `.bib` against independently retrieved records and retain the field-level evidence. Use publisher, Crossref, or verified working-paper records for business research, distinguishing working-paper and published versions. Evaluate whether a citation supports the manuscript claim through `business-claim-source-audit`. This is an optional branch; complete it when the requested entries have verified comparisons or specific access gaps.

## Workflow

For a standalone `reference_match`, `study`, or `focused_note` request, return the focused result without creating or updating a project passport or producing pipeline artifacts by default.

1. Identify the user's current material state: topic, literature, idea, design, data, results, draft, reviews.
2. Select the single next stage and load one focused skill body. Use `browser-session-bridge` only as the internal transport for a protected-site skill; do not route a research request there when a more specific producer owns the artifact.
3. For project workflows, create or update `BUSINESS_RUN_PASSPORT.md` when working inside a project directory and writing is allowed.
4. Before a frozen gate or expensive data build, require `empirical-design/FEASIBILITY_AND_GATE_CALIBRATION.md`: closest-study sample benchmarks, claim ladder, representative pilot, best-case upper bound, gate classes, fallback routes, and bounded QA plan.
5. Use `../shared-references/business-handoff-schemas.md` to mark missing required fields as `HANDOFF_INCOMPLETE` after the focused skill needs a handoff.
6. Route to `business-research-pipeline` only for explicit full-pipeline requests.
7. Before submission-facing writing, require both `BUSINESS_NUMBER_AUDIT.md` and `SOURCE_CLAIM_AUDIT.md`.

## Output

For routing-only requests, return:

```markdown
# Business Research Suite Routing

## Recommended Mode
## Skill To Use
## Required Inputs
## Expected Output
## Gate Before Next Stage
```

For project work, update the passport and then run the selected skill.

## Rules

- Keep ML/GPU workflow skills out of the route unless the business paper truly uses predictive modeling.
- Prefer one focused skill over the full pipeline when the user asks for a specific stage.
- Do not skip from literature metadata to method claims: acquire identity-matched fulltext, then run `method-harvest`.
- After multiple method cards exist, route back to `business-lit-review` in `fulltext_synthesis` mode; do not hand a stack of per-paper summaries directly to idea generation or writing.
- Do not skip from a data plan to analysis: resolve and land each required WRDS/CSMAR/CNRDS extract first, or record a concrete access gap.
- Use R/Postgres as the default WRDS route; use SAS only after the policy gate or an explicit user request.
- Treat audit gates as project evidence, not prose polish.
- Mark missing literature, citations, tables, or results as gaps.
- Do not invent hard thresholds from round numbers or general caution. Calibrate them to verified closest-study samples, power/MDE or precision, measurement standards, or identification logic; otherwise treat them as quality targets.
- A failed flagship gate stops that branch, not the project. Test the predeclared claim ladder before `terminal_stop`; `not_evaluable` is not `fail`.
- Run a small representative end-to-end feasibility pilot and best-case gate arithmetic before bulk acquisition. Stop or redesign early when the branch cannot mathematically reach its threshold.
- Add QA only when its pass or failure can change a research decision or protect a material handoff. Do not let packaging QA recursively generate more packaging QA.
- Report checkpoints in plain language: goal, what changed, why it matters, current decision, and smallest next action. Put hashes and receipt mechanics in artifacts unless they are the disputed issue.
