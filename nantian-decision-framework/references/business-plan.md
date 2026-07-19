# Nantian Business Plan Builder

Use this file when the user asks to build, judge, revise, or commercialize a business idea. The goal is not to produce a polished investor deck first. The goal is to discover whether a real demand can replace an existing choice, then turn that replacement into a repeatable loop with proof, scale, and defensible advantage. If the user asks for a final business-plan document, treat it as an internal operating plan unless the user explicitly asks for investor-facing material.

## Core Rule

Do not start from the product, technology, channel, AI workflow, or founder preference. Start from replacement:

`real customer -> real scene -> market substitute -> product substitute -> three capacities -> key operating ratio -> what the user gets -> why switching is worth it -> first usable offer -> proof -> repeat usage and retention -> business loop -> scale/network effect -> advantage -> 2 percent test`

Two substitute levels are mandatory:

- Market substitute: the broad category, budget pool, behavior, or job being replaced. This chooses the pond.
- Product substitute: the exact product, service, workflow, habit, brand, or person being replaced. This finds the opponent.

If either substitute is unknown, the next step is reconnaissance, not a business plan.

## Solve, Do Not Only Ask

This module must help answer the business-plan questions, not merely list them. Use a three-part loop:

1. Ask the user only for context that cannot be discovered externally.
   - Founder goal, risk tolerance, available time, budget, network, resources, unfair access, private constraints, and desired role.
   - Firsthand observations, customer conversations, private data, and what the user is willing or unwilling to do.
2. Research externally for facts that should not depend on the user's memory or guess.
   - Market structure, competitor products, pricing, public company filings, earnings calls, investor presentations, technical docs, API pricing, regulations, credible reports, papers, benchmarks, customer reviews, job postings, procurement pages, and comparable cases.
3. Answer each gate with a status.
   - Answered by user.
   - Answered by external evidence.
   - Inferred with uncertainty.
   - Still unknown; name the next evidence source.

Do not ask the user to answer public facts that the agent can reasonably research. Do not use external research to guess private constraints that only the user can know.

## Evidence Acquisition Protocol

Before writing a serious business plan, build a small evidence packet. Use current external sources when the market, pricing, competitors, regulation, or public-company facts may have changed.

For broader source strategy, public-company analysis, broker-grade data stacks, source manifests, evidence tables, data-gap registers, and available-data exhaustion, also use `research-execution.md`.

For fixed-structure PDF reports, company-analysis reports, or internal business-plan documents, also use `report-output.md`.

Prioritize sources in this order:

1. Original and official sources
   - Public-company filings, annual reports, 10-K/10-Q/20-F, S-1/F-1, earnings releases, earnings-call transcripts, investor presentations, regulatory filings, official product/pricing pages, technical documentation, status pages, policy pages, and government/regulator pages.
2. High-quality research and market evidence
   - Industry reports, research papers, standards bodies, credible analyst notes, procurement documents, benchmark datasets, reputable trade publications, and official statistics.
3. Competitor and customer evidence
   - Competitor websites, pricing pages, changelogs, product docs, app-store reviews, forum complaints, community posts, case studies, job postings, customer interviews, and usage screenshots when available.
4. Weak signals
   - Social-media chatter, founder claims, community excitement, waitlists, and press coverage. Treat these as leads, not proof.

For each important claim, record:

- Source name and link or local artifact.
- Publication date or filing period.
- What the source directly says.
- Which gate it supports.
- What it does not prove.

If research cannot be done in the current turn, label the missing evidence and avoid presenting a polished plan as fact-based.

## Gate Answering Table

When the user wants a rigorous plan, summarize the 15 gates like this:

```text
Gate: ...
Current answer: ...
Evidence source: user / external source / inference / unknown
Confidence: high / medium / low
Missing evidence: ...
Implication: build / test / pause / reject / narrow
```

Use the table to solve the plan, not to create bureaucracy. For a short chat answer, collapse the table into the few gates that change the conclusion.

## Fifteen Business Plan Gates

Use these gates as the full Nantian-style business-plan checklist. Do not dump all gates mechanically in every short answer. For serious plans, cover all gates; for exploratory chat, name which gates are known, unknown, or most urgent.

