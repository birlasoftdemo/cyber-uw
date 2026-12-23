#!/usr/bin/env python3
"""
Cyber UW capability workbook — built backwards from the Atlassian-style PRD.

Communication rules:
- Lead with objective, user story, and success — not vendor catalogs
- Category sheets localize PRD requirements; they do not invent a second backlog
- Competitive vendors are supporting context only
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(__file__).resolve().parent / "CYBER-CAPABILITY-ANALYSIS.xlsx"

# Shared styles
NAVY = "1F4E79"
THIN = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9"),
)
FILLS = {
    "Critical": PatternFill("solid", fgColor="F4CCCC"),
    "Important": PatternFill("solid", fgColor="FFF2CC"),
    "Optional": PatternFill("solid", fgColor="D9EAD3"),
    "Later": PatternFill("solid", fgColor="EAD1DC"),
    "Out of scope": PatternFill("solid", fgColor="F2F2F2"),
    "Build": PatternFill("solid", fgColor="CFE2F3"),
    "Partner": PatternFill("solid", fgColor="D9EAD3"),
    "Build + partner": PatternFill("solid", fgColor="E6E0F8"),
    "Defer": PatternFill("solid", fgColor="EAD1DC"),
    "Do not pursue": PatternFill("solid", fgColor="F2F2F2"),
    "Strong": PatternFill("solid", fgColor="C6EFCE"),
    "Partial": PatternFill("solid", fgColor="FFEB9C"),
    "Weak": PatternFill("solid", fgColor="FCE4D6"),
    "Absent": PatternFill("solid", fgColor="DDEBF7"),
}


def font(bold=False, size=10, color="000000", italic=False):
    return Font(name="Calibri", bold=bold, size=size, color=color, italic=italic)


def fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)


def write_title(ws, cell, text, size=16):
    ws[cell] = text
    ws[cell].font = font(bold=True, size=size, color=NAVY)


def write_label(ws, cell, text):
    ws[cell] = text
    ws[cell].font = font(bold=True, size=11, color=NAVY)


def write_body(ws, cell, text, wrap=True):
    ws[cell] = text
    ws[cell].font = font(size=10)
    ws[cell].alignment = Alignment(wrap_text=wrap, vertical="top")


def style_header_row(ws, row, col_count):
    for col in range(1, col_count + 1):
        cell = ws.cell(row, col)
        cell.fill = fill(NAVY)
        cell.font = font(bold=True, size=10, color="FFFFFF")
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cell.border = THIN
    ws.row_dimensions[row].height = 36


def style_table_body(ws, start_row, end_row, col_count, color_cols=None):
    color_cols = color_cols or {}
    for r in range(start_row, end_row + 1):
        ws.row_dimensions[r].height = max(ws.row_dimensions[r].height or 15, 52)
        for c in range(1, col_count + 1):
            cell = ws.cell(r, c)
            cell.font = font(size=10)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.border = THIN
            if c in color_cols:
                val = str(cell.value or "")
                if val in FILLS:
                    cell.fill = FILLS[val]


def set_widths(ws, widths):
    for letter, width in widths.items():
        ws.column_dimensions[letter].width = width


def merge_note(ws, start, end, text, height=40):
    ws.merge_cells(f"{start}:{end}")
    write_body(ws, start, text)
    ws[start].fill = fill("F5F5F5")
    row = int("".join(ch for ch in start if ch.isdigit()))
    ws.row_dimensions[row].height = height


# ---------------------------------------------------------------------------
# Features PRD — Gartner-readable source of truth (few columns, no waves)
# tuple: id, capability, why_it_matters, current_state, recommendation, priority, category
# ---------------------------------------------------------------------------

REQUIREMENTS = [
    (
        "F01",
        "Attestation vs. signal control check",
        "Buyers no longer trust application answers alone. Reconciling what the insured claims with external evidence is the credibility test for modern cyber underwriting.",
        "Evidence comparison exists; the full gap board is not yet the mandatory gate before decision.",
        "Build — make the gap board mandatory before Proceed, with resolve/refer and full audit.",
        "Critical",
        "Workbench",
    ),
    (
        "F02",
        "Pre-bind remediation workflow",
        "Soft markets punish silent declines. Turning blockers into clear broker actions protects conversion without relaxing underwriting standards.",
        "Referral and information-request flows exist; they are not yet a named contingency lifecycle.",
        "Build + partner — run the chase workflow in Cyber UW; use partner rescans later to clear findings.",
        "Critical",
        "Intake",
    ),
    (
        "F03",
        "Instant guideline pass/fail at intake",
        "Manual guideline checking is a throughput bottleneck. Leaders surface rule outcomes in the workbench so Ops and underwriters stop cross-checking spreadsheets.",
        "Triage rules exist in product logic; they are not presented as a live pass/fail matrix.",
        "Build — expose guidelines as an in-product matrix with cite-back to each rule.",
        "Critical",
        "Intake",
    ),
    (
        "F04",
        "End-to-end underwriting path to policy admin",
        "Executive buyers judge readiness by whether a submission can travel from intake to coded handoff without dead ends.",
        "Core stages exist; scripted end-to-end workshop paths are incomplete.",
        "Build — finish both Manage Submissions and Workbench paths through mock policy-admin sync.",
        "Critical",
        "Workbench",
    ),
    (
        "F05",
        "Human sign-off at every material stage",
        "Agentic underwriting only earns trust when humans explicitly accept AI-assisted steps. Auto-advance creates audit and liability risk.",
        "Staged journey exists; proceed-only gating and HITL polish are unfinished.",
        "Build — no silent stage advance; require human sign-off where AI ingested or scored.",
        "Critical",
        "Workbench",
    ),
    (
        "F06",
        "Complete broker decision note",
        "Incomplete broker communication is a renewal and warranty failure mode. Structured decision notes reduce disputes and rework.",
        "Decision screen exists; four-part completeness is not enforced.",
        "Build — require scope, where loss pays, warranty clashes, and the underwriter act before send.",
        "Important",
        "Workbench",
    ),
    (
        "F07",
        "Defensible underwriting dossier export",
        "Underwriters must defend selections to brokers, auditors, and capacity providers. A plain-text dump is not a dossier.",
        "Audit trail exists; export remains thin.",
        "Build — structured export covering rationale, gaps, contingencies, decision, and overrides.",
        "Important",
        "Workbench",
    ),
    (
        "F08",
        "Portfolio concentration views",
        "Book-level concentration is now a board and reinsurance question, not only an actuarial back-office concern.",
        "Concentration charts exist in code but are largely unavailable in the live shell.",
        "Build — remount Insights so concentration views are visible in workshops and demos.",
        "Important",
        "Portfolio",
    ),
    (
        "F09",
        "Bind-time accumulation warning",
        "An account that looks acceptable in isolation can still damage the book. Marginal portfolio impact should appear at decision time.",
        "Only a light vendor count hint exists today.",
        "Build — decision-stage alert against a clear stub threshold; label as illustrative until partner models are live.",
        "Important",
        "Portfolio",
    ),
    (
        "F10",
        "Declaration vs. external-signal conflicts",
        "Desks that buy multiple rating feeds still need one place to see disagreements with the application.",
        "Some declaration conflicts appear; multi-provider consensus is thin.",
        "Build + partner — conflict cards across providers that feed the gap board.",
        "Important",
        "Risk Scoring",
    ),
    (
        "F11",
        "Live security-rating enrichment (Bitsight)",
        "Scan-backed underwriting is table stakes. Simulated ratings are fine for demos only when clearly labelled.",
        "Bitsight panel is simulated.",
        "Partner — integrate live Bitsight behind consent, with an unambiguous Simulated/Live label.",
        "Important",
        "Risk Scoring",
    ),
    (
        "F12",
        "Partner financial-loss narrative (Cyence)",
        "Pricing and limit debates are fought in dollars and scenarios. Building an in-house catastrophe engine is the wrong bet for an orchestrator.",
        "Illustrative loss charts and a simulated Cyence panel exist.",
        "Partner — treat Cyence as the source of truth for PML/scenarios when live; keep charts labelled illustrative until then.",
        "Important",
        "Exposure",
    ),
    (
        "F13",
        "Digitised submission factors (Cytora-class)",
        "Re-keying application factors slows Ops and introduces error. Digitisation should feed appetite, not replace judgment.",
        "Cytora-style panel is simulated.",
        "Partner — live digitised factors into appetite after consent.",
        "Important",
        "Intake",
    ),
    (
        "F14",
        "Second ratings provider (SecurityScorecard)",
        "Many desks already run more than one external rater. A neutral workbench should host additional feeds without forcing a second UI.",
        "Not built.",
        "Partner — add SecurityScorecard through the same enrichment consent pattern.",
        "Important",
        "Risk Scoring",
    ),
    (
        "F15",
        "Ransomware susceptibility signal (Black Kite)",
        "Ransomware remains a primary cyber loss driver. Specialist susceptibility indexes are useful when partner-sourced — not reinvented.",
        "Not built.",
        "Partner — optional Black Kite / RSI field; do not invent a proprietary index.",
        "Optional",
        "Risk Scoring",
    ),
    (
        "F16",
        "Incident-response readiness on the file",
        "Underwriters need to know who will respond and whether a retainer exists. They do not need an incident-response product inside the workbench.",
        "Questionnaire and IR plan documents exist; on-file status is not shipped.",
        "Build — show panel / insured choice / not in file on the case; do not build IR delivery.",
        "Optional",
        "IR",
    ),
    (
        "F17",
        "Post-bind posture alerts from partners",
        "Continuous monitoring prevents claims and supports renewals, but scanning platforms belong to security vendors — not the underwriting orchestrator.",
        "Enrichment is point-in-time only.",
        "Partner — ingest partner alerts as case flags and referrals; never ship a native scanner.",
        "Optional",
        "Monitoring",
    ),
    (
        "F18",
        "Partner marginal-risk metrics at decision",
        "Capital conversations increasingly ask what an account does to portfolio tail risk. Those metrics should be cited from modelling partners.",
        "Not available.",
        "Partner — display CyberCube-class marginal/CAT-load fields when licensed; do not fabricate exceedance curves.",
        "Optional",
        "Portfolio",
    ),
    (
        "F19",
        "Simple concentration-zone caps",
        "Reinsurance and portfolio teams think in accumulation zones (industry, size, geography). A stub cap model improves discipline before full catastrophe tooling.",
        "Not available.",
        "Build + partner — configurable caps and alerts; leave stochastic modelling to specialists.",
        "Optional",
        "Portfolio",
    ),
    (
        "F20",
        "Robust messy-package intake",
        "Real submissions arrive as messy email and zip packages. Workshop credibility collapses if intake only works on clean demos.",
        "Extraction is still heuristic.",
        "Build — harden email/zip paths so checklists remain usable under realistic packages.",
        "Optional",
        "Intake",
    ),
    (
        "F21",
        "Tenant-configurable appetite",
        "White-label programs need different appetites without code forks. Configurability is the difference between a demo and a product factory.",
        "Appetite rules are hard-coded.",
        "Build — externalize appetite so Delivery can swap rules per tenant.",
        "Optional",
        "Workbench",
    ),
    (
        "F22",
        "Claims feedback into appetite",
        "Long-term advantage comes from feeding claims outcomes back into selection — after data partnerships exist.",
        "Not started.",
        "Defer — pursue only with a claims-data partner.",
        "Later",
        "IR",
    ),
    (
        "F23",
        "Treaty and portfolio scenario analysis",
        "Treaty what-if and full portfolio brains are capital-grade modelling problems, not underwriting-workbench problems.",
        "Not started.",
        "Defer — import from CyberCube / Cyence / Kovrr when a capital sponsor exists.",
        "Later",
        "Portfolio",
    ),
    (
        "F24",
        "Native continuous attack-surface monitoring",
        "Building a Coalition Control–style monitoring platform would abandon our orchestrator positioning and recreate a security-company cost base.",
        "Explicitly excluded today.",
        "Do not pursue — partner only if strategy changes.",
        "Out of scope",
        "Monitoring",
    ),
]

CATEGORY_META = {
    "Intake": {
        "tab": "03 Intake",
        "title": "Submission & Broker Intake",
        "job": "Get a cyber submission complete, guideline-checked, and chaseable before James spends deep UW time.",
        "user_value": "Sarah clears packages and contingencies; brokers know exactly what blocks a quote; James never opens a silently incomplete file.",
        "posture": "Strong foundation — extend with guideline matrix + contingency loop (do not lengthen questionnaires).",
        "competitors": "Map leaders: CyberCube, Coalition, At-Bay, Resilience, Corvus. Learn workflow from Corvus (guideline matrix) and Coalition (contingency remediate). Do not compete as SME InsurSec portal.",
        "have_summary": "Form packages, broker outtake lifecycle, completeness gate, referral/RFI, simulated enrichment later in journey.",
    },
    "Workbench": {
        "tab": "04 Workbench",
        "title": "Underwriting Workbench",
        "job": "Be the desk system of record: staged HITL decide, attest-vs-signal, audit, PAS handoff.",
        "user_value": "James decides with cite-back and mandatory override rationale; workshops complete submission→PAS without dead ends.",
        "posture": "Home category — defend HITL spine; remount Gap board; finish demo spines.",
        "competitors": "Map names Cyence/CyberCube/Bitsight/SSC are usually signal panes inside a desk — not a full Ops→UW→PAS spine. That spine is our lane.",
        "have_summary": "Six-stage journey, Ops/UW split, HITL decide, evidence verification path, audit, mock PAS, referral hub.",
    },
    "Risk Scoring": {
        "tab": "05 Risk Scoring",
        "title": "Risk Scoring",
        "job": "Give James comparable posture and appetite signals he can explain — without Cyber UW becoming a ratings vendor.",
        "user_value": "Explainable appetite + document scores; partner ratings as evidence; conflicts visible before Decide.",
        "posture": "Own explainable appetite; import external ratings; never ship a proprietary “Cyber UW Rating” that competes with Bitsight.",
        "competitors": "SecurityScorecard, Bitsight, Kovrr, Black Kite sell external posture/CRQ. We consume and cite them.",
        "have_summary": "Explainable cyber/control scores, appetite result, simulated Bitsight/Cytora, some declaration conflict cards.",
    },
    "Exposure": {
        "tab": "06 Exposure",
        "title": "Exposure Modeling",
        "job": "Make financial loss language usable at the desk — while actuarial truth stays with partner models.",
        "user_value": "James discusses privacy/BI/extortion $ and cites partner PML without claiming a fake in-house cat engine.",
        "posture": "Partial illustrative ALE — partner Cyence/CyberCube/Kovrr for real EP/PML.",
        "competitors": "CyberCube, Kovrr, Guidewire Cyence own probabilistic/scenario financial models.",
        "have_summary": "ALE pie, coverage adequacy gauge, simulated Cyence PML/scenarios — labelled illustrative.",
    },
    "Monitoring": {
        "tab": "07 Monitoring",
        "title": "Continuous Monitoring",
        "job": "Keep post-bind / drift visibility as partner events that create UW/Ops work — never as a Cyber UW scanner product.",
        "user_value": "Sarah gets chaseable alerts from partners; marketing never claims native ASM.",
        "posture": "Absent by design for native monitoring — import webhooks later; copy Coalition contingency workflow under Intake.",
        "competitors": "Coalition Control, SecurityScorecard, Bitsight, Black Kite operate always-on telemetry.",
        "have_summary": "Point-in-time enrichment only; static trend demo; no continuous product.",
    },
    "IR": {
        "tab": "08 IR Servicing",
        "title": "Incident Response & Servicing",
        "job": "Show IR readiness on the file; leave breach response to panel firms and InsurSec.",
        "user_value": "James sees panel vs insured choice vs missing; Delivery never builds a DFIR product.",
        "posture": "Thin status-on-file only — explicit non-goal to build IR delivery.",
        "competitors": "Coalition Control, CrowdStrike, Palo Alto Unit42, Mandiant.",
        "have_summary": "IR questionnaire module and IRP required doc; status seed not shipped.",
    },
    "Portfolio": {
        "tab": "09 Portfolio",
        "title": "Portfolio Management",
        "job": "Make book concentration visible at bind and in Insights — leave treaty-grade math to partners.",
        "user_value": "James/CUO see vendor/sector concentration and a bind-time stub alert; capital still buys CyberCube/Cyence for EP curves.",
        "posture": "Weak live / Partial if Insights remounted — stub now, partner for CAT.",
        "competitors": "CyberCube Portfolio Manager, Guidewire Cyence (Kovrr CRIMZON adjacent).",
        "have_summary": "Ops reports; bookCount hint; Insights charts built but largely unmounted.",
    },
}


def reqs_for(category_key):
    return [r for r in REQUIREMENTS if r[6] == category_key]


def add_how_to_read(wb):
    ws = wb.create_sheet("00 How to read", 0)
    write_title(ws, "A1", "Cyber UW Capability Workbook — How to read")
    write_body(
        ws,
        "A2",
        "Executive-readable workbook: start with strategy (01), then the Features PRD (02), then category detail (03–09). "
        "The Features PRD uses Gartner-style language — business rationale first, engineering jargon last.",
    )
    ws.merge_cells("A2:D2")
    ws.row_dimensions[2].height = 48

    write_label(ws, "A4", "Read in this order")
    steps = [
        ("1", "01 PRD Overview", "Why this product exists, how success is measured, assumptions, and hard exclusions."),
        ("2", "02 Features PRD", "The decision table: capability, why it matters, current state, recommendation, priority."),
        ("3", "03–09 Categories", "Same capabilities grouped by market category for competitive context."),
        ("4", "Vendor names", "Supporting context only — never the lead story."),
    ]
    headers = ["Step", "Sheet", "What you should take away"]
    for i, h in enumerate(headers, 1):
        ws.cell(5, i, h)
    style_header_row(ws, 5, 3)
    for i, row in enumerate(steps, 6):
        for c, val in enumerate(row, 1):
            ws.cell(i, c, val)
    style_table_body(ws, 6, 9, 3)

    write_label(ws, "A11", "Features PRD column meanings")
    guide = [
        ("Capability", "Plain-language name of the capability"),
        ("Why it matters", "Strategic / commercial rationale (Gartner-style “so what”)"),
        ("Current state", "Honest view of Cyber UW today, including gaps and mocks"),
        ("Recommendation", "Build · Partner · Build + partner · Defer · Do not pursue"),
        ("Priority", "Critical · Important · Optional · Later · Out of scope"),
    ]
    for i, h in enumerate(["Column", "Meaning"], 1):
        ws.cell(12, i, h)
    style_header_row(ws, 12, 2)
    for i, (col, meaning) in enumerate(guide, 13):
        ws.cell(i, 1, col)
        ws.cell(i, 2, meaning)
    style_table_body(ws, 13, 17, 2)

    write_label(ws, "A19", "Positioning one-liner")
    merge_note(
        ws,
        "A20",
        "D20",
        "Own the human-in-the-loop decision orchestrator (gap + appetite + audit + policy-admin handoff). Partner for ratings, continuous monitoring, and catastrophe modelling. Do not become Coalition or CyberCube.",
        height=44,
    )
    set_widths(ws, {"A": 28, "B": 28, "C": 72, "D": 20})
    return ws


def add_prd_overview(wb):
    ws = wb.create_sheet("01 PRD Overview", 1)
    write_title(ws, "A1", "Product Requirements Overview")
    write_body(
        ws,
        "A2",
        "Atlassian-style PRD header for Cyber UW competitive features. Details: FEATURES-PRD-COMPETITIVE-IMPORT.md",
    )
    ws.merge_cells("A2:E2")

    # Basics table
    write_label(ws, "A4", "PRD basics")
    basics = [
        ("Product", "Cyber UW Decision Workbench (Birlasoft)"),
        ("Document status", "Draft"),
        ("Priority model", "Critical → Important → Optional → Later → Out of scope"),
        ("Primary personas", "James (Underwriter), Sarah (Ops); Broker secondary; CUO viewer; Delivery/SI"),
        ("Template", "https://www.atlassian.com/software/confluence/templates/product-requirements"),
    ]
    for i, h in enumerate(["Field", "Value"], 1):
        ws.cell(5, i, h)
    style_header_row(ws, 5, 2)
    for i, (k, v) in enumerate(basics, 6):
        ws.cell(i, 1, k)
        ws.cell(i, 2, v)
    style_table_body(ws, 6, 10, 2)

    write_label(ws, "A12", "Objective — why this exists")
    merge_note(
        ws,
        "A13",
        "E13",
        "Carrier/MGA cyber desks already buy ratings and often cat models. They lack one vendor-neutral spine that completes submissions, reconciles attest vs signal, applies appetite with auditable override, warns on book concentration, and hands a defensible dossier to PAS. This PRD defines only requirements that win that orchestrator job.",
        height=64,
    )

    write_label(ws, "A15", "Success metrics")
    metrics = [
        ("Workshop path works end-to-end", "Demo spine completion submission → mock PAS coded", "100% of scripted paths"),
        ("Attest vs signal is mandatory", "Gap board sign-off before Decide on contradiction demos", "All such demo scenarios"),
        ("Contingencies are operational", "Happy-path clear + blocked-path runnable", "Both paths without dead ends"),
        ("Book risk visible at bind", "Accumulation alert when stub threshold breached", "Always when breach true"),
        ("No false live-vendor claims", "Simulated vs Live badge accuracy", "Zero mislabels"),
        ("Soft-market discipline", "Overrides without rationale blocked", "100% of override attempts"),
    ]
    for i, h in enumerate(["Goal", "Metric", "Target"], 1):
        ws.cell(16, i, h)
    style_header_row(ws, 16, 3)
    for i, row in enumerate(metrics, 17):
        for c, val in enumerate(row, 1):
            ws.cell(i, c, val)
    style_table_body(ws, 17, 22, 3)

    write_label(ws, "A24", "Assumptions")
    assumptions = [
        ("A1", "Buyers are carrier/MGA desks, not SME D2C InsurSec", "GTM and Out list change"),
        ("A2", "Desks will use Bitsight/Cyence-class feeds; they need orchestration more than another scanner", "Import priority drops"),
        ("A3", "James and Sarah are primary daily users", "UX emphasis shifts"),
        ("A4", "Mocks OK in Wave A if labelled; Wave B needs a live adapter path", "Wave B definition changes"),
        ("A5", "Native monitoring/IR delivery would destroy positioning", "Reaffirm Out of scope"),
        ("A6", "Unmounted Gap/Insights create vapor-feature risk", "Wave A remounts before new narrative"),
    ]
    for i, h in enumerate(["ID", "Assumption", "If wrong"], 1):
        ws.cell(25, i, h)
    style_header_row(ws, 25, 3)
    for i, row in enumerate(assumptions, 26):
        for c, val in enumerate(row, 1):
            ws.cell(i, c, val)
    style_table_body(ws, 26, 31, 3)

    write_label(ws, "A33", "Out of scope (scope creep guard)")
    oos = [
        ("Native continuous ASM / MDR / Control clone", "Security-company cost structure — partner"),
        ("Homegrown stochastic cat / YLT engine", "CyberCube / Cyence / Kovrr lane"),
        ("IR delivery / FNOL / breach workspace", "Panel firms / InsurSec"),
        ("Bound-premium AI pricing engine", "Thin history — actuarial partner"),
        ("SME D2C InsurSec portal vs Coalition/At-Bay", "Wrong GTM"),
        ("Longer AI questionnaire as the product", "Known industry failure mode"),
        ("Replace Guidewire or become a ratings SKU", "Destroys partner positioning"),
    ]
    for i, h in enumerate(["Out", "Why"], 1):
        ws.cell(34, i, h)
    style_header_row(ws, 34, 2)
    for i, row in enumerate(oos, 35):
        for c, val in enumerate(row, 1):
            ws.cell(i, c, val)
    style_table_body(ws, 35, 41, 2)

    write_label(ws, "A43", "Open questions")
    questions = [
        ("First live partner in pilots: Bitsight or Cyence?", "TBD", ""),
        ("Accumulation stub: CSV upload vs platformCards only?", "TBD", ""),
        ("Which findings are binding contingencies vs advisory?", "TBD", ""),
        ("Appetite config: YAML vs admin UI first?", "TBD", ""),
        ("Preferred second ratings feed: SSC or Black Kite?", "TBD", ""),
    ]
    for i, h in enumerate(["Question", "Answer", "Date answered"], 1):
        ws.cell(44, i, h)
    style_header_row(ws, 44, 3)
    for i, row in enumerate(questions, 45):
        for c, val in enumerate(row, 1):
            ws.cell(i, c, val)
    style_table_body(ws, 45, 49, 3)

    write_label(ws, "A51", "How to use Priority")
    prios = [
        ("Critical", "F01–F05", "Credibility blockers — ship before expanding narrative"),
        ("Important", "F06–F14", "Decision quality and first live partner feeds"),
        ("Optional", "F15–F21", "Extend when contracts and capacity allow"),
        ("Later", "F22–F23", "Only with partner data and a capital/claims sponsor"),
        ("Out of scope", "F24", "Do not pursue unless strategy changes"),
    ]
    for i, h in enumerate(["Priority", "IDs", "Meaning"], 1):
        ws.cell(52, i, h)
    style_header_row(ws, 52, 3)
    for i, row in enumerate(prios, 53):
        for c, val in enumerate(row, 1):
            ws.cell(i, c, val)
    style_table_body(ws, 53, 57, 3, color_cols={1: True})

    set_widths(ws, {"A": 42, "B": 56, "C": 36, "D": 18, "E": 18})
    return ws


def add_requirements_master(wb):
    ws = wb.create_sheet("02 Features PRD")
    write_title(ws, "A1", "Features PRD — what to build, partner, or avoid")
    merge_note(
        ws,
        "A2",
        "F2",
        "Strategic decision table for leadership and delivery. Five content columns only — no delivery waves. "
        "Filter by Priority or Recommendation. Category sheets (03–09) repeat subsets for competitive context.",
        height=44,
    )

    # Display columns exclude category (kept in data for category sheets)
    headers = [
        "ID",
        "Capability",
        "Why it matters",
        "Current state",
        "Recommendation",
        "Priority",
    ]
    start = 4
    for i, h in enumerate(headers, 1):
        ws.cell(start, i, h)
    style_header_row(ws, start, len(headers))

    for i, req in enumerate(REQUIREMENTS, start + 1):
        # id, capability, why, current, recommendation, priority  (skip category)
        values = req[:6]
        for c, val in enumerate(values, 1):
            ws.cell(i, c, val)

    end = start + len(REQUIREMENTS)
    style_table_body(ws, start + 1, end, len(headers), color_cols={5: True, 6: True})
    ws.auto_filter.ref = f"A{start}:{get_column_letter(len(headers))}{end}"
    ws.freeze_panes = f"A{start + 1}"

    dv_rec = DataValidation(
        type="list",
        formula1='"Build,Partner,Build + partner,Defer,Do not pursue"',
        allow_blank=True,
    )
    dv_pri = DataValidation(
        type="list",
        formula1='"Critical,Important,Optional,Later,Out of scope"',
        allow_blank=True,
    )
    ws.add_data_validation(dv_rec)
    ws.add_data_validation(dv_pri)
    dv_rec.add(f"E{start + 1}:E{end}")
    dv_pri.add(f"F{start + 1}:F{end}")

    set_widths(
        ws,
        {
            "A": 8,
            "B": 36,
            "C": 52,
            "D": 40,
            "E": 42,
            "F": 14,
        },
    )
    return ws


def add_category_sheet(wb, key):
    meta = CATEGORY_META[key]
    rows = reqs_for(key)
    ws = wb.create_sheet(meta["tab"])

    write_title(ws, "A1", meta["title"])
    write_body(
        ws,
        "A2",
        "Localized view of the Features PRD. Competitive vendors are context only — decisions live on sheet 02.",
    )
    ws.merge_cells("A2:F2")
    ws.row_dimensions[2].height = 28

    brief_headers = ["Category job", "User value", "Our posture", "What we have today"]
    for i, h in enumerate(brief_headers, 1):
        ws.cell(4, i, h)
    style_header_row(ws, 4, 4)
    brief_vals = [meta["job"], meta["user_value"], meta["posture"], meta["have_summary"]]
    for i, val in enumerate(brief_vals, 1):
        ws.cell(5, i, val)
    style_table_body(ws, 5, 5, 4)
    ws.row_dimensions[5].height = 72

    write_label(ws, "A7", "Competitive context (supporting)")
    merge_note(ws, "A8", "F8", meta["competitors"], height=48)

    write_label(ws, "A10", "Capabilities in this category")
    headers = [
        "ID",
        "Capability",
        "Why it matters",
        "Current state",
        "Recommendation",
        "Priority",
    ]
    start = 11
    for i, h in enumerate(headers, 1):
        ws.cell(start, i, h)
    style_header_row(ws, start, len(headers))

    for i, req in enumerate(rows, start + 1):
        for c, val in enumerate(req[:6], 1):
            ws.cell(i, c, val)

    end = start + len(rows)
    if rows:
        style_table_body(ws, start + 1, end, len(headers), color_cols={5: True, 6: True})
        ws.auto_filter.ref = f"A{start}:{get_column_letter(len(headers))}{end}"
        ws.freeze_panes = f"A{start + 1}"
    else:
        ws.cell(start + 1, 1, "No capabilities mapped — see Out of scope on 01 PRD Overview.")

    footer_row = end + 2 if rows else start + 3
    write_label(ws, f"A{footer_row}", "If we only remember one thing")
    one_things = {
        "Intake": "Do not lengthen forms. Win on guideline pass/fail and pre-bind remediation so incomplete risk never silently reaches the underwriter.",
        "Workbench": "The workbench is the product. Finish the gap board and end-to-end path; rating panels are guests, not the desk.",
        "Risk Scoring": "Explain appetite ourselves. Partner for Bitsight / SecurityScorecard / Black Kite — never launch a competing market rating.",
        "Exposure": "Keep dollar narratives usable at the desk. Cyence, CyberCube, and Kovrr own the actuarial math — cite them.",
        "Monitoring": "Do not build continuous monitoring. Contingency workflow sits under Intake; drift alerts come from partners later.",
        "IR": "Show readiness on the file. Never build incident-response delivery.",
        "Portfolio": "Show concentration and warn at bind. Partner for real marginal and catastrophe maths.",
    }
    merge_note(ws, f"A{footer_row + 1}", f"F{footer_row + 1}", one_things[key], height=44)

    set_widths(
        ws,
        {
            "A": 8,
            "B": 34,
            "C": 48,
            "D": 36,
            "E": 40,
            "F": 14,
        },
    )
    return ws


def add_oos_sheet(wb):
    """Optional clarity sheet — keep out of scope visible."""
    # Already on PRD overview; skip separate to reduce sheet sprawl
    return None


def main():
    wb = Workbook()
    wb.remove(wb.active)
    add_how_to_read(wb)
    add_prd_overview(wb)
    add_requirements_master(wb)
    for key in ("Intake", "Workbench", "Risk Scoring", "Exposure", "Monitoring", "IR", "Portfolio"):
        add_category_sheet(wb, key)
    wb.save(OUT)
    print(f"Wrote {OUT}")
    print("Sheets:", wb.sheetnames)


if __name__ == "__main__":
    main()
