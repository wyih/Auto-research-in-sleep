# Business Research Suite v0.14.2 使用指南（学生版）

这套件把一篇商科论文(会计、金融、管理、经济)的整个流程拆成一串 skill,你在 Kimi Code、Codex、Claude Code 或 Antigravity 里用大白话驱动,它逐步带你走完:

**选题 → 查新 → 研究设计 → 拿数据 → 分析 → 审计 → 写作 → 预审 → 按意见修改**

每个阶段都有明确产出文件,你可以随时停下来检查、改方向、再让它继续。

### 先选一条最适合你的入口路径

不用一次记住 28 个技能。按你手头的材料和熟练度，从下面三条路径里选一条开始即可：

| 路径 | 适合谁 | 先用什么（无需走全流程） | 需要数据账号吗 |
|---|---|---|---|
| **单点试用** | 第一次用、只用过网页版 AI，或已有半成品初稿 | 精读外部论文、给段落找引用、学术润色、送审前预审 | 不需要 |
| **完整实证论文** | 从开题到定稿的学位论文（含 MPAcc）或期刊工作论文 | 按默认 28 技能逐阶段推进，用 `BUSINESS_RUN_PASSPORT.md` 记录进度与门控 | 到「拿数据」阶段再按来源准备 |
| **高阶核查与工具** | 需要复现核查、自建解析/匹配脚本或跨模型复核 | 默认组 + 按需加装 `research-implement-feature`、`citation-crosscheck`、`keenable-search`，配合 `replication-check` 与正文数字追踪 | 视项目数据权限而定 |

---

## 1. 开始前准备

**必须有:**

- 一台电脑,装有 `git`:
  - **macOS / Linux**:直接打开终端用下面的命令
  - **Windows**:两条路——Codex 线有原生 PowerShell 安装器(`tools/install_aris.ps1`,用 junction 链接,不需要管理员权限);Claude Code 线也可用同一个 PowerShell 安装器(`-Platform claude`);Kimi 线的安装器是 bash 脚本,请在 **WSL**(Windows 的 Linux 子系统)里运行。PowerShell 里 `git`、`cd`、`mkdir`、`ls` 命令和本文写法一致,只有安装/升级脚本要按你的线选对版本
- 一个宿主环境,四选一:
  - **Kimi Code CLI**(推荐):<https://www.kimi.com/code> 按官方指引安装
  - **Codex CLI**:<https://github.com/openai/codex> 按官方指引安装
  - **Claude Code**:<https://code.claude.com/docs> 按官方指引安装,在 Claude Code 里用 `/login` 登录 claude.ai 账号;Pro、Max 等订阅即可使用,不需要单独的 Anthropic API key
  - **Google Antigravity**:直接打开装有 `.agents/skills` 的项目工作区即可发现并调用整套商科 skill
- 浏览器桥(需要从 CSMAR/CNRDS/CNKI 网页导出数据时;复用你浏览器里已登录的会话,套件不会替你登录):
  - Kimi Code 用户装 **Kimi WebBridge** 浏览器扩展
  - Codex 用户使用 **Computer Use 中连接到 Chrome 的原生工具**,由 `browser-session-bridge` 按当前环境路由并复用已登录的 Chrome;旧环境仍提供 `chrome:control-chrome` 时也可使用对应接口。需要浏览器的任务应在具备该工具和 Chrome 连接的 Codex 环境中运行。
  - Claude Code 用户装 **Claude in Chrome** 扩展,用 `claude --chrome` 启动,或在 `/chrome` 里选 "Enabled by default"。浏览器集成只在 `/login` 订阅登录下可用,API key、`setup-token`、Bedrock 等登录方式没有这项功能。连着多个 Chrome 时,在 `/chrome` → "Select browser…" 里选,或在请求里说明用哪个实例;扩展的站点权限对 Claude 生效,读取某个站点页面被拒时需要你在扩展里允许该站点。
  - Antigravity 用户使用官方原生的 **`/browser`（Browser Subagent，`browser_*` 工具）** 与官方 Chrome DevTools 插件（`antigravity-plugins-official/plugin/chrome-devtools-plugin`），不依赖第三方浏览器 MCP 桥接。