1. Three capacities
   - Resource capacity: money, supply, infrastructure, regulation, channel, talent, data, or compute needed to satisfy demand.
   - Sales capacity: low-end diffusion, upgrade replacement, natural growth, maintenance, or decline.
   - Social capacity: livelihood-level social value, broad social permission, or edge-market Darwinian competition.
   - Failure signal: the plan claims a huge market but one capacity blocks real adoption.

2. Center law / unit ratio
   - Identify the primary ratio that makes the system move: cost per task, time to result, output per watt, certainty per decision, trust per interaction, margin per customer, or learning per iteration.
   - A plan without a center law is usually only a story.

3. Product power triangle
   - Use value: practical function, reliability, quality, speed, convenience.
   - Price: money paid plus hidden switching, learning, trust, and coordination cost.
   - Added value: identity, status, aesthetics, belonging, respect, confidence, or self-actualization.
   - Choose whether the first product wins by cost-performance, added value, or a technical leap that improves both.

4. Consumer surplus
   - Test whether perceived value minus price is large enough to overcome switching friction.
   - Include social friction, information gaps, gullibility tax, brand premium, and trust cost.
   - If the surplus is not obvious to the first customer, the plan should pause or narrow.

5. MVP / MVH / PMF
   - MVP: smallest useful function in the real scene.
   - MVH: smallest repeatable happiness, identity, trust, or emotional satisfaction for user-mode products.
   - PMF: repeatable acquisition and retention inside the chosen pond.
   - Do not call a demo, waitlist, or compliment PMF.

6. 90-9-1 traffic/user split
   - Separate traffic, unstable interest, and real users.
   - Name which evidence belongs to which layer.
   - Do not use traffic evidence to prove user love.

7. Traffic-first versus user-first path
   - Traffic-first fits broad use value, cost reduction, low friction, and technology upgrades.
   - User-first fits high-added-value, trust-heavy, community, identity, brand, or mission-heavy products.
   - The wrong path creates false proof.

8. Crossing the chasm
   - Early believers: because they believe, they see.
   - Practical majority: because they see, they believe.
   - Late skeptics: even seeing, they do not believe.
   - The plan must say what proof moves the second group and why not to waste early resources on the third.

9. Effective area
   - Define the smallest supply-demand efficiency boundary where the plan can win.
   - First find the "1"; then add zeroes.
   - Advantage outside the effective area does not count.

10. Scale effect versus network effect
   - Scale effect: unit cost falls, unit output rises, unit resource consumption falls, or delivery becomes faster/reliable with volume.
   - Network effect: one more node makes existing nodes more valuable.
   - More users alone is not network effect; larger size alone is not scale effect.

11. Business model ten blocks
   - Customer segments, value proposition, distribution, customer relationship, revenue, cost, core resources, key activities, key partners, effective area.
   - Use this after demand and substitutes are clear, not before.

12. Profit model must not damage business model
   - Check whether the revenue model weakens demand, trust, retention, scale, user identity, or long-term advantage.
   - High short-term margin can be a bad plan if it destroys the loop.

13. 433 operating advantage
   - Product: single product, multiple products, integrated product, product matrix.
   - Operation: controllable, replicable, closed system, open ecosystem.
   - Management: process, methodology, basic law, values.
   - Use this to judge whether the business depends only on founder force or can become reproducible.

14. Process victory / result victory / order victory
   - Process victory: the organization can repeatedly do the work.
   - Result victory: usage, revenue, retention, or financial result appears.
   - Order victory: the business creates or inherits durable rules where others must play by its logic.
   - Do not overrate a one-time result as order victory.

15. 2 percent test
   - Convert uncertain but important plans into small reversible probes.
   - Define the test budget, test duration, evidence target, and stop condition.
   - The test should create facts, not just activity.

## Market Substitute Versus Product Substitute

Market substitute answers:

- Which budget, category, time slot, workflow, or social function are we trying to enter?
- Is this replacing an old market, expanding a market, or creating a new category from an existing behavior?
- Why is this pond attractive: unsatisfied demand, structural cost decline, new technology, new regulation, new distribution, or changing consensus?
- What would make the pond too small, too expensive, too regulated, or too slow?

