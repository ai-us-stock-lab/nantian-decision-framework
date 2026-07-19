# Nantian Fixed Report Output

Use this file when the user wants a final PDF report, a fixed report structure, a company analysis report, an internal business plan, or names a company and asks to research, analyze, study, or evaluate it. The report is an operator-facing decision artifact, not a chat answer.

## Core Rule

The final deliverable is a fixed-structure PDF report with a source working file. The agent may ask for missing private context, but must also work under incomplete information.

Named-company research defaults to this final deliverable. The user does not need to say `PDF`, `report`, or `file`. A quick discussion, initial screen, interim note, research plan, or chat-only answer is valid only when the user explicitly narrows the output that way.

Do not finish a named-company research task with a long Markdown answer in chat. Continue until the editable source, final PDF, visual manifest, page screenshots, seven-category delivery package, and all required gate results exist. The final response must link the PDF, delivery index, and all seven delivery categories, and may summarize the conclusion briefly.

For final mature-company and public-company research, also apply `company-delivery-package.md`. The task remains incomplete until the seven user-facing categories, `delivery_index.md`, `report_delivery_manifest.json`, and delivery gate exist. Supporting research files must be exposed through the delivery index rather than left as invisible internal artifacts.

The report must be reader-facing. Do not leak the agent's internal workflow into the final report. Internal concepts such as route, mode, primary/secondary lens, output shape, framework stack, question-first task, demand-first task, and tool choice are for the working process only.

Never fabricate missing facts. Use these labels:

- Provided: supplied by the user or local artifact.
- Sourced: verified from external or official sources.
- Inferred: reasoned from available evidence or proxies.
- Assumed: necessary working assumption, explicitly stated.
- Missing-material: unknown and may change the conclusion.
- Missing-nonblocking: unknown but unlikely to change the current conclusion.

If a fact is publicly or commercially available, use `research-execution.md` instead of asking the user to guess it. Ask the user only for private context, internal data, internal goals, resources, constraints, and firsthand observations.

## Audience And Decision Owner Lock

Before drafting the final report, lock one primary reader and one primary decision. The report may serve secondary uses, but it must not switch voices across sections.

Choose one primary reader:

- Internal operator / management reader.
- Investment research reader.
- Product or business owner.
- Content/editorial user.

Choose one primary decision:

- understand the company and decide whether to continue tracking, invest time, invest capital, build a product, enter a market, pause, or run a specific test.

Rules:

- Write every page for that reader's current knowledge level and decision need.
- Do not mix internal workbench language, public content language, investment memo language, and product planning language in the same final report.
- Do not mention "future content outlet", "content only", "routing", or agent-process context unless the user explicitly asks for a content strategy document.
- If the reader is assumed to know nothing about the target, the first page must make the company or project legible before giving conclusions, evidence, or plans.
- If the report has multiple possible readers, state the primary reader in the source working file and remove sections that only serve another reader.

## Company Analysis Report: First Page

The first page decides whether the report feels useful. It must assume the reader does not already know the target company. It must answer: "What is this company, how is it doing, what is the core judgment, what did this report prove, and what should I believe after reading it?"

Default stance: a final company report is the result of research, not an application to do more research. Do not frame the main purpose as "whether the company deserves next-stage deep research" unless the user explicitly asks for a screening memo or research-priority memo.

The first page must contain only reader-facing material. It must remain readable at the typography thresholds below; do not force every possible report element onto page 1.

Required on page 1:

1. Report title
   - Use a plain title such as `Robinhood 公司分析报告` or `Robinhood: 交易平台向综合金融账户的演化是否成立`.
   - Do not use internal labels such as "路由", "投资判断为主", "商业判断为辅", "Report Delivery Mode", or "Nantian module".
2. Company in one paragraph
   - Say what the company does, who it serves, how it makes money, and what scale/stage it is in.
   - Do not assume the reader knows the company's products, acronyms, business lines, or revenue model.
3. Main conclusion
   - Give the report's actual judgment after research.
   - Use decisive but bounded language: "Robinhood 的证据显示它正在从交易应用扩展为更综合的零售金融账户；这一变化的持续性取决于订阅、账户资产和跨产品利润能否穿越交易周期。"
4. Main judgment and proof status
   - State the primary judgment in one sentence.
   - Say what this report proved, partially proved, failed to prove, or disproved.
5. Three evidence-backed findings
   - Use sourced facts or derived analysis, not framework labels.
6. Compact operating and financial snapshot
   - Show only the 4-6 metrics that make the company and conclusion legible.
   - State the period, unit, and source directly in the table or chart.

Include on page 1 only when the page remains readable without shrinking text:

7. Recent changes and why they matter
   - Use a natural Chinese heading such as `近期变化及其影响` or `最近发生了什么`.
   - Name the immediate trigger: new disclosure, key operating indicator inflection, product expansion, valuation change, regulation, competitive shift, or user-provided reason.
   - Do not use literal English-shaped headings such as `为什么是现在`, `Why now`, or `So what` in a Chinese report.
8. What the report used to prove it
   - Name the proof methods in plain language: filings, key operating indicator trends, revenue change breakdown, product/pricing analysis, competitor comparison, user-group comparison, valuation-implied expectations, customer/operator evidence, or regulatory review.
9. Three unresolved questions
   - Put limitations after the main conclusion and proof summary, not before them.
   - Only include questions that would change the conclusion.
10. Recommended action
   - State the reader's next action, monitoring table, owner/deadline if known, and stop condition.

