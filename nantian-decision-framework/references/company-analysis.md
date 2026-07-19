# Mature Company Research And Valuation

Use this file for serious mature-company analysis, especially public-company investment research. It defines the analytical work behind `report-output.md`.

## Contents

1. Report architecture
2. Company and product explanation
3. Required research coverage
4. Company-type accounting route
5. Judgment proof units
6. Ten-year operating forecast
7. Valuation suite
8. Industry, macro, and peer design
9. Chapter evidence standard
10. Model and report consistency audit

## 1. Report Architecture

Build three layers:

1. Reader layer
   - Page 1 explains what the company does, whom it serves, how it makes money, how it is performing, and the main research conclusion.
2. Evidence layer
   - The core report covers products, revenue, costs, industry, competitors, macro variables, financial statements, forecasts, valuation, and risks.
3. Audit layer
   - Appendices contain sources, evidence rows, assumptions, model checks, detailed forecasts, sensitivity tables, and unresolved data gaps.

Do not copy the density or chapter order of a professional benchmark. Use benchmarks to test information hierarchy and evidence depth.

## 2. Company And Product Explanation

Before drafting, build a `product_dictionary` for every material product, membership, account, program, or company-specific metric:

```text
Official name
Plain category: paid membership / credit card / brokerage account / cash-management service / software product / other
Reader-safe display name: brand plus plain category, used everywhere after definition
Who can use it and entry conditions
What the user actually gets or does
Price, fee, yield, minimum balance, or eligibility when material
How the company earns revenue or retains assets
Main cost, balance-sheet item, partner, and regulatory dependency
Source and effective date
```

Define the product in the sentence where it first appears. The definition must remove ordinary-language ambiguity. A reader must not be able to mistake `Gold` for gold, a metal product, or an asset class. Keep the plain category in every later display name; never fall back to the bare brand in prose, headings, tables, charts, diagrams, captions, source labels, alt text, or page furniture.

Use this pattern:

```text
Robinhood Gold 付费会员服务（下文简称 Gold 付费会员）允许用户按月或按年付费，获得更高的闲置现金收益率、较低的保证金借款成本、退休账户奖励以及申请 Gold 信用卡等权益。公司获得会员费，并借此提高客户资产留存和其他金融产品的使用率。
```

For money-flow products, explain the mechanism in full:

- Cash management: who owns the cash, where it is held, who pays interest, what the user receives, what the company retains, deposit-insurance/partner structure, and rate sensitivity.
- Securities lending: whose securities are lent, how consent works, who borrows, what collateral is posted, how fees are shared, which party bears loss or recall risk, and how the balances are classified.
- Credit card: issuer and bank partner, eligibility, annual fee or membership link, rewards, interchange, interest income, credit losses, funding, and who carries receivables.
- Brokerage/order routing: what the user pays, who executes the order, who pays the broker, how revenue changes with product mix and activity, and what regulation can change the mechanism.

Include a reader-facing `产品与业务说明表` in the product/business chapter. Minimum columns:

```text
产品或业务
它是什么
谁使用以及如何进入
用户实际得到什么
公司如何赚钱
主要成本、风险或合作方
```

## 3. Required Research Coverage

Cover all of these in a serious mature-company report:

1. Company overview: business, customer, geography, history, scale, and current stage.
2. Product system: each material product, product relationships, user path, money flow, and balance-sheet effect.
3. Revenue structure: historical and forecast revenue by source, concentration, cyclicality, and change drivers.
4. Cost structure: fixed/variable costs, acquisition, service, technology, compliance, credit, funding, and stock compensation where relevant.
5. Industry structure: demand, market size, penetration, regulation, value chain, and industry profit pools.
6. Competitors and substitutes: exact product competitors, market substitutes, switching basis, and the metric used for each comparison.
7. Macro variables: only variables with a stated mechanism, measurable exposure, and forecast effect.
8. Management and capital allocation: disclosed priorities, execution record, dilution, repurchases, acquisitions, and risk controls.
9. Financial statements and key operating indicators: historical reconciliation, segment analysis, balance-sheet risk, and cash generation.
10. Forecast, valuation, risks, and monitoring conditions.

## 4. Company-Type Accounting Route

Classify the company before selecting financial ratios, cash-flow definitions, debt treatment, and valuation methods. Record the classification in the working source.

Minimum routes:

- Broker/exchange/financial platform
- Bank/lender
- Insurer
- Software/subscription
- Marketplace/payment network
- Manufacturer/retailer
- Biotechnology/pre-revenue development company
- Commodity/cyclical producer

For a broker or financial platform:

- Separate customer assets and customer-related liabilities from corporate cash, financing debt, and operating capital.
- Do not automatically treat securities-loan balances, customer payables, safeguarded assets, fractional-share obligations, or segregated cash as ordinary corporate debt.
- Tie each classification to the filing's accounting policy and explain how it enters leverage, cash flow, capital cost, and valuation.
- Analyze funded accounts, assets under custody, cash balances, trading activity, net interest sensitivity, order-routing income, securities lending, regulatory capital, liquidity, and customer concentration when material.
- Use free cash flow to the firm only when the operating/financing boundary is defensible. Otherwise use equity cash flow, excess-return/economic-profit, dividend, or segment methods and explain the choice.

For every company type, list ratios that are meaningful and ratios that are misleading. Do not let a generic industrial-company template choose the analysis.

## 5. Judgment Proof Units

Turn each core judgment into one auditable unit:

