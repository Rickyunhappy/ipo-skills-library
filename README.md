# IPO Skills Library — IPO 财务、法律及业务技能库

一套面向投行、律师、会计师及拟上市企业证券事务团队的 **IPO 全周期 Agent Skills 技能库**，共 **34 个技能**。覆盖招股说明书撰写（财务、法律及业务）、尽职调查与穿行核查、审核问询回复、申报材料初审与跨文件一致性校验，以及底稿流程和公告原文获取。

> **设计特点**
> - **样本提炼体例**：核心撰写规范基于 214 家沪深主板、创业板、科创板、北交所公开申报文件（招股说明书、问询回复）提炼，形成“1 个主入口 + 8 个撰写子技能 + 法律与业务姊妹篇”的体系。
> - **财务 / 法律 / 业务三线并重**：既有收入毛利率、费用资产、现金流股份支付等财务专题，也有历史沿革、代持对赌、实控人、同业竞争等法律专题，以及行业政策、竞争格局、核心技术与经营模式的业务专题。
> - **写作与核查闭环**：不止提供行文模板，还配套核查程序表述、尽调清单、单据穿行勾稽、底稿引用追踪、材料初审和募投跨文件比对。
> - **主流 Agent 兼容**：遵循通用 `SKILL.md`（YAML frontmatter + Markdown 指令）规范，可用于 Kimi Work、Claude Code、Codex、OpenCode、WorkBuddy 等支持本地技能目录的客户端。

---

## 一、目录结构与规模

所有技能统一放在 `skills/<skill-name>/SKILL.md` 下（含 `scripts/` 的技能附带可执行辅助脚本）：

```text
ipo-skills-library/
├─ skills/                        # 34 个独立技能目录（唯一技能真源）
│  └─ <skill-name>/
│     ├─ SKILL.md                 # 触发描述、适用场景、撰写/核查规范
│     ├─ scripts/                 # 可选：辅助核查或下载脚本
│     └─ references/              # 可选：模板、清单或参考文件
├─ catalog.json                   # 机器可读目录（分类、版本、描述、标签）
├─ docs/
│  └─ WORKFLOW_GUIDE.md           # 典型业务场景的组合调用流程与提示词示例
├─ scripts/
│  └─ validate_skills.py          # 结构与敏感信息自检脚本
├─ .gitignore
└─ LICENSE                        # MIT License
```

### 分类总览

| 分类 | 数量 | 代表技能 |
| --- | ---: | --- |
| 申报撰写与财务/法律/业务范式 | 10 | `ipo-filing-writing`、`ipo-writing-style-diction`、`ipo-due-diligence-procedures` 等 |
| 尽职调查与穿行核查 | 8 | `dd-checklist-ipo`、`due-diligence-question-list-assistant`、`dd-interview-minutes` 等 |
| 审核问询回复与材料引用 | 3 | `regulatory-inquiry-response-ipo`、`inquiry-material-citation`、`inquiry-question-classifier` |
| 申报材料初审与一致性校验 | 10 | `ipo-material-precheck-assistant`、`ipo-material-precheck-checklist`、`ipo-material-precheck-completeness` 等 |
| 项目流程与披露信息获取 | 3 | `filing-version-management`、`ib-co-signing-summary`、`cninfo-disclosure` |

---

## 二、技能路由：该先加载哪一个？

不同 Agent 客户端对多技能的自动触发方式略有差异，推荐按下面的**主入口路由**显式组合：

```text
用户的任务是什么？
├─ 起草/修改整份申报文件、财务问询或综合问询
│    └─ 主入口：ipo-filing-writing
│         ├─ 财务类 → 追加 ipo-finance-revenue-margin / expenses-assets / cash-equity / trends-hot-topics / boards-industries
│         ├─ 法律与非财务高频专题 → 追加 ipo-nonfinancial-response
│         └─ 任何正文润色/核查部分 → 追加 ipo-writing-style-diction、ipo-due-diligence-procedures
│
├─ 起草招股书“法律部分”或“业务与技术”章节、回答法律/业务问询的披露结构
│    └─ 专项入口：ipo-legal-business-writing（与 ipo-filing-writing、ipo-nonfinancial-response 联用）
│
├─ 收到整轮问询函，先做拆题、分工、进度与证据管理
│    └─ regulatory-inquiry-response-ipo（正文规范仍回到 ipo-filing-writing 体系）
│         └─ 配套：inquiry-question-classifier、inquiry-material-citation
│
├─ 进场尽调、股权/沿革/同业竞争/关联交易核查、单据穿行
│    └─ dd-checklist-ipo / due-diligence-question-list-assistant 制定方案
│         └─ 专项核查：history-verification、equity-structure-analysis、competition-analysis、related-party-transaction-scan、ipo-walkthrough-testing
│
└─ 申报前体检、跨文件数据核对、版本与募投比对
     └─ 综合入口：ipo-material-precheck-assistant
          └─ 按需细分：precheck-checklist / completeness / consistency / investment-project / risk-disclosure、prospectus-chapter-check、fundraising-doc-comparison-*、filing-version-management
```

