---
name: data-analysis-bridge
description: Implement empirical business research in R, Stata, or Python; explain how code changes affect samples and results; independently audit empirical code; or reimplement a key analysis from its specification for verification.
---

# Data Analysis Bridge

Plan or data context: $ARGUMENTS

## Purpose

Bridge empirical design to executable analysis. Produce reproducible code, logs, and paper-ready tables.

Use the supplied design, data, and existing project layout. Implement the requested analyses and necessary diagnostics; the full layout and artifact names below are conventions for a complete analysis project, not prerequisites for a local task.

## Select The Mode

Choose from the user's request before inventorying project files. Load only the selected reference; the implementation workflow below applies to ordinary analysis work.

| Mode | Trigger | Guidance and completion condition |
|---|---|---|
| `explain-change` | Explain what an analysis revision changed and whether results moved | Read [change impact](references/explain-change.md). Trace the change through sample, estimates, and claims, distinguishing measured differences from effects not yet verified. |
| `audit-code` | Check empirical code for correctness, including changes to an existing analysis | Read [empirical code audit](references/audit-code.md). Return evidence-backed findings after independent review and verification of material findings. |
| `independent-check` | Independently reproduce a selected table, variable, or sample construction from the design | Read [independent implementation](references/independent-check.md). Preserve a separate implementation, compare outputs on aligned definitions, and report agreement or unresolved discrepancies. |

An explicit mode name is optional. These modes are available on request or when a concrete verification question requires them; they are not mandatory stages after each run. Explanations and audits do not themselves authorize changes to the analysis. If the user already requested fixes, verify the findings and make those fixes within that scope.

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

Read available files or their project equivalents:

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

Route R execution through `r-analysis-bridge` and Stata execution through `stata-analysis-bridge`. Reuse the project's layout and create only files needed for the requested work. A full Python analysis may use:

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
- robustness and placebo analyses required by the requested design
- table export to CSV, LaTeX, and Markdown when practical
- diagnostic plots for event studies or distributions

### Phase 4: Verify Outputs

Check:

- row counts match sample plan
- fixed effects and clustering match design
- signs and magnitudes are plausible
- table columns match shell labels
- every reported number traces to an output file

Check any reported numbers against the generated outputs. Run `business-number-audit` when a separate audit is requested or required by the project's workflow.

### Phase 5: Document

Record scripts, logs, outputs, sample, specification, and findings in the project's existing analysis notes. For a full analysis or a consumer requiring named artifacts, write:

- `analysis/ANALYSIS_LOG.md`
- `analysis/output/TABLE_INDEX.md`
- `analysis/output/RESULTS_SUMMARY.md`

Maintain `BUSINESS_RUN_PASSPORT.md` through `business-run-passport` when the project already uses it, the user requests it, or an actual downstream consumer requires it.

## Rules

- For local tasks, complete only the requested stage and mark downstream gaps as next-stage inputs.
- Never overwrite raw data.
- Keep all filters auditable.
- Report sample attrition explicitly.
- Preserve failed or null results in logs.
- Flag data access gaps instead of fabricating placeholder outputs.
- Record the analysis backend and source outputs. Include output hashes only when an adopted reproducibility contract requires them.
