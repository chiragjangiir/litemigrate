from litemigrate.column_expression_generator import ColumnExpressionGenerator


def test_generated_column():
    ddl = ColumnExpressionGenerator.generate_generated_column_ddl("full_name", "TEXT", "first_name || ' ' || last_name", stored=False)
    assert ddl == '"full_name" TEXT GENERATED ALWAYS AS (first_name || \' \' || last_name) VIRTUAL'
