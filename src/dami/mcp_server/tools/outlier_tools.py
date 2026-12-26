"""Outlier detection tools."""

from mcp.types import ToolAnnotations

from dami.core import algorithms
from dami.core.data import load_table, numeric_columns, save_result

# These tools write a result file in the workspace, but never change or delete existing data.
WRITES_RESULT = ToolAnnotations(read_only_hint=False, destructive_hint=False, idempotent_hint=True, open_world_hint=False)

# LOF compares every row with its neighbours, so it gets slow on big tables: above this size it runs on a sample.
LOF_MAX_ROWS = 20000


def _run(table: str, method: str, contamination: float, max_rows: int | None = None) -> dict:
    if not 0 < contamination <= 0.5:
        return {"error": "contamination must be greater than 0 and at most 0.5 (for example 0.01 = 1% of the rows)."}
    df = load_table(table)
    columns = numeric_columns(df)
    sampled = False
    if max_rows is not None and len(df) > max_rows:
        df = df.sample(n=max_rows, random_state=42).sort_index()
        sampled = True
    mask = algorithms.detect_outliers(df[columns].to_numpy(), method=method, contamination=contamination)
    result_id = save_result(
        df.assign(is_outlier=mask), table, f"outliers-{method}", {"contamination": contamination, "rows": len(df)}
    )
    return {
        "result_id": result_id,
        "method": method,
        "rows_analysed": len(df),
        "sampled": sampled,
        "n_outliers": int(mask.sum()),
        "columns": columns,
        "example_outliers": df[mask][columns].round(3).head(10).to_dict(orient="records"),
    }


def register(mcp) -> None:
    @mcp.tool(annotations=WRITES_RESULT)
    def detect_outliers_isolation_forest(table: str, contamination: float = 0.01) -> dict:
        """Find unusual rows (outliers) of a table with the Isolation Forest algorithm.

        Isolation Forest isolates rows that are far from all the others. It is fast, also on very
        large tables, so use it first when the user asks for unusual, strange or suspicious rows.
        All numeric columns are standardized first. The tool always flags about
        contamination x rows rows, so choose a small contamination if you expect few outliers.

        Args:
            table: Name of the table (for example "sensors").
            contamination: Share of rows to flag as outliers, between 0 and 0.5 (default 0.01 = 1%).

        Returns:
            A result_id (use it with plot_outliers), the number of outliers and the first 10 examples.
        """
        try:
            return _run(table, "isolation_forest", contamination)
        except Exception as e:
            return {"error": f"Isolation Forest failed: {e}"}

    @mcp.tool(annotations=WRITES_RESULT)
    def detect_outliers_lof(table: str, contamination: float = 0.01) -> dict:
        """Find rows that are unusual compared with their neighbours, with Local Outlier Factor (LOF).

        LOF compares the density around each row with the density around its 20 nearest neighbours.
        It finds rows that are isolated locally, for example between two dense groups, which
        Isolation Forest may miss. It is slower: tables with more than 20,000 rows are reduced to a
        random sample of 20,000 rows, and the result says so (sampled = true). All numeric columns
        are standardized first. The tool always flags about contamination x rows rows.

        Args:
            table: Name of the table (for example "customers").
            contamination: Share of rows to flag as outliers, between 0 and 0.5 (default 0.01 = 1%).

        Returns:
            A result_id (use it with plot_outliers), the number of rows analysed, whether a sample was
            used, the number of outliers and the first 10 examples.
        """
        try:
            return _run(table, "lof", contamination, max_rows=LOF_MAX_ROWS)
        except Exception as e:
            return {"error": f"LOF failed: {e}"}