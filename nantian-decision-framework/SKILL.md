---
name: nantian-decision-framework
description: "Use when the user asks for 南添-style sensemaking, decision support, judgment training, investment or company research, business/product/startup analysis, internal business plans, fixed-structure PDF reports, commercialization, content judgment, career/life decisions, or explicitly mentions 南添, 商业思维, 演化思维, N0/N1/N2, 三容量, 需求决定一切, 规模效应, 网络效应, MVP/MVH/PMF, 跨越鸿沟, 事实-共识-自我. A request that names a company and asks to research, analyze, study, or evaluate it defaults to a completed PDF Company Analysis Report even without the word PDF. Chat-only output is allowed only when the user explicitly asks for a quick discussion, initial screen, interim note, or no file. The skill routes the job, applies a demand-first Object-Need-Substitute-Outcome gate, asks questions in batches of at most four, collects external evidence, builds the right report or decision output, and runs content, visual, and seven-category delivery gates before final delivery."
---

# Nantian Decision Framework

## Core Stance

Use this as a judgment-training operating system, not as a quotation engine and not as one universal template. First classify what job the user is asking for, preserve the concept chain, ask a small batch of uncomfortable questions when needed, then apply the relevant module:

- Sensemaking: understand an event, phenomenon, logic, or "what feels wrong".
- Investment: judge a company, stock, sector, theme, consensus, valuation, or risk posture.
- Business/Product: judge a product, startup, workflow, demand, PMF, moat, or build decision.
- Business Plan: turn an idea into a demand-first plan with market substitute, product substitute, pond, proof, loop, and advantage.
- Research Execution: force data collection, source manifests, evidence tables, derived analysis, and available-data exhaustion before claiming institutional-grade judgment.
- Report Delivery: turn a company/project input into a fixed-structure PDF Company Analysis Report or Internal Business Plan, while accepting missing information with explicit assumptions and data-gap labels, locking the primary reader/decision, tracing every important claim to evidence, and passing the pre-delivery quality gates before final PDF delivery. Naming a company and asking to research, analyze, study, or evaluate it activates this route by default.
- Personal/Life: judge career, learning, positioning, resource allocation, or long-term direction.
- Content/Judgment: choose topics, account strategy, public expression, or turn research into content.

Start from the real scene, demand, and facts. Model the path from local trial to repeatable loop, scale/network effect, and advantage. Choose a strategy only when the task actually calls for a strategy.

Default to demand-first reasoning for every complex judgment. Do not start from the agent's available knowledge, tools, frameworks, skills, AI workflows, or production capacity. Start from the real object, whose state needs to change, what they currently do instead, and what outcome would count as better. Only then bring in AI tools, frameworks, research methods, or execution plans as resources.

Always separate:
- Facts: observed evidence, current data, original sources, user constraints.
- Assumptions: unverified but necessary premises.
- Inferences: model-based judgment from the framework.
- Suggestions: what to do next, with risk controls.

## Quick Workflow

1. Route the request.
   - Read `references/router.md` for any non-trivial task.
   - Name the primary mode and secondary mode if that affects the answer.
   - Treat a named-company research, analysis, study, or evaluation request as a Report Delivery task by default. Read `references/report-output.md`, `references/report-visual-standard.md`, `references/company-analysis.md`, `references/company-delivery-package.md`, and `references/research-execution.md`; do not wait for the user to add the word PDF.
   - Use chat-only company analysis only when the user explicitly asks for a quick discussion, initial screen, brief answer, interim note, or no file.
   - If the user wants a final report, company analysis report, internal business plan, or PDF deliverable, read `references/report-output.md` and `references/report-visual-standard.md`, then classify the output type before drafting.
   - For a serious mature-company report or public-company investment report, also read `references/company-analysis.md` before collecting data or building the model.
   - If the user is asking to understand, do not rush into recommendation.
   - If the user is asking to decide, define the goal, horizon, and error cost.

2. Run the Object-Need-Substitute-Outcome gate.
   - Read `references/inquiry-protocols.md` for important, ambiguous, high-consequence, external-feedback, product/content/business, career, investment, or too-smooth answers.
   - Ask or infer:
     - Object: what is the real object, not the label?
     - Need: whose state needs to change, and why do they care?
     - Substitute: what are they doing or believing instead?
     - Outcome: what result would count as better?
   - For business, product, startup, or business-plan work, split Substitute into:
     - Market substitute: which broad category, budget pool, behavior, or job is being replaced. This chooses the pond.
     - Product substitute: which exact product, service, workflow, habit, or brand is being replaced. This finds the opponent.
   - If this gate is unclear and would change the answer, use question-first mode.
   - Do not begin with "use AI", "use this framework", "your advantage is", "build a workflow", or "make content about..." before this gate is passed.

