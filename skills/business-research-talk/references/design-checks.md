# Choosing the evidence for a research slide

Before outlining, use the manuscript and original outputs to give each candidate takeaway a short record. Reuse slide notes or the project's claim table. Keep the source location close enough to identify the exact column, row, model and sample.

| Proposed takeaway | Exhibit and location | Comparison and assumptions | Status | What the audience can conclude |
|---|---|---|---|---|
| A change follows adoption | Event-time plot, panel and reference period | Treated units versus eligible controls during the supported window | Descriptive only | Describe the pattern until the identifying comparison is established |

A **supported** takeaway can lead the slide within its verified scope. A **descriptive only** finding supports association or timing language. For **conflicted** evidence, identify the disagreement and withhold the disputed claim until it is resolved. **Excluded** claims lack usable evidence and stay off the slide. Apply the same standard to implications, discussion and speaker notes. Keep the original paper's significance convention and identify uncertainty directly.

## Select the relevant rows

| Design | What the audience needs to see | Check before making a stronger claim |
|---|---|---|
| Difference in differences or event study | Adoption cohorts, comparison group, estimator, omitted period, support and confidence intervals | Flat leads cannot establish parallel trends. If static TWFE and cohort results diverge, compare estimation samples, target effects, windows, controls and weights first. The ordering of estimates alone does not prove a contradiction. |
| Regression discontinuity | Running variable, cutoff, local comparison, bandwidth, fit and uncertainty | Label the local population and check manipulation or sorting evidence. Separate the assignment jump from treatment take-up. |
| Instrumental variables | First stage, reduced form, units, identifying variation and relevant population | Explain the exclusion restriction and show design-appropriate weak-instrument diagnostics or robust inference. |
| Shift-share or Bartik | Base year and exposure shares, source and level of shocks, exposure construction | State whether identification relies on shares or shocks. Match inference to the source of variation and check concentration or common shocks. |
| Synthetic control | Intervention date, donor pool, pre-treatment fit, outcome paths and gap | Show available placebo or sensitivity evidence. Explain poor fit, spillovers or contaminated donors before interpreting the gap. |
| Randomized study | Assignment unit, arms, take-up, attrition, analysis population and uncertainty | Compare registry dates and the pre-analysis plan to assignment, data access and outcome selection. Distinguish planned tests from exploration. |
| Multiple outcomes or subgroups | Outcome family, comparison set, choice of window, correction and direct subgroup contrast | A difference in significance levels alone does not establish different effects. Label exploratory splits and data-dependent choices. |

Reuse [empirical diagnostics](../../shared-references/business-empirical-diagnostics.md) for the underlying methods. Include only material conditions on the main slide. Put the rest in notes or backup slides. Theory talks should state assumptions and distinguish model implications from observed facts.
