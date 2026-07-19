#!/usr/bin/env python3
"""Validate staged growth assumptions for a public-company forecast."""

from __future__ import annotations

import csv
import sys
from pathlib import Path


REQUIRED_COLUMNS = {
    "scenario", "growth_regime", "phase", "start_year", "end_year",
    "starting_growth", "ending_growth", "operating_margin_end",
    "reinvestment_rate", "sustainable_return", "method",
    "source_or_reason", "revision_trigger",
}
REQUIRED_SCENARIOS = {"base", "upside", "downside"}
PHASES = ("near-term", "transition", "convergence", "terminal")
VALID_REGIMES = {"high-growth", "cyclical", "turnaround", "mature", "mixed"}
TERMINAL_DRIVER_WORDS = {
    "demand", "volume", "price", "mix", "share", "inflation",
    "replacement", "market", "gdp", "需求", "销量", "价格", "产品组合",
    "份额", "通胀", "替换", "更换", "市场",
}


def parse_float(row: dict[str, str], field: str, label: str, errors: list[str]) -> float | None:
    value = row.get(field, "").strip()
    try:
        parsed = float(value)
    except ValueError:
        errors.append(f"{label}: {field} must be a decimal number")
        return None
    if not -1.0 < parsed < 3.0:
        errors.append(f"{label}: {field} is outside the allowed decimal range (-1, 3)")
    return parsed