- **按你的数据来源,可能需要:**
  - WRDS 账号(用美股/Compustat/CRSP 数据时)
  - CSMAR / CNRDS 账号(用中国数据时,一般走学校图书馆入口)
  - 使用知网高级检索或全文服务时，需要相应的访问条件。其他中文来源可以独立检索。

没有这些账号也能开始:选题、查新、研究设计、写作、预审都不需要数据账号。

---

## 2. 安装(约 5 分钟)

**用老师发的 ZIP 安装时**，先解压到准备长期保留的目录，进入含 `tools` 的那一层，跳过克隆和切换标签，按下方客户端命令安装。安装后保留套件目录，项目里的链接会指向它。

**用 Git 安装时**，确认 GitHub 已发布对应标签后，在终端执行以下命令。

```bash
# 1. 克隆仓库并切到本 release
git clone https://github.com/wyih/Auto-research-in-sleep.git
cd Auto-research-in-sleep
git checkout business-research-suite-v0.14.2
```

**Kimi Code 用户:**

```bash
# 2. 给你(或学生)的论文项目建个目录,然后装进去
mkdir -p ~/my-thesis
bash tools/install_aris_kimi.sh ~/my-thesis --groups business-research --office-author "你的名字"
```

**Codex / Antigravity 用户:**

```bash
mkdir -p ~/my-thesis
bash tools/install_aris_codex.sh ~/my-thesis --groups business-research --office-author "你的名字"
```

**Claude Code 用户:**

```bash
mkdir -p ~/my-thesis
bash tools/install_aris.sh ~/my-thesis --platform claude --groups business-research --office-author "你的名字"
```

**Windows 用户(PowerShell):**

```powershell
# 同上,先 git clone 并 checkout 到本 release
mkdir $HOME\my-thesis

# Codex 线(原生支持 Windows):
.\tools\install_aris.ps1 -ProjectPath $HOME\my-thesis -Platform codex -Groups business-research -OfficeAuthor "你的名字"

# Claude Code 线:
.\tools\install_aris.ps1 -ProjectPath $HOME\my-thesis -Platform claude -Groups business-research -OfficeAuthor "你的名字"

# Kimi 线:请改用 WSL,在 WSL 终端里跑上面的 bash 命令
```

> `--office-author` 用于 Word 结果包署名。项目首次安装该技能时需要明确填写。之后在同一套安装中增装其他技能，若本机已有有效署名，可以省略。更换作者时明确传入新姓名。

**确认装好了:**

```bash
ls ~/my-thesis/.agents/skills
```

本版安装应该看到 29 个条目,其中包括 `business-research-suite`、`business-research-pipeline`、`business-prereview` 等 28 个 skill 加一个 `shared-references`。Claude Code 线装在 `~/my-thesis/.claude/skills`,条目相同。

**验证引用追踪组件**　查新和综述共用随包安装的 [OpenAlex 引用追踪组件](../skills/shared-references/openalex-citation-snowball/README.md)。只需 Python 3.9 或更新版本，无需另装个人技能、第三方 Python 包或预先配置密钥。在论文项目目录里执行以下命令，看到 `--seed` 和 `--limit` 即表示脚本可调用。Claude Code 将 `.agents` 换为 `.claude`，Windows 将 `python3` 换为 `py -3`。

```bash
python3 .agents/skills/shared-references/openalex-citation-snowball/build_citation_graph.py --help
```

**按需安装附加入口:** 默认商科组保留 28 个 skill。需要开发研究工具、核对参考文献字段或使用公共网页检索备选时,分别追加 `research-implement-feature`、`citation-crosscheck` 或 `keenable-search`。例如,给已安装的 Codex 项目添加公共检索:

```bash
bash tools/install_aris_codex.sh ~/my-thesis --reconcile --skills keenable-search --skip-new
```

