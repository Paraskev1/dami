"""Outlier detection tools."""

import numpy as np
import pandas as pd
from mcp.types import ToolAnnotations
from sklearn.ensemble import IsolationForest

from dami.core.data import load_table, numeric_columns, save_result

READ_ONLY_ANNOTATIONS = ToolAnnotations(
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
)

WRITES_RESULT = ToolAnnotations(
    read_only_hint=False,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
)


def _prepare_numeric(df: pd.DataFrame, max_rows: int = 50000) -> tuple[pd.DataFrame, list[str], bool]:
    cols = numeric_columns(df)
    if not cols:
        raise ValueError("No numeric columns found in table.")
    sub = df[cols].dropna()
    sampled = False
    if len(sub) > max_rows:
        sub = sub.sample(n=max_rows, random_state=42)
        sampled = True
    return sub, cols, sampled


def register(mcp) -> None:
    @mcp.tool(annotations=READ_ONLY_ANNOTATIONS)
    def detect_outliers_iqr(
        table: str,
        multiplier: float = 1.5,
        max_rows: int = 50000,
    ) -> dict:
        """Detect univariate outliers per numeric column using the IQR fence rule.

        Best for checking skewed metrics or thresholds (e.g. transaction amounts).
        Does not modify the source table.

        Args:
            table: Name of the table to inspect.
            multiplier: IQR multiplier (1.5 for standard outliers, 3.0 for extreme).
            max_rows: Maximum rows sampled on very large tables for fast execution.

        Returns:
            Summary counts and bounds per numeric column, plus total affected rows.
        """
        try:
            df = load_table(table)
            sub, cols, sampled = _prepare_numeric(df, max_rows=max_rows)
            if sub.empty:
                return {"error": f"No non-null numeric rows in '{table}'."}

            mask = pd.Series(False, index=sub.index)
            per_column: dict[str, dict] = {}
            for col in cols:
                q1 = float(sub[col].quantile(0.25))
                q3 = float(sub[col].quantile(0.75))
                iqr = q3 - q1
                low = q1 - multiplier * iqr
                high = q3 + multiplier * iqr
                col_mask = (sub[col] < low) | (sub[col] > high)
                mask |= col_mask
                per_column[col] = {
                    "outliers": int(col_mask.sum()),
                    "lower_bound": round(low, 4),
                    "upper_bound": round(high, 4),
                }

            return {
                "table": table,
                "method": "iqr",
                "multiplier": multiplier,
                "rows_evaluated": int(len(sub)),
                "sampled": sampled,
                "total_outlier_rows": int(mask.sum()),
                "outlier_share": round(float(mask.mean()), 4),
                "per_column": per_column,
            }
        except Exception as e:
            return {"error": f"IQR outlier detection failed: {e}"}

    @mcp.tool(annotations=WRITES_RESULT)
    def detect_outliers_isolation_forest(
        table: str,
        contamination: float = 0.02,
        max_rows: int = 50000,
        random_state: int = 42,
    ) -> dict:
        """Detect multivariate anomalies across numeric columns using Isolation Forest.

        Best for joint sensor/process regimes (e.g. hydraulic press readings) and saves
        an anomaly flag column as a workspace result.

        Args:
            table: Name of the table to analyze.
            contamination: Expected proportion of anomalies in (0, 0.5).
            max_rows: Maximum rows sampled on large tables for latency control.
            random_state: Random seed for reproducible results.

        Returns:
            result_id, anomaly counts, and sample anomalous rows.
        """
        try:
            if not (0.0 < contamination < 0.5):
                return {"error": "contamination must be strictly between 0 and 0.5."}

            df = load_table(table)
            sub, cols, sampled = _prepare_numeric(df, max_rows=max_rows)
            if len(sub) < 10:
                return {"error": f"Not enough rows in '{table}' for Isolation Forest."}

            model = IsolationForest(
                contamination=contamination,
                random_state=random_state,
                n_jobs=-1,
            )
            preds = model.fit_predict(sub.to_numpy())  # -1 = outlier, 1 = inlier
            scores = -model.score_samples(sub.to_numpy())  # higher = more anomalous

            result_df = df.loc[sub.index].copy()
            result_df["is_outlier"] = preds == -1
            result_df["anomaly_score"] = np.round(scores, 4)

            result_id = save_result(
                result_df,
                table,
                "isolation_forest",
                {"contamination": contamination, "sampled": sampled, "seed": random_state},
            )

            anomalies = result_df[result_df["is_outlier"]].sort_values("anomaly_score", ascending=False)
            return {
                "result_id": result_id,
                "table": table,
                "method": "isolation_forest",
                "contamination": contamination,
                "rows_evaluated": int(len(sub)),
                "sampled": sampled,
                "outlier_count": int((preds == -1).sum()),
                "top_anomalies_sample": anomalies[cols + ["anomaly_score"]].head(10).round(3).to_dict(orient="records"),
            }
        except Exception as e:
            return {"error": f"Isolation Forest outlier detection failed: {e}"}