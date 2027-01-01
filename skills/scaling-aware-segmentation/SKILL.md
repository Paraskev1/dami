---
name: scaling-aware-segmentation
description: Segment customers, products, or campaigns safely when columns have different units or ranges. Use whenever clustering or grouping is requested on tables with mixed scales.
---

# Scaling-Aware Segmentation

Follow these steps in order:

1. Check column ranges and units from `describe_table` (e.g. age vs income or currency vs counts).
2. If the user did not fix `k`, call `suggest_k` first and explain why `k` was chosen (or why a fixed `k` from the prompt was kept).
3. Run the clustering tool and inspect cluster sizes and centers.
4. Summarize each segment in plain language (who is in it, size, key difference) and note if skewed columns still distort the groups.