### 各技能完整描述

### 申报撰写与财务/法律/业务范式（10 个）

| 技能目录 | 技能说明 | 核心标签 |
| --- | --- | --- |
| [`ipo-filing-writing`](skills/ipo-filing-writing/SKILL.md) | 撰写和校对 IPO 申报文件的总入口（招股说明书、招股书、问询回复、落实函回复、上市委问询回复，第五版214家样本规范）。当用户提到“IPO申报”“投行”“申报文件”“招股说明书”“招股书”“审核问询”“问询回复”“落实函”“上市委问询”等提示词，或涉及发行上市申报材料起草、修改、润色、体例搭建、板块定位、披露口径统一时自动引用本技能，并按专题路由调用对应子技能。 | 招股说明书、申报文件、第五版 |
| [`ipo-writing-style-diction`](skills/ipo-writing-style-diction/SKILL.md) | 撰写或修改投行申报文件（招股说明书、招股书、问询回复、落实函回复）时的行文风格、措辞梯度、归因话术、免责限定、表格口径与交叉引用规范。当用户提到投行、申报文件、IPO申报、问询回复，或要求润色申报表述、把握措辞强弱、设计披露表格、处理期后数据与多轮交叉引用时自动引用本子技能。 | 行文风格、措辞梯度、交叉引用 |
| [`ipo-due-diligence-procedures`](skills/ipo-due-diligence-procedures/SKILL.md) | 撰写或审核投行申报文件与问询回复中的中介机构核查程序、核查意见、收入真实性核查、终端销售穿透、函证异常处理、资金流水核查及监管专项指引对照。当用户提到投行核查、核查程序、核查意见、函证、走访、穿行、终端穿透、资金流水、2-18、5-17、申报文件核查时自动引用本技能。 | 核查程序、函证走访、资金流水 |
| [`ipo-finance-revenue-margin`](skills/ipo-finance-revenue-margin/SKILL.md) | 撰写投行申报文件和问询回复中的营业收入、量价拆分、收入确认、总额法/净额法、外销收入、毛利率两因子分解、连环替代、可比公司毛利率对比与敏感性分析。当用户提到收入变动、毛利率、量价拆分、收入确认、单价单位成本、敏感性测算、财务分析或投行申报文件时自动引用。 | 收入确认、毛利率、量价拆分 |
| [`ipo-finance-expenses-assets`](skills/ipo-finance-expenses-assets/SKILL.md) | 撰写投行申报文件和问询回复中的销售/管理/研发/财务费用、研发人员与研发领料、应收账款账龄与逾期回款坏账、存货库龄跌价与订单覆盖率、寄售VMI、固定资产转固折旧与产能、商誉减值。当用户提到期间费用、研发费用、应收账款、存货、固定资产、在建工程、商誉减值、财务分析、投行申报文件时自动引用。 | 期间费用、应收存货、减值 |
| [`ipo-finance-cash-equity`](skills/ipo-finance-cash-equity/SKILL.md) | 撰写投行申报文件和问询回复中的经营现金流勾稽、净现比背离、票据还原、现金流为负应对与转正预测、偿债能力矩阵、股份支付公允价值与分摊、政府补助经常性损益划分。当用户提到现金流为负、经营现金流、票据贴现背书、股份支付、公允价值分摊、政府补助或投行申报文件财务分析时自动引用。 | 现金流、股份支付、政府补助 |
| [`ipo-finance-trends-hot-topics`](skills/ipo-finance-trends-hot-topics/SKILL.md) | 撰写投行申报文件和问询回复时按收入/毛利率/现金流/应收/存货趋势快速匹配归因模板，并应对2025H2-2026近期高频审核关注点（期后业绩下滑2-9、经销商穿透、上市前分红、退市风险、总额净额、高新税收、会计差错等）。当用户提到业绩下滑、期后业绩、上市标准、上市前分红、二次申报差错、近期审核关注点、投行申报文件或问询回复时自动引用。 | 业绩下滑、期后业绩、审核热点 |
| [`ipo-finance-boards-industries`](skills/ipo-finance-boards-industries/SKILL.md) | 撰写投行申报文件和问询回复中的主板/创业板/科创板/北交所财务分析差异、板块定位量化论证，以及半导体、生物医药、汽车零部件、军工、航空、消费、化工新材料、仪器仪表、软件互联网、无人机低空经济、石油天然气装备行业的专属财务撰写范式。当用户提到板块定位、创业板三创四新、科创板科创属性、北交所创新特征、行业财务特点、投行申报文件时自动引用。 | 板块定位、行业财务、科创属性 |
| [`ipo-nonfinancial-response`](skills/ipo-nonfinancial-response/SKILL.md) | 撰写 IPO 审核问询回复、落实函回复、招股说明书相关章节的非财务专题：实际控制人认定与无实控人、二次申报、关联交易公允性、单一客户依赖、募投项目必要性与募集资金运用、市场空间测算、对赌协议清理、军工脱密披露、高管变动、新三板北交所特殊要件。当用户提到问询回复、非财务问题、实控人、对赌清理、募投项目、关联交易、二次申报、军工脱密、投行、申报文件时自动引用。 | 实控人、对赌清理、关联交易 |
| [`ipo-legal-business-writing`](skills/ipo-legal-business-writing/SKILL.md) | 撰写与审核 IPO 招股说明书法律及业务章节（发行人基本情况、业务与技术、公司治理与独立性、其他重要事项）以及法律类、业务类审核问询回复的系统规范。覆盖历史沿革与出资瑕疵、股权代持还原、对赌清理、实控人认定、独立性与同业竞争、关联交易公允性、行政处罚与诉讼、资产权属与知识产权、资质认证，以及行业政策、市场空间、竞争地位、核心技术、经营模式、客户供应商与 8 类行业回复范式。当用户提到 IPO 法律部分、业务与技术、法律问询、业务问询、历史沿革、股权代持、对赌协议、同业竞争论证或关联交易公允性时加载本技能，并与 ipo-filing-writing 主体系联用。 | 法律业务、业务与技术、独立性 |
### 尽职调查与穿行核查（8 个）

