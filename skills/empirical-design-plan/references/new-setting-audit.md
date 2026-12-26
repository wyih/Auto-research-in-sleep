# Auditing an Unfamiliar Dataset or Institutional Setting

Read this reference when a project starts with an unfamiliar dataset, new vendor extract, foreign or newly introduced regulation, or unfamiliar reporting regime whose mechanics could change sample coverage, timing, linkage, or variable definitions. Skip it for routine work in datasets and institutional settings the research team already knows well.

## Read-Only Scope And Data Boundaries

- **Never modify** raw data, existing cleaning scripts, analytical samples, or production outputs during setting discovery. Record approved design changes separately and apply them later in analysis code.
- Before inspecting restricted or licensed data, confirm what the model may read, whether source documents may be copied locally (versus citing paths), and whether record-level examples must stay in private/git-ignored paths.
- Keep credentials, licensed raw extracts, and WRDS/CSMAR/CNRDS record-level dumps out of chat, public documentation, and version control. Report counts from explicit scripts/logs with their input file and denominator.

## Five Required Investigation Areas

Record verified evidence in `empirical-design/DATA_PLAN.md` or `RESEARCH_DESIGN.md` (or state `"not assessable, because ..."` with what is needed):

| Area | What to establish |
|---|---|
| **Production and non-appearance** | Trace how an economic event becomes an extract row and who never appears. Check coverage over time and across proposed treatment/comparison groups against a population frame when one exists. Keep missing-data reasons separate: no activity, no reporting obligation, non-compliance, provider non-coverage, and extraction failure. |
| **Timing and information set** | Build an availability timeline for at least one key variable — economic period, filed or published date, provider ingestion date, revision/restatement date, and extract vintage — and verify it matches the information set required by the design. |
| **Entities and identifiers** | Check merge cardinality, unmatched and ambiguous links, and trace at least one ownership, merger, renaming, or delisting transition using dated evidence. |
| **Rule on paper vs. in practice** | When identification rests on a regulation or reporting standard, inspect the primary text and transition provisions. Build an entity-category × fiscal-period applicability matrix and a dated timeline (announcement, enactment, effective date, first affected period, filing deadlines, transition relief, enforcement, and concurrent reforms). If the primary text is not yet in hand, record the gap and search leads rather than a placeholder matrix. |
| **Construct-to-field mapping** | Map scope, units, currency, consolidation level, missing-versus-zero coding, and historical definition changes. Rebuild at least one measure by hand from an original record and compare it with the provider's field (or explicitly mark it not assessable if originals are unavailable). |

## Evidence And Provenance Discipline

- Quote only primary or secondary documents opened in the current session, with an exact locator (page, section, paragraph, or line). Never quote from memory or search snippets.
- For each design-critical premise, keep three dimensions separate:
  - **Claim status:** `supported`, `partly supported`, `contradicted`, or `unresolved`
  - **Source provenance:** `primary`, `secondary`, `informal`, or `UNSOURCED`
  - **Data check:** `consistent`, `conflicts`, `conflicts if <claim ID> holds`, or `not tested`
  - Example: a vendor manual statement that disagrees with the extract is `supported` (`primary`) with data check `conflicts`; report the conflict explicitly rather than resolving it silently.
- Treat US conventions (Compustat filters, US fiscal-year rules, SEC deadlines) as claims to verify, not defaults in non-US or non-standard settings.
- Keep original-language passages beside translations, flag design-critical translations for human verification, and flag unverified OCR text.
- Separate observed facts from candidate explanations (technical, provider, institutional) and state what evidence distinguishes them. Missing evidence is never confirmation.

## Purposeful Record Tracing And Benchmark Reconciliation

1. **Learning sample:** Select a purposeful small sample (typically 20–30 records, or the entire extract when smaller) covering ordinary observations, amendments/revisions, missing values, identifier changes, and observations straddling rule or coverage boundaries. Trace each selected value from original record to proposed measure without inferring undocumented links.
2. **Benchmark reconciliation:** Reconcile read-only descriptive output against a known benchmark (official aggregate, regulator report, or prior study's descriptive table) on aligned population, period, vintage, and units. Reconcile sample counts and intermediate totals, not just final headline statistics. Never alter filters or definitions merely to force a match; separate demonstrated causes from unresolved gaps.
3. **Scaling decision and human ownership:** In `FEASIBILITY_AND_GATE_CALIBRATION.md` or the design summary, separate unresolved blockers that stop **descriptive work** from those that block **causal interpretation**. Surface design-critical anomalies, practitioner/expert questions, and unresolved claims for researcher review — never mark human verification complete or invent stakeholder answers on the researcher's behalf.

Adapted from John Barrios's `new-setting` workflow ([Barrios sources](../../shared-references/business-source-attribution.md), MIT License).
