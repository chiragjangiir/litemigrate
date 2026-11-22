# Zero-Lock SQLite Production Operations

## 1. Safe Schema Upgrades
Avoid full table rebuilding by utilizing online native mutations where possible:
- `ALTER TABLE ... ADD COLUMN` (O(1) operation).
- `ALTER TABLE ... RENAME COLUMN` (SQLite 3.25.0+).
- `CREATE INDEX CONCURRENTLY` equivalents using background workers.
