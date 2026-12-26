---
name: business-paper-writing
description: Draft or revise business, accounting, finance, management, and economics papers or individual sections. Use for manuscript writing, Cochrane/McCloskey/Shapiro-style guidance, and academic prose cleanup or humanizing while preserving evidence and author voice.
---

# Business Paper Writing

Writing target: $ARGUMENTS

## Purpose

Convert business research evidence into a journal-style manuscript while preserving claim discipline and table traceability.

## Inputs

Prefer:

1. `BUSINESS_PAPER_PLAN.md`
2. `CLAIMS_FROM_EVIDENCE.md`
3. `BUSINESS_NUMBER_AUDIT.md`
4. `SOURCE_CLAIM_AUDIT.md`
5. `AUTHOR_STYLE_PROFILE.md`
6. `empirical-design/RESEARCH_DESIGN.md`
7. `analysis/output/TABLE_INDEX.md`
8. `analysis/output/RESULTS_SUMMARY.md`
9. `BUSINESS_LIT_REVIEW.md`
10. `BUSINESS_RUN_PASSPORT.md`

If the user gives a specific section, load only the files needed for that section.

When the user or project explicitly selects an external writing model, use the optional writing-worker contract in `../shared-references/writing-principles.md` if its tools are configured. Pass the actual source material, supported claims, and requested files; check the returned prose against the design, estimates, citations, and author's voice. Otherwise write through the existing host workflow.

Read `../shared-references/business-style-calibration.md` when applying an author style profile. Read `../shared-references/writing-principles.md` before drafting or revising prose, especially when the draft feels generic, templated, or AI-shaped. Read `../shared-references/business-handoff-schemas.md` when an actual pipeline consumer requires those schemas; equivalent supplied evidence is sufficient for standalone writing.

## Workflow

### Step 1: Confirm Claim Ceiling

Before writing, establish the claim ceiling from the supplied design and results, using `CLAIMS_FROM_EVIDENCE.md` when available. Match verbs to evidence:

- descriptive: document, show, report
- associational: is associated with, is related to
- plausibly causal: increases, decreases, affects, only with stated design assumptions
- mechanism evidence: is consistent with, suggests, supports the mechanism

If `SOURCE_CLAIM_AUDIT.md` exists, fix or avoid any claim marked `MAJOR_DISTORTION`, `UNVERIFIABLE`, or `UNVERIFIABLE_ACCESS`. Otherwise verify the relevant claims against their sources while writing. Missing support is a substantive gap; a missing audit file alone is not. Produce separate source or number audits only when requested or required by the project's submission workflow. Route unresolved source verification to `business-claim-source-audit` when its focused workflow is needed.

When a passage needs supporting references, use `business-lit-review` in `reference_match` mode. Apply the shared `Literature Claim Matching` rules in `../shared-references/business-claim-source-audit.md` to the proposed citation and reuse verified matches without raising the project's claim ceiling.

If `AUTHOR_STYLE_PROFILE.md` exists, apply it after claim ceilings are set. Journal and discipline norms override personal style.

### Step 2: Apply Style Profile

For style learned from supplied writing samples, route to `business-author-style-profile` when the requested profile is missing. Apply only style choices that preserve clarity, evidence strength, and journal norms.

When the user selects Cochrane, McCloskey, or Shapiro guidance, or requests an economics-style first draft or alternative structure, read [economics writing craft](references/economics-writing-craft.md). This optional framework covers the whole manuscript; apply the requested parts without requiring a style-profile file or restructuring an existing paper unless asked.

For requested editing suggestions, humanizing, prose cleanup or a concrete recurring style issue, read [academic prose editing](references/academic-prose-editing.md), adapted from `econ-humanizer` and `econ-humanizer-plus`. Inspect patterns in context. Preserve meaning, uncertainty, numbers, citations and the author's voice.

### Step 3: Draft by Section

Use the business paper plan and any approved style profile:

