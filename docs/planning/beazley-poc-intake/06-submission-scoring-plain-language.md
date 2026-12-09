# Cyber UW — How Submissions Are Scored

*A plain-language guide to the Submission Score: what it is, how it is built, and what it means.*

| Detail | Value |
| --- | --- |
| Audience | Business, QA, and developers — no deep actuarial background assumed |
| Purpose | Explain how the tool evaluates and scores a cyber submission, end to end |
| Coverage | Economics · Control Posture · Loss Experience |
| Example fixtures | Brightcare Digital Health (ideal) · Harborline Hospitality / Beazley F00657 (scrubbed) |
| Status | Draft — for PoC handoff |

---

## 1. What the Submission Score Is

The tool reads the submission package, checks key details against appetite rules, and produces a single **Submission Score out of 100** that shows how well the file fits cyber appetite.

The tool does **not** issue a final accept or decline. It scores and surfaces the information; the underwriter decides.

The score is built in three layers from the bottom up:

1. **Individual metrics** — values such as MFA posture, backup testing, or prior claims are compared to a target range and assigned **Tier 1 (Strong)**, **Tier 2 (Acceptable)**, or **Tier 3 (Weak)**, then converted to points.
2. **Categories** — related metrics are grouped into three categories — **Economics**, **Control Posture**, and **Loss Experience** — each scored out of 100.
3. **Submission Score** — the three category scores combine with equal weight into one overall score out of 100.

---

## 2. How a Submission Moves Through the Tool

Every submission follows the same path:

1. Documents arrive (application, InfoSec pack, IRP, loss runs, broker correspondence).
2. The tool classifies and extracts key fields (insured, sector, revenue, limits, control answers, loss history).
3. A basic completeness check runs. If must-have documents or fields are missing, affirmative scoring is withheld and the package stays on intake.
4. Extracted values are checked against tier rules and given points.
5. Metric points roll into the three category scores.
6. Categories combine into the Submission Score.
7. Enrichment (security rating / external findings) is shown alongside — it does **not** replace the document score.
8. The underwriter sees the score, breakdown, Ideal vs Detected conflicts, and decides Approve / Refer / Decline.

*The tool never issues a final accept or decline. It scores and surfaces the information; the underwriter decides.*

---

## 3. The Example Submissions

### 3.1 Brightcare Digital Health (ideal / quote-ready)

| Field | Value |
| --- | --- |
| Insured name | Brightcare Digital Health, Inc. |
| Line of business | Cyber |
| Industry class | Healthcare SaaS / care coordination |
| Form | CYB-14102-style application (ideal intake) |
| Employees | ~420 |
| Annual revenue | $128,000,000 |
| Aggregate limit / retention | $5,000,000 / $100,000 |
| Effective | 2026-10-01 · 12 months |
| Card data (PCI) | No — PCI section N/A |
| PHI / records | Yes · ~2.1M covered lives band |
| MFA (admin / remote / email) | Yes |
| EDR | Yes (e.g. CrowdStrike ≥98%) |
| Backups + restore test | Yes — daily; restore within 90 days |
| IR / DR tested | Yes |
| Loss history (3 years) | No disruption, breach, extortion, or privacy claim |
| Known circumstance | No |

### 3.2 Harborline Hospitality (Beazley F00657 scrubbed)

| Field | Value |
| --- | --- |
| Insured name | Harborline Hospitality Group, LLC |
| Line of business | Cyber |
| Industry class | Restaurant Management |
| Form | Beazley F00657 / 0 2023 ed. · Cyber Application $250M+ |
| Employees | 7,204 |
| Revenue (recent / projected) | $745,003,406 / $823,000,000 |
| PCI records | 1,500,000 |
| PHI / PII records | 3,186 / 7,500 |
| MFA remote + webmail | Yes |
| Domain Admin hygiene (Q9b/c) | No / No |
| EDR / MDR | Sophos / Sophos |
| EPP | Not deployed |
| Backups + restore | Weekly/daily · quarterly restore · offline copy Yes |
| IR plan | Yes |
| RDP / remote tools exposed to internet (Q26) | Yes |
| High-risk activities (Q5) | No |
| Loss / circumstance (Q37–38) | All No (clean 5-year lookback) |

