---
name: data-analysis-bridge
description: Convert an empirical design plan into analysis scripts and reproducible outputs for business, accounting, finance, management, and economics papers. Use when the user has data or a research design and needs R, Stata, or Python code, cleaning scripts, regression tables, event-study plots, robustness execution, or a business replacement for experiment-bridge.
---

# Data Analysis Bridge

Plan or data context: $ARGUMENTS

## Purpose

Bridge empirical design to executable analysis. Produce reproducible code, logs, and paper-ready tables.

## Replication and round history

For an empirical run, record the question before estimation and append all specifications, failures, data/code versions and output links to the existing log. Follow [replication and number provenance](references/replication.md) for results entering a paper, a replication package, or `replication-check`. In that mode, rerun the supplied workflow in a clean authorized copy, verify expected outputs and compare them with the manuscript. Report the data scope and unresolved discrepancies. Do not revise the original package during the check.

## Defaults

- Use `r-analysis-bridge` when the project already uses `.R`, `.Rmd`, `.qmd`, `.rds`, tidyverse, `fixest`, or the user asks for R. Prefer R when the project has no existing language.
- Use `stata-analysis-bridge` when the project already uses `.do` files, `.dta` files, Stata table shells, or the user asks for Stata.
- Use Python estimation when the project already estimates in Python or the user selects it. Python-specific parsing or text preprocessing can feed the existing R analysis; it does not justify migrating estimation away from `fixest`.

For ordinary implementation, read [Python panels](references/python-panel.md) when Python estimation is selected, [empirical figures](references/empirical-figures.md) when producing a research figure, and the selected section of [design-specific diagnostics](../shared-references/business-empirical-diagnostics.md) when the analysis uses DiD, IV, RD, or a finance event study. Route text-variable construction to `business-text-measures` when its measurement workflow is needed.

For CSV/TSV panel exports (including `.gz` or CSMAR/CNRDS files with a metadata description row), the optional [panel structure checker](scripts/check_panel_structure.py) checks `(unit, time)` key uniqueness, blank identifiers, singleton shares among units and unique observations, internal period gaps, minimum observations per unit, and balance before estimation. Singleton units provide no within-unit variation. Check the estimation sample for actual exclusions.

Resolve the skill directory via [helper resolution](../shared-references/business-helper-resolution.md), then run `python3 "$ANALYSIS_SKILL_DIR/scripts/check_panel_structure.py" data/final/panel.csv --unit firm_id --time year` (add `--skip-after-header 1` for a vendor description row, `--time-step 1` for annual integer continuity, `--min-t N` for a per-unit minimum, or `--require-balanced` when the design requires a balanced panel). For `.rds`, `.parquet`, or `.dta` panels, run the equivalent key, singleton, and gap checks inside R or Stata.

## Inputs

Read:

1. `empirical-design/RESEARCH_DESIGN.md`
2. `empirical-design/DATA_PLAN.md`
3. `empirical-design/TABLE_SHELLS.md`
4. existing scripts and data dictionaries
5. raw or derived data folders if available
6. `BUSINESS_RUN_PASSPORT.md` when present

## Workflow

### Phase 1: Inventory

Map:

- raw data files
- derived data files
- code already present
- variable dictionaries
- merge keys
- sample filters
- missing data patterns

### Phase 2: Build Reproducible Structure

If R is selected, route execution through `r-analysis-bridge` and use its `R/`, `logs/`, `tables/`, `figures/`, and `data/` layout. If Stata is selected, route execution through `stata-analysis-bridge` and use its `do/`, `logs/`, `tables/`, `figures/`, and `data/` layout. For Python, use or create:

```text
analysis/
  00_setup.*
  01_build_sample.*
  02_variables.*
  03_descriptives.*
  04_main_results.*
  05_robustness.*
  06_mechanism_heterogeneity.*
  output/
    tables/
    figures/
    logs/
```

### Phase 3: Implement Analyses

Implement:

- sample construction with row counts after each filter
- variable construction with validation checks
- main specifications from `TABLE_SHELLS.md`
- standard errors and clustering as specified
- robustness and placebo analyses
- table export to CSV, LaTeX, and Markdown when practical
- diagnostic plots for event studies or distributions

### Phase 4: Verify Outputs

Check:

- row counts match sample plan
- fixed effects and clustering match design
- signs and magnitudes are plausible
- table columns match shell labels
- every reported number traces to an output file

When the backend is R or Stata, run `business-number-audit` after manuscript text or result prose exists.

### Phase 5: Document

Write:

- `analysis/ANALYSIS_LOG.md`
- `analysis/output/TABLE_INDEX.md`
- `analysis/output/RESULTS_SUMMARY.md`
- update `BUSINESS_RUN_PASSPORT.md` through `business-run-passport` when writing is allowed

## Rules

- For local tasks, complete only the requested stage and mark downstream gaps as next-stage inputs.
- Never overwrite raw data.
- Keep all filters auditable.
- Report sample attrition explicitly.
- Preserve failed or null results in logs.
- Flag data access gaps instead of fabricating placeholder outputs.
- Record analysis backend and output hashes in the Business Run Passport when the run becomes a paper input.
