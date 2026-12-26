# Business Handoff Schemas

Use these schemas when business/accounting/finance skills hand material to the next phase. Missing required fields should be marked `HANDOFF_INCOMPLETE` instead of guessed.

## BUSINESS_LIT_REVIEW.md

Required:

- `research_area`
- `target_journals`
- `core_conversation`
- `closest_papers`
- `gap_types`
- `methods_norms`
- `open_questions`
- `source_grounding` when fulltext synthesis was run
- `construct_measure_comparisons` when fulltext synthesis was run
- `agreement_conflict_diagnosis` when fulltext synthesis was run

## BUSINESS_NOVELTY_CHECK.md

Required for a pipeline handoff:

- verdict and the claim being assessed
- closest studies, versions, evidence locations, overlap and remaining contribution
- implications of theory and reviews for the claimed contribution, including any unresolved leads
- search coverage by research line, including source queries, expansion, citation trails, the challenge to the provisional contribution and stopping reason
- safe and risky framing, gaps and next action

Carry `uncertain` forward when coverage is insufficient. Mark missing handoff fields `HANDOFF_INCOMPLETE`.

## LITERATURE_EVIDENCE_MATRIX.md

Required per core fulltext paper:

- `paper_id_and_content_hash`
- `research_question_and_mechanism`
- `sample_setting_and_period`
- `constructs_and_exact_variable_construction`
- `data_sources_grain_and_keys`
- `design_identifying_variation_and_inference`
- `main_null_and_mixed_results`
- `robustness_limitations_and_boundaries`
- `claim_ceiling`
- `page_table_appendix_locations`

Required across papers:

- `construct_measure_comparability`
- `agreement_and_conflict_classification`
- `reusable_variable_dictionary_candidates`
- `unresolved_fulltext_fields`

## BUSINESS_IDEA_REPORT.md

Required:

- `candidate_research_questions`
- `selected_research_question`
- `setting`
- `theory_channel`
- `data_path`
- `identification_path`
- `novelty_risks`
- `decision_needed`

## FULLTEXT_MANIFEST.md

Required per target:

- `work_id` (stable across versions/channels and shared with METHOD_CARD/synthesis)
- `artifact_id` (unique acquired/gap artifact row)
- `parent_artifact_id` (`not_applicable` for the main paper; exact main artifact ID for a companion)
- `artifact_role` (`main_paper`, `online_appendix`, `questionnaire`, `codebook`, or `supplement`)
- `version_identity`
- `title`
- `identity_evidence`
- `channel`
- `status`
- `local_path_or_gap`
- `size_bytes`
- `sha256`
- `browser_receipt` when a protected session was used

Use one row per required artifact role and acquisition/version. A separate companion artifact retains its own artifact ID/path/hash and cannot be represented as part of the main PDF by implication. PDF-processing lineage must repeat the work/artifact/parent/role/version identity so the join can be checked mechanically.

## METHOD_CARD.md

Required:

- `bibliographic_identity`
- `local_pdf_path`
- `content_hash`
- `pdf_processing_receipt`
- `text_or_ocr_route_and_page_map`
- `companion_documents_and_hashes`
- `sample_and_period`
- `identification_strategy`
- `research_question_theory_and_predictions`
- `variables_and_construction`
- `fixed_effects_and_inference`
- `data_sources_and_merge_keys`
- `main_null_and_mixed_results`
- `robustness_limitations_and_claim_ceiling`
- `source_locations`
- `unknowns_and_design_implications`

## RESEARCH_DESIGN.md

Required:

- `research_question`
- `unit_of_analysis`
- `sample_definition`
- `data_sources`
- `variable_dictionary`
- `baseline_specification`
- `identification_assumptions`
- `fixed_effects`
- `clustering`
- `table_shells`
- `known_threats`

## FEASIBILITY_AND_GATE_CALIBRATION.md

Required:

- `closest_study_benchmarks` with sample, firms, events/shocks/clusters, treatment support, match coverage, attrition, precision/CI/MDE, claim level, and verified source locations
- `comparability_adjustments` for unit, timing, measurement error, clustering, and identification strength
- `claim_ladder` from flagship through scoped and descriptive/measurement contributions
- `representative_preflight` covering easy, typical, and difficult cases, or a justified reason it cannot be run
- `gate_registry` with threshold, class, evidence basis, and branch-specific consequence
- `best_case_arithmetic` with verified pass, terminal branch no-go, recoverable, external-waiting, attainable maximum, and required threshold
- `qa_relevance_plan` with decision affected, failure detected, cheapest sufficient check, and QA stopping condition
- `scope_down_routes`
- `project_terminal_stop_rule` requiring failure of every meaningful claim tier
- `plain_language_decision_summary`

## RESULTS_SUMMARY.md

Required:

- `analysis_backend`
- `run_id`
- `sample_period`
- `sample_size`
- `tables`
- `figures`
- `headline_results`
- `null_or_mixed_results`
- `robustness_status`
- `open_analysis_issues`

## DATA_MANIFEST.md

Required per extract:

- `source_and_table`
- `query_program_or_download_spec`
- `filters_and_universe`
- `local_path`
- `format`
- `schema_and_row_grain`
- `row_and_column_counts`
- `content_hash`
- `pulled_at`
- `status_and_access_gap`
- `browser_receipt` for protected portal exports

## DATASOURCE_RECEIPT.json

Required per `kimi-datasource` call (the plugin returns only a request/tool-call id and a landed CSV path, so the caller must record the request side itself):

- `data_source_name`
- `api_name`
- `params` (verbatim, exactly as sent to `call_data_source_tool`; never reconstructed from memory)
- `file_path` (landed CSV path from the plugin response)
- `sha256` (of the landed file)
- `request_id` (request-id or tool-call id from the plugin response)
- `field_mapping` (requested field → actual returned column name, e.g. `roe_avg` → `2024年ROE` for wind's localized headers; `not_applicable` when returned columns match the request)

## RESULTS_DOCX_MANIFEST.md

Required:

- `source_outputs`
- `generator_and_run_id`
- `docx_path`
- `content_hash`
- `table_and_figure_inventory`
- `rendered_pages`
- `visual_qa_status`
- `author_metadata_check`

## CLAIMS_FROM_EVIDENCE.md

Required:

- `claim_verdicts`
- `supported_level`
- `evidence_source`
- `confidence`
- `required_caveat`
- `safe_language`
- `language_to_avoid`
- `missing_evidence`

## Empirical handoff

Use the existing analysis log and table index. For each round, keep the question, sample, specifications run (including failed ones), data and code versions, evidence and current status. For quoted estimates export `in_text_numbers.csv` with unique `name`, reported `value`, and producing `source` script relative to the project. Link the original full-precision result. See [replication](../data-analysis-bridge/references/replication.md).

## BUSINESS_NUMBER_AUDIT.md

Required:

- `gate`
- `automated_number_check`
- `claim_trace_table`
- `specification_mismatches`
- `issues_added_to_ledger`
- `required_follow_up`

## SOURCE_CLAIM_AUDIT.md

Required:

- `gate`
- `claim_inventory`
- `source_support_table`
- `unverified_or_distorted_claims`
- `citation_repairs`
- `required_follow_up`

## BUSINESS_RUN_PASSPORT.md

Required:

- `project_identity`
- `current_stage`
- `materials`
- `data_access_level`
- `analysis_backend`
- `artifact_index`
- `decision_log`
- `feasibility_and_gate_calibration`
- `gate_registry`
- `branch_status`
- `audit_status`
- `repro_lock`