| 技能目录 | 技能说明 | 核心标签 |
| --- | --- | --- |
| [`dd-checklist-ipo`](skills/dd-checklist-ipo/SKILL.md) | 生成覆盖业务、财务、法律等领域的 IPO 尽职调查问题清单，并按核查模块拆解问题优先级、所需资料与访谈对象。当用户需要制定 IPO 尽调清单、访谈提纲、进场核查计划或尽调资料需求列表时使用。 | 尽调，问题清单，尽职调查、尽调清单、业务财务法律 |
| [`due-diligence-question-list-assistant`](skills/due-diligence-question-list-assistant/SKILL.md) | 设计结构化尽职调查问题清单与访谈提纲，覆盖管理层问答、业务核查、财务核查、法务尽调以及客户/供应商访谈。当用户需要把模糊尽调目标拆解为可执行问题框架、管理层问答口径或访谈提纲时使用。 | 访谈提纲、问题拆解 |
| [`dd-interview-minutes`](skills/dd-interview-minutes/SKILL.md) | 将尽调访谈录音转写稿或零散笔记整理为规范访谈纪要，提炼关键事实、存疑问题与后续核查行动并分类归档。当用户需要整理管理层/客户/供应商访谈纪要、提取访谈要点或形成尽调访谈底稿时使用。 | 访谈纪要、录音整理 |
| [`history-verification`](skills/history-verification/SKILL.md) | 核验拟上市企业历史沿革的完整性、合法合规性及信息披露准确性，覆盖历次增资股权转让、出资瑕疵、代持还原与国资/集体资产变动。当用户需要核查工商沿革、出资程序或历史沿革披露一致性时使用。 | 历史沿革，股权变更，合规核验、历史沿革、股权变动、出资合规 |
| [`equity-structure-analysis`](skills/equity-structure-analysis/SKILL.md) | 梳理发行人股权结构并穿透核查股东背景，识别股权代持、突击入股、特殊权利安排（对赌/回购/优先权）及控制权稳定性风险。当用户需要绘制股权穿透图、分析股东适格性或排查特殊股东权利条款时使用。 | 股权结构，股东核查，代持识别、股权穿透、股份代持、特殊权利 |
| [`competition-analysis`](skills/competition-analysis/SKILL.md) | 梳理控股股东、实际控制人控制的其他企业及关联方业务，从产品、用途、工艺、客户渠道等维度识别同业竞争并设计解决路径。当用户需要排查同业竞争、论证不构成重大不利影响的同业竞争或拟定资产注入/业务切割方案时使用。 | 同业竞争，关联方，业务独立性、同业竞争、关联方、业务独立性 |
| [`related-party-transaction-scan`](skills/related-party-transaction-scan/SKILL.md) | 扫描识别潜在关联方与关联交易，核查关联交易披露的完整性、定价公允性、商业必要性及是否存在利益输送或关联交易非关联化。当用户需要建立关联方清单、比对交易对手重合或论证关联交易公允性时使用。 | 关联交易，关联方，公允性、关联方识别、公允性、利益输送 |
| [`ipo-walkthrough-testing`](skills/ipo-walkthrough-testing/SKILL.md) | 对收入或采购穿行测试底稿（合同、出库单、运单、验收单、发票、回款凭证等影印件）进行 OCR 辅助识别、单据链对应、日期/数量/型号/金额勾稽及差异分级，输出可复核的穿行核查底稿。当用户提到穿行测试、穿行核查、单据核对、前十大收入真实性核查时使用。 | 穿行测试、单据勾稽、收入真实性 |
### 审核问询回复与材料引用（3 个）

