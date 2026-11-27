"""
Common utilities, context builders, and vector SVG diagram builders for Grade 10 Accounting:
Topic: 'Accounting principles' (Term 1, Topic 3).

Grounded in curriculum_docs_auto/Accounting_Gr10/Term 1/01. Accounting principles.md
(Via Afrika Grade 10 Accounting, Pages 24-29).

Provides:
  - Context generation (South African sole trader names, towns, currencies)
  - 6 publication-grade seed-varying inline SVG diagrams:
      1. build_gaap_framework_svg: 6 GAAP pillars with dynamic active principle highlight
      2. build_accounting_policy_cycle_svg: Policy lifecycle from transaction to financial statement notes
      3. build_historical_cost_timeline_svg: Cost vs Carrying Value vs Market Value over time
      4. build_prudence_stock_valuation_svg: Cost vs NRV decision matrix
      5. build_business_entity_firewall_svg: Separation of business entity and owner's private estate
      6. build_matching_period_timeline_svg: 12-month accounting year with prepaid & accrued adjustments
"""
from __future__ import annotations

import random
from typing import Any, Dict, List


def clean_sole_trader_name(biz_name: str) -> str:
    """Removes corporate suffixes (Pty Ltd, Ltd, CC) for Grade 10 Sole Trader syllabus compliance."""
    for suffix in [" (Pty) Ltd", " Pty Ltd", " (Pty)", " Ltd", " CC", " (CC)"]:
        if biz_name.endswith(suffix):
            biz_name = biz_name[:-len(suffix)].strip()
    return biz_name


def build_sole_trader_context(rng: random.Random) -> Dict[str, str]:
    """Generates an authentic South African sole proprietorship trading context."""
    first_names = [
        "Sipho", "Nandi", "Thabo", "Lerato", "Kagiso", "Nomsa", "Bongani",
        "Zanele", "Pieter", "Anrich", "Johan", "Elize", "Farai", "Fatima"
    ]
    surnames = [
        "Dlamini", "Nkosi", "Khumalo", "Mokoena", "Van der Merwe", "Botha",
        "Naidoo", "Pillay", "Modise", "Ndlovu", "Sithole", "Coetzee"
    ]
    towns = [
        "Polokwane", "Nelspruit", "Rustenburg", "Kimberley", "Bloemfontein",
        "Pietermaritzburg", "Soweto", "Umlazi", "George", "Mthatha", "Mahikeng"
    ]
    biz_types = [
        "General Dealers", "Hardware Supplies", "Outfitters", "Auto Spares",
        "Stationers", "Fresh Produce", "Electronics", "Wholesale Distributors"
    ]

    owner_first = rng.choice(first_names)
    owner_last = rng.choice(surnames)
    owner = f"{owner_first} {owner_last}"
    biz_type = rng.choice(biz_types)
    biz = f"{owner_last} {biz_type}"
    town = rng.choice(towns)

    return {
        "owner": owner,
        "owner_first": owner_first,
        "owner_last": owner_last,
        "business": biz,
        "town": town,
    }


def format_rand(amount: float | int) -> str:
    """Formats an amount with South African currency conventions (e.g. R50 000)."""
    val = round(amount)
    s = f"{val:,}".replace(",", " ")
    return f"R{s}"