Kimi Code 使用 `install_aris_kimi.sh`;Claude Code 使用 `install_aris.sh --platform claude`。将示例中的 skill 名称换成所需入口,多个名称用逗号分隔。PowerShell 使用 `-Skills keenable-search -Reconcile -SkipNew`。这些入口只在相应任务需要时调用。

> 注意:**一个项目只装一条线**。如果这个项目之前装过 Codex 线,先 `bash tools/install_aris_codex.sh ~/my-thesis --uninstall`,再装 Kimi 线,反之亦然。两条线的卸载互不影响。Claude Code 线用 `.claude/skills` 和自己的清单 `.aris/installed-skills.txt`,不占用 `.agents/skills`;项目里已有 `.agents/` 时一定要带 `--platform claude`,否则安装器会自动转交 Codex 安装器。
>
> Claude Code 会优先使用 `~/.claude/skills/` 里的**同名个人 skill**(个人版本优先于项目版本)。如果你以前在个人目录放过这些商科 skill 的副本,项目里装的新版本会被遮住(安装器会列出这些同名副本):删除或改名那些个人副本后再用;临时只加载项目 skill 可以用 `claude --setting-sources project,local`,但这也会跳过个人 `CLAUDE.md` 和个人设置。

---

## 3. 第一次用:从一句话开始

进入项目目录,启动宿主:

```bash
cd ~/my-thesis
kimi        # Kimi Code 用户;Codex 用户用 codex;Claude Code 用户用 claude(要用浏览器时用 claude --chrome)
```

然后直接用自然语言说你要干什么,套件会自己路由到对应 skill。比如:

- 「我是会计专硕,想做 ESG 信息披露方向的实证论文,帮我生成几个选题」
- 「帮我评估一下这个选题:供应链金融与审计费用」
- 「我的初稿在 draft.md,帮我做一次送审前预审」

想显式走完整管线,也可以直接点名:

```
/business-research-pipeline 我要做一篇 MPAcc 学位论文,方向是 ……
```

`/business-research-suite` 是轻量路由(每次只选一个阶段),`/business-research-pipeline` 是显式全流程。

在 Claude Code 里,模型和推理强度由宿主决定,套件不绑定模型:会话中用 `/model`、`/effort` 切换,或启动时写 `claude --model opus --effort xhigh`。

---

## 4. 各阶段说明:你说什么,它产出什么

