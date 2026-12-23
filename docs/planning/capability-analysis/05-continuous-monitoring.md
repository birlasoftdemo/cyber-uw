# Category Analysis 05 — Continuous Monitoring

**Leading vendors (source map):** Coalition, SecurityScorecard, Bitsight, Black Kite  
**Cyber UW posture:** Absent (correct) — partner / consume webhooks later  
**Date:** November 2026 · Public signals + Cyber UW product inspection

---

## 1. Category definition

Ongoing visibility into insured (or applicant) **external posture after or around bind**: attack-surface scans, rating drift, critical CVE/findings alerts, Nth-party breach impact, and remediation workflows that keep risk “insurable.”

Includes pre-bind monitoring (Coalition Control access on contingent quotes) and post-bind portfolio watch.

---

## 2. Why this category matters commercially

- “Active Insurance” is becoming expected for SME: protect during the policy term, not only at renewal.
- Monitoring is a **claims prevention** and renewal retention story.
- Building scanners + honeypots + global IP coverage is a security-company cost structure — fatal scope creep for an UW orchestrator.

---

## 3. Competitor capability snapshot

| Vendor | Monitoring offer | Strengths | Limits |
| --- | --- | --- | --- |
| **Coalition (Control)** | Continuous ASM, alerts, pre-bind contingencies, rescan | Tight loop with quote/bind; insured UX | Tied to Coalition capacity |
| **SecurityScorecard** | Continuous ratings; portfolio monitoring; compromise signals | Shared transparency model | Not full UW decide |
| **Bitsight** | Continuous company/portfolio ratings | Insurance portfolio workflows | Feed, not workbench |
| **Black Kite** | 24/7 attack-surface; Nth-party breach alerting | Supply-chain / concentration early warning | Not Ops/PAS OS |

**Pattern:** Leaders operate **always-on telemetry platforms**. Orchestrators should **subscribe**, not clone.

---

## 4. Cyber UW — current state

| Capability | Status | Notes |
| --- | --- | --- |
| Point-in-time enrichment ratings | Partial | Underwriting-time only |
| Bitsight 12-month trend | Demo static | Not live monitoring |
| Post-bind drift alerts | Absent | Moon X1 |
| Scanner / ASM product | Absent | Explicitly out of scope |

**Verdict:** Correct **Absent**. Any monitoring feature must be **partner-sourced events** that create case flags / referrals — not a Control competitor.

---

## 5. Benchmark vs Cyber UW

| Dimension | Best-in-class | Ours | Gap |
| --- | --- | --- | --- |
| Always-on ASM | Coalition / Black Kite | Absent | Partner only |
| Portfolio rating watch | Bitsight / SSC | Absent | Webhook → Insights |
| Pre-bind remediate loop | Coalition | Weak | Orchestrate via RFI (Intake category) |
| Insured-facing monitor UX | Coalition / At-Bay Stance | Out | Do not build |

---

## 6. What to learn (category-specific)

1. **Coalition:** Contingency clearing via rescan as a *workflow pattern* (we orchestrate; they/partners scan).  
2. **Bitsight / SSC:** Portfolio alert → underwriter action item.  
3. **Black Kite:** Nth-party breach fan-out as accumulation-adjacent signal.  
4. **Avoid:** Shipping “Cyber UW Control” or MDR.

---

## 7. Fit into our system

| Put here | Do not put here |
| --- | --- |
| Future webhook → Notification / Referral inbox | Scanner infrastructure |
| Case flag “posture drift” on renewal workbench | Insured SOC dashboard |
| Enrichment re-run on remediate | Continuous telemetry storage as core data product |

---

## 8. Category recommendations

| Priority | Action |
| --- | --- |
| P0 (now) | Keep **out of MVP product scope** |
| P2 | Design event schema for partner alerts (case_id, severity, vector, evidence URL) |
| P2 | Moon X1: drift flag → referral → renewal Decide |
| — | Never market continuous monitoring as a Cyber UW native engine |

---

## 9. Known vs estimated

| Type | Content |
| --- | --- |
| Known | Coalition Control / Bitsight / SSC / Black Kite public monitoring claims; Cyber UW OOS |
| Estimated | Buyer acceptance of “orchestrate partner alerts” vs demanding native ASM |
| Speculative | Whether carriers unbundle monitoring from InsurSec MGAs at scale |
