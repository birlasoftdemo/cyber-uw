# Scrubbed generic submission — Beazley Cyber Application $250M+ (F00657 / 0 2023 ed.)

**Fixture ID:** `BEAZ-POC-HOSP-250`  
**Carrier form:** Beazley Insurance Company, Inc. · Cyber Insurance Application **$250M+** · **F00657 / 0 2023 ed.** · pages 1–6 of 8  
**Scrub policy:** Replace applicant identity, contacts, and URLs. **Preserve** all cyber/control answers, record counts, financial scale band, and Yes/No selections from the screenshot case.  
**Not included:** Pages 7–8 (not in source set). Signature block remains blank template language only.

---

## PII / identity scrub map

| Original (do not use in repo / demos) | Generic replacement |
| --- | --- |
| Lettuce Entertain You Enterprises, LLC | **Harborline Hospitality Group, LLC** |
| “See attached for full list of entities” | See attached schedule of operating entities (fictional) |
| 5419 N Sheridan Rd., Suite 116, Chicago, IL 60640 | **1000 Harborline Ave, Suite 200, Chicago, IL 60611** |
| www.lettuce.com | **www.harborline-hospitality.example** |
| Caleb Haley | **Jordan Hale** |
| Cybersecurity Manager | Cybersecurity Manager *(title kept)* |
| chaley@lettuce.com | **security@harborline-hospitality.example** |
| 773-433-5141 | **+1-312-555-0148** |
| Real NAICS blank | **722511 — Full-Service Restaurants** *(demo fill; was blank on scan)* |

All other cyber answers below are **unchanged in meaning** from the filled screenshots.

---

## Page 1 — General Information

| Field | Value |
| --- | --- |
| Full name of Applicant | Harborline Hospitality Group, LLC |
| Headquarters address | 1000 Harborline Ave, Suite 200, Chicago, IL 60611 |
| Business description | Restaurant Management |
| Website URL(s) | www.harborline-hospitality.example |
| NAICS | 722511 |
| Number of employees | 7,204 |
| Total revenue (most recent fiscal year) | $745,003,406 USD |
| Total revenue (current FY projected) | $823,000,000 USD |
| Revenue-generating operations outside domiciled country | **Yes** · **1%** |
| Significant changes anticipated next 12 months | **No** |
| Cybersecurity POC — first / last | Jordan / Hale |
| Job title | Cybersecurity Manager |
| Email | security@harborline-hospitality.example |
| Telephone | +1-312-555-0148 |

Form notices (claims-made, accurate IT environment reporting) — retain as carrier boilerplate; no applicant PII.

---

## Page 2 — Business activities, records, MFA / Domain Admin

### Q5 — Business activities
Engaged in listed high-risk activities (adult/gambling/cannabis; crypto/blockchain/payment processing/debt collection; third-party data processing/MSP/aggregation; managed/accountable care)?  
**No**

### Q6 — Records (individual counts)

| Class | Count |
| --- | --- |
| a. Payment Card Information (PCI) | **1,500,000** |
| b. Protected Health Information (PHI) | **3,186** |
| c. Biometric Information | **0** |
| d. Personally Identifiable Information (PII) | **7,500** |

### Cybersecurity controls

| Ref | Question (short) | Answer |
| --- | --- | --- |
| Q7 | MFA for remote access (cloud + on-prem, incl. VPN) | **Yes** |
| Q8 | MFA for access to web-based email | **Yes** |
| Q9a | MFA for privileged accounts in Azure AD | **We do not use AAD** |
| Q9b | Domain Admins permitted to connect only to domain controllers (not email / internet) | **No** |
| Q9c | Domain Admins unique, random, long (>25 char) passwords | **No** |

---

## Page 3 — Email, phishing, backups, endpoint, SOC, hygiene, IR

