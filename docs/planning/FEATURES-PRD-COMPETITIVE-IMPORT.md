# Product Requirements Document — Cyber UW Competitive Features

**Template basis:** [Atlassian Confluence Product Requirements](https://www.atlassian.com/software/confluence/templates/product-requirements)  
**Product:** Cyber UW Decision Workbench (Birlasoft Adaptive Cyber Underwriting Intelligence)  
**Document owner:** Product  
**Status:** Draft  
**Target release (Wave A):** Workshop-ready credibility (Gap board, guidelines, contingencies, demo spines)  
**Last updated:** November 2026

| Field | Value |
| --- | --- |
| Priority model | Critical → Important → Optional → Later → Out of scope |
| Document status | Draft — for product / delivery / client workshop alignment |
| Workbook | `docs/planning/CYBER-CAPABILITY-ANALYSIS.xlsx` (sheet **02 Features PRD**) |
| Related | `capability-analysis/01`–`07`, `CYBER-CAPABILITY-MARKET-BENCHMARK.md` |

---

## 1. Objective

**Why this work exists**

Carrier and MGA cyber desks already buy security ratings and (often) catastrophe models. They still lack one **vendor-neutral decision spine** that gets a submission complete, reconciles what the insured attested vs what signals show, applies appetite with an auditable human override, warns on book concentration, and hands a defensible dossier to PAS.

Competitors show patterns we should **copy as workflow**, **consume as APIs**, or **refuse to rebuild**. This PRD defines only the requirements that make Cyber UW win that orchestrator job — not become the next Coalition or CyberCube.

**Supports org goals**

- Sellable white-label Decision Workbench for MGA/carrier programs  
- Soft-market discipline (speed without silent control concessions)  
- Clear Build vs Partner boundary for delivery teams  

---

## 2. Success metrics

| Goal | Metric | Target |
| --- | --- | --- |
| Workshop path works end-to-end | Demo spine completion (submission → mock PAS coded) | 100% of scripted paths |
| Attest vs signal is mandatory | Cases requiring Gap board sign-off before Decide | All demo scenarios that include contradictions |
| Contingencies are operational | Contingency happy-path + blocked-path runnable in demo | Both paths shown without dead ends |
| Book risk is visible at bind | Accumulation alert on Decision when stub threshold breached | Always when breach condition true |
| No false “live vendor” claims | Partner panels correctly labelled Simulated vs Live | Zero mislabels in release |
| Soft-market discipline | Overrides without rationale blocked | 100% of override attempts require rationale |

---

## 3. Assumptions

| # | Assumption | If wrong |
| --- | --- | --- |
| A1 | Primary buyers are **carrier/MGA desks**, not SME D2C InsurSec | GTM and Out-of-scope list change |
| A2 | Desks already pay for (or will accept) **Bitsight/Cyence-class feeds**; they need orchestration more than another scanner | Import priority drops; deepen rules-only demo |
| A3 | James (UW) and Sarah (Ops) are the primary daily users; broker is a secondary actor via forms/RFI | UX emphasis shifts |
| A4 | Mocks are acceptable in Wave A if **clearly labelled**; Wave B needs at least one live adapter path | Wave B definition changes |
| A5 | Building native continuous monitoring or IR delivery would destroy positioning and burn | Reaffirm Out of scope |
| A6 | Unmounted Gap board / Insights create “vapor feature” risk vs marketing | Wave A must remount before new narrative |

---

## 4. Personas (who the requirements serve)

| Persona | Need | How this PRD helps |
| --- | --- | --- |
| James — Underwriter | Decide fast, defend the file | Gap board, guidelines, decide note, book alert, cite-back |
| Sarah — Ops | Chase completeness without losing context | Contingency loop, intake gates, referral hub |
| Broker | Clear blockers and understand UW asks | Contingency UX, DECIDE-01 structured note |
| CUO / Portfolio viewer | Concentration discipline | Insights remount, bind-time alert |
| Delivery / SI | Configure per-tenant without forks | Adapters, appetite config, white-label spine |

---

## 5. Features PRD (decision table)

> **Classification update (Nov 2026):** F01 maps to existing **Evidence Validation** (enhance in place). F03 maps to **console triage rules + intake/extracted fields** (add guideline result — no new matrix screen). F02 Contingency remains the lead **net-new** feature. See `FEATURE-CLASSIFICATION-V1.md` and `docs/mockups/v1-net-new-wireframes.html`.

**How to read this table**

| Column | Meaning |
| --- | --- |
| Capability | Plain-language name |
| Why it matters | Strategic / commercial rationale |
| Current state | Honest Cyber UW reality today |
| Recommendation | Build · Partner · Build + partner · Defer · Do not pursue |
| Priority | Critical · Important · Optional · Later · Out of scope |

| ID | Capability | Why it matters | Current state | Recommendation | Priority |
| --- | --- | --- | --- | --- | --- |
| F01 | Attestation vs. signal control check | Buyers no longer trust application answers alone. Reconciling claims with external evidence is the credibility test for modern cyber UW. | Evidence comparison exists; full gap board is not yet the mandatory gate. | Build — mandatory gap board before Proceed, with resolve/refer and audit. | Critical |
| F02 | Pre-bind remediation workflow | Soft markets punish silent declines. Named broker actions protect conversion without relaxing standards. | Referral/info-request exists; not yet a contingency lifecycle. | Build + partner — chase in Cyber UW; partner rescans clear findings later. | Critical |
| F03 | Instant guideline pass/fail at intake | Manual guideline checking blocks throughput. Leaders surface rule outcomes in the workbench. | Rules exist in logic; not a live pass/fail matrix. | Build — in-product guideline matrix with cite-back. | Critical |
| F04 | End-to-end path to policy admin | Buyers judge readiness by whether a submission reaches coded handoff without dead ends. | Stages exist; scripted end-to-end paths incomplete. | Build — finish Manage Submissions and Workbench paths through mock PAS. | Critical |
| F05 | Human sign-off at every material stage | Agentic UW earns trust only when humans accept AI-assisted steps. | Journey exists; proceed-only gating unfinished. | Build — no silent advance; HITL where AI ingested or scored. | Critical |
| F06 | Complete broker decision note | Incomplete broker notes drive renewal and warranty failures. | Decision UI exists; four-part completeness not enforced. | Build — require scope, where loss pays, warranty clashes, and the act. | Important |
| F07 | Defensible underwriting dossier export | UW must defend selections to brokers, auditors, and capacity. | Audit exists; export is thin. | Build — structured dossier (rationale, gaps, contingencies, overrides). | Important |
| F08 | Portfolio concentration views | Concentration is a board/reinsurance question, not only back-office actuarial work. | Charts exist but are largely unmounted. | Build — remount Insights for visible concentration views. | Important |
| F09 | Bind-time accumulation warning | Account-good is not book-good. Marginal impact should appear at decision. | Light vendor-count hint only. | Build — decision alert on a clear stub threshold (label illustrative until partners live). | Important |
| F10 | Declaration vs. external-signal conflicts | Desks with multiple raters still need one conflict surface. | Some conflicts; multi-provider consensus thin. | Build + partner — conflict cards feeding the gap board. | Important |
| F11 | Live security-rating enrichment (Bitsight) | Scan-backed UW is table stakes; simulations must be labelled. | Bitsight panel simulated. | Partner — live Bitsight behind consent with Simulated/Live badge. | Important |
| F12 | Partner financial-loss narrative (Cyence) | Limit/pricing debates are fought in dollars. Building a cat engine is the wrong bet. | Illustrative charts + simulated Cyence. | Partner — Cyence as PML/scenario source of truth when live. | Important |
| F13 | Digitised submission factors (Cytora-class) | Re-keying slows Ops and adds error. | Cytora-style panel simulated. | Partner — live factors into appetite after consent. | Important |
| F14 | Second ratings provider (SecurityScorecard) | Many desks already run more than one rater. | Not built. | Partner — SSC via same enrichment consent pattern. | Important |
| F15 | Ransomware susceptibility signal (Black Kite) | Ransomware remains a primary loss driver; indexes should be partner-sourced. | Not built. | Partner — optional RSI field; do not invent a proprietary index. | Optional |
| F16 | Incident-response readiness on the file | UW needs who responds / retainer status — not an IR product. | Docs exist; on-file status not shipped. | Build — panel / insured choice / not in file only. | Optional |
| F17 | Post-bind posture alerts from partners | Monitoring prevents claims, but scanners belong to security vendors. | Point-in-time enrichment only. | Partner — alerts as case flags/referrals; no native scanner. | Optional |
| F18 | Partner marginal-risk metrics at decision | Capital asks what an account does to portfolio tail. | Not available. | Partner — CyberCube-class fields when licensed; no fabricated curves. | Optional |
| F19 | Simple concentration-zone caps | Portfolio teams think in accumulation zones. | Not available. | Build + partner — stub caps/alerts; specialists own stochastic models. | Optional |
| F20 | Robust messy-package intake | Real packages are messy; clean-only demos fail scrutiny. | Heuristic extraction. | Build — harden email/zip → checklist paths. | Optional |
| F21 | Tenant-configurable appetite | White-label programs need different appetites without code forks. | Hard-coded rules. | Build — externalize appetite per tenant. | Optional |
| F22 | Claims feedback into appetite | Long-term edge comes from claims → selection feedback. | Not started. | Defer — only with a claims-data partner. | Later |
| F23 | Treaty and portfolio scenario analysis | Treaty what-if is a capital modelling problem. | Not started. | Defer — import from modelling partners with a capital sponsor. | Later |
| F24 | Native continuous attack-surface monitoring | A Control-style platform abandons orchestrator positioning. | Explicitly excluded. | Do not pursue. | Out of scope |

---

## 6. Out of scope (scope creep guard)

| Out | Why |
| --- | --- |
| Native continuous ASM / MDR / “Cyber UW Control” | Security-company cost structure; partner |
| Homegrown stochastic cat / YLT engine | CyberCube / Cyence / Kovrr lane |
| IR delivery / FNOL / breach workspace | CrowdStrike / Unit42 / Mandiant / InsurSec |
| Bound-premium AI pricing engine | Thin history; actuarial partner |
| SME D2C InsurSec portal competing with Coalition/At-Bay | Wrong GTM |
| Longer AI questionnaire as the product | Known industry failure mode |
| Replacing Guidewire or becoming a ratings SKU | Destroys partner positioning |

---

## 7. Open questions

| Question | Answer | Date |
| --- | --- | --- |
| First live partner in pilots: Bitsight or Cyence? | TBD | |
| Accumulation stub: CSV upload vs platformCards only? | TBD | |
| Which findings are binding contingencies vs advisory? | TBD | |
| Appetite config format: YAML vs admin UI first? | TBD | |
| Preferred second ratings feed: SSC or Black Kite? | TBD | |

---

## 8. Supporting documentation

| Artifact | Location |
| --- | --- |
| Excel workbook (PRD + category sheets) | `docs/planning/CYBER-CAPABILITY-ANALYSIS.xlsx` |
| Category deep-dives | `docs/planning/capability-analysis/` |
| Market benchmark | `docs/planning/CYBER-CAPABILITY-MARKET-BENCHMARK.md` |
| Prior competitor stance | `docs/planning/COMPETITOR-RESEARCH.md` |
| Requirements / OOS | `.planning/REQUIREMENTS.md` |
| Vendor API notes | `docs/api/vendors/` |

---

## 9. How category sheets relate to this PRD

Each category sheet answers three questions only:

1. **What job does this category do for the desk?**  
2. **What do we already have?**  
3. **Which Features PRD rows (Fxx) live here, and what is the recommendation?**

Competitive vendor names are **supporting context**. Sheet **02 Features PRD** is the source of truth.
