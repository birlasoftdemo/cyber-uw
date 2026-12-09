# Category Analysis 03 — Risk Scoring

**Leading vendors (source map):** SecurityScorecard, Bitsight, Kovrr, Black Kite  
**Cyber UW posture:** Partial–Strong (explainable rules) — partner for external scores  
**Date:** November 2026 · Public signals + Cyber UW product inspection

---

## 1. Category definition

Producing a **comparable risk measure** for selection and pricing support: security ratings, vector scores, ransomware susceptibility, appetite Match/Refer/Decline, and (sometimes) financial CRQ scores.

Includes both **external telemetry scores** and **carrier appetite scores**. Confusing the two is a common product mistake.

---

## 2. Why this category matters commercially

- Buyers demand **scan-backed** selection; Gallagher Re / Marsh-style public narratives link ratings to claims/incidents.
- Soft market: scores without **explainability** become political override fuel.
- Stacking multiple ratings is normal — desks distrust a single black box.

---

## 3. Competitor capability snapshot

| Vendor | Score type | Strengths | Limits |
| --- | --- | --- | --- |
| **Bitsight** | Security rating (e.g. 250–900 class) + vectors + history | Insurance SKU; claims/incident correlation narratives; portfolio ratings | Not appetite or coverage decision alone |
| **SecurityScorecard** | Letter/grade ratings + analytics | Continuous view; shared insured/broker/UW transparency; CRQ add-ons | Still a feed into UW, not HITL decide |
| **Black Kite** | Ratings + RSI ransomware index + FAIR-oriented $ | Ransomware predictability story; Nth-party | UW workflow thin |
| **Kovrr** | CRQ / financial loss metrics | AAL/PML-style quantification overlapping exposure category | Less “daily UW score UX” |

**Pattern:** Leaders sell **external posture intelligence**. Carriers still need a separate **appetite result** (Within / Refer / Decline) that encodes guidelines and authority.

---

## 4. Cyber UW — current state

| Score | Status | Notes |
| --- | --- | --- |
| Document cyber risk / control effectiveness | Partial–Strong | Deterministic demo formulas; “Why this score?” UX |
| Appetite result | Strong concept | Within Appetite / Refer / Decline |
| Simulated Bitsight-style rating | Partial | Demo data + panel; consent-gated |
| Cytora digitised factors → appetite | Partial | Simulated tab |
| Multi-vendor consensus / conflict | Weak | Conflicts with declaration cards exist; multi-rater consensus thin |
| ML-calibrated pricing score | Absent | Correctly out of scope as “AI loss pricing” |

**Verdict:** Own **explainable appetite + document-derived scores**; **import** external ratings. Never claim our demo Bitsight is production truth.

---

## 5. Benchmark vs Cyber UW

| Dimension | Best-in-class | Ours | Gap |
| --- | --- | --- | --- |
| External rating depth | Bitsight / SSC / Black Kite | Simulated | Live adapters |
| Appetite explainability | Rare | Strong direction | Keep as wedge |
| Ransomware-specific index | Black Kite RSI | Absent as branded index | Partner or map vectors |
| Financial CRQ score | Kovrr / Cyence overlap | ALE illustrative | Partner |
| Multi-score conflict UI | Emerging need | Partial | Expand Enrichment → Evidence |

---

## 6. What to learn (category-specific)

1. **Bitsight / SSC:** Historical trend + peer percentile + vector drill-down as cite-back evidence.  
2. **Black Kite:** Explicit ransomware susceptibility as a named control in UW narrative.  
3. **All ratings vendors:** Validate application answers against scans (attest vs signal).  
4. **Avoid:** Replacing partner scores with a proprietary “Cyber UW Rating” that competes with Bitsight.

---

## 7. Fit into our system

| Put here | Do not put here |
| --- | --- |
| Enrichment tabs + Evidence Validation conflicts | A new standalone scoring SaaS SKU |
| Risk Analysis “Why this score?” + appetite | Silent score changes without audit |
| Configurable appetite rules (future YAML) | Bound premium from our score alone |

---

## 8. Category recommendations

| Priority | Action |
| --- | --- |
| P0 | Keep appetite + document scores **explainable and overrideable** |
| P1 | Add SecurityScorecard / Black Kite as Enrichment adapters (same consent pattern) |
| P1 | Conflict cards when declaration ≠ external vector |
| P2 | Optional RSI-style field sourced from partner, not invented |

---

## 9. Known vs estimated

| Type | Content |
| --- | --- |
| Known | Public Bitsight/SSC/Black Kite/Kovrr insurance positioning; Cyber UW scoring demos |
| Estimated | Desks running ≥2 rating vendors; override rates without explainability |
| Speculative | Standardization of “insurability score” across markets |
