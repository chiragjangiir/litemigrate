"""Actionable explanations and remediation guidance for ValidationVerdict outcomes."""

from __future__ import annotations

from dataclasses import dataclass

from litemigrate.models import ValidationVerdict


@dataclass(frozen=True)
class VerdictGuidance:
    """Structured explanation and remediation steps for a validation verdict."""

    verdict: ValidationVerdict
    summary: str
    remediation: tuple[str, ...]


_GUIDANCE_BY_VERDICT: dict[ValidationVerdict, VerdictGuidance] = {
    ValidationVerdict.PASSED: VerdictGuidance(
        verdict=ValidationVerdict.PASSED,
        summary="Shadow execution passed all data, schema, foreign-key, and integrity invariants.",
        remediation=("Safe to promote using `litemigrate apply --confirm`.",),
    ),
    ValidationVerdict.BLOCKED_UNEXPECTED_ROW_LOSS: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_UNEXPECTED_ROW_LOSS,
        summary="One or more tables lost rows during the migration without policy authorization.",
        remediation=(
            "Verify WHERE clauses on DELETE/UPDATE or table-rebuild INSERT INTO ... SELECT statements.",
            "If row reductions are intentional, authorize the table in `policy.json` (`allowed_row_loss_tables`).",
        ),
    ),
    ValidationVerdict.BLOCKED_UNEXPECTED_DATA_MUTATION: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_UNEXPECTED_DATA_MUTATION,
        summary="Existing row or column fingerprints changed outside policy-declared mutations.",
        remediation=(
            "Inspect `mutated_tables` in the audit report to confirm whether data rewriting was expected.",
            "Declare expected backfill tables under `allowed_data_mutation_tables` in `policy.json`.",
        ),
    ),
    ValidationVerdict.BLOCKED_UNEXPECTED_TABLE_DROP: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_UNEXPECTED_TABLE_DROP,
        summary="A table present in the baseline database no longer exists after migration.",
        remediation=(
            "If this is a 12-step SQLite table rebuild, ensure the replacement table is renamed back to the original name.",
            "If intentionally removing a table, list it in `allowed_dropped_tables` in `policy.json`.",
        ),
    ),
    ValidationVerdict.BLOCKED_UNEXPECTED_SCHEMA_OBJECT_DROP: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_UNEXPECTED_SCHEMA_OBJECT_DROP,
        summary="One or more indexes, triggers, or views disappeared after migration.",
        remediation=(
            "Recreate dependent indexes, triggers, and views after rebuilding tables in SQLite.",
            "Otherwise explicitly allow the removal in `policy.json` (`allowed_dropped_schema_objects`).",
        ),
    ),
    ValidationVerdict.BLOCKED_FOREIGN_KEY_VIOLATION: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_FOREIGN_KEY_VIOLATION,
        summary="PRAGMA foreign_key_check detected orphaned child rows after applying the migration.",
        remediation=(
            "Ensure parent rows exist before inserting/migrating children, or backfill missing parent keys.",
            "Fix broken references before re-running shadow validation; FK violations cannot be bypassed silently.",
        ),
    ),
    ValidationVerdict.BLOCKED_INTEGRITY_FAILURE: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_INTEGRITY_FAILURE,
        summary="PRAGMA integrity_check failed on the migrated shadow database.",
        remediation=(
            "Inspect source database health first with `litemigrate inspect --db <path>`.",
            "Check disk health and avoid invalid page/corrupt binary operations before retrying.",
        ),
    ),
    ValidationVerdict.BLOCKED_MIGRATION_EXCEPTION: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_MIGRATION_EXCEPTION,
        summary="SQLite raised an execution error while running the migration script on the shadow copy.",
        remediation=(
            "Review the failing SQL statement and syntax error details in the audit findings.",
            "Verify column/table names match the source schema via `litemigrate inspect`.",
        ),
    ),
    ValidationVerdict.BLOCKED_CONCURRENT_LOCK: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_CONCURRENT_LOCK,
        summary="Another LiteMigrate process or SQLite writer holds an incompatible lock.",
        remediation=(
            "Wait for conflicting writers or concurrent `litemigrate` runs to finish.",
            "Retry once exclusive database lock acquisition succeeds.",
        ),
    ),
    ValidationVerdict.BLOCKED_SOURCE_MODIFIED_CONCURRENTLY: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_SOURCE_MODIFIED_CONCURRENTLY,
        summary="Source database digest changed while shadow validation was running; promotion aborted safely.",
        remediation=(
            "Re-run `litemigrate apply` during a quiet write window or pause background writers briefly.",
        ),
    ),
    ValidationVerdict.BLOCKED_UNSUPPORTED_MIGRATION_TYPE: VerdictGuidance(
        verdict=ValidationVerdict.BLOCKED_UNSUPPORTED_MIGRATION_TYPE,
        summary="Provided migration input is unsupported (arbitrary Python callables are rejected for transaction safety).",
        remediation=(
            "Provide a SQL script string or `.sql` file executed inside LiteMigrate's atomic transaction boundary.",
        ),
    ),
}


def get_verdict_guidance(verdict: ValidationVerdict) -> VerdictGuidance:
    """Return structured explanation and remediation advice for any ValidationVerdict."""
    return _GUIDANCE_BY_VERDICT[verdict]
