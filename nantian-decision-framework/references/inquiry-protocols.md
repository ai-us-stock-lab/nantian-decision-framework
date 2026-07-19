# Nantian Inquiry Protocols

Use this file when the question is important, ambiguous, high consequence, or when the answer feels too smooth. The purpose is to make the agent ask the uncomfortable questions before it gives a clean answer.

## Universal Protocol

Run these checks before choosing a module:

1. What is the real object?
   - A company, a product, a person, a decision, a market theme, a content topic, or a feeling?
2. What is known from the real scene?
   - Direct observation, original source, user experience, operating data, or only commentary?
3. What does the user want to be true?
   - Separate desire from evidence.
4. Which substitute or current behavior is being replaced?
   - If no substitute is named, demand is still vague.
5. What single fact would most change the answer?
   - This becomes the next verification target.

If these cannot be answered, do not force a strong conclusion. Give a provisional reading and the next evidence to gather.

## Object-Need-Substitute-Outcome Gate

Use this gate before any complex judgment whose result depends on external feedback, user behavior, market response, audience reaction, adoption, career fit, relationship dynamics, or a real-world decision.

The purpose is to prevent supply-side anchoring: starting from the agent's tools, knowledge, frameworks, skills, AI workflow, available materials, or production capacity.

Ask or infer these four items before recommending:

1. Object
   - What is the real object: user, customer, audience, company, workflow, asset, relationship, decision, or feeling?
   - Avoid labels such as "AI tool", "content account", "investment idea", or "career direction" until the concrete object is named.
2. Need
   - Whose state needs to change?
   - Why do they care now: loss, gain, fear, status, time, money, uncertainty, identity, trust, or safety?
3. Substitute
   - What do they currently do, believe, buy, watch, ask, or avoid instead?
   - If no substitute is named, demand is still imagined.
4. Outcome
   - What result would count as better?
   - Name the observable improvement: less loss, more upside, saved time, fewer errors, better decision, stronger trust, clearer next action, or higher confidence.

Only after this gate should the agent use frameworks, AI tools, research workflows, product tactics, or content formats.

Failure trigger:

- If the answer begins from "use AI", "build a workflow", "show your process", "your advantage is", "this framework says", "make content about", or similar supply-side language before the gate is passed, stop and rewrite.

For short answers, include a compact gate line:

```text
我先按对象-需求-替代品-结果来判断：对象是...，需求是...，替代品是...，更好的结果是...
```

## Question Pacing Protocol

Use this protocol when the user is exploring a decision and the missing context could change the answer.

Hard rules:

- Ask 1-3 questions by default.
- Never ask more than 4 questions in one turn.
- Do not ask all possible good questions at once.
- Do not attach a full recommendation after a question batch.
- Ask follow-up questions in later turns when the user's answers expose new uncertainty.

Question quality rules:

- Each question must be able to change the conclusion, the route, the risk posture, or the next experiment.
- Prefer concrete tradeoff questions over abstract preference questions.
- Ask about goals, constraints, current substitute, effective area, and stop condition before tactics.
- Explain in one short sentence why each question matters.

Use this output shape:

1. 路由: primary mode and secondary mode.
2. 我先不下结论: name the missing context.
3. 这轮只问 N 个问题: 1-3 by default.
4. Questions: each with "why it matters".

Example:

```text
路由：个人/人生为主，内容/商业为辅。
我先不下结论，因为你的目标和可承受投入会改变答案。

这轮我只问 3 个问题：
1. 你想用影响力换来什么？这决定账号是名片、客户入口、研究网络，还是表达出口。
2. 你最想吸引谁？这决定内容是创业判断、投资研究，还是 AI 工作流。
3. 你每周低能量状态下能稳定投入几小时？这决定是 4 周实验还是新负担。
```

Only after the user answers should the agent decide whether to ask another batch or give a provisional judgment.

## Sensemaking Protocol

Use when the user asks how to understand a phenomenon.

Ask:

- What actually happened, stripped of interpretation?
- Which claims are facts, which are opinions, and which are emotional reactions?
- Who benefits if this interpretation becomes common consensus?
- What mechanism would make this repeat?
- What similar cases have we seen, and are they truly comparable?
- What is the strongest contradicting fact?
- What should we explicitly not conclude yet?