Product substitute answers:

- What exact thing does the customer choose today?
- Why is that thing insufficient now: too expensive, slow, unreliable, low status, hard to use, low trust, or emotionally wrong?
- Under what condition would the customer switch?
- Which unit ratio must improve enough to be obvious: cost per job, time to result, error rate, trust per interaction, output per resource, status per dollar, or certainty per decision?
- What part of the substitute should be copied, improved, reduced, or removed?

Do not confuse the two. "Electric vehicles replace fuel cars" is market substitute. "Model 3 replaces BMW 3 Series / Audi A4 / Mercedes C-Class in a specific purchase scene" is product substitute.

## Business Plan Sequence

Use this order:

1. First customer
   - Name the narrowest customer with the strongest current pain.
   - Avoid "everyone", "SMBs", "creators", or "AI users" until a real scene is named.
2. Real scene and pain
   - What happens today?
   - What does the customer lose: money, time, certainty, status, trust, energy, or opportunity?
3. Market substitute
   - Which pond are we entering?
   - Is this a growing pond, replacement pond, maintenance pond, or edge pond?
4. Product substitute
   - Which exact product, workflow, habit, provider, or brand must lose usage?
   - Why can we beat it in this first pond?
5. Value gap and unit ratio
   - Convert the pain into one primary ratio.
   - The ratio must explain why switching is worth the friction.
6. Three capacities
   - Check resource capacity, sales capacity, and social capacity before claiming market size.
   - Name the bottleneck capacity if one of the three is weak.
7. User value and switching reason
   - State what the user gets done, what it costs, and what extra trust, status, convenience, or confidence it creates.
   - Say whether the user benefit is large enough to overcome switching friction.
8. First offer
   - Define the narrowest useful product or service.
   - Specify what is deliberately excluded.
   - Mark whether it is MVP, MVH, or both.
9. Proof plan
   - What customer behavior proves demand: payment, repeated use, referral, migration, saved cost, lower error, or public endorsement?
   - What evidence only proves curiosity or traffic?
   - Separate 90-9-1 traffic, interest, and real users.
10. Opening path
   - Choose traffic-first or user-first.
   - Name the chasm group being served first and the proof needed for the practical majority.
11. Revenue and cost loop
   - Who pays, how often, for what result?
   - What are the main delivery costs, acquisition costs, support costs, and trust costs?
   - Check whether the profit model damages the business model.
12. Business model blocks
   - Fill the ten blocks only after the demand, substitute, and proof layers are clear.
13. Scale or network path
   - Scale effect: what gets cheaper, faster, or more reliable as volume grows?
   - Network effect: why does one more customer, supplier, data point, or node make the system better for existing users?
14. Effective area and competitive advantage
   - What can we do in this effective area that alternatives cannot?
   - Is the advantage data, workflow, trust, distribution, cost structure, supply access, community, or switching cost?
15. Operating maturity
   - Use 433 to judge whether product, operation, and management are repeatable.
   - Name the current victory type: process, result, or order.
16. Kill conditions and 2 percent test
   - What fact would prove the market substitute is wrong?
   - What fact would prove the product substitute is too strong?
   - What fact would prove this is a feature, not a business?
   - What small reversible test creates the next Bayesian fact?

## Output Template

For a business plan answer, lead with:

1. Conclusion: build, test, pause, or reject.
2. First customer and real scene.
3. Market substitute: the pond being entered.
4. Product substitute: the exact opponent.
5. Three capacities: resource, sales, social.
6. Key operating ratio: the main cost, time, trust, margin, or output ratio that must improve.
7. User value and switching reason: what the user gets, what it costs, what extra trust/status/convenience it creates, and whether the benefit is larger than switching friction.
8. First offer: the first usable version and any minimum trust/emotional value required.
9. Proof: behavior that proves demand, with 90-9-1 separated.
10. Opening path: traffic-first or user-first, and chasm proof.
11. Business loop: ten blocks, revenue, cost, delivery, acquisition, and profit-model risk.
12. Scale/network path: what could compound and how to measure it.
13. Effective area and advantage: what can be defended, what can fail.
14. Operating maturity: 433 and process/result/order victory.
15. Smallest next step: a 2 percent test or reconnaissance action.

