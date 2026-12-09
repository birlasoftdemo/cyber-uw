# Harborline — Beazley Loss Runs (scrubbed)

**Fixture ID:** `BEAZ-POC-HOSP-250`  
**Product:** Beazley Breach Response  
**Report type:** Beazley Loss Runs  
**As of:** 3 Apr 2024  
**Scrub policy:** Replace insured and claimant identity. Preserve claim counts, dates, policy periods, $0 paid amounts, and “no claims notified” policy list.

---

## PII / identity scrub map

| Original | Generic replacement |
| --- | --- |
| Lettuce Entertain You Enterprises Inc | **Harborline Hospitality Group, LLC** |
| Regina Morris | **R. Patel** *(fictional claimant)* |
| Mon Ami Gabi | **Harborline Bistro North** *(fictional location / DBA)* |

Policy and claim numbers kept as facsimile Beazley-style IDs for extraction testing (not live carrier data).

---

## Header

| Field | Value |
| --- | --- |
| Insured | Harborline Hospitality Group, LLC |
| Product | Beazley Breach Response |
| Report | Beazley Loss Runs |
| As of | 3 Apr 2024 |

---

## Claims history

All amounts **USD**. Both claims **Closed** with **$0** indemnity and **$0** defense paid.

| Claim Number | Policy Number | Claim Status | Inception | Expiration | Insured | Claimant | Date Claim Made | Claim Or Circumstance | Indemnity Paid | Defense Paid |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BEAZL100002912927 | W1BA08170201 | Closed | 1 Jun 2017 | 1 Jun 2018 | Harborline Hospitality Group, LLC | R. Patel | 6 Sep 2017 | Claim | 0 | 0 |
| BEAZL100002886476 | W1BA08160101 | Closed | 1 Jun 2016 | 1 Jun 2017 | Harborline Hospitality Group, LLC | Harborline Bistro North | 3 Nov 2016 | Claim | 0 | 0 |

**Totals (all history on this run):** Indemnity paid **$0** · Defense paid **$0** · Closed claims **2** · Open claims **0**.

---

## Policies with no claims notified

*To date, Beazley has not been notified of any claims or circumstances against the following policies:*

| Policy Number | Inception | Expiration |
| --- | --- | --- |
| W1BA08230801 | 1 Jun 2023 | 1 Jun 2024 |
| W1BA08220701 | 1 Jun 2022 | 1 Jun 2023 |
| W1BA08210601 | 1 Jun 2021 | 1 Jun 2022 |
| W1BA08200501 | 1 Jun 2020 | 1 Jun 2021 |
| W1BA08190401 | 1 Jun 2019 | 1 Jun 2020 |
| W1BA08180301 | 1 Jun 2018 | 1 Jun 2019 |

---

## Lookback notes for scoring (as of 3 Apr 2024)

| Window | Result |
| --- | --- |
| Beazley application Q38 (past **5 years**) | No claims/circumstances on policies incepting **Jun 2019 – Jun 2024** → aligns with application **No** answers |
| Claims older than 5 years | Two closed claims (2016, 2017), both **$0** paid — outside 5-year lookback; not “large losses” |
| Open large losses | **None** |
| Closed large losses (>$100k paid) | **None** ($0 paid) |

---

## Extraction-ready JSON

```json
{
  "fixtureId": "BEAZ-POC-HOSP-250",
  "documentType": "beazley_loss_runs",
  "product": "Beazley Breach Response",
  "asOf": "2024-04-03",
  "insured": "Harborline Hospitality Group, LLC",
  "claims": [
    {
      "claimNumber": "BEAZL100002912927",
      "policyNumber": "W1BA08170201",
      "status": "Closed",
      "inception": "2017-06-01",
      "expiration": "2018-06-01",
      "claimant": "R. Patel",
      "dateClaimMade": "2017-09-06",
      "claimOrCircumstance": "Claim",
      "indemnityPaidUsd": 0,
      "defensePaidUsd": 0
    },
    {
      "claimNumber": "BEAZL100002886476",
      "policyNumber": "W1BA08160101",
      "status": "Closed",
      "inception": "2016-06-01",
      "expiration": "2017-06-01",
      "claimant": "Harborline Bistro North",
      "dateClaimMade": "2016-11-03",
      "claimOrCircumstance": "Claim",
      "indemnityPaidUsd": 0,
      "defensePaidUsd": 0
    }
  ],
  "policiesNoClaimsNotified": [
    { "policyNumber": "W1BA08230801", "inception": "2023-06-01", "expiration": "2024-06-01" },
    { "policyNumber": "W1BA08220701", "inception": "2022-06-01", "expiration": "2023-06-01" },
    { "policyNumber": "W1BA08210601", "inception": "2021-06-01", "expiration": "2022-06-01" },
    { "policyNumber": "W1BA08200501", "inception": "2020-06-01", "expiration": "2021-06-01" },
    { "policyNumber": "W1BA08190401", "inception": "2019-06-01", "expiration": "2020-06-01" },
    { "policyNumber": "W1BA08180301", "inception": "2018-06-01", "expiration": "2019-06-01" }
  ],
  "summary": {
    "closedClaims": 2,
    "openClaims": 0,
    "totalIndemnityPaidUsd": 0,
    "totalDefensePaidUsd": 0,
    "claimsInFiveYearLookbackAsOf20240403": 0,
    "closedLargeLossesOver100k": 0,
    "openLargeLosses": 0
  }
}
```