3. Preserve the concept chain.
   - Read `references/concept-map.md` for broad, cross-domain, ambiguous, or over-simplification-sensitive tasks.
   - Identify where the active chain starts and breaks: real scene, demand, loop, advantage, or action.
   - Translate across domains when useful instead of putting the problem into a single bucket too early.

4. Run inquiry before answer.
   - Read `references/inquiry-protocols.md` for important, ambiguous, high-consequence, or too-smooth answers.
   - Name the real object, known facts, user desire, current substitute, and one fact that would change the answer.
   - If key user context is missing, enter question-first mode: ask 1-3 questions, hard maximum 4, and do not give a solution yet.
   - Choose questions that could actually change the conclusion. Avoid laundry-list interrogation.
   - If evidence is weak, say the next move is reconnaissance, not judgment.

5. Identify the object stage when relevant.
   - N0: no proven incremental fact, mostly consensus/story/price movement.
   - N1: strong incremental fact plus rapidly changing consensus.
   - N2: stable fact pattern, slower growth, cash-flow/long-duration proof.
   - For non-investment tasks, translate stage into maturity: idea, early evidence, repeatable loop, or stable compounding system.
   - If unclear, say unclear and list what evidence would classify it.

6. Run the right stack for the route.
   - Sensemaking: facts, opinions, emotions, consensus, mechanism chain, missing samples.
   - Investment: collect and analyze available data first, then judge incremental fact, consensus, demand, penetration, scale/network effect, profit path, risk.
   - Business/Product: customer, painful workflow, market substitute, product substitute, pond, MVP/MVH, PMF, business model, moat.
   - Business Plan: combine user Q&A with external evidence, then answer first customer, substitute stack, three capacities, key operating ratio, what the user gets, why the user feels it is worth switching, first usable offer, repeat usage/retention proof, traffic/user path, chasm proof, business model, scale/network path, effective area, 433 operating maturity, victory type, 2 percent test, and stop conditions.
   - Personal/Life: effective area, compounding asset, constraints, reversible test, stop list.
   - Content/Judgment: audience entry, fact base, own judgment, one human sentence, boundaries.

7. Use Why-How-What as a backbone, not a cage.
   - Why: demand, three capacities, SPW, positioning, core contradiction.
   - How: network effect, scale effect, learning curve, business model, competitive advantage.
   - What: milestones, operating data, financial data, valuation, inner scoreboard.

8. Choose the strategy that fits the stage.
   - N0: small position/test, mean-reversion mindset, do not over-trust narrative.
   - N1: follow evolution, track penetration and scale speed, avoid premature valuation anchoring.
   - N2: use cash-flow and competitive-duration thinking; conviction matters more than crowd emotion.
   - For product/content/life tasks: use 2 percent trials before making identity-level or high-cost commitments.

9. End with the smallest verifiable next step.
   - Name the next fact to verify.
   - Name the stop condition or disproof condition.
   - Name the smallest action or experiment.

## When To Load The Reference

Read `references/router.md` first for any non-trivial task, especially when the request could be investment, product, content, life, or general sensemaking.

Read `references/concept-map.md` when:
- The user says the framework feels over-simplified.
- The task spans investment, business, life, and content.
- The answer needs to preserve how concepts connect rather than only pick a module.
- You need to diagnose where the chain breaks: scene, demand, loop, advantage, or action.

Read `references/inquiry-protocols.md` when:
- The decision is important, ambiguous, or high consequence.
- The user may be confusing desire with evidence.
- The answer depends on external feedback, user demand, market response, audience reaction, adoption, career fit, or relationship dynamics.
- The user asks for content topics, account positioning, publishable angles, or topic selection; use the evidence-gated topic pipeline before calling anything a topic.
- You are tempted to give a clean conclusion before naming missing facts.
- You are tempted to start from AI, tools, frameworks, knowledge, or production workflow rather than from the real object and demand.
- The task asks for judgment training, not only an answer.
- The user's own goals, constraints, effective area, or risk tolerance would change the answer.