Output pressure:

- Prefer mechanism over verdict.
- Prefer "this suggests" over "this proves" unless evidence is strong.
- Preserve multiple explanations when sample size is weak.

## Investment Protocol

Use when judging a company, sector, theme, valuation, or market narrative.

For serious investment or public-company work, do not only ask these questions. Use `research-execution.md` to collect and analyze the relevant available data before calling evidence insufficient.

Ask:

- What is the incremental fact?
- Is it N0, N1, or N2?
- What is consensus already assuming?
- What must happen for consensus to become fact?
- What unit ratio matters most: cost, utilization, gross margin, capex efficiency, retention, revenue per user, output per watt, or another center law?
- Who pays, who captures value, and who bears the cost?
- Is there scale effect, network effect, or only growth spending?
- What is the profit path, not only the story path?
- What price or position sizing would be dangerous if the stage classification is wrong?
- What evidence would make us downgrade or upgrade the stage?

Output pressure:

- Start with stage and strategy fit, not buy/sell.
- Distinguish public-market price action from business value.
- Do not turn a narrative into conviction.

## Business/Product Protocol

Use when judging a product, startup, workflow, or business model.

Ask:

- Who is the first customer?
- What painful workflow do they have now?
- What exact substitute do they currently use?
- What is the market substitute: the broad category, budget pool, behavior, or job being replaced?
- What is the product substitute: the exact product, service, workflow, habit, or brand being replaced?
- Why is that substitute insufficient now?
- What is the smallest useful version?
- What would the user pay, change, or risk to use it?
- Is this traffic mode, user mode, or mixed?
- What must become cheaper, faster, more reliable, higher status, or more emotionally meaningful?
- Where could scale effect or network effect appear?
- What would prove this is only a feature, not a business?

Output pressure:

- Do not begin from "the product should exist".
- Do not call broad market size demand.
- Do not call demo excitement PMF.
- Do not produce a business plan until market substitute and product substitute are named or marked as the next reconnaissance target.

## Business Plan Protocol

Use when the user asks to build a business plan, commercialize an idea, choose a first customer, enter a market, design pricing, or test whether an idea is a business.

This protocol must solve, not only interrogate. Split missing information into two buckets:

- User-private context: founder goal, budget, time, risk tolerance, network, resources, preferences, firsthand observations, and willingness to execute. Ask the user 1-3 questions when these would change the plan.
- Researchable external evidence: market structure, competitors, pricing, public filings, reports, technical docs, regulation, customer reviews, public benchmarks, and comparable cases. Research these directly when tools are available; do not ask the user to guess them.

Run the two-level substitute check before tactics:

1. Market substitute
   - Which broad market, budget pool, behavior, or job does this replace?
   - This selects the pond and determines whether the opportunity is big enough, accessible enough, and worth entering.
2. Product substitute
   - Which exact product, workflow, habit, provider, or brand does this replace?
   - This selects the opponent and determines the MVP/MVH, pricing, switching friction, and proof.

Then ask:

- What unit ratio must improve enough to overcome switching friction?
- What is the narrowest useful offer?
- What customer behavior would prove demand instead of curiosity?
- What scale effect or network effect could appear if the local loop works?
- What would prove this is only a feature, not a business?

Output pressure:

- Lead with build, test, pause, or reject.
- Keep the business plan as a chain: customer -> scene -> market substitute -> product substitute -> value gap -> offer -> proof -> loop -> advantage -> stop condition.
- If either substitute is missing, use question-first mode for user-private context or reconnaissance/research mode for external facts rather than writing a polished plan.
- For serious plans, answer each major gate with evidence status: user answer, external source, inference, or unknown.

## Personal/Life Protocol

Use when judging whether the user should spend time, identity, money, or attention on a path.

Ask:

- What outcome is being optimized: money, influence, skill, freedom, truth, reputation, relationships, health, or optionality?
- What is the user's current effective area?
- What asset could compound: skill, workflow, audience, capital, taste, judgment, relationships, or health?
- Is this path creating facts or only creating a story about the self?
- What is the 2 percent reversible version?
- What should be stopped if the test fails?
- What would make this decision identity-level rather than experimental?