| Ref | Question (short) | Answer |
| --- | --- | --- |
| Q10 | Incoming email controls | Screening malicious attachments **Yes**; malicious links **Yes**; tagging external emails **Yes** |
| Q11 | Interactive social-engineering / phishing training frequency | **≥2× per year** |
| Q12 | Regularly back up business-critical data | **At least weekly or daily** |
| Q13 | Backup locations | **Corporate network** + **Cloud service** + **Offline** |
| Q14 | If cloud-based, is it a syncing service (Dropbox/OneDrive/Google Drive)? | **No** |
| Q15 | Frequency of test restoration from backups | **Quarterly or more often** |
| Q16a | EPP — vendor | **We have not deployed an EPP product** |
| Q16b | EDR — vendor | **Sophos** |
| Q16c | MDR — vendor | **Sophos** |
| Q17 | Security Operations Center | **Yes, 24/7** |
| Q18a | End-of-life / end-of-support software on the network | **Yes** |
| Q18b | Is that software segregated? | **Some is, some isn't** |
| Q19 | Network firewalls disallow inbound by default | **Yes** |
| Q20 | Hardened baseline across all/most devices | **Yes** |
| Q21 | Ordinary users local admin rights | **No** |
| Q22 | Incident response plan for network intrusion / malware | **Yes** |

---

## Page 4 — Patch, email protection, macros, RDP, PCI, media, money transfer

| Ref | Question (short) | Answer |
| --- | --- | --- |
| Q23 | Critical patches managed on internet-facing systems | **Yes** |
| Q24 | M365 Defender (or equiv.) with threat hunting vs phishing/BEC | **Yes** |
| Q25 | Macros disabled by default in office software | **Yes** |
| Q26 | Remote desktop clients (RDP, TeamViewer, VNC, AnyDesk, etc.) exposed directly to the internet | **Yes** |
| Q27a | Accept payment cards | **Yes** |
| Q27b | Point-to-point encryption for that data | **Yes** |
| Q27c | Maintain payment card data on network | **No** *(not “Yes unencrypted” / not “Yes tokenized or encrypted”)* |
| Q28a | Formal review process for published/broadcast material (IP / privacy) | **Yes** |
| Q28b | Reviews conducted/supervised by an attorney | **No** |
| Q29 | Notice / take-down procedures (e.g. DMCA) | **Yes** |
| Q30 | Annual anti-fraud training for employees who disburse funds | **Yes** |
| Q31 | Out-of-band confirmation for vendor account/routing changes | **Yes** |

---

## Page 5 — OT, M&A, prior claims

### Operational Technology (complete only if manufacturing/construction/etc. + OT reachable from IT/internet)
Treat as **Not applicable** for this hospitality fixture unless product later asserts OT.  
If the scanned checkbox “section N/A” is present, preserve **N/A**. Otherwise leave Q32–35 unanswered / N/A in extractors.

| Ref | Question (short) | Answer for this fixture |
| --- | --- | --- |
| Q32 | OT segmented from IT | **N/A** |
| Q33 | OT segmented from internet | **N/A** |
| Q34 | MFA for employee remote access to OT | **N/A** |
| Q35 | MFA for third-party remote access to OT | **N/A** |

### Mergers & Acquisitions
| Ref | Question | Answer |
| --- | --- | --- |
| Q36 | Merger / acquisition / consolidation in past 12 months | **No** |

### Prior claims & circumstances
| Ref | Question | Answer |
| --- | --- | --- |
| Q37 | Knowledge of fact/circumstance that may give rise to claim or breach-notification duty | **No** |
| Q38a | Past 5 years — claims/complaints re privacy, network security, unauthorized disclosure | **No** |
| Q38b | Past 5 years — government actions / investigations / subpoenas re privacy law | **No** |
| Q38c | Past 5 years — customer/third-party breach notification | **No** |
| Q38d | Past 5 years — actual/attempted extortion (incl. ransomware) | **No** |

---

## Page 6 — Additional disclosures & signature

- **Additional Disclosures & Clarifications:** leave **blank** (no incomplete answers requiring narrative in this fixture).  
- **Signature / authorization / fraud warnings:** keep Beazley boilerplate; **do not** invent a signer name, title, or date for the scrubbed demo unless a later story needs a signed PDF. Recommended demo signer if needed: **Alex Rivera, VP Risk**, date **2026-09-15** (fictional).