Move optional items to page 2 when needed. Page 1 must never use smaller text, compressed rows, or stacked full-width tables merely to preserve a checklist.

Do not put disclaimer-style exclusions on the first page unless the user explicitly asks for a compliance memo. Avoid first-page sentences such as "本报告不回答买卖、目标价、收益承诺、仓位." Keep the research boundary in the working source. Put a material use boundary in the relevant analysis section or appendix only when the reader needs it.

## Internal Business Plan: First Page

The first page introduces the project. It is not an internal decision page, approval form, or recommendation card.

Required on page 1:

1. Project title and date
2. Project in one sentence
   - State what the project provides, for whom, and in which concrete scene.
3. Project introduction
   - Explain the target user or customer.
   - Explain the problem or costly workflow the project addresses.
   - Explain what product or service the project provides and how the user would use it.
   - Explain the current substitute or workaround when known.
   - State the current stage and what has actually been built, tested, sold, or observed.
4. Compact project snapshot
   - Use only 4-6 reader-facing facts when available, such as first customer, offer, delivery form, current stage, price hypothesis, or evidence status.

Do not put `内部决策页`, `build / test / pause / reject`, top reasons, top uncertainties, or an approval request on page 1. Put evidence, recommendations, tests, constraints, and stop conditions in their relevant later sections. Do not create a standalone `对象、目标和约束` section. Keep the exact object and internal goal in the working source; place material time, budget, team, or legal constraints in the validation path, operating plan, or risk section where they change the plan.

## Banned Final-Report Language

Never put these internal phrases in the final report body or first page unless the report is explicitly about the framework itself:

- 路由
- 主模式 / 辅模式 / primary mode / secondary mode
- 投资判断为主；商业/产品判断为辅
- 内容只作为未来出口
- question-first / demand-first task
- output shape
- load framework / load reference
- agent / skill / module
- Object-Need-Substitute-Outcome gate
- 本报告不回答买卖、目标价、收益承诺、仓位

Translate internal analysis into reader-facing language:

```text
Internal: 路由：投资判断为主；商业/产品判断为辅。
Report: Robinhood 的核心问题在于：一次性交易用户能否转化为更稳定、更高价值的金融账户用户。

Internal: 决策问题：是否具备进入机构级深研的现实基础？
Report: 经过本轮研究，Robinhood 已具备从"交易应用"重新定义为"零售金融账户平台"的部分证据，但这个核心判断仍需要账户留存和跨产品利润贡献继续验证。

Internal: 本报告不回答买卖、目标价、收益承诺、仓位。
Report: 本文用于公司分析、核心假设验证和内部决策讨论，不作为交易执行文件。
```

## Core Judgment Proof Contract

Every serious report must have a proof chain. Do not write a collection of observations.

At the start of the report, define:

1. Main judgment
   - The one claim the report is really testing.
2. Supporting judgments
   - Usually 3-5 claims that must be true for the main judgment to hold.
3. Proof method
   - Which data or analysis can prove each claim.
4. Evidence result
   - Proved, partially proved, not proved, disproved, or still unknowable.
5. Implication
   - What this changes about the company judgment, business plan, or action.

Use this table in the report:

```text
Core judgment: ...
Why it matters: ...
Proof method: ...
Evidence used: ...
Result: proved / partially proved / not proved / disproved / unknowable
Implication: ...
Counterevidence or disproof condition: ...
```

If the report cannot name the main judgment and proof method, it is not ready for PDF delivery.

## Evidence-To-Claim Traceability

Every important claim must be traceable. Do not let facts sit in one part of the report and conclusions sit somewhere else without a bridge.

For each core judgment and supporting judgment, record:

1. Claim.
2. Source or source class.
3. Period covered.
4. Extracted fact or number.
5. Derived analysis performed.
6. What the evidence proves.
7. What the evidence does not prove.
8. Disproof condition or contrary evidence.

Rules:

- One important claim needs at least one evidence row, one derived table, or one explicit assumption/gap label.
- Do not use words like "显然", "本质", "长期确定", "必然", "核心护城河", "正在成为", or "证明了" unless the proof table names the evidence and the disproof condition.
- If the evidence is directional but incomplete, write "部分支持" and state the missing confirming evidence.
- If the evidence only shows correlation, do not write it as causation.
- If the conclusion depends on a derived calculation, include the calculation table or an appendix note.
- If a statement cannot be traced to evidence, move it to assumptions, questions, or hypotheses. Do not leave it in the conclusion.

Minimum proof table columns:

```text
判断
为什么重要
证据或数据来源
分析方法
证据结果
仍不能证明什么
推翻条件
对结论的影响
```

## Language Precision Contract

Do not use compressed abstraction as if it were insight. A normal operator, investor, or internal reader who has not followed the conversation must understand every key sentence.

Rules:

- Define the company, product, customer, and business model before making strategic claims.
- Write final reports in plain Chinese. Do not use English research jargon when a clear Chinese phrase exists.
- Define uncommon abbreviations on first use in the body, tables, chart titles, and footnotes. Do not assume the reader knows finance, product, or company-specific acronyms.
- Do not use metaphor labels such as "关系路由器", "信任层", "操作系统", "入口", "基础设施", "飞轮", or "平台" unless the report immediately defines the concrete mechanism.
- Avoid "X 正在成为 Y" sentences unless followed by:
  - what X is in concrete terms
  - what Y means operationally
  - which behaviors/data prove the transition
  - what would disprove it
