"""Common utilities, context builders, and vector SVG diagram generators
for Grade 10 Accounting: Valued Added Tax (VAT).
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Valued Added Tax.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 4).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.sole_trader.names import pick_business_name, pick_person_names


def clean_sole_trader_name(biz_name: str) -> str:
    """Removes corporate and partnership suffixes for Grade 10 Sole Trader compliance."""
    for suffix in [" (Pty) Ltd", " Pty Ltd", " (Pty)", " Ltd", " CC", " (CC)", " & Partners", " & Associates", " & Co"]:
        if biz_name.endswith(suffix):
            biz_name = biz_name[:-len(suffix)].strip()
    if "&" in biz_name:
        biz_name = f"{biz_name.split('&')[0].strip()} Traders"
    return biz_name


def format_rand(amount: float | int) -> str:
    """Formats monetary amounts into authentic South African notation."""
    if isinstance(amount, float) and not amount.is_integer():
        integer_part = int(amount)
        decimal_part = int(round((amount - integer_part) * 100))
        int_str = f"{integer_part:,}".replace(",", " ")
        return f"R{int_str},{decimal_part:02d}"
    int_amount = int(amount)
    int_str = f"{int_amount:,}".replace(",", " ")
    return f"R{int_str}"


def build_vat_scenario_context(rng: random.Random) -> Dict[str, Any]:
    """Generates an authentic South African commercial scenario context."""
    raw_biz = pick_business_name(r=rng)
    biz = clean_sole_trader_name(raw_biz)
    people = pick_person_names(r=rng, k=3)
    owner = people[0]
    bookkeeper = people[1]
    customer = people[2]
    towns = [
        "Polokwane", "Nelspruit", "Rustenburg", "Kimberley", "Bloemfontein",
        "Pietermaritzburg", "Soweto", "Umlazi", "George", "Mthatha", "Mahikeng",
        "Klerksdorp", "Vereeniging", "East London", "Paarl", "Potchefstroom"
    ]
    town = rng.choice(towns)
    suppliers = ["Apex Logistics", "Crown Wholesalers", "Vanguard Suppliers", "Summit Commercial"]
    supplier = rng.choice(suppliers)
    vat_number = f"4{rng.randint(100000000, 999999999)}"
    inv_num = f"INV-{rng.randint(1040, 9890)}"
    return {
        "business": biz,
        "owner": owner,
        "bookkeeper": bookkeeper,
        "customer": customer,
        "town": town,
        "supplier": supplier,
        "vat_number": vat_number,
        "invoice_number": inv_num,
    }


# ============================================================================
# Vector SVG Diagram Builders (inline_svg, diagram_role: context)
# ============================================================================

def build_vat_flow_cycle_svg(seed: int, active_stage: str = "Net Payable") -> Dict[str, Any]:
    """Renders the end-to-end VAT collection, input deduction, and SARS remittance cycle."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    stages = [
        ("Suppliers", "Pay VAT Input (15%)", "#2563EB", "Purchases & Expenses"),
        ("Business Vendor", "Value Addition & Tax Agent", "#0D9488", "Registered Vendor"),
        ("Customers", "Collect VAT Output (15%)", "#D97706", "Sales & Services"),
        ("SARS Settlement", "Net VAT Remittance", "#DC2626", "Output - Input = Balance"),
    ]

    card_w = 145
    card_h = 100
    gap = 20
    cards = []

    for i, (title, sub, base_col, desc) in enumerate(stages):
        x = 20 + i * (card_w + gap)
        y = 55
        is_active = (active_stage.lower() in title.lower() or active_stage.lower() in sub.lower())
        border_col = accent if is_active else "#94A3B8"
        bg_col = "#EFF6FF" if is_active else "#F8FAFC"
        stroke_w = 3 if is_active else 1.5

        badge_bg = accent if is_active else "#64748B"
        badge_txt = "#FFFFFF"

        cards.append(f"""
        <g id="stage_card_{seed}_{i+1}">
            <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="8" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
            <rect x="{x+8}" y="{y+10}" width="28" height="20" rx="4" fill="{badge_bg}"/>
            <text x="{x+22}" y="{y+24}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="{badge_txt}" text-anchor="middle">{i+1}</text>
            <text x="{x+42}" y="{y+24}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#0F172A">{title}</text>
            <text x="{x+10}" y="{y+50}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{base_col}">{sub}</text>
            <text x="{x+10}" y="{y+72}" font-family="Arial, sans-serif" font-size="9" fill="#475569">{desc}</text>
        </g>
        """)

        # Add connection arrows between cards
        if i < len(stages) - 1:
            arrow_x = x + card_w + 2
            arrow_y = y + card_h / 2
            cards.append(f"""
            <g id="arrow_{seed}_{i+1}">
                <line x1="{arrow_x}" y1="{arrow_y}" x2="{arrow_x + gap - 4}" y2="{arrow_y}" stroke="#64748B" stroke-width="2" marker-end="url(#arrowhead_{seed})"/>
            </g>
            """)

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 180" width="100%" height="180">
        <defs>
            <marker id="arrowhead_{seed}" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
                <polygon points="0 0, 8 3, 0 6" fill="#64748B"/>
            </marker>
            <linearGradient id="bg_vat_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_vat_{seed})" rx="8"/>
        <text x="20" y="32" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">VAT Value-Chain Flow & SARS Remittance Protocol</text>
        <text x="500" y="32" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Standard Rate: 15% (Ref: V-{seed})</text>
        {''.join(cards)}
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "Value Added Tax workflow cycle diagram illustrating input VAT on purchases, output VAT on sales, and net remittance to SARS.",
        "active_stage": active_stage,
        "seed_variant": seed,
    }