| 技能目录 | 技能说明 | 核心标签 |
| --- | --- | --- |
| [`regulatory-inquiry-response-ipo`](skills/regulatory-inquiry-response-ipo/SKILL.md) | 统筹 IPO 审核问询回复、落实函回复及上市委问询回复的项目推进：拆解问题、划分保荐人/律师/会计师责任、组织核查材料清单与进度跟踪。当用户需要搭建整轮问询回复框架、分工台账或材料组织方案时使用，正文撰写配合 ipo-filing-writing 体系。 | 问询统筹、落实函、上市委问询 |
| [`inquiry-material-citation`](skills/inquiry-material-citation/SKILL.md) | 规范 IPO 问询回复中的底稿证据与外部资料引用，统一引用编号、文件名、页码/章节及索引格式，确保每项结论可追溯。当用户需要为问询回复添加底稿索引、核对引用一致性或整理核查证据链时使用。 | 底稿索引、证据链、引用规范 |
| [`inquiry-question-classifier`](skills/inquiry-question-classifier/SKILL.md) | 对交易所 IPO 审核问询问题按财务、法律、业务、募投等专题智能分类，识别核心关注点与风险等级，划分保荐机构、律师、会计师回复责任及优先级。当用户收到问询函需要拆解问题清单、统计专题分布或制定回复分工时使用。 | 问题分类、责任划分、优先级 |
### 申报材料初审与一致性校验（10 个）