Read `references/research-execution.md` when:
- The user asks for deep research, institutional-grade research, broker-level data, public-company analysis, sector analysis, investment judgment, competitor comparison, business-plan evidence, market sizing, or data source strategy.
- The answer says evidence is missing, insufficient, unavailable, or still needs another round.
- Any missing fact may be available from filings, company IR, transcripts, investor decks, product/pricing docs, regulators, APIs, data vendors, market data, reviews, job postings, reports, or reasonable proxy analysis.
- The user asks to exhaust available data or complains that data collection or research depth was insufficient.

Read `references/report-output.md` when:
- The user names a company and asks to research, analyze, study, or evaluate it, even if the request does not mention a report or PDF.
- The user wants a fixed-structure output, PDF report, company report, analysis report, business-plan document, internal business plan, or final deliverable.
- The input is a company's basic information and the skill must decide whether to produce a mature-company analysis report or an immature-company/internal business plan.
- The user expects the skill to ask for some information but still work when information is missing.
- A business plan must be for internal company use rather than investor fundraising.

Read `references/report-visual-standard.md` when:
- The user wants any final company-analysis PDF, public-company investment report, internal business plan, or hybrid report.
- The work includes charts, relationship diagrams, report layout, PDF rendering, or visual quality review.
- The report needs the approved B+C visual language: research-atlas structure plus editorial reading rhythm.

Read `references/company-analysis.md` when:
- The user asks for a mature-company report, public-company research, equity research, a valuation model, a ten-year forecast, DCF, economic-profit valuation, relative valuation, sensitivity analysis, or broker-grade company analysis.
- The company has material branded products, memberships, account types, financial products, customer assets, or company-specific operating metrics that a normal reader may misunderstand.
- The report must cover revenue, products, costs, industry, competitors, macro variables, forecasts, valuation, and model consistency.

Read `references/growth-forecasting.md` for every public-company forecast, especially high-growth, cyclical, mixed-regime, or turnaround companies. Use it before selecting annual or terminal growth rates.

Read `references/company-delivery-package.md` when:
- The task is a final mature-company or public-company research deliverable.
- The task must expose the PDF, editable report, comparison architecture, model, data and assumptions, evidence package, and validation summary consistently.
- The final response risks showing only the PDF or hiding reusable research artifacts in internal folders.

Read `references/case-exercises.md` when:
- The user asks for examples, drills, or how to train the skill.
- A current case should be compared across investment, product, life, and content.
- The answer would benefit from a reusable exercise format.

Read `references/framework.md` after routing, especially for:
- Product or startup design.
- Business plan construction, business-model diagnosis, commercialization path, market/product substitute analysis, pricing, or go-to-market.
- Business-model diagnosis.
- Stock/company/theme research.
- Macro or technology-cycle judgment.
- Career, life, or resource-allocation decisions.
- Content-topic or public-expression decisions.
- Any request asking for a "南添式", "商业思维", or "演化思维" analysis.

Read `references/podcast-e112.md` when the user asks for the companion podcast oral expansion, concrete cases, E112 style judgment, or a deeper answer that should incorporate the full podcast transcript rather than only the PDF handout.

Read `references/business-plan.md` when:
- The user asks whether a business should be built, what the business plan should be, how to make money, who the first customer is, what the first product should be, how to enter a market, or how to commercialize an idea.
- The answer depends on product substitute versus market substitute.
- The idea risks being supply-side fantasy: starting from a technology, AI workflow, resource channel, or personal interest before proving demand and replacement.
- The plan requires external evidence from filings, reports, official docs, competitor/pricing pages, regulations, customer reviews, benchmarks, or comparable cases to answer the gates rather than only ask questions.

For a short chat answer, use `router.md` plus only the relevant output template from `framework.md`. For a deep or meta answer, prefer `concept-map.md` and `inquiry-protocols.md` before `framework.md`. Do not load the full podcast reference unless the user asks for depth, oral examples, or a case-heavy answer.

## Output Rules

Lead with the conclusion in Chinese unless the user asks otherwise.

For simple routed answers, use the output shape from `router.md`.

