# Brightcare ideal intake vs Beazley $250M+ POC case — delta

**Owner:** John (PM) · **Altitude:** epic handoff (POC test fixture)  
**Sources:** Brightcare ideal workbook (`Brightcare_Cyber_Application_Intake_Ideal.xlsx` / `intakeSheetPreview.ts` / `CYB-14102` Q1–19) · Beazley Insurance Company, Inc. Cyber Application **$250M+** form **F00657 / 0 2023 ed.** pages 1–6 (screenshot case)  
**Purpose:** Confirm how different this real-form POC case is from the Brightcare “ideal” seed so backend can model extraction, Ideal vs Detected, and risk without treating Brightcare answers as the schema.

---

## Verdict

They are **different products of different forms**, not a rename of the same case.

| Dimension | Brightcare ideal | Beazley F00657 case (as filled) | Handoff impact |
| --- | --- | --- | --- |
| Carrier form | CyberRisk-style **CYB-14102** Q1–19 | **Beazley F00657** Q1–38 (+ disclosures/signature) | New extraction schema; do not reuse Brightcare question IDs as Beazley IDs |
| Intent of fixture | **Ideal / quote-ready** — clears control floors | **Realistic imperfect** — several control and privilege weaknesses | Expect escalate / RFI path, not straight-through Approve |
| Sector | Healthcare SaaS / care coordination | Restaurant management / hospitality | PCI-first vs PHI-first risk weighting |
| Revenue band | ~$128M | ~$745M FY / ~$823M projected (**$250M+ form**) | Different appetite band and form routing |
| Headcount | ~420 | ~7,204 | Larger attack surface / ops scale |
| Data inventory | PHI + SSN; **no card data** (PCI N/A) | **PCI ~1.5M**, PHI ~3.2k, PII ~7.5k, biometric 0 | PCI rules become **required**; HIPAA is light |
| MFA posture | Ideal Yes on admin / remote / email floors | Remote + webmail MFA **Yes**; Domain Admin hygiene **weak** (9b/9c No) | Map Beazley Q7–9 into existing MFA floor + **new** privileged-account rules |
| Endpoint | Ideal EDR ≥98% | EDR/MDR = Sophos; **EPP not deployed** | Partial floor pass + new EPP gap |
| Backup / IR | Ideal daily + restore ≤90d; IR tested | Weekly+ backups, quarterly restore, IR plan Yes | Aligns with backup floor more than Brightcare “ideal” packaging |
| Loss / circumstance | Clean Q16–17 | Clean Q37–38 (5-year prior claims all No) | Same “clean loss” outcome, different question numbers |
| Media / PCI / OT | Media not requested; PCI N/A; no OT | Accepts cards; media review **without attorney**; OT N/A if checked | Media + PCI sections in-scope; OT skippable |
| External-finding tension | Demo often injects MFA/EDR contradictions | Built-in attestations that **external scanners can contradict** (RDP exposure Yes, EOL software, Domain Admin No) | Stronger Ideal vs Detected story without inventing gaps |

**Bottom line for PoC:** Brightcare proves the **happy-path Ideal** workbook. This Beazley case proves **messy, carrier-native extraction + risk** on a real $250M+ questionnaire. Backend should treat it as a **second golden fixture**, not a Brightcare variant.

---

## Form / section mapping (conceptual)

Brightcare / CYB-14102 groupings → nearest Beazley F00657 blocks (not 1:1):

| Workbench section (current) | Brightcare refs | Beazley F00657 nearest |
| --- | --- | --- |
| Firmographics | Unnumbered | General Information (p1) |
| Eligibility / excluded activities | Org exclusion list | Q5 business activities |
| Data Inventory | Q1–5 | Q6 records counts (+ sector context) |
| Privacy Controls | Q6 | Partial / implied (not same checklist) |
| Network Security / MFA / EDR / patch / backup | Q7a–q | Q7–9, Q10–26 (much denser) |
| PCI-DSS | Q8 | Q27a–c |
| Content / Media | Q9–10 | Q28–29 |
| BC / DR / IR | Q11–13 | Q12–15, Q22 (+ restore frequency) |
| Vendor / outsourced | Q14–15 | Scattered (email, money transfer, OT third-party MFA) |
| Loss / circumstance | Q16–17 | Q36–38 |
| Requested terms / current cover | Q18–19 + table | Not on pages 1–6 of this scan set |
| — (new) | — | OT Controls Q32–35; Money transfer Q30–31; Domain Admin Q9; RDP exposure Q26 |

Open question: pages 7–8 (and any coverage schedule) were not in the screenshot set — treat as **out of fixture** until supplied.

---

## Capability fit (where we are now)

Already modeled in workbench (Brightcare / CYB-14102 shaped):

- Package ingest + extracted fields by application section
- Triage rule IDs: `ELIG-ORG-EXCLUSION`, `DATA-HIPAA-Q4`, `PRIV-CONTROLS-Q6`, `CTRL-MFA-Q7`, `CTRL-BACKUP-Q7L`, `PCI-Q8`, `MEDIA-Q9-10`, `IR-DR-Q11-13`, `VENDOR-Q14`, `OUTSOURCE-Q15`, `LOSS-Q16-17`, `TERMS-*`, `COVER-Q19`
- Ideal vs Detected / evidence controls / simulated BitSight · Cyence · Cytora external findings

**Not yet first-class for Beazley F00657:** form-native question IDs, Domain Admin password/connection restrictions, internet-exposed RDP, EPP-absent-with-EDR-present, EOL software segregation, email screening controls, phishing-training frequency bands, money-transfer out-of-band auth, OT segmentation/MFA.

See `03-dev-handoff-control-risk-external-rules.md` for the rule pack to hand backend.

---

## Decision contracts

1. **Keep Brightcare** as the ideal / quote-ready seed.  
2. **Add Beazley scrubbed fixture** as the imperfect / escalate-path POC case.  
3. **Do not force** Beazley answers into CYB-14102 question numbers in the UI; show **carrier form refs** (Beazley Qn) with optional crosswalk.  
4. Success signal for this PoC: ingest of scrubbed Beazley packet produces extracted fields + ≥1 high Ideal vs Detected contradiction that matches the rule pack (recommend: **Q26 RDP exposed** and/or **Domain Admin 9b/9c** and/or **EPP missing**).