- Replace abstract nouns with operating mechanisms: user action, money flow, data flow, product path, cost line, revenue line, retention behavior, or switching behavior.
- Do not simplify so far that the claim becomes vague. Short language is not the same as clear language.
- Do not use contrast-slogan sentence patterns in final reports. They sound like public writing, not analysis.

### Chinese Editorial Language

Write headings and transitions as a Chinese analyst or operator would naturally say them. Do not translate English report headings word for word.

Use:

```text
近期变化及其影响
最近发生了什么
这对公司判断意味着什么
公司如何建立优势
下一步需要关注什么
```

Avoid:

```text
为什么是现在
Why now
So what
How to win
What must be true
```

The Chinese replacement must explain the actual topic. Do not replace one empty heading with another empty heading.

### Branded Product Naming Rule

Assume the reader does not know a company's branded product names. Give every material branded product, membership, account type, program, or company-specific metric a reader-safe display name that combines the brand with its plain category. Explain it on first use and keep using the reader-safe name throughout the report.

For serious mature-company reports, build the `product_dictionary` required by `company-analysis.md` and include a reader-facing `产品与业务说明表`. Add a `reader_safe_display_name` field. A brand name alone is not a definition or an acceptable later shorthand. The wording must remove ordinary-language ambiguity; for example, use `Robinhood Gold 付费会员服务` on first use and `Gold 付费会员` or `Gold 付费会员体系` afterward.

For the first mention, include the relevant parts of:

1. Product category: paid membership, credit card, brokerage account, retirement account, software product, marketplace, or other plain category.
2. User and entry condition: who can use it, whether payment, invitation, deposit, or another condition is required.
3. Concrete benefit: what the user receives or can do.
4. Price or economic condition when material.
5. Company role: subscription revenue, asset retention, transaction activity, financing, customer acquisition, or another concrete mechanism.

Example:

```text
Bad: Gold 订阅用户达到 434 万。
Bad: Robinhood Gold 是付费会员服务。Gold 会员达到 434 万。
Better: Robinhood Gold 付费会员服务（下文简称 Gold 付费会员）允许用户按月或按年付费，获得更高的闲置现金收益率、较低的保证金借款成本、退休账户奖励以及申请 Gold 信用卡等权益。Gold 付费会员达到 434 万。
```

Use the reader-safe display name in body text, headings, tables, chart titles, axis labels, relationship diagrams, captions, alt text, source labels, and page furniture. Do not revert to the bare brand after the definition. If the branded product appears first in a table or chart, define it in the title, subtitle, table note, or immediately preceding sentence, then retain the category in every later label.

### Numeric Sentence Rule

Do not compress financial changes into sign-and-number fragments. Every important number must tell the reader what changed.

For a change statement, include:

1. Period or comparison basis.
2. Business line or metric name.
3. Direction: increased or decreased.
4. Full number and unit.
5. What the change means for the conclusion, when material.

Bad:

```text
加密 -1.18 亿美元；预测 +1.01 亿；保证金融息 +0.83 亿
```

Better:

```text
与上年同期相比，加密货币交易收入减少 1.18 亿美元；预测市场收入增加 1.01 亿美元；保证金贷款利息收入增加 8300 万美元。后两项基本抵消了加密货币交易收入下降的影响，收入来源正在发生变化。
```

Rules:

- In prose and explanatory table cells, do not use `+` or `-` as a substitute for `增加` or `减少`.
- A bare number such as `0.83 亿` is incomplete. Repeat the currency and metric or place them in an unambiguous column header.
- Put units in every number or in the table/axis header. Do not make the reader infer whether a figure is dollars, users, percentage points, or growth rate.
- State whether a percentage is a level, a percentage-point change, or a year-on-year/quarter-on-quarter growth rate.
- Use the same unit within one comparison. Convert `0.83 亿美元` to `8300 万美元` when that is easier to read.
- If multiple changes can be added because they use the same period and accounting definition, state the net effect. Do not add incomparable metrics.

Final-report banned sentence patterns:

```text
不是 A，而是 B
并非 A，而是 B
不是因为 A，而是因为 B
与其说 A，不如说 B
表面是 A，实际是 B
看似 A，本质是 B
not A but B
not only A but B
no longer only A
rather than A, B
```

Rewrite them as direct analytical claims:

```text
Bad pattern: A contrast turn that asks the reader to admire the sentence.
Better pattern: State the actual claim first, then describe A as background, partial driver, or excluded explanation.

Example:
Bad: Robinhood 的核心问题[forbidden contrast pattern].
Better: Robinhood 的核心问题在于：一次性交易用户能否转化为更稳定、更高价值的金融账户用户。交易量反弹只解释短期收入波动，不能单独证明账户价值提升。
```

Final-report banned terms and replacements:

```text
产品承诺 -> 产品帮用户完成什么 / 用户实际得到什么
可能创造的消费者剩余 -> 用户为什么觉得更划算、更省事或更值得
消费者剩余 -> 用户觉得值不值得换 / 用户得到的好处是否大于成本
公司价值捕获 -> 公司怎么赚钱 / 公司怎么留住利润
价值捕获 -> 怎么赚钱 / 怎么留住利润
必须检查的泄漏 -> 需要核查的风险 / 利润流失点
泄漏 -> 风险 / 利润流失 / 价值流失
bridge -> 变化拆解 / 来源拆解
revenue bridge -> 收入变化拆解 / 收入来源拆解
profit bridge -> 利润变化拆解 / 利润来源拆解
growth bridge -> 增长来源拆解
thesis -> 核心判断 / 核心假设
sub-thesis -> 支撑判断 / 子假设
cohort -> 用户分组 / 同期用户组
cohort proxy -> 用户分组推断
ARPU -> 单用户收入
KPI -> 关键经营指标
dashboard -> 监控表 / 经营看板
kill condition -> 停止条件 / 推翻条件
falsifier -> 证伪条件 / 推翻证据
center law -> 关键经营比例 / 核心约束
unit ratio -> 单位经济比例 / 单位指标
cross-sell -> 交叉销售 / 带动用户购买更多产品
economics -> 收入、成本和利润结构
venue concentration -> 订单流过度集中在少数交易场所
```