| 技能目录 | 技能说明 | 核心标签 |
| --- | --- | --- |
| [`ipo-material-precheck-assistant`](skills/ipo-material-precheck-assistant/SKILL.md) | IPO 申报材料综合初审入口：对招股说明书、申报稿、问询函回复、法律意见书等文本进行完整性、一致性、风险披露与表述合规自查，输出分级问题清单与修改建议。当用户提供申报材料问“有没有问题/帮我看看”、准备提交前质检或整理初审意见时使用。 | 材料初审、自查清单、综合质检 |
| [`ipo-material-precheck-checklist`](skills/ipo-material-precheck-checklist/SKILL.md) | 对照 IPO 申报要求系统检查申请文件清单的齐备性，识别缺失文件、版本不符或签署盖章遗漏并生成补正建议。当用户需要核对申报材料目录、检查受理必备文件或编制文件补正清单时使用。 | 文件清单，初审，合规检查、申报清单、文件齐备性 |
| [`ipo-material-precheck-completeness`](skills/ipo-material-precheck-completeness/SKILL.md) | 检查招股说明书各章节及必备披露事项的完整性，对照信息披露格式准则识别缺章少节、未响应披露项或模板占位残留。当用户需要核对招股书章节齐备性、检查格式准则覆盖情况时使用。 | 招股书，章节检查，信息披露、招股书章节、披露完整性 |
| [`ipo-material-precheck-consistency`](skills/ipo-material-precheck-consistency/SKILL.md) | 交叉核对招股说明书、审计报告、法律意见书及问询回复中的关键财务数据、股权信息与重大事项表述，定位勾稽差异与口径冲突。当用户提到不同文件数据对不上、跨章节数字不一致或需要专项一致性核查时使用。 | 财务数据，一致性检查，数据核对、跨文件核对、财务一致性 |
| [`ipo-material-precheck-investment-project`](skills/ipo-material-precheck-investment-project/SKILL.md) | 检查募投项目的合规性、必要性与可行性论证及信息披露完整性，覆盖备案环评、用地、投资测算、产能消化与募集资金投向。当用户需要初审募投章节、核查募投手续或评估募投披露充分性时使用。 | 募投项目，可行性，合规检查、募投项目、募投合规、产能消化 |
| [`ipo-material-precheck-risk-disclosure`](skills/ipo-material-precheck-risk-disclosure/SKILL.md) | 检查招股说明书风险因素披露的完整性、针对性与重大性排序，识别模板化套话、弱化风险表述及披露不充分事项。当用户需要审查风险因素章节、提炼公司特有风险或补充风险揭示时使用。 | 风险因素，信息披露，风险提示、风险因素、重大性、针对性 |
| [`prospectus-chapter-check`](skills/prospectus-chapter-check/SKILL.md) | 全面检查招股说明书各章节内容的完整性、准确性和合规性，从章节结构、数据勾稽、法规引用与文字体例维度输出问题定位与修订建议。当用户需要逐章审阅招股书质量、做申报前通稿检查时使用。 | 招股书，章节检查，信息披露、招股书检查、合规披露、章节质检 |
| [`fundraising-doc-comparison-prospectus`](skills/fundraising-doc-comparison-prospectus/SKILL.md) | 对比招股说明书中募集资金运用章节与其他申报文件（可研、备案文件、发行保荐书、问询回复等）的一致性，核对项目名称、金额、投资构成与建设周期。当用户需要核对招股书募投口径与其他材料是否冲突时使用。 | 募投资金，文件对比，一致性、募投一致性、招股书比对 |
| [`fundraising-doc-comparison-legal-opinion`](skills/fundraising-doc-comparison-legal-opinion/SKILL.md) | 对比法律意见书中募投项目土地、备案、环评等合规性表述与招股说明书披露口径的一致性，识别程序瑕疵表述冲突或遗漏。当用户需要交叉核对律师募投意见与招股书募投章节时使用。 | 法律意见书，募投资金，文件对比、法律意见书、募投比对 |
| [`fundraising-doc-comparison-inquiry-response`](skills/fundraising-doc-comparison-inquiry-response/SKILL.md) | 对比问询回复中募投项目相关回复与招股说明书披露的一致性，重点核对投资明细、建设进度、产能规划与效益测算口径。当用户需要检查募投专项问询回复与招股书或前期回复是否矛盾时使用。 | 问询回复，募投资金，文件对比、问询回复、募投核对 |
### 项目流程与披露信息获取（3 个）

| 技能目录 | 技能说明 | 核心标签 |
| --- | --- | --- |
| [`filing-version-management`](skills/filing-version-management/SKILL.md) | 管理 IPO 申报材料的版本演进，对比不同申报稿/回复稿的差异，追踪修订位置并生成版本更新说明与一致性核对清单。当用户需要整理多轮申报材料版本、撰写修订对照表或核查全套文件版本统一时使用。 | 版本管理、修订对照 |
| [`ib-co-signing-summary`](skills/ib-co-signing-summary/SKILL.md) | 生成投行内部立项、质控、内核等会签文件摘要，汇总各部门及委员意见、跟踪会签决议落实与待办事项。当用户需要整理投行会签意见、提炼内核关注点或编制会签进度台账时使用。 | 投行会签、内核质控 |
| [`cninfo-disclosure`](skills/cninfo-disclosure/SKILL.md) | 下载 A 股/港股上市公司定期报告、IPO 招股说明书原文及券商研报清单：财报与招股书走巨潮资讯网，港股走披露易，研报走东方财富。自动筛选正本并排除摘要/更正版本，当用户需要下载财报、招股书 PDF、公告原文或查询研报清单时使用。 | 巨潮资讯、公告下载、招股书下载 |

