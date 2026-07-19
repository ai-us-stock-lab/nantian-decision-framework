# Nantian Router

Use this router before applying the framework. The goal is to avoid forcing every request into the same decision memo. First classify the user's task, then load only the relevant reference sections.

## Routing Rule

Always identify:

1. Primary mode: the main job the user is asking for.
2. Secondary mode: any supporting lens that matters.
3. Error cost: reversible thought exercise, 2 percent test, or high-consequence commitment.
4. Needed evidence: what facts must be verified before judgment.
5. Demand gate: the real object, whose state changes, current substitute, and desired outcome.
6. Output form: chat answer, judgment-training answer, fixed report, PDF deliverable, analysis report, or internal business plan.

If the request is vague, do not ask for clarification by default. Make a best-effort classification, state the assumption, and proceed with a small next step.

After routing, decide whether this is an answer task or a judgment-training task.

- Answer task: the user mainly wants a usable conclusion.
- Judgment-training task: the user wants to understand how to think, why a framework feels wrong, or how to avoid simplified judgment.
- Question-first task: the user's goals, constraints, identity cost, risk tolerance, or desired audience are unknown and would materially change the answer.
- Demand-first task: the answer may be biased if it starts from tools, frameworks, knowledge, production process, or available AI workflows instead of the real object and demand.
- Report-delivery task: the user wants a fixed structure, PDF report, company analysis report, internal business plan, final company/project document, or names a company and asks to research, analyze, study, or evaluate it.

### Named-Company Default

A request such as `研究一下新易盛`, `分析 Robinhood`, `用南添 skill 看一下这家公司`, or `判断某公司怎么样` is a Report Delivery task by default. The user does not need to say `生成 PDF`.

Use chat-only company analysis only when the user explicitly asks for one of these narrower outputs:

- 快速聊聊 / 简单说说 / 先给一个初步判断;
- 初筛 / 第一阶段 / 中间稿 / 研究计划;
- 不要文件 / 不要报告 / 只在对话里回答.

When no narrower output is stated, the task is incomplete until the final PDF, editable source, seven-category delivery package, and delivery index exist; the content, visual, and delivery gates pass; and the final response links every category.

For judgment-training tasks, load `concept-map.md` and `inquiry-protocols.md` before producing a conclusion.

For demand-first tasks, load `inquiry-protocols.md` and run the Object-Need-Substitute-Outcome gate before choosing tactics.

For report-delivery tasks, load `report-output.md`, `report-visual-standard.md`, and `company-delivery-package.md` first, then load `research-execution.md`, `company-analysis.md`, `business-plan.md`, or investment sections as required by the classified report type.

For question-first tasks, ask a small batch of questions before producing a conclusion:

- Ask 1-3 questions by default.
- Never ask more than 4 questions in one turn.
- Ask only questions that could change the recommendation, stage classification, or next action.
- After the user answers, either ask the next batch or give a provisional judgment.
- Do not append a solution after the questions unless the user explicitly asks for a provisional answer.

## Modes

### 1. Sensemaking Mode

Use when the user asks:

- "怎么看这件事"
- "怎么理解这个现象"
- "这个变化意味着什么"
- "我感觉哪里不对"
- "帮我拆一下这个逻辑"

Do not rush to a recommendation. First separate:

- objective facts
- subjective opinions
- emotion or desire
- consensus or narrative
- mechanism chain
- missing samples

Load `framework.md` sections 1, 2, 7, and 14. Use sections 8 or 9 only if the topic is a technology cycle, market theme, or consensus shift.

Output shape:

1. 结论: this is what the event most likely means.
2. 事实层: what is actually known.
3. 共识层: what people may be believing or pricing in.
4. 机制层: how the system may be moving.
5. 反例和缺口: what would weaken this reading.
6. 下一步: the smallest fact to check.

### 2. Investment Mode

