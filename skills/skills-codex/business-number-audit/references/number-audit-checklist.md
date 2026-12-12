# Number Audit Checklist

## Automated Check

Run `scripts/verify_numbers.py` against the main manuscript and review unmatched prose numbers. The default screen searches `.log` and `.txt` logs, `.tex` and `.csv` tables, and `analysis/output/*.md`. It skips years, zero and most small positive integers. Named CSV entries stay out of that search.

### Trace a named number

Use the analysis-generated UTF-8 `in_text_numbers.csv` in `output/tables/`, `analysis/output/tables/` or `tables/`. A minimal example follows.

```csv
name,value,source
n_obs,200,code/02_analysis/01_main_model.R
treated_estimate,0.439,code/02_analysis/01_main_model.R
```

- Use a unique, case-sensitive name across all three locations. Start with a letter, digit or underscore. Dots and hyphens are also allowed after the first character.
- Supply a finite numeric value at manuscript precision. The trace compares decimals exactly, including sign and percent units. It applies no automatic rounding or scaling.
- Give the project-relative path to the generating script or supporting output. A missing, empty, external or self-referencing source blocks the check. A newer source signals possible staleness. Check the run and regenerate the CSV when needed. Timestamps alone cannot establish which run generated a value.

For a text line 7 containing “In 2021, the sample of 200 firms yielded an estimate of 0.439”, use `--claim n_obs=7:2 --claim treated_estimate=7:3`. Count **all** numeric tokens in the remaining prose, including years and small numbers. The checker skips fenced code, common TeX citation commands and tabular blocks. Use a separate occurrence for each claim.

For `.docx`, count top-level body paragraphs, including blank paragraphs. The reader joins formatting runs and skips tables, headers, footers, notes and text boxes. Review those separately. For complex fields or pending revisions, use a clean final copy or export the intended prose to plain text and check the exported line numbers.

Exit 0 means the selected checks passed. Exit 1 flags CSV issues, failed traces or unmatched screen numbers. `--allow-unmatched` waives only the last category. Exit 2 indicates a command, manuscript or report I/O error. Always inspect the source and specification before clearing a claim. The checker never runs analysis code.

## Manual Trace

For each numeric claim:

- locate the exact source table, figure, log, or result summary
- compare rounded values
- compare dependent variable, treatment, controls, fixed effects, clustering, and sample
- confirm the reported economic magnitude uses the right scale
- confirm signs and units are described correctly

## Specification Consistency

Flag mismatches between manuscript and code:

- sample period
- observation unit
- treatment timing
- fixed effects
- clustering level
- control set
- event window
- winsorization or outlier handling
- merge restrictions or attrition

## Claim Discipline

Numerical agreement does not clear conceptual issues. Keep an issue open when:

- the result is based on a shared denominator
- an outcome is a complement or residual component
- the analysis has no usable counterfactual for a causal claim
- pre-trends, balance, or first-stage diagnostics fail
- the sample support is too thin for the stated claim

## Gate Labels

- `GATE1: PASS`: text, numbers, and implemented specifications match.
- `GATE1: REOPEN_TEXT`: outputs are usable, but the manuscript needs correction.
- `GATE1: REOPEN_ANALYSIS`: code or generated empirical outputs must change.
