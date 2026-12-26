---
name: business-claim-source-audit
description: Use when auditing whether prose claims, literature claims, institutional facts, causal wording, mechanism statements, and cited-source summaries in business, accounting, finance, management, or economics papers are supported by sources and project evidence.
---

# Business Claim Source Audit

Audit target: $ARGUMENTS

## Purpose

Verify that manuscript claims are supported by cited sources, empirical outputs, or verified project materials. This complements `business-number-audit`, which checks numeric consistency.

## Inputs

Read what exists:

1. manuscript files in `paper/`, `.tex`, `.md`, or `.qmd`
2. `CLAIMS_FROM_EVIDENCE.md`
3. `BUSINESS_NUMBER_AUDIT.md`
4. `BUSINESS_LIT_REVIEW.md`
5. bibliography files, source PDFs, notes, and literature matrix
6. `empirical-design/RESEARCH_DESIGN.md`
7. `analysis/output/RESULTS_SUMMARY.md`
8. `BUSINESS_RUN_PASSPORT.md`

Read `../shared-references/business-claim-source-audit.md` for verdicts and output schema.

## Workflow

### Step 1: Build Claim Inventory

Extract claims that need support:

- cited-paper findings or arguments
- claims of consensus, even without a citation (“widely believed”, “commonly assumed”, “conventional wisdom”, “学界普遍认为”). Check whether the sources establish how widespread the view is. One paper using an assumption supports attribution to that paper alone.
- institutional facts
- market, regulatory, or accounting-setting facts
- trend claims
- mechanism statements
- causal or quasi-causal language
- headline empirical interpretations
- case-study projects: case facts, event dates and sequences, quoted material, stage divisions, and cross-case comparative claims

For literature citations, use the shared reference's `Literature Claim Matching` rules to split compound claims and record the intended citation role separately from the verification verdict.

### Step 2: Verify Support

For an optional local identity check, use only an explicitly supplied source list. Resolve `citation_source_precheck.py` via the [helper contract](../shared-references/integration-contract.md) and run `python3 "$CITATION_SOURCE_PRECHECK" "$PAPER_DIR" "$SOURCE_MANIFEST"`. The JSON array can contain entries such as `{"key":"tax","title":"Tax Reform","sources":["sources/tax.pdf"]}`. Paths stay inside the paper directory. A `confirmed` match identifies a candidate to read. It cannot establish support for a claim. If unavailable, record the gap and continue the usual checks.

For each claim, check the cited source or project artifact. Assign:

- `VERIFIED`
- `MINOR_DISTORTION`
- `MAJOR_DISTORTION`
- `UNVERIFIABLE`
- `UNVERIFIABLE_ACCESS`

For case-study projects, verify through the evidence chain instead of statistical outputs:

- each case claim must trace to specific case material (document, transcript, observation note, artifact) recorded in the case database, and from there back to a protocol research question
- triangulation is checked per claim: at least two source types, or an explicit single-source limitation on the claim
- claims resting only on management or public success narratives are flagged `UNVERIFIABLE` with a required evidence-limitation note
- stage divisions must cite their event anchors; quotes must match the transcript record
- cross-case claims must respect the predeclared replication logic and must not erase case-context differences

### Step 3: Check Claim Ceiling

Compare causal and mechanism language against `CLAIMS_FROM_EVIDENCE.md`. A supported citation still cannot raise the empirical claim above the project evidence ceiling.

### Step 4: Repair Or Route

- Fix wording when support exists but the prose overstates it.
- Add `SOURCE_NEEDED` when support is missing.
- Return to `business-lit-review` in `reference_match` mode when a manuscript passage needs supporting literature; use source collection for non-literature facts.
- Return to `evidence-to-claim` when empirical wording is too strong.
- For a concrete `.bib` metadata discrepancy or a requested independent field audit, use the optional `citation-crosscheck` branch and reuse its field-level evidence in this audit.

## Output

Write or update `SOURCE_CLAIM_AUDIT.md`:

```markdown
# Source Claim Audit

## Gate
GATE2: PASS | REOPEN_TEXT | REOPEN_SOURCES | REOPEN_ANALYSIS

## Claim Inventory
| Claim ID | Location | Claim Type | Claim Text | Cited Support |

## Source Support Table
| Claim ID | Source Checked / Version | Citation Role | Verdict | Evidence / Location | Required Fix |

## Unverified Or Distorted Claims
## Citation Repairs
## Required Follow-Up
```

## Rules

- For local tasks, complete only the requested stage and mark downstream gaps as next-stage inputs.
- Do not fabricate references or source passages.
- Use short quotes only when necessary; prefer paraphrased evidence notes.
- Keep unverifiable claims visible.
- Treat `MAJOR_DISTORTION` and headline `UNVERIFIABLE` claims as blocking before submission-facing writing.