def parse_year(row: dict[str, str], field: str, label: str, errors: list[str]) -> int | None:
    value = row.get(field, "").strip()
    try:
        return int(value)
    except ValueError:
        errors.append(f"{label}: {field} must be an integer year")
        return None


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print("Usage: python -X utf8 forecast_growth_gate.py <forecast_growth_stages.csv>")
        return 2

    path = Path(argv[1]).resolve()
    if not path.exists():
        print(f"FAIL file not found: {path}")
        return 2

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        rows = list(reader)

    errors: list[str] = []
    missing_columns = sorted(REQUIRED_COLUMNS - headers)
    if missing_columns:
        errors.append("missing columns: " + ", ".join(missing_columns))
    if not rows:
        errors.append("no growth-stage rows")

    by_scenario: dict[str, list[dict[str, str]]] = {}
    for number, row in enumerate(rows, start=2):
        scenario = row.get("scenario", "").strip().lower()
        phase = row.get("phase", "").strip().lower()
        label = f"row {number} ({scenario or 'missing scenario'}/{phase or 'missing phase'})"
        if scenario not in REQUIRED_SCENARIOS:
            errors.append(f"{label}: scenario must be base, upside, or downside")
        if phase not in PHASES:
            errors.append(f"{label}: invalid phase")
        if row.get("growth_regime", "").strip().lower() not in VALID_REGIMES:
            errors.append(f"{label}: invalid growth_regime")
        for field in ("method", "source_or_reason", "revision_trigger"):
            if not row.get(field, "").strip():
                errors.append(f"{label}: {field} is required")
        by_scenario.setdefault(scenario, []).append(row)

    missing_scenarios = sorted(REQUIRED_SCENARIOS - set(by_scenario))
    if missing_scenarios:
        errors.append("missing scenarios: " + ", ".join(missing_scenarios))

    for scenario in sorted(REQUIRED_SCENARIOS & set(by_scenario)):
        scenario_rows = by_scenario[scenario]
        phase_map = {row.get("phase", "").strip().lower(): row for row in scenario_rows}
        if len(phase_map) != len(scenario_rows):
            errors.append(f"{scenario}: duplicate phase rows")
        missing_phases = [phase for phase in PHASES if phase not in phase_map]
        if missing_phases:
            errors.append(f"{scenario}: missing phases: {', '.join(missing_phases)}")
            continue

        parsed: dict[str, dict[str, float | int | str]] = {}
        for phase in PHASES:
            row = phase_map[phase]
            label = f"{scenario}/{phase}"
            start = parse_year(row, "start_year", label, errors)
            end = parse_year(row, "end_year", label, errors)
            start_growth = parse_float(row, "starting_growth", label, errors)
            end_growth = parse_float(row, "ending_growth", label, errors)
            margin = parse_float(row, "operating_margin_end", label, errors)
            reinvestment = parse_float(row, "reinvestment_rate", label, errors)
            sustainable_return = parse_float(row, "sustainable_return", label, errors)
            if None in (start, end, start_growth, end_growth, margin, reinvestment, sustainable_return):
                continue
            parsed[phase] = {
                "start": start,
                "end": end,
                "start_growth": start_growth,
                "end_growth": end_growth,
                "reinvestment": reinvestment,
                "sustainable_return": sustainable_return,
                "regime": row.get("growth_regime", "").strip().lower(),
                "reason": row.get("source_or_reason", "").strip().lower(),
            }

        if len(parsed) != len(PHASES):
            continue

        for phase in PHASES:
            if parsed[phase]["end"] < parsed[phase]["start"]:
                errors.append(f"{scenario}/{phase}: end_year precedes start_year")

        for earlier, later in zip(PHASES, PHASES[1:]):
            if parsed[later]["start"] != parsed[earlier]["end"] + 1:
                errors.append(f"{scenario}: {earlier} and {later} years are not contiguous")
            growth_gap = abs(parsed[later]["start_growth"] - parsed[earlier]["end_growth"])
            if growth_gap > 0.05:
                errors.append(
                    f"{scenario}: growth step exceeds 5 percentage points between {earlier} and {later}"
                )

        near_years = parsed["near-term"]["end"] - parsed["near-term"]["start"] + 1
        transition_years = parsed["transition"]["end"] - parsed["transition"]["start"] + 1
        convergence_years = parsed["convergence"]["end"] - parsed["convergence"]["start"] + 1
        if not 2 <= near_years <= 3:
            errors.append(f"{scenario}: near-term phase must cover 2-3 years")
        if transition_years < 3:
            errors.append(f"{scenario}: transition phase must cover at least 3 years")
        if convergence_years < 2:
            errors.append(f"{scenario}: convergence phase must cover at least 2 years")
        if near_years + transition_years + convergence_years < 10:
            errors.append(f"{scenario}: explicit forecast must cover at least 10 years")

        regime = parsed["near-term"]["regime"]
        if any(parsed[phase]["regime"] != regime for phase in PHASES):
            errors.append(f"{scenario}: growth_regime must be consistent across phases")
        if regime == "high-growth":
            if parsed["near-term"]["start_growth"] - parsed["terminal"]["end_growth"] < 0.10:
                errors.append(f"{scenario}: high-growth regime lacks a material near-term-to-terminal fade")
            for phase in ("near-term", "transition", "convergence"):
                if parsed[phase]["end_growth"] > parsed[phase]["start_growth"] + 0.001:
                    errors.append(f"{scenario}/{phase}: high-growth fade rises without a cyclical regime")

        terminal = parsed["terminal"]
        if abs(terminal["start_growth"] - terminal["end_growth"]) > 0.001:
            errors.append(f"{scenario}/terminal: starting and ending growth must match")
        if abs(parsed["convergence"]["end_growth"] - terminal["start_growth"]) > 0.03:
            errors.append(f"{scenario}: forecast has not converged within 3 percentage points of terminal growth")
        sustainable_growth = terminal["reinvestment"] * terminal["sustainable_return"]
        if abs(sustainable_growth - terminal["end_growth"]) > 0.01:
            errors.append(f"{scenario}/terminal: growth conflicts with reinvestment_rate x sustainable_return")
        if not any(word in terminal["reason"] for word in TERMINAL_DRIVER_WORDS):
            errors.append(f"{scenario}/terminal: reason lacks a long-run demand, price, share, or inflation driver")

    if all(scenario in by_scenario for scenario in REQUIRED_SCENARIOS):
        signatures = []
        for scenario in sorted(REQUIRED_SCENARIOS):
            phase_map = {row.get("phase", "").strip().lower(): row for row in by_scenario[scenario]}
            if all(phase in phase_map for phase in PHASES):
                signatures.append((
                    phase_map["near-term"].get("starting_growth", ""),
                    phase_map["transition"].get("ending_growth", ""),
                    phase_map["terminal"].get("ending_growth", ""),
                ))
        if len(signatures) == 3 and len(set(signatures)) == 1:
            errors.append("scenarios do not vary peak growth, fade, or terminal growth")

    if errors:
        for error in errors:
            print(f"FAIL\tforecast-growth\t{error}")
        return 1

    print("PASS forecast growth gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
