"""
Report rendering utilities for human-readable and CI/CD step summary outputs.
"""

from __future__ import annotations

from html import escape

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


def render_audit_html(report: AuditReport) -> str:
    """Render a standalone, HTML-escaped audit report for compliance and PR artifacts."""
    impact = summarize_impact(report)
    verdict_text = escape(report.verdict.value.upper())
    passed = report.verdict == ValidationVerdict.PASSED
    badge_bg = "#ecfdf3" if passed else "#fef2f2"
    badge_fg = "#065f46" if passed else "#991b1b"
    integrity_label = "PASSED" if report.integrity_check_passed else "FAILED"
    delta_sign = "+" if impact.net_row_delta > 0 else ""
    diff_html = escape(format_schema_diff(report.tables_before, report.tables_after))

    guidance_html = ""
    if not passed:
        guidance = get_verdict_guidance(report.verdict)
        steps_li = "".join(f"<li>{escape(step)}</li>" for step in guidance.remediation)
        guidance_html = (
            "<section><h2>Remediation Guidance</h2>"
            f"<p>{escape(guidance.summary)}</p>"
            f"<ul>{steps_li}</ul></section>"
        )

    findings_html = ""
    if report.details:
        items = "".join(f"<li>{escape(d)}</li>" for d in report.details)
        findings_html = f"<section><h2>Audit Findings</h2><ul>{items}</ul></section>"

    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        "<title>LiteMigrate Audit Report</title>\n"
        "<style>"
        "body{font-family:system-ui,-apple-system,sans-serif;max-width:860px;margin:2rem auto;padding:0 1rem;color:#111827;line-height:1.5}"
        "table{border-collapse:collapse;width:100%;margin:1rem 0}"
        "th,td{border:1px solid #e5e7eb;padding:.5rem .75rem;text-align:left}"
        "th{background:#f9fafb}"
        "pre{background:#0f172a;color:#e2e8f0;padding:1rem;border-radius:8px;overflow-x:auto}"
        f".badge{{display:inline-block;padding:.2rem .6rem;border-radius:999px;font-weight:600;background:{badge_bg};color:{badge_fg}}}"
        "</style>\n</head>\n<body>\n"
        "<h1>LiteMigrate Shadow Validation Audit Report</h1>\n"
        f'<p><strong>Verdict:</strong> <span class="badge">{verdict_text}</span></p>\n'
        f"<p><strong>Source Database:</strong> <code>{escape(str(report.original_db_path))}</code></p>\n"
        "<table><thead><tr><th>Metric</th><th>Value</th></tr></thead><tbody>"
        f"<tr><td>Total Elapsed</td><td>{report.total_elapsed_ms:.2f} ms</td></tr>"
        f"<tr><td>Database Integrity</td><td>{integrity_label}</td></tr>"
        f"<tr><td>Foreign Key Violations</td><td>{impact.foreign_key_violations}</td></tr>"
        f"<tr><td>Tables Scanned</td><td>{impact.tables_scanned}</td></tr>"
        f"<tr><td>Tables (+/-/~)</td><td>+{impact.tables_added} / -{impact.tables_dropped} / ~{impact.tables_modified}</td></tr>"
        f"<tr><td>Columns (+/-)</td><td>+{impact.columns_added} / -{impact.columns_removed}</td></tr>"
        f"<tr><td>Rows</td><td>{impact.rows_before:,} &rarr; {impact.rows_after:,} ({delta_sign}{impact.net_row_delta:,})</td></tr>"
        "</tbody></table>\n"
        f"{findings_html}\n"
        "<section><h2>Schema Diff</h2>"
        f"<pre><code>{diff_html}</code></pre></section>\n"
        f"{guidance_html}\n"
        "</body>\n</html>\n"
    )
