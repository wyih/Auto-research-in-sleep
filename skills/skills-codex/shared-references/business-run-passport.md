# Business Run Passport

`BUSINESS_RUN_PASSPORT.md` is the project spine for business, accounting, finance, management, and economics papers. It records what materials exist, what stage is active, and which gates passed.

## Data Access Level

Use one value for each material:

- `raw`: raw data, source PDFs, downloaded archives, or private material
- `redacted`: data or text with sensitive fields removed
- `verified_only`: derived facts, tables, audit verdicts, and citation metadata safe for writing

Audit and reviewer-style skills should prefer `verified_only` when raw data is unnecessary.

## Run State Contract

Use one project-level state:

- `active` — work can proceed.
- `waiting_external_gate` — a known next step awaits a temporary dependency; use `waiting_browser_turn` when the browser grant, lease, or serialized turn is pending. This is never terminal.
- `blocked_source` — an actually attempted source has an evidenced gap. This is non-terminal while a permitted material alternative remains untested.
- `design_killed` — a named design failed its kill test; do not automatically kill the broader research question.
- `terminal_stop` — decisive evidence defeats the core question, all indispensable permitted sources or defensible design paths have been exhausted, or the user explicitly stops.
- `complete` — the requested evidence chain is complete.

Never infer `terminal_stop` from a missing browser grant, queued profile, pending user checkpoint, unattempted source, sample preview, search result, or incomplete public proxy. If a STOP report says the project can resume merely by receiving a browser turn and running an unattempted source, record `waiting_external_gate` instead.

Track branch-level conclusions separately from the project state: `not_evaluable`, `branch_stop`, `design_killed`, and `scope_down` do not imply project `terminal_stop`.

## Decision Cards

Distinguish AI working branches from author-confirmed decisions. Every consequential research choice the agent proposes (research question, theory framing, method route, case or sample selection, output form, claim strength) is a **working branch** until the author explicitly confirms it. Downstream artifacts must state which working branch they assume; no artifact may present a working branch as the author's decision.

Each decision card records a real choice with at least two non-synonymous options and its basis; when the choice genuinely has no room, record that instead of fabricating options. When options can coexist with different emphasis (for example, endogeneity response and heterogeneity analysis), ask which leads, never frame them as mutually exclusive.

Template block:

~~~markdown
## Decision Cards
| Card ID | Decision Point | Options | Basis | AI Working Branch | Author Decision | Status |
|---|---|---|---|---|---|---|
| DC1 | | | | | | pending / confirmed / dropped |
~~~

Lifecycle: `pending` while only the AI working branch exists → `confirmed` when the author decides (also copy to Decision Log with date) → `dropped` when the author rejects the choice or the branch closes. A stage whose artifact depends on a `pending` card must mark that dependency in its checkpoint report.

## Template

~~~markdown
# Business Run Passport

## Project Identity
| Field | Value |
|---|---|
| Project | |
| Research Area | |
| Target Journals | |
| Current Stage | |
| Overall State | active / waiting_external_gate / blocked_source / design_killed / terminal_stop / complete |
| Waiting On | |
| Owner Decision Needed | |

## Materials
| Material | Path Or Source | Data Access Level | Status | Notes |
|---|---|---|---|---|

## Data And Analysis
| Field | Value |
|---|---|
| Data Sources | |
| Sample Period | |
| Unit Of Analysis | |
| Analysis Backend | R / Stata / Python / mixed |
| Main Scripts | |
| Main Outputs | |

## Acquisition Status
| Source Or Target | Producer Skill | Runtime Adapter | Manifest Or Receipt | Status | Blocking Gap |
|---|---|---|---|---|---|

## Artifact Index
| Artifact | Path | Producer Skill | Last Verified | Status |
|---|---|---|---|---|

## Decision Log
| Date | Confirmed decision | Alternatives considered | Reason and evidence | Owner | Supersedes |
|---|---|---|---|---|---|

## AI Use and Verification
| Date | Tool and task | Material scope | Human or independent verification | Remaining limitation |
|---|---|---|---|---|

## Reproduction and Handoff
| Workspace and revision | Data version | Last verified run and outputs | Changes awaiting rerun | Failed routes and next check |
|---|---|---|---|---|

## Feasibility And Gate Calibration
| Field | Value |
|---|---|
| Artifact | `empirical-design/FEASIBILITY_AND_GATE_CALIBRATION.md` |
| Closest-Study Benchmark | pending / complete |
| Representative Preflight | pending / complete / justified unavailable |
| Active Claim Tier | flagship / scoped / descriptive-measurement / none |
| Required Gate Count | |
| Verified Pass | |
| Terminal No-Go For Branch | |
| Recoverable | |
| Waiting External Source | |
| Best-Case Attainable | |
| QA Stopping Condition | |

## Gate Registry
| Gate | Threshold | Class | Evidence Basis | Failure Consequence | Status |
|---|---|---|---|---|---|

## Branch Status
| Branch Or Claim | Status | Evidence | Fallback |
|---|---|---|---|

## Audit Status
| Gate | Artifact | Verdict | Blocking Issues |
|---|---|---|---|
| Novelty | BUSINESS_NOVELTY_CHECK.md | pending | |
| Fulltext / Method | FULLTEXT_MANIFEST.md / METHOD_CARD_INDEX.md | pending | |
| Design | RESEARCH_DESIGN.md | pending | |
| Feasibility / Gate Calibration | FEASIBILITY_AND_GATE_CALIBRATION.md | pending | |
| Data Acquisition | DATA_MANIFEST.md | pending | |
| Results Word | RESULTS_DOCX_MANIFEST.md | pending | |
| Numbers | BUSINESS_NUMBER_AUDIT.md | pending | |
| Source Claims | SOURCE_CLAIM_AUDIT.md | pending | |

## Repro Lock
```yaml
repro_lock:
  schema_version: 1
  generated_at:
  skills:
  model:
  source_material_hash:
  data_outputs_hash:
  analysis_backend:
  run_id:
```
~~~

## Update Rules

- Create the passport at project intake when none exists.
- Update `Artifact Index` after each skill writes a deliverable.
- Maintain `Decision Cards`: agent proposals enter as working branches with status `pending`; only an explicit author decision moves a card to `confirmed` (and into the Decision Log); never record an unconfirmed branch as decided.
- Append decisions only after confirmation. Keep the original rationale when superseding a decision. Link to the actual source and state when no alternative was considered.
- For AI-assisted work record actual use, verification and material scope. Draft disclosures from that history under the target journal’s policy. Exclude private material and raw prompts.
- Before handoff, verify the actual workspace, current revision and unsaved or uncommitted inputs. Link the analysis log and last verified output. Mark checks from another branch or data version as historical. Preserve failed routes, causes, open work and who takes it next.
- Update `Acquisition Status` from actual fulltext/data manifests and redacted browser receipts; never from portal reachability alone.
- Update `Audit Status` only from actual audit artifacts.
- Keep unresolved issues visible until they are resolved, reframed, or dropped by the user.
- Keep `waiting_external_gate` and `blocked_source` non-terminal. Do not mark the project complete merely because a precise gap or STOP file exists.
- Record `terminal_stop` only after applying the pipeline's terminal criteria and distinguishing attempted from unattempted sources and designs.
- Update best-case gate arithmetic after every branch closure; do not discover mathematical infeasibility only after full production.
- Record closest-study benchmarks and the evidence basis for every hard threshold before freezing it.
- Keep `not_evaluable`, branch failure, design failure, scope-down, and project STOP distinct.
- Keep checkpoint summaries readable without the artifact log: goal, change, importance, current decision, and next bounded action.