If an English abbreviation is unavoidable because it is the company's disclosed metric, define it on first use in Chinese and then use the company term consistently.

## Abbreviation Rule

Uncommon abbreviations must be explained the first time they appear. The first mention must include:

1. Chinese name.
2. English full name when relevant.
3. Abbreviation.
4. One plain-language sentence explaining what it means in this company.

Format:

```text
净利息收入（Net Interest Income，NII）：平台从用户现金、保证金贷款、证券借贷或其他生息资产中获得利息收入，扣除付给用户或资金方的利息成本后的净额。
```

Bad:

```text
NII 增长推动收入结构改善。
```

Better:

```text
净利息收入（Net Interest Income，NII）增长，说明 Robinhood 从用户现金、保证金贷款等生息资产中获得的净利息贡献提高。它能降低公司对交易量的依赖，但会受利率和用户现金余额变化影响。
```

Apply this rule to:

- financial metrics: NII, EBITDA, EPS, FCF, SBC, AUC, AUM, NIM, CAC, LTV, GMV, TPV.
- product and operating metrics disclosed by the company.
- regulatory, market-structure, and accounting abbreviations.

If an abbreviation appears only once, prefer the Chinese full name and omit the abbreviation.

## Table Header Contract

Tables in final reports must use plain-language headers. A table header should tell the reader what the column answers. Do not use framework nouns, consulting nouns, or untranslated finance/strategy shorthand as headers.

Bad table headers from working drafts:

```text
产品承诺
可能创造的消费者剩余
公司价值捕获
必须检查的泄漏
```

Use reader-facing headers:

```text
产品/业务线
用户实际得到什么
用户为什么觉得值得继续用
公司怎么赚钱或留住利润
需要核查的风险或利润流失点
```

Before finalizing any table, run this check:

- Can a non-specialist reader understand every column without asking what the term means?
- Does each header describe a concrete user result, money flow, cost, risk, behavior, or decision?
- Are English abbreviations translated or defined at first use?
- Does the table avoid vague words like promise, value capture, surplus, leakage, layer, router, flywheel, ecosystem, and economics?

Example:

```text
Bad: Gold 正在成为关系路由器。
Better: Robinhood Gold 付费会员服务允许用户付费获得现金、借款、退休账户和信用卡相关权益。要判断这项会员体系是否提高了客户价值，需要检查 Gold 付费会员是否比非会员使用更多产品、存入更多资产、留存更久，并贡献更稳定的经常性毛利。
Required evidence: Gold 付费会员渗透率、跨产品采用、付费会员/非会员单用户收入或毛利、留存、弱交易周期中的行为变化。
Required figure: 产品关系图 + Gold 付费会员/非会员用户分组对比表。
```

## Visualization Contract

A serious company report must include charts, tables, or relationship diagrams. Text-only reports are acceptable only for short memos.

Read and apply `report-visual-standard.md` for the approved B+C page grammar, chart-selection rules, SVG production pipeline, visual manifest, and screenshot review. The minimum package below defines analytical coverage; `report-visual-standard.md` defines how that coverage must be made readable.

Minimum visual package for mature-company reports:

1. 业务地图
   - who the customer is, what product lines exist, how money flows, and where costs/risks sit.
2. 收入和利润变化拆解表
   - revenue by segment or source, margin trend, and what drove the change.
3. 关键经营指标趋势表
   - users/accounts/assets/volume/subscription/product adoption or other company-specific operating indicators.
4. 核心判断证明表
   - each core judgment, evidence, proof status, and disproof condition.
5. 竞争和替代关系图
   - direct competitors, market substitutes, product substitutes, and switching basis.
6. 产品/账户关系图
   - required whenever the report claims a product links users, accounts, behaviors, data, or revenue streams.
7. 风险和停止条件表
   - risk, metric to watch, threshold, and action.

Also required for public-company investment reports:

- 产品与业务说明表
- 收入、成本和关键经营驱动的十年预测表
- 现金流折现估值表
- 经济利润或超额回报估值表
- 按比较目的选择的同类公司估值表
- 当前股价隐含经营预期表
- 主要假设敏感性表和基本/乐观/悲观情景表
- 模型一致性检查表

Minimum visual package for internal business plans:

- 第一客户工作流图
- 市场替代和产品替代表
- 价值差距和切换摩擦表
- 2% 小实验计划
- 30/60/90 天经营看板

If source data is insufficient for a real chart, make a clearly labeled schematic or evidence table and state what data would turn it into a measured chart.

## Narrative Order

A final report should read like the result of research, not a record of the agent's uncertainty.

Default order for a company analysis report:

1. What the company/project is.
2. What question the report answers for the reader.
3. Main conclusion.
4. What evidence supports, weakens, or disproves the conclusion.
5. Diagrams/tables that make the mechanism visible.
6. Risks, uncertainty, missing data, and what would reverse the conclusion.
7. Recommended action and monitoring plan.

Default order for an internal business plan:

1. What the project is, whom it serves, what problem it addresses, and what it provides.
2. First customer, real scene, and current substitute.
3. Demand evidence and what remains unverified.
4. First offer and validation path.
5. Market entry, business model, and revenue/cost logic.
6. Operating plan, material constraints, and owners.
7. Risks and stop conditions.

Rules:

- Do not open with limitations, disclaimers, route labels, research-permission language, or "whether to do more research".
- Put material limitations after the conclusion and proof summary.
- Put source manifests, data-gap registers, and assumptions logs in appendices unless a gap directly changes the first-page conclusion.
- If the report is an interim memo rather than a final report, say "interim memo" in the title. Do not disguise an unfinished research memo as a final PDF report.

## PDF Layout And Visual Hierarchy Standard

The PDF must look like a usable report, not a raw Markdown printout.

Use the B+C standard in `report-visual-standard.md`: research-atlas structure for mechanisms and proof, editorial rhythm for page hierarchy and reading pace. The approved reference image is for visual calibration only; future reports must use their own company data, argument, and page count.

Minimum layout requirements:

- Use a report-type-specific first page with clear hierarchy. A company report shows the company description, main conclusion, proof status, and key findings. An internal business plan explains the project, target user, problem, offer, current substitute, and current stage.
- Use section breaks and page breaks deliberately. Avoid one continuous wall of headings, bullets, and tables.
- Every chart, table, or diagram has a title and a one-sentence takeaway.
- Wide tables must be split, narrowed, or moved to appendix. Do not let dense tables carry the whole argument.
- If a mechanism involves products, users, money flow, data flow, competitors, substitutes, or risks, show it as a relationship diagram or table.
- Do not use raw working labels as figure/table titles.
- Do not include placeholder visuals. A schematic is acceptable only when it clearly represents the current evidence and is labeled as a schematic.

### Typography, Contrast, And Table Spacing

Use these defaults for an A4 Chinese report unless an existing approved template is stricter:

- Body text: 10.5 pt minimum; prefer 11-12 pt with 1.35-1.55 line spacing.
- First-page summary, project introduction, conclusions, and callouts: 10.5 pt minimum. Do not shrink them to fit more content on page 1; move lower-priority material to page 2.
- Table body: 9.5 pt minimum. If a table needs smaller text, split it, shorten it, rotate the page, or move detail to the appendix.
- Footnotes and source notes: 8.5 pt minimum.
- Section headings: visually distinct from body text through size, weight, spacing, or a restrained rule; do not rely only on color.
- Dark fills, including dark green table headers, must use white or near-white text. Never place black or dark-gray text on a dark fill.
- Light fills must use dark text. Target at least 4.5:1 contrast for normal text and 3:1 for large text.
- Give each table 8-12 pt of white space above and 10-16 pt below. A table must not touch the preceding or following paragraph, border, callout, or another table.
- Give table cells 5-7 pt vertical padding and 6-8 pt horizontal padding. Avoid rows that look compressed around the text.
- Keep key tables visually prominent by using whitespace and hierarchy, not by shrinking surrounding text.
- On an A4 portrait page, prefer 3-4 readable columns. Split wider tables or use landscape pages when the information cannot be simplified without loss.
- On page 1, use at most one main full-width table plus one compact metric strip or small side table. Do not stack several full-width tables from the title to the footer.
- Use the dark accent color selectively for the title band, one emphasized table header, or a conclusion callout. Do not turn every section into a dark bar.
- A practical company-report page 1 is: title and date; company explanation plus main conclusion; one compact metric area; three findings; one emphasized table or chart. A practical internal-business-plan page 1 is: title and date; one-sentence project explanation; project introduction; one compact project snapshot. Put evidence detail, recommendations, tests, constraints, monitoring, and appendices later.

Before delivery, render the PDF and inspect at 100% zoom on a normal laptop screen. Check the first page, the densest table page, and at least one diagram page. The report fails visual review if the reader must zoom in to read body text, dark headers use dark text, tables touch adjacent content, or the first page is made legible only by reducing the font size.

A PDF fails delivery if:

- it contains no chart, relationship diagram, or decision table for a serious company report;
- the first page is mostly process notes, disclaimers, or framework labels;
- in a company report, the main conclusion appears only after several pages of setup;
- the report uses tables with columns the reader cannot understand without knowing the framework;
- the report has no visible proof chain from evidence to conclusion.
- body text, key first-page text, table text, or footnotes fall below the size thresholds above;
- dark-filled headers or callouts use dark text;
- tables have no visible white space above and below;
- compressed sign-and-number fragments replace complete financial explanations.

## Input Intake

Accept as little as:

- company or project name
- basic description
- maturity hint if known
- report purpose if known

Useful but optional:

- jurisdiction and industry
- public ticker or private status
- product/service
- target customer
- current revenue, users, traction, or key operating indicators
- founder/team constraints
- available budget and time horizon
- internal decision to be made

If the route is unclear, ask 1-3 questions, maximum 4:

1. Is this an existing operating company, a new business line, or an idea/business plan?
2. Who will use this report internally, and what decision should it change?
3. What private facts do you already know that are not available online?
4. What information must not be assumed?

If the user does not answer, proceed with stated assumptions and mark them in the report.

## Report Type Classifier

Choose one primary output:

1. Company Analysis Report
   - Use for mature or operating companies with meaningful operating history, public disclosures, observable products, customers, revenue/key operating indicators, or enough market data to analyze.
   - Public companies default here unless the user is asking about a new initiative rather than the whole company.