def build_supplies_classification_triad_svg(seed: int, highlight_cat: str = "Standard-rated") -> Dict[str, Any]:
    """Renders the 3-category statutory supply classification under South African VAT law."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    categories = [
        ("Standard-Rated", "15% VAT", "#2563EB", [
            "White bread, confectioneries",
            "Commercial furniture, machinery",
            "Accounting, legal services",
            "Restaurant meals, soft drinks"
        ]),
        ("Zero-Rated", "0% VAT (Input Claimable)", "#059669", [
            "Brown bread, maize meal, samp",
            "Fresh fruit & vegetables, milk",
            "Illuminating paraffin (household)",
            "Exported physical goods"
        ]),
        ("Exempt Supplies", "No VAT (No Input Claim)", "#D97706", [
            "Residential rental housing",
            "Public commuter passenger transport",
            "Educational services (schools, uni)",
            "Financial services (interest earned)"
        ]),
    ]

    col_w = 195
    col_h = 160
    gap = 16
    columns = []

    for i, (name, rate_badge, col, items) in enumerate(categories):
        x = 24 + i * (col_w + gap)
        y = 48
        is_active = (highlight_cat.lower() in name.lower())
        border_col = col if is_active else "#CBD5E1"
        bg_col = "#F8FAFC" if not is_active else "#F0FDF4" if col == "#059669" else "#EFF6FF"
        stroke_w = 3 if is_active else 1.5

        items_xml = []
        for idx, item in enumerate(items):
            iy = y + 54 + idx * 24
            items_xml.append(f"""
            <circle cx="{x+16}" cy="{iy-4}" r="3" fill="{col}"/>
            <text x="{x+26}" y="{iy}" font-family="Arial, sans-serif" font-size="10" fill="#334155">{item}</text>
            """)

        columns.append(f"""
        <g id="supplies_col_{seed}_{i+1}">
            <rect x="{x}" y="{y}" width="{col_w}" height="{col_h}" rx="8" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
            <rect x="{x+10}" y="{y+10}" width="{col_w-20}" height="28" rx="6" fill="{col}"/>
            <text x="{x + col_w/2}" y="{y+28}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{name}</text>
            <text x="{x + col_w/2}" y="{y+46}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="{col}" text-anchor="middle">{rate_badge}</text>
            {''.join(items_xml)}
        </g>
        """)

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 225" width="100%" height="225">
        <defs>
            <linearGradient id="bg_supplies_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_supplies_{seed})" rx="8"/>
        <text x="24" y="28" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">Classification of Goods & Services: Taxable vs Exempt</text>
        <text x="520" y="28" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Audit Ref: C-{seed}</text>
        {''.join(columns)}
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "Taxable versus exempt supplies classification chart showing standard-rated 15%, zero-rated 0%, and exempt supplies.",
        "highlight_cat": highlight_cat,
        "seed_variant": seed,
    }


def build_vat_calculation_triangle_svg(seed: int, formula_mode: str = "inclusive") -> Dict[str, Any]:
    """Renders the mathematical VAT 15% conversion and relationship triangle."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    highlight_inc = (formula_mode == "inclusive")
    highlight_vat = (formula_mode == "vat")
    highlight_exc = (formula_mode == "exclusive")

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 200" width="100%" height="200">
        <defs>
            <marker id="calc_arrow_{seed}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
                <polygon points="0 0, 6 3, 0 6" fill="{accent}"/>
            </marker>
            <linearGradient id="bg_calc_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_calc_{seed})" rx="8"/>
        <text x="20" y="28" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">VAT Calculation Relationship Matrix (15% Standard Rate)</text>
        <text x="490" y="28" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Formula Set: {seed}</text>
        
        <!-- Box 1: Exclusive Amount (100%) -->
        <g id="box_excl_{seed}">
            <rect x="25" y="60" width="165" height="90" rx="8" fill="{'#EFF6FF' if highlight_exc else '#F8FAFC'}" stroke="{'#0284C7' if highlight_exc else '#94A3B8'}" stroke-width="{'3' if highlight_exc else '1.5'}"/>
            <text x="107" y="88" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">Exclusive (100%)</text>
            <text x="107" y="112" font-family="Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">Base Price (No Tax)</text>
            <text x="107" y="132" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0284C7" text-anchor="middle">Cost / Base Sales</text>
        </g>

        <!-- Arrow between Excl and VAT -->
        <path d="M 190 85 L 235 85" stroke="{accent}" stroke-width="2" marker-end="url(#calc_arrow_{seed})"/>
        <text x="212" y="78" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="{accent}" text-anchor="middle">× 15%</text>

        <!-- Box 2: VAT Amount (15%) -->
        <g id="box_vat_{seed}">
            <rect x="240" y="60" width="140" height="90" rx="8" fill="{'#FEF3C7' if highlight_vat else '#F8FAFC'}" stroke="{'#D97706' if highlight_vat else '#94A3B8'}" stroke-width="{'3' if highlight_vat else '1.5'}"/>
            <text x="310" y="88" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">VAT (15%)</text>
            <text x="310" y="112" font-family="Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">SARS Portion</text>
            <text x="310" y="132" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#D97706" text-anchor="middle">Input or Output</text>
        </g>

        <!-- Arrow between VAT and Incl -->
        <path d="M 380 85 L 425 85" stroke="{accent}" stroke-width="2" marker-end="url(#calc_arrow_{seed})"/>
        <text x="402" y="78" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="{accent}" text-anchor="middle">+ Excl</text>

        <!-- Box 3: Inclusive Amount (115%) -->
        <g id="box_incl_{seed}">
            <rect x="430" y="60" width="165" height="90" rx="8" fill="{'#ECFDF5' if highlight_inc else '#F8FAFC'}" stroke="{'#059669' if highlight_inc else '#94A3B8'}" stroke-width="{'3' if highlight_inc else '1.5'}"/>
            <text x="512" y="88" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">Inclusive (115%)</text>
            <text x="512" y="112" font-family="Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">Final Cash / Invoice</text>
            <text x="512" y="132" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#059669" text-anchor="middle">Base + 15% VAT</text>
        </g>

        <!-- Bottom reverse formulas -->
        <text x="107" y="172" font-family="Arial, sans-serif" font-size="10" fill="#64748B" text-anchor="middle">Incl ÷ 1.15 = Excl</text>
        <text x="310" y="172" font-family="Arial, sans-serif" font-size="10" fill="#64748B" text-anchor="middle">Incl × 15/115 = VAT</text>
        <text x="512" y="172" font-family="Arial, sans-serif" font-size="10" fill="#64748B" text-anchor="middle">Excl × 1.15 = Incl</text>
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "Mathematical VAT conversion relationships between Exclusive 100%, VAT 15%, and Inclusive 115%.",
        "formula_mode": formula_mode,
        "seed_variant": seed,
    }


