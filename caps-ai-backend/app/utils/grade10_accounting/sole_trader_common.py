"""Common utilities, context builders, and vector SVG diagram generators
for Grade 10 Accounting: Financial Accounting of a Sole Trader.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 1/01. Financial accounting of a sole trader.md
(Pages 35-115, Via Afrika Grade 10 Accounting).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple

from app.utils.sole_trader.names import pick_business_name, pick_person_names


def clean_sole_trader_name(biz_name: str) -> str:
    """Removes (Pty) Ltd, Ltd, or CC suffixes for Grade 10 Sole Trader syllabus compliance."""
    for suffix in [" (Pty) Ltd", " Pty Ltd", " (Pty)", " Ltd", " CC", " (CC)"]:
        if biz_name.endswith(suffix):
            biz_name = biz_name[:-len(suffix)].strip()
    return biz_name


def format_rand(amount: float | int) -> str:
    """Formats monetary amounts into authentic South African notation (e.g. R45 000 or R1 250,50)."""
    if isinstance(amount, float) and not amount.is_integer():
        integer_part = int(amount)
        decimal_part = int(round((amount - integer_part) * 100))
        int_str = f"{integer_part:,}".replace(",", " ")
        return f"R{int_str},{decimal_part:02d}"
    int_amount = int(amount)
    int_str = f"{int_amount:,}".replace(",", " ")
    return f"R{int_str}"


def build_sole_trader_context(rng: random.Random) -> Dict[str, Any]:
    """Generates an authentic South African sole trader scenario context."""
    raw_biz = pick_business_name(r=rng)
    biz = clean_sole_trader_name(raw_biz)
    owner = pick_person_names(r=rng, k=1)[0]
    towns = [
        "Polokwane", "Nelspruit", "Rustenburg", "Kimberley", "Bloemfontein",
        "Pietermaritzburg", "Soweto", "Umlazi", "George", "Mthatha", "Mahikeng",
        "Klerksdorp", "Vereeniging", "East London", "Paarl", "Potchefstroom"
    ]
    town = rng.choice(towns)
    debtors = ["T. Khumalo", "S. Naidoo", "P. Van der Merwe", "K. Sithole", "B. Mthembu", "A. Ndlovu"]
    creditors = ["Atlas Wholesalers", "Metro Stationers", "Apex Motors", "Crown Suppliers", "Rand Timber"]
    rng.shuffle(debtors)
    rng.shuffle(creditors)
    return {
        "owner": owner,
        "business": biz,
        "town": town,
        "debtor": debtors[0],
        "creditor": creditors[0],
    }


# ============================================================================
# Vector SVG Diagram Builders (inline_svg, diagram_role: context)
# ============================================================================

def build_accounting_cycle_wheel_svg(seed: int, active_step: int = 1) -> Dict[str, Any]:
    """Renders the 8-step South African Accounting Cycle with dynamic active step highlighting."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    steps = [
        (1, "1. Transactions", "Business events occur"),
        (2, "2. Source Documents", "Receipts, Invoices, Vouchers"),
        (3, "3. Subsidiary Journals", "CRJ, CPJ, DJ, CJ, PCJ"),
        (4, "4. General Ledger", "Double-entry T-accounts"),
        (5, "5. Trial Balance", "Debit = Credit extraction"),
        (6, "6. Adjustments", "Depreciation, prepayments"),
        (7, "7. Financial Statements", "Income Statement, Balance Sheet"),
        (8, "8. Post-Closing", "Closing transfers to Capital"),
    ]

    # Render a linear flow diagram with step boxes
    box_w = 145
    box_h = 60
    gap = 18

    # Row 1: Steps 1 to 4
    # Row 2: Steps 5 to 8
    svg_boxes_r1 = []
    for i in range(4):
        s_num, s_title, s_desc = steps[i]
        is_active = (s_num == active_step)
        border_col = accent if is_active else "#334155"
        fill_col = "#1E293B" if not is_active else "#0F172A"
        stroke_w = "2.5" if is_active else "1.2"
        badge_fill = accent if is_active else "#475569"
        x = 30 + i * (box_w + gap)
        y = 70
        svg_boxes_r1.append(
            f'  <g transform="translate({x}, {y})">\n'
            f'    <rect width="{box_w}" height="{box_h}" rx="6" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>\n'
            f'    <circle cx="15" cy="18" r="8" fill="{badge_fill}"/>\n'
            f'    <text x="15" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF" text-anchor="middle">{s_num}</text>\n'
            f'    <text x="28" y="21" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#F8FAFC">{s_title.split(". ")[1]}</text>\n'
            f'    <text x="12" y="44" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">{s_desc}</text>\n'
            f'  </g>'
        )

    svg_boxes_r2 = []
    for i in range(4):
        s_num, s_title, s_desc = steps[4 + i]
        is_active = (s_num == active_step)
        border_col = accent if is_active else "#334155"
        fill_col = "#1E293B" if not is_active else "#0F172A"
        stroke_w = "2.5" if is_active else "1.2"
        badge_fill = accent if is_active else "#475569"
        x = 30 + i * (box_w + gap)
        y = 160
        svg_boxes_r2.append(
            f'  <g transform="translate({x}, {y})">\n'
            f'    <rect width="{box_w}" height="{box_h}" rx="6" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>\n'
            f'    <circle cx="15" cy="18" r="8" fill="{badge_fill}"/>\n'
            f'    <text x="15" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF" text-anchor="middle">{s_num}</text>\n'
            f'    <text x="28" y="21" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#F8FAFC">{s_title.split(". ")[1]}</text>\n'
            f'    <text x="12" y="44" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">{s_desc}</text>\n'
            f'  </g>'
        )

    boxes_str_r1 = "\n".join(svg_boxes_r1)
    boxes_str_r2 = "\n".join(svg_boxes_r2)

    active_info = [s for s in steps if s[0] == active_step][0]

    svg = f"""<svg viewBox="0 0 680 250" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_cycle_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="250" rx="10" fill="url(#bg_cycle_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    THE COMPLETE ACCOUNTING CYCLE OF A SOLE TRADER
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Active Focus: Step {active_info[0]} — {active_info[1].split(". ")[1]}
  </text>

  <!-- Row 1: Steps 1-4 -->
{boxes_str_r1}

  <!-- Connecting arrow between Row 1 and Row 2 -->
  <path d="M 640 100 L 655 130 L 640 160" fill="none" stroke="{accent}" stroke-width="2" stroke-dasharray="4 3"/>

  <!-- Row 2: Steps 5-8 -->
{boxes_str_r2}

  <text x="340" y="238" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    Sequential flow: Transactions are entered chronologically into Journals before posting to Ledgers and Trial Balance.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Accounting Cycle Flowchart",
        "active_step": active_step,
        "seed_variant": seed,
    }


def build_dead_clic_svg(seed: int, highlight_account: str = "Assets") -> Dict[str, Any]:
    """Renders the South African Rules of Debit and Credit (DEAD CLIC framework) diagram."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#10B981", "#6366F1", "#EC4899", "#F59E0B"]
    accent = accents[seed % len(accents)]

    debit_items = [
        ("D", "Debit Increases"),
        ("E", "Expenses (e.g. Salaries, Rent)"),
        ("A", "Assets (e.g. Vehicles, Trading Stock)"),
        ("D", "Drawings (Owner cash/goods)"),
    ]
    credit_items = [
        ("C", "Credit Increases"),
        ("L", "Liabilities (e.g. Loan, Creditors)"),
        ("I", "Income (e.g. Sales, Rent Income)"),
        ("C", "Capital (Owner contributions)"),
    ]

    is_debit = any(term.lower() in highlight_account.lower() for term in ["asset", "expense", "drawing", "debit"])

    svg = f"""<svg viewBox="0 0 680 270" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_dead_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="270" rx="10" fill="url(#bg_dead_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    GENERAL LEDGER DOUBLE-ENTRY RULES: DEBIT vs CREDIT
  </text>
  <rect x="230" y="38" width="220" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Active Category: {highlight_account}
  </text>

  <!-- Left Column: DEBIT (D.E.A.D.) -->
  <g transform="translate(35, 70)">
    <rect width="295" height="160" rx="8" fill="#1E293B" stroke="{'#10B981' if is_debit else '#334155'}" stroke-width="{'2.5' if is_debit else '1.5'}"/>
    <rect x="15" y="12" width="265" height="24" rx="4" fill="#047857"/>
    <text x="147" y="28" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#ECFDF5" text-anchor="middle">
      DEBIT SIDE (+) INCREASES
    </text>
    <text x="20" y="58" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#34D399">• D — Debit</text>
    <text x="20" y="80" font-family="system-ui, sans-serif" font-size="10" fill="#E2E8F0">• E — Expenses (Salaries, Rent, Stationery)</text>
    <text x="20" y="102" font-family="system-ui, sans-serif" font-size="10" fill="#E2E8F0">• A — Assets (Vehicles, Stock, Bank, Debtors)</text>
    <text x="20" y="124" font-family="system-ui, sans-serif" font-size="10" fill="#E2E8F0">• D — Drawings (Owner personal withdrawals)</text>
    <text x="20" y="148" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">Normal balance on Balance Sheet date: DEBIT</text>
  </g>

  <!-- Right Column: CREDIT (C.L.I.C.) -->
  <g transform="translate(350, 70)">
    <rect width="295" height="160" rx="8" fill="#1E293B" stroke="{'#0284C7' if not is_debit else '#334155'}" stroke-width="{'2.5' if not is_debit else '1.5'}"/>
    <rect x="15" y="12" width="265" height="24" rx="4" fill="#0369A1"/>
    <text x="147" y="28" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F0F9FF" text-anchor="middle">
      CREDIT SIDE (+) INCREASES
    </text>
    <text x="20" y="58" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#38BDF8">• C — Credit</text>
    <text x="20" y="80" font-family="system-ui, sans-serif" font-size="10" fill="#E2E8F0">• L — Liabilities (Mortgage Loan, Creditors)</text>
    <text x="20" y="102" font-family="system-ui, sans-serif" font-size="10" fill="#E2E8F0">• I — Income (Sales, Fee Income, Rent Income)</text>
    <text x="20" y="124" font-family="system-ui, sans-serif" font-size="10" fill="#E2E8F0">• C — Capital (Owner equity contributed)</text>
    <text x="20" y="148" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">Normal balance on Balance Sheet date: CREDIT</text>
  </g>

  <text x="340" y="252" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    Every transaction affects at least two accounts with equal Debit and Credit values.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Double Entry Rules (DEAD CLIC)",
        "highlight_account": highlight_account,
        "seed_variant": seed,
    }


def build_ledger_t_account_svg(
    seed: int,
    account_name: str,
    dr_entries: List[Tuple[str, str, str]],
    cr_entries: List[Tuple[str, str, str]],
    dr_balance: str = "",
    cr_balance: str = "",
) -> Dict[str, Any]:
    """Renders an authentic South African General Ledger T-Account."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#059669"]
    accent = accents[seed % len(accents)]

    dr_rows = []
    for i, (dt, det, amt) in enumerate(dr_entries[:3]):
        y = 70 + (i * 20)
        dr_rows.append(
            f'  <text x="40" y="{y}" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8">{dt}</text>\n'
            f'  <text x="80" y="{y}" font-family="system-ui, sans-serif" font-size="9" fill="#E2E8F0">{det}</text>\n'
            f'  <text x="310" y="{y}" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#F8FAFC" text-anchor="end">{amt}</text>'
        )

    cr_rows = []
    for i, (dt, det, amt) in enumerate(cr_entries[:3]):
        y = 70 + (i * 20)
        cr_rows.append(
            f'  <text x="370" y="{y}" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8">{dt}</text>\n'
            f'  <text x="410" y="{y}" font-family="system-ui, sans-serif" font-size="9" fill="#E2E8F0">{det}</text>\n'
            f'  <text x="640" y="{y}" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#F8FAFC" text-anchor="end">{amt}</text>'
        )

    dr_str = "\n".join(dr_rows)
    cr_str = "\n".join(cr_rows)

    svg = f"""<svg viewBox="0 0 680 200" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_ledger_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="200" rx="10" fill="url(#bg_ledger_{seed})"/>

  <!-- Account Header -->
  <text x="40" y="28" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#38BDF8">Dr</text>
  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    GENERAL LEDGER: {account_name.upper()}
  </text>
  <text x="640" y="28" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#38BDF8" text-anchor="end">Cr</text>

  <!-- Horizontal divider -->
  <line x1="30" y1="40" x2="650" y2="40" stroke="{accent}" stroke-width="2"/>

  <!-- Central T-bar vertical divider -->
  <line x1="340" y1="40" x2="340" y2="175" stroke="{accent}" stroke-width="2"/>

  <!-- Sub-headers -->
  <text x="40" y="54" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B">Date</text>
  <text x="80" y="54" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B">Details</text>
  <text x="310" y="54" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B" text-anchor="end">Amount</text>

  <text x="370" y="54" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B">Date</text>
  <text x="410" y="54" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B">Details</text>
  <text x="640" y="54" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B" text-anchor="end">Amount</text>

  <!-- Entries -->
{dr_str}
{cr_str}

  <!-- Bottom border -->
  <line x1="30" y1="175" x2="650" y2="175" stroke="#334155" stroke-width="1"/>
  <text x="340" y="190" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">
    Balances carried down (c/d) appear on the lighter side; brought down (b/d) on the heavier side.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": f"T-Account: {account_name}",
        "account_name": account_name,
        "seed_variant": seed,
    }


def build_trial_balance_structure_svg(seed: int, highlight_section: str = "Balance Sheet") -> Dict[str, Any]:
    """Renders the standard South African Pre-adjustment Trial Balance architecture."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#10B981", "#6366F1", "#EC4899", "#F59E0B"]
    accent = accents[seed % len(accents)]

    is_bs = "balance sheet" in highlight_section.lower()

    svg = f"""<svg viewBox="0 0 680 230" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_tb_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="230" rx="10" fill="url(#bg_tb_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    PRE-ADJUSTMENT TRIAL BALANCE STRUCTURE
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Active Section: {highlight_section} Section
  </text>

  <!-- Section 1: Balance Sheet Accounts Section -->
  <g transform="translate(35, 68)">
    <rect width="295" height="125" rx="8" fill="#1E293B" stroke="{'#0284C7' if is_bs else '#334155'}" stroke-width="{'2.5' if is_bs else '1.5'}"/>
    <rect x="12" y="10" width="271" height="22" rx="4" fill="#0369A1"/>
    <text x="147" y="25" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#F0F9FF" text-anchor="middle">
      1. BALANCE SHEET ACCOUNTS SECTION
    </text>
    <text x="18" y="50" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Capital &amp; Drawings (Equity)</text>
    <text x="18" y="68" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Land &amp; Buildings, Vehicles, Equipment (Assets)</text>
    <text x="18" y="86" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Trading Stock, Debtors, Bank, Cash Float (Assets)</text>
    <text x="18" y="104" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Mortgage Loan, Creditors Control (Liabilities)</text>
  </g>

  <!-- Section 2: Nominal Accounts Section -->
  <g transform="translate(350, 68)">
    <rect width="295" height="125" rx="8" fill="#1E293B" stroke="{'#10B981' if not is_bs else '#334155'}" stroke-width="{'2.5' if not is_bs else '1.5'}"/>
    <rect x="12" y="10" width="271" height="22" rx="4" fill="#047857"/>
    <text x="147" y="25" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#ECFDF5" text-anchor="middle">
      2. NOMINAL ACCOUNTS SECTION
    </text>
    <text x="18" y="50" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Operating Incomes: Sales, Fee Income, Rent Income</text>
    <text x="18" y="68" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Operating Expenses: Cost of Sales, Salaries, Wages</text>
    <text x="18" y="86" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• General Expenses: Rent, Stationery, Advertising</text>
    <text x="18" y="104" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0">• Financial Charges: Interest on Loan, Bank Charges</text>
  </g>

  <text x="340" y="212" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    Total Debit balances MUST equal Total Credit balances at the foot of the Trial Balance.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Trial Balance Layout",
        "highlight_section": highlight_section,
        "seed_variant": seed,
    }