---

## 4. How a Single Metric Is Scored

Every metric uses the same three steps:

1. **Compare** the extracted value against the tier ranges for Cyber (and industry class where noted).
2. **Assign a tier** — Tier 1 Strong, Tier 2 Acceptable, or Tier 3 Weak. If the value does not map cleanly, default to **Tier 2** so the file is not penalized for a data gap.
3. **Convert to points** using the fixed scale below.

| Tier | Rating | Points | What it means |
| --- | --- | --- | --- |
| Tier 1 | Strong | 20 | Within or above target — positive signal |
| Tier 2 | Acceptable | 10 | Acceptable but not most favourable — neutral signal |
| Tier 3 | Weak | 0 | Outside acceptable range — reduces the overall score |

---

## 5. The Three Scoring Categories

### 5.1 Economics

Economics checks whether the deal’s structure and desk fit meet return / appetite expectations.

#### Metric: Coverage adequacy (limit vs modeled exposure)

What it checks: whether the requested aggregate covers stacked worst-case exposure from the package.

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | Coverage ratio ≥ 1.0 (aggregate meets or exceeds worst-case) |
| Tier 2 — Acceptable | Coverage ratio 0.70–0.99 (tight) |
| Tier 3 — Weak | Coverage ratio &lt; 0.70, or ineligible organization |

**Applied to Brightcare:** Ideal control floors keep modeled exposure inside a $5M aggregate → Tier 1 → **20 of 20**.

**Applied to Harborline:** Large PCI inventory + control gaps can push worst-case up; treat as Tier 2 until desk model confirms → **10 of 20** (default if still pending).

#### Metric: Appetite fit

What it checks: whether hard / soft appetite rules fire on the extracted package.

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | Within Appetite (no refer/decline rule) |
| Tier 2 — Acceptable | Refer (at least one escalation rule) |
| Tier 3 — Weak | Decline (hard rule or incomplete package) |

**Applied to Brightcare:** Clears MFA / EDR / backup / IR / clean loss floors → Tier 1 → **20 of 20**.

**Applied to Harborline:** Internet-exposed RDP + Domain Admin hygiene gaps → Refer → Tier 2 → **10 of 20**.

#### Metric: Rate / premium stub sanity

What it checks: stub rate per million of limit against the triage floor ($15,000).

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | Rate per $M ≥ $15,000 floor |
| Tier 2 — Acceptable | Rate pending confirmation, or at the floor boundary |
| Tier 3 — Weak | Rate per $M below $15,000 floor |

**Applied to Brightcare:** Stub premium = limit × 1.2% → rate per $M = $12,000 → below floor → Tier 3 → **0 of 20** *(flags pricing confirmation — same pattern as “RoL pending” in the sample guide)*.

**Applied to Harborline:** Same stub method until pricing confirmed → Tier 2 default if unconfirmed → **10 of 20**.

**Economics category (Brightcare):** 20 + 20 + 0 = **40 of 60** → (40 ÷ 60) × 100 = **67 / 100**.

**Economics category (Harborline):** 10 + 10 + 10 = **30 of 60** → **50 / 100**.

---

### 5.2 Control Posture (Risk Attributes)

Control Posture checks whether attested technical controls meet cyber floors — and whether Ideal vs Detected stays aligned.

