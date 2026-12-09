# Cyber Capability Analysis Pack

**Purpose:** Communicate product requirements clearly (Atlassian PRD pattern), then localize them by vendor-map category.  
**Primary artifact for sharing:** [`../CYBER-CAPABILITY-ANALYSIS.xlsx`](../CYBER-CAPABILITY-ANALYSIS.xlsx)  
**PRD narrative:** [`../FEATURES-PRD-COMPETITIVE-IMPORT.md`](../FEATURES-PRD-COMPETITIVE-IMPORT.md)  
**Date:** November 2026

## Read order (Excel)

| Sheet | Role |
| --- | --- |
| 00 How to read | Column meanings + positioning one-liner |
| 01 PRD Overview | Objective, success metrics, assumptions, out of scope, open questions, waves |
| 02 Features PRD | **Source of truth** — 6 columns: ID, Capability, Why it matters, Current state, Recommendation, Priority |
| 03–09 Category sheets | Same capabilities localized by market category |

Category deep-dive Markdown (optional detail) remains in this folder as `01`–`07`.

## Communication rule

Lead with **why it matters + recommendation**. No delivery waves. Competitive vendor names are supporting context only.

## Regenerate Excel

```bash
/tmp/cyber-uw-xlsx/bin/python docs/planning/build_capability_workbook.py
```

Requires `openpyxl` (script path uses the project’s temp venv if present).