2. Internal Business Plan
   - Use for immature companies, pre-revenue projects, early traction, new business lines, founder ideas, market entry plans, or cases where the main job is building the business rather than judging an established one.
   - This is for internal operators, not investors. Do not use pitch-deck language, TAM theater, fundraising slogans, or vanity storytelling.
3. Hybrid
   - Use when an existing company is evaluating a new business line. Analyze the parent/company context briefly, then write the core output as an Internal Business Plan for the new line.

## PDF Production Workflow

For final deliverables:

1. Create a report workspace in the current project unless the user specifies another path.
2. Produce a canonical Markdown source file first.
3. Build or attach the research artifacts when serious research is required:
   - `source_manifest`
   - `evidence_table`
   - `data_gap_register`
   - `analysis_tasks`
   - `derived_tables`
   - `product_dictionary`
   - `forecast_model`
   - `model_checks`
   - `chapter_evidence_map`
4. Create the B+C visual design read and `report_visual_manifest.json` from `assets/report-visual-manifest.template.json`.
5. Generate quantitative and relationship charts as SVG using Observable Plot or another proven chart library. Keep chart data and chart-generation source beside the report.
6. Convert the editable source into a PDF using the available document/PDF workflow.
7. Render page screenshots and inspect the opening page, densest table page, relationship page, forecast/sensitivity pages when applicable, and an all-page thumbnail board.
8. Keep the source file, chart source/data, SVG figures, visual manifest, screenshots, and PDF. Do not make the PDF the only editable artifact.
9. Run the content and visual pre-delivery gates. Fix failures before delivery unless the user explicitly asks for a rough draft:
   - `python -X utf8 scripts/report_quality_gate.py <report.md>`
   - `python -X utf8 scripts/report_visual_gate.py <report_visual_manifest.json>`
10. Build the seven-category company research package, `delivery_index.md`, and `report_delivery_manifest.json`; run `python -X utf8 scripts/report_delivery_gate.py <report_delivery_manifest.json>`.
11. For a serious company report, compare the draft against at least two lawful professional benchmarks when available: one sell-side or independent research report and one fund, industry, or company-specific long-form research piece. Use the comparison to test information hierarchy, evidence depth, chart usefulness, source notes, forecasts, risks, and valuation treatment. Do not copy restricted text, proprietary models, or tiny-font density.

### Professional Benchmark Comparison

Use professional reports as quality controls, not as authority and not as visual templates to copy.

Check:

- Does page 1 explain the company, state the judgment, show key numbers, and identify major risks without requiring the reader to decode the framework?
- Does each major claim have a chart, table, model, or cited fact that supports it?
- Are historical facts separated from forecasts and analyst assumptions?
- Are sources and periods visible beside each figure or table?
- Are catalysts, risks, and valuation assumptions expressed as measurable conditions?
- Does the report show a financial forecast or scenario table when the decision requires one?
- For a public-company investment report, does the model include ten forecast years, operating drivers, cash-flow discount valuation, economic-profit or excess-return valuation, relative valuation, market-implied expectations, and sensitivity analysis?
- Does every substantive chapter include a sourced data table, chart, model, or relationship diagram and state what it proves and cannot prove?
- Are company-type accounting classifications and customer-asset/customer-liability treatments explicit?

Rules:

- Prefer publicly available or properly licensed reports. Do not use leaked, client-only, or redistribution-restricted research in an external model or shared artifact.
- Cross-check company facts against filings and official disclosures. A professional report is still an analyst's interpretation.
- Record conflicts of interest, holdings, ratings, and report dates before adopting any conclusion.
- Do not copy professional-report weaknesses: unexplained abbreviations, promotional language, compressed tables, or body text that requires zooming.

Suggested filenames:

```text
YYYY-MM-DD_<company>_nantian_analysis_report.md
YYYY-MM-DD_<company>_nantian_analysis_report.pdf
YYYY-MM-DD_<company>_internal_business_plan.md
YYYY-MM-DD_<company>_internal_business_plan.pdf
```

## Fixed Structure: Company Analysis Report

Use this structure for mature companies.

1. Company Introduction and Main Conclusion
   - company name
   - date
   - company in one paragraph: what it does, who it serves, how it makes money, current scale/stage
   - main conclusion
   - core judgment and proof status
   - 3 evidence-backed findings
   - compact operating and financial snapshot with 4-6 key metrics
   - recent changes or recommended action only when they fit without shrinking text; otherwise move them to the relevant later section
2. Company Snapshot
   - product/service
   - customer
   - geography
   - revenue model
   - current scale
   - relevant history
   - define every material branded product on first use using the product dictionary
3. Core Judgment and Proof Chain
   - core judgment
   - 3-5 supporting judgments
   - proof method for each judgment
   - evidence used
   - proof status
   - counterevidence or disproof condition
4. Business Map and Product Relationship Diagram
   - customer/product/revenue map
   - product relationship map when products reinforce or route users to one another
   - money flow and risk locations
   - definitions for any strategic labels used
   - product and business explanation table: what each product is, who uses it, what the user gets, how the company earns money, and major costs/risks/partners
5. Demand and Substitute
   - real customer or user scene
   - market substitute
   - product substitute
   - why demand exists now
   - whether the value gap exceeds switching friction
6. Revenue, Cost, and Business Model
   - historical and forecast revenue structure by material source
   - cost structure by material category and operating driver
   - key operating ratio or core constraint
   - profit model risk
   - whether monetization damages the demand loop
