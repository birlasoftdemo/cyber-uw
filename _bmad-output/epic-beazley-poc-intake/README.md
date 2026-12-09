# Beazley $250M+ POC intake handoff

John (PM) decision pack for the screenshot-based Beazley Cyber Application case used as a real POC test for extraction, Ideal vs Detected, and risk.

| Doc | What it is |
| --- | --- |
| [01-brightcare-vs-beazley-delta.md](./01-brightcare-vs-beazley-delta.md) | How this case differs from Brightcare ideal / CYB-14102 |
| [02-scrubbed-generic-submission.md](./02-scrubbed-generic-submission.md) | PII-scrubbed Harborline Hospitality fixture preserving cyber answers |
| [03-dev-handoff-control-risk-external-rules.md](./03-dev-handoff-control-risk-external-rules.md) | Control floors, risk scoring, and external-finding rules for backend |
| [04-brightcare-beazley-extraction-field-map.xlsx](./04-brightcare-beazley-extraction-field-map.xlsx) | Exhaustive extraction map (Brightcare + Harborline/Beazley) |
| [04-brightcare-beazley-extraction-field-map.csv](./04-brightcare-beazley-extraction-field-map.csv) | Same map as CSV |

**Field-map columns:** Insured Name · LOB · Field Type · Source Question (can be multiple) · Extracted Field · UI Label · Extracted Value · Form / Carrier

Also published at `public/exhibits/Brightcare_Beazley_Extraction_Field_Map.xlsx`.

| [05-intake-to-enrichment-scoring-pathway.xlsx](./05-intake-to-enrichment-scoring-pathway.xlsx) | Stage pathway + every UI score with formula (intake → triage → risk → enrichment → decide) |

Also published at `public/exhibits/Cyber_UW_Scoring_Pathway.xlsx`.

| [06-submission-scoring-plain-language.md](./06-submission-scoring-plain-language.md) | Plain-language scoring guide (tier format, **Harborline only**) |
| [06-submission-scoring-plain-language.xlsx](./06-submission-scoring-plain-language.xlsx) | Same guide as Excel tables |
| [07-harborline-loss-runs-scrubbed.md](./07-harborline-loss-runs-scrubbed.md) | Scrubbed Beazley Loss Runs (as of 3 Apr 2024) for Loss Experience |

Also published at `public/exhibits/Cyber_UW_Submission_Scoring_Plain_Language.xlsx`.  
Loss-run JSON: `demo/package-exhibits/Harborline_Beazley_Loss_Runs_scrubbed.json`.

**Harborline Submission Score ≈ 67/100** (Economics 50 · Control Posture 50 · Loss Experience 100). Loss Experience uses app Q37–38 **plus** loss runs ($0 paid; no claims in 5y lookback).

Fixture ID: `BEAZ-POC-HOSP-250`  
Carrier form: Beazley F00657 / 0 2023 ed. · Cyber Application $250M+
