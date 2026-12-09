# Feature classification v1 — already have vs net-new

**Date:** November 2026  
**Correction:** F01 and F03 were over-stated as net-new screens. They map onto Evidence Validation and triage/intake quality that already ship.

---

## Verdict on the three Critical items

| PRD | Earlier framing | Correct mapping | Build stance |
| --- | --- | --- | --- |
| **F01 Gap board** | New Ideal vs Detected screen | **Evidence Validation** already shows Control · Document Evidence · External Observation · Verification Result · Confidence. Data model already has `ControlGap.attested` / `signal` / `idealFloor`. Videos called this “Gap board.” | **Enhance in place** — clearer Ideal/attested labeling, resolve/refer on contradictions, Proceed gate. Do **not** ship a second board. |
| **F03 Guidelines** | New guideline matrix screen | **Console triage rules** author the rules; `cyberTriageRules` + `failsTriage` + intake completeness/quality already enforce them. Extracted fields / review grids already surface fails. | **Enhance in place** — add a **Guideline result** column (or badge) on extracted fields / intake quality rows. Rules stay in console. |
| **F02 Contingencies** | New pre-bind remediation loop | Referral/RFI exists but is **not** a named contingency lifecycle (list → chase → re-enrich → clear → block Approve). | **Net-new feature** — wireframe and build as a first-class object. |

---

## Full stack classification

### A — Already have (polish / finish only)

| ID | Capability | Where it lives today |
| --- | --- | --- |
| F04 | End-to-end path to PAS | Case journey + mock PAS — finish demo spines |
| F05 | Human sign-off / Proceed gating | Stages exist — tighten proceed-only + HITL |
| F08 | Portfolio concentration views | Insights charts **built, largely unmounted** — remount |
| F10 | Declaration vs signal conflicts | Enrichment conflict cards + Evidence conflict rows — deepen |
| F20 | Messy package intake | Ingest path exists — harden |

### B — Enhance on existing UI (no new surface)

| ID | Capability | Extend here | Delta |
| --- | --- | --- | --- |
| **F01** | Attest vs signal | Evidence Validation | Ideal/attested column clarity; resolve/refer; Proceed blocked on open contradictions |
| **F03** | Guideline pass/fail | Extracted fields + intake quality + console triage rules | Guideline result column/badge fed by triage rules |
| F07 | Dossier export | Audit / export | Structured export, not new desk |
| F11–F15 | Partner ratings/CRQ | Enrichment tabs | Live adapters behind consent |
| F12 | Cyence $ narrative | Risk Analysis + Cyence panel | Live cite; keep illustrative until live |
| F13 | Digitised factors | Enrichment / Cytora | Live factors → appetite |
| F21 | Tenant appetite | Appetite rules | Externalize config |

### C — Net-new product features (wireframed)

| ID | Product name | Why new |
| --- | --- | --- |
| **F06** | **Broker alignment gate** | Four themes forced with broker before Proceed |
| **F09** | **Vendor risk** | Concentration + distribution at Decision |
| **F17** | **Posture drift alert** | Partner webhook → broker follow-up / chase |
| — | **Signal consensus** | Enrichment referee when providers disagree |
| — | **Control→$ sensitivity** | Risk Analysis toggles → directional ALE/PML |
| — | **Concession simulator** | Soft-market waiver impact before UW gives |
| — | **Threat → appetite rule** | Draft guideline PR into console triage rules |

**Enhance-in-place (not net-new):** F02 contingencies → existing **broker follow-up / referral** path. F01 Evidence Validation. F03 guideline result on extracted fields.

**Parked:** F16 IR status-on-file — only when claims-condition check is in scope.

### D — Greenfield moonshots (wireframed)

| Moonshot | Opportunity |
| --- | --- |
| **Concession simulator** | Soft-market “what if we waive this floor?” with discipline numbers (partner loss model) |
| **Threat → appetite drafter** | Emerging threat drafts a guideline PR → console triage rules |
| **Correlated event war-room** | One systemic scenario lights up open cases + bound book |
| **Renewal stance engine** | Prior gaps + drift + losses → renew/refer/non-renew + prefilled alignment gate |

### E — Later partner / capital (not lead wireframes)

| ID | Capability | Note |
| --- | --- | --- |
| F18 | CyberCube marginal-risk cite | Partner fields on Decision |
| F19 | Concentration admin (feeds Vendor risk) | Config behind concentration limits |
| F22 | Claims → appetite learning | Needs claims partnership |
| F23 | Treaty / portfolio brain | Capital sponsor + modelling partner |

### F — Out of scope

| ID | Capability |
| --- | --- |
| F24 | Native continuous ASM / Control clone |

---

## Build implication

1. **Do not** rebuild Gap board or Guideline matrix as separate screens.  
2. **Do** thin enhancements on Evidence + Extracted fields.  
3. **Do** design and build Contingency as the lead net-new v1 feature, plus DECIDE-01 note, accumulation alert, and IR status.  
4. Moonshots get concept wireframes only until partners/sponsors land.
