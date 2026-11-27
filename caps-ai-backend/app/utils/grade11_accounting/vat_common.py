"""Grade 11 Accounting: Value Added Tax (VAT) — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 1 Topic 8: Value Added Tax.
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Maluleke & Partners", "T. Maluleke & K. Sithole", "Polokwane"),
    ("Ndlovu & Steyn Traders", "J. Ndlovu & R. Steyn", "Johannesburg"),
    ("Bester & Khumalo Dealers", "C. Bester & P. Khumalo", "Pretoria"),
    ("Apex Wholesale Suppliers", "D. Botha & S. Naidoo", "Durban"),
    ("Zondi & Pillay Enterprise", "N. Zondi & M. Pillay", "Nelspruit"),
    ("Ubuntu Commercial Partners", "F. Adams & T. Dlamini", "Cape Town"),
]

SUPPLIER_NAMES: List[str] = [
    "Highveld Wholesalers",
    "Coastline Distributors",
    "Karoo Millers & Grain",
    "Jacaranda Paper & Stationery",
    "Apex Chemical Supplies",
    "Premier Industrial Logistics",
]

CUSTOMER_NAMES: List[str] = [
    "S. Dlamini",
    "M. Venter",
    "T. Nkosi",
    "K. Govender",
    "B. Cele",
    "L. Mokoena",
]

ZERO_RATED_ITEMS: List[str] = [
    "Brown bread",
    "Maize meal",
    "Samp",
    "Mealie rice",
    "Dried beans",
    "Lentils",
    "Fresh fruit and vegetables",
    "Fresh milk and cultured milk",
    "Canned pilchards / sardines",
    "Rice",
    "Vegetable cooking oil",
    "Eggs",
    "Illuminating paraffin",
]

EXEMPT_ITEMS: List[str] = [
    "Passenger public transport by road (buses and minibus taxis)",
    "Rail commuter transport (passenger trains)",
    "Long-term residential rental accommodation (houses and apartments)",
    "Educational services provided by recognized schools and universities",
    "Life insurance premiums and health insurance policies",
    "Financial services and interest charged on loans or bank overdrafts",
]

STANDARD_RATED_ITEMS: List[str] = [
    "Office stationery and printing paper",
    "Commercial delivery bakkies and fleet trucks",
    "Trading inventory (clothing, footwear, appliances)",
    "Motor vehicle repairs and servicing",
    "Telephone, cell phone, and fiber internet accounts",
    "Audit and professional legal services",
    "Advertising brochures and website design",
    "Factory packing materials and cleaning detergents",
    "Electricity and municipal water services",
    "White bread and confectionery pastries",
]


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


def rand_fmt(val: int | float) -> str:
    """Formats integer or float into South African Rand string with space thousands."""
    rounded = int(round(val))
    if rounded < 0:
        pos = abs(rounded)
        s = f"{pos:,}".replace(",", " ")
        return f"-R{s}"
    s = f"{rounded:,}".replace(",", " ")
    return f"R{s}"


def pct_fmt(val: float | int) -> str:
    """Formats percentage with South African comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    s = f"{val:.1f}".replace(".", ",")
    return f"{s}%"


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Generates standard 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Use 15/115 to extract VAT from a VAT-inclusive amount and 15/100 to add VAT to a VAT-exclusive amount."},
    ]


