"""Grade 10 Business Studies Term 1 Topic 2: The Market Environment.
Common Utilities, Formatters, Vector 2D SVG Spec Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple


def rand_fmt(val: float | int) -> str:
    """Formats monetary amounts with standard South African format (e.g. R50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        formatted = f"{int(abs_val):,}".replace(",", " ")
        return f"{sign}R{formatted}"
    formatted = f"{abs_val:,.2f}".replace(",", " ").replace(".", ",")
    return f"{sign}R{formatted}"


def num_fmt(val: float | int) -> str:
    """Formats raw numbers with space grouping (e.g. 50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        return f"{sign}{int(abs_val):,}".replace(",", " ")
    return f"{sign}{abs_val:,.2f}".replace(",", " ").replace(".", ",")


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders
# ---------------------------------------------------------------------------

def build_market_matrix_svg(
    company_name: str,
    customers_desc: str,
    suppliers_desc: str,
    intermediaries_desc: str,
    competitors_desc: str,
    seed: int,
) -> str:
    """Draws a 4-component Market Environment analytical matrix."""
    colors = [
        {"cust": "#EFF6FF", "cust_b": "#2563EB", "cust_t": "#1D4ED8", "supp": "#F0FDF4", "supp_b": "#16A34A", "supp_t": "#15803D", "inter": "#FEFCE8", "inter_b": "#CA8A04", "inter_t": "#854D0E", "comp": "#FEF2F2", "comp_b": "#DC2626", "comp_t": "#991B1B"},
        {"cust": "#F0F9FF", "cust_b": "#0284C7", "cust_t": "#0369A1", "supp": "#ECFDF5", "supp_b": "#059669", "supp_t": "#047857", "inter": "#FFFBEB", "inter_b": "#D97706", "inter_t": "#92400E", "comp": "#FFF1F2", "comp_b": "#E11D48", "comp_t": "#9F1239"},
    ]
    c = colors[seed % len(colors)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Canvas -->
  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Four Core Market Environment Components</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#0284C7">LIMITED CONTROL (INFLUENCE)</text>

  <!-- Quadrant 1: Consumers / Customers (Top-Left) -->
  <rect x="35" y="72" width="325" height="115" rx="6" fill="{c['cust']}" stroke="{c['cust_b']}" stroke-width="1.5"/>
  <rect x="35" y="72" width="325" height="28" rx="6" fill="{c['cust_b']}"/>
  <text x="50" y="91" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">1. CUSTOMERS / CONSUMERS (Target Market)</text>
  <text x="50" y="120" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['cust_t']}">Segment: {customers_desc}</text>
  <text x="50" y="142" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Final end-users with purchasing power</text>
  <text x="50" y="162" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Key task: Market research on changing buyer tastes</text>

  <!-- Quadrant 2: Suppliers (Top-Right) -->
  <rect x="380" y="72" width="325" height="115" rx="6" fill="{c['supp']}" stroke="{c['supp_b']}" stroke-width="1.5"/>
  <rect x="380" y="72" width="325" height="28" rx="6" fill="{c['supp_b']}"/>
  <text x="395" y="91" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">2. SUPPLIERS (Raw Material Inputs)</text>
  <text x="395" y="120" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['supp_t']}">Source: {suppliers_desc}</text>
  <text x="395" y="142" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Provide raw materials, stock, equipment, services</text>
  <text x="395" y="162" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Key task: Long-term contracts for fixed reliable pricing</text>

  <!-- Quadrant 3: Intermediaries (Bottom-Left) -->
  <rect x="35" y="200" width="325" height="115" rx="6" fill="{c['inter']}" stroke="{c['inter_b']}" stroke-width="1.5"/>
  <rect x="35" y="200" width="325" height="28" rx="6" fill="{c['inter_b']}"/>
  <text x="50" y="219" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">3. INTERMEDIARIES (Distribution Bridge)</text>
  <text x="50" y="248" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['inter_t']}">Channel: {intermediaries_desc}</text>
  <text x="50" y="270" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Wholesalers, retailers, brokers, transport logistics</text>
  <text x="50" y="290" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Key task: Bridge physical &amp; time gap to consumers</text>

  <!-- Quadrant 4: Competitors (Bottom-Right) -->
  <rect x="380" y="200" width="325" height="115" rx="6" fill="{c['comp']}" stroke="{c['comp_b']}" stroke-width="1.5"/>
  <rect x="380" y="200" width="325" height="28" rx="6" fill="{c['comp_b']}"/>
  <text x="395" y="219" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">4. COMPETITORS (Market Rivalry)</text>
  <text x="395" y="248" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['comp_t']}">Rivals: {competitors_desc}</text>
  <text x="395" y="270" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Businesses selling similar goods and services</text>
  <text x="395" y="290" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Key task: Competitive pricing &amp; superior quality</text>

  <!-- Footer -->
  <text x="370" y="338" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#64748B">The market environment cannot be controlled, but businesses can actively influence it through strategy.</text>
</svg>"""


def build_porters_five_forces_svg(
    company_name: str,
    buyer_power: str,
    supplier_power: str,
    substitutes_threat: str,
    new_entrants_threat: str,
    seed: int,
) -> str:
    """Draws a Porter's Five Forces competitive model diagram."""
    palette = [
        {"hub_bg": "#1E293B", "arrow": "#DC2626", "card_bg": "#EEF2FF", "card_b": "#6366F1"},
        {"hub_bg": "#0F172A", "arrow": "#EA580C", "card_bg": "#F0FDF4", "card_b": "#22C55E"},
        {"hub_bg": "#1E1B4B", "arrow": "#7C3AED", "card_bg": "#FDF2F8", "card_b": "#EC4899"},
    ]
    pal = palette[seed % len(palette)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
    <marker id="arrowhead" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="{pal['arrow']}"/>
    </marker>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Porter's Five Forces Competitive Analysis</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#6366F1">MARKET COMPETITIVE RIVALRY</text>

  <!-- Force 1: Threat of New Entrants (Top) -->
  <rect x="250" y="66" width="240" height="52" rx="6" fill="{pal['card_bg']}" stroke="{pal['card_b']}" stroke-width="1.3"/>
  <text x="370" y="86" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Threat of New Entrants</text>
  <text x="370" y="104" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" text-anchor="middle" fill="#475569">{new_entrants_threat}</text>
  <line x1="370" y1="120" x2="370" y2="148" stroke="{pal['arrow']}" stroke-width="2.5" marker-end="url(#arrowhead)"/>

  <!-- Force 2: Bargaining Power of Suppliers (Left) -->
  <rect x="35" y="155" width="200" height="60" rx="6" fill="{pal['card_bg']}" stroke="{pal['card_b']}" stroke-width="1.3"/>
  <text x="135" y="177" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Power of Suppliers</text>
  <text x="135" y="196" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" text-anchor="middle" fill="#475569">{supplier_power}</text>
  <line x1="237" y1="185" x2="268" y2="185" stroke="{pal['arrow']}" stroke-width="2.5" marker-end="url(#arrowhead)"/>

  <!-- Force 3: Competitive Rivalry (Center Hub) -->
  <rect x="275" y="152" width="190" height="66" rx="8" fill="{pal['hub_bg']}" stroke="#0F172A" stroke-width="2" filter="url(#shadow)"/>
  <text x="370" y="176" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#93C5FD">CENTRAL RIVALRY</text>
  <text x="370" y="194" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">Industry Competitors</text>
  <text x="370" y="208" font-family="system-ui, -apple-system, sans-serif" font-size="9" text-anchor="middle" fill="#CBD5E1">(Market Price &amp; Quality War)</text>

  <!-- Force 4: Bargaining Power of Buyers (Right) -->
  <rect x="505" y="155" width="200" height="60" rx="6" fill="{pal['card_bg']}" stroke="{pal['card_b']}" stroke-width="1.3"/>
  <text x="605" y="177" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Power of Buyers / Consumers</text>
  <text x="605" y="196" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" text-anchor="middle" fill="#475569">{buyer_power}</text>
  <line x1="503" y1="185" x2="472" y2="185" stroke="{pal['arrow']}" stroke-width="2.5" marker-end="url(#arrowhead)"/>

  <!-- Force 5: Threat of Substitute Products (Bottom) -->
  <rect x="250" y="248" width="240" height="52" rx="6" fill="{pal['card_bg']}" stroke="{pal['card_b']}" stroke-width="1.3"/>
  <text x="370" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Threat of Substitute Products</text>
  <text x="370" y="286" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" text-anchor="middle" fill="#475569">{substitutes_threat}</text>
  <line x1="370" y1="246" x2="370" y2="224" stroke="{pal['arrow']}" stroke-width="2.5" marker-end="url(#arrowhead)"/>

  <!-- Footer Tagline -->
  <rect x="40" y="318" width="660" height="26" rx="4" fill="#F8FAFC"/>
  <text x="370" y="335" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#64748B">Competitive forces determine market attractiveness, pricing boundaries, and industry profitability.</text>
</svg>"""


def build_supply_chain_flow_svg(
    company_name: str,
    supplier_name: str,
    intermediary_name: str,
    consumer_name: str,
    seed: int,
) -> str:
    """Draws a horizontal supply chain distribution flow: Supplier -> Producer -> Intermediary -> Consumer."""
    colors = [
        {"bg1": "#ECFDF5", "b1": "#10B981", "bg2": "#EFF6FF", "b2": "#3B82F6", "bg3": "#FEFCE8", "b3": "#EAB308", "bg4": "#FAF5FF", "b4": "#A855F7"},
        {"bg1": "#F0FDF4", "b1": "#22C55E", "bg2": "#F0F9FF", "b2": "#0284C7", "bg3": "#FFFBEB", "b3": "#F59E0B", "bg4": "#F5F3FF", "b4": "#8B5CF6"},
    ]
    c = colors[seed % len(colors)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
    <marker id="chainarrow" markerWidth="9" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 9 3, 0 6" fill="#3B82F6"/>
    </marker>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Supply Chain and Intermediary Distribution Flow</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#059669">DISTRIBUTION CHANNEL</text>

  <!-- Step 1: Suppliers -->
  <rect x="35" y="95" width="145" height="135" rx="8" fill="{c['bg1']}" stroke="{c['b1']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="35" y="95" width="145" height="28" rx="8" fill="{c['b1']}"/>
  <text x="107" y="114" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">1. SUPPLIERS</text>
  <text x="107" y="145" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#047857">{supplier_name}</text>
  <text x="107" y="170" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">Extracts / sells raw</text>
  <text x="107" y="185" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">materials &amp; components</text>
  <text x="107" y="212" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" text-anchor="middle" fill="#065F46">Procurement Input</text>

  <!-- Connector 1 -->
  <line x1="182" y1="162" x2="207" y2="162" stroke="#3B82F6" stroke-width="2.5" marker-end="url(#chainarrow)"/>

  <!-- Step 2: Manufacturer / Producer -->
  <rect x="210" y="95" width="145" height="135" rx="8" fill="{c['bg2']}" stroke="{c['b2']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="210" y="95" width="145" height="28" rx="8" fill="{c['b2']}"/>
  <text x="282" y="114" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">2. PRODUCER</text>
  <text x="282" y="145" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1D4ED8">{company_name}</text>
  <text x="282" y="170" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">Processes &amp; assembles</text>
  <text x="282" y="185" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">finished products</text>
  <text x="282" y="212" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" text-anchor="middle" fill="#1E40AF">Production Function</text>

  <!-- Connector 2 -->
  <line x1="357" y1="162" x2="382" y2="162" stroke="#3B82F6" stroke-width="2.5" marker-end="url(#chainarrow)"/>

  <!-- Step 3: Intermediaries -->
  <rect x="385" y="95" width="145" height="135" rx="8" fill="{c['bg3']}" stroke="{c['b3']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="385" y="95" width="145" height="28" rx="8" fill="{c['b3']}"/>
  <text x="457" y="114" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">3. INTERMEDIARIES</text>
  <text x="457" y="145" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#854D0E">{intermediary_name}</text>
  <text x="457" y="170" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">Wholesaler / Retailer</text>
  <text x="457" y="185" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">distributes &amp; stocks</text>
  <text x="457" y="212" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" text-anchor="middle" fill="#A16207">Bridge The Gap</text>

  <!-- Connector 3 -->
  <line x1="532" y1="162" x2="557" y2="162" stroke="#3B82F6" stroke-width="2.5" marker-end="url(#chainarrow)"/>

  <!-- Step 4: Final Consumers -->
  <rect x="560" y="95" width="145" height="135" rx="8" fill="{c['bg4']}" stroke="{c['b4']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="560" y="95" width="145" height="28" rx="8" fill="{c['b4']}"/>
  <text x="632" y="114" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">4. CONSUMERS</text>
  <text x="632" y="145" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#6D28D9">{consumer_name}</text>
  <text x="632" y="170" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">Purchases for personal</text>
  <text x="632" y="185" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#475569">use / consumption</text>
  <text x="632" y="212" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" text-anchor="middle" fill="#581C87">End-User Market</text>

  <!-- Distribution Highlights Banner -->
  <rect x="35" y="252" width="670" height="74" rx="6" fill="#F1F5F9" stroke="#E2E8F0"/>
  <text x="50" y="274" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#0F172A">Role of Intermediaries in South Africa:</text>
  <text x="50" y="294" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Wholesalers break bulk; retailers provide convenient local access for end-consumers.</text>
  <text x="50" y="312" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Examples: Spar, Pick 'n Pay, Builders Warehouse, independent transport operators, and brokers.</text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_market_env_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "matrix",
    matrix_vals: Optional[Tuple[str, str, str, str, str]] = None,
    porters_vals: Optional[Tuple[str, str, str, str, str]] = None,
    chain_vals: Optional[Tuple[str, str, str, str]] = None,
    misconception_tags: Optional[List[str]] = None,
    marks: int = 4,
    difficulty: str = "medium",
    mode: str = "compound",
) -> Dict[str, Any]:
    """Factory creating fully-compliant 6-pillar question payload with dynamic vector SVG diagram."""
    rng = random.Random(seed)
    shuffled_options = list(distractors[:3])
    shuffled_options.append(correct)
    rng.shuffle(shuffled_options)
    correct_idx = shuffled_options.index(correct)

    if diagram_type == "porters" and porters_vals is not None:
        svg_content = build_porters_five_forces_svg(porters_vals[0], porters_vals[1], porters_vals[2], porters_vals[3], porters_vals[4], seed)
    elif diagram_type == "chain" and chain_vals is not None:
        svg_content = build_supply_chain_flow_svg(chain_vals[0], chain_vals[1], chain_vals[2], chain_vals[3], seed)
    elif matrix_vals is not None:
        svg_content = build_market_matrix_svg(matrix_vals[0], matrix_vals[1], matrix_vals[2], matrix_vals[3], matrix_vals[4], seed)
    else:
        svg_content = build_market_matrix_svg(
            "Apex Enterprise",
            "Retail supermarket shoppers",
            "Local organic farmers",
            "Regional grocery wholesalers",
            "National supermarket chains",
            seed,
        )

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "The market environment",
        "grade": "10",
        "subject": "Business Studies",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "difficulty": difficulty,
        "mode": mode,
        "title": title,
        "question_text": prompt,
        "options": shuffled_options,
        "correct_answer": correct,
        "correct_option_index": correct_idx,
        "solution_steps": steps_text,
        "marking_schema": {
            "type": "rubric_concept_matching",
            "marks_allocated": marks,
            "distribution": [
                {"step": "Identification of market environment principles & definitions", "marks": 2},
                {"step": "Application of consumer, supplier, intermediary, or competitive force analysis", "marks": 2},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"market_environment_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["market_environment_degree_of_control"],
        "business_studies_format": {
            "modality": "rubric_concept_matching",
            "requires_market_matrix": (diagram_type == "matrix"),
            "requires_case_quote": True,
        },
    }
