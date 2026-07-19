# Nantian Company Research Delivery Package

Use this reference for every final mature-company or public-company research task. It standardizes what the user receives, independently of how short or detailed the original prompt was.

## Core Rule

A completed company report is a research package. The PDF is the primary reading artifact; the evidence, model, data, and validation files remain visible and reusable.

Every final company-research task must create seven user-facing categories:

1. Final PDF report.
2. Editable complete report.
3. Dimension-specific comparison architecture.
4. Ten-year forecast and valuation model.
5. Raw data, derived data, and assumptions.
6. Source directory, evidence table, and data-gap register.
7. Research and validation summary.

Create a human-readable `delivery_index.md` that explains and links all seven categories. Create `report_delivery_manifest.json` from `../assets/report-delivery-manifest.template.json` for machine validation.

## Required Contents

### 1. Final PDF report

- Final reader-facing PDF.
- PDF has passed content, visual, and rendered-page review.

### 2. Editable complete report

- Canonical Markdown source.
- Editable layout source such as HTML, DOCX, or another format used to build the PDF.
- Keep report text, figure references, and source notes synchronized with the PDF.

### 3. Dimension-specific comparison architecture

- A separate CSV, XLSX, or Markdown file.
- State each comparison object, comparison purpose, valid dimensions, invalid dimensions, evidence required, and the question the comparison answers.
- Do not hide the comparison logic only inside the PDF.

### 4. Ten-year forecast and valuation model

For public-company investment reports, expose files that make these analyses reusable:

- driver-based ten-year forecast;
- growth-regime and four-stage assumption table (`forecast_growth_stages.csv`);
- cash-flow discount valuation;
- economic-profit or excess-return valuation;
- purpose-matched relative valuation;
- market-implied expectations or reverse valuation;
- base, upside, and downside scenarios;
- full sensitivity analysis;
- model checks.
- passed `forecast_growth_gate.py` result for public-company investment reports.

One workbook may contain several components, but the delivery index must state where each component is located.

### 5. Raw data, derived data, and assumptions

- historical financial and operating data used by the report;
- derived tables or calculations;
- assumption register with source, rationale, period, and sensitivity;
- product dictionary when material branded products exist.

Do not present analyst assumptions as raw company data.

### 6. Source directory, evidence table, and data gaps

Expose three distinct artifacts:

- source manifest: source title, type, issuer, date, URL or local reference, access date, and use;
- evidence table: claim, source, period, extracted fact, analysis, proof status, limitation, and disproof condition;
- data-gap register: missing item, why it matters, availability class, collection attempt, proxy, and next action.

The source manifest must contain every material source used in the report, not only a short list of representative links.

### 7. Research and validation summary

- what was researched and what was not;
- benchmark comparison;
- model consistency results;
- content gate result;
- visual gate result;
- page review result;
- remaining limitations and the evidence that would change the conclusion.

Keep SVG figures and rendered page previews in clearly named folders and link those folders from this category.

## Suggested Directory

```text
outputs/
  delivery_index.md
  report_delivery_manifest.json
  report.pdf
  report.md
  report.html
  comparison/
  model/
  data/
  evidence/
  validation/
  figures/
  previews/
```

Existing project conventions may use different folders. The manifest and delivery index must still expose the same seven categories.

## Delivery Index Contract

Use `../assets/company-delivery-index.template.md` as the starting point. For each category:

- use a normal-reader title;
- state what the artifact contains;
- link the file or directory;
- state format and period when relevant;
- distinguish report conclusions from reusable research evidence.

Do not list every SVG or page preview in the final chat response. Link the grouped folders from the delivery index and research-validation category.

## Final Response Contract

The final response must contain:

1. A concise research conclusion.
2. A prominent link to the final PDF.
3. A prominent link to `delivery_index.md`.
4. Seven short category links or a compact seven-row list.
5. Content, visual, delivery, model, and page-review status.

A final response that links only the PDF fails delivery even when supporting files exist on disk. A final response that mentions supporting files without links also fails delivery.

## Machine Gate

Run all three gates before final delivery:

```powershell
python -X utf8 scripts/report_quality_gate.py <report.md>
python -X utf8 scripts/report_visual_gate.py <report_visual_manifest.json>
python -X utf8 scripts/report_delivery_gate.py <report_delivery_manifest.json>
```

Treat any `FAIL` as an unfinished deliverable. A draft may bypass a gate only when the user explicitly requests a draft or intermediate stage.