7. Growth, Penetration, and Market Structure
   - penetration evidence
   - market expansion or replacement logic
   - customer acquisition path
   - 90-9-1 separation where relevant
8. Industry Structure and Macro Variables
   - industry demand, penetration, value chain, regulation, and profit pools
   - macro variables only when the report shows the mechanism, measurable exposure, affected financial line, and scenario treatment
   - at least one sourced industry or macro visual with a company-specific implication
9. Competitive Position
   - direct competitors
   - market substitutes
   - peers selected separately for product, revenue model, balance-sheet/regulatory risk, and valuation purpose
   - where each comparison is valid and where it fails
   - scale effect
   - network effect
   - switching cost, trust, data, distribution, regulation, or workflow advantage
10. Management, Operations, and Capital Allocation
   - management behavior
   - operating maturity using 433
   - process victory / result victory / order victory
   - governance or regulatory constraints
11. Financial Analysis and Ten-Year Forecast
   - growth source breakdown
   - growth-regime classification and near-term, transition, convergence, and terminal stages
   - demand, share, price or mix, capacity, acquisition, currency, and base-effect contributions where material
   - margin and cost trend
   - cash flow or owner-earnings view
   - balance sheet risks
   - key operating indicator table
   - company-type accounting classification and any customer-asset/customer-liability treatment
   - at least three historical years and ten annual forecast years for public-company investment reports
   - operating drivers, three scenarios, share count, and dilution
   - terminal demand drivers and reinvestment-return consistency
12. Market Expectations and Valuation
   - only if investment-relevant
   - current consensus or market-implied expectations
   - cash-flow discount valuation using a company-type-appropriate cash-flow definition
   - economic-profit or excess-return valuation
   - relative valuation with purpose-matched peers
   - reverse valuation showing what the current price assumes
   - sensitivity analysis and base/upside/downside scenarios
   - continuing-value share, terminal assumptions, non-operating adjustments, and share-count reconciliation
   - what must be true to justify current expectations
13. Stage Judgment and Strategic Posture
   - N0 / N1 / N2 or non-investment maturity stage, explained in plain language if used
   - incremental fact
   - consensus shift
   - demand / scale / network / profit path
   - fitting strategy for the stage
14. Risks and Stop Conditions
   - core judgment risks
   - evidence risks
   - timing risks
   - regulatory/legal risks
   - stop conditions and monitoring metrics
15. Recommended Actions
   - next decision
   - next research/action queue
   - owner and deadline if known
16. Appendices
   - source manifest
   - evidence table
   - data gap register
   - derived tables
   - assumptions log
   - product dictionary
   - detailed ten-year forecast and valuation model
   - model consistency checks
   - chapter evidence map

## Fixed Structure: Internal Business Plan

Use this structure for immature companies, new business lines, and business plans.

1. Project Introduction
   - project/company name
   - date
   - one-sentence explanation: what the project provides, for whom, and in which scene
   - target user or customer
   - problem or costly workflow
   - product or service and how the user uses it
   - current substitute or workaround when known
   - current stage: what has actually been built, tested, sold, or observed
   - compact project snapshot with 4-6 reader-facing facts when available
2. First Customer and Real Scene
   - narrow first customer
   - painful workflow
   - current workaround
   - why this customer cares now
3. Market Substitute and Product Substitute
   - market substitute: pond, budget pool, behavior, or job being replaced
   - product substitute: exact product, workflow, person, brand, or service being displaced
   - value gap and switching friction
4. Demand Evidence
   - user-provided evidence
   - external evidence
   - inferred evidence
   - missing-material evidence
   - 90-9-1 split: traffic, interest, real users
5. User Value and First Offer
   - what the product helps the user do
   - price and hidden switching cost
   - emotional, status, trust, or convenience value
   - why the user feels the benefit is larger than the cost
   - first usable version and any minimum trust/emotional value required
   - what is deliberately excluded
6. Proof Path and 2 Percent Test
   - smallest reversible test
   - duration and budget
   - success metric
   - stop condition
   - what the test will prove and what it cannot prove
7. Go-To-Market and Opening Path
   - user-first or traffic-first
   - first channel
   - first sales motion
   - chasm proof for practical majority
   - trust-building path
8. Business Model
   - customer segments
   - value proposition
   - distribution
   - customer relationship
   - revenue
   - cost
   - core resources
   - key activities
   - partners
   - effective area
9. Revenue, Cost, and Per-User/Per-Order Economics
   - who pays
   - pricing hypothesis
   - delivery cost
   - acquisition cost
   - support/trust cost
   - key operating ratio or core constraint
   - whether the profit model damages the business model
10. Scale, Network, and Advantage
   - possible scale effect
   - possible network effect
   - data, workflow, trust, distribution, supply, cost, or community advantage
   - what would make the advantage fake
11. Operating Plan
   - 30/60/90-day plan
   - owner and responsibility if known
   - required resources
   - milestones
   - operating monitoring table
12. Risks and Kill Conditions
   - market substitute risk
   - product substitute risk
   - demand risk
   - execution risk
   - regulatory/legal risk
   - founder/resource risk
13. Appendices
   - source manifest
   - evidence table
   - data gap register
   - assumptions log
   - interview or research notes

## Internal Plan Tone

Write for internal operators:

- Use decision, owner, constraint, evidence, risk, and next-action language.
- Do not write for investors unless the user explicitly asks.
- Do not inflate market size before first customer and substitute are clear.
- Do not hide uncertainty. Put uncertainty into the assumptions log and data gap register.
- Prefer "what must be true" and "what we will test next" over vision slogans.