| 阶段 | 你大概这样说 | 它做的事 | 主要产出 |
|---|---|---|---|
| 选题 | 「帮我围绕 X 生成选题」 | 生成多个研究问题,给出理论路径和数据可得性评估 | 选题清单与排序 |
| 查新 | 「这个选题有人做过吗」 | 对 SSRN/NBER/期刊/工作论文找最近邻,判断增量与风险 | 查新报告 |
| 文献综述 | 「帮我梳理 X 领域的文献」 | 画文献版图、找核心对话;需要全文时走授权渠道获取并逐篇验证 | 综述 + 方法卡 |
| 文献精读 | 「帮我精读这篇外部论文」/「只核对表 4 的组间差异」 | 整篇精读梳理问题、识别和测度。只问一处时直接核对相关证据 | 三段式精读笔记或针对性答复 |
| 引用匹配 | 「给引言这段话找支持文献,只从这些候选论文里选」 | 将段落拆成可核对的主张,按直接支持、理论支持和文献对话匹配,记录来源版本及证据位置 | 主张地图 + 引用匹配表 + 可用措辞 |
| 研究设计 | 「帮我设计实证方案」 | 先分流方法(档案/实验/问卷/实地/案例/设计科学/规范),再做样本、变量、识别策略、模型、表壳和可行性检查 | 设计文档(案例研究会产出 `CASE_PROTOCOL.md`) |
| 拿数据 | 「帮我把数据拉下来」 | 按来源走路由:公开数据走数据源插件;WRDS 走 R/Postgres;CSMAR/CNRDS 走你浏览器登录态导出 | 数据文件 + 来源清单(`DATASOURCE_RECEIPT.json`) |
| 公开数据 | 「获取这些公司的 10-K、XBRL，或这些 FRED 指标」 | 校验 CIK、申报／事件日期、单位、频率和历史版本；走可用连接器或官方 API | 核验后的数据文件 + 定义与来源记录 |
| 文本指标 | 「从年报构建语调／不确定性／披露指标」 | 定义构念、分段评分、验证标签并汇总至研究单位 | 指标数据、代码与验证说明 |
| 分析 | 「按设计跑回归」 | 新分析默认用 R/fixest，已有项目按原有 R / Stata / Python 路线执行；脚本和输出都可复现 | 回归表、描述统计、图 |
| 结果打包 | 「把结果做成 Word」 | 生成独立学术风格 Word 结果包 | `results.docx` |
| 审计 | 「核一遍数字和引用」 | 逐项核对文稿数字 vs 分析输出、来源 vs 主张;裁定每个结论的证据上限 | 审计报告 |
| 写作 | 「按设计写初稿」 | 基于证据和(可选的)目标期刊/作者风格约束写作 | 论文初稿 |
| **预审** | 「帮我预审这篇初稿」/「这篇要投《XX》,帮我审一遍」 | 学位论文:按 MPAcc/硕士评审标准评价、写委员会式评语、给送审结论;期刊稿件:写可核查的审稿意见和目标期刊适配判断；用户或评审表要求时评分 | `THESIS_PREREVIEW.md` / `JOURNAL_PREREVIEW.md` |
| 修改 | 按预审的 P0/P1/P2 逐条改 | 每条修改路由回负责的 skill(数据问题回分析、主张越界回审计……) | 修改后的稿子 |
| 研究报告 | 「把这篇论文做成研讨会报告／讨论人幻灯片」 | 组织论点、精简表格、核验数字；按需要生成计时讲稿 | 可编辑报告、预览与所需讲稿 |
| 回复审稿 | 「帮我回复这些审稿意见」 | 解析意见、规划修订、写回复信 | 回复信 + 修订稿 |

全程有一本"护照"(`BUSINESS_RUN_PASSPORT.md`)记录项目材料、数据权限、阶段进度和验收门状态;AI 的工作分支和你确认过的决定分开记录,换电脑、换会话都能接上。

---

### 怎样读查新结论

查新会把选题里的用语换成论文常用的术语，用工作论文、学术索引或期刊交叉检索。初查结果太少时，先放宽地区、年份、方法等条件，再沿相关论文的参考文献和后续引用追查。报告会列出实际检索式、来源、放宽过的条件、引文线索和未查清的部分。指定只查某个文献库时，检索会留在该范围内。

涉及中国制度或需要查中文论文时，查新和综述会在授权范围内优先尝试知网高级检索，先查主题，再换篇名、关键词或摘要，分开检查期刊和学位论文。查题录无需下载全文。报告会区分知网库内实际检索、网页搜索和访问受限，说明哪些筛选条件真正生效。单独请求网页遇到 403，不能据此判断已授权浏览器能否使用知网。

如果知网需要登录、访问被拒或当前页面有真正阻断检索的验证码，会记录阻碍并继续查可用的国家哲学社会科学文献中心、万方或维普，再到期刊官网、高校学位库和中文引文中核对。即使知网可用，也会交叉核对其他允许的来源。限定文献库或封闭语料时始终遵守指定范围。

查新和综述会选少量最相关的论文，用 DOI、OpenAlex 编号或完整题名核对身份，分别追踪参考文献和后续引用。遇到同名、限流、无权限或引文缺失，保留可核记录，转查期刊和其他获准来源。中文论文还会在知网匹配的详情页查看引文网络，分别报告参考文献和引证文献。只有标题、打不开列表和明确为零要分开记录。

阅读报告时，先看最接近的研究比较了谁、衡量谁的结果、在什么时间衡量。例如，已有研究只考察顾客的购买意愿，仍需单独核对是否有人研究了实际购买。报告还会分列理论预测和文献综述。有人提出过某种解释，和有人实际检验过它，对选题的影响不同。综述提出的研究方向也要核对后续进展。

