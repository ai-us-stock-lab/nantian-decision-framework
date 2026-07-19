#!/usr/bin/env python3
"""Deterministic quality gate for Nantian final report drafts.

The script intentionally uses heuristic checks. It does not replace human review,
but it catches recurring failures before a Markdown draft is converted to PDF.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Finding:
    severity: str
    category: str
    line: int
    message: str


INTERNAL_PATTERNS = [
    r"路由[:：]",
    r"主模式|辅模式|primary mode|secondary mode",
    r"投资判断为主",
    r"商业/产品判断为辅",
    r"内容只作为未来出口",
    r"question[- ]first|demand[- ]first",
    r"Object-Need-Substitute-Outcome",
    r"\bgate\b",
    r"\bskill\b|\bmodule\b",
    r"本报告不回答买卖、目标价、收益承诺、仓位",
]

OPENING_FAILURE_PATTERNS = [
    r"是否.*进入.*深研",
    r"具备.*深研.*基础",
    r"是否值得.*研究",
    r"本报告不回答",
    r"路由[:：]",
    r"决策问题[:：]",
    r"证据标签",
]

CONTRAST_PATTERNS = [
    r"不是.{0,80}而是",
    r"并非.{0,80}而是",
    r"不是因为.{0,80}而是因为",
    r"与其说.{0,80}不如说",
    r"表面是.{0,80}实际",
    r"看似.{0,80}本质",
    r"not .{0,80} but ",
    r"rather than .{0,80},",
    r"no longer only",
    r"not only .{0,80} but ",
]

BANNED_TERMS = [
    "产品承诺",
    "消费者剩余",
    "公司价值捕获",
    "价值捕获",
    "必须检查的泄漏",
    "关系路由器",
    "信任层",
    "操作系统",
    "飞轮",
    "bridge",
    "revenue bridge",
    "profit bridge",
    "growth bridge",
    "thesis",
    "sub-thesis",
    "cohort",
    "cohort proxy",
    "dashboard",
    "kill condition",
    "falsifier",
    "center law",
    "unit ratio",
    "economics",
    "venue concentration",
    "为什么是现在",
    "Why now",
    "So what",
    "How to win",
]

COMPRESSED_NUMBER_PATTERNS = [
    r"[\u4e00-\u9fff][\u4e00-\u9fffA-Za-z/（）()· ]{0,15}[ \t]*[+-][ \t]*(?:\$|US\$|人民币)?[ \t]*\d+(?:\.\d+)?[ \t]*(?:亿|万|百万|千万)?(?:美元|元|%|个百分点)?",
    r"(?<![A-Za-z0-9-])[A-Za-z][A-Za-z /]{0,15}[ \t]+[+-][ \t]*(?:\$|US\$|人民币)?[ \t]*\d+(?:\.\d+)?[ \t]*(?:bn|mn|m|b|亿|万|百万|千万)?(?:美元|元|%|个百分点)?",
]

BAD_TABLE_HEADERS = [
    "产品承诺",
    "可能创造的消费者剩余",
    "公司价值捕获",
    "必须检查的泄漏",
    "value capture",
    "consumer surplus",
    "bridge",
    "thesis",
    "cohort",
    "economics",
]

DEPRECATED_HEADINGS = [
    "研究对象和范围",
    "Object and Scope",
    "内部决策页",
    "Internal Decision Page",
    "对象、目标和约束",
    "Object, Goal, and Constraints",
]

ABBREVIATIONS_TO_DEFINE = [
    "NII",
    "DCF",
    "EP",
    "WACC",
    "ROIC",
    "NOPLAT",
    "FCFF",
    "FCFE",
    "EBITDA",
    "EPS",
    "FCF",
    "SBC",
    "AUC",
    "AUM",
    "NIM",
    "CAC",
    "LTV",
    "GMV",
    "TPV",
    "PMF",
    "MVP",
    "MVH",
    "TPA",
    "PFOF",
    "IRA",
]

INVESTMENT_ANALYSIS_REQUIREMENTS = [
    (r"十年预测|未来十年|10\s*年预测|10-year forecast", "ten-year forecast"),
    (r"现金流折现|Discounted Cash Flow|\bDCF\b", "cash-flow discount valuation"),
    (r"经济利润|超额回报|Economic Profit|Excess Return", "economic-profit or excess-return valuation"),
    (r"相对估值|同类公司估值|Relative Valuation", "relative valuation"),
    (r"隐含预期|反向估值|Reverse DCF|market-implied", "market-implied expectations"),
    (r"敏感性分析|Sensitivity", "sensitivity analysis"),
    (r"基本情景|乐观情景|悲观情景|Base Case|Upside Case|Downside Case", "base/upside/downside scenarios"),
    (r"模型一致性检查|模型检查表|model checks", "model consistency checks"),
]

ALLOWLIST_ABBREVIATIONS = {
    "AI",
    "API",
    "CEO",
    "CFO",
    "PDF",
    "SEC",
    "US",
    "USD",
    "IPO",
    "IR",
    "GAAP",
    "NYSE",
    "NASDAQ",
}


def line_number(text: str, index: int) -> int:
    return text.count("\n", 0, max(index, 0)) + 1


def add_regex_findings(
    findings: list[Finding],
    text: str,
    patterns: list[str],
    severity: str,
    category: str,
    message_prefix: str,
    flags: int = re.IGNORECASE,
) -> None:
    for pattern in patterns:
        for match in re.finditer(pattern, text, flags):
            findings.append(
                Finding(
                    severity=severity,
                    category=category,
                    line=line_number(text, match.start()),
                    message=f"{message_prefix}: {match.group(0).strip()}",
                )
            )


def has_visual_or_decision_table(text: str) -> bool:
    table_lines = [line for line in text.splitlines() if line.strip().startswith("|")]
    has_table = len(table_lines) >= 6
    has_mermaid = "```mermaid" in text
    has_image = bool(re.search(r"!\[[^\]]*\]\([^)]+\)", text))
    has_named_visual = bool(re.search(r"(业务地图|关系图|证明表|拆解表|趋势表|对比表|监控表)", text))
    return has_mermaid or has_image or (has_table and has_named_visual)


def is_business_plan(text: str) -> bool:
    return bool(re.search(r"(?:内部)?商业计划|Internal Business Plan", text[:3000], re.I))


def is_company_report(text: str) -> bool:
    opening = text[:3000]
    return not is_business_plan(text) and bool(
        re.search(r"公司分析报告|公司研究报告|投资研究报告|股票研究报告|Company Analysis|Equity Research", opening, re.I)
    )


def is_public_company_investment_report(text: str) -> bool:
    return is_company_report(text) and bool(
        re.search(r"投资|股票|证券|目标价|估值|现金流折现|\bDCF\b|Equity Research|Target Price", text, re.I)
    )


def abbreviation_defined_nearby(text: str, token: str, index: int) -> bool:
    before = text[max(0, index - 120) : index]
    after = text[index : min(len(text), index + 120)]
    window = before + after
    if token in ALLOWLIST_ABBREVIATIONS:
        return True
    return (
        f"（{token}" in window
        or f"({token}" in window
        or f"，{token}）" in window
        or f", {token})" in window
        or f"，{token})" in window
        or "：" in after[:20]
        or ":" in after[:20]
    )


def check_abbreviations(findings: list[Finding], text: str) -> None:
    for token in ABBREVIATIONS_TO_DEFINE:
        match = re.search(rf"(?<![A-Za-z]){re.escape(token)}(?![A-Za-z])", text)
        if match and not abbreviation_defined_nearby(text, token, match.start()):
            findings.append(
                Finding(
                    severity="FAIL",
                    category="abbreviation",
                    line=line_number(text, match.start()),
                    message=f"Unexplained first-use abbreviation: {token}",
                )
            )


def check_table_headers(findings: list[Finding], text: str) -> None:
    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        for term in BAD_TABLE_HEADERS:
            if term.lower() in stripped.lower():
                findings.append(
                    Finding(
                        severity="FAIL",
                        category="table-header",
                        line=line_no,
                        message=f"Unreadable or framework table header: {term}",
                    )
                )


def check_deprecated_headings(findings: list[Finding], text: str) -> None:
    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not re.match(r"^(?:#{1,6}\s+|\d+(?:\.\d+)*[.、)]?\s+)", stripped):
            continue
        heading = re.sub(r"^#{1,6}\s+", "", stripped).strip()
        heading = re.sub(r"^\d+(?:\.\d+)*[.、)]?\s+", "", heading).strip()
        for term in DEPRECATED_HEADINGS:
            if heading.lower() == term.lower():
                findings.append(
                    Finding(
                        severity="FAIL",
                        category="report-structure",
                        line=line_no,
                        message=f"Deprecated standalone section: {term}",
                    )
                    )


def is_non_display_url(text: str, index: int) -> bool:
    for match in re.finditer(r"https?://[^\s)>]+", text, re.I):
        if match.start() <= index < match.end():
            return True
    for match in re.finditer(r"\]\(([^)]+)\)", text):
        if match.start(1) <= index < match.end(1):
            return True
    return False


def gold_label_is_reader_safe(text: str, match: re.Match[str]) -> bool:
    before = text[max(0, match.start() - 28) : match.start()]
    after = text[match.end() : min(len(text), match.end() + 28)]
    category_after = re.match(r"\s*(?:付费会员服务|付费会员体系|付费会员|信用卡)", after, re.I)
    category_before = re.search(r"(?:平台)?付费会员(?:服务|体系)?\s*$", before, re.I)
    return bool(category_after or category_before)


def check_branded_product_explanations(findings: list[Finding], text: str) -> None:
    if not is_company_report(text):
        return

    has_product_section = bool(
        re.search(r"产品与业务说明|产品和业务说明|主要产品和业务|产品或业务|产品/业务线|Product and Business Explanation", text, re.I)
    )
    has_product_table = False
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        has_product = bool(re.search(r"产品|业务|Product|Business", line, re.I))
        has_definition = bool(re.search(r"是什么|类别|说明|Category|What it is|Description", line, re.I))
        has_user = bool(re.search(r"用户|谁使用|User|Who", line, re.I))
        has_company_money = bool(re.search(r"赚钱|收入|Company revenue|How the company earns", line, re.I))
        if has_product and has_definition and has_user and has_company_money:
            has_product_table = True
            break

    if not has_product_section or not has_product_table:
        findings.append(
            Finding(
                severity="FAIL",
                category="product-explanation",
                line=1,
                message="Company report lacks a reader-facing product and business explanation table with product/category, user, and company revenue columns.",
            )
        )

    gold_pattern = r"(?<![A-Za-z])(?:Robinhood\s+)?Gold(?![A-Za-z])"
    for gold_match in re.finditer(gold_pattern, text, re.I):
        if is_non_display_url(text, gold_match.start()):
            continue
        if not gold_label_is_reader_safe(text, gold_match):
            findings.append(
                Finding(
                    severity="FAIL",
                    category="product-naming",
                    line=line_number(text, gold_match.start()),
                    message="Ambiguous bare brand name: use Gold 付费会员, Gold 付费会员体系, or Gold 信用卡 instead of Gold alone.",
                )
            )

    membership_match = re.search(
        r"(?<![A-Za-z])(?:Robinhood\s+)?Gold\s*(?:付费会员服务|付费会员体系|付费会员)",
        text,
        re.I,
    )
    if membership_match:
        window = text[max(0, membership_match.start() - 80) : min(len(text), membership_match.start() + 500)]
        if not re.search(r"付费会员|会员服务|订阅服务|paid membership|subscription service", window, re.I):
            findings.append(
                Finding(
                    severity="FAIL",
                    category="product-explanation",
                    line=line_number(text, membership_match.start()),
                    message="Gold paid membership appears without a nearby explanation of the service.",
                )
            )


def check_investment_analysis_package(findings: list[Finding], text: str) -> None:
    if not is_public_company_investment_report(text):
        return

    for pattern, label in INVESTMENT_ANALYSIS_REQUIREMENTS:
        if not re.search(pattern, text, re.I):
            findings.append(
                Finding(
                    severity="FAIL",
                    category="investment-analysis",
                    line=1,
                    message=f"Public-company investment report is missing: {label}",
                )
            )


def check_chapter_evidence(findings: list[Finding], text: str) -> None:
    if not is_company_report(text):
        return

    headings = list(re.finditer(r"(?m)^##\s+(.+?)\s*$", text))
    for index, match in enumerate(headings):
        title = match.group(1).strip()
        if re.search(r"目录|附录|参考资料|参考文献|免责声明|来源清单|数据缺口|假设清单|Appendix|References|Disclaimer", title, re.I):
            continue
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        body = text[match.end() : end]
        table_lines = [line for line in body.splitlines() if line.strip().startswith("|")]
        has_visual = (
            len(table_lines) >= 2
            or "```mermaid" in body
            or bool(re.search(r"!\[[^\]]*\]\([^)]+\)", body))
            or bool(re.search(r"(?:图|表|模型)\s*[0-9一二三四五六七八九十]*[:：]", body))
        )
        has_source = bool(re.search(r"来源[:：]|数据来源[:：]|资料来源[:：]|Source[:：]", body, re.I))
        missing = []
        if not has_visual:
            missing.append("data table/chart/model/relationship diagram")
        if not has_source:
            missing.append("visible source")
        if missing:
            findings.append(
                Finding(
                    severity="FAIL",
                    category="chapter-evidence",
                    line=line_number(text, match.start()),
                    message=f"Chapter '{title}' is missing: " + ", ".join(missing),
                )
            )


def check_required_structure(findings: list[Finding], text: str) -> None:
    opening = text[:3000]
    business_plan = is_business_plan(text)
    add_regex_findings(
        findings,
        opening,
        OPENING_FAILURE_PATTERNS,
        "FAIL",
        "first-page",
        "Opening page still reads like internal process or research admission",
    )

    if not re.search(r"(做什么|是什么公司|公司简介|项目介绍|项目是什么|项目概况|解决.{0,20}问题|目标用户|第一客户|Company Snapshot|Project Introduction|产品|服务|客户|收入|怎么赚钱)", opening, re.I):
        findings.append(
            Finding(
                severity="FAIL",
                category="first-page",
                line=1,
                message="Opening page does not clearly explain what the company/project does.",
            )
        )

    if not business_plan and not re.search(r"(结论|核心判断|main conclusion|judgment)", opening, re.I):
        findings.append(
            Finding(
                severity="FAIL",
                category="first-page",
                line=1,
                message="Opening page does not state the main conclusion early.",
            )
        )

    if not re.search(r"(证据|证明|数据|披露|来源|财报|文件|filing|source)", text, re.I):
        findings.append(
            Finding(
                severity="FAIL",
                category="evidence",
                line=1,
                message="Report lacks visible source/evidence language.",
            )
        )

    proof_terms = (
        [
            r"需求证据|用户证据|市场证据",
            r"已验证|部分验证|尚未验证|未验证|证据结果|证明状态",
            r"停止条件|推翻条件|反证条件|证伪条件",
        ]
        if business_plan
        else [
            r"核心判断",
            r"证据结果|证明状态|部分支持|不支持|推翻条件|反证条件|证伪条件",
            r"仍不能证明什么|不能证明|无法证明",
        ]
    )
    missing = [pattern for pattern in proof_terms if not re.search(pattern, text)]
    if missing:
        findings.append(
            Finding(
                severity="FAIL",
                category="proof-chain",
                line=1,
                message="Proof chain is incomplete: missing " + ", ".join(missing),
            )
        )

    if not has_visual_or_decision_table(text):
        findings.append(
            Finding(
                severity="FAIL",
                category="visual",
                line=1,
                message="No clear chart, relationship diagram, or named decision/proof table found.",
            )
        )

    if re.search(r"(限制|缺口|不足|无法|不回答|不用于)", opening[:1200]) and not re.search(
        r"(结论|核心判断)", opening[:1200]
    ):
        findings.append(
            Finding(
                severity="FAIL",
                category="narrative-order",
                line=1,
                message="Limitations or exclusions appear before the main conclusion.",
            )
        )


def lint(path: Path) -> list[Finding]:
    text = path.read_text(encoding="utf-8-sig")
    findings: list[Finding] = []

    add_regex_findings(
        findings,
        text,
        INTERNAL_PATTERNS,
        "FAIL",
        "internal-language",
        "Internal workflow language leaked into final report",
    )
    add_regex_findings(
        findings,
        text,
        CONTRAST_PATTERNS,
        "FAIL",
        "contrast-slogan",
        "Forbidden contrast-slogan pattern",
    )
    add_regex_findings(
        findings,
        text,
        COMPRESSED_NUMBER_PATTERNS,
        "FAIL",
        "compressed-number",
        "Compressed sign-and-number fragment; write metric, direction, amount, unit, and comparison basis",
    )

    for term in BANNED_TERMS:
        pattern = re.escape(term)
        for match in re.finditer(pattern, text, re.IGNORECASE):
            findings.append(
                Finding(
                    severity="FAIL",
                    category="jargon",
                    line=line_number(text, match.start()),
                    message=f"Banned or reader-hostile term: {term}",
                )
            )

    check_table_headers(findings, text)
    check_deprecated_headings(findings, text)
    check_branded_product_explanations(findings, text)
    check_investment_analysis_package(findings, text)
    check_chapter_evidence(findings, text)
    check_abbreviations(findings, text)
    check_required_structure(findings, text)

    return findings


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print("Usage: python -X utf8 report_quality_gate.py <report.md|report.txt>")
        return 2

    path = Path(argv[1])
    if not path.exists():
        print(f"FAIL file not found: {path}")
        return 2

    findings = lint(path)
    if not findings:
        print("PASS report quality gate")
        return 0

    for finding in findings:
        print(f"{finding.severity}\t{finding.category}\tline {finding.line}\t{finding.message}")

    return 1 if any(item.severity == "FAIL" for item in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
