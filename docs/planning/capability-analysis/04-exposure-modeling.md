# Category Analysis 04 — Exposure Modeling

**Leading vendors (source map):** CyberCube, Kovrr, Guidewire Cyence  
**Cyber UW posture:** Partial (illustrative ALE/PML) — partner for actuarial truth  
**Date:** November 2026 · Public signals + Cyber UW product inspection

---

## 1. Category definition

Quantifying **financial loss potential** for an account (and sometimes portfolio): expected loss, PML, exceedance curves, scenario losses (ransomware, BI, privacy), coverage-level breakdowns, and attachment/premium adequacy support.

Distinct from **risk scoring** (posture/ratings) though vendors blur the line in marketing.

---

## 2. Why this category matters commercially

- Capital, reinsurance, and pricing adequacy debates are fought in **dollars and EP curves**, not letter grades.
- Soft market: “rate per million floor” and limit adequacy need a modeled narrative.
- Building a credible cat/CRQ engine is a multi-year data moat — wrong place for a workbench startup/accelerator to compete head-on.

---

## 3. Competitor capability snapshot

| Vendor | Modeling focus | Strengths | Limits |
| --- | --- | --- | --- |
| **CyberCube** | Account + portfolio; Marginal Risk; CAT/attritional/SPoF | Industry standard trajectory for (re)insurers; APIs | Requires workflow host; cost/complexity |
| **Guidewire Cyence** | Company + portfolio; 40+ exposure signals; scenarios | Consistent UW/ERM language; Guidewire ecosystem | Opaque integration for non-Guidewire shops |
| **Kovrr** | CRQ; 100k+ synthetic events; coverage AAL/PML; CRIMZON | Silent cyber; accumulation zones; reinsurance use cases | Less full UW Ops UX |

**Pattern:** Three specialists own **probabilistic / scenario financial models**. Everyone else should **embed or cite** them.

---

## 4. Cyber UW — current state

| Capability | Status | Notes |
| --- | --- | --- |
| ALE pie (privacy / extortion / BI) | Partial | Deterministic demo composition |
| Coverage adequacy vs limit | Partial | Gauge / shortfall narrative |
| FAIR-style / exceedance illustrative | Partial | Explicitly labelled non-actuarial |
| Cyence tab (PML, scenarios) | Partial | Simulated enrichment |
| Catastrophe / correlated loss | Absent | Correct moonshot / partner |
| Marginal risk (account × book) | Absent as real model | Stub via portfolio insights later |

**Verdict:** Keep **UX for $ narrative**; never claim a live actuarial engine. Cyence (and later CyberCube/Kovrr) are source of truth when live.

---

## 5. Benchmark vs Cyber UW

| Dimension | Best-in-class | Ours | Gap |
| --- | --- | --- | --- |
| Probabilistic EP / PML | CyberCube / Cyence / Kovrr | Illustrative | Partner |
| Scenario catalog | CyberCube / Kovrr | Thin demo scenarios | Partner |
| Coverage-level loss split | Kovrr / Cyence | ALE categories | Align labels to partner outputs |
| UW-friendly explanation | Mixed | Strong UX direction | Preserve |
| Silent cyber on P&C | Kovrr | Absent | Out of MVP |

---

## 6. What to learn (category-specific)

1. **Cyence:** Underwriter-readable loss scenarios and probability of breach/ransomware severity.  
2. **CyberCube:** Marginal Risk framing (what this account does to the tail).  
3. **Kovrr:** Coverage-aligned loss categories and CRIMZON thinking (feeds Portfolio category).  
4. **Avoid:** Shipping “AI loss pricing” as a claimed production model (already out of scope).

---

## 7. Fit into our system

| Put here | Do not put here |
| --- | --- |
| Risk Analysis charts + Cyence enrichment panel | Homegrown cat event catalog |
| Clear “illustrative” labels until live partner | Mixing posture score with PML without citation |
| Decision dossier citing partner PML | Replacing actuarial sign-off |

---

## 8. Category recommendations

| Priority | Action |
| --- | --- |
| P1 | Treat Cyence outputs as **canonical $ narrative** when integrated |
| P1 | Keep ALE UX but align field names to partner coverage taxonomy |
| P2 | Optional CyberCube/Kovrr adapter behind same Enrichment consent |
| — | Do **not** build stochastic cat engine in Cyber UW |

---

## 9. Known vs estimated

| Type | Content |
| --- | --- |
| Known | Public Cyence/CyberCube/Kovrr capabilities; Cyber UW illustrative ALE labels |
| Estimated | Mid-MGA willingness to license full Portfolio Manager vs account-only |
| Speculative | Regulatory push forcing EP curves into every mid-market bind |