For a final internal business-plan document, do not stop at this chat template. Use `report-output.md` and produce the fixed Internal Business Plan structure with assumptions, evidence status, operating plan, risks, stop conditions, and appendices. Translate framework terms into plain table headers before delivery.

## Question-First Version

When key context is missing, choose 1-3 questions from this list and stop:

1. Who is the first customer in a real scene, not a category label?
2. What are they using, buying, asking, or doing today instead?
3. Are we replacing a broad market/category, or a specific product/workflow inside that market?
4. Which unit ratio or product-triangle edge must improve enough for them to switch?

Each question must change the plan. Do not ask for a full business plan from the user before doing the business-plan work.

Question-first does not mean research-never. If the next missing facts are external facts, state that the next move is research and gather them when tools are available. If the missing facts are user-private facts, ask the user. In mixed cases, ask 1-3 user-private questions and independently research the external evidence.

## External Research By Gate

Use these source patterns to answer the gates:

- First customer and real scene: customer interviews, forums, reviews, workflow screenshots, job descriptions, support tickets, procurement pages.
- Market substitute: industry reports, category reports, official statistics, competitor categories, budget/procurement language, public-company segment disclosures.
- Product substitute: competitor product pages, pricing pages, docs, app reviews, customer complaints, migration guides, comparison pages.
- Three capacities: infrastructure supply, vendor pricing, distribution channels, regulation, labor/talent data, usage or shipment data, public filings.
- Key operating ratio: benchmarks, per-user/per-order revenue-cost-profit data, pricing pages, technical docs, operational metrics, case studies, and public-company operating indicators.
- User value and switching reason: competitor pricing, total cost of ownership, reviews, switching-cost evidence, brand/status signals, and user willingness-to-pay evidence.
- MVP/MVH/PMF: retention evidence, repeated usage, paid pilots, referrals, NPS clues, renewal or expansion data.
- 90-9-1 and opening path: funnel data, traffic sources, conversion, user-group behavior, community repeat participation.
- Crossing the chasm: adoption by reference customers, case studies, procurement acceptance, compliance approvals, integrations, analyst/customer proof.
- Business model and profit model: revenue model, gross margin, CAC/payback clues, support cost, delivery cost, public-company comparables.
- Scale/network effects: cost curves, learning curves, volume pricing, data/network flywheel evidence, old-user value increases, referral behavior.
- Effective area and advantage: competitor limitations, distribution barriers, trust/data/workflow assets, switching costs, regulatory or supply constraints.
- 433 and victory type: repeatable process evidence, team/process docs, multi-product operation, founder dependency, operational history.
- 2 percent test: cheapest way to generate the next Bayesian fact: landing page, paid pilot, manual service, interview sprint, prototype, brokered transaction, dataset audit, or small paid ad test.

## Failure Checks

- If there is no product substitute, demand is still imagined.
- If there is no market substitute, the pond is still vague.
- If the three capacities do not support adoption, market size is decorative.
- If no center law is named, the plan has no operating spine.
- If the plan cannot clearly explain what the user gets, what it costs, and why the benefit exceeds switching friction, the value proposition is vague.
- If the user benefit does not clearly exceed switching friction, the plan should narrow or stop.
- If the first proof is "people say it is interesting", demand is not proven.
- If 90-9-1 is blurred, traffic may be mistaken for users.
- If the traffic-first/user-first path is wrong, early evidence may be false.
- If there is no chasm proof, early believers may never become a market.
- If there is no effective area, moat claims are invalid.
- If scale effect and network effect are not separated, compounding claims are probably loose.
- If the business model ten blocks are filled before demand is proven, the plan is pretending.
- If the profit model damages trust or demand, the business model is being consumed.
- If 433 is weak, the business may depend only on the founder.
- If one-time results are treated as order victory, durability is overstated.
- If the only advantage is "we use AI", rewrite from the customer scene.
- If the value gap is less than switching friction, the plan should pause.
- If a small test cannot create evidence, the plan is too abstract.
