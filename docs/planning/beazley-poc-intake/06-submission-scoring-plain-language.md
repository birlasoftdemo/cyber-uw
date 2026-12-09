# Harborline Hospitality — How This Submission Is Scored

*A plain-language guide to the Submission Score for the Harborline (Beazley F00657) PoC fixture: what it is, how it is built, and what it means.*

| Detail | Value |
| --- | --- |
| Audience | Business, QA, and developers — no deep actuarial background assumed |
| Purpose | Explain how the tool evaluates and scores **this** cyber submission, end to end |
| Coverage | Economics · Control Posture · Loss Experience |
| Example fixture | Harborline Hospitality Group, LLC (Beazley F00657 / 0 2023 ed. scrubbed) |
| Fixture ID | `BEAZ-POC-HOSP-250` |
| Status | Draft — for PoC handoff |

---

## 1. What the Submission Score Is

The tool reads the Harborline package, checks key details against appetite rules, and produces a single **Submission Score out of 100** that shows how well the file fits cyber appetite.

The tool does **not** issue a final accept or decline. It scores and surfaces the information; the underwriter decides.

The score is built in three layers from the bottom up:

1. **Individual metrics** — values such as MFA posture, RDP exposure, or prior claims are compared to a target range and assigned **Tier 1 (Strong)**, **Tier 2 (Acceptable)**, or **Tier 3 (Weak)**, then converted to points.
2. **Categories** — related metrics are grouped into three categories — **Economics**, **Control Posture**, and **Loss Experience** — each scored out of 100.
3. **Submission Score** — the three category scores combine with equal weight into one overall score out of 100.

---

## 2. How This Submission Moves Through the Tool

1. The Beazley Cyber Application $250M+ (F00657) and supporting docs arrive.
2. The tool classifies and extracts key fields (insured, sector, revenue, record counts, control answers Q5–Q38, loss history).
3. A basic completeness check runs. If must-have documents or fields are missing, affirmative scoring is withheld and the package stays on intake.
4. Extracted Harborline values are checked against tier rules and given points.
5. Metric points roll into the three category scores.
6. Categories combine into the Submission Score.
7. Enrichment (security rating / external findings) is shown alongside — Ideal vs Detected should highlight **Q26 RDP** and **Domain Admin Q9b/c** — enrichment does **not** replace the document score.
8. The underwriter sees the score, breakdown, and conflicts, then decides Approve / Refer / Decline.

*The tool never issues a final accept or decline. It scores and surfaces the information; the underwriter decides.*

---

## 3. The Example Submission

### Harborline Hospitality Group, LLC (Beazley F00657 scrubbed)

| Field | Value |
| --- | --- |
| Insured name | Harborline Hospitality Group, LLC |
| Line of business | Cyber |
| Industry class | Restaurant Management |
| Form | Beazley F00657 / 0 2023 ed. · Cyber Application $250M+ |
| Headquarters | 1000 Harborline Ave, Suite 200, Chicago, IL 60611 |
| Website | www.harborline-hospitality.example |
| NAICS | 722511 |
| Employees | 7,204 |
| Revenue (recent / projected) | $745,003,406 / $823,000,000 |
| Ops outside domiciled country | Yes · 1% |
| Significant changes next 12 months | No |
| Cybersecurity POC | Jordan Hale · Cybersecurity Manager |
| High-risk activities (Q5) | No |
| PCI / PHI / biometric / PII records (Q6) | 1,500,000 / 3,186 / 0 / 7,500 |
| MFA remote (Q7) / webmail (Q8) | Yes / Yes |
| Azure AD privileged MFA (Q9a) | We do not use AAD |
| Domain Admin DC-only (Q9b) / long passwords (Q9c) | No / No |
| Email screening (Q10) | Attachments, links, external tagging — all Yes |
| Phishing training (Q11) | ≥2× per year |
| Backups (Q12–15) | Weekly/daily · corp + cloud + offline · not syncing · restore quarterly+ |
| EPP / EDR / MDR (Q16) | EPP not deployed · Sophos · Sophos |
| SOC (Q17) | Yes, 24/7 |
| EOL software (Q18) | Yes · some segregated, some not |
| Firewall / hardened baseline / local admin (Q19–21) | Yes / Yes / No (ordinary users) |
| IR plan (Q22) | Yes |
| Patch / email hunting / macros (Q23–25) | Yes / Yes / Yes |
| RDP exposed to internet (Q26) | **Yes** |
| Payment cards (Q27) | Accepts Yes · P2PE Yes · card data on network No |
| Media (Q28–29) | Formal review Yes · attorney No · takedown Yes |
| Money transfer (Q30–31) | Anti-fraud training Yes · out-of-band Yes |
| OT controls (Q32–35) | N/A |
| M&A last 12 months (Q36) | No |
| Known circumstance (Q37) | No |
| Prior claims / notify / extortion 5y (Q38a–d) | All No |
| Loss runs (as of 3 Apr 2024) | 2 closed historical claims (**$0** paid); **no** claims notified on policies Jun 2018–Jun 2024 |