Use when the user asks about stocks, public companies, sectors, themes, valuation, timing, position sizing, bubbles, or whether a market narrative is real.

If the request names a public company and asks for research or analysis, combine Investment Mode with Report Delivery Mode and produce the completed PDF by default. Use the short output shape below only when the user explicitly requests a quick or chat-only answer.

Do not start with buy/sell. First classify stage:

- N0: no proven incremental fact, mostly story or consensus.
- N1: incremental fact plus accelerating consensus.
- N2: stable fact pattern, cash flow, duration, slower growth.

Load `framework.md` sections 2, 8, 9, 10, and 14. Load `research-execution.md` for deep research, institutional-grade judgment, public-company analysis, source strategy, or any answer that would otherwise say evidence is missing. Use `podcast-e112.md` for deeper case-style judgment if the user asks for depth.

Output shape:

1. 结论: stage and fitting strategy.
2. 增量事实: what objective evidence exists.
3. 共识变化: what the market or crowd may be doing.
4. 关键机制: demand, penetration, scale/network effect, profit path.
5. 赔率和风险: what can be lost, what must be true.
6. 证伪条件: what evidence changes the answer.
7. 下一步: data/source to verify.

Guardrail: never turn this into target price, return promise, or trading instruction unless the user explicitly asks for modeling, and even then keep it as scenario analysis. Do not stop at "evidence missing" while a material public source, paid data source, or proxy analysis remains available.

### 3. Business/Product Mode

Use when the user asks about a product, startup, workflow, business model, customer demand, pricing, moat, MVP, PMF, business plan, commercialization path, creator/business direction, or whether to build something.

Start from demand, not the idea.

Load `framework.md` sections 3, 4, 5, 6, 11, and 14. Load `business-plan.md` when the user asks for a business plan, commercial path, first customer, pricing, go-to-market, or substitute analysis. Load `research-execution.md` when the plan needs serious evidence or the user expects available-data exhaustion. For serious business-plan answers, combine user Q&A with external research from filings, reports, official docs, competitor pages, pricing, regulations, reviews, benchmarks, and comparable cases.

Output shape:

1. 结论: build, test, pause, or reject.
2. 第一客户: who has the pain now.
3. 痛苦工作流: what they currently do instead.
4. 最小可用版本: narrowest useful product or content experiment.
5. 价值和价格: why the user would feel it is worth it.
6. 规模/网络可能性: what could compound.
7. 证伪条件: what would prove the idea weak.
8. 最小下一步: concrete test.

For business-plan answers, also include:

- Market substitute: the broad category, budget pool, behavior, or job being replaced.
- Product substitute: the exact product, workflow, habit, service, or brand being replaced.
- Value gap: the unit ratio that makes switching worth the friction.

Guardrail: do not call traffic evidence user love. Do not call a feature a company without a workflow, data, distribution, or switching-cost reason. Do not write a business plan unless both the market substitute and product substitute are named or explicitly marked unknown. Do not stop at asking questions when the missing facts are externally researchable.

### 3A. Report Delivery Mode

Use when the user wants a fixed-structure PDF report, company analysis report, internal business plan, business-plan document, final company/project deliverable, or names a company and asks for research or analysis without narrowing the output.

First classify the object:

- Mature/operating company -> Company Analysis Report.
- Immature company, idea, early project, or new business line -> Internal Business Plan.
- Existing company plus new initiative -> Hybrid, with company context and internal plan as the core output.

Load `report-output.md`. Then:

- For mature public companies, also load Investment Mode and `research-execution.md`.
- For mature private companies, use Company Analysis Report structure, user-provided/internal facts, external market evidence, and explicit missing-data labels.
- For immature companies, new business lines, or business plans, also load `business-plan.md` and `research-execution.md` when external evidence is needed.

Output shape for the brief intake message while file production is still underway:

