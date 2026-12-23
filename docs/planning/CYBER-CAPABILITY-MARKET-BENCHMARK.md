# Gartner-Style Market Report: Cyber Insurance Technology Capabilities

**Strategic market brief · Not an official Gartner report**  
**Scope:** Seven capability areas from the vendor map, benchmarked against Cyber UW (Birlasoft Decision Workbench)  
**Date:** November 2026  
**Sources:** Public vendor materials + Cyber UW product/code inspection (no proprietary Gartner data)

---

## Executive Summary

- The cyber insurance tech stack has split into four layers: (1) InsurSec MGAs that sell policy + security ops, (2) security-rating feeds, (3) catastrophe / CRQ modelers, and (4) underwriting workflow orchestrators. Buyers reward soft-market speed without silent control concessions.
- **CyberCube** and **Guidewire Cyence** dominate exposure modeling and portfolio/ERM. **Bitsight**, **SecurityScorecard**, and **Black Kite** own continuous external posture. **Coalition** (Control), **At-Bay** (Stance), and **Resilience** own the insurance-plus-security loop including IR servicing. **CrowdStrike / Unit42 / Mandiant** remain panel partners, not UW platforms.
- **Cyber UW** is strongest where peers are weakest as *neutral* platforms: staged broker intake, evidence verification, HITL decide with mandatory override rationale, and audit → PAS handoff.
- Risk scoring and ALE/PML in Cyber UW are illustrative (demo). Continuous monitoring and IR are correctly out of scope as *products*.
- **1–3 year base case:** premiums soft; cyber-insurance technology and services still grow. Attractive segment for us = carrier/MGA desks needing a white-label decision spine that consumes Bitsight/Cyence/Cytora-class feeds — not SME direct InsurSec.
- **Core positioning rule:** Do not become the next Coalition or the next CyberCube. Own the HITL decision orchestrator (gap + appetite + audit + PAS); partner for ratings, continuous monitoring, and catastrophe modeling.
- **Top build order:** Gap board + contingency/RFI loop + guideline matrix + remount book accumulation alert + DECIDE-01 broker note. Do not rebuild scanners or cat engines.

---

## 1. Market Overview

### Market definition

Cyber insurance technology for underwriting and portfolio risk — spanning submission intake, risk selection/pricing support, external security ratings, financial exposure modeling, post-bind monitoring, incident servicing, and book accumulation — sold to insurers, reinsurers, MGAs, and brokers.

### Current state

- Desks typically run **two or more** of: external signal provider + catastrophe model + (optional) MGA telemetry.
- Soft market pressure rewards **quote speed** and punishes **silent control concessions**.
- Technology and services spend (ratings, modeling, Active Insurance tooling) is growing faster than some estimates of cyber GWP growth (directional public signal: Bitsight reported strong growth in its cyber insurance business even while some market views of premiums are flat-to-soft).

### Demand drivers

- Scan-backed underwriting (application vs external posture)
- Bind-time accumulation / marginal risk for capital conversations
- Throughput: automated intake + guideline validation
- Explainable overrides and audit for soft-market discipline
- Post-bind monitoring and IR panels for claims prevention/servicing (usually via InsurSec or security vendors)

### Adoption stage

- **Mature / table stakes:** security ratings in UW, broker portals for SME InsurSec
- **Scaling:** Active Insurance (pre-bind contingencies + continuous monitor), CRQ/portfolio EP curves
- **Emerging for mid desks:** marginal risk at bind, multi-vendor signal consensus in one workbench
- **Horizon 3:** continuous posture → claims/IR learning loops inside the UW system of record

### Customer segments

| Segment | Needs | Fit for Cyber UW |
| --- | --- | --- |
| SME via InsurSec MGA | Fast quote + free/cheap security tooling | Poor as primary GTM (compete with Coalition/At-Bay) |
| Mid MGA / program admin | White-label spine, appetite config, PAS | **Strong** |
| Carrier cyber desk | HITL audit, partner adapters, accumulation stub | **Strong** |
| Reinsurance / ERM | CAT models, CRIMZON, treaty what-if | Partner (CyberCube/Cyence/Kovrr), not rebuild |
| Broker | Transparency, contingencies, speed | Secondary beneficiary of our broker note / RFI UX |

