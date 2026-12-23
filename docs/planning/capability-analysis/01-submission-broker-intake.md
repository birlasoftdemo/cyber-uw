# Category Analysis 01 — Submission & Broker Intake

**Leading vendors (source map):** CyberCube, Coalition, At-Bay, Resilience, Corvus  
**Cyber UW posture:** Strong (demo depth) — defend and extend  
**Date:** November 2026 · Public signals + Cyber UW product inspection

---

## 1. Category definition

Everything required to get a cyber risk **into the desk**: broker/insured questionnaires, document packages, email/upload ingest, completeness checks, duplicate detection, outtake tracking, and early requests for information (RFI) before an underwriter spends deep time.

**Success metric for buyers:** time-to-complete package + % of cases that arrive decision-ready without rework.

---

## 2. Why this category matters commercially

- Soft market rewards **speed**; poor intake creates silent concessions (missing controls, unsigned attestations).
- Intake is the first place **scan-backed** underwriting can contradict the application.
- Competitors win brokers with **contingent quotes** and guided remediation, not longer forms.

---

## 3. Competitor capability snapshot

| Vendor | What they do well | What they optimize for | Weakness vs a neutral desk |
| --- | --- | --- | --- |
| **Coalition** | Broker portal; pre-bind Control access; contingencies on quote; rescan to clear bind | SME Active Insurance loop | Capacity competitor — not a white-label intake for other carriers |
| **At-Bay** | Fast broker quotes (revenue/limit bands); Stance-backed findings | Broker turnaround + InsurSec upsell | Closed stack |
| **Resilience** | Policy + services packaging; ROC-oriented risk narrative | Insured security outcomes | Less “carrier desk” white-label |
| **Corvus (Travelers)** | Risk Navigator: email app ingest, GenAI industry classify, **instant guideline validation** | UW throughput inside carrier | Not sold as neutral platform |
| **CyberCube** | Account-level signals/APIs into existing workflows (CyberConnect) | Feed UW tools with data | Not a full Ops/broker form factory |

**Pattern:** Leaders either (a) own the broker relationship as InsurSec, or (b) automate guideline checks inside a carrier UW platform. Neutral orchestrators must combine **form ops + completeness gating + early RFI** without owning capacity.

---

## 4. Cyber UW — current state

| Capability | Status | Evidence |
| --- | --- | --- |
| Versioned form packages / modules | Strong | Manage Submissions, form modules, broker branching |
| Broker outtake lifecycle (Sent → Returned → Proceed) | Strong | Form shipping center |
| Upload / mail-thread ingest (demo) | Partial–Strong | Heuristic extraction; messy ingest still deferred |
| Completeness gate (≥80%) + missing docs | Strong | Required package docs, intake override |
| Duplicate check / broker follow-up | Partial–Strong | Present in intake UX |
| Instant guideline validation UX | Weak–Partial | Rules exist (`cyberTriageRules`) but not Corvus-class live matrix |
| Contingency → remediate → rescan loop | Weak | Referrals/RFI exist; not Coalition-style contingency quote loop |

**Verdict:** Intake is a **core strength**. Biggest competitive gaps are **guideline auto-validation** and **pre-bind contingency remediation**, not more questionnaire length.

---

## 5. Benchmark vs Cyber UW

| Dimension | Best-in-class | Ours | Gap |
| --- | --- | --- | --- |
| Broker experience speed | Coalition / At-Bay | Strong demo | Live integrations |
| Automated app intake | Corvus | Partial (simulated) | Real email/OCR pipeline |
| Guideline pass/fail at intake | Corvus | Rules buried | Surface as matrix |
| Contingent quote + remediate | Coalition Control | Absent as product pattern | Build orchestrated RFI loop |
| White-label for other carriers | Rare | Natural fit | Lean into this |

---

## 6. What to learn (category-specific)

1. **Corvus:** Instant guideline validation against the full UW matrix.  
2. **Coalition:** Contingencies on quote + broker-driven remediation + rescan/re-enrich.  
3. **CyberCube:** API-first enrichment into *our* intake, not a separate portal fight.  
4. **Avoid:** Longer AI questionnaires (known failure mode; already out of scope).

---

## 7. Fit into our system

| Put here | Do not put here |
| --- | --- |
| Manage Submissions + Intake stage | Building our own external scanner |
| Referral / Info Required modals as contingency engine | Competing with Coalition broker portal for SME D2C |
| Completeness + override adverse-band logic | Autobinding without Ops/UW gates |

---

## 8. Category recommendations

| Priority | Action |
| --- | --- |
| P0 | Surface triage rules as **live guideline validation** on Intake |
| P0 | Productize **contingency / RFI remediate loop** (list → chase → re-enrich → clear) |
| P1 | Harden messy ingest / email package path for demos that survive scrutiny |
| P2 | Partner APIs (CyberCube/Bitsight) at intake only after consent enrichment pattern |

---

## 9. Known vs estimated

| Type | Content |
| --- | --- |
| Known | Public Coalition Pre-Bind Control, Corvus Risk Navigator features; Cyber UW form/intake code |
| Estimated | Relative “Strong” vs peers; buyer preference for contingency UX |
| Speculative | Whether mid carriers will pay for white-label intake vs build on Guidewire alone |
