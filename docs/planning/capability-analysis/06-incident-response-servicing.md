# Category Analysis 06 — Incident Response & Servicing

**Leading vendors (source map):** Coalition Control, CrowdStrike, Palo Alto Unit42, Mandiant  
**Cyber UW posture:** Absent as product — thin **status-on-file** only  
**Date:** November 2026 · Public signals + Cyber UW product inspection

---

## 1. Category definition

Capabilities for **during/after a cyber incident**: breach coach, IR retainer panels, MDR/DFIR providers, claims servicing workflows, and InsurSec platforms that help insureds respond (Coalition Control and similar).

Also includes policy-period **servicing** adjacent to claims (endorsements, mid-term changes) — largely out of Cyber UW scope today.

---

## 2. Why this category matters commercially

- IR quality drives **loss severity** and insured NPS; it is sold as part of InsurSec value.
- Underwriters still need **file facts**: named IR firm, retainer in force, panel vs insured choice.
- Building DFIR/MDR is a different company (CrowdStrike-class). Product seed already says: do not build an IR panel product.

---

## 3. Competitor capability snapshot

| Vendor | Role | Strengths | Limits |
| --- | --- | --- | --- |
| **Coalition Control / Coalition Security** | InsurSec IR-adjacent + MDR offerings | Integrated with policy relationship | Competitor capacity model |
| **CrowdStrike** | Elite IR / endpoint | Depth, brand on panels | Not UW platform |
| **Palo Alto Unit42** | IR / threat intel consulting | Carrier panel staple | Not UW platform |
| **Mandiant (Google)** | IR / forensics | Incident credibility | Not UW platform |
| **At-Bay / Resilience** (adjacent) | In-house claims + security services | Bundled servicing | Closed stacks |

**Pattern:** Map leaders are **IR pure-plays** or **InsurSec bundles**. UW tools should **reference** them, not replace them.

---

## 4. Cyber UW — current state

| Capability | Status | Notes |
| --- | --- | --- |
| IR questionnaire module / IRP required doc | Partial | Intake evidence only |
| Named IR firm + retainer status on file | Specced seed | Not a full panel product |
| FNOL / claims / breach workflow | Absent | Out of scope |
| Learning loop claims → appetite | Absent | Moon X8 |

**Verdict:** Stay **thin**. Implement status fields; partner for everything operational.

---

## 5. Benchmark vs Cyber UW

| Dimension | Best-in-class | Ours | Gap |
| --- | --- | --- | --- |
| Active IR delivery | CrowdStrike / Unit42 / Mandiant | Absent | Correct |
| InsurSec response UX | Coalition / At-Bay | Absent | Correct |
| UW visibility of IR readiness | Mixed | Weak | Status-on-file seed |
| Claims→UW feedback | Emerging | Absent | Moon only |

---

## 6. What to learn (category-specific)

1. **Panels:** Underwriters care about **who** will respond and whether retainer exists.  
2. **Coalition pattern:** Response guidance tied to policy — we only need links/status, not the SOC.  
3. **Avoid:** “Incident Response workspace” inside Cyber UW; competing with panel firms.

---

## 7. Fit into our system

| Put here | Do not put here |
| --- | --- |
| Case header / Evidence: IR firm, retainer, panel vs choice | Ticketing for live incidents |
| DECIDE-01 note if IR warranty/attestation clashes | MDR packaging |
| Audit of IR-related subjectivities | Claims FNOL system |

---

## 8. Category recommendations

| Priority | Action |
| --- | --- |
| P2 | Implement seed: **required panel / insured choice / not in file** |
| P2 | Optional deep link to partner portal (config) |
| — | Do not staff or productize IR delivery |
| Moon | X8 claims/IR learning loop only after claims data partnership |

---

## 9. Known vs estimated

| Type | Content |
| --- | --- |
| Known | Public IR vendor roles; Cyber UW requirements OOS for IR product; seed note |
| Estimated | UW time saved by status-on-file vs full IR integration |
| Speculative | Carriers forcing panel-only IR via workbench controls |
