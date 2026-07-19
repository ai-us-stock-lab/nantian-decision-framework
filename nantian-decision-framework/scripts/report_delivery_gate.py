#!/usr/bin/env python3
"""Validate the seven-category Nantian company research delivery package."""

from __future__ import annotations

import json
import sys
from pathlib import Path


REQUIRED_CATEGORIES = {
    "final_pdf": "完整 PDF 报告",
    "editable_report": "可编辑完整报告",
    "comparison_architecture": "分维度比较架构",
    "forecast_valuation_model": "十年预测与估值模型",
    "data_assumptions": "原始数据、派生数据与假设",
    "sources_evidence_gaps": "来源目录、证据表与数据缺口",
    "research_validation": "研究验证说明",
}

REQUIRED_QUALITY_FLAGS = {
    "content_gate_passed",
    "visual_gate_passed",
    "model_checks_passed",
    "pdf_page_review_passed",
}

MIN_PATHS = {
    "final_pdf": 1,
    "editable_report": 2,
    "comparison_architecture": 1,
    "forecast_valuation_model": 2,
    "data_assumptions": 2,
    "sources_evidence_gaps": 3,
    "research_validation": 2,
}


def resolve(base: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else (base / path).resolve()


def existing_nonempty(path: Path) -> bool:
    if not path.exists():
        return False
    if path.is_file():
        return path.stat().st_size > 0
    return any(path.iterdir())


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print("Usage: python -X utf8 report_delivery_gate.py <report_delivery_manifest.json>")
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

    if data.get("standard") != "nantian-company-delivery-v1":
        errors.append("standard must be nantian-company-delivery-v1")

    for key in ("company", "report_type", "research_date", "delivery_index"):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"missing non-empty field: {key}")

    delivery_index_value = data.get("delivery_index")
    delivery_index_path: Path | None = None
    if isinstance(delivery_index_value, str) and delivery_index_value.strip():
        delivery_index_path = resolve(base, delivery_index_value)
        if not existing_nonempty(delivery_index_path):
            errors.append(f"delivery index does not exist or is empty: {delivery_index_value}")

    categories = data.get("categories")
    if not isinstance(categories, dict):
        errors.append("categories must be an object")
        categories = {}

    missing_categories = sorted(set(REQUIRED_CATEGORIES) - set(categories))
    if missing_categories:
        errors.append("missing categories: " + ", ".join(missing_categories))

    index_text = ""
    if delivery_index_path and delivery_index_path.is_file():
        index_text = delivery_index_path.read_text(encoding="utf-8-sig", errors="replace")

    resolved_by_category: dict[str, list[Path]] = {}
    for category_id in sorted(REQUIRED_CATEGORIES):
        category = categories.get(category_id)
        if not isinstance(category, dict):
            continue
        label = category.get("label")
        description = category.get("description")
        paths = category.get("paths")
        if label != REQUIRED_CATEGORIES[category_id]:
            errors.append(
                f"{category_id} label must be: {REQUIRED_CATEGORIES[category_id]}"
            )
        if not isinstance(description, str) or not description.strip():
            errors.append(f"{category_id} missing description")
        if not isinstance(paths, list) or len(paths) < MIN_PATHS[category_id]:
            errors.append(f"{category_id} requires at least {MIN_PATHS[category_id]} path(s)")
            paths = []
        resolved_paths: list[Path] = []
        for value in paths:
            if not isinstance(value, str) or not value.strip():
                errors.append(f"{category_id} contains an empty path")
                continue
            path = resolve(base, value)
            resolved_paths.append(path)
            if not existing_nonempty(path):
                errors.append(f"{category_id} path does not exist or is empty: {value}")
            normalized_value = value.replace("\\", "/")
            if index_text and value not in index_text and normalized_value not in index_text:
                errors.append(f"delivery index does not link listed path: {value}")
        resolved_by_category[category_id] = resolved_paths
        if index_text and isinstance(label, str) and label.strip() and label not in index_text:
            errors.append(f"delivery index does not mention category label: {label}")

    pdf_paths = resolved_by_category.get("final_pdf", [])
    if pdf_paths and not any(path.is_file() and path.suffix.lower() == ".pdf" for path in pdf_paths):
        errors.append("final_pdf must include a PDF file")

    editable_paths = resolved_by_category.get("editable_report", [])
    editable_suffixes = {path.suffix.lower() for path in editable_paths if path.is_file()}
    if ".md" not in editable_suffixes:
        errors.append("editable_report must include a Markdown source")
    if not editable_suffixes.intersection({".html", ".htm", ".docx", ".odt"}):
        errors.append("editable_report must include an editable layout source such as HTML or DOCX")

    quality_status = data.get("quality_status")
    if not isinstance(quality_status, dict):
        errors.append("quality_status must be an object")
        quality_status = {}
    for flag in sorted(REQUIRED_QUALITY_FLAGS):
        if quality_status.get(flag) is not True:
            errors.append(f"quality status flag must be true: {flag}")

    if errors:
        for error in errors:
            print(f"FAIL\tdelivery-package\t{error}")
        return 1

    print("PASS report delivery gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