## Completion Standard

A report is complete only when it includes:

- chosen report type and why
- primary reader and primary decision lock in the working source
- reader-facing first page that explains the company before judging it, or explains the project before presenting the plan
- core judgment and proof chain
- evidence-to-claim traceability for each important judgment
- proof status for each important judgment
- business map, core judgment proof table, and the minimum required charts/tables/diagrams
- PDF layout and visual hierarchy that are usable as a report, not just Markdown printed to PDF
- approved B+C page grammar, vector SVG charts, completed visual manifest, and screenshot review
- data sufficiency level
- explicit assumptions log
- source/evidence status
- fixed report structure
- for serious mature-company reports, complete coverage of revenue, products, costs, industry, competitors, macro variables, financial analysis, and risks
- for public-company investment reports, a driver-based ten-year forecast plus cash-flow discount, economic-profit/excess-return, relative, market-implied, scenario, and sensitivity analysis
- product dictionary, chapter evidence map, and passed model consistency checks when applicable
- final PDF plus editable source when the user asked for final delivery
- for named-company research, final PDF plus editable source even when the initial prompt did not explicitly request a file
- final response contains a working link to the generated PDF
- seven-category user-facing delivery package, a linked `delivery_index.md`, and a passed delivery manifest
- final response links all seven categories; a PDF-only response is incomplete

Before PDF delivery, scan the full report text for banned sentence patterns and rewrite any match into direct positive claims. This includes contrast turns like "不是 A，而是 B", "并非 A，而是 B", "与其说 A，不如说 B", "看似 A，本质是 B", and their English equivalents.

Before PDF delivery, scan every table header. Replace any header that names an abstract framework concept with a concrete question or observable thing. A reader should understand the column without knowing the framework.

Before PDF delivery, scan for unexplained abbreviations. Any uncommon abbreviation must either be expanded on first use or removed if it appears only once.

Before PDF delivery, scan branded products and company-specific metrics. Define each material item on first use in plain language, including what it is, who uses it, what the user gets, and how it affects the company when relevant. Confirm that every later occurrence uses the reader-safe display name and retains the plain category.

Before PDF delivery, scan all financial change statements. Replace compressed sign-and-number fragments with complete sentences or table columns that state the period, metric, direction, amount, unit, and implication.

Before PDF delivery, apply `report-visual-standard.md`, complete `report_visual_manifest.json`, and run `scripts/report_visual_gate.py`. A passed text gate cannot compensate for unreadable charts, clipped pages, missing source notes, or an unreviewed PDF.

Before final company-research delivery, apply `company-delivery-package.md`, complete `delivery_index.md` and `report_delivery_manifest.json`, and run `scripts/report_delivery_gate.py`. Existing files that are not linked from the delivery index do not count as user-facing delivery.

Before finalizing, run the normal-reader test:

- Can a reader who knows nothing about the company or project understand what it does from page 1?
- Does the report give the conclusion of the research, not merely ask whether more research is needed?
- Is every abstract label defined through concrete user behavior, money flow, product path, data flow, or cost/revenue mechanism?
- Does every core judgment have evidence, proof method, proof status, and disproof condition?
- Are important relationships shown visually instead of only described in prose?
- Are research limitations placed after the conclusion and proof summary, not used as the opening frame?
- Does the full report avoid contrast-slogan sentence patterns and state claims directly?
- Does every table header use plain language rather than terms such as 产品承诺, 消费者剩余, 公司价值捕获, 泄漏, bridge, thesis, cohort, or economics?
- Are uncommon abbreviations explained at first use in the body, tables, chart titles, and footnotes?
- Are material branded products explained on first use and named with a reader-safe brand-plus-category label everywhere afterward?
- Could an ordinary reader mistake any branded product name for a commodity, asset class, generic service, or unrelated product? If yes, rewrite the first definition.
- Does every substantive chapter contain a visible sourced data table, chart, model, or relationship diagram and state the evidence result and limitation?
- For a public-company investment report, are the ten-year forecast, cash-flow discount valuation, economic-profit/excess-return valuation, relative valuation, market-implied expectations, scenarios, and sensitivity analysis all present or explicitly judged inapplicable?
- For a high-growth or mixed-regime company, are near-term, transition, convergence, and terminal stages explicit, evidence-based, and checked with `forecast_growth_gate.py`?
- Is terminal growth derived from real demand, price or mix, share, replacement, or inflation and reconciled with reinvestment and sustainable return?
- Did the model audit company-type accounting classifications, customer assets/liabilities, formula links, terminal assumptions, share count, valuation reconciliation, and sensitivity references?
- Does every important number state the metric, direction, amount, unit, and comparison basis instead of using compressed plus/minus fragments?
- Are Chinese section headings natural rather than literal translations such as `为什么是现在`?
- At 100% zoom, are body text, first-page callouts, tables, and footnotes readable without zooming in?
- Do dark-filled headers use white text, and does every table have visible white space above and below?

Before delivery, run the deterministic quality gate if the script is available:

```bash
python -X utf8 scripts/report_quality_gate.py <path-to-report.md>
```

Treat any `FAIL` result as a report defect. Fix the source report and rerun the gate before producing the final PDF. If the user explicitly asks for a rough draft, label it as a draft and list the remaining gate failures.

If the PDF cannot be generated in the current environment, still produce the editable source and state the exact blocker.

Do not claim completion while the PDF is absent. A PDF-generation blocker must identify the failed command, missing dependency or environment limitation, and the existing source path.
