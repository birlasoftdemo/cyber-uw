---
phase: quick-261026-fzj
plan: 01
type: execute
wave: 1
depends_on: []
files_modified:
  - docs/api/vendors/bitsight/README.md
  - docs/api/vendors/bitsight/response.json
  - docs/api/vendors/cyence/README.md
  - docs/api/vendors/cyence/response.json
  - docs/api/vendors/cytora/README.md
  - docs/api/vendors/cytora/response.json
  - docs/api/vendors/bitsight.zip
  - docs/api/vendors/cyence.zip
  - docs/api/vendors/cytora.zip
  - .planning/STATE.md
autonomous: true
requirements: [QUICK-261026-fzj]

must_haves:
  truths:
    - "A developer can open bitsight.zip and find the real BitSight base URL, Basic auth scheme, single-company call, and a static body using public field names"
    - "A developer can open cyence.zip and cytora.zip and see clearly that the JSON is an illustrative local model, not a vendor schema"
    - "Each vendor ships as its own archive; no archive contains another vendor's files"
    - "Only the three zips are committed; app source and planning files are untouched in the commit"
  artifacts:
    - path: docs/api/vendors/bitsight.zip
      provides: "README.md + response.json for BitSight"
    - path: docs/api/vendors/cyence.zip
      provides: "README.md + response.json (_fixture illustrative) for Cyence"
    - path: docs/api/vendors/cytora.zip
      provides: "README.md + response.json (_fixture illustrative) for Cytora"
  key_links:
    - from: "each README.md field table"
      to: "the sibling response.json"
      via: "every field listed in README exists in response.json"
---

<objective>
Hand off Risk Analysis vendor integration notes as three separate archives (BitSight, Cyence, Cytora), each with an API note and a static JSON body a developer can model against.

Purpose: Documentation handoff only. No UI or data-file changes; no live vendor calls.
Output: docs/api/vendors/{bitsight,cyence,cytora}.zip, committed alone.
</objective>

<execution_context>
@$HOME/.cursor/gsd-core/workflows/execute-plan.md
@$HOME/.cursor/gsd-core/templates/summary.md
</execution_context>

<context>
@.planning/STATE.md

Constraints (locked):
- Do NOT edit src/cyber-uw/data/securityRatingDemo.ts or src/cyber-uw/data/enrichmentDemo.ts, or any src/ file.
- Do NOT call any live vendor host (no curl/fetch to bitsighttech.com, guidewire.com, cytora.com). Write from the facts below only.
- Repo .gitignore contains a `*.zip` rule, so the archives must be staged with `git add -f`.
- The working tree has unrelated modified files under src/ and an untracked video/tmp-ref/. Stage by explicit path only; never `git add -A` or `git add .`.
</context>

<tasks>

<task type="auto">
  <name>Task 1: Write BitSight source folder (public API)</name>
  <files>docs/api/vendors/bitsight/README.md, docs/api/vendors/bitsight/response.json</files>
  <action>
Create docs/api/vendors/bitsight/README.md with these sections:
- Overview: BitSight has a public REST API.
- Base URL: https://api.bitsighttech.com/ratings/v1
- Auth: HTTP Basic, API token as the username, empty password, HTTPS only.
- Call for a single insured: GET /companies/{company_guid}?fields=industry_average,industry_percentile. Also list the portfolio call GET /portfolio/ratings?period=latest&expand=rating_details as a second useful call.
- Fields in the static response: a table covering guid, name, industry, rating_details (per-vector name, rating, grade, percentile), ratings[] (rating_date, rating, range), industry_average, industry_percentile. State that numbers are demo values while field names follow the published Company Details example.
- Sources: the four links exactly as given — https://help.bitsighttech.com/hc/en-us/articles/231872628-API-Documentation-Overview ; https://help.bitsighttech.com/hc/en-us/articles/360015690713-GET-Company-Details ; https://help.bitsighttech.com/hc/en-us/articles/360037961593-GET-POST-Security-Rating-Details-of-Companies-in-Your-Portfolio ; https://help.bitsighttech.com/hc/en-us/article_attachments/8370119341079
- No schema-gap section is needed (contract is public).