---

## 三、安装方法

克隆仓库到本地（路径不含特殊字符更稳妥）：

```bash
git clone <本仓库的Git地址>
cd ipo-skills-library
```

### 方式 1：复制到客户端技能目录（通用）

将整个技能文件夹（含 `SKILL.md` 的那一级目录）复制到客户端的技能根目录，保持**一个技能一个同名文件夹**：

- **项目级使用（Claude Code 等）**：复制 `skills/*` 到 `<你的项目>/.claude/skills/`。
- **用户级使用**：复制 `skills/*` 到客户端的用户技能根目录（例如 `~/.claude/skills/` 或对应客户端的托管技能目录）。
- 复制后重启会话或执行客户端的技能刷新命令，确认技能索引中出现 `name`（如 `ipo-filing-writing`）。

### 方式 2：直接指向仓库 `skills/` 目录（OpenCode 等）

支持配置额外技能搜索路径的客户端，可直接把本仓库的 `skills/` 绝对路径加入配置，后续 `git pull` 即可更新。例如 OpenCode 配置片段（路径按实际克隆位置填写）：

```json
{
  "skills": ["<本仓库绝对路径>/skills"]
}
```

> **避免重复加载**：同一个技能不要同时放在两个会被扫描的目录中，否则可能因同名定义冲突或被重复触发。

---

## 四、辅助脚本与依赖说明

- **纯文本技能**：撰写规范、法律业务范式、问询统筹等大多数技能只包含指令与规则，**无需安装任何 Python 包**。
- **辅助脚本**：部分尽调与初审技能在 `scripts/` 下提供命令行辅助工具（生成问题清单、核查脚本或报告整理）。请先阅读对应 `SKILL.md` 中的参数说明，再用 `python skills/<技能名>/scripts/<脚本名>.py --help` 查看用法。
- **可选依赖**：少量脚本使用 `pandas`；`cninfo-disclosure` 下载港股公告的子模块使用 `playwright`。仅在使用到对应功能时再安装：

  ```bash
  pip install pandas playwright
  playwright install chromium   # 仅港股披露易自动化下载需要
  ```

- **披露原文获取合规**：`cninfo-disclosure` 通过公开网站接口检索和下载公告，请控制请求频率、仅用于合规研究与尽调，并核对下载文件的标题、版本与披露日期。

---

## 五、运行质量自检

仓库内置只读自检脚本，检查技能目录与 frontmatter 完整性、`name` 与目录名一致性、`catalog.json` 同步情况以及常见本机路径/个人标识残留：

```bash
python scripts/validate_skills.py
```

输出 `ALL CHECKS PASSED` 即表示通过。

---

## 六、使用纪律与免责声明

1. **案例学习 ≠ 本公司事实**：撰写规范中引用的上市公司简称均来自公开披露文件，仅用于说明论证结构与表达范式。严禁把参考案例的财务数据、客户名称或核查结论直接写成本公司事实。
2. **法规时效性**：证券发行法规、审核问答与交易所业务指南更新较快，技能中提及的条款编号或窗口指导应在动笔前回溯证监会、交易所、巨潮资讯网等官方现行文本核验。
3. **保密与未公开信息**：使用本技能库处理真实项目底稿时，请遵守所在机构与客户的保密制度。涉及未公开申报材料、客户或供应商信息时，优先使用本地模型/离线工具处理，不要擅自提交外部云服务。
4. **专业判断责任**：本技能库提供的是写作范式、核查清单与流程辅助，不构成法律意见、审计意见或保荐代表人的专业结论。最终申报文件应由具备相应资质的中介机构人员复核并签字确认。

---

## 七、许可证

本仓库以 [MIT License](LICENSE) 开源。`skills/cninfo-disclosure/` 目录同时保留其自身的 `LICENSE.txt`（同为 MIT License），相关版权与许可条款以该目录文件为准。