def build_gaap_framework_svg(seed: int, focus_principle: str = "Historical Cost") -> Dict[str, Any]:
    """Generates an SVG depicting the 6 foundational GAAP principles with dynamic seed entropy."""
    rng = random.Random(seed)
    principles = [
        ("Historical Cost", "Assets recorded at original purchase price; objective & verifiable"),
        ("Prudence", "Conservatism under uncertainty; anticipate losses, never unrealized profits"),
        ("Materiality", "Significant items disclosed separately; minor items grouped or expensed"),
        ("Business Entity", "Business financial affairs strictly separate from owner's private estate"),
        ("Going Concern", "Assumption of indefinite ongoing operations for the foreseeable future"),
        ("Matching", "Expenses matched to the revenues they generated in the same financial period"),
    ]

    chosen_color = ["#38BDF8", "#F59E0B", "#10B981", "#EC4899", "#8B5CF6", "#06B6D4"][seed % 6]

    svg = f"""<svg viewBox="0 0 680 380" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_gaap_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="380" rx="12" fill="url(#bg_gaap_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    GENERALLY ACCEPTED ACCOUNTING PRACTICE (GAAP) FRAMEWORK
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{chosen_color}" text-anchor="middle">
    Active Pillar: {focus_principle}
  </text>

  <!-- 6 Principle Boxes arranged in 2 columns of 3 -->
  <!-- Column 1 -->
  <!-- 1. Historical Cost -->
  <g transform="translate(30, 70)">
    <rect width="295" height="85" rx="8" fill="#1E293B" stroke="{chosen_color if focus_principle == 'Historical Cost' else '#334155'}" stroke-width="{ '2.5' if focus_principle == 'Historical Cost' else '1.5' }"/>
    <text x="15" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{chosen_color if focus_principle == 'Historical Cost' else '#38BDF8'}">1. Historical Cost</text>
    <text x="15" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1">Assets recorded at original purchase price.</text>
    <text x="15" y="62" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Land &amp; Buildings not re-valued on balance sheet</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Objective verifiability through source documents</text>
  </g>

  <!-- 2. Prudence (Conservatism) -->
  <g transform="translate(30, 165)">
    <rect width="295" height="85" rx="8" fill="#1E293B" stroke="{chosen_color if focus_principle == 'Prudence' else '#334155'}" stroke-width="{ '2.5' if focus_principle == 'Prudence' else '1.5' }"/>
    <text x="15" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{chosen_color if focus_principle == 'Prudence' else '#F59E0B'}">2. Prudence (Conservatism)</text>
    <text x="15" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1">Anticipate losses, never unrealized profits.</text>
    <text x="15" y="62" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Stock valued at lower of cost or net realizable value</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Bad debts written off; provision for doubtful debts</text>
  </g>

  <!-- 3. Materiality -->
  <g transform="translate(30, 260)">
    <rect width="295" height="85" rx="8" fill="#1E293B" stroke="{chosen_color if focus_principle == 'Materiality' else '#334155'}" stroke-width="{ '2.5' if focus_principle == 'Materiality' else '1.5' }"/>
    <text x="15" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{chosen_color if focus_principle == 'Materiality' else '#10B981'}">3. Materiality</text>
    <text x="15" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1">Disclose important items separately.</text>
    <text x="15" y="62" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Trivial assets (staplers) expensed as consumables</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Small costs grouped under Sundry/General expenses</text>
  </g>

  <!-- Column 2 -->
  <!-- 4. Business Entity Rule -->
  <g transform="translate(355, 70)">
    <rect width="295" height="85" rx="8" fill="#1E293B" stroke="{chosen_color if focus_principle == 'Business Entity' else '#334155'}" stroke-width="{ '2.5' if focus_principle == 'Business Entity' else '1.5' }"/>
    <text x="15" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{chosen_color if focus_principle == 'Business Entity' else '#EC4899'}">4. Business Entity Rule</text>
    <text x="15" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1">Business affairs strictly separate from owner.</text>
    <text x="15" y="62" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Owner's personal payments recorded as Drawings</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Separate business bank account required</text>
  </g>

  <!-- 5. Going Concern -->
  <g transform="translate(355, 165)">
    <rect width="295" height="85" rx="8" fill="#1E293B" stroke="{chosen_color if focus_principle == 'Going Concern' else '#334155'}" stroke-width="{ '2.5' if focus_principle == 'Going Concern' else '1.5' }"/>
    <text x="15" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{chosen_color if focus_principle == 'Going Concern' else '#8B5CF6'}">5. Going Concern</text>
    <text x="15" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1">Entity will operate indefinitely into future.</text>
    <text x="15" y="62" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Assets carried at cost less depreciation, not breakup value</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Justifies deferring prepayments across accounting years</text>
  </g>

  <!-- 6. Matching -->
  <g transform="translate(355, 260)">
    <rect width="295" height="85" rx="8" fill="#1E293B" stroke="{chosen_color if focus_principle == 'Matching' else '#334155'}" stroke-width="{ '2.5' if focus_principle == 'Matching' else '1.5' }"/>
    <text x="15" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{chosen_color if focus_principle == 'Matching' else '#06B6D4'}">6. Matching</text>
    <text x="15" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1">Match expenses to the revenue of the period.</text>
    <text x="15" y="62" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Record irrespective of cash paid or received</text>
    <text x="15" y="75" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Year-end adjustments: prepaid and accrued expenses</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "focus_principle": focus_principle,
        "accent_color": chosen_color,
        "seed_variant": seed
    }


def build_historical_cost_timeline_svg(seed: int, cost_val: int = 500000, market_val: int = 650000) -> Dict[str, Any]:
    """Generates an SVG showing Historical Cost vs Balance Sheet Carrying Value vs Market Valuation."""
    rng = random.Random(seed)
    accent = ["#38BDF8", "#F59E0B", "#10B981"][seed % 3]

    svg = f"""<svg viewBox="0 0 660 340" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hc_bg_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="660" height="340" rx="12" fill="url(#hc_bg_{seed})"/>

  <text x="330" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    HISTORICAL COST PRINCIPLE: ASSET RECORDING CONVENTION
  </text>

  <!-- Left: Original Purchase (Year 1) -->
  <g transform="translate(40, 60)">
    <rect width="260" height="245" rx="8" fill="#1E293B" stroke="#334155" stroke-width="1.5"/>
    <text x="130" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#38BDF8" text-anchor="middle">
      Original Acquisition (Year 1)
    </text>
    <rect x="25" y="45" width="210" height="40" rx="6" fill="#0F172A" stroke="#38BDF8" stroke-width="1.5"/>
    <text x="130" y="70" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#38BDF8" text-anchor="middle">
      {format_rand(cost_val)}
    </text>
    <text x="130" y="110" font-family="system-ui, sans-serif" font-size="9.5" fill="#E2E8F0" text-anchor="middle">
      Purchase invoice + delivery + installation
    </text>
    <text x="130" y="130" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
      Entered into General Ledger at Cost
    </text>
    <line x1="20" y1="150" x2="240" y2="150" stroke="#334155"/>
    <text x="130" y="175" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#10B981" text-anchor="middle">
      Objective Proof Available
    </text>
    <text x="130" y="195" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">
      Auditable bank statement &amp; tax invoice
    </text>
  </g>

  <!-- Right: Valuation After 3 Years -->
  <g transform="translate(360, 60)">
    <rect width="260" height="245" rx="8" fill="#1E293B" stroke="{accent}" stroke-width="2"/>
    <text x="130" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="{accent}" text-anchor="middle">
      Balance Sheet (3 Years Later)
    </text>

    <!-- Balance sheet row -->
    <rect x="25" y="45" width="210" height="40" rx="6" fill="#1E3A5F" stroke="{accent}" stroke-width="1.5"/>
    <text x="130" y="70" font-family="system-ui, sans-serif" font-size="15" font-weight="700" fill="#F8FAFC" text-anchor="middle">
      {format_rand(cost_val)}
    </text>
    <text x="130" y="105" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="{accent}" text-anchor="middle">
      Financial Statements: Stays at Cost!
    </text>

    <!-- Market Revaluation (Prohibited on BS) -->
    <rect x="25" y="125" width="210" height="45" rx="6" fill="#3F1D28" stroke="#EF4444" stroke-width="1.5" stroke-dasharray="3,3"/>
    <text x="130" y="145" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FCA5A5" text-anchor="middle">
      Market Value: {format_rand(market_val)}
    </text>
    <text x="130" y="160" font-family="system-ui, sans-serif" font-size="8.5" fill="#EF4444" text-anchor="middle">
      ✗ NOT entered on Balance Sheet
    </text>

    <text x="130" y="195" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">
      Market values fluctuate &amp; lack objective proof
    </text>
    <text x="130" y="210" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">
      Revaluing creates false unrealized profit
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "historical_cost": cost_val,
        "market_val": market_val,
        "seed_variant": seed
    }