### Macro trends shaping the market

- Soft-market speed vs underwriting discipline
- Vendor-stack trichotomy (ratings + cat + workflow)
- Consolidation of InsurSec UX into carriers (e.g. Corvus → Travelers pattern)
- Regulatory / reinsurance pressure for accumulation disclosure

---

## 2. Market Segmentation

| Dimension | Segments | Notes |
| --- | --- | --- |
| Buyer size | SMB / mid-market / large enterprise insureds | InsurSec owns SMB UX; modeling matters more at mid+ |
| Buyer type | Carrier, MGA, reinsurer, broker | Our ICP: carrier/MGA desk |
| Product category | Ratings, CRQ/CAT, InsurSec platform, UW orchestrator | We are category 4 |
| Pricing model | Seat/subscription, usage API, bundled with policy | Orchestrator should attach to PAS/program, not “another seat” alone |
| Use case | Bind selection, pricing support, portfolio capital, claims prevention | We win on bind selection + audit; partner elsewhere |
| Maturity | Form-only → scan-backed → Active Insurance → portfolio-aware | Market moving rightward |

---

## 3. Key Players and Vendor Landscape

| Vendor | Category | Strengths | Weaknesses | Strategic outlook |
| --- | --- | --- | --- | --- |
| CyberCube | Market Leader · Modeling | Account + Portfolio Manager; Marginal Risk; CyberConnect APIs; growth capital signal | Not a full Ops/HITL desk; needs host workflow | Deepen capital/UW integration; remain modeling brain |
| Guidewire Cyence | Market Leader · Modeling | Company + portfolio EP/PML; 40+ exposure signals; Guidewire distribution | Heavy for mid MGAs; limited public API clarity | Stickier via Guidewire cloud; ERM + pricing |
| Coalition | Leader · InsurSec | Full lifecycle; Control contingencies; Active Data Graph | Competes as capacity provider — not a sell-to peer for carriers | Expand Active Insurance; own SME mindshare |
| At-Bay | InsurSec MGA | Stance platform + MDR packages; broker-speed quotes | Closed stack; limited white-label for other carriers | Defend SME; deepen InsurSec bundling |
| Corvus (Travelers) | InsurSec / Carrier UW | Risk Navigator: auto intake, guideline validation, GenAI classify | Inside carrier stack; not a neutral sell | Further embed in Travelers UW |
| Resilience | InsurSec MGA | Risk Ops Center + AttackIQ BAS; policy + services | Closed stack | Defend SME services bundle |
| Bitsight | Challenger · Ratings | Cyber Insurance product; ratings↔claims correlations; portfolio scan | Not UW workflow; score ≠ coverage decision alone | Push insurance SKUs; API into desks |
| SecurityScorecard | Challenger · Ratings | Ratings + CRQ + Nth-party; common insured/broker/UW view | Not full HITL desk | Continuous portfolio + insurance SKUs |
| Black Kite | Niche · Ratings/TPRM | RSI ransomware index; Open FAIR $; Nth-party breach alerting | Not UW Ops | Insurance + TPRM expansion |
| Kovrr | Niche · CRQ/Cat | 100k+ event catalog; CRIMZON; silent cyber on P&C | Less broker/Ops desk UX | Reinsurance + accumulation standards |
| CrowdStrike / Unit42 / Mandiant | Niche · IR | Breach response depth | No UW platform | Stay on panels; optional status integrations |
| **Cyber UW (Ours)** | Emerging · Orchestrator | Explainable HITL stages; attest-vs-signal path; PAS handoff; vendor-neutral | Mocks today; portfolio/monitoring thin; some marketed features unmounted | Win desks as white-label spine; partner ratings + CAT |

---

## 4. Competitive Dynamics

