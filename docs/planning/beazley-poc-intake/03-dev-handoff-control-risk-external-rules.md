# Dev handoff — control floors, risk assessment, and external-finding rules (Beazley POC)

**Owner:** John (PM) · **Consumers:** backend / extraction / risk engines  
**Fixture:** `BEAZ-POC-HOSP-250` (`02-scrubbed-generic-submission.md`)  
**Current code anchors:** `src/cyber-uw/data/cyberTriageRules.ts`, `clientFeedbackDemo.ts` (`evidenceControlsForCase`, `externalFindingsForCase`), `gapAppetiteDisplay.ts`  
**Goal:** Tell engineers which **rules to implement or extend** so ingesting this Beazley application drives Ideal vs Detected, triage disposition, and external findings — without assuming CYB-14102 question numbers.

---

## 0. Implementation principles

1. **Form-native IDs first.** Persist `Beazley:F00657:Qn` (and sub-letters). Optional crosswalk to Brightcare / CYB-14102 is secondary.
2. **Attested = application answer.** **Detected = package evidence + simulated/real external sensors.** Ideal = appetite floor for that control.
3. **Reuse existing rule IDs where the control meaning matches**; add `BEAZ-*` IDs for Beazley-only controls.
4. **Disposition vocabulary stays:** `approve` | `escalate` | `ignore` (and gap dispositions open / resolved / referred as today).
5. **PoC success:** at least three **required** findings fire on this fixture with cite-back to question refs (recommended: Domain Admin, internet RDP, EPP missing).

---

## 1. Control & triage rules (attestation layer)

### 1.1 Reuse / adapt existing rule IDs

| Rule ID (existing) | Beazley trigger | Floor / ideal | Fixture attested | Expected desk action |
| --- | --- | --- | --- | --- |
| `ELIG-ORG-EXCLUSION` | Q5 high-risk activities list (adult/gambling/cannabis; crypto/payments/debt; MSP/data aggregator; managed care) | No match to excluded classes | **No** | Approve eligibility check |
| `CTRL-MFA-Q7` *(extend)* | Q7 remote MFA + Q8 webmail MFA (+ Q9a when AAD used) | MFA on remote network access **and** webmail | Q7 **Yes**, Q8 **Yes**, Q9a N/A (no AAD) | Approve MFA remote/email **unless** external contradicts |
| `CTRL-BACKUP-Q7L` *(extend)* | Q12–Q15 | ≥ weekly backups; non-sync cloud or offline copy; restore test ≥ quarterly | Weekly/daily; corp+cloud+offline; syncing=No; restore quarterly+ | Approve backup floor |
| `PCI-Q8` *(extend)* | Q27a–c | If accepts cards: P2PE (or equiv.) **and** no clear-text card data at rest on network | Accepts cards **Yes**; P2PE **Yes**; card data on network **No** | Approve PCI story |
| `MEDIA-Q9-10` *(extend)* | Q28–29 | If media/content controls in scope: formal review + takedown; attorney supervision preferred | Review **Yes**; attorney **No**; takedown **Yes** | **Escalate or watch** (attorney gap) — not Ignore |
| `IR-DR-Q11-13` *(extend)* | Q22 (+ backup/restore as resilience) | Written IR plan present; restore testing evidence | IR **Yes** | Approve IR presence; attach drill evidence if required by appetite |
| `LOSS-Q16-17` *(extend)* | Q37–38 (note: **5-year** lookback on Beazley vs **3-year** on Brightcare) | No known circumstance; no prior claims/notify/extortion in lookback | All **No** | Approve clean loss — **document lookback difference in UI** |
| `DATA-HIPAA-Q4` *(adapt)* | Q6b PHI count + sector | If PHI > 0 treat as healthcare-adjacent inventory | PHI **3,186** (hospitality, not covered entity primary) | Low/medium watch — **do not** auto-fire healthcare covered-entity path solely from small PHI count; flag “PHI present” |
| `PRIV-CONTROLS-Q6` | No direct Beazley twin on pp.1–6 | — | — | Ignore / N/A for this fixture unless more pages arrive |
| `VENDOR-Q14` / `OUTSOURCE-Q15` | Partial (Q31 vendor bank changes; Q16 MDR) | — | Partial only | Optional low-weight rules; do not block quote alone |

### 1.2 New Beazley-native rules (required for this PoC)