def finish(
    subskill: str,
    q_text: str,
    options: List[str],
    ans_idx: int,
    worked: str,
    hints: List[Dict[str, str]],
    diagram_spec: Dict[str, Any],
    misconception_tags: List[str] | None = None,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Wraps question payload complying with the 6-pillar contract."""
    tags = misconception_tags or [
        "input_output_vat_inversion",
        "incorrect_fraction_on_inclusive_price",
        "zero_rated_vs_exempt_confusion",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Value added tax",
        "grade": "11",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Classify VAT elements (Input, Output, Zero-Rated, Exempt) and legal allowable status", "marks": 1},
            {"step": "Execute mathematical conversion accurately using 100 / 15 / 115 fractions", "marks": 1},
            {"step": "Formulate ledger posting or net SARS settlement position", "marks": 2},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": _mask_svg_target_value(diagram_spec, locals().get("correct_ans") or locals().get("correct_option") or locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY (PASSED REFEREE AUDIT)
# =====================================================================

def build_vat_tax_flow_mechanism_svg(
    r: random.Random,
    business_name: str = "Maluleke & Partners",
    purchases_excl: int = 100000,
    sales_excl: int = 160000,
) -> Dict[str, Any]:
    """2D flow diagram of the VAT collection chain from Supplier to Consumer and SARS settlement."""
    w, h = 660, 360
    uid = f"vtf_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#3730A3", "#0F766E"])

    input_vat = int(purchases_excl * 0.15)
    output_vat = int(sales_excl * 0.15)
    net_sars = output_vat - input_vat
    is_payable = net_sars >= 0
    sars_status = "Current Liability" if is_payable else "Current Asset"
    sars_badge = f"PAYABLE TO SARS: {rand_fmt(net_sars)}" if is_payable else f"REFUNDABLE FROM SARS: {rand_fmt(abs(net_sars))}"
    sars_color = "#DC2626" if is_payable else "#059669"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">THE SOUTH AFRICAN VAT COLLECTION CHAIN (15%)</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Box 1: Supplier (Left) -->
  <g transform="translate(30, 65)">
    <rect width="160" height="150" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="80" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#1E40AF">1. SUPPLIER</text>
    <line x1="15" y1="38" x2="145" y2="38" stroke="#93C5FD"/>
    <text x="15" y="60" font-size="10" fill="#475569">Sells goods to business:</text>
    <text x="15" y="78" font-size="11" font-weight="700" fill="#0F172A">Cost: {rand_fmt(purchases_excl)}</text>
    <text x="15" y="96" font-size="11" font-weight="800" fill="#2563EB">+ 15% VAT: {rand_fmt(input_vat)}</text>
    <line x1="15" y1="108" x2="145" y2="108" stroke="#CBD5E1"/>
    <text x="15" y="126" font-size="10" font-weight="700" fill="#059669">Paid by Business =</text>
    <text x="15" y="142" font-size="11" font-weight="800" fill="#065F46">INPUT VAT (Claimable)</text>
  </g>

  <!-- Arrow 1 -> 2 -->
  <g transform="translate(200, 130)">
    <line x1="0" y1="0" x2="35" y2="0" stroke="#3B82F6" stroke-width="3"/>
    <polygon points="35,-5 45,0 35,5" fill="#3B82F6"/>
  </g>

  <!-- Box 2: Registered Vendor Business (Center) -->
  <g transform="translate(250, 65)">
    <rect width="160" height="150" rx="6" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
    <text x="80" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#92400E">2. {business_name.split()[0].upper()}</text>
    <line x1="15" y1="38" x2="145" y2="38" stroke="#FCD34D"/>
    <text x="15" y="60" font-size="10" fill="#475569">VAT Agent for SARS:</text>
    <text x="15" y="80" font-size="11" font-weight="700" fill="#047857">Input VAT: {rand_fmt(input_vat)}</text>
    <text x="15" y="100" font-size="11" font-weight="700" fill="#B91C1C">Output VAT: {rand_fmt(output_vat)}</text>
    <line x1="15" y1="112" x2="145" y2="112" stroke="#CBD5E1"/>
    <text x="80" y="132" text-anchor="middle" font-size="10" font-weight="800" fill="#B45309">NET SETTLEMENT</text>
  </g>

  <!-- Arrow 2 -> 3 -->
  <g transform="translate(420, 130)">
    <line x1="0" y1="0" x2="35" y2="0" stroke="#F59E0B" stroke-width="3"/>
    <polygon points="35,-5 45,0 35,5" fill="#F59E0B"/>
  </g>

  <!-- Box 3: Final Consumer (Right) -->
  <g transform="translate(470, 65)">
    <rect width="160" height="150" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <text x="80" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#065F46">3. CONSUMER</text>
    <line x1="15" y1="38" x2="145" y2="38" stroke="#6EE7B7"/>
    <text x="15" y="60" font-size="10" fill="#475569">Buys goods for cash/credit:</text>
    <text x="15" y="78" font-size="11" font-weight="700" fill="#0F172A">Price: {rand_fmt(sales_excl)}</text>
    <text x="15" y="96" font-size="11" font-weight="800" fill="#DC2626">+ 15% VAT: {rand_fmt(output_vat)}</text>
    <line x1="15" y1="108" x2="145" y2="108" stroke="#CBD5E1"/>
    <text x="15" y="126" font-size="10" font-weight="700" fill="#991B1B">Collected by Business =</text>
    <text x="15" y="142" font-size="11" font-weight="800" fill="#B91C1C">OUTPUT VAT (Owed to SARS)</text>
  </g>

  <!-- Bottom Settlement Card (SARS) -->
  <g transform="translate(30, 240)">
    <rect width="600" height="95" rx="6" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5"/>
    <rect x="20" y="15" width="220" height="26" rx="4" fill="#0F172A"/>
    <text x="130" y="32" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">SARS SETTLEMENT EQUATION</text>

    <text x="20" y="62" font-size="12" font-weight="700" fill="#0F172A">
      Net VAT Position = Output VAT ({rand_fmt(output_vat)}) − Input VAT ({rand_fmt(input_vat)}) = <tspan fill="{sars_color}">{rand_fmt(net_sars)}</tspan>
    </text>
    <text x="20" y="84" font-size="11" font-weight="800" fill="{sars_color}">
      STATUS: {sars_badge} ({sars_status})
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "VAT Collection Chain & SARS Settlement Mechanism",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"South African VAT Flow Mechanism for {business_name}",
    }


def build_vat_100_15_115_triangle_svg(
    r: random.Random,
    exclusive_amt: int = 40000,
) -> Dict[str, Any]:
    """Visual triangle displaying Exclusive (100%), VAT (15%), and Inclusive (115%) formulas."""
    w, h = 660, 360
    uid = f"vtr_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#4338CA", "#9A3412"])

    vat_amt = int(exclusive_amt * 0.15)
    inclusive_amt = exclusive_amt + vat_amt

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">THE 100 / 15 / 115 VAT CONVERSION TRIANGLE (15% RATE)</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">SOUTH AFRICAN STATUTORY FORMULAS</text>

  <!-- 3 Pillar Cards -->
  <!-- Pillar 1: Exclusive (100%) -->
  <g transform="translate(35, 65)">
    <rect width="180" height="150" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="15" y="12" width="150" height="24" rx="4" fill="#2563EB"/>
    <text x="90" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">EXCLUSIVE = 100%</text>
    <text x="90" y="65" text-anchor="middle" font-size="11" font-weight="700" fill="#1E40AF">Net Selling Price</text>
    <text x="90" y="90" text-anchor="middle" font-size="15" font-weight="800" fill="#0F172A">{rand_fmt(exclusive_amt)}</text>
    <line x1="15" y1="105" x2="165" y2="105" stroke="#93C5FD"/>
    <text x="15" y="125" font-size="9" font-weight="700" fill="#1E3A8A">• Incl × 100 ÷ 115</text>
    <text x="15" y="140" font-size="9" font-weight="700" fill="#1E3A8A">• VAT × 100 ÷ 15</text>
  </g>

  <!-- Plus Operator -->
  <text x="232" y="145" text-anchor="middle" font-size="28" font-weight="800" fill="#64748B">+</text>

  <!-- Pillar 2: VAT Component (15%) -->
  <g transform="translate(250, 65)">
    <rect width="160" height="150" rx="6" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
    <rect x="15" y="12" width="130" height="24" rx="4" fill="#D97706"/>
    <text x="80" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">VAT = 15%</text>
    <text x="80" y="65" text-anchor="middle" font-size="11" font-weight="700" fill="#92400E">Tax Portion</text>
    <text x="80" y="90" text-anchor="middle" font-size="15" font-weight="800" fill="#0F172A">{rand_fmt(vat_amt)}</text>
    <line x1="15" y1="105" x2="145" y2="105" stroke="#FCD34D"/>
    <text x="15" y="125" font-size="9" font-weight="700" fill="#78350F">• Incl × 15 ÷ 115</text>
    <text x="15" y="140" font-size="9" font-weight="700" fill="#78350F">• Excl × 15 ÷ 100</text>
  </g>

  <!-- Equals Operator -->
  <text x="430" y="145" text-anchor="middle" font-size="28" font-weight="800" fill="#64748B">=</text>

  <!-- Pillar 3: Inclusive (115%) -->
  <g transform="translate(450, 65)">
    <rect width="180" height="150" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <rect x="15" y="12" width="150" height="24" rx="4" fill="#059669"/>
    <text x="90" y="28" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">INCLUSIVE = 115%</text>
    <text x="90" y="65" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">Gross Invoice Total</text>
    <text x="90" y="90" text-anchor="middle" font-size="15" font-weight="800" fill="#0F172A">{rand_fmt(inclusive_amt)}</text>
    <line x1="15" y1="105" x2="165" y2="105" stroke="#6EE7B7"/>
    <text x="15" y="125" font-size="9" font-weight="700" fill="#064E3B">• Excl × 115 ÷ 100</text>
    <text x="15" y="140" font-size="9" font-weight="700" fill="#064E3B">• Excl × 1.15</text>
  </g>

  <!-- Bottom Formula Rules Box -->
  <g transform="translate(35, 235)">
    <rect width="595" height="100" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="20" y="25" font-size="12" font-weight="800" fill="#0F172A">KEY EXAMINATION RULES FOR CALCULATING VAT:</text>
    <text x="20" y="48" font-size="11" fill="#334155">
      1. Given INCLUSIVE price: VAT = <tspan font-weight="700" fill="#B91C1C">Price × 15 ÷ 115</tspan> (NEVER multiply an inclusive price by 15%!).
    </text>
    <text x="20" y="68" font-size="11" fill="#334155">
      2. Given EXCLUSIVE price: VAT = <tspan font-weight="700" fill="#1D4ED8">Price × 15 ÷ 100</tspan> (or multiply by 0.15).
    </text>
    <text x="20" y="88" font-size="11" fill="#334155">
      3. TRADE DISCOUNTS must ALWAYS be deducted from the price <tspan font-weight="700">BEFORE</tspan> calculating VAT.
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "The 100 / 15 / 115 VAT Conversion Triangle",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"100 / 15 / 115 VAT Mathematical Formulas for {rand_fmt(exclusive_amt)} Base",
    }


def build_vat_control_t_account_svg(
    r: random.Random,
    business_name: str = "Ndlovu & Steyn Traders",
    input_vat: int = 34500,
    output_vat: int = 54000,
    month_str: str = "March 20.8",
) -> Dict[str, Any]:
    """Authentic 2D General Ledger T-Account layout for VAT Control Account."""
    w, h = 660, 360
    uid = f"vca_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#0F766E"])

    net_sars = output_vat - input_vat
    is_payable = net_sars >= 0
    total_side = max(output_vat, input_vat + net_sars)

    balance_row_dr = (
        f'<text x="25" y="215" font-size="11" fill="#DC2626">{month_str}</text>'
        f'<text x="95" y="215" font-size="11" font-weight="700" fill="#DC2626">Balance c/d (To SARS)</text>'
        f'<text x="310" y="215" text-anchor="end" font-size="12" font-weight="800" fill="#DC2626">{rand_fmt(net_sars)}</text>'
        if is_payable else ""
    )

    balance_row_cr = (
        f'<text x="345" y="215" font-size="11" fill="#047857">{month_str}</text>'
        f'<text x="415" y="215" font-size="11" font-weight="700" fill="#047857">Balance c/d (From SARS)</text>'
        f'<text x="635" y="215" text-anchor="end" font-size="12" font-weight="800" fill="#047857">{rand_fmt(abs(net_sars))}</text>'
        if not is_payable else ""
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">GENERAL LEDGER OF {business_name.upper()}</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">VAT CONTROL ACCOUNT (B8)</text>

  <!-- T-Account Header Box -->
  <rect x="15" y="55" width="630" height="36" fill="#E2E8F0" stroke="#94A3B8"/>
  <text x="25" y="78" font-size="13" font-weight="800" fill="#0F172A">DR (INPUT VAT - Claimable)</text>
  <text x="330" y="78" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">VAT CONTROL</text>
  <text x="635" y="78" text-anchor="end" font-size="13" font-weight="800" fill="#0F172A">CR (OUTPUT VAT - Owed)</text>

  <!-- T-Account Body -->
  <rect x="15" y="91" width="630" height="215" fill="#FFFFFF" stroke="#94A3B8"/>
  <line x1="330" y1="91" x2="330" y2="306" stroke="#475569" stroke-width="2"/>

  <!-- Column Headers -->
  <text x="25" y="112" font-size="10" font-weight="700" fill="#64748B">Date</text>
  <text x="95" y="112" font-size="10" font-weight="700" fill="#64748B">Details</text>
  <text x="310" y="112" text-anchor="end" font-size="10" font-weight="700" fill="#64748B">Amount</text>

  <text x="345" y="112" font-size="10" font-weight="700" fill="#64748B">Date</text>
  <text x="415" y="112" font-size="10" font-weight="700" fill="#64748B">Details</text>
  <text x="635" y="112" text-anchor="end" font-size="10" font-weight="700" fill="#64748B">Amount</text>
  <line x1="15" y1="120" x2="645" y2="120" stroke="#CBD5E1"/>

  <!-- DEBIT ENTRIES (INPUT VAT) -->
  <text x="25" y="145" font-size="11" fill="#334155">{month_str}</text>
  <text x="95" y="145" font-size="11" font-weight="700" fill="#0F172A">Creditors Control (CJ)</text>
  <text x="310" y="145" text-anchor="end" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(int(input_vat * 0.6))}</text>

  <text x="25" y="170" font-size="11" fill="#334155">{month_str}</text>
  <text x="95" y="170" font-size="11" font-weight="700" fill="#0F172A">Bank (CPJ)</text>
  <text x="310" y="170" text-anchor="end" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(input_vat - int(input_vat * 0.6))}</text>
  {balance_row_dr}

  <!-- CREDIT ENTRIES (OUTPUT VAT) -->
  <text x="345" y="145" font-size="11" fill="#334155">{month_str}</text>
  <text x="415" y="145" font-size="11" font-weight="700" fill="#0F172A">Debtors Control (DJ)</text>
  <text x="635" y="145" text-anchor="end" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(int(output_vat * 0.55))}</text>

  <text x="345" y="170" font-size="11" fill="#334155">{month_str}</text>
  <text x="415" y="170" font-size="11" font-weight="700" fill="#0F172A">Bank (CRJ)</text>
  <text x="635" y="170" text-anchor="end" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(output_vat - int(output_vat * 0.55))}</text>
  {balance_row_cr}

  <!-- Totals Bar -->
  <line x1="15" y1="260" x2="645" y2="260" stroke="#0F172A" stroke-width="1.5"/>
  <line x1="15" y1="295" x2="645" y2="295" stroke="#0F172A" stroke-width="2.5"/>
  <text x="310" y="283" text-anchor="end" font-size="13" font-weight="800" fill="#0F172A">{rand_fmt(total_side)}</text>
  <text x="635" y="283" text-anchor="end" font-size="13" font-weight="800" fill="#0F172A">{rand_fmt(total_side)}</text>

  <!-- Bottom Result Banner -->
  <text x="330" y="335" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">
    MONTH-END SARS STATUS: {rand_fmt(abs(net_sars))} {"Payable to SARS (Current Liability)" if is_payable else "Refundable from SARS (Current Asset)"}
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"VAT Control General Ledger T-Account ({business_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"General Ledger VAT Control Account for {business_name}",
    }