---

## 4. How a Single Metric Is Scored

Every metric uses the same three steps:

1. **Compare** the extracted Harborline value against the tier ranges for Cyber (hospitality / PCI class where noted).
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

Economics checks whether the deal’s structure and desk fit meet return / appetite expectations for this $250M+ hospitality file.

#### Metric: Coverage adequacy (limit vs modeled exposure)

What it checks: whether the requested aggregate covers stacked worst-case exposure from the package.

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | Coverage ratio ≥ 1.0 (aggregate meets or exceeds worst-case) |
| Tier 2 — Acceptable | Coverage ratio 0.70–0.99 (tight) |
| Tier 3 — Weak | Coverage ratio &lt; 0.70, or ineligible organization |

**Applied to Harborline:** Large PCI inventory (1.5M) plus control gaps make adequacy desk-sensitive at $250M+ scale. Treat as Tier 2 until the desk model confirms → **10 of 20**.

#### Metric: Appetite fit

What it checks: whether hard / soft appetite rules fire on the extracted package.

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | Within Appetite (no refer/decline rule) |
| Tier 2 — Acceptable | Refer (at least one escalation rule) |
| Tier 3 — Weak | Decline (hard rule or incomplete package) |

**Applied to Harborline:** Internet-exposed RDP (Q26) + Domain Admin hygiene gaps (Q9b/c) → **Refer** → Tier 2 → **10 of 20**.

#### Metric: Rate / premium stub sanity

What it checks: stub rate per million of limit against the triage floor ($15,000).

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | Rate per $M ≥ $15,000 floor |
| Tier 2 — Acceptable | Rate pending confirmation, or at the floor boundary |
| Tier 3 — Weak | Rate per $M below $15,000 floor |

**Applied to Harborline:** Pricing not confirmed on the scrubbed fixture → default Tier 2 → **10 of 20**.

**Economics category:** 10 + 10 + 10 = **30 of 60** → (30 ÷ 60) × 100 = **50 / 100**.

---

### 5.2 Control Posture (Risk Attributes)

Control Posture checks whether attested technical controls meet cyber floors — and whether Ideal vs Detected stays aligned.

| Metric | What it checks | Tier 1 (Strong) | Tier 2 (Acceptable) | Tier 3 (Weak) |
| --- | --- | --- | --- | --- |
| MFA & privileged access | MFA on remote / email / privileged paths; Domain Admin hygiene | MFA Yes on remote + email **and** Domain Admin restricted (or N/A) | MFA Yes but privileged hygiene incomplete / partial evidence | MFA No, contradicted, or Domain Admin unrestricted **and** weak passwords |
| Endpoint & remote exposure | EDR/EPP present; no internet-exposed RDP/remote tools | EDR deployed; EPP present or accepted compensating control; RDP **not** internet-exposed | EDR present, EPP missing or partial; no confirmed open RDP | No EDR, or RDP/remote tools exposed to the internet |
| Resilience (backup / IR) | Backups automated + tested; IR/DR plan tested | Daily/weekly backups + restore ≤ quarterly; IR tested | Backups present; restore or IR evidence thin | No tested backups / IR, or restore Unknown |