| Factor | Assessment |
| --- | --- |
| Barriers to entry | High for modelers (data lakes + loss calibration); high for InsurSec (capacity + claims panel); medium for orchestrators (PAS + appetite config + trust) |
| Switching costs | High for cat models embedded in capital; medium for ratings; lower for workflow if audit/dossier ports cleanly |
| Pricing pressure | Soft GWP → IT budget pressure; standalone seats harder; attach to PAS/program factory |
| Differentiation | Scan-backed apps, bind-time marginal risk, contingency remediation loops, explainable overrides |
| Consolidation | Carrier absorption of InsurSec UX; modeling stays specialized |
| Ecosystem effects | Desks already buy 2+ vendors → neutral orchestrators benefit |
| Customer lock-in | Strongest around capital models and InsurSec policy relationship |
| Threat of substitutes | Cytora-class intake commoditizes OCR alone; InsurSec free tooling starves SME workflow spend; spreadsheets + BitSight still common |

---

## 5. Capability Benchmark: Competitors vs Cyber UW

**Score legend:** Strong = production depth · Partial = meaningful but incomplete · Weak = thin/adjacent · Absent = not in product  
**Note:** Synthesis from public materials + Cyber UW inspection — not audited certifications.

### 5.1 Ours vs best peer (summary)

| Area | Ours | Best peer example | Gap implication |
| --- | --- | --- | --- |
| Submission & Broker Intake | Strong | Coalition, Corvus, At-Bay | Defend; add guideline auto-validate + contingency loop |
| Underwriting Workbench | Strong | Coalition, Corvus, CyberCube Account Manager | Defend HITL/audit; remount Gap board |
| Risk Scoring | Partial | Bitsight, SSC, Black Kite, CyberCube | Partner feeds; keep explainable appetite rules |
| Exposure Modeling | Partial | CyberCube, Cyence, Kovrr | Illustrative ALE OK; live PML via partner |
| Continuous Monitoring | Absent | Coalition Control, SSC, Bitsight | Correct out-of-scope; webhook flags later |
| Incident Response & Servicing | Absent | Coalition, At-Bay, CrowdStrike panel | Status-on-file only; never build IR product |
| Portfolio Management | Weak | CyberCube Portfolio Manager, Cyence, Kovrr | Remount Insights stub; partner for CAT |

### 5.2 Coverage scale (0–3)

| Area | Cyber UW | Best peer (scale) |
| --- | --- | --- |
| Submission & Broker Intake | 3 (Strong) | 3 |
| Underwriting Workbench | 3 (Strong) | 3 |
| Risk Scoring | 2 (Partial) | 3 |
| Exposure Modeling | 2 (Partial) | 3 |
| Continuous Monitoring | 0 (Absent) | 3 |
| Incident Response & Servicing | 0 (Absent) | 3 |
| Portfolio Management | 1 (Weak) | 3 |

*Scale: Absent=0, Weak=1, Partial=2, Strong=3*

### 5.3 Vendor × area matrix

| Vendor | Intake | Workbench | Risk Scoring | Exposure | Monitoring | IR & Servicing | Portfolio |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cyber UW (Ours) | Strong | Strong | Partial | Partial | Absent | Absent | Weak |
| CyberCube | Partial | Partial | Strong | Strong | Weak | Absent | Strong |
| Guidewire Cyence | Weak | Partial | Strong | Strong | Weak | Absent | Strong |
| Coalition | Strong | Strong | Strong | Partial | Strong | Strong | Partial |
| At-Bay | Strong | Partial | Strong | Weak | Strong | Strong | Weak |
| Corvus (Travelers) | Strong | Strong | Strong | Partial | Partial | Partial | Partial |
| Resilience | Partial | Partial | Partial | Weak | Strong | Strong | Weak |
| Bitsight | Absent | Partial | Strong | Weak | Strong | Absent | Partial |
| SecurityScorecard | Absent | Partial | Strong | Partial | Strong | Partial | Partial |
| Black Kite | Absent | Partial | Strong | Partial | Strong | Weak | Partial |
| Kovrr | Absent | Weak | Partial | Strong | Partial | Absent | Strong |
| CrowdStrike / Unit42 / Mandiant | Absent | Absent | Weak | Absent | Partial | Strong | Absent |

