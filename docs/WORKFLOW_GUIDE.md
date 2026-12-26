# 典型业务场景组合指南

本指南给出几条高频实务链路的推荐技能组合与提示词写法。各客户端若支持显式指定技能，可在提示词中直接写出技能 ID。

## 场景 1：撰写招股书“业务与技术”及行业问询回复

**推荐组合**：`ipo-legal-business-writing` + `ipo-filing-writing` + `ipo-writing-style-diction` + `ipo-finance-revenue-margin`（涉及量价与毛利率时）

**提示词示例**：

> 请加载 `ipo-legal-business-writing` 与 `ipo-filing-writing`。根据我提供的行业资料和产品收入构成，起草招股说明书“第五节 业务与技术”中行业主管部门与监管政策、行业市场空间、公司竞争地位三节。市场空间数据必须区分第三方机构测算与客观统计口径并标注来源；写作措辞与表格口径遵循 `ipo-writing-style-diction`。

## 场景 2：股权代持还原与对赌清理专项说明

**推荐组合**：`ipo-legal-business-writing` + `ipo-nonfinancial-response` + `history-verification` + `equity-structure-analysis`

**工作顺序**：

1. 用 `history-verification` 梳理工商变更、出资凭证与验资复核链条，先列事实时间轴。
2. 用 `equity-structure-analysis` 穿透核查代持形成与解除后的实际持有人、一致行动关系及特殊权利条款。
3. 用 `ipo-legal-business-writing` 组织代持“形成背景 → 演变情况 → 解除过程 → 结论”四段式披露，对赌清理按“终止履行 / 自始无效 / 未行使 / 无恢复条款 / 无其他利益安排”逐项核对。
4. 如需形成问询回复正文，再叠加 `ipo-nonfinancial-response` 与 `ipo-due-diligence-procedures` 补齐核查程序与核查意见。

## 场景 3：财务问询中“收入增速与毛利率背离”回复

**推荐组合**：`ipo-filing-writing` + `ipo-finance-revenue-margin` + `ipo-due-diligence-procedures` + `ipo-writing-style-diction`

**要点**：

- 先做量价拆分、单位成本与两因子毛利率变动测算，再按板块与同行业可比公司口径做对照；可参考 `ipo-finance-boards-industries` 的行业表达范式。
- 涉及业绩下滑或期后业绩波动时联用 `ipo-finance-trends-hot-topics` 的趋势归因模板，避免只写宏观套话。
- 核查部分按 `ipo-due-diligence-procedures` 明确函证、走访、终端穿透与资金流水核查范围，不虚构未执行的程序或比例。

## 场景 4：收入穿行底稿批量核查

**推荐组合**：`ipo-walkthrough-testing`（可选配合 `inquiry-material-citation` 管理底稿索引）

**工作顺序**：

1. 向用户确认控制表文件与目标单据根目录，先读取控制表基准字段。
2. 在本地离线完成 OCR 初筛与关键页目视复核，建立合同—出库—运单—验收—发票—回款对应表。
3. 核对金额、数量、序列号与日期顺序，区分“实质差异”与“提示事项”，不改动原始 PDF。
4. 输出单 PO / 单客户核查底稿，并将底稿编号与后续问询回复证据引用对应起来。

## 场景 5：全套申报材料提交前一致性体检

**推荐组合**：`ipo-material-precheck-assistant` 统筹，按问题分发至专项技能。

- 文件是否齐全 → `ipo-material-precheck-checklist`
- 章节与披露项是否完整 → `ipo-material-precheck-completeness`、`prospectus-chapter-check`
- 跨文件财务与法律数据是否一致 → `ipo-material-precheck-consistency`
- 募投表述与手续是否冲突 → `ipo-material-precheck-investment-project` + 三个 `fundraising-doc-comparison-*` 技能
- 风险揭示是否空泛 → `ipo-material-precheck-risk-disclosure`
- 多轮修订留痕与版本说明 → `filing-version-management`