**Applied to Harborline**

| Metric | Extracted value | Tier | Points |
| --- | --- | --- | --- |
| MFA & privileged access | MFA remote/email Yes; Domain Admin Q9b/c = No | Tier 2 — Acceptable | 10 |
| Endpoint & remote exposure | Sophos EDR Yes; EPP not deployed; **Q26 RDP exposed = Yes** | Tier 3 — Weak | 0 |
| Resilience (backup / IR) | Weekly/daily backups; quarterly restore; IR Yes | Tier 1 — Strong | 20 |

**Control Posture:** 10 + 0 + 20 = **30 of 60** → **50 / 100**.

---

### 5.3 Loss Experience

Loss Experience measures how much the account has claimed relative to the cyber layer — using the **application (Q37–38)** and the **Beazley Loss Runs** (as of 3 Apr 2024). See `07-harborline-loss-runs-scrubbed.md`.

#### Metric: Aggregate loss (5-year lookback)

What it checks: total indemnity + defense paid in the review period, relative to a materiality bar (and alignment with Q38).

| Tier | Rule (Cyber · Harborline) |
| --- | --- |
| Tier 1 — Strong | No paid losses in the past 5 years (or paid losses &lt; 25% of a material threshold) |
| Tier 2 — Acceptable | Paid losses between 25% and 75% of the material threshold |
| Tier 3 — Weak | Paid losses exceed 75% of the material threshold |

**Applied to Harborline:** Loss runs show **$0** indemnity and **$0** defense on all listed claims. Policies from Jun 2018–Jun 2024 have **no claims notified**. Five-year lookback from 3 Apr 2024 is clean → Tier 1 → **20 of 20**.

*(Note: two closed claims from 2016 and 2017 sit **outside** the 5-year window and paid $0 — disclosed on the loss run, not scored as lookback losses.)*

#### Metric: Closed large losses

What it checks: any individual closed claim above an agreed threshold (typically **$100,000** paid).

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | No closed large losses within the review period |
| Tier 2 — Acceptable | One or two closed large losses, below a concentration threshold |
| Tier 3 — Weak | Multiple closed large losses, or losses approaching a material attachment |

**Applied to Harborline:** Two closed claims exist historically, but both show **$0** paid — neither is a large loss. In the 5-year window: none → Tier 1 → **20 of 20**.

#### Metric: Open large losses

What it checks: any individual claim above the agreed threshold that is still open.

| Tier | Rule (Cyber) |
| --- | --- |
| Tier 1 — Strong | No open large losses |
| Tier 2 — Acceptable | One open large loss under active management |
| Tier 3 — Weak | Multiple open large losses, or a single large open loss with uncertain outcome |

**Applied to Harborline:** Loss run claim status is **Closed** only; open claims = **0** → Tier 1 → **20 of 20**.

**Loss Experience:** 20 + 20 + 20 = **60 of 60** → **100 / 100**.

*Application Q37–38 = No is consistent with the loss run for the 5-year window. Historical $0 closed claims (2016–2017) are Ideal vs Detected context only — they do not drop this category.*

---

## 6. From Category Scores to the Submission Score

Once the three categories are scored, they combine in equal measure:

| Category | Weight |
| --- | --- |
| Economics | 33.3% |
| Control Posture | 33.3% |
| Loss Experience | 33.3% |

**Submission Score** = (Economics + Control Posture + Loss Experience) ÷ 3

### Harborline result

| Category | Score | What drove it |
| --- | --- | --- |
| Economics | 50 / 100 | Refer appetite; adequacy/rate still desk-sensitive at $250M+ scale |
| Control Posture | 50 / 100 | Domain Admin weak; internet-exposed RDP is Tier 3 |
| Loss Experience | 100 / 100 | Loss runs + Q37–38: $0 paid; no 5y claims; no open large losses |