你提供的论文是检索线索。查新会按研究问题的接近程度和证据质量排序，说明同类比较、其他场景、相同结果的不同解释分别覆盖了什么。形成初步判断后，还会换一组术语或学科索引，不带已知作者和题名，再查一次最可能推翻这一判断的证据。报告会说明补查是否改变结论，以及哪些方向因访问受限仍有遗漏风险。

只有比较过最接近的证据、能说明实质增量时，才会给出 `clear`。检索不足以支撑判断时，报告会给出 `uncertain` 和下一步需要补查的内容。已有可靠证据直接涵盖核心主张时，会明确指出哪项主张已被研究过。

### 从分析脚本核对到正文

- **检查面板结构**　在估计固定效应、构造滞后项或开展事件研究前，可用 `data-analysis-bridge/scripts/check_panel_structure.py` 检查 CSV/TSV 面板（支持 `.gz`）。脚本核对主键是否重复或为空、观测期内是否断档，并分别报告单期单位占全部单位和去重后观测的比例。单期单位不提供组内变异，实际删除数以估计样本为准。
  - CSMAR/CNRDS 导出文件在表头下有一行说明时，加 `--skip-after-header 1`。检查年度连续性用 `--time-step 1`，同一整数期间需统一写法，单位代码可保留前导零。
  - 默认允许非平衡面板。研究设计要求严格平衡时加 `--require-balanced`。用 `--write-missing missing.csv` 导出缺失组合时，另选输出文件，避免覆盖原始数据。
  - 对 `.rds`、`.parquet` 或 `.dta` 文件，在 R 或 Stata 中做等价检查。
- **检查复现包**　说「请在干净副本里按说明重跑，逐项核对表、图和正文数字」。提供已授权的数据和入口命令。用模拟数据时，报告只确认流程能否运行。没有产生新文件、只留下表头或沿用了旧结果，都要说明。
- **核对 Word 正文**　让生成回归表的脚本同时导出 `in_text_numbers.csv`，每行写清数字名称、报告值和来源脚本。然后说「核对正文第 2 段的处理效应与 treated_estimate 是否一致」。同一个数出现在别的列里，不能证明引述正确。详见[数字核对说明](../skills/business-number-audit/references/number-audit-checklist.md)。
- **记录研究进展**　每轮估计前写下问题，之后记录运行过的全部设定、失败原因、代码和数据版本。输入改变后，受影响的旧结果要重跑才能用于新稿。交接时附上已确认的决策、放弃的方案、AI 用途和核验方式。

## 5. 数据从哪来(三条路)

1. **公开数据(最简单)**:`business-public-data` 处理 SEC EDGAR/XBRL 和官方宏观序列；支持已配置连接器与官方 API，并记录单位、频率和研究所需的历史版本。Kimi Code 下直接用官方数据源插件——Wind、S&P、SEC EDGAR、Yahoo Finance、国家统计局、FRED/IMF/世界银行、天眼查、国标法规、arXiv/Scholar、新华财经/财新。宏观、公告、标准、文献类需求优先走这里。
2. **WRDS**:有账号就配置好 R + Postgres,套件负责抽取、缓存、链接表和来源清单;大任务超时了会自动交接 SAS Cloud 路径。
3. **CSMAR / CNRDS / CNKI 门户**:需要你自己在浏览器里登录(套件不碰你的账号密码)。Kimi Code 用户装 Kimi WebBridge 扩展、Codex 用户通过 Computer Use 连接 Chrome、Claude Code 用户用 Claude in Chrome、Antigravity 用户用官方原生 `/browser`（Browser Subagent）或官方 `chrome-devtools-plugin`;套件借用你已登录的会话做检索和导出,下载文件会逐一校验。

---

## 6. 写完初稿:预审闭环