| New rule ID | Beazley ref | Control | Floor / ideal | Fixture answer | Severity if fail | Disposition |
| --- | --- | --- | --- | --- | --- | --- |
| `BEAZ-PRIV-DOMAIN-ADMIN` | Q9b, Q9c | Privileged / Domain Admin hygiene | Q9b **Yes** (DC-only) **and** Q9c **Yes** (>25 char unique) | Both **No** | **high** | **escalate** |
| `BEAZ-CTRL-RDP-EXPOSURE` | Q26 | Internet-exposed remote desktop clients | **No** (not exposed to internet) | **Yes** | **high** | **escalate** |
| `BEAZ-CTRL-EPP` | Q16a | Endpoint Protection Platform | EPP deployed **or** documented EDR-only compensating control accepted by appetite | “We have not deployed an EPP product” | **medium** | **escalate** (RFI for compensating control) |
| `BEAZ-CTRL-EDR-MDR` | Q16b–c, Q17 | EDR/MDR + monitoring | EDR on endpoints + MDR or 24/7 SOC | Sophos EDR+MDR; SOC 24/7 | low if present | **approve** |
| `BEAZ-CTRL-EOL-SEG` | Q18a–b | EOL/EOS software | No EOL **or** fully segregated | EOL **Yes**; segregation **partial** | **medium** | **escalate** |
| `BEAZ-CTRL-LOCAL-ADMIN` | Q21 | Ordinary users local admin | **No** | **No** | — | **approve** |
| `BEAZ-CTRL-EMAIL-SECURE` | Q10, Q24, Q25 | Email / macro hygiene | Attachment+link screening; threat hunting; macros default off | All favorable | low | **approve** |
| `BEAZ-CTRL-PHISH-TRAIN` | Q11 | Phishing training cadence | ≥2× / year (or appetite band) | ≥2× / year | — | **approve** |
| `BEAZ-CTRL-PATCH-IF` | Q23 | Critical patching internet-facing | **Yes** | **Yes** | — | **approve** (external CVE may still contradict) |
| `BEAZ-CTRL-MONEY-XFER` | Q30–31 | Social-engineering / funds controls | Annual training + out-of-band vendor bank changes | Both **Yes** | — | **approve** |
| `BEAZ-OT-GATE` | Q32–35 | OT segmentation / MFA | If section applicable: segmentation + MFA; else N/A | **N/A** | — | **ignore** |
| `BEAZ-MA-Q36` | Q36 | Recent M&A | Disclose if Yes | **No** | — | **approve** / ignore |

### 1.3 Ideal vs Detected matrix for this fixture (seed gaps)

| Control | Ideal (appetite) | Attested | Suggested detected (PoC) | Result |
| --- | --- | --- | --- | --- |
| MFA remote + email | Yes / Yes | Yes / Yes | Optional: privileged MFA incomplete on bastions | Partially verified or contradicted if you inject scan |
| Domain Admin hygiene | DC-only + long passwords | **No / No** | Directory / AD enum: Domain Admin logons to non-DC hosts | **Contradicted / fail floor** |
| Internet RDP / remote tools | Not exposed | **Yes exposed** | Shodan/ASM: open RDP/VNC/AnyDesk on attributed IPs | **Contradicted / fail floor** |
| EPP | Deployed | Not deployed | Agent inventory: EPP=0; EDR=Sophos | Missing compensating evidence |
| EDR/MDR | Present + monitored | Sophos + SOC 24/7 | Vendor telemetry coverage % | Verified or partial |
| Backups + restore | Weekly+; quarterly restore; not sync-only | Meets | Optional: missing restore PDF → Missing Evidence | Verified if doc attached |
| EOL software | None or fully segmented | Partial segregation | External: EOL service banners | Partial / escalate |
| PCI | P2PE; no CHD store | Yes / No store | Optional: public payment pages only | Verified |
| Patch SLA | Critical ≤ appetite window | Yes | Critical CVEs > SLA on perimeter | Partial / contradict |
| Loss history | Clean lookback | Clean | Dark-web / breach corpora: none | Verified |

---

## 2. Risk assessment rules (how findings should score)

Use existing posture ideas (`applicationPosture`, ARO multipliers) with Beazley-specific inputs:

| Signal | Risk effect |
| --- | --- |
| Q6a PCI records = 1.5M | Raise privacy/PCI SLE; set `cardData=true`; cost-per-record PCI band |
| Q6b PHI = 3,186 | Small PHI adder — **not** full healthcare book |
| Q6d PII = 7,500 | Minor PII adder |
| `BEAZ-CTRL-RDP-EXPOSURE` fail | High ransomware / initial-access ARO multiplier |
| `BEAZ-PRIV-DOMAIN-ADMIN` fail | High lateral-movement / privilege ARO multiplier |
| `BEAZ-CTRL-EOL-SEG` fail | Medium exploitability multiplier |
| `BEAZ-CTRL-EPP` fail with EDR present | Medium endpoint multiplier (lower than no EDR) |
| Q37–38 all No | Keep loss history clean (do not load prior-loss ARO) |
| Revenue ~$745M–$823M | Route to **$250M+** appetite / senior review band even if controls were perfect |
| Q5 No | No hard eligibility decline |

**Suggested PoC triage headline:** “Escalate — internet-exposed remote access + Domain Admin hygiene gaps on $250M+ hospitality / PCI inventory; loss history clean.”

---

## 3. External findings rules (BitSight / Cyence / Cytora — or mocks)

Wire `externalFindingsForCase` (or successor) so **this fixture** gets deterministic enrichment. Each row needs: category, source, finding, severity, freshness, entityMatch, underwritingImpact, optional `conflictsWithDeclaration`.

### 3.1 Must-have contradictions (align to attested Yes/No)