def build_business_entity_firewall_svg(seed: int, owner_name: str = "Owner", biz_name: str = "Business") -> Dict[str, Any]:
    """Generates an SVG showing the strict separation between Business and Owner's personal affairs."""
    rng = random.Random(seed)
    accent = ["#EC4899", "#38BDF8", "#F59E0B"][seed % 3]

    svg = f"""<svg viewBox="0 0 660 340" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="be_bg_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="660" height="340" rx="12" fill="url(#be_bg_{seed})"/>

  <text x="330" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    BUSINESS ENTITY RULE: THE SEPARATION PRINCIPLE
  </text>

  <!-- Left: The Business Entity -->
  <g transform="translate(35, 55)">
    <rect width="250" height="260" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>
    <text x="125" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#38BDF8" text-anchor="middle">
      BUSINESS ENTITY ({biz_name[:16]})
    </text>
    <text x="125" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
      Dedicated Business Current Account
    </text>

    <rect x="20" y="65" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="84" font-family="system-ui, sans-serif" font-size="9" fill="#E2E8F0">• Business Assets (Vehicles, Stock)</text>

    <rect x="20" y="105" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="124" font-family="system-ui, sans-serif" font-size="9" fill="#E2E8F0">• Operating Revenues (Sales, Services)</text>

    <rect x="20" y="145" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="164" font-family="system-ui, sans-serif" font-size="9" fill="#E2E8F0">• Business Expenses (Rent, Salaries)</text>

    <rect x="20" y="185" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="204" font-family="system-ui, sans-serif" font-size="9" fill="#E2E8F0">• Business Liabilities (Creditors, Loans)</text>

    <text x="125" y="240" font-family="system-ui, sans-serif" font-size="8.5" fill="#38BDF8" text-anchor="middle">
      Owns its own records &amp; financial books
    </text>
  </g>

  <!-- Center: The Strict Accounting Firewall -->
  <line x1="330" y1="55" x2="330" y2="315" stroke="{accent}" stroke-width="2.5" stroke-dasharray="6,4"/>
  <rect x="290" y="140" width="80" height="24" rx="4" fill="{accent}"/>
  <text x="330" y="156" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#0F172A" text-anchor="middle">
    FIREWALL
  </text>

  <!-- Conduit 1: Capital Inflow (top) -->
  <path d="M 375,90 L 285,90" stroke="#10B981" stroke-width="2" marker-end="url(#arrow)"/>
  <text x="330" y="82" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="#10B981" text-anchor="middle">
    Capital (Contribution)
  </text>

  <!-- Conduit 2: Drawings Outflow (bottom) -->
  <path d="M 285,245 L 375,245" stroke="#F59E0B" stroke-width="2"/>
  <text x="330" y="238" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="#F59E0B" text-anchor="middle">
    Drawings (Personal)
  </text>

  <!-- Right: Owner's Private Estate -->
  <g transform="translate(375, 55)">
    <rect width="250" height="260" rx="8" fill="#1E293B" stroke="#94A3B8" stroke-width="1.5"/>
    <text x="125" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#E2E8F0" text-anchor="middle">
      OWNER'S PRIVATE ESTATE
    </text>
    <text x="125" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
      Personal Bank Account ({owner_name})
    </text>

    <rect x="20" y="65" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="84" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8">• Private House &amp; Personal Car</text>

    <rect x="20" y="105" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="124" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8">• Household Groceries &amp; School Fees</text>

    <rect x="20" y="145" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="164" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8">• Private Inheritance or Lottery Wins</text>

    <rect x="20" y="185" width="210" height="30" rx="4" fill="#0F172A"/>
    <text x="30" y="204" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8">• Personal Investments &amp; Home Bond</text>

    <text x="125" y="240" font-family="system-ui, sans-serif" font-size="8.5" fill="#EF4444" text-anchor="middle">
      ✗ Must NEVER appear in Business Books
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "owner": owner_name,
        "business": biz_name,
        "seed_variant": seed
    }


def build_matching_period_timeline_svg(seed: int, month_name: str = "February") -> Dict[str, Any]:
    """Generates an SVG showing the 12-month accounting period with prepaid and accrued adjustments."""
    rng = random.Random(seed)
    accent = ["#06B6D4", "#F59E0B", "#10B981"][seed % 3]

    svg = f"""<svg viewBox="0 0 660 320" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="mp_bg_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="660" height="320" rx="12" fill="url(#mp_bg_{seed})"/>

  <text x="330" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    MATCHING PRINCIPLE: 12-MONTH ACCOUNTING PERIOD
  </text>
  <text x="330" y="46" font-family="system-ui, sans-serif" font-size="10" fill="#94A3B8" text-anchor="middle">
    Financial Year End: 28 {month_name} (Match expenses incurred to revenues earned)
  </text>

  <!-- Timeline Bar: 12 Months -->
  <g transform="translate(40, 90)">
    <!-- Base 12-Month Block -->
    <rect x="40" y="40" width="460" height="40" rx="4" fill="#1E3A5F" stroke="#38BDF8" stroke-width="2"/>
    <text x="270" y="65" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC" text-anchor="middle">
      CURRENT FINANCIAL YEAR (12 MONTHS)
    </text>

    <!-- Start & End Date Markers -->
    <circle cx="40" cy="60" r="5" fill="#38BDF8"/>
    <text x="40" y="100" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">1 March</text>

    <circle cx="500" cy="60" r="5" fill="#38BDF8"/>
    <text x="500" y="100" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">28 {month_name}</text>

    <!-- Prepaid Extension (Next Year) -->
    <rect x="502" y="40" width="80" height="40" rx="4" fill="#3F1D28" stroke="#EF4444" stroke-width="1.5" stroke-dasharray="3,2"/>
    <text x="542" y="65" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700" fill="#FCA5A5" text-anchor="middle">
      Prepaid
    </text>
    <text x="542" y="100" font-family="system-ui, sans-serif" font-size="8.5" fill="#EF4444" text-anchor="middle">Next Year (-)</text>

    <!-- Accrued / Owed Inside (Missing Month) -->
    <rect x="420" y="40" width="80" height="40" rx="4" fill="#422006" stroke="#F59E0B" stroke-width="1.5"/>
    <text x="460" y="65" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700" fill="#FDE68A" text-anchor="middle">
      Accrued
    </text>
    <text x="460" y="100" font-family="system-ui, sans-serif" font-size="8.5" fill="#F59E0B" text-anchor="middle">Owing (+)</text>
  </g>

  <!-- Adjustment Rules Callouts -->
  <g transform="translate(60, 220)">
    <rect width="250" height="70" rx="6" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>
    <text x="125" y="24" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#F59E0B" text-anchor="middle">
      Accrued Expense (Owing)
    </text>
    <text x="125" y="42" font-family="system-ui, sans-serif" font-size="8.5" fill="#E2E8F0" text-anchor="middle">
      Service used in current year but unpaid
    </text>
    <text x="125" y="58" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#FDE68A" text-anchor="middle">
      Action: ADD to expense, record as Current Liability
    </text>
  </g>

  <g transform="translate(350, 220)">
    <rect width="250" height="70" rx="6" fill="#1E293B" stroke="#EF4444" stroke-width="1.5"/>
    <text x="125" y="24" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#F87171" text-anchor="middle">
      Prepaid Expense (Advance)
    </text>
    <text x="125" y="42" font-family="system-ui, sans-serif" font-size="8.5" fill="#E2E8F0" text-anchor="middle">
      Paid during current year but belongs to next year
    </text>
    <text x="125" y="58" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#FCA5A5" text-anchor="middle">
      Action: SUBTRACT from expense, record as Current Asset
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "month_end": month_name,
        "accent": accent,
        "seed_variant": seed
    }