Create docs/api/vendors/bitsight/response.json (valid JSON, 2-space indent) following the Company Details example shape: top-level guid (UUID-shaped demo value), name (demo insured name), industry, a headline rating (number in BitSight's 250–900 range), rating_details object keyed by vector slug with 3–5 vectors (e.g. botnet_infections, patching_cadence, open_ports, spf, tls_ssl_certificates) each holding name, rating, grade, percentile; ratings array with 3–4 entries of rating_date (ISO date), rating, range (e.g. "Advanced"/"Intermediate"/"Basic"); industry_average; industry_percentile. Do NOT include a _fixture key in BitSight (locked decision).
  </action>
  <verify>
    <automated>cd docs/api/vendors/bitsight && python3 -c "import json;d=json.load(open('response.json'));assert '_fixture' not in d;[d[k] for k in ['guid','name','industry','rating_details','ratings','industry_average','industry_percentile']];print('ok')" && grep -q 'api.bitsighttech.com/ratings/v1' README.md && grep -q 'companies/{company_guid}' README.md && grep -c 'help.bitsighttech.com' README.md</automated>
  </verify>
  <done>BitSight README has base URL, Basic auth, both calls, field table, four source links; response.json parses, has all listed public fields, and no _fixture key.</done>
</task>

<task type="auto">
  <name>Task 2: Write Cyence and Cytora source folders (gated contracts, illustrative fixtures)</name>
  <files>docs/api/vendors/cyence/README.md, docs/api/vendors/cyence/response.json, docs/api/vendors/cytora/README.md, docs/api/vendors/cytora/response.json</files>
  <action>
Cyence README.md sections:
- Overview: Guidewire Cyence; access is through a Guidewire account.
- Base URL / Auth: state plainly there is no public base URL, OpenAPI document, or example body; auth and endpoint are provided under a Guidewire account agreement.
- Call for a single insured: describe as a per-company assessment request whose path and auth are supplied by Guidewire on onboarding — do not invent a URL.
- Published product outputs: overall Risk Rating, Probability of Incident, peer comparison, Exposure Signals (31 as of the Feb 2026 Rapid Assessment note), financial-loss severity.
- Fields in the static response: table of the keys used in response.json.
- Schema gap: one explicit line that the field names are a local model of published product concepts, not a vendor schema, and response.json must not be treated as an official Cyence response.
- Sources: https://www.guidewire.com/products/analytics/cyence ; https://docs.guidewire.com/cloud/palisades/whatsnew/topics/analytics-release_highlights.html

Cyence response.json: first key "_fixture": "illustrative"; then a company identity block, risk_rating (score plus band), probability_of_incident (annualized probability as decimal), peer_comparison (percentile vs peer group), exposure_signals (a total count of 31 plus a short array of 4–6 sample signals with name/category/status), loss_estimates (financial-loss severity, e.g. expected and tail-loss amounts with currency). Demo numbers only.

Cytora README.md sections:
- Overview: Cytora Risk Digitization platform.
- Base URL: real gateway https://api.cytora.com; reference docs at https://docs.cytora.com/ are password-walled.
- Auth: OAuth 2.0 client credentials from Cytora's Auth0 tenant; send Authorization: Bearer token.
- Call for a single insured: note observed /v2 resources (workspaces, inboxes, records) and that a submission is read as a record, but state these paths are observations from the Risk Console client, not a published partner contract.
- Fields in the static response: table of keys used in response.json.
- Schema gap: one explicit line that no response schema is public and the field names are a local model of published product concepts, not a vendor schema.
- Sources: https://apis.io/apis/cytora/cytora-platform-api/ ; https://raw.githubusercontent.com/api-evangelist/cytora/refs/heads/main/conventions/cytora-conventions.yml

Cytora response.json: first key "_fixture": "illustrative"; then a submission record (record id, workspace, inbox, received timestamp, insured name, line of business cyber, extracted fields like revenue/employees/industry), appetite result (decision such as in_appetite/refer/out, score, reasons array), risk_factors array (name, value, impact). Demo values only.

Neither README may call its JSON an official or vendor response.
  </action>
  <verify>
    <automated>cd docs/api/vendors && python3 -c "import json;a=json.load(open('cyence/response.json'));b=json.load(open('cytora/response.json'));assert a['_fixture']=='illustrative' and b['_fixture']=='illustrative';print('ok')" && grep -q 'not a vendor schema' cyence/README.md && grep -q 'not a vendor schema' cytora/README.md && grep -q 'api.cytora.com' cytora/README.md && grep -q 'Bearer' cytora/README.md && grep -q '31' cyence/README.md</automated>
  </verify>
  <done>Both folders exist; both JSON files parse with "_fixture": "illustrative"; both READMEs carry the not-a-vendor-schema line, source links, and the gated-contract explanation; Cytora README has gateway URL and OAuth client-credentials Bearer auth.</done>
</task>

<task type="auto">
  <name>Task 3: Zip each vendor separately, commit only the archives, update STATE.md uncommitted</name>
  <files>docs/api/vendors/bitsight.zip, docs/api/vendors/cyence.zip, docs/api/vendors/cytora.zip, .planning/STATE.md</files>
  <action>
From docs/api/vendors, build one archive per vendor with flat entries (README.md and response.json at archive root) using zip with -X and -j, e.g. for each vendor v: remove any existing v.zip, then zip -X -j v.zip v/README.md v/response.json. Never put two vendors in one archive.

Confirm with unzip -l that each archive lists exactly README.md and response.json.

Commit: stage only the three archives with git add -f (needed because .gitignore has a *.zip rule) by explicit path, then commit with message "docs(quick-261026-fzj): package BitSight, Cyence, Cytora vendor API notes". Do not stage the source folders, PLAN.md, SUMMARY.md, STATE.md, or any src/ or video/ path. Check git show --stat HEAD lists exactly the three zips.

After the commit, add a row at the top of the Quick Tasks Completed table in .planning/STATE.md: id 261026-fzj, description "Package BitSight, Cyence, Cytora as separate vendor API zips", date 2026-10-26, the new short commit hash, and the directory link ./quick/261026-fzj-package-bitsight-cyence-and-cytora-as-th/. Leave STATE.md uncommitted.
  </action>
  <verify>
    <automated>cd docs/api/vendors && for v in bitsight cyence cytora; do test "$(unzip -Z1 $v.zip | sort | tr '\n' ' ')" = "README.md response.json " || echo "BAD $v"; done && test "$(git show --name-only --format= HEAD | sort | tr '\n' ' ')" = "docs/api/vendors/bitsight.zip docs/api/vendors/cyence.zip docs/api/vendors/cytora.zip " && grep -q '261026-fzj' ../../../.planning/STATE.md && echo ok</automated>
  </verify>
  <done>Three archives exist, each with exactly README.md and response.json for one vendor; HEAD commit contains only the three zips; STATE.md has the new row and remains uncommitted.</done>
</task>

</tasks>

<threat_model>
## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| repo → downstream developers | Handoff docs may be mistaken for vendor contracts |

## STRIDE Threat Register

| Threat ID | Category | Component | Severity | Disposition | Mitigation Plan |
|-----------|----------|-----------|----------|-------------|-----------------|
| T-fzj-01 | Spoofing | cyence/cytora response.json | medium | mitigate | "_fixture": "illustrative" key plus README not-a-vendor-schema line (Task 2 verify greps both) |
| T-fzj-02 | Information disclosure | README auth sections | medium | mitigate | Describe auth schemes only; no real tokens, client ids, or secrets in any file |
| T-fzj-03 | Tampering | git commit scope | low | mitigate | Stage by explicit path with git add -f; Task 3 verify asserts HEAD contains exactly the three zips |
</threat_model>

<verification>
- All three verify commands pass.
- No file under src/ appears in the commit; no network call to vendor hosts was made.
</verification>

<success_criteria>
docs/api/vendors/bitsight.zip, cyence.zip, cytora.zip are committed alone; BitSight carries a public-contract note with no _fixture flag; Cyence and Cytora carry illustrative fixtures with explicit schema-gap language.
</success_criteria>

<output>
Create `.planning/quick/261026-fzj-package-bitsight-cyence-and-cytora-as-th/261026-fzj-SUMMARY.md` when done (do not commit it).
</output>
