---
name: business-novelty-check
description: Check novelty for business, accounting, finance, management, and economics research ideas against published papers, working papers, SSRN, NBER, RePEc, journal pages, and closely related constructs. Use before committing to a business research question or paper framing.
---

# Business Novelty Check

Idea or draft: $ARGUMENTS

## Purpose

Assess whether a business-school research idea has a credible contribution after accounting for journal articles, working papers, title variants, and overlapping constructs.

## Workflow

Read `BUSINESS_RUN_PASSPORT.md` when present. Read `../shared-references/business-handoff-schemas.md` when this novelty check feeds the pipeline.

### Step 1: Parse the Idea

Extract:

- research question
- proposed mechanism
- setting and sample
- treatment or key independent variable
- outcome variables
- identification strategy
- target field and journal conversation

### Step 2: Search Close Substitutes

Follow the [shared literature search](../shared-references/business-literature-search.md) even for a standalone check. Record the original comparison and the evidence that would rule out the proposed contribution. Expand field terminology, search across sources, relax incidental constraints when matches are sparse, and follow both references and later citations of promising seeds.

For Chinese institutions or Chinese scholarship, run its Chinese literature discovery section within scope. Report the actual CNKI route and outcome separately from independent Chinese indexes, journal sites and thesis repositories. Explain how any missing coverage affects the verdict.

Start with exact and near-exact combinations:

- treatment + outcome
- setting + construct
- data source + method
- mechanism + journal field
- author/title variants from SSRN and NBER

Run the separate review and theory searches in the shared procedure. For each main comparison, check what has been predicted, tested and synthesized. Reuse a literature map when available and fill its gaps. Call `business-lit-review` for broader discovery when helpful.

Challenge the provisional contribution with a fresh search that omits seed titles, authors and distinctive sample filters. Use a different vocabulary or disciplinary index. Look specifically for work that would erase or narrow the remaining difference. Stay within explicit user limits. Record what this pass changed and reopen any line where new evidence matters.

### Step 3: Classify Overlap

Compare the actual contrast, unit, outcome, timing and mechanism against the original idea. Record where the evidence was checked and what remains unknown. Keep studies found under relaxed criteria visible even if they address only part of the question. For each close paper, classify:

- `same_question_same_design`
- `same_question_different_design`
- `same_setting_different_question`
- `same_construct_different_outcome`
- `same_mechanism_different_context`
- `adjacent_only`

Rank by substantive overlap and evidence quality. Explain why the closest studies are closer than other candidates, including any supplied examples. When different papers cover different parts, identify what they jointly establish and which comparison remains untested. Do not infer a contribution solely from the absence of one paper combining every feature.

### Step 4: Decide Novelty

Apply the following rules in order. Return one verdict for the proposed claim.

1. A verified study that already makes the central claim supports `blocked` even if other searches remain incomplete. Show the decisive evidence and report remaining gaps.
2. Otherwise return `uncertain` if coverage is insufficient or a material gap could change the verdict. This includes an empty search, no verifiable comparison, a restricted corpus used to infer field-wide novelty, missing search steps or an unresolved close substitute. A review's call for more research does not establish that the question remains open. State what would resolve it.
3. Only with adequate coverage, compare the remaining contribution with verified closest studies. Require a concrete, meaningful difference for `clear`. A new combination of filters alone cannot justify it.

Verdicts:

- `clear`: a meaningful contribution remains
- `narrow`: contribution exists but must be framed tightly
- `crowded`: several close papers force a design or theory pivot
- `blocked`: a close paper already makes the central claim
- `uncertain`: search coverage or evidence is insufficient for a reliable judgment

## Output

Use:

```markdown
# Business Novelty Check

## Verdict
State the claim, the most consequential prior evidence and what contribution, if any, remains.

## Closest Papers
| Paper / Version | Status | Overlap Type | What It Already Does | Remaining Delta | Evidence Location |
|---|---|---|---|---|---|

## Theory and Reviews
Name the relevant theoretical papers and reviews with a source link and their implications for the claim. Distinguish predictions, research agendas and empirical tests. If none were verified, report the routes checked and open leads.

## Search Coverage
| Research line | Closest evidence or gap | Effect on novelty | Stopping reason or next search |
|---|---|---|---|

Summarize scope and date, terminology, queries by source, relaxed constraints, backward and forward trails, version checks and the fresh search's effect. Keep the main report selective. Put long query logs and supporting leads in an appendix when useful.

## Safe Framing

## Risky Framing to Avoid

## Search Gaps

## Recommended Next Step
```

## Rules

- For local tasks, complete only the requested stage and mark downstream gaps as next-stage inputs.
- Include working papers in the novelty judgment.
- Check title variants against the underlying study before merging records. Shared authors alone do not establish identity.
- Distinguish setting novelty from theoretical novelty.
- Preserve uncertainty when full PDFs or appendices are inaccessible.
- Recommend a pivot when the remaining delta is a footnote.
- Update the Business Run Passport through `business-run-passport` when the novelty verdict changes the project route.
