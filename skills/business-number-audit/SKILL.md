---
name: business-number-audit
description: Audit manuscript numbers, regression claims, samples, fixed effects, clustering, controls, tables, figures, and logs for business, accounting, finance, management, and economics papers. Use before paper writing completion, revisions, submission, or response letters when empirical outputs must match the text.
---

# Business Number Audit

Audit target: $ARGUMENTS

## Purpose

Verify that paper claims match the empirical outputs on disk. This is the replication and number QA gate for the business research workflow. Run `business-claim-source-audit` as the companion gate when the draft contains citation-supported, institutional, literature, causal, or mechanism claims.

For case-study projects this skill narrows to factual-numeric consistency: dates, amounts, counts, quoted figures, and event sequences in the case narrative must match the case database and source documents. The specification audit (Step 3) does not apply; evidence-chain verification of case claims belongs to `business-claim-source-audit`.

## Inputs

Read what exists:

1. manuscript files in `paper/` such as `.tex`, `.md`, `.qmd`, or `.docx`
2. `analysis/output/RESULTS_SUMMARY.md`
3. `analysis/output/TABLE_INDEX.md`
4. `empirical-design/RESEARCH_DESIGN.md`
5. `empirical-design/TABLE_SHELLS.md`
6. Stata, R, or Python logs under `logs/`, `analysis/output/logs/`, or `output/logs/`
7. tables and any `in_text_numbers.csv` under `tables/`, `analysis/output/tables/`, or `output/tables/`
8. `audit_issue_ledger.md` if present
9. `SOURCE_CLAIM_AUDIT.md` if source-claim audit already exists

Read `references/number-audit-checklist.md` when the audit is high-stakes or the paper is near submission. Read `../shared-references/business-helper-resolution.md` before invoking the checker outside the ARIS repository.

## Workflow

### Step 1: Run Automated Number Extraction

Screen the manuscript for numbers that need review. The checker searches tables, logs and Suite summaries using relative tolerance (default 0.02) and scale conversions. A match is only a candidate.

```bash
python3 "$NUMBER_AUDIT_SKILL_DIR/scripts/verify_numbers.py" \
  --project . \
  --paper paper/main.tex
```

When the analysis exports `in_text_numbers.csv`, trace important numbers to specific rows by name. For example, if the sample size appears in Word body paragraph 1 and the estimate in paragraph 2, run

```bash
python3 "$NUMBER_AUDIT_SKILL_DIR/scripts/verify_numbers.py" \
  --project . --paper paper/main.docx \
  --claim n_obs=1 --claim treated_estimate=2
```

`--claim NAME=LINE[:INDEX]` checks only the selected occurrences. Count text lines or Word body paragraphs from 1, including blank ones. If several numbers appear together, use their position, e.g. `--claim treated_estimate=2:3` for the third number in paragraph 2. Check the context after edits.

Both modes validate every discovered `in_text_numbers.csv`. Read [the checklist](references/number-audit-checklist.md) for the `name,value,source` contract, Word coverage and exit codes. Use `--output` for a separate Markdown report. It replaces the destination file. Incorporate findings into `BUSINESS_NUMBER_AUDIT.md` alongside the manual checks.

### Step 2: Manual Claim Trace

For every empirical claim, statistic, coefficient, standard error, p-value, sample size, and economic magnitude in the manuscript:

- identify the source table, figure, log, or result summary
- confirm the number matches after rounding
- confirm the manuscript describes the same dependent variable, sample, treatment, controls, fixed effects, and clustering
- confirm null, mixed, and fragile findings are not presented as stronger than the outputs support

After an edit on either side, trace repeated numbers, variable names and exhibit labels in both directions between the main text and any appendix (including a separate Internet Appendix). Check against the underlying output or case record. Preserve differences explained by distinct samples or specifications. Log unavailable material as unchecked.

### Step 3: Specification Audit

Check:

- sample restrictions in prose vs code
- fixed effects in prose vs code
- clustering in prose vs code
- controls in prose vs code
- event windows and treatment timing
- dropped observations and merge attrition
- omitted variables or empty cells in logs
- figure labels and table captions
- each cross-reference between the manuscript and appendices in the final version. Follow it to the intended section, table, panel or column and verify the specification there, even when the number still resolves.

### Step 4: Update The Ledger

Create or update `audit_issue_ledger.md` with:

```markdown
| Issue ID | First Raised In | Category | Severity | Blocking Until | Status | Notes |
```

Use `Severity = BLOCKING` for any issue that makes a headline claim numerically wrong, unsupported by the cited output, or inconsistent with the implemented specification.

### Step 5: Fix Or Route

- Fix paper text directly when the correct number or label is clear from existing outputs.
- Return to `stata-analysis-bridge` or `data-analysis-bridge` when code or generated outputs must change.
- Return to `evidence-to-claim` when the number is correct but the claim is too strong.
- Return to `business-claim-source-audit` when the number is correct but source, literature, or institutional support remains unresolved.

## Output

Write or update `BUSINESS_NUMBER_AUDIT.md`:

```markdown
# Business Number Audit

## Gate
GATE1: PASS | REOPEN_TEXT | REOPEN_ANALYSIS

## Automated Number Check
## Claim Trace Table
| Manuscript Claim | Source Output | Match | Issue | Fix |

## Specification Mismatches
## Issues Added To Ledger
## Direct Fixes Made
## Required Follow-Up
```

## Rules

- For local tasks, complete only the requested stage and mark downstream gaps as next-stage inputs.
- Matching numbers are necessary; they do not by themselves validate causal or theoretical claims.
- Keep conceptual claim ceilings in `CLAIMS_FROM_EVIDENCE.md` open unless the underlying issue is resolved.
- Keep source-support verdicts in `SOURCE_CLAIM_AUDIT.md` separate from numeric matching.
- Preserve audit issues in the ledger until they are explicitly resolved, reframed, or dropped.
- Do not delete inconvenient null results or failed robustness checks.