| Metric | What it checks | Tier 1 (Strong) | Tier 2 (Acceptable) | Tier 3 (Weak) |
| --- | --- | --- | --- | --- |
| MFA & privileged access | MFA on remote / email / privileged paths; Domain Admin hygiene | MFA Yes on remote + email **and** Domain Admin restricted (or N/A) | MFA Yes but privileged hygiene incomplete / partial evidence | MFA No, contradicted, or Domain Admin unrestricted **and** weak passwords |
| Endpoint & remote exposure | EDR/EPP present; no internet-exposed RDP/remote tools | EDR deployed; EPP present or accepted compensating control; RDP **not** internet-exposed | EDR present, EPP missing or partial; no confirmed open RDP | No EDR, or RDP/remote tools exposed to the internet |
| Resilience (backup / IR) | Backups automated + tested; IR/DR plan tested | Daily/weekly backups + restore ≤ quarterly; IR tested | Backups present; restore or IR evidence thin | No tested backups / IR, or restore Unknown |

**Applied to Brightcare**

| Metric | Extracted value | Tier | Points |
| --- | --- | --- | --- |
| MFA & privileged access | MFA Yes on Q7h–j | Tier 1 | 20 |
| Endpoint & remote exposure | EDR Yes; VPN-limited remote | Tier 1 | 20 |
| Resilience | Daily backups; restore ≤90d; IR tested | Tier 1 | 20 |

Control Posture: **60 of 60** → **100 / 100**.

**Applied to Harborline**

| Metric | Extracted value | Tier | Points |
| --- | --- | --- | --- |
| MFA & privileged access | MFA remote/email Yes; Domain Admin Q9b/c = No | Tier 2 | 10 |
| Endpoint & remote exposure | Sophos EDR Yes; EPP not deployed; **Q26 RDP exposed = Yes** | Tier 3 | 0 |
| Resilience | Weekly/daily backups; quarterly restore; IR Yes | Tier 1 | 20 |

Control Posture: **30 of 60** → **50 / 100**.

---

### 5.3 Loss Experience

Loss Experience measures how much the account has claimed or disclosed relative to cyber appetite.

#### Metric: Prior incidents / claims lookback

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | No disruption, breach, extortion, or privacy claim in lookback (Brightcare 3y / Beazley 5y) |
| Tier 2 — Acceptable | Minor closed matters below severity threshold, fully disclosed |
| Tier 3 — Weak | Material breach, extortion, or privacy litigation in lookback |

**Brightcare:** Q16 = No → Tier 1 → **20 of 20**.  
**Harborline:** Q38a–d all No → Tier 1 → **20 of 20**.

#### Metric: Known circumstances

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | No known circumstance that could give rise to a claim |
| Tier 2 — Acceptable | Circumstance disclosed with clear remediation narrative |
| Tier 3 — Weak | Undisclosed or poorly documented circumstance |

**Brightcare:** Q17 = No → Tier 1 → **20 of 20**.  
**Harborline:** Q37 = No → Tier 1 → **20 of 20**.

#### Metric: Extortion / ransomware specifically

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | No actual or attempted extortion / ransomware in lookback |
| Tier 2 — Acceptable | Attempted only; contained; no payment / low residual |
| Tier 3 — Weak | Paid ransom or material extortion event |

**Brightcare:** Clean → Tier 1 → **20 of 20**.  
**Harborline:** Q38d = No → Tier 1 → **20 of 20**.

**Loss Experience (both):** **60 of 60** → **100 / 100**.

*A clean claims record is the strongest shared signal between these two fixtures.*

---

## 6. From Category Scores to the Submission Score

Once the three categories are scored, they combine in equal measure:

| Category | Weight |
| --- | --- |
| Economics | 33.3% |
| Control Posture | 33.3% |
| Loss Experience | 33.3% |

**Submission Score** = (Economics + Control Posture + Loss Experience) ÷ 3

### Brightcare

| Category | Score | What drove it |
| --- | --- | --- |
| Economics | 67 / 100 | Appetite and adequacy strong; stub rate below floor flags pricing confirmation |
| Control Posture | 100 / 100 | MFA, EDR, backups, IR all clear Ideal floors |
| Loss Experience | 100 / 100 | Clean three-year loss and circumstance answers |