### 5.4 What Cyber UW does today (product truth)

- **Strong:** Manage Submissions / broker forms, staged case journey, evidence verification, HITL Approve/Refer/Decline with override rationale, authority checks, audit trail, mock PAS sync.
- **Partial:** Deterministic explainable risk/appetite scores; illustrative ALE/PML; simulated Bitsight / Cyence / Cytora enrichment.
- **Weak / Absent:** Live continuous monitoring; IR product; remounted portfolio Insights (code exists but largely unmounted); true catastrophe/marginal risk.

**Explicit non-goals (aligned with roadmap):** taking insurance risk; rebuilding BitSight or CyberCube; bound-premium engine; continuous telemetry product; IR panel product.

---

## 6. Forecast: 1–3 Years

| Scenario | Assumptions | Likely outcome | Confidence |
| --- | --- | --- | --- |
| Base case | Soft market persists; premiums flat-to-down; tech/services grow faster than GWP | Orchestrators + ratings adapters win carrier/MGA desks; InsurSec MGAs keep SME share; modeling spend holds for capital | Medium–High |
| Optimistic | One large systemic event re-prices risk; regulators push accumulation disclosure; API ecosystems mature | CyberCube/Cyence/Kovrr deepen; desks demand bind-time marginal risk; our accumulation stub becomes table stakes | Medium |
| Pessimistic | Further rate compression; carriers cut vendor seats; InsurSec MGAs bundle free tooling | Standalone workbench hard to sell; only white-label PAS-adjacent + gap/audit differentiators survive | Medium |

### Indicators to watch

- Carrier RFP language: “marginal risk,” “scan-backed application,” “PAS dossier”
- Pricing of Bitsight/SSC insurance SKUs vs free InsurSec tooling
- Whether mid MGAs license CyberCube Account Manager vs spreadsheet accumulation
- Win/loss: Cytora-only intake vs cyber gap spine deals

---

## 7. Opportunities

| Audience | Opportunity | Why it exists | Required to capture |
| --- | --- | --- | --- |
| Cyber UW / incumbents building desks | White-label Horizon-2 orchestrator | Desks buy ratings+CAT but lack one explainable decision record | Finish demo spines; Gap board; partner adapters |
| Startups | Thin adapters + contingency RFI UX | Soft market needs remediate loops without new capacity | Deep PAS/broker CRM integrations |
| Investors | Modeling + ratings still grow in soft GWP | Tech outgrowing premium in public signals | Prefer data moats over form copilots |
| Enterprise buyers (carriers/MGAs) | Soft-market discipline tooling | Override audit + early RFI protects loss ratio | Configurable appetite; HITL gates |
| Service providers / SIs | Program factory implementations | Multi-tenant appetite + PAS adapters | Cyber UW white-label + config |

---

## 8. Risks and Constraints

| Risk | Implication for Cyber UW |
| --- | --- |
| Demo/mock gap vs live vendor APIs | Buyers probe Bitsight “truth” — plan live adapters carefully |
| Scope creep into monitoring/IR | Destroys positioning and burn; compete with wrong peers |
| Intake commoditization | Cytora/Corvus-like OCR alone is not differentiation |
| Margin / IT budget pressure | Must attach to PAS/program factory, not another orphan seat |
| Unmounted Gap/Insights vs marketing | “Vapor feature” risk against videos and one-pagers |
| Regulatory / accumulation expectations | Stub may become insufficient; partner CAT sooner |
| Macro soft market | Longer sales cycles; prove throughput + discipline ROI |

---

## 9. Emerging Trends

