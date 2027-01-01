---
name: grounded-exam-summary
description: Produce a concise, verifiable final answer after tool calls or plots. Use for multi-step analysis questions so the run does not end with an empty response or unverified claims.
---

# Grounded Exam Summary

Before finishing your turn, always write a short final answer containing:

1. **Direct answer:** State the exact conclusion first.
2. **Evidence:** List only table names, row counts, cluster counts, and metrics returned by tools in this run.
3. **Caveats:** Mention missing values, sampling, `k` choices, or any tool that failed or was skipped.

Never end a multi-tool turn with only a plot or empty text.