---

## Package hints for ingest PoC

Suggested companion docs (fictional, matching answers — optional later):

- Architecture / network diagram (hospitality POS + corporate)
- Sophos EDR/MDR console export excerpt
- Backup restore test note (quarterly)
- Incident response plan cover page
- PCI SAQ / P2PE attestation excerpt (supports Q27)

Primary ingest target for this sprint: **this application alone** (scrubbed field table above).

---

## Extraction-ready flat fields (copy for fixtures)

```json
{
  "fixtureId": "BEAZ-POC-HOSP-250",
  "carrierForm": "Beazley F00657 0 2023 ed. Cyber Application $250M+",
  "applicant": {
    "legalName": "Harborline Hospitality Group, LLC",
    "dbaOrDomain": "harborline-hospitality.example",
    "hq": "1000 Harborline Ave, Suite 200, Chicago, IL 60611",
    "sector": "Restaurant Management",
    "naics": "722511",
    "employees": 7204,
    "revenueRecentUsd": 745003406,
    "revenueProjectedUsd": 823000000,
    "opsOutsideCountryPct": 1,
    "significantChanges12m": false
  },
  "contact": {
    "firstName": "Jordan",
    "lastName": "Hale",
    "title": "Cybersecurity Manager",
    "email": "security@harborline-hospitality.example",
    "phone": "+1-312-555-0148"
  },
  "answers": {
    "Q5_highRiskActivities": "No",
    "Q6a_pciRecords": 1500000,
    "Q6b_phiRecords": 3186,
    "Q6c_biometricRecords": 0,
    "Q6d_piiRecords": 7500,
    "Q7_mfaRemote": "Yes",
    "Q8_mfaWebmail": "Yes",
    "Q9a_aadPrivilegedMfa": "We do not use AAD",
    "Q9b_domainAdminDcOnly": "No",
    "Q9c_domainAdminLongPasswords": "No",
    "Q10_emailScreenAttachments": true,
    "Q10_emailScreenLinks": true,
    "Q10_emailTagExternal": true,
    "Q11_phishingTraining": ">=2x per year",
    "Q12_backupFrequency": "At least weekly or daily",
    "Q13_backupLocations": ["Corporate network", "Cloud service", "Offline"],
    "Q14_cloudSyncingService": "No",
    "Q15_restoreTestFrequency": "Quarterly or more often",
    "Q16a_epp": "We have not deployed an EPP product",
    "Q16b_edrVendor": "Sophos",
    "Q16c_mdrVendor": "Sophos",
    "Q17_soc": "Yes, 24/7",
    "Q18a_eolSoftware": "Yes",
    "Q18b_eolSegregated": "Some is, some isn't",
    "Q19_firewallDefaultDeny": "Yes",
    "Q20_hardenedBaseline": "Yes",
    "Q21_localAdminOrdinaryUsers": "No",
    "Q22_irPlan": "Yes",
    "Q23_criticalPatchInternetFacing": "Yes",
    "Q24_emailThreatHunting": "Yes",
    "Q25_macrosDisabledDefault": "Yes",
    "Q26_rdpExposedToInternet": "Yes",
    "Q27a_acceptPaymentCards": "Yes",
    "Q27b_p2pe": "Yes",
    "Q27c_cardDataOnNetwork": "No",
    "Q28a_mediaReviewProcess": "Yes",
    "Q28b_mediaReviewByAttorney": "No",
    "Q29_takedownProcedures": "Yes",
    "Q30_antiFraudTrainingFunds": "Yes",
    "Q31_outOfBandVendorBankChanges": "Yes",
    "Q32_35_ot": "N/A",
    "Q36_maLast12m": "No",
    "Q37_knownCircumstance": "No",
    "Q38a_privacyClaims5y": "No",
    "Q38b_govActions5y": "No",
    "Q38c_breachNotify5y": "No",
    "Q38d_extortion5y": "No"
  }
}
```
