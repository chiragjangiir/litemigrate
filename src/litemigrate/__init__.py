"""LiteMigrate — Safer SQLite migrations through shadow verification."""

from __future__ import annotations

__version__ = "0.1.0a1"

from litemigrate.engine import LiteMigrateEngine
from litemigrate.exceptions import (
    ConcurrencyConflictError,
    LiteMigrateError,
    LockTimeoutError,
    MigrationExecutionError,
    SecurityError,
    UnsupportedMigrationTypeError,
    UnsupportedTableStructureError,
    ValidationFailureError,
)
from litemigrate.impact_summary import ImpactSummary, summarize_impact
from litemigrate.models import (
    AuditReport,
    CloneStrategy,
    DatabaseInspectionReport,
    SchemaObjectSnapshot,
    ShadowCloneResult,
    TableSnapshot,
    ValidationVerdict,
)
from litemigrate.policy import MigrationPolicy
from litemigrate.reporters import render_audit_markdown
from litemigrate.schema_diff import format_schema_diff
from litemigrate.verdict_guidance import VerdictGuidance, get_verdict_guidance

__all__ = [
    "AuditReport",
    "CloneStrategy",
    "ConcurrencyConflictError",
    "DatabaseInspectionReport",
    "ImpactSummary",
    "LiteMigrateEngine",
    "LiteMigrateError",
    "LockTimeoutError",
    "MigrationExecutionError",
    "MigrationPolicy",
    "SchemaObjectSnapshot",
    "SecurityError",
    "ShadowCloneResult",
    "TableSnapshot",
    "UnsupportedMigrationTypeError",
    "UnsupportedTableStructureError",
    "ValidationFailureError",
    "ValidationVerdict",
    "VerdictGuidance",
    "__version__",
    "format_schema_diff",
    "get_verdict_guidance",
    "render_audit_markdown",
    "summarize_impact",
]
