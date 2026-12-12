# Analysis rounds and independent replication

Use the project's current runner, output conventions and analysis log. For a small correction, update only the affected entries. A manuscript audit alone never authorizes execution of supplied code, changes to the original study or external transfer of materials.

## Record an analysis round

Before estimating, put the question and the planned main contrast in the analysis log. After execution, add the result in plain language. Keep earlier rounds and link later corrections to the affected entries.

| Round and question | Inputs and revision | Sample and variables | Specifications and inference | Finding and evidence | Status |
|---|---|---|---|---|---|
| Date, run ID, planned contrast | Code commit or content hash, uncommitted changes, data version | Unit, exclusions and counts, formulas in order, missing versus zero | Main and alternative models, standard errors, failed attempts and reasons | Result, script, log, exhibit, output hash | Current, superseded, failed or awaiting rerun |

Changes to code, data or sample rules leave affected results awaiting rerun until fresh evidence exists. Keep null and failed specifications visible. Use an analytic counterexample or a small, known-answer synthetic test for AI-written or modified code that can change the sample, estimates or interpretation. Keep the check with the project. Pure formatting edits do not require a model rerun.

## Connect manuscript and code

Document one entry command where a project needs a reproduction package. Order cleaning, estimation, table export and plotting explicitly. Respect the existing language and project layout. Record the required packages, versions, seeds, execution environment, permitted data location and inputs that must be obtained separately. Stop on failed stages. Stata batch jobs also need a verified completion marker or log review for command errors.

Index tables and figures against the generating scripts and output paths. When generating results quoted in prose, have the **analysis code** export the display values with stable names and project-relative source scripts in `analysis/output/tables/in_text_numbers.csv` or the project's equivalent. For example, a synthetic run might emit

```csv
name,value,source
n_obs,200,code/02_analysis/01_main_model.R
treated_estimate,0.439,code/02_analysis/01_main_model.R
```

Give distinct models, units, periods and samples distinct names. Retain full-precision output and document rounding and transformations. Use `business-number-audit` to link a named number to its actual occurrence, table cell and specification. A copied value or an unmatched citation cannot establish that link.

## Check the reproduction package

When the user requests replication or the full empirical submission workflow reaches this step, use a clean, approved workspace. A fresh reviewer should receive only the manuscript, documented code package and permitted inputs. Inspect the runner before execution. Run confidential work in its approved environment. Keep credentials, local path settings, restricted files, raw logs with identifiers, and confidential reviews out of distributable files and version control. Check exclusions and the actual files before sharing. Never send materials to a new service to obtain an independent run.

Use [helper resolution](../../shared-references/business-helper-resolution.md) to find the installed analysis skill. The optional [output checker](../scripts/verify_run_outputs.py) executes an explicitly chosen command and emits a JSON receipt. For an approved synthetic example with the paths above, run

```bash
ANALYSIS_SKILL_DIR="$(resolve_business_skill_dir data-analysis-bridge)" || exit 1
python3 "$ANALYSIS_SKILL_DIR/scripts/verify_run_outputs.py" --project . --data sample \
  --expect analysis/output/tables/in_text_numbers.csv \
  --expect analysis/output/figures/main.png -- bash run_all.sh
```

Supply every expected file for the selected run. Use `--data study` only with the actual study inputs. The checker records file hashes and detects missing, unchanged, empty or header-only outputs. A rewritten file can still contain an old result. Compare its contents with the source and inspect the logs. A sample run establishes execution only.

Report each material table, figure and prose number as matched, mismatched (show both values), or untraceable. Record undocumented steps, unexplained decisions, version differences, failures and the exact handoff for fixes in the existing analysis log or audit. Keep original materials unchanged during independent checking. If only the current session was available, label the check as a local rerun. If access is unavailable, state which results remain unverified. A separate implementation of one model answers a narrower question than reproducing the supplied package.