(67 × 0.333) + (100 × 0.333) + (100 × 0.333) ≈ **89 out of 100**.

*Brightcare reads as quote-ready on controls and loss, with pricing confirmation as the main Economics follow-up.*

### Harborline (Beazley scrubbed)

| Category | Score | What drove it |
| --- | --- | --- |
| Economics | 50 / 100 | Refer appetite; adequacy/rate still desk-sensitive at $250M+ scale |
| Control Posture | 50 / 100 | Domain Admin weak; internet-exposed RDP is Tier 3 |
| Loss Experience | 100 / 100 | Clean five-year claims / circumstance answers |

(50 × 0.333) + (50 × 0.333) + (100 × 0.333) ≈ **67 out of 100**.

*Harborline is held back by control posture (especially Q26 and Q9b/c), not by loss history. An underwriter would likely Refer and request remediation evidence.*

---

## 7. End-to-End Example (Brightcare)

1. Broker package lands with cyber application + exhibits.
2. Tool extracts firmographics, Q1–19 control answers, limits, and loss answers.
3. Completeness ≥ 80% and required docs present → scoring unlocked.
4. Metrics tiered: Loss all Tier 1; Controls all Tier 1; Economics mixed (rate floor).
5. Categories: Economics 67 · Control Posture 100 · Loss Experience 100.
6. Submission Score ≈ **89 / 100**.
7. Enrichment (simulated security rating) shown beside Ideal vs Detected — no MFA/EDR contradiction on the ideal path.
8. Underwriter sees score + breakdown and chooses Approve / Refer / Decline.

**Harborline contrast:** same path, but Control Posture drops on RDP exposure and Domain Admin hygiene → Submission Score ≈ **67 / 100** → typical desk action **Refer**.

---

## 8. Quick Reference

### Scoring structure

| Level | What it is | How it is calculated |
| --- | --- | --- |
| Metric | One data point from the submission | Compare to tier ranges → Tier 1 = 20 · Tier 2 = 10 · Tier 3 = 0 · unmatched → Tier 2 |
| Category | Group of 3 related metrics (max 60 raw points) | (Raw points ÷ 60) × 100 |
| Submission Score | Overall result | (Economics + Control Posture + Loss Experience) ÷ 3 |

### Categories and metrics

| Category | Metrics included |
| --- | --- |
| Economics | Coverage adequacy · Appetite fit · Rate / premium stub sanity |
| Control Posture | MFA & privileged access · Endpoint & remote exposure · Resilience (backup / IR) |
| Loss Experience | Prior incidents lookback · Known circumstances · Extortion / ransomware |

### Tier definitions

| Tier | Label | Points | Meaning |
| --- | --- | --- | --- |
| 1 | Strong | 20 | Within or above target — positive signal |
| 2 | Acceptable | 10 | Acceptable but not most favourable — neutral |
| 3 | Weak | 0 | Outside acceptable range — reduces the score |

### How this maps to today’s UI cards (for developers)

| Plain-language output | Closest UI measure today | Notes |
| --- | --- | --- |
| Control Posture category | Control Effectiveness 0–100 | UI uses continuous gap formula; tiers above are the stakeholder view of the same floors |
| Economics → Appetite fit | Appetite Result 100 / 55 / 20 | Direct map: Within / Refer / Decline |
| Loss Experience | Loss triage findings + ALE loss inputs | Clean loss keeps ARO down |
| Submission Score | Composite for handoff / PoC narrative | Implement as equal-weight average of the three category scores for this PoC guide |
| Enrichment rating 250–900 | BitSight-style panel | Shown beside the score — does not replace it |

---

## 9. Sources

- Brightcare answers: `intakeSheetPreview.ts` / ideal intake workbook  
- Harborline answers: `02-scrubbed-generic-submission.md`  
- Live UI formulas (continuous): `05-intake-to-enrichment-scoring-pathway.xlsx`  
- Beazley control rules: `03-dev-handoff-control-risk-external-rules.md`