- Abstract: question, setting, design, finding, contribution
- Introduction: gap, setting, design, results, contribution
- Background: institutional details that support identification and mechanism
- Hypotheses: theory channel and directional predictions
- Data: sources, sample, variable construction, attrition
- Research Design: equation, identification, fixed effects, clustering
- Results: table-first narrative with economic magnitude
- Robustness: compact, risk-driven checks
- Mechanisms: evidence consistent with the proposed channel
- Conclusion: contribution and limits

This list defines content coverage, not a paragraph template or section quota. Let the available evidence determine the order, length, and number of rhetorical moves. Do not manufacture a mechanism, implication, or contribution category to fill the list.

When writing identification or result interpretation, read [empirical reporting](references/empirical-reporting.md) for method-specific scope and economic-magnitude conventions. Preserve the existing author style and include only content that helps interpret the actual result.

### Step 4: Table Traceability

Every numeric statement must point to a table, figure, or output file.

If a planned claim lacks a table:

```latex
<!-- DATA_NEEDED: describe the missing table or empirical check -->
```

### Step 5: Referee Pass

Before finalizing, scan for:

- causal overstatement
- weak construct validity
- vague economic magnitude
- missing sample-construction detail
- unsupported mechanism language
- related-work overclaim
- claims of consensus (“widely believed”, “学界普遍认为”). Cite evidence for the breadth of agreement or narrow the statement to the specific studies or assumption the sources support.
- source claims with unresolved source-audit issues
- manufactured contrasts such as "not X, but Y" or `不是……而是……` when X is not a real interpretation or claim that the paper must reject
- repeated background -> gap -> contribution -> generic implication scaffolds across paragraphs
- automatic "first, second, finally," "on the one hand/on the other hand," rule-of-three, or paired theoretical/practical contribution structures without distinct supporting content
- defensive wording, per the scan list in `../shared-references/business-confident-prose.md`: stacked hedges, per-paragraph caveats outside the limits discussion, self-defence ("we do not claim", "our goal is merely"), reviewer-facing prebuttals that apologize for the sample, setting, or design

When reporting a style finding, quote the exact sentence or paragraph and explain which contrast or scaffold lacks substantive support. If the affirmative claim stands after removing the setup, state it directly. Base any proposed edit on the paper's claim, evidence or boundary. Do not replace one stock phrase with another.

For a full final draft, read all figure captions, table titles and notes separately after the last edits, including the appendix. Check spelling, definitions, units and values against the exhibits. Use consistent spelling and hyphenation for the same term in the same role (e.g. `non-GAAP`).

For LaTeX, follow the journal's citation package. With natbib, use `\citet` when the author fills a grammatical role and `\citep` for a removable parenthetical citation. Read the sentence without the parenthesis, inspect rendered spacing and check for duplicate keys or duplicate works in the bibliography. Distinguish working papers from published versions.

For submission preparation, compare the portal's plain-text abstract, symbols and links with the final PDF and flag leftover commands. When preparing a blind review or public source package, exclude private comments, tracked changes and obsolete files from the delivery copy. Check metadata and apply the venue's anonymity rules. Preserve required credits and leave the working originals intact. Mark unavailable files or portal fields unchecked.

## Output

For suggestions only, leave the manuscript unchanged and return the necessary edits with reasons. For direct edits, update only the requested sections. Use the existing ARIS LaTeX conventions in `paper/` for full manuscript generation.

## Rules

- For local tasks, complete only the requested stage and mark downstream gaps as next-stage inputs.
- Prefer concise, direct journal prose.
- Keep tables and claims synchronized.
- Preserve null or mixed findings.
- State assumptions in the design section.
- Use `DATA_NEEDED` comments for genuine gaps.
- Use `SOURCE_NEEDED` comments for citation or source support gaps.

### Confident prose, honest limits

Apply `../shared-references/business-confident-prose.md` whenever drafting or revising prose — that contract is binding, not advisory. In short: calibrate each claim to the evidence, then state it directly; generic caveats live only in the limits paragraph of the Conclusion; no "we do not claim X" self-defence or reviewer-facing prebuttals; tone edits never alter facts, numbers, scope, or citations, and never hide null or mixed findings.