def build_vat_control_t_account_svg(
    seed: int,
    debit_items: Optional[List[tuple]] = None,
    credit_items: Optional[List[tuple]] = None,
    balance_label: str = "Balance c/d (Owed to SARS)"
) -> Dict[str, Any]:
    """Renders a pedagogical 2D General Ledger T-Account for VAT Control (B12)."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    if debit_items is None:
        debit_items = [
            ("2026-03-31", "Bank / CPJ (Input VAT)", "CPJ", "R12 450"),
            ("2026-03-31", "Debtors Allowances", "DAJ", "R840"),
            ("2026-03-31", "Creditors Control (Input)", "CJ", "R18 600"),
        ]
    if credit_items is None:
        credit_items = [
            ("2026-03-31", "Bank / CRJ (Output VAT)", "CRJ", "R26 700"),
            ("2026-03-31", "Debtors Control (Output)", "DJ", "R14 550"),
            ("2026-03-31", "Creditors Allowances", "CAJ", "R540"),
        ]

    dr_rows = []
    for idx, (dt, det, fol, amt) in enumerate(debit_items):
        y = 75 + idx * 22
        dr_rows.append(f"""
        <text x="30" y="{y}" font-family="Arial, sans-serif" font-size="10" fill="#334155">{dt}</text>
        <text x="95" y="{y}" font-family="Arial, sans-serif" font-size="10" fill="#0F172A">{det}</text>
        <text x="215" y="{y}" font-family="Arial, sans-serif" font-size="9" fill="#64748B">{fol}</text>
        <text x="290" y="{y}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0F172A" text-anchor="end">{amt}</text>
        """)

    cr_rows = []
    for idx, (dt, det, fol, amt) in enumerate(credit_items):
        y = 75 + idx * 22
        cr_rows.append(f"""
        <text x="330" y="{y}" font-family="Arial, sans-serif" font-size="10" fill="#334155">{dt}</text>
        <text x="395" y="{y}" font-family="Arial, sans-serif" font-size="10" fill="#0F172A">{det}</text>
        <text x="515" y="{y}" font-family="Arial, sans-serif" font-size="9" fill="#64748B">{fol}</text>
        <text x="590" y="{y}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0F172A" text-anchor="end">{amt}</text>
        """)

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 220" width="100%" height="220">
        <defs>
            <linearGradient id="bg_ledger_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_ledger_{seed})" rx="8"/>
        <!-- Header -->
        <rect x="20" y="15" width="580" height="32" rx="4" fill="#0F172A"/>
        <text x="30" y="36" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#38BDF8">Dr. (Debit - Input VAT / Relief)</text>
        <text x="310" y="36" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">GENERAL LEDGER: VAT CONTROL [B12]</text>
        <text x="590" y="36" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#F87171" text-anchor="end">Cr. (Credit - Output VAT / Debt)</text>
        
        <!-- Dividing lines -->
        <line x1="310" y1="47" x2="310" y2="200" stroke="#0F172A" stroke-width="2"/>
        <line x1="20" y1="56" x2="600" y2="56" stroke="#CBD5E1" stroke-width="1"/>

        <!-- Column subheaders -->
        <text x="30" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Date</text>
        <text x="95" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Details</text>
        <text x="215" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Fol</text>
        <text x="290" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B" text-anchor="end">Amount</text>

        <text x="330" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Date</text>
        <text x="395" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Details</text>
        <text x="515" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Fol</text>
        <text x="590" y="54" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B" text-anchor="end">Amount</text>

        {''.join(dr_rows)}
        {''.join(cr_rows)}

        <!-- Bottom balance indicator banner -->
        <rect x="25" y="180" width="570" height="24" rx="4" fill="#F1F5F9" stroke="{accent}"/>
        <text x="310" y="196" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{accent}" text-anchor="middle">VAT Status: {balance_label} (Batch {seed})</text>
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "General Ledger VAT Control T-Account showing debit input VAT entries and credit output VAT entries.",
        "balance_label": balance_label,
        "seed_variant": seed,
    }