(50 × 0.333) + (50 × 0.333) + (100 × 0.333) ≈ **67 out of 100**.

*Harborline is held back by control posture (especially Q26 and Q9b/c), not by loss history. An underwriter would likely **Refer** and request remediation evidence.*

---

## 7. End-to-End Example (Harborline)

1. Beazley F00657 $250M+ application (scrubbed Harborline) lands with optional exhibits.
2. Tool extracts firmographics, Q5–Q38 answers, record counts, and Beazley Loss Runs.
3. Completeness ≥ 80% and required docs present → scoring unlocked.
4. Metrics tiered: Loss all Tier 1; Controls mixed (RDP Tier 3, Domain Admin Tier 2, Resilience Tier 1); Economics all Tier 2.
5. Categories: Economics 50 · Control Posture 50 · Loss Experience 100.
6. Submission Score ≈ **67 / 100**.
7. Enrichment / Ideal vs Detected should contradict Q26 (open remote access) and Q9b/c (Domain Admin hygiene).
8. Underwriter sees score + breakdown and chooses Approve / Refer / Decline — expected PoC path: **Refer**.

---

## 8. Quick Reference

### Scoring structure

| Level | What it is | How it is calculated |
| --- | --- | --- |
| Metric | One data point from the Harborline submission | Compare to tier ranges → Tier 1 = 20 · Tier 2 = 10 · Tier 3 = 0 · unmatched → Tier 2 |
| Category | Group of 3 related metrics (max 60 raw points) | (Raw points ÷ 60) × 100 |
| Submission Score | Overall result | (Economics + Control Posture + Loss Experience) ÷ 3 |

### Categories and metrics

| Category | Metrics included |
| --- | --- |
| Economics | Coverage adequacy · Appetite fit · Rate / premium stub sanity |
| Control Posture | MFA & privileged access · Endpoint & remote exposure · Resilience (backup / IR) |
| Loss Experience | Aggregate loss (5y lookback) · Closed large losses · Open large losses — from app Q37–38 + Beazley Loss Runs |

### Tier definitions

| Tier | Label | Points | Meaning |
| --- | --- | --- | --- |
| 1 | Strong | 20 | Within or above target — positive signal |
| 2 | Acceptable | 10 | Acceptable but not most favourable — neutral |
| 3 | Weak | 0 | Outside acceptable range — reduces the score |

### Harborline scorecard (at a glance)

| Category | Raw | /100 |
| --- | --- | --- |
| Economics | 30 / 60 | 50 |
| Control Posture | 30 / 60 | 50 |
| Loss Experience | 60 / 60 | 100 |
| **Submission Score** | — | **≈ 67** |

### How this maps to today’s UI cards (for developers)

| Plain-language output | Closest UI measure today | Notes |
| --- | --- | --- |
| Control Posture category | Control Effectiveness 0–100 | Wire Q26 + Q9b/c into gaps / evidence contradictions |
| Economics → Appetite fit | Appetite Result 100 / 55 / 20 | Harborline → Refer → 55 on UI map |
| Loss Experience | Loss triage findings + ALE loss inputs | Loss runs + clean Q37–38 keep lookback ARO down |
| Submission Score | Composite for this PoC guide | Equal-weight average of the three category scores |
| Enrichment rating 250–900 | BitSight-style panel | Shown beside the score — does not replace it |

---

## 9. Sources

- Harborline answers: `02-scrubbed-generic-submission.md` · `demo/package-exhibits/Harborline_Beazley_Cyber_App_250M_scrubbed.json`  
- Harborline loss runs (scrubbed): `07-harborline-loss-runs-scrubbed.md` · `demo/package-exhibits/Harborline_Beazley_Loss_Runs_scrubbed.json`  
- Beazley control / external rules: `03-dev-handoff-control-risk-external-rules.md`  
- Continuous UI formulas (code-accurate): `05-intake-to-enrichment-scoring-pathway.xlsx`