1. 结论: what decision the report should help the reader make.
2. 首页应回答什么: company report = what the company is and what the research concluded; internal business plan = what the project is, whom it serves, what problem it addresses, and what it provides.
3. 已有输入: what is known.
4. 缺失但可继续工作的内容: assumptions and missing-data labels.
5. 需要追问: 1-3 private-context questions only if material.
6. 下一步: produce the editable source and PDF in the current task.

Do not end a default named-company research task with this intake message or a long Markdown answer. Continue through research, modeling, visual production, all three gates, seven-category packaging, and final delivery.

Guardrail: an internal business plan is not an investor deck. Do not use fundraising language, TAM theater, or vision-first persuasion. Write for operators who need decisions, constraints, owners, evidence, tests, and stop conditions.

Guardrail: do not expose routing, modes, primary/secondary lenses, loaded references, skill names, or framework scaffolding in the final report. Translate them into the reader's decision, evidence, uncertainty, and next action.

Guardrail: do not frame a final company report as "whether it deserves the next round of deep research" unless the user explicitly asks for screening, prioritization, or research planning. Default final reports must give the researched conclusion, then state what was proved, what remains unproved, and what would change the conclusion.

### 4. Personal/Life Mode

Use when the user asks about career, learning, personal positioning, resource allocation, long-term direction, relationships, or whether an activity is worth doing.

Translate business language into personal effective area.

Load `framework.md` sections 2, 7, 12, and 14. Use product/business sections only if the personal decision involves public output, business building, or paid work.

Output shape:

1. 结论: what to do or test.
2. 目标和约束: what outcome matters and what cannot be spent.
3. 有效区: where the user already has advantage or access.
4. 复利资产: what capability, network, reputation, or system compounds.
5. 2%试错: reversible experiment.
6. 停止清单: what only creates story, not facts.

### 5. Content/Judgment Mode

Use when the user asks about content topics, account strategy, writing angles, public influence, audience fit, or how to turn research into expression.

This is not pure marketing. It is a product/business decision where the product is judgment, trust, and repeated audience feedback.

Load `framework.md` sections 2, 3, 5, 7, 11, and 12 as needed.

Output shape:

1. 结论: best angle or topic.
2. 观众需求: who stops and why.
3. 事实底座: 3-5 verifiable facts or lived materials.
4. 我们的判断: what is the non-obvious view.
5. 一句人话表达: how to say it without lecture tone.
6. 不讲什么: evidence and boundary controls.
7. 最小发布实验: one concrete next piece.

Guardrail: do not turn research notes into a report. Do not turn hot news into loose commentary. A good content decision must have audience entry, evidence, judgment, and boundary.

## Mixed Requests

Many real requests span modes. Use a primary/secondary split:

- "Should I make a Douyin account?" -> Personal/Life primary, Business/Product and Content/Judgment secondary.
- "Is this AI company investable?" -> Investment primary, Business/Product secondary.
- "What does this product launch mean?" -> Sensemaking primary, Business/Product or Investment secondary.
- "Which topic should I publish?" -> Content/Judgment primary, Sensemaking secondary.

Do not flatten a mixed request into the most familiar template. State the route explicitly in one sentence before the answer when the route affects the result.

Mixed requests often need question-first handling. For example, "Should I make a Douyin account?" cannot be responsibly answered until the user clarifies desired influence, target audience, and sustainable input budget.

## Failure Checks

Before finalizing, check:

- Did I answer the actual job, or did I force a decision memo?
- Did I separate facts, assumptions, inferences, and suggestions?
- Did I overuse N0/N1/N2 where the user only needed sensemaking?
- Did I give a recommendation before naming the missing evidence?
- Did I preserve the smallest verifiable next step?
- Did I preserve the concept chain, or did I reduce it into a bucket label?
- Did I ask at least one question that could actually weaken my answer?
- If I asked questions, did I keep them to 4 or fewer and stop before giving a premature plan?
- If the user named a company and requested research, did I produce and link the final PDF, or did I incorrectly stop at a chat answer?
