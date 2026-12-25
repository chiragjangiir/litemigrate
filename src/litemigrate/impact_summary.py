"""Migration blast-radius and impact summary aggregation."""

from __future__ import annotations

from dataclasses import dataclass

from litemigrate.models import AuditReport


@dataclass(frozen=True)
class ImpactSummary:
    """High-level counts of schema and data changes caused by a migration."""

    tables_scanned: int
    tables_added: int
    tables_dropped: int
    tables_modified: int
    columns_added: int
    columns_removed: int
    rows_before: int
    rows_after: int
    foreign_key_violations: int

    @property
    def net_row_delta(self) -> int:
        return self.rows_after - self.rows_before

    def format_line(self) -> str:
        delta_sign = "+" if self.net_row_delta > 0 else ""
        return (
            f"{self.tables_scanned} tables scanned · "
            f"+{self.tables_added}/-{self.tables_dropped}/~{self.tables_modified} tables (add/drop/mod) · "
            f"+{self.columns_added}/-{self.columns_removed} cols · "
            f"rows {self.rows_before:,} -> {self.rows_after:,} ({delta_sign}{self.net_row_delta:,})"
        )


def summarize_impact(report: AuditReport) -> ImpactSummary:
    """Aggregate pre- and post-migration snapshots from an AuditReport into an ImpactSummary."""
    before_names = set(report.tables_before)
    after_names = set(report.tables_after)

    tables_added = len(after_names - before_names)
    tables_dropped = len(before_names - after_names)

    columns_added = 0
    columns_removed = 0
    modified_names = set(report.mutated_tables) | set(report.row_loss_tables)

    for tbl in before_names & after_names:
        pre = report.tables_before[tbl]
        post = report.tables_after[tbl]
        pre_cols = set(pre.column_names)
        post_cols = set(post.column_names)
        added_here = len(post_cols - pre_cols)
        removed_here = len(pre_cols - post_cols)
        columns_added += added_here
        columns_removed += removed_here
        if (
            added_here > 0
            or removed_here > 0
            or pre.column_names != post.column_names
            or pre.content_sha256 != post.content_sha256
            or pre.row_count != post.row_count
        ):
            modified_names.add(tbl)

    return ImpactSummary(
        tables_scanned=len(before_names | after_names),
        tables_added=tables_added,
        tables_dropped=tables_dropped,
        tables_modified=len(modified_names),
        columns_added=columns_added,
        columns_removed=columns_removed,
        rows_before=sum(s.row_count for s in report.tables_before.values()),
        rows_after=sum(s.row_count for s in report.tables_after.values()),
        foreign_key_violations=len(report.foreign_key_violations),
    )