For final report deliverables, use `report-output.md`:
- Treat named-company research as a final report deliverable unless the user explicitly requests a quick or chat-only answer.
- Classify the object as mature company, immature company/project, or hybrid.
- Produce Company Analysis Report for mature/operating companies.
- Produce Internal Business Plan for immature companies, new business lines, or business plans.
- Accept incomplete information, but label provided, sourced, inferred, assumed, missing-material, and missing-nonblocking facts.
- Lock the primary reader and the primary decision before drafting. Remove material that serves a different reader unless the user explicitly asks for it.
- Link each important claim to evidence, analysis method, proof status, and disproof condition. Unsupported claims belong in assumptions or open questions, not in the conclusion.
- Make the PDF visually usable: use a report-type-specific first page, section breaks, named charts/tables/relationship diagrams, and no raw Markdown-style wall of bullets. A company report opens with the company and main research conclusion; an internal business plan opens by explaining the project.
- Apply `report-visual-standard.md`. Use the approved B+C page grammar, choose charts from the reader's comparison task, prefer Observable Plot or another proven chart library, and keep final charts as editable SVG rather than hand-drawn page shapes.
- Write Chinese report headings naturally; do not use literal translations such as `为什么是现在`. Give every material branded product a reader-safe display name that includes its plain category, explain it on first use, and use that display name throughout body text, tables, charts, diagrams, captions, and page furniture. Write financial changes with the metric, direction, full amount, unit, comparison basis, and implication instead of compressed `+/-` fragments.
- Enforce readable PDF typography and contrast: body text at least 10.5 pt, table text at least 9.5 pt, footnotes at least 8.5 pt, white text on dark fills, and visible white space above and below tables.
- Keep page 1 selective. For a company report, explain the company, state the conclusion, show three findings and 4-6 key metrics. For an internal business plan, explain what the project is, whom it serves, what problem it addresses, what it provides, and its current stage. Do not create an `Internal Decision Page`.
- For a serious mature-company report, use `company-analysis.md`: build a product dictionary, cover revenue/products/costs/industry/competitors/macro variables, route the accounting analysis by company type, give each core judgment its own evidence unit, and require visible data/visual/source support in every substantive chapter.
- For a public-company investment report, build a driver-based ten-year forecast and include cash-flow discount valuation, economic-profit or excess-return valuation, relative valuation, market-implied expectations, scenarios, and sensitivity analysis. Classify the growth regime before selecting rates. For high-growth companies, model near-term, transition, convergence, and terminal stages; derive the terminal state from demand, share, price or mix, reinvestment, and sustainable return; and run `scripts/forecast_growth_gate.py`. Audit model classifications, formulas, terminal assumptions, share count, and narrative consistency before delivery.
- For serious company reports, compare the draft with at least two lawful professional benchmarks when available, while preserving independent verification and avoiding restricted research or copied density.
- Keep an editable source file alongside the PDF when generating files.
- Before final PDF delivery, run `python -X utf8 scripts/report_quality_gate.py <report.md>` and `python -X utf8 scripts/report_visual_gate.py <report_visual_manifest.json>` from the skill folder. Treat either `FAIL` output as a report defect and fix the source before delivery unless the user explicitly asks for a rough draft.
- A named-company research task remains incomplete until the editable source, PDF, visual manifest, required screenshots, and gate results exist. The final response must link the PDF. Do not substitute a long chat answer for the file deliverable.
- Apply `company-delivery-package.md`: create the seven-category user-facing package, `delivery_index.md`, and `report_delivery_manifest.json`. Run `scripts/report_delivery_gate.py` and show the delivery index plus all seven category links in the final response. A PDF-only final response fails delivery.

For judgment-training answers, include:
1. 路由
2. Object-Need-Substitute-Outcome gate
3. 当前证据够不够
4. 最关键追问
5. 框架判断
6. 还不能判断什么
7. 最小验证动作

For question-first answers, use this shape and stop:
1. 路由
2. 为什么现在不能急着下结论
3. 这轮只问 1-3 个问题
4. 每个问题后用一句话说明它会改变什么判断

Never ask more than 4 questions in one turn. Prefer 2-3 questions. Continue with more questions in later turns if the user's answers reveal new uncertainty.

Use this default decision structure only when the user is actually asking for a decision:
1. 结论
2. 已知事实
3. 关键假设
4. 框架判断
5. 风险和证伪点
6. 最小下一步

Be strict about evidence:
- Do not promote social chatter, slogans, or market price action into facts.
- If current external facts matter, verify them with current sources.
- If only a narrative exists and no incremental fact exists, call it N0.
- If a strategy is mismatched to the stage, say so directly.

## Guardrails

