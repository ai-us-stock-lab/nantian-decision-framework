#!/usr/bin/env python3
"""Validate the visual manifest required by the Nantian B+C report standard."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED_REVIEW_FLAGS = {
    "text_readable",
    "no_clipping",
    "no_overlap",
    "contrast_pass",
    "table_spacing_pass",
    "sources_and_units_visible",
    "historical_forecast_distinct",
    "all_pages_thumbnail_reviewed",
}

REQUIRED_PAGE_ROLES = {"opening", "densest-table", "relationship-diagram"}
COMPANY_FIGURES = {"composition", "relationship"}
INVESTMENT_FIGURES = {
    "composition",
    "relationship",
    "forecast-small-multiples",
    "sensitivity-matrix",
}
BUSINESS_PLAN_FIGURES = {
    "first-customer-workflow",
    "substitute-comparison",
    "experiment-plan",
}


def resolve(base: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else (base / path).resolve()


def require_text(errors: list[str], data: dict, key: str) -> None:
    if not isinstance(data.get(key), str) or not data[key].strip():
        errors.append(f"missing non-empty field: {key}")


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print("Usage: python -X utf8 report_visual_gate.py <report_visual_manifest.json>")
        return 2

    manifest_path = Path(argv[1]).resolve()
    if not manifest_path.exists():
        print(f"FAIL file not found: {manifest_path}")
        return 2

    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL invalid manifest: {exc}")
        return 2

    errors: list[str] = []
    base = manifest_path.parent

    if data.get("standard") != "nantian-bc-v1":
        errors.append("standard must be nantian-bc-v1")

    report_type = data.get("report_type")
    if report_type not in {"company-analysis", "public-company-investment", "internal-business-plan", "hybrid"}:
        errors.append("report_type is invalid")

    for key in ("primary_reader", "primary_decision", "editable_source", "pdf", "chart_engine"):
        require_text(errors, data, key)

    for key in ("editable_source", "pdf"):
        value = data.get(key)
        if isinstance(value, str) and value.strip() and not resolve(base, value).exists():
            errors.append(f"referenced file does not exist: {key}={value}")

    if data.get("vector_charts") is not True:
        errors.append("vector_charts must be true")

    figures = data.get("figures")
    if not isinstance(figures, list) or not figures:
        errors.append("figures must be a non-empty list")
        figures = []

    figure_types: set[str] = set()
    for index, figure in enumerate(figures, start=1):
        if not isinstance(figure, dict):
            errors.append(f"figure {index} must be an object")
            continue
        for key in ("title", "type", "takeaway", "period", "unit", "source", "actual_forecast_boundary", "file"):
            if not isinstance(figure.get(key), str) or not figure[key].strip():
                errors.append(f"figure {index} missing non-empty field: {key}")
        figure_type = figure.get("type")
        if isinstance(figure_type, str):
            figure_types.add(figure_type)
        file_value = figure.get("file")
        if isinstance(file_value, str) and file_value.strip():
            figure_path = resolve(base, file_value)
            if not figure_path.exists():
                errors.append(f"figure {index} file does not exist: {file_value}")
            elif figure_path.suffix.lower() != ".svg":
                errors.append(f"figure {index} must use SVG: {file_value}")

    if report_type == "internal-business-plan":
        required_figures = BUSINESS_PLAN_FIGURES
    elif report_type == "public-company-investment" or data.get("investment_relevant") is True:
        required_figures = INVESTMENT_FIGURES
    else:
        required_figures = COMPANY_FIGURES
    missing_figures = sorted(required_figures - figure_types)
    if missing_figures:
        errors.append("missing required figure types: " + ", ".join(missing_figures))

    page_reviews = data.get("page_reviews")
    if not isinstance(page_reviews, list):
        errors.append("page_reviews must be a list")
        page_reviews = []
    reviewed_roles: set[str] = set()
    for index, review in enumerate(page_reviews, start=1):
        if not isinstance(review, dict):
            errors.append(f"page review {index} must be an object")
            continue
        role = review.get("role")
        screenshot = review.get("screenshot")
        if isinstance(role, str):
            reviewed_roles.add(role)
        if review.get("reviewed_at_100_percent") is not True:
            errors.append(f"page review {index} was not reviewed at 100 percent")
        if not isinstance(screenshot, str) or not screenshot.strip():
            errors.append(f"page review {index} missing screenshot")
        elif not resolve(base, screenshot).exists():
            errors.append(f"page review {index} screenshot does not exist: {screenshot}")
    missing_roles = sorted(REQUIRED_PAGE_ROLES - reviewed_roles)
    if missing_roles:
        errors.append("missing required page review roles: " + ", ".join(missing_roles))

    review_flags = data.get("visual_review")
    if not isinstance(review_flags, dict):
        errors.append("visual_review must be an object")
        review_flags = {}
    for flag in sorted(REQUIRED_REVIEW_FLAGS):
        if review_flags.get(flag) is not True:
            errors.append(f"visual review flag must be true: {flag}")

    if errors:
        for error in errors:
            print(f"FAIL\tvisual-manifest\t{error}")
        return 1

    print("PASS report visual gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

