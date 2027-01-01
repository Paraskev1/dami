---
name: microcluster-outlier-audit
description: Detect unusual rows or anomalies using microclusters before labeling outliers. Use when the user asks for anomalies, unusual readings, or fraud/suspicious rows on numeric tables.
---

# Microcluster Outlier Audit

Follow these steps in order:

1. If the table has not been explored in this chat yet, follow `exploring-a-new-table` first.
2. Run clustering (`suggest_k` if `k` is not specified, then `kmeans`) to inspect whether extreme values sit in tiny clusters or isolated points.
3. Run outlier detection (`detect_outliers_isolation_forest`, `detect_outliers_lof`, or `dbscan`) and compare which rows are flagged across methods.
4. Generate the relevant plot (`plot_outliers` or `plot_clusters`) and report:
   - columns and parameters used,
   - how many rows were flagged and their share of the table,
   - sampling or threshold limits (use only numbers returned by tools).