初稿完成后，可以直接说「帮我预审这篇论文」。预审会回查主要意见所依据的原文、表格和附录。已回答的问题会撤回或降级，重复意见会合并，暂时缺失的证据会单独说明。

**学生自评**　MPAcc 学生自审或明确请求教学练习时，先用自己的话说清最重要的发现和证据、最没把握的地方，以及和导师或合作者意见不同之处。没有分歧就据实说明。读完反馈后，逐条解释自己采纳、部分采纳或反驳的理由。导师评阅学生论文和期刊预审不要求先答三问。

**学位论文(答辩/送审前):**

1. 它先读你的初稿和相关材料,按 MPAcc 评审标准(非 MPAcc 用通用硕士标准)评价,对影响判断的实际证据缺口作出说明；用户或评审表要求时评分;
2. 输出 `THESIS_PREREVIEW.md`:委员会式评语(证据 → 判断 → 修改动作)+ 送审结论(可送审 / 大修后送审 / 暂不建议送审);
3. 评语里每条问题都带 P0(必须改)/ P1(应该改)/ P2(可选)优先级,并指明该回哪个 skill 去修。

**期刊稿件(投稿前自查):**

1. 说「这篇要投《XX期刊》,帮我按审稿人标准审一遍」——它会以审稿人口径写 `JOURNAL_PREREVIEW.md`:一段论文摘要、逐条主要意见(问题 → 为什么威胁结论 → 需要什么证据或分析才能解决)、次要意见;
2. 将作者宣称的贡献与设计、结果和最近邻文献支持的贡献作比较，并检查相关领域的构念、信息时点和推断问题；已有查新材料可用时一并核对;
3. 给出投稿建议(可投 / 小修后投 / 大修后投 / 暂不适合该刊),并判断论文与目标刊相关文献的关系；你要求择刊时再推荐其他期刊;
4. 实质问题与文字问题分开呈现。每条意见标明位置、证据状态、修改和解决条件；完整修改计划按 P0/P1/P2 路由回对应 skill，并说明有实际影响的先后依赖。

**修改后复审(两种稿件通用):** 改完说「重新预审」,它会核对修改项及受影响的结论；解决实际问题或项目流程需要时，再运行独立的数字或来源审计。仍有 P0 问题时会在送审／投稿判断中指出；用户或评审表要求时评分。

---

## 7. 以后怎么升级

**从 v0.14.1 升到 v0.14.2**　如果使用 ZIP，请保留原目录备份，将解压后的新版放在安装时使用的同一路径，在新版根目录执行下方对应的 `--reconcile` 命令。若使用 Git，等新版标签发布后再切换。重开客户端，在论文项目运行上面的 `--help` 检查。只更新聊天提示词不会安装脚本。

```bash
cd Auto-research-in-sleep
bash tools/smart_update_kimi.sh --apply --project ~/my-thesis
```

(不加 `--apply` 只看计划不动手。)它会拉取最新 release tag、移动本地仓库、并把新增/移除的 skill 同步进你的项目。Codex 线的 copy 安装用 `smart_update_codex.sh`。按照本指南固定 release tag 安装的 Codex 和 Claude Code 用户,先切到新标签,再同步项目条目:

```bash
cd Auto-research-in-sleep
git fetch origin --tags
git checkout business-research-suite-v0.14.2

# Kimi Code 线:
bash tools/install_aris_kimi.sh ~/my-thesis --groups business-research --reconcile --skip-new

# Codex / Antigravity 线:
bash tools/install_aris_codex.sh ~/my-thesis --groups business-research --reconcile --skip-new

# Claude Code 线:
bash tools/install_aris.sh ~/my-thesis --platform claude --groups business-research --reconcile --skip-new
```

升级会沿用已有的有效署名。若旧项目从未安装 Word 导出，或本机的署名配置缺失，请在命令末尾补上 `--office-author "你的名字"`。

项目中的符号链接随仓库版本更新;`--reconcile` 同步新增和移除的 skill。以后升级时把示例标签换成要安装的 Business Research Suite 版本。