| Trend | What is happening | Why it matters | Who benefits | Who is threatened |
| --- | --- | --- | --- | --- |
| Active Insurance | Pre-bind contingencies + post-bind monitor | Expected SME UX | Coalition, At-Bay | Form-only MGAs; workflow tools without partner hooks |
| Marginal risk at UW | Account EL insufficient; CAT load at bind | Capital conversation moves to UW | CyberCube, Cyence, capital teams | UW tools without portfolio context |
| Ratings ↔ claims validation | Scan-backed apps demanded | Credibility of selection | Bitsight, SSC, Black Kite + orchestrators that cite them | Questionnaire-only selection |
| Agentic intake (not chat-on-form) | Auto intake + guideline check | Throughput | Workflow AI + Horizon-2 orchestrators | Horizon-1 copilots as the whole product |
| Vendor-stack trichotomy | Desks run ratings + cat + optional MGA telemetry | Neutral hosts win | Orchestrators (us) | Vendors trying to own the full desk UI alone |
| IR as panel, not platform | Claims route to IR pure-plays | Don’t rebuild IR | IR firms + insurers with panel UX | Building IR inside UW tools |

---

## 10. Feature List: What We Should Learn, Why, and System Fit

### Architecture rule (non-negotiable)

Integrate BitSight / CyberCube-class tools — **do not rebuild them**. Do not sell “next Coalition.” Own **gap + appetite + book watch + PAS**.

### Prioritized learnings

| Priority | Feature to learn | Learn from | Why | Fit into Cyber UW | Stance |
| --- | --- | --- | --- | --- | --- |
| P0 | Attest-vs-signal Gap board (Ideal vs Detected) | Coalition Control contingencies; Corvus subjectivities; Bitsight app validation | Credibility wedge vs form-only UW | Revive M6 Gap board in Evidence Validation; resolve/refer before Proceed (STAGE-05) | Win — own this |
| P0 | Pre-bind contingency → remediate → rescan loop | Coalition Pre-Bind Control | Turns decline/refer into guided broker path without relaxing appetite | Extend referral/RFI: contingency list, chase hub, re-enrichment trigger | Win — orchestrate |
| P0 | Guideline validation at intake (instant pass/fail) | Corvus Risk Navigator GenAI intake | Cuts manual matrix cross-check | Surface `cyberTriageRules` as live guideline matrix with cite-back | Parity → Win |
| P1 | Marginal / book impact at bind time | CyberCube Marginal Risk; Cyence portfolio EP | Account-good ≠ book-good | Remount Insights accumulation; M16 book CSV alert; partner for true CAT load | Partner + stub |
| P1 | Multi-vendor signal consensus with conflict cards | Bitsight + SSC + Black Kite desks run 2+ | Buyers already stack ratings | Keep Bitsight/Cyence/Cytora tabs; add SSC/Black Kite adapters; conflict → Evidence Validation | Partner — expand adapters |
| P1 | Explainable financial loss by coverage (privacy/BI/extortion) | Cyence scenarios; Kovrr coverage AAL; our ALE demo | Pricing adequacy needs $ narratives | Keep ALE/PML illustrative; wire Cyence as source of truth when live | Partner for actuarial; own UX |
| P1 | DECIDE-01 four-part broker note | Corvus broker transparency; our user research | Warranty clashes and “where loss pays” kill renewals | Ship on HitlDecisionPanel; broker-safe dossier export (M14) | Win — unique |
| P2 | Post-bind posture drift alerts (read-only) | Coalition Control; SSC continuous; Bitsight portfolio | Claims prevention sells renewals | Moon X1: partner webhook → case flag → referral; do not build scanners | Partner — consume |
| P2 | IR panel status on the file (not IR product) | CrowdStrike / Unit42 / Mandiant panels | UW needs named firm + retainer status | Seed: required panel / insured choice / not in file | Thin status — out of IR |
| P2 | CRIMZON / tech-stack concentration zones | Kovrr CRIMZON; Black Kite Nth-party; CyberCube SPoF | Silent + affirmative aggregation is the reinsurance ask | platformCards / vendor bookCount → zone caps UI; treaty what-if = moon | Stub now; partner later |

### System fit map (where code should change)

