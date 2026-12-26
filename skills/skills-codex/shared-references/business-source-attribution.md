# Source attribution for business research adaptations

## Business Research Suite v0.14.2

The [citation component](openalex-citation-snowball/README.md) is a Suite implementation based on the public [OpenAlex API recipes](https://help.openalex.org/how-to/api-recipes/) and [authentication rules](https://developers.openalex.org/api-reference/authentication). It uses the Python standard library. No external skill code, account or API key is bundled.

## Business Research Suite v0.14.1

The [shared search procedure](business-literature-search.md) builds on the suite's [reference matching](#reference-matching) workflow. This patch adds staged query expansion, evidence requirements for novelty verdicts and a record of search coverage. It introduces no new upstream dependency.

## Business Research Suite v0.14.0

The [source review](https://github.com/wyih/Auto-research-in-sleep/blob/business-research-suite-v0.14.0/docs/BUSINESS_SUITE_UPSTREAM_REVIEW.md) covers both December updates. The revisions below identify the material adapted for this release.

### Sources checked on 2026-12-26

- [Antonio Mele, `panel-balance`, dc58c6e](https://github.com/meleantonio/panel-balance/tree/dc58c6e) · [MIT](https://github.com/meleantonio/panel-balance/blob/dc58c6e/LICENSE), © 2026 Antonio Mele. We adapted its stdlib panel-check concept into `skills/data-analysis-bridge/scripts/check_panel_structure.py` for business-research panels: single-pass streaming CSV/TSV/gzip inspection without materializing full rows or Cartesian products, unbalanced-first defaults with opt-in `--require-balanced`, singleton unit/observation shares, internal observed-period gap detection, optional `--skip-after-header` for vendor description rows, and optional integer `--time-step` calendar continuity. The MIT notice appears below.
- [Antonio Mele and Awesome Econ AI Community, `awesome-econ-ai-stuff`, dd890d5](https://github.com/meleantonio/awesome-econ-ai-stuff/tree/dd890d5) · [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). `EXPERTISE_PATH_PLAN.md` informed the three-path onboarding summary in `docs/BUSINESS_SUITE_GUIDE_CN.md`; `latex-econ-model` and `latex-tables` informed concise LaTeX math-notation and table-fragment checks in `skills/business-paper-writing/references/economics-writing-craft.md`. No upstream starter skill, engineering workflow, or Julia general-equilibrium template is distributed here.
- [John Barrios, `barrios-skills`, a4ac009](https://github.com/Barrios88/barrios-skills/tree/a4ac009a7140cbb77028948594b18d28d4bb23e3) · [MIT](https://github.com/Barrios88/barrios-skills/blob/a4ac009a7140cbb77028948594b18d28d4bb23e3/LICENSE), © 2026 John Barrios. We adapted the `new-setting` workflow into `skills/empirical-design-plan/references/new-setting-audit.md` (five setting areas, separated claim status/provenance/data-check fields, cross-jurisdiction and translation hygiene, purposeful learning-sample tracing, benchmark reconciliation, and descriptive-vs-causal blocker separation) and incorporated `course-tutor`'s read-only restricted-data boundary into `overrides/codex-business/data-analysis-bridge/references/audit-code.md`. The course-specific tutoring workflow is not bundled.
- [Lu Han, `econ-slides-skill`, 57fc251](https://github.com/hanlulong/econ-slides-skill/tree/57fc2518b303390595f8e0396bf3ad0b40968144) (v0.4.1) · [MIT](https://github.com/hanlulong/econ-slides-skill/blob/57fc2518b303390595f8e0396bf3ad0b40968144/LICENSE), © 2026 Lu Han. We adapted existing-deck starting defaults, targeted-edit and approved-slide protections, audience-visible fault gating, slide/script number reconciliation, confidentiality checks, and focused discussant slide rules (at most three comments, appendix search, optional setup slide, labeled discussant arithmetic) into `skills/business-research-talk/`. No upstream Beamer `.sty` theme or separate checker suite is bundled.

### Sources checked on 2026-12-19

[Zhuang Liu](https://liuzhuang13.github.io/) of Zhuang Liu Lab at Princeton University authored the three resources below. We rewrote selected practices for business research. The Suite does not distribute the original guides, prompts, examples or paper lists. The adaptations are ours and imply no endorsement.

- [Writing Guide, 95d019a](https://github.com/zlab-princeton-internal/writing-guide/tree/95d019a57a179863b2d7b37c40f70fb9106a6196) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We adapted guidance on documenting consensus, reconciling appendices, reviewing captions and citations, preparing submission copies, choosing introductory detail and offering minimal edits. Journal requirements and the requested editing scope govern.
- [Figure & Table Guide, 012037c](https://github.com/zlab-princeton-internal/figure-guide/tree/012037c4b6a6b994c1cdc8f5ee37774b8b76a2c7) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We adapted final-size readability, tick spacing and visual clarity checks for empirical exhibits, preserving meaningful precision, intervals and journal table conventions.
- [AI Paper Checking, df002c9](https://github.com/zlab-princeton-internal/ai-paper-checking/tree/df002c96aae0060fd5bcb0fdebb8c1e746394270) · [MIT](https://github.com/zlab-princeton-internal/ai-paper-checking/blob/df002c96aae0060fd5bcb0fdebb8c1e746394270/LICENSE), © 2025 Zhuang Liu. We adapted searchable locations for review comments and inspection of original figures, adding alternatives for scans and unavailable files. The MIT notice appears below.

[ARIS, cc50a8d](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96) · [MIT](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/cc50a8d9471dc39dbda1c6487ffcb65deeda3e96/LICENSE), © 2026 wanshuiyin. The Suite incorporates selected code, tests and instructions for TeX prose extraction (`b25f193`), flat installation links (`7f14266`) and optional offline citation identity checks (`e859774`, `b51702c`, `887cfeb`). Local changes cover old TeX profiles, nested reference paths, additional heading formats, ambiguous identifiers and the scope of evidence sharing.

## Business Research Suite v0.13.0

Checked 2026-12-12. The [source review](https://github.com/wyih/Auto-research-in-sleep/blob/business-research-suite-v0.13.0/docs/BUSINESS_SUITE_UPSTREAM_REVIEW.md) separates adopted revisions from sources monitored for reference. The entries below update the historical records that follow.

- [ARIS at ae2e4ae](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/ae2e4ae49d12ed8cce01f4927c43c7ade97271df) supplied specific fixes to the literature helpers and two installers. Suite adds checks for earlier cached IDs, handwritten notes, filename collisions, and recovery of a previous page.
- [Claes Bäckman, AI-research-feedback at 429e9f2](https://github.com/claesbackman/AI-research-feedback/tree/429e9f20db71f01336b1b57f9a03bc0e1f23ba33) informed the author profile, pre-review verification, contribution questions and maintenance checks. The earlier source for the retired audit and PowerPoint entries remains pinned below.
- [Lu Han, econ-slides-skill at 82bc4bb](https://github.com/hanlulong/econ-slides-skill/tree/82bc4bb81e729076e9ed71c406c0a3712a59c6b0) informed slide evidence, design checks, discussion timing and log checks. [HERO at f15d9e0](https://github.com/wanshuiyin/HERO-Anti-OverDefense/tree/f15d9e074e59fe764fec6489c9aa1d6574831a75) informed the handoff fields.
- Chuck Eesley (2026), [Research Group Kit at af987e8](https://github.com/eesleyc/research-group-kit/tree/af987e843d7fabf8b3ba08deabb2677d3cc775a9), [source notice](https://github.com/eesleyc/research-group-kit/blob/af987e843d7fabf8b3ba08deabb2677d3cc775a9/LICENSE.md), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We adapted its practices for analysis logs, named manuscript values, replication, decision history, AI disclosures and student responses to the Suite's existing skills. We wrote new instructions, scripts and tests. No upstream project template, sample dataset or handbook is distributed here.

## Barrios skills

Reviewed source: [Barrios88/barrios-skills](https://github.com/Barrios88/barrios-skills/tree/d50afc62f4c67535a1949d029dfa0462feb906fd), commit `d50afc62f4c67535a1949d029dfa0462feb906fd`, reviewed 2026-09-30 and rechecked 2026-10-02.

Update review on 2026-11-02: [commit 680c983](https://github.com/Barrios88/barrios-skills/tree/680c98370381593141bf1d39da4353354958e2f0). Additional adaptations cover source-fidelity checks, comparable numerical quantities, independently fixable review findings, and table-cell reading rules from `econ-referee`/`paper-pdf`. The suite retains its existing local PDF inspector and presentation tools.

The suite selectively adapts research workflow guidance, with rewritten instructions for its existing contracts:

- `business-public-data`: `sec-edgar` and `api-data-fetcher`.
- `business-text-measures`: `financial-text-nlp`.
- `business-research-talk`: `econ-slides` and its exhibit/discussant references.
- Empirical diagnostics and Python/figure guidance: `r-econometrics`, `stata-data-cleaning`, `pyfixest`, `python-panel-data`, `econ-visualization`, and the identification guidance in `econ-write`/`econ-writing-plus`.
- Empirical prose guidance: `econ-write`, its identification reference, and `econ-writing-plus`.
- Optional manuscript-wide economics writing framework: `econ-write`, including the Cochrane, McCloskey, and Shapiro writing tradition collected by Lu Han. The adapted reference covers structure, sections, prose, exhibits, and revision; it does not reproduce the authors' books or attribute every rule to all three.
- Meaning-preserving academic prose editing: `econ-humanizer` and `econ-humanizer-plus`, with conflicting punctuation rules resolved through the user's style and manuscript voice.
- Field-specific prereview and contribution/evidence comparisons: `econ-referee` and the `econ-write` review checklist, integrated into the existing prereview skill.

Barrios's `econ-write` and `econ-slides` credit [Lu Han's econ-writing-skill](https://github.com/hanlulong/econ-writing-skill) and [econ-slides-skill](https://github.com/hanlulong/econ-slides-skill), respectively, under the MIT license. Other listed materials are credited to the Barrios collection and their named contributors in the source. No upstream MCP implementation, model weights, or general library manual is bundled by this adaptation.

Both original repositories were independently checked on 2026-11-02: writing at `f2bf7a22c5e3b37921a5e6c73bd1fb380a5e00e8`, slides at `4ac998bfa98bc0b59d4d1776b4ced565b34b802c`. Their latest commits remain dated July 2026. The updated Barrios referee guidance also credits [Ingar30/reviewer](https://github.com/Ingar30/reviewer), inspected at `e6ae89dbab1aa642392d813caebcce197844edff`; this adaptation uses rewritten evidence principles rather than its reviewer runtime.

## Reference matching

Reviewed source: [mimaowang/econ-reference-matcher](https://github.com/mimaowang/econ-reference-matcher/tree/84678b07922e09e96e26666aac33bba1c4a7b399), commit `84678b07922e09e96e26666aac33bba1c4a7b399`, reviewed 2026-10-03.

Rechecked on 2026-11-02 at `7fd344d7586a4ca6bebaa8bff8367f318d000935`. Changes from the absorbed version affect GitHub Actions only; the matching workflow is unchanged.

The suite adapts passage-level claim decomposition, citation roles, source-version verification, and journal-filter handling into `business-lit-review`'s `reference_match` mode and the shared claim-source audit rules. The instructions are rewritten around the suite's existing discovery, fulltext, method-harvest, and audit contracts. The upstream helper scripts and benchmark fixtures are not bundled.

## Empirical feedback and explorable presentations

Reviewed source: [claesbackman/AI-research-feedback](https://github.com/claesbackman/AI-research-feedback/tree/4c1aef514cf4aa520937131a54830b4af0e403db), checked 2026-11-02. The suite already adapts `audit-analysis` and `explain-diff`; those directories are unchanged relative to the source state preceding the suite's September 2026 integration.

The requested explorable-presentation branch adapts progressive explanation, source-traceable exhibits, shared data across reveals, editable PowerPoint elements, and readable static handouts from `explorable-deck`, `explorable-beamer`, and `explorable-pptx`. It uses the suite's existing presentation engineering tools and does not bundle the upstream templates or impose their visual theme.

## Referenced dependencies

The ARIS update references [HERO-Anti-OverDefense](https://github.com/wanshuiyin/HERO-Anti-OverDefense/tree/92686ca5c7dc9f4852cd323e2852219b7e86a8ea) for writing guidance and the optional Goal Pulse lifecycle. Goal Pulse starts only after an actual user-requested Goal exists, following the installed skill's host contract. It is not part of ordinary research routing.

[HonestDiD](https://github.com/asheshrambachan/HonestDiD/tree/6813f02ed38f0b63bdca6915604b2eac90491303) is a referenced analysis library, not bundled skill code. Its latest commit was checked on 2026-11-02 and remains dated April 2026. Analysis dependencies remain governed by each empirical project's environment.

## Retained MIT notice

MIT License

Copyright (c) 2026 John Barrios
Copyright (c) 2026 Lu Han
Copyright (c) 2026 econ-reference-matcher contributors
Copyright (c) 2025 Zhuang Liu
Copyright (c) 2026 Antonio Mele

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
