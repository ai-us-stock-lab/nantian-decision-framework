# Growth Regime And Multi-Stage Forecasting

Use this reference for every public-company forecast. It is mandatory when recent growth is materially above the company's likely mature rate.

## 1. Classify The Growth Regime First

Choose one regime before setting annual growth rates:

- `high-growth`: structural demand, product adoption, capacity release, or share gains can support several years of above-normal growth.
- `cyclical`: growth is dominated by inventory, pricing, customer capital expenditure, commodity, or replacement cycles.
- `turnaround`: growth depends on recovery from disruption, restructuring, or a low comparison base.
- `mature`: demand and market share are relatively stable.
- `mixed`: different material business lines belong to different regimes and must be modeled separately.

Recent reported growth does not determine the regime by itself. Distinguish demand expansion, capacity release, price or product mix, market-share change, acquisition, currency, and low-base effects.

## 2. Use Four Forecast Stages

For a high-growth or mixed company, model four explicit stages:

1. `near-term`: normally years 1-3. Use disclosed guidance, orders or backlog, capacity, utilization, customer spending, product ramps, lawful consensus, pricing, and known contracts.
2. `transition`: normally years 4-7. Model market growth, supply additions, competition, price decline, product cycles, share movement, and capacity constraints.
3. `convergence`: normally years 8-10. Move revenue growth, margins, capital intensity, and returns toward a sustainable state. State the causal breakpoint for the change.
4. `terminal`: begin only after the explicit forecast has approached sustainable growth, margins, reinvestment, and returns.

Do not apply a low mature growth rate to the first forecast years. Do not extend one exceptional recent growth rate through the whole forecast. A smooth line is not evidence: every stage and breakpoint needs a business reason.

For cyclical companies, the path may rise and fall. Model the cycle explicitly and explain inventory, utilization, price, and replacement assumptions. Do not force a monotonic decline merely to make the spreadsheet look smooth.

## 3. Build Growth From Drivers

Model material business lines separately. Use the narrowest drivers supported by evidence, for example:

```text
Revenue = addressable demand x company share x price and product mix
Revenue = units shipped x average selling price
Revenue = active customers x activity per customer x take rate
Revenue = capacity x utilization x yield x average selling price
```

Reconcile segment forecasts to total revenue. Separate organic growth from acquisitions and currency. Record how capacity, working capital, capital expenditure, and operating expense must change to support each growth path.

## 4. Derive The Terminal State

Do not choose terminal growth from a generic range alone. Explain it through long-run end-market volume, replacement demand, price or mix, inflation, market share, and geographic reach.

Check financial consistency:

```text
Sustainable growth approximately equals reinvestment rate x sustainable return on capital
```

For equity models, use retention and sustainable return on equity when more appropriate. A model cannot assume positive perpetual growth with no reinvestment unless the economics explicitly support it. Terminal return, margin, reinvestment, and growth must describe the same mature company.

## 5. Make Scenarios Change The Business Path

Base, upside, and downside scenarios must vary at least three of these:

- peak near-term growth;
- duration of above-normal growth;
- speed and shape of convergence;
- market share or price and product mix;
- capacity and utilization;
- mature margin and capital intensity;
- terminal growth and sustainable return.

Changing only the discount rate does not create a business scenario.

## 6. Required Artifacts And Checks

Create `forecast_growth_stages.csv` from `../assets/forecast-growth-stages.template.csv`. Keep one row for each scenario and stage. Then run:

```powershell
python -X utf8 scripts/forecast_growth_gate.py <forecast_growth_stages.csv>
```

The assumption register and report must show:

- regime classification and evidence;
- growth contribution by demand, share, price or mix, capacity, acquisition, currency, and base effects where material;
- annual growth path and four stage boundaries;
- source or reason and revision trigger for every stage;
- terminal demand drivers;
- terminal reinvestment and sustainable return consistency;
- scenarios that change growth duration and convergence, not only valuation parameters.

Any unexplained phase jump, generic terminal-rate assumption, unsupported high-growth extension, or premature mature-rate assumption blocks final delivery.
