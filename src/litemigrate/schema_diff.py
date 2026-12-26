"""Human-readable visual diff renderer for pre- and post-migration table snapshots."""

from __future__ import annotations

import difflib
from collections.abc import Mapping

from litemigrate.models import TableSnapshot


def format_schema_diff(
    tables_before: Mapping[str, TableSnapshot],
    tables_after: Mapping[str, TableSnapshot],
) -> str:
    """Render a compact, readable diff across baseline and post-migration TableSnapshots."""
    before_names = set(tables_before)
    after_names = set(tables_after)
    all_names = sorted(before_names | after_names)

    blocks: list[str] = []
    for name in all_names:
        pre = tables_before.get(name)
        post = tables_after.get(name)
        if pre is None and post is not None:
            cols = ", ".join(post.column_names) or "<no columns>"
            blocks.append(f"+ table {name} ({cols}) [rows: {post.row_count}]")
        elif post is None and pre is not None:
            cols = ", ".join(pre.column_names) or "<no columns>"
            blocks.append(f"- table {name} ({cols}) [rows: {pre.row_count}]")
        elif pre is not None and post is not None and pre.column_names != post.column_names:
            diff_lines = list(
                difflib.unified_diff(
                    list(pre.column_names),
                    list(post.column_names),
                    fromfile=f"a/{name}",
                    tofile=f"b/{name}",
                    lineterm="",
                    n=1,
                )
            )
            blocks.append("\n".join(diff_lines))

    return "\n".join(blocks) if blocks else "No structural table or column changes."