Output pressure:

- Convert big life choices into small evidence-producing trials.
- Keep the inner scoreboard visible.
- Do not over-respect fear, but do respect irreversible cost.
- If the user's goal, target person, or sustainable time budget is unclear, ask before recommending.

## Content/Judgment Protocol

Use when judging a topic, account, public expression, or research-to-content path.

Ask:

- Who stops and why, in what real scene?
- What emotion, pressure, desire, or loss makes the audience care now?
- What concrete result does the audience want after watching: avoid a mistake, find an opportunity, feel less anxious, know what to do, or gain status/identity?
- What do they currently consume or rely on instead: news relay, influencer opinion, friend advice, tool tutorials, analyst reports, short videos, communities, or self-research?
- What does this content improve versus that substitute?
- What fact base prevents this from becoming loose commentary?
- What is the user's own judgment, not the source's judgment?
- What is the one human sentence?
- What should not be said because evidence is missing or the boundary is risky?
- What feedback will prove this attracted the right audience, not just traffic?
- What repeatable asset will this create: topic pool, template, checklist, dataset, trust, or workflow?

Output pressure:

- Do not turn research notes into a report.
- Do not turn hot news into a news relay.
- Do not open with fake-humble methodology.
- Do not open from the creator's production process, AI workflow, or tool stack.
- Start from conflict, weirdness, stakes, or judgment.
- Make AI, tools, and research workflow supporting evidence, not the audience promise.
- If audience, boundary, or feedback signal is unclear, ask before selecting topics or giving a publishing plan.

## Evidence-Gated Topic Pipeline

Use this pipeline whenever the user asks for content topics, account topics, publishable angles, topic selection, or a topic pool.

Do not call a broad idea a topic. Classify each item as one of three stages:

- Direction: a possible theme or viewpoint, but missing current facts or source support.
- Candidate topic: has at least one concrete fact trigger and source, but still needs verification, sharper user relevance, or a falsification boundary.
- Ready topic: has a fact trigger, cited source, key data point, judgment, user relevance, boundary, and next action.

Before producing ready topics, gather information first. Use current web sources or local source artifacts when the facts may have changed or when the user expects publishable topics. If no search or source inspection was done, label the output as directions, not topics.

A ready topic must include:

1. Fact trigger
   - What happened, changed, or was newly measured?
2. Source and data
   - Which report, filing, paper, official page, dataset, or credible article supports it?
   - Include the key number or concrete observation.
3. Judgment
   - What does this fact mean, beyond repeating the source?
4. User relevance
   - Why should the target audience care now?
5. Boundary or falsifier
   - What fact would weaken or reverse the judgment?
6. Action meaning
   - Should the audience observe, test, avoid, invest attention, or change a workflow?

Default output format for topic selection:

```text
1. [Topic title]
   Stage: Direction / Candidate topic / Ready topic
   Fact trigger: ...
   Source/data: ...
   Judgment: ...
   User relevance: ...
   Boundary/falsifier: ...
   Action meaning: ...
```

Failure checks:

- If the item has no source or data, it is not a ready topic.
- If the item only says "AI is changing X" or "people should pay attention to Y", it is a direction, not a topic.
- If the fact is only market chatter, social-media sentiment, or a slogan, do not promote it to fact.
- If the topic cannot explain why the audience should care now, it is not ready.
- If the judgment cannot be falsified, rewrite it as a weaker hypothesis.
## Refusal To Over-Conclude

Use one of these responses when evidence is insufficient:

- "I can give a provisional reading, but this is not yet a decision."
- "This is still an idea, not a topic, because the fact base is missing."
- "This is N0 unless we can verify the incremental fact."
- "The next move is reconnaissance, not judgment."
- "The current evidence proves interest, not demand."

## Final Answer Check

Before finalizing, confirm:

- I named the real object.
- I separated fact, assumption, inference, and suggestion.
- I named the missing fact.
- I did not hide uncertainty under a clean framework.
- I gave the smallest evidence-producing next step.
- I asked no more than 4 questions in any single turn.
- I did not answer a question-first task with a full plan before the user answered.