**Windows 对照:** Codex 线在 PowerShell 里用 `.\tools\smart_update.ps1 -ProjectPath $HOME\my-thesis -TargetSubdir '.agents/skills' -Apply`;Kimi 线在 WSL 里跑上面的 bash 命令。

## 8. 卸载

```bash
bash tools/install_aris_kimi.sh ~/my-thesis --uninstall
# Claude Code 线:
bash tools/install_aris.sh ~/my-thesis --platform claude --uninstall
```

只删它自己 manifest 里管理的条目,不会碰你自己建的任何文件。

---

## 9. 常见问题

- **安装器报 CONFLICT、什么都不写** → 这个项目已被另一条线管理,先卸载那条线(见第 2 节末尾)。
- **提示要 `--office-author`** → 你选了 `results-to-docx`,补上 `--office-author "你的名字"` 即可。
- **数据下载失败/校验不过** → 先确认你在浏览器里已登录对应平台,且浏览器连接可用(Kimi 的 WebBridge 扩展 / Codex Computer Use 的 Chrome 连接 / Claude Code 的 `/chrome` 状态 / Antigravity 官方 `/browser` 与 `chrome-devtools-plugin`);仍不行就把报错原样发给宿主,它会检查下载面板、原生下载入口和实际保存的文件。
- **想知道审稿意见可信吗** → 审阅类 skill 默认是同族模型互审,结果诚实标注 `same-family / provisional`;需要跨族复审时,按 `docs/KIMI_ADAPTATION.md` 注册 `mcp-servers/llm-chat`。

## 近期技能增补

**v0.14.2** 为查新和文献综述接入知网高级检索、中文引文网络和随包安装的 OpenAlex 双向引用追踪。默认 28 个技能，引用追踪组件位于共享目录。

**v0.14.1** 修复查新容易漏掉异名研究和相邻领域论文的问题。查新、文献版图和引文匹配共用[检索规则](../skills/shared-references/business-literature-search.md)。完整研究流程会保留查新的证据和未决问题。默认仍安装 28 个技能。

**v0.14.0** 仍默认安装 28 个技能。指南开头按「单点试用」「完整实证论文」「高阶核查与工具」提供三条上手路径。

- **熟悉新数据与制度**　借鉴 John Barrios 的 `new-setting`，先查样本覆盖、信息可得时间、标识符变更、制度执行和字段定义，区分哪些缺口影响描述统计、哪些影响因果解释。只读代码审计不直接打开受限原始数据。
- **估计前检查面板**　新增流式脚本 `check_panel_structure.py`，检查主键、单期单位、内部断档与平衡性，可导出缺失组合。默认允许非平衡面板。
- **写作与图表**　修复 TeX 样稿正文提取并重算旧缓存。参考 Zhuang Liu 的写作、图表和原图核查方法，核对共识表述、正文与附录、图注和最终尺寸下的可读性，审阅意见标明原图位置。补充 LaTeX 数学符号、定理环境及 `booktabs`、`\input{}`、`threeparttable` 表格约定。
- **核对引文**　可按清单离线核对本地文献的题名与 DOI，识别中文章节边界和多 DOI 歧义。身份匹配后仍要读原文，判断能否支持正文主张。
- **修改学术报告**　采用 Lu Han 的 `econ-slides-skill` v0.4.1 做法，从现有幻灯片出发，只改指定页，核对讲稿和幻灯片数字。讨论人先查附录，最多聚焦三个关键问题，另行标明自己的计算。
- **安装后查找参考文件**　修复 Codex 和 Kimi 平铺安装后 11 个技能的 33 处输出协议链接。

v0.13.0 保留 28 个默认技能。除复现、正文数字核验和预审更新外，还增加了以下用法。

