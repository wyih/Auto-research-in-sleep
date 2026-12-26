# Business Research Suite 外部来源更新核对

## v0.14.1 · 2026-12-26

本次补丁复用套件已有的引文匹配方法，未引入新的外部依赖或更新上游版本。[共享检索规则](../skills/shared-references/business-literature-search.md)适用于查新、文献版图和引文匹配。查新增加检索充分性判断，工作论文与正式版本按研究去重。安装包和查新交接要求由 [test_business_literature_search.py](../tests/test_business_literature_search.py) 离线检查。线上检索效果需另用未提供答案的题目实测。

## v0.14.0 · 2026-12-26

本版汇总 12 月 19 日和 26 日两轮核对。版本号对应发布的套件，各来源的采用版本见[维护表](BUSINESS_SUITE_MAINTENANCE.tsv)。

### 12 月 26 日 · 全量上游核对与新来源吸收

逐仓运行 `git ls-remote --symref <仓库> HEAD` 复核 12 月 19 日全部 13 个已登记来源，并新评估 `awesome-econ-ai-stuff` 与 `panel-balance`。13 个既有来源中 6 个更新、7 个未变；默认商科组保持 28 个技能不变。

| 来源 | 12 月 19 日 | 12 月 26 日 | 本轮处理与依据 |
|---|---|---|---|
| [Barrios](https://github.com/Barrios88/barrios-skills/compare/680c983...a4ac009) | 680c983 | a4ac009（+8） | 吸收 `new-setting` 陌生数据/制度调研方法至 `skills/empirical-design-plan/references/new-setting-audit.md` 并接入通用与 Codex 覆盖源；吸收 `course-tutor` 只读审计不直接打开受限原始数据的护栏至 `audit-code.md`，跳过绑课陪学流程。 |
| [econ-slides-skill](https://github.com/hanlulong/econ-slides-skill/compare/82bc4bb...57fc251) | 82bc4bb | 57fc251（+7，v0.4.1） | 吸收从已有幻灯片出发、局部修改保护与保留删页、仅阻断观众可见缺陷、幻灯片/讲稿数字对账、机密稿件前置确认及讨论人三点聚焦规则至 `business-research-talk`。未引入上游 `.sty` 主题与脚本套件。 |
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/compare/cc50a8d...d2d7484) | cc50a8d | d2d7484（+12，5 PR） | #547/#556/#557/#558 仅更新 README/榜单徽章，跳过；#539（`0676e3d`）仅涉及通用线 Codex fan-out 子代理与安装脚本，不影响默认 28 商科技能，本轮暂缓。 |
| [AI-research-feedback](https://github.com/claesbackman/AI-research-feedback/compare/429e9f2...686ebb1) | 429e9f2 | 686ebb1（+2） | 精简 5 个技能的描述（其中 [`review-paper-light`](https://github.com/claesbackman/AI-research-feedback/commit/c2188efb1b10dff89a5a66857bca06464c2717af) 保留首句并删去耗时承诺）及修正 README 表格数字。无需改写。 |
| [Writing Guide](https://github.com/zlab-princeton-internal/writing-guide/compare/95d019a...09252b8) | 95d019a | 09252b8（+2） | 署名增加 X 链接，精简 Related 链接，将原 `LLM.5` 合并入 `LLM.1`（12 月 19 日已吸收）。[`LLM.3`](https://github.com/zlab-princeton-internal/writing-guide/commit/a5977531beadef318079e446663279f99b07744d) 同时撤下了对 `AI Paper Checking` 的点名推荐。无需改写。 |
| [Figure & Table Guide](https://github.com/zlab-princeton-internal/figure-guide/compare/012037c...9efba2e) | 012037c | 9efba2e（+2） | 仅署名加 X 链接与精简 Related 链接，正文未变，无需改写。 |
| HERO / Ingar / econ-reference-matcher / econ-writing-skill / HonestDiD / Research Group Kit / AI Paper Checking | 同 12/19 | 未变 | 保持既有记录（`f15d9e0`、`6d9ba7c`、`7fd344d`、`f2bf7a2`、`6813f02`、`af987e8`、`df002c9`）。 |
| [panel-balance](https://github.com/meleantonio/panel-balance/tree/dc58c6e)（新增，MIT） | — | dc58c6e | 改编为面向商科非平衡面板的纯标准库流式体检脚本 `skills/data-analysis-bridge/scripts/check_panel_structure.py`（主键唯一性、空白 ID、singleton 单元与观测占比、观测期内部断档、`--skip-after-header`、`.csv.gz`/TSV/自定义编码、可选 `--time-step` 与 `--require-balanced`），由 `tests/test_business_panel_check.py` 验证。 |
| [awesome-econ-ai-stuff](https://github.com/meleantonio/awesome-econ-ai-stuff/tree/dd890d5)（新增，CC0 1.0） | — | dd890d5 | 借鉴 `EXPERTISE_PATH_PLAN.md` 在[使用指南](BUSINESS_SUITE_GUIDE_CN.md)顶部增加三路径入门导览；从 `latex-econ-model` 与 `latex-tables` 提炼精简 LaTeX 数学与表格片段约定并入 `economics-writing-craft.md`。其余 15 个技能（10 个入门模板、4 个通用 Python 工程技能、1 个纯交换 Cobb-Douglas Julia GE 模板）均跳过。 |

完整版本链接、许可与 MIT 声明见[来源与署名](../skills/shared-references/business-source-attribution.md)。

### 12 月 19 日 · v0.13.0 之后的核对

以 v0.13.0（`edb0b10`）的登记表为准，逐仓运行 `git ls-remote --symref <仓库> HEAD`。10 个既有来源中只有 ARIS 更新。HonestDiD 默认分支是 `master`，其余 9 个为 `main`。本轮另核对 3 个写作与审阅来源，默认商科组仍为 28 个技能。

| 已登记来源 | 12 月 12 日 | 12 月 19 日 |
|---|---|---|
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/compare/ae2e4ae...cc50a8d) | ae2e4ae | cc50a8d |
| [AI-research-feedback](https://github.com/claesbackman/AI-research-feedback/tree/429e9f2) | 429e9f2 | 429e9f2 |
| [econ-slides-skill](https://github.com/hanlulong/econ-slides-skill/tree/82bc4bb) | 82bc4bb | 82bc4bb |
| [HERO](https://github.com/wanshuiyin/HERO-Anti-OverDefense/tree/f15d9e0) | f15d9e0 | f15d9e0 |
| [Ingar reviewer](https://github.com/Ingar30/reviewer/tree/6d9ba7c) | 6d9ba7c | 6d9ba7c |
| [Barrios](https://github.com/Barrios88/barrios-skills/tree/680c983) | 680c983 | 680c983 |
| [econ-reference-matcher](https://github.com/mimaowang/econ-reference-matcher/tree/7fd344d) | 7fd344d | 7fd344d |
| [econ-writing-skill](https://github.com/hanlulong/econ-writing-skill/tree/f2bf7a2) | f2bf7a2 | f2bf7a2 |
| [HonestDiD](https://github.com/asheshrambachan/HonestDiD/tree/6813f02) | 6813f02 | 6813f02 |
| [Research Group Kit](https://github.com/eesleyc/research-group-kit/tree/af987e8) | af987e8 | af987e8 |

#### ARIS 增量与取舍

`git rev-list` 对 `ae2e4ae..cc50a8d` 计得 23 个提交，其中非合并提交 12 个、合并提交 11 个。主线合并 10 次，另有 [#528](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/pull/528) 在 `b51702c` 并入 #534，合计涉及 11 个 PR。上游采用 MIT 许可，选择性移入的代码、测试与本地改动见[随包署名](../skills/shared-references/business-source-attribution.md)。

| PR 与提交 | 本轮处理及依据 |
|---|---|
| #525 `b25f193` | 修复样稿统计将整个 TeX 文档当作非正文删除的问题。按环境名称配对，保留摘要和列表，补测注释、百分号、独立表格和旧版 TeX 缓存重算。 |
| #529 `7f14266` | 修正 Codex 包内 11 个顶层技能指令的 33 处输出协议路径。用源目录和真实平铺副本检查目标，保留二级参考文件的合法路径。Kimi 由生成器同步。 |
| #528、#534 `e859774`、`b51702c`、`887cfeb` | 纳入按清单启用的离线身份预检。仅检查列出的本地源文，PDF 首页提取可选用 `pypdf`。增加中文摘要、中文编号、参考文献等边界和多 DOI 歧义处理。身份匹配后仍须读原文判断支持关系。 |
| #532 `b5929ac` | 暂缓。商科已有可行性判断、证据分级和缩小主张的路径。通用线新增评审调用、转向次数与重启记录，两套自动评审文件均有补丁冲突。本轮不改变通用流程。 |
| #530 `0cd3c53` | 跳过 WebRouter 的额外运行环境及向公共后端发送查询和链接的通道。 |
| #527 `072c004` | 跳过 MiniMax-M4 模型清单，本次功能不依赖该 MCP。 |
| #531 `9e5e759`、`9fec5a6` | 跳过上游 Linux 插件发现工作流与排障说明。 |
| #533 `dc165fc`、#535 `71d68cd`、#536 `5cf27fe` | 前两项只更新方向检查文章，后一项只登记外部项目。三项均跳过。 |

#### 写作、图表与预审来源

以下三项均由 Zhuang Liu（Princeton University，Zhuang Liu Lab）编写。本套件按商科场景自行改写，不复制或捆绑原仓正文、提示词、图例或论文清单。完整版本链接、许可和变更范围见[来源与署名](../skills/shared-references/business-source-attribution.md)。

- [Writing Guide · 95d019a](https://github.com/zlab-princeton-internal/writing-guide/tree/95d019a57a179863b2d7b37c40f70fb9106a6196)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）用于核查共识表述、主文与附录、图表注释、引文和送审副本。引言保留理解结论必需的设计信息。只提建议时保留原稿。
- [Figure & Table Guide · 012037c](https://github.com/zlab-princeton-internal/figure-guide/tree/012037c4b6a6b994c1cdc8f5ee37774b8b76a2c7)（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）用于核查成稿字号、刻度和图表可读性。保留统计精度，表题位置遵循期刊要求。
- [AI Paper Checking · df002c9](https://github.com/zlab-princeton-internal/ai-paper-checking/tree/df002c96aae0060fd5bcb0fdebb8c1e746394270)（[MIT](https://github.com/zlab-princeton-internal/ai-paper-checking/blob/df002c96aae0060fd5bcb0fdebb8c1e746394270/LICENSE)，© 2025 Zhuang Liu）用于核对原图、提供可检索的审阅定位。扫描件或缺失内容可用图板、单元格或相邻标题定位。

未引入会议版面配额、文献综述位置、标点禁令、删减书目字段或专用传播流程。`paper-rating` 和 `peer-review` 的核对版本均未见独立许可文件，本轮不采用。

本轮[维护表](BUSINESS_SUITE_MAINTENANCE.tsv)中的运行日期分别对应离线引文身份检查、TeX 样稿统计、数字追溯和复现产物检查。写作、附录、预审和图表说明由 `test_business_review_rules.py` 检查规则，未据此认定已完成真实论文的人工复核。

## v0.13.0 · 2026-12-12

本次按 2026-11-02 已登记的 9 个来源和 12 月 4 日单独评估的 Research Group Kit 逐一核对默认分支。前 9 个中有 5 个更新。与 12 月 4 日相比，只有 AI-research-feedback 和 Research Group Kit 有新提交。商科组保留 28 个技能。版本号指本次核对的上游快照，各行说明实际采用的部分。

| 来源 | 版本变化 | 本版处理 |
|---|---|---|
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/compare/c485faa...ae2e4ae) | c485faa → ae2e4ae，64 个提交 | 选取 Wiki 去重、文献验真、OpenAlex 脱敏、Keenable 和 Semantic Scholar 重试、安装确认和 Windows 复制提醒。商科分支未整合全部上游提交。 |
| [AI-research-feedback](https://github.com/claesbackman/AI-research-feedback/compare/4c1aef5...429e9f2) | 4c1aef5 → 429e9f2，16 个提交，其中最近 2 个涉及维护检查和引用文件 | 改写作者档案、预审核验和贡献六问，补充按技能记录验证证据与发布差异。保留原有代码审计和可编辑报告，撤下的入口引用历史版本。未增加论文网站或固定人数评审。 |
| [Lu Han slides](https://github.com/hanlulong/econ-slides-skill/compare/4ac998b...82bc4bb) | 4ac998b → 82bc4bb，54 个提交 | 按主张选择证据和七类设计检查，补充讨论人配时与 Beamer 最后一轮日志检查。估计量之间的差异触发口径核对。 |
| [HERO](https://github.com/wanshuiyin/HERO-Anti-OverDefense/compare/92686ca...f15d9e0) | 92686ca → f15d9e0，13 个提交 | 将工作区、未提交输入、失败路径和哪些结果需要重跑写进项目护照。沿用原有 Goal 触发条件。 |
| [Ingar reviewer](https://github.com/Ingar30/reviewer/tree/6d9ba7c) | e6ae89d 与当前历史分叉，替代基线 f7bcc0e 之后有 5 个提交 | 模型、报告追溯和样例更新仅作参考，未引入独立运行环境。 |
| [Barrios](https://github.com/Barrios88/barrios-skills/tree/680c983) | 680c983 未变 | 沿用数据、计量、写作和预审规则。 |
| [econ-reference-matcher](https://github.com/mimaowang/econ-reference-matcher/tree/7fd344d) | 7fd344d 未变 | 保留现有文献匹配。 |
| [Lu Han writing](https://github.com/hanlulong/econ-writing-skill/tree/f2bf7a2) | f2bf7a2 未变 | 保留可选的经济学写作指导。 |
| [HonestDiD](https://github.com/asheshrambachan/HonestDiD/tree/6813f02) | 6813f02 未变 | 继续由具体实证项目管理计量软件。 |
| [Research Group Kit](https://github.com/eesleyc/research-group-kit/compare/14f52e4...af987e8) | 14f52e4 → af987e8，8 个提交 | 新增参考来源。吸收分析日志、正文数字清单、复现和学生自评做法。保留项目自己的目录和执行入口。 |

旧版 Kit 示例只打印完成提示。新版用 200 行模拟数据跑通了清洗、回归和绘图，实际输出表、图和正文数字。空目录也会退出成功，因此 Suite 另检查预期产物。联调中，系数 0.439 对应生成脚本，把同表的标准误 0.135 写作系数时检查失败。

新版只在下次使用时重查旧缓存中可能被截短的 arXiv 编号。手写笔记正文引用和同名文件不会授权覆盖。明确更新已匹配的论文时先备份。首次安装 Word 导出仍需署名，已有安装增装时可复用有效配置。预审共用同一份源文件。

## 怎样核查维护状态

[维护表](BUSINESS_SUITE_MAINTENANCE.tsv) 每个默认技能一行。`package_checked` 是安装、清单和文件检查日期。`behavior_checked` 只记录实际运行相应功能样例的日期，横线表示没有单独记录。规则测试只能验证指令是否保留。更新日期时附上真实检查依据，不能用文件修改时间代替。`source_revisions` 对应[来源记录](../skills/shared-references/business-source-attribution.md)和历史版本。`suite` 表示由本项目维护。

在仓库根目录运行 `python3 tools/check_business_release.py`，核对每个技能的维护记录、来源、主文件和本地引用。发布后运行 `python3 tools/check_business_release.py --github-latest`，比对 GitHub 当前公开 Release、安装指南和本地文件。离线时用 `--published-tag business-research-suite-v0.14.1` 比较已获取的标签。离线检查不能证明 GitHub 已正式发布。

## 2026-11-02 历史记录

核对日期：2026-11-02。ARIS 与上次同步的 `5854b99` 比较；其他来源与 Suite 已记录的吸收版本或对应目录比较。下表同时区分技能源、转引来源和软件参考。

| 仓库 | 本次核对的版本 | 新增或变化 | 对 Suite 的处理 |
| --- | --- | --- | --- |
| [ARIS](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/c485faa) | `c485faa`，2026-11-01 | 28 个提交；Keenable、Firecrawl 搜索；可选写作模型 worker；模型/API 兼容；Goal Pulse 接入说明 | 同步 Fork main 与商科分支；Keenable 作公共检索备选；外部写作仅在用户或项目明确选定时使用；Goal Pulse 限真实 Goal 生命周期 |
| [Barrios skills](https://github.com/Barrios88/barrios-skills/tree/680c98370381593141bf1d39da4353354958e2f0) | `680c983`，2026-10-13 | 对比 `d50afc6` 新增本地 PDF 解析、增强证据式预审、修正 WRDS 表名拼写、撤下私有文献检索 | 吸收可比量核对、确认性纠错、表格空值及图片核验规则；复用已有 PDF 工具；保留既有文献检索选择 |
| [AI research feedback](https://github.com/claesbackman/AI-research-feedback/tree/4c1aef514cf4aa520937131a54830b4af0e403db) | `4c1aef5`，2026-10-28 | 新增 explorable 网页、Beamer 和 PPTX 报告；已吸收的 `audit-analysis`、`explain-diff` 目录未变 | 给 `business-research-talk` 增加按需读取的逐步展开指导，保持用户指定格式与已有风格 |
| [Reference matcher](https://github.com/mimaowang/econ-reference-matcher/tree/7fd344d7586a4ca6bebaa8bff8367f318d000935) | `7fd344d`，2026-10-21 | 相对 `84678b0` 仅 `.github/workflows/ci.yml` 改变 | 更新核对记录，保留现有 `reference_match` 流程 |
| [Lu Han writing](https://github.com/hanlulong/econ-writing-skill/tree/f2bf7a22c5e3b37921a5e6c73bd1fb380a5e00e8) | `f2bf7a2`，2026-07-19 | 最近提交早于 Suite 的来源吸收日期 | 保留现有可选写作框架 |
| [Lu Han slides](https://github.com/hanlulong/econ-slides-skill/tree/4ac998bfa98bc0b59d4d1776b4ced565b34b802c) | `4ac998b`，2026-07-19 | 最近提交早于 Suite 的来源吸收日期 | 保留现有研究报告与讲稿规则 |
| [HERO](https://github.com/wanshuiyin/HERO-Anti-OverDefense/tree/92686ca5c7dc9f4852cd323e2852219b7e86a8ea) | `92686ca`，2026-11-01 | ARIS 新接入的 Goal Pulse；写作、范围与执行指导 | 核对外部依赖；普通同步任务不创建 Goal 或提醒服务 |
| [Reviewer](https://github.com/Ingar30/reviewer/tree/e6ae89dbab1aa642392d813caebcce197844edff) | `e6ae89d`，2026-10-23 | Barrios 更新后署名的证据审阅来源；本地预处理、质量检查、结构化审阅 | 核对来源；采用经改写的证据原则，继续现有预审入口 |
| [HonestDiD](https://github.com/asheshrambachan/HonestDiD/tree/6813f02ed38f0b63bdca6915604b2eac90491303) | `6813f02`，2026-04-11 | 本轮未见吸收日期之后的新提交 | 保留计量参考，由具体研究项目管理 R 依赖 |

## 实质变化

预审现在更明确地核对主张与具体表格、样本、时期、分母和设定，区分已确认的内部错误、改变结论范围的限定与可选改进。两个比例或均值在口径对齐后再比较；缺失披露不会被写成已证实的代码错误。

PDF 阅读补充了空单元格、提取结果冲突和原页核对规则。现有 `method-harvest` 已提供本地验真、页面保留提取、OCR 判断、图片核验和版本定位，因此复用该路径。

报告新增可选的 explorable 指导：逐步显示机制或比较，使用一致的数据、坐标与样本，为编辑版及静态讲义保留完整论证。它不改变常规研讨会报告的默认风格。

Barrios 修正的 WRDS 拼写是 `ccmxpf_linkhist` → `ccmxpf_lnkhist`；Suite 的既有链接指导使用 `ccmxpf_linktable`，没有该拼写错误，本次保留原有日期有效链接实现。

Kimi 包继续使用其宿主支持的原生 reviewer 契约。外部 API 示例中的具体模型名及 writing-worker 的独立参数按服务契约保留，避免被转换成原生 Kimi 的占位参数。

来源与署名随 [business-source-attribution.md](../skills/shared-references/business-source-attribution.md) 分发。

## 验证

- ARIS 合并及 Kimi 适配后的完整测试：1,339 项通过，51 项依环境跳过，114 项子测试通过。
- 外部模型 API 示例保留的 Kimi 回归检查：13 项通过。
- 外部来源适配后，商科打包、Codex/Kimi 镜像、写作约束与文献综合检查：63 项通过。
- 更新涉及的主线及生成包中，78 个本地 Markdown 引用均可解析；写作与报告入口格式检查通过。
- 项目与用户级 Keenable 安装链接已核验；一次限定 GitHub 域、最多一条结果的公共检索成功返回 Barrios 仓库。