| Finding ID | Category | Suggested source | Rule logic | Conflicts with |
| --- | --- | --- | --- | --- |
| `XF-RDP-OPEN` | Attack surface / remote access | BitSight or ASM mock | If attested Q26=Yes **or** scan shows open RDP/VNC/AnyDesk on attributed assets → severity **high** | Q26 ideal “not exposed”; also MFA remote narrative |
| `XF-ADMIN-EXPOSURE` | Privileged access | Cytora / ASM mock | Hosts with admin services reachable; Domain Admin usage off DC | Q9b/Q9c |
| `XF-EOL-BANNER` | Vulnerabilities / tech debt | BitSight | EOL product banners / outdated services on perimeter when Q18a=Yes | Q18b “fully segregated” |
| `XF-CVE-SLA` | Vulnerabilities/CVEs | Cyence | ≥1 critical CVE on perimeter older than patch SLA even if Q23=Yes | Q23 |
| `XF-EPP-GAP` | Endpoint | Cytora | EPP agents absent; EDR present | Q16a |
| `XF-PCI-SURFACE` | Third-party / payment | Cytora | Payment integrations / POS processors in dependency graph when Q27a=Yes | Informational unless CHD exposure detected |
| `XF-RATING` | Security Rating | BitSight | Rating vs hospitality peer band; if &lt; appetite threshold → high | Soft conflict with “strong controls” narrative |
| `XF-BREACH-NONE` | Compromised systems / dark web | BitSight | No compromised systems / no confirmed breach in lookback | Supports Q37–38 |

### 3.2 Do **not** invent for this fixture

- Prior ransomware / extortion events (Q38d is No — keep external clean unless product later tests a “liar applicant” path).
- OT internet exposure (section N/A).
- AAD privileged MFA failures (applicant does not use AAD).

### 3.3 Evidence-control rows to seed

Mirror `evidenceControlsForCase` for Harborline:

| Control | Declaration | Doc evidence | External observation | Result |
| --- | --- | --- | --- | --- |
| MFA | Remote + webmail MFA Yes | App Q7–Q8 | Optional bastion gap | Partial / Verified |
| Privileged access | Domain Admin restricted | App Q9b–c | Admin paths not DC-only | **Contradicted** |
| Remote access exposure | “Not exposed” ideal | App Q26 Yes | Open remote tools | **Contradicted** |
| EDR | Sophos | App Q16b–c | Coverage % mock | Verified / Partial |
| EPP | Deployed | App Q16a missing | None | **Missing Evidence** |
| Backups | Weekly + quarterly restore | App Q12–15 | No public contradict | Verified or Missing Evidence if no PDF |
| Patching | Critical IF patched | App Q23 | CVE &gt; SLA | Partial |
| IR | Plan exists | App Q22 | — | Verified if exhibit present |

---

## 4. Extraction rules (document → fields)

Hand these to the extraction module as acceptance checks on the scrubbed packet:

1. Detect form family: Beazley + `F00657` + `$250M+` + edition `0 2023 ed.`
2. OCR/checkbox: mutually exclusive Yes/No/(Not permitted|N/A|We do not use AAD).
3. Conditional: Q27b–c only required if Q27a=Yes; Q32–35 only if OT section applicable.
4. Multi-select: Q10 (three email controls), Q13 (backup locations).
5. Free text: Q16a–c vendor strings (preserve “We have not deployed an EPP product”).
6. Numeric: Q6a–d record counts; revenue and employee fields on p1.
7. PII scrub verification: fail CI if `lettuce`, `chaley@`, or original street `5419` appear in fixture assets.

---

## 5. UI / workbench mapping (minimal)

| Workbench surface | Behavior for this case |
| --- | --- |
| Package documents | Show Beazley application as primary exhibit |
| Extracted fields | Group by Beazley sections (General, Records, Cyber controls, PCI, Media, Money transfer, OT, Claims) — **not** forced into CYB-14102 tabs only |
| Risk / triage | Fire new `BEAZ-*` + extended floors; headline escalate |
| Ideal vs Detected | Seed rows in §1.3 |
| External findings | Seed rows in §3.1 |

Crosswalk chip (optional): “Closest Brightcare control: Q7h–j MFA” etc. — nice-to-have, not blocking.

---

## 6. Acceptance checklist for backend

- [ ] Ingest scrubbed Harborline Beazley app → structured answers for Q5–Q38 subset above  
- [ ] `BEAZ-PRIV-DOMAIN-ADMIN` and `BEAZ-CTRL-RDP-EXPOSURE` mark **required / escalate**  
- [ ] `BEAZ-CTRL-EPP` and `BEAZ-CTRL-EOL-SEG` mark **medium / escalate or RFI**  
- [ ] MFA remote+email, backups, PCI P2PE story, clean loss → **approve** those rules  
- [ ] ≥2 external findings cite conflict with Q26 and/or Q9b–c  
- [ ] No real Lettuce / Caleb PII in demo assets  
- [ ] Brightcare ideal fixture still passes quote-ready path unchanged  

---

## 7. Explicit non-goals (this PoC)

- Full pages 7–8 legal/signature automation  
- Live BitSight/Cyence/Cytora credentials (mocks OK)  
- Replacing Brightcare CYB-14102 as the only schema  
- Auto-declining solely because revenue is $250M+