- **作者风格**　说「只用我执笔的部分建立风格档案」或「检查第三节是否符合我的档案」。可以用 `learn` 从修改中提炼一条限定范围的偏好，经你确认后保存。使用 `check` 时只检查，不改档案和原稿。
- **学术报告**　大纲先核对主张与证据，再按研究设计检查图表、时间窗口和推断。Beamer 定稿会检查缺字和未定义引用。
- **文献与 Wiki**　修复截短编号误判。正文链接不再触发旧页覆盖。显式更新同一篇论文时，旧内容保存在 Wiki 的 `history/papers/`。有歧义的旧验真结果会在下次使用时重查。

v0.12.0 增加外部论文精读（`paper-study`）。整篇精读还原研究问题、识别和测度，评估证据能支持的结论，并整理可复用的变量、数据与后续研究问题。只问某张表或某个变量时直接回答。只有 DOI 或论文链接时，先获取可验证的全文，再回到原请求。独立精读默认在聊天里交付，全文清单和方法卡按项目需要生成。导师也可以用原有的预审模式评阅学生稿件。

v0.11.0 新增 Google Antigravity 宿主适配(复用 `.agents/skills` 安装面与 `install_aris_codex.sh`),支持官方原生 `/browser`(Browser Subagent / `chrome-devtools-plugin`)浏览器路由(`antigravity_chrome`,不依赖第三方浏览器 MCP)、工作区沙箱下载与 Word 署名边界、`invoke_subagent` / `send_message` 原生隔离审稿与双盲引文核对路由。

v0.10.0 汇总 v0.9.2 之后的上游同步和外部来源更新:

- **研究工具开发:** 按需调用 `research-implement-feature`,先做出可运行的年报解析器、实体匹配器或变量计算工具,记录会影响样本和指标含义的实现选择。
- **参考文献字段核对:** 按需调用 `citation-crosscheck`,逐项核对 `.bib` 中的作者、年份、期刊和标识符;引文是否支持正文主张继续由 `business-claim-source-audit` 核验。
- **公共检索备选:** 增加免密钥的 `keenable-search`,保留现有学术来源、全文获取和方法提取顺序。
- **预审与 PDF 核验:** 对齐样本、时期、分母、单位和估计口径后再比较数字;区分已核实的纠错、实质限定和可选建议;PDF 表格中的空白单元格与抽取差异回到原页核对。
- **研究报告:** 用户要求交互式或逐步展开讲解时,加入渐进展示、统一图表口径和完整静态讲义的指导,继续使用所需的 PPTX、Beamer 或网页格式。
- **可选外部写作模型:** 用户或项目明确选择且已配置时调用,再核对研究设计、估计结果、引文和作者声音。常规写作与默认审稿方式保留。

Codex、Kimi Code、Claude Code 与 Antigravity 共用本发行标签。完整来源版本和采用理由见[外部来源更新核对](BUSINESS_SUITE_UPSTREAM_REVIEW.md)。

v0.9.2 为 `business-lit-review` 增加 `reference_match` 模式,用于给具体句子或段落匹配文献。你可以说「给引言第二段找引用,优先近五年的会计期刊」或「只在我提供的论文里找支持这两句话的证据」。输出逐项对应主张、引用角色、核验结论、来源版本和证据位置,并提供可用的引用措辞；具体方法和机制陈述按需要核对全文。已有引用的准确性由 `business-claim-source-audit` 使用同一套规则核验。

v0.9.1 补充 Cochrane/McCloskey/Shapiro 写作传统的可选全稿指南、学术文本编辑方法，以及会计和金融领域的预审检查。你可以说「按 Cochrane 风格修改这一节」或「清理套话并保留原有论证和证据强度」；已有稿件按你的要求保留组织与声音。分析继续以 R/fixest 为新项目默认，Python 文本预处理也可接回 R 估计。文献检索沿用现有来源、全文获取与综合流程。

v0.9.0 新增公开数据、文本指标与研究报告三个技能，并加强计量诊断、Python 面板、实证图表和经济量级说明。当前版本提供 28 个商科技能,支持 Codex、Kimi Code 与 Claude Code,包括 Claude Pro 订阅登录及 Claude in Chrome 浏览器适配。[比较与吸收说明](BARRIOS_BUSINESS_SUITE_COMPARISON_CN.md)。
