"""
Report rendering utilities for human-readable and CI/CD step summary outputs.
"""

from __future__ import annotations

from litemigrate.impact_summary import summarize_impact
from litemigrate.models import AuditReport, ValidationVerdict
from litemigrate.schema_diff import format_schema_diff
from litemigrate.verdict_guidance import get_verdict_guidance


def render_markdown_summary(
    verdict: str,
    duration_ms: float,
    fk_violations: int,
    integrity_ok: bool,
    tables_scanned: int,
) -> str:
    """Render a GitHub Flavored Markdown summary suitable for GITHUB_STEP_SUMMARY."""
    status_icon = "✅" if verdict.lower() == "passed" else "❌"
    integrity_icon = "PASSED" if integrity_ok else "FAILED"

    lines = [
        f"### {status_icon} LiteMigrate Shadow Validation Summary",
        "",
        "| Metric | Value |",
        "|:-------|:------|",
        f"| **Verdict** | `{verdict.upper()}` |",
        f"| **Total Elapsed** | {duration_ms:.2f} ms |",
        f"| **Foreign Key Violations** | {fk_violations} |",
        f"| **Database Integrity** | `{integrity_icon}` |",
        f"| **Tables Scanned** | {tables_scanned} |",
        "",
    ]
    return "\n".join(lines)


def render_audit_markdown(report: AuditReport) -> str:
    """Render a full GitHub Flavored Markdown audit report including impact, schema diff, and guidance."""
    impact = summarize_impact(report)
    summary = render_markdown_summary(
        verdict=report.verdict.value,
        duration_ms=report.total_elapsed_ms,
        fk_violations=impact.foreign_key_violations,
        integrity_ok=report.integrity_check_passed,
        tables_scanned=impact.tables_scanned,
    )
    delta_sign = "+" if impact.net_row_delta > 0 else ""
    sections = [
        summary.rstrip(),
        "",
        "#### Impact Breakdown",
        f"- **Tables:** +{impact.tables_added} added / -{impact.tables_dropped} removed / ~{impact.tables_modified} modified",
        f"- **Columns:** +{impact.columns_added} added / -{impact.columns_removed} removed",
        f"- **Rows:** {impact.rows_before:,} -> {impact.rows_after:,} ({delta_sign}{impact.net_row_delta:,})",
        "",
        "#### Schema Diff",
        "```diff",
        format_schema_diff(report.tables_before, report.tables_after),
        "```",
    ]
    if report.verdict != ValidationVerdict.PASSED:
        guidance = get_verdict_guidance(report.verdict)
        sections.extend(
            [
                "",
                "#### Remediation Guidance",
                f"{guidance.summary}",
                *(f"- {step}" for step in guidance.remediation),
            ]
        )
    sections.append("")
    return "\n".join(sections)
