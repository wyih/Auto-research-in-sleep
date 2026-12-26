---
name: business-research-talk
description: Turn an accounting, finance, economics, or management paper into an author presentation, discussant deck, or timed speaker script. Use for seminars, conferences, thesis defenses, and adapting an existing research deck.
---

# Business Research Talk

Build or revise the requested presentation around the paper's question, main finding, and evidence. When an existing deck for the paper exists, start from it — preserving its preamble, engine, macros, layout, and authorial voice — unless the user explicitly asks to start from scratch or redesign it.

## Scope the presentation

Infer author presentation, neutral summary, or discussant role from the request, and confirm confidentiality or sharing boundaries before reading on when a paper is marked confidential. Use the supplied audience, format, and speaking allocation. Distinguish speaking-only time from a session that includes questions; make a modest explicit timing assumption when unspecified. Derive the slide count from the argument and timing, with detailed analyses in backup slides.

Protect author-written or approved slides:
- For targeted edits (such as fixing one slide, updating numbers, or moving a slide to backup), change only the requested slides and leave untouched slides unchanged. Propagate a corrected quantity to summary, conclusion, and speaker script only where source comments confirm it is the same quantity.
- Do not silently discard cut slides; retain removed slides in backup or an explicit cut-slide record. Present unrequested wording, order, or structural improvements as proposals rather than overwriting approved slides, and do not reword sound author prose for taste alone.

Use the available presentation/artifact skill for PPTX engineering and rendering when it is installed. For Beamer, retain the existing engine and macros; in Codex, use the native LaTeX editor/compiler for a supported standalone `.tex` document. Use an existing project compiler for a multi-file Beamer project. Verify compilation and rendered layout with available tools.

For Beamer, compile until references and links settle. Run the [log checker](scripts/check_beamer_log.py) on the final log with `python3 "$TALK_SKILL_DIR/scripts/check_beamer_log.py" deck.log` after [resolving the skill directory](../shared-references/business-helper-resolution.md). Block delivery only on audience-visible or factual faults: compilation errors, missing characters, undefined references/`??`, dropped frames, leftover draft placeholders (such as `\TODO`), clipped or overlapping text/exhibits, or numbers inconsistent with the paper/source outputs. Inspect the rendered math, legends and slide edges even after a clean log.

## Build the argument

1. Read the manuscript and key exhibits (taking coefficients from `.tex`, source tables/outputs, or page images rather than potentially garbled PDF text). Identify the research question, economic contribution, main result, data and design/model objects needed to understand it, and the supported scope of the conclusion.
2. Before outlining, classify each main takeaway as supported, descriptive only, conflicted or excluded using the [claim and design checks](references/design-checks.md). Use only the design rows relevant to this paper. Record source page/table/column or output file for each displayed number, sample, definition, and consequential assumption in slide notes or source comments.
3. Give the answer early once its meaning is intelligible. Introduce the sample, outcome, treatment/exposure, and identification before detailed empirical results; introduce agents, timing, constraints, and assumptions before theoretical propositions.
4. Read [exhibits and discussion](references/exhibits-and-discussion.md) when reducing paper tables, adapting figures, or preparing a discussant deck. Give each slide one main job and preserve uncertainty, units, and sample context.
   For a requested explorable, interactive, or step-by-step explanation, read [explorable presentations](references/explorable-presentations.md). Use its reveal and evidence rules within the requested format and existing design.
5. Inspect the rendered slides at presentation scale. Fix unreadable labels, dense tables, clipped or overlapping content, leftover placeholders, and titles that no longer match their exhibits. Reconcile all displayed numbers and derived magnitudes against the paper/source outputs, flagging any slide number that does not trace back to the source.
6. If a speaker script is requested, align it with slide IDs and the actual speaking allocation without requiring an audio recording first. Scripts preserve the evidence strength and scope of the slide claims, flag spoken numbers that do not appear on the visible slide, and separate prepared speech from backup/Q&A material.

## Completion

Deliver the requested editable source/deck and a rendered preview or PDF when supported, plus any requested script. Report any targeted-edit diff, removed slides moved to backup, unresolved source conflicts, missing exhibits, or unverified rendering only when they affect usability. For `.pptx`, set document and comment/revision identity to the user's configured Office author and verify after final export.

Adaptation credits: [Barrios, Lu Han, and research-feedback sources](../shared-references/business-source-attribution.md).