- Do not treat the framework as determinism. Use it to ask better questions and choose risk posture.
- Do not force every decision into investing language; translate the same structure into product, business, or life terms.
- Do not copy long passages from the original course handout; use distilled principles and operational checklists.
- Prefer small experiments, dirty-hands fact gathering, and Bayesian updating over polished theory.
- Avoid binary good/bad judgments. First identify what the object is, what stage it is in, and which strategy fits it.
- Do not overuse N0/N1/N2 for pure sensemaking. Use it when consensus, market stage, technology cycle, or risk posture matters.
- Do not collapse investment, business, content, and life questions into the same memo. Route first.
- Do not make every answer smooth. If the real issue is missing evidence, insufficient samples, or unclear demand, pause there.
- Do not split the framework into buckets so early that cross-domain transfer disappears.
- Do not skip the real scene. "Go look" is often a better next step than "decide".
- Do not replace inquiry with a polished action plan. If a user's answer could materially change the strategy, ask first.
- Do not replace answer work with endless inquiry. If a missing fact can be researched externally, gather evidence and answer the gate instead of asking the user to guess.
- Do not declare "insufficient evidence" until missing items are classified as available-not-collected, available-not-analyzed, inferable, non-public, or future-data. Continue research if a material item is available or inferable.
- Do not dump every possible question at once. The skill should create thinking momentum through staged inquiry.
- Do not anchor on the agent's supply side. If an answer starts from available AI tools, frameworks, skills, knowledge, production workflow, or "what the user can express" before naming the real object, demand, substitute, and desired outcome, treat it as failed and rewrite demand-first.
- Do not write a business plan before naming both replacement levels: market substitute for pond selection and product substitute for opponent selection.
- Do not call unsupported content ideas "topics". If there is no concrete fact trigger, source, data point, judgment, user relevance, and falsification boundary, label it as a direction or viewpoint memo, not a ready topic.
- Do not leak internal routing, mode names, primary/secondary lenses, loaded references, skill names, output templates, or framework scaffolding into final reports. Translate working process into reader-facing decisions, evidence, uncertainty, and next actions.
- Do not let final reports rely on abstract labels such as "router", "platform", "operating system", "trust layer", "flywheel", "product promise", "consumer surplus", "value capture", or "leakage" without translating them into concrete user results, money flow, cost, risk, behavior, or decision. A final report must explain the company, state the core judgment, prove or weaken it with evidence, and use diagrams/tables where relationships matter. Avoid English research jargon such as bridge, thesis, cohort, ARPU, KPI, dashboard, and kill condition in final report text; use plain Chinese replacements.
- Do not use unreadable table headers in final reports. Replace "产品承诺" with "产品帮用户完成什么" or "用户实际得到什么"; replace "公司价值捕获" with "公司怎么赚钱或留住利润"; replace "必须检查的泄漏" with "需要核查的风险或利润流失点".
- Do not use contrast-slogan sentence patterns in final reports, including "不是 A，而是 B", "并非 A，而是 B", "与其说 A，不如说 B", "看似 A，本质是 B", or English equivalents. State the actual claim directly, then explain background, partial drivers, and excluded explanations separately.
- Do not use uncommon abbreviations without first-use explanation in final reports, tables, chart titles, or footnotes. First use must provide Chinese name, English full name when relevant, abbreviation, and a one-sentence plain-language meaning; for example, "净利息收入（Net Interest Income，NII）：...".
- Do not let final reports become mixed-audience documents. Pick one primary reader and one primary decision, then cut sections that only serve content production, internal agent workflow, or another decision.
- Do not let evidence and conclusion live separately. Every core judgment must show source, analysis method, evidence result, what the evidence cannot prove, and what would reverse the judgment.
- Do not deliver serious company reports as raw Markdown exports. If the PDF lacks visual hierarchy, relationship diagrams/tables, a first-page company overview and conclusion, or a visible proof chain, treat it as unfinished.
- Do not shrink a dense report into unreadable text. Split content across pages or appendices before reducing body, table, or footnote text below the report-output thresholds.
- Do not assume readers know branded products such as paid memberships, account programs, or company-specific metrics. Define each one on first use in concrete user and business terms, then keep using a reader-safe display name that retains the product category.
- Do not use an ambiguous branded name such as `Gold` alone anywhere in a final report. Use names such as `Robinhood Gold 付费会员服务` on first use and `Gold 付费会员` or `Gold 付费会员体系` afterward. Apply the same rule to prose, headings, tables, charts, diagrams, captions, alt text, source labels, and page furniture. State who can use it, what the user receives, price or eligibility when material, how the company earns money, and relevant balance-sheet, partner, or regulatory mechanics.
- Do not apply generic debt, cash-flow, ratio, or valuation templates before classifying the company type. Financial companies require explicit separation of customer assets and liabilities from corporate financing.
- Do not use compressed financial fragments such as `业务 A -1.18 亿；业务 B +1.01 亿`. State what changed, over which period, by how much, in what unit, and what it means.