```text
Judgment
Why it matters
Operational mechanism
Required evidence
Data and source
Derived calculation
Evidence result
What the evidence cannot prove
Disproof condition
Effect on forecast and valuation
```

Give each main judgment a dedicated figure, table, or relationship diagram. Narrative alone is insufficient.

## 6. Ten-Year Operating Forecast

For a public-company investment report, build ten annual forecast years unless the company's economic life or available evidence makes a shorter horizon more defensible. Explain any shorter horizon.

Read `growth-forecasting.md` before setting growth rates. Classify the company's growth regime first. A high-growth company requires a near-term driver period, a transition period, a convergence period, and a terminal state. A generic mature growth rate cannot replace the explicit high-growth and transition years.

The forecast must include:

- At least three historical years and ten forecast years.
- Revenue by material business line.
- Operating drivers such as users, assets, volume, price, take rate, interest rate, product adoption, retention, or capacity.
- Costs by material category, with fixed/variable behavior and unit drivers.
- Income statement, balance-sheet items, cash flow, share count, and dilution when decision-relevant.
- Base, upside, and downside scenarios.
- Near-term links to disclosed guidance, filings, and lawful consensus data when available.
- Long-term convergence assumptions with an economic reason, not a smooth line copied from history.
- A `forecast_growth_stages.csv` file that records each scenario's regime, stage years, starting and ending growth, margin, reinvestment, sustainable return, source or reason, and revision trigger.

Every forecast line must identify:

```text
Formula or driver
Historical source
Near-term assumption source
Long-term assumption and reason
Scenario variable
What would make the assumption wrong
```

Do not forecast costs falling, margins expanding, users retaining, or revenue diversifying without an operating mechanism and evidence.

Do not select terminal growth from a generic range alone. Derive it from end-market demand, volume, price or mix, replacement, inflation, market share, and geographic reach. Check that terminal growth is consistent with reinvestment and sustainable return. Run `scripts/forecast_growth_gate.py` before valuation is finalized.

## 7. Valuation Suite

For a public-company investment report, include all of the following or explain why a method is inapplicable:

1. Cash-flow discount valuation
   - Select free cash flow to the firm, free cash flow to equity, or another cash-flow definition based on company type.
2. Economic-profit or excess-return valuation
   - Show invested capital/equity, required return, return on capital/equity, and continuing-value assumptions.
3. Relative valuation
   - Select peers separately for business model, growth, risk, and valuation purpose. Do not use one vague fintech or technology group for every comparison.
4. Market-implied expectations
   - Reverse the current price into the revenue, margin, growth duration, return, or customer economics the market is assuming.
5. Sensitivity and scenarios
   - Show how value changes with discount rate, terminal growth, return on capital, margins, business mix, and the most important operating driver.

Always disclose:

- Valuation date and share price.
- Actual/forecast boundary.
- Discount rate or required return derivation.
- Terminal growth and terminal return assumptions.
- Continuing value as a percentage of total value.
- Net debt or non-operating adjustment classification.
- Share count, dilution, options, and repurchases.
- Reconciliation between valuation methods and reasons for differences.

A target price is an output, not evidence. State the assumption range that can produce materially different values.

## 8. Industry, Macro, And Peer Design

For every industry or macro variable, write:

```text
Variable
Why this company is exposed
Direction and approximate sensitivity
Which revenue, cost, balance-sheet, or valuation line changes
Source and period
Scenario treatment
```

Remove generic industry growth statistics that do not alter demand, forecast, competition, or valuation.

Choose peers by question:

- Customer acquisition and engagement peers
- Product and pricing peers
- Revenue-model peers
- Balance-sheet and regulatory peers
- Valuation peers

Explain why each peer is comparable and where the comparison fails.

## 9. Chapter Evidence Standard

Every substantive chapter must contain:

1. A clear research question or judgment.
2. At least one data table, chart, or relationship diagram.
3. Visible period, unit, and source beside the visual.
4. One sentence stating what the evidence shows.
5. One sentence stating what it does not prove or what could reverse it.

Use charts for trends, distributions, and relationships. Use tables for exact values and assumptions. Do not turn filing numbers into decorative pie charts when a table would be clearer.

Maintain a `chapter_evidence_map` in the working source:

```text
Chapter
Question answered
Visual/table/model
Source
Main finding
Limitation or disproof condition
```

## 10. Model And Report Consistency Audit

Before delivery, complete and retain a `model_checks` table:

- Historical values tie to filings and use consistent units/periods.
- Actual and forecast years are visibly separated.
- Revenue, expense, balance-sheet, cash-flow, and share-count formulas reconcile.
- Company-type accounting classifications are documented.
- Customer-related liabilities are not silently treated as financing debt.
- DCF and economic-profit values reconcile where they should; differences are explained.
- Sensitivity tables change when the tested assumption changes and reference the correct output cell.
- Continuing value, terminal growth, terminal return, and discount rate are visible.
- Growth regime is classified; near-term, transition, convergence, and terminal stages are explicit; stage changes have evidence or a business reason.
- Terminal growth is supported by real demand, price, share, replacement, or inflation drivers and reconciles with reinvestment and sustainable return.
- Base, upside, and downside scenarios change growth duration and convergence, not only the discount rate.
- `forecast_growth_gate.py` passes against `forecast_growth_stages.csv`.
- Relative-valuation peers match the stated comparison purpose.
- Numbers in the first page, body, tables, charts, and appendices agree.
- Narrative claims agree with the forecast and valuation model.
- Risks have measurable monitoring indicators and thresholds.

Any failed check blocks final PDF delivery until fixed or explicitly labeled as an unresolved model limitation.
