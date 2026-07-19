# Nantian B+C Report Visual Standard

Use this reference for every final company-analysis PDF and internal-business-plan PDF. It turns the approved B+C direction into an execution standard:

- B, research atlas: mechanisms, relationships, data lineage, and proof structure are visible.
- C, editorial rhythm: each page has one reading job, clear hierarchy, controlled density, and enough white space.

The approved visual reference is `../assets/approved-bc-report-reference.png`. Use it to calibrate hierarchy, density, spacing, and chart treatment. Do not copy its Robinhood content or force every report into three pages.

## 1. Design Read

Before layout work, record these six items in the working notes and visual manifest:

1. Primary reader.
2. Primary decision.
3. Report type: company analysis, public-company investment analysis, internal business plan, or hybrid.
4. What the reader already knows.
5. The most important misunderstanding the report must prevent.
6. The three page types or figures that carry the argument.

## 2. Page Grammar

Each page needs one dominant reading job. Use a stable header, content field, source line, and folio. Split a page when two arguments compete for attention.

### Company report opening

The first page must make the company understandable to a new reader:

- what the company does;
- who it serves;
- how it makes money;
- current scale and performance;
- the main research conclusion;
- three evidence-backed findings;
- four to six key metrics;
- one primary chart or evidence table when it improves comprehension.

Use a two-part composition: concise explanation and conclusion on one side, primary evidence on the other. Keep optional research limitations and process details off the opening page.

### Mechanism pages

Use these pages for products, users, behavior, money flow, cost, risk, competitors, and substitutes. Prefer a relationship diagram plus a short explanation and a visible evidence boundary. Give every branded product a reader-safe brand-plus-category display name. Use that name in headings, tables, charts, diagrams, captions, alt text, source labels, and page furniture; never fall back to a bare ambiguous brand.

### Evidence pages

Use these pages for historical changes, operating indicators, forecasts, valuation, scenarios, and sensitivity. Separate facts, estimates, and analyst assumptions visually. Put period, unit, source, and the historical/forecast boundary next to the figure.

### Internal business-plan pages

Use the same visual language with different content:

- opening: project, target user, painful workflow, offer, current substitute, current stage;
- mechanism: first-customer workflow, market substitute, product substitute, delivery and money flow;
- evidence: demand evidence, experiment results, unit economics, operating plan, stop conditions.

## 3. Visual System

Default visual language:

- warm off-white paper background;
- near-black body text;
- dark green for structure and primary emphasis;
- coral, teal, mustard, and restrained gray for categorical distinction;
- thin rules and light fills for grouping;
- square or minimally rounded geometry;
- no decorative gradients, glow, large ornamental shapes, or repeated dark title bars.

Use one dominant accent and a small categorical palette. Color must encode meaning or hierarchy. Keep sufficient contrast: white or near-white text on dark fills, dark text on light fills.

Typography follows `report-output.md`: body at least 10.5 pt, tables at least 9.5 pt, source notes at least 8.5 pt. Never shrink type to preserve a page count.

## 4. Chart Selection Rules

Choose the chart from the reader's comparison task.

### Revenue or composition

- Use sorted horizontal bars with direct amount and share labels.
- Keep totals separate from components; do not plot a total as a peer series beside its parts.
- Use a common unit and state the period in the title or note.

### Multi-line forecast

- Use small multiples when series have different scales or business meanings.
- Keep zero visible when it materially affects interpretation.
- Separate historical and forecast periods with line style, shading, or a labeled boundary.
- Label the last historical value and forecast endpoint directly.
- A public-company investment report normally shows total revenue plus material revenue sources or operating drivers.

### Sensitivity analysis

- Use a complete two-dimensional matrix when two assumptions jointly change valuation or another output.
- Show every tested combination, label both axes with full terms and units, and outline the base case.
- Use a diverging or sequential scale that remains readable in print.
- A gradient strip or isolated high/low range cannot replace the matrix.

### Product, customer, and revenue relationships

- Use a left-to-right layered relationship diagram with explicit column headings.
- Suitable columns include product, user action or benefit, company revenue/cost effect, and risk or dependency.
- A line shows a supported relationship. Line width may represent magnitude only when quantitative evidence exists and the legend states the unit.
- Put uncertain links in a distinct style and state what evidence would verify them.

### Other figures

- Time trend: line chart with direct labels and event annotations only when relevant.
- Change explanation: waterfall or contribution bars with complete metric, direction, amount, unit, and period.
- Competitor comparison: purpose-specific table or dot plot; state where each comparison is valid.
- Flow of money or data: Sankey only when quantities are known; otherwise use a labeled relationship diagram.

## 5. Figure Contract

Every figure must include:

1. A reader-facing title.
2. A one-sentence takeaway stating what the figure supports.
3. Period and unit.
4. Visible source near the figure.
5. Historical/forecast distinction when applicable.
6. Definitions for uncommon abbreviations and company-specific terms.
7. A note when the figure is a schematic, proxy, estimate, or analyst calculation.
8. Reader-safe brand-plus-category names for every branded product shown in the figure.

Prefer direct labels over distant legends. Avoid dual axes unless the analytical question cannot be answered another way. Do not use three-dimensional charts, pie charts with many slices, decorative icons as data marks, or rainbow color sequences.

## 6. Production Pipeline

For quantitative and relationship charts:

1. Keep source data in a structured table.
2. Prefer Observable Plot for standard statistical charts and layered relationship diagrams.
3. Use D3 or another proven chart library when the required layout is unsupported by Observable Plot.
4. Export charts as SVG and embed the SVG in the editable report source.
5. Keep the chart-generation source beside the report.
6. Do not draw final quantitative charts with ad hoc HTML shapes or manually positioned page elements.

For tables and prose layout, use HTML/CSS, document tools, or another editable source. The final PDF must have an editable source file, chart source, source data, and a visual manifest.

## 7. Required Visual Package

For a mature-company report, select the figures that carry the argument. The minimum package remains defined in `report-output.md`. The following four treatments are mandatory when the underlying analysis exists:

- revenue or business composition: sorted horizontal bars;
- multi-series ten-year forecast: small multiples;
- two-variable valuation sensitivity: full matrix heatmap;
- product/customer/revenue linkage claim: layered relationship diagram.

For an internal business plan, the minimum package is:

- first-customer workflow;
- market-substitute and product-substitute comparison;
- first-offer or value-gap evidence;
- experiment and operating plan;
- risk and stop-condition table.

## 8. Visual Manifest And Gates

Create `report_visual_manifest.json` from `../assets/report-visual-manifest.template.json`. Record the report files, chart engine, figure contracts, page screenshots, and review results.

Run the two visual-production gates before packaging the final delivery:

```powershell
python -X utf8 scripts/report_quality_gate.py <report.md>
python -X utf8 scripts/report_visual_gate.py <report_visual_manifest.json>
```

After these pass, apply `company-delivery-package.md` and run the separate delivery-package gate. A visually complete PDF does not by itself satisfy the company-research delivery contract.

Then inspect the rendered PDF at 100 percent zoom:

- opening page;
- densest table page;
- at least one relationship-diagram page;
- forecast and sensitivity pages for an investment report;
- all pages as thumbnails to detect rhythm, clipping, and repetition.

A final report fails visual review when text needs zooming, labels overlap, elements clip, a dark fill carries dark text, tables touch adjacent content, a chart lacks a source or unit, forecasts blend into historical data, or the page argument cannot be identified within several seconds.