| System surface | Put the learning here | Avoid |
| --- | --- | --- |
| Manage Submissions + Intake | Guideline matrix; completeness; contingency RFIs | Rebuilding scanner telemetry |
| Evidence Validation | Gap board Ideal vs Detected; conflict cards across vendors | Auto-bind without HITL |
| Enrichment (consent tabs) | Bitsight + Cyence + Cytora (+ SSC/Black Kite adapters) | Single proprietary score as truth |
| Risk Analysis / ALE charts | Coverage $ narrative UX; cite partner PML | Claiming live actuarial engine |
| Decision + Audit + PAS | DECIDE-01 broker note; authority; dossier export | Silent appetite exceptions |
| Reports / Insights (remount) | Vendor accumulation alert; sector × decision | Full treaty CAT without partner model |
| Case header / IR seed | Named IR firm + retainer flag | Incident-response product panel |

### Recommended delivery sequence (next ~2 quarters of product truth)

1. Gap board + STAGE Proceed gating  
2. Contingency / RFI remediate loop  
3. Live guideline validation UX on triage rules  
4. Remount portfolio Insights stub + M16 alert  
5. DECIDE-01 broker note  
6. Extra rating adapters (SSC / Black Kite)  
7. IR status seed  
8. Monitoring webhooks only after partner contract  

---

## 11. Strategic Insights

1. **Where the market is moving:** From point-in-time forms to scan-backed, contingency-driven, portfolio-aware underwriting — with IR and continuous protect staying with InsurSec/security vendors.
2. **Most attractive segment for us:** Mid-to-large carrier/MGA cyber desks and program administrators needing configurable appetite + audit — not SME D2C.
3. **Best-positioned player type:** Vendor-neutral orchestrator with HITL cite-back and PAS adapters.
4. **Mistakes to avoid:** Rebuilding CyberCube; selling as Coalition; shipping chat-only copilots; claiming ALE as actuarial truth; leaving Gap board unmounted while marketing it.
5. **What we should do:** Finish demo spines, mount Gap + Insights stubs, deepen partner adapters, productize DECIDE-01 — then price as program factory / decision workbench.

---

## 12. Known vs Estimated

| Claim type | Examples |
| --- | --- |
| Known / Publicly observable | Vendor product pages (CyberCube Portfolio/Account Manager, Cyence, Bitsight for Cyber Insurance, SSC insurance, Black Kite insurance, Coalition Control, At-Bay Stance, Corvus Risk Navigator, Kovrr CRIMZON); Cyber UW live stages and mocked Bitsight/Cyence/Cytora panels; prior COMPETITOR-RESEARCH positioning |
| Estimated / Inferred | Relative Strong/Partial/Weak scores; Bitsight insurance-business growth vs soft GWP; desk stacking of ratings+CAT; our competitive win/parity map |
| Speculative / Scenario-based | 1–3 year base/optimistic/pessimistic outcomes; consolidation pace; whether marginal-risk UX becomes table stakes for mid MGAs |

---

## Appendix A — How to paste into Microsoft Word

1. Open this file in any Markdown preview (VS Code, Cursor, GitHub) **or** copy the raw Markdown.
2. In Word: **Home → Paste** (or paste into Word Online).
3. If tables look messy: paste via **Paste Special → Keep Text Only**, then use Word’s **Insert → Table → Convert Text to Table** with `|` separators — or open the `.md` in [Pandoc](https://pandoc.org/) / VS Code “Markdown PDF” / Typora “Export → Word”.
4. Recommended Pandoc one-liner (if installed):

```bash
pandoc docs/planning/CYBER-CAPABILITY-MARKET-BENCHMARK.md -o Cyber-Capability-Market-Benchmark.docx
```

---

## Appendix B — Related internal docs

- Per-category deep dives: `docs/planning/capability-analysis/` (01–07 + README)
- Features PRD (import/develop): `docs/planning/FEATURES-PRD-COMPETITIVE-IMPORT.md`
- `docs/planning/COMPETITOR-RESEARCH.md`
- `.planning/REQUIREMENTS.md`
- Interactive canvas (optional): workspace canvases → `cyber-capability-market-benchmark.canvas.tsx`

---

*End of report. Refresh with primary win/loss interviews and live vendor demos before investment decisions.*
