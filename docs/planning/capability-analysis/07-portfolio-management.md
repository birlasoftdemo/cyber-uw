# Category Analysis 07 — Portfolio Management

**Leading vendors (source map):** CyberCube, Guidewire Cyence  
**Cyber UW posture:** Weak live / Partial if Insights remounted — stub now, partner for CAT  
**Date:** November 2026 · Public signals + Cyber UW product inspection

---

## 1. Category definition

Managing **book-level** cyber risk: accumulation, diversification, PML/EP for the portfolio, sector/vendor/cloud concentration, treaty what-if, marginal impact of a new account, and reporting for capital/reinsurance stakeholders.

Single-account exposure modeling feeds this category but does not replace it.

---

## 2. Why this category matters commercially

- Reinsurance and capital conversations are portfolio conversations.
- Soft market growth without accumulation discipline creates **silent tail risk** (cloud, MSP, vendor SPoF).
- Even a **stub alert at quote time** changes UW behavior; full Portfolio Manager is a later partner buy.

---

## 3. Competitor capability snapshot

| Vendor | Portfolio offer | Strengths | Limits |
| --- | --- | --- | --- |
| **CyberCube Portfolio Manager** | Probabilistic CAT/attritional/SPoF; EL/PML/EP; stress tests; APIs | Marginal Risk with Account Manager; reinsurance-grade | Needs data integration; not Ops desk |
| **Guidewire Cyence** | Portfolio KPIs, accumulation paths, scenario sims | One model company↔portfolio | Guidewire-centric |
| **Kovrr** (adjacent map) | CRIMZON zones; silent cyber; treaty synthetic portfolios | Accumulation standards thinking | Less named on source map’s portfolio row |
| **Bitsight / SSC / Black Kite** (adjacent) | Portfolio rating watch / Nth-party | Continuous book hygiene | Not capital EP curves |

**Pattern:** Two map leaders own **capital-grade modeling**. Ratings vendors own **posture portfolios**. Cyber UW should own **underwriter-facing concentration alerts** and hand off heavy math.

---

## 4. Cyber UW — current state

| Capability | Status | Notes |
| --- | --- | --- |
| Reports dashboard (pipeline/tasks) | Weak–Partial | Operational, not capital |
| Per-case vendor bookCount | Weak | Hint only |
| Insights (vendor accumulation, heatmaps, etc.) | Built, largely **unmounted** | Revive for demos |
| Treaty caps / what-if | Absent | Moon X3 |
| Marginal risk at bind | Absent | Partner CyberCube |

**Verdict:** Biggest quick win is **remount Insights + M16 accumulation alert**, not building Portfolio Manager.

---

## 5. Benchmark vs Cyber UW

| Dimension | Best-in-class | Ours | Gap |
| --- | --- | --- | --- |
| Portfolio EP / PML | CyberCube / Cyence | Absent | Partner |
| Marginal risk at bind | CyberCube | Absent | Stub threshold + partner |
| Vendor/cloud concentration UI | Emerging | Unmounted Insights | Remount |
| CRIMZON-style zones | Kovrr | Absent | Later stub |
| Reinsurance board packs | CyberCube | Absent | Export later |

---

## 6. What to learn (category-specific)

1. **CyberCube:** Marginal Risk metrics language (CAT load, diversification, RoRC) — even if values are partner-sourced.  
2. **Cyence:** Drill from portfolio KPI → account.  
3. **Kovrr CRIMZON:** Industry × geo × size aggregation mental model for caps.  
4. **Avoid:** Claiming treaty-grade stochastic output from demo charts.

---

## 7. Fit into our system

| Put here | Do not put here |
| --- | --- |
| Remount `InsightsLanding` / InsightCharts | Homegrown YLT cat engine |
| Bind-time alert on Decision stage | Silent bind past concentration caps |
| platformCards / vendor concentration | Full reinsurance pricing desk |

---

## 8. Category recommendations

| Priority | Action |
| --- | --- |
| P1 | Remount portfolio Insights for demo credibility |
| P1 | M16-style accumulation alert vs book CSV / platform cards |
| P2 | Show “partner PML impact” placeholder citing CyberCube/Cyence |
| Moon X3 | Treaty caps + what-if with partner model |

---

## 9. Known vs estimated

| Type | Content |
| --- | --- |
| Known | CyberCube/Cyence portfolio products; Cyber UW unmounted Insights code |
| Estimated | Demo impact of stub alerts on buyer trust |
| Speculative | Mid-MGAs adopting Marginal Risk UX within 1–3 years as table stakes |
