---
name: business-prereview
description: Review a business, accounting, finance, management, or economics draft before defense or submission. Use for master's theses (including MPAcc), student coaching, journal referee reports, prioritized revision plans, or a focused check of revisions.
---

# Business Paper Pre-Review (Thesis & Journal)

Manuscript target: $ARGUMENTS

Review the supplied draft for the author or supervisor. Give evidence and revision advice. Never invent findings, citations, or source locations. Leave manuscript edits to the author or a separate writing request. A pre-review is advisory.

## Scope

Establish the version, stage, research question, method, audience, materials available, and requested decision. Ask about the program or venue only if it changes the review. For a focused question, answer it directly. For a revision, start with [re-review](#re-review).

- **Thesis mode** covers master's theses only. Decline undergraduate thesis review. Apply the program's rules and any supplied committee brief. Use the [MPAcc rubric](references/mpacc_rubric.md) for MPAcc and related accounting theses or the [master's rubric](references/evaluation_framework.md) for other programs.
- **Journal mode** uses the [journal referee rubric](references/journal_referee_rubric.md) regardless of degree. Use its six contribution questions only when assessing the paper's contribution. Assess target-journal fit only when requested or part of an agreed submission review. Suggest alternative venues only on request.

Use numerical scores only when requested or required by a supplied form. Identify any default scale or weights. Leave unassessable items unscored. A high total cannot override an unresolved P0.

### MPAcc and teaching mode

Use `teaching` for a student's MPAcc self-review or an explicit coaching request. An MPAcc title alone does not trigger the exercise. Do not require it for faculty or journal reviews.

Before giving feedback, ask the student to answer three questions independently, in their own words. Reuse answers already supplied.

1. What is your most important finding, and where is the evidence for it?
2. Which part of the paper are you least confident about, and why?
3. Where, if anywhere, do you disagree with your advisor or a coauthor, and why?

In teaching mode, wait for the student's answers before sharing a diagnosis. Never suggest answers, rewrite them, or grade the student's agreement with the reviewer. Use them to guide follow-up while checking the draft independently.

**Response to the advisor.** After review, ask the student to respond to each supplied advisor comment in their own words. Keep advisor comments separate from review suggestions. The student explains what they accept, partly accept, or contest and why, cites evidence, and identifies the revised passage or explains why it should stand. Ask for the same independent judgment on substantive review suggestions, including an explanation of any rejected suggestion. Flag unanswered points. Never invent advisor comments or write the student's response.

## Evidence and evaluation

Read the manuscript, exhibits, notes, appendices, and relevant sources. Use project equivalents where available.

- Carry forward open audit issues and decision cards in `BUSINESS_RUN_PASSPORT.md`.
- Review each supplied appendix, including an Internet Appendix, for the same clarity as the paper. Check whether each section explains the purpose, sample and interpretation of its exhibits. A self-contained caption or note can supply that explanation.
- Check the method against `empirical-design/RESEARCH_DESIGN.md` (Phase 0) or `empirical-design/CASE_PROTOCOL.md`. For quantitative work, examine identification, variable construction, inference, and robustness. For cases, check triangulation, replication logic where relevant, and the chain from source to within-case explanation. Do not demand statistical representativeness.
- Compare the claims with `CLAIMS_FROM_EVIDENCE.md`, `BUSINESS_NUMBER_AUDIT.md`, and `SOURCE_CLAIM_AUDIT.md`. Flag claims above their evidence ceiling.
- Use [field referee checks](references/field-referee-checks.md) for journal reviews and relevant accounting or finance issues in theses. When assessing novelty, compare the draft with the actual nearest literature. Verify relevant studies from the literature map, a novelty check, or the sources themselves.

Mark a material uncertainty `EVIDENCE_GAP` beside the affected judgment. State what is missing and what would settle it. A missing suite file alone carries no penalty. Distinguish a required disclosure demonstrably absent from the draft from an appendix the reviewer could not inspect.

## Verify major findings before reporting

P0 blocks submission. P1 calls for a substantive improvement. P2 covers polish. Apply these priorities by consequence, without quotas for comments, strengths, or agents.

For every proposed P0 or P1 in either mode, run an independent verification pass before assigning final priority. When a fresh reviewer is available, give them the question and source locations without the proposed verdict. If working alone, repeat the check from the sources and label it a self-check. Never claim an independent reviewer participated unless one did.

Reopen the passage, relevant tables or figures and their notes, appendices, and cited evidence in the same version. Look for an explanation elsewhere, test the strongest counterexample to the criticism, and establish which conclusion would change. For numerical discrepancies, match samples, units, periods, and specifications first.

For each candidate, note the decision and the evidence behind it.

- `keep` a finding supported at the proposed severity.
- `downgrade` when a narrower problem remains, such as an explanation buried in a table note.
- `drop` a false alarm or a point already resolved in the draft.
- `merge` duplicates that share a cause and correction. Retain all affected locations and count the issue once.

Preserve unresolved `EVIDENCE_GAP` items even when dropping or merging a criticism. State what is still unknown and how to check it. Only supported findings enter the revision plan.

## Comments and revision plan

Locate each substantive or editorial comment by section, page or exhibit. Add a short searchable phrase copied exactly from the reviewed version when available. For a scan, figure or omission, identify the panel, cell or nearest heading. Never invent a quotation or rely on a line number alone.

Locate strengths as well. Explain the evidence, its consequence, and the smallest correction or check that would resolve the issue. Recommend additional analysis only when it answers a substantive question.

- **Thesis** — Use [committee comment patterns](references/comment_patterns.md) for the overall assessment, strengths, weaknesses, revision requests, and conditional recommendation (可送审 / 大修后送审 / 暂不建议送审). Use Chinese by default for Chinese programs.
- **Journal** — In the manuscript's language, briefly distinguish the question, claimed contribution, and supported result. Separate major comments from minor editorial notes. Give a readiness recommendation when requested, using the journal rubric.

For a full review or requested plan, give each item a priority, location, action, reason, completion check, and owning skill. Note dependencies, such as verifying the information date before rebuilding a variable, rerunning a model, and revising its interpretation.

| Issue | Route |
|---|---|
| Numbers or specifications | `business-number-audit` |
| Claim strength | `evidence-to-claim` |
| Citations, institutional facts, or case evidence | `business-claim-source-audit` |
| Contribution or novelty | `business-novelty-check` and `business-lit-review` |
| Identification, design, or case evidence chain | `empirical-design-plan` and the source audit where needed |
| Paper architecture | `business-paper-plan` |
| Prose or style | `business-paper-writing` |

Identify any external input needed. A full report may use `THESIS_PREREVIEW.md` or `JOURNAL_PREREVIEW.md`. Include scope, material gaps, verdict and conditions, comments, and the routed plan in the same report. For requested scores, give evidence and uncertainty by dimension.

## Re-review

Compare the revised passages and exhibits with the prior findings and completion checks. Recheck only the requested issues and affected claims, including downstream numbers and citations. Run separate number or source audits where needed or required by the project. Apply the same verification standard to new or disputed P0/P1 findings. Mark each reviewed issue resolved, partly resolved, or open with a location and reason. Carry forward outstanding blockers outside the requested scope.

Update Audit Status and Decision Cards if the project maintains a passport. An unresolved P0 blocks a submission-ready verdict. If a decisive fact remains unavailable, keep the recommendation conditional and identify the evidence needed.
