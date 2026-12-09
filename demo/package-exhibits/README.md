# Brightcare package exhibits (demo)

Realistic facsimile documents for the **Required document checklist** on the Brightcare Digital Health dossier.

These are **fictional underwriting demos** — not live audit opinions or certificates. Auditor / certification-body names are invented.

| Checklist item | Files |
| --- | --- |
| Architecture | `Brightcare_Architecture.pdf` (+ `.md` / `.txt`) |
| SOC report | `Brightcare_SOC2_TypeII.pdf` |
| Incident Response Plan | `Brightcare_Incident_Response_Plan.pdf` |
| Disaster Recovery Drill report | `Brightcare_DR_Drill_report.pdf` |
| ISO report | `Brightcare_ISO27001_report.pdf` |
| Compliance certifications | `Brightcare_HIPAA_compliance_cert.pdf` |
| *(also)* Application | `Brightcare_Cyber_Application_2026.pdf` |

## Harborline Beazley POC fixture (scrubbed)

PII-scrubbed **Beazley F00657 / $250M+** application answers for extraction / Ideal vs Detected PoC (not Brightcare):

- `Harborline_Beazley_Cyber_App_250M_scrubbed.json`
- `Harborline_Beazley_Loss_Runs_scrubbed.json` — Beazley Breach Response loss runs (as of 3 Apr 2024)
- Planning handoff: `docs/planning/beazley-poc-intake/`

Source of truth for in-app **View** previews: `src/cyber-uw/data/packageExhibitBodies.ts`.
