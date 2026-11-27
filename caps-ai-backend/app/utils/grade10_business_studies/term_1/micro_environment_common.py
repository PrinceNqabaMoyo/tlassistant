"""Grade 10 Business Studies Term 1 Topic 1: Micro Environment.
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

def build_organogram_svg(
    company_name: str,
    top_title: str,
    middle_depts: List[str],
    lower_roles: List[str],
    seed: int,
) -> str:
    """Draws a publication-grade hierarchical organogram flowchart."""
    palette = [
        {"top_bg": "#1E3A8A", "top_border": "#172554", "mid_bg": "#4338CA", "mid_border": "#312E81", "low_bg": "#0D9488", "low_border": "#115E59"},
        {"top_bg": "#0F172A", "top_border": "#020617", "mid_bg": "#2563EB", "mid_border": "#1D4ED8", "low_bg": "#059669", "low_border": "#047857"},
        {"top_bg": "#312E81", "top_border": "#1E1B4B", "mid_bg": "#7C3AED", "mid_border": "#6D28D9", "low_bg": "#0284C7", "low_border": "#0369A1"},
    ]
    pal = palette[seed % len(palette)]

    dept_1 = middle_depts[0] if len(middle_depts) > 0 else "Marketing Dept"
    dept_2 = middle_depts[1] if len(middle_depts) > 1 else "Production Dept"
    dept_3 = middle_depts[2] if len(middle_depts) > 2 else "Finance Dept"
    dept_4 = middle_depts[3] if len(middle_depts) > 3 else "HR Dept"

    low_1 = lower_roles[0] if len(lower_roles) > 0 else "Sales Team"
    low_2 = lower_roles[1] if len(lower_roles) > 1 else "Plant Supervisors"
    low_3 = lower_roles[2] if len(lower_roles) > 2 else "Accounts Clerks"
    low_4 = lower_roles[3] if len(lower_roles) > 3 else "Recruitment Officer"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Background Canvas -->
  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header Banner -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Internal Organisational Structure (Organogram)</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#64748B">MICRO ENVIRONMENT</text>

  <!-- Connecting Tree Lines -->
  <!-- Top to Middle spine -->
  <line x1="370" y1="110" x2="370" y2="135" stroke="#94A3B8" stroke-width="2"/>
  <line x1="115" y1="135" x2="625" y2="135" stroke="#94A3B8" stroke-width="2"/>
  <line x1="115" y1="135" x2="115" y2="155" stroke="#94A3B8" stroke-width="2"/>
  <line x1="285" y1="135" x2="285" y2="155" stroke="#94A3B8" stroke-width="2"/>
  <line x1="455" y1="135" x2="455" y2="155" stroke="#94A3B8" stroke-width="2"/>
  <line x1="625" y1="135" x2="625" y2="155" stroke="#94A3B8" stroke-width="2"/>

  <!-- Middle to Lower spine -->
  <line x1="115" y1="210" x2="115" y2="245" stroke="#94A3B8" stroke-width="2" stroke-dasharray="3 3"/>
  <line x1="285" y1="210" x2="285" y2="245" stroke="#94A3B8" stroke-width="2" stroke-dasharray="3 3"/>
  <line x1="455" y1="210" x2="455" y2="245" stroke="#94A3B8" stroke-width="2" stroke-dasharray="3 3"/>
  <line x1="625" y1="210" x2="625" y2="245" stroke="#94A3B8" stroke-width="2" stroke-dasharray="3 3"/>

  <!-- TOP LEVEL MANAGEMENT NODE -->
  <rect x="270" y="65" width="200" height="46" rx="6" fill="{pal['top_bg']}" stroke="{pal['top_border']}" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="370" y="85" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#93C5FD">TOP MANAGEMENT (Strategic Level)</text>
  <text x="370" y="101" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{top_title}</text>

  <!-- MIDDLE LEVEL MANAGEMENT NODES (Functional Departments) -->
  <!-- Dept 1 -->
  <rect x="40" y="155" width="150" height="52" rx="5" fill="{pal['mid_bg']}" stroke="{pal['mid_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="115" y="174" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#E0E7FF">MIDDLE LEVEL</text>
  <text x="115" y="193" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{dept_1}</text>

  <!-- Dept 2 -->
  <rect x="210" y="155" width="150" height="52" rx="5" fill="{pal['mid_bg']}" stroke="{pal['mid_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="285" y="174" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#E0E7FF">MIDDLE LEVEL</text>
  <text x="285" y="193" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{dept_2}</text>

  <!-- Dept 3 -->
  <rect x="380" y="155" width="150" height="52" rx="5" fill="{pal['mid_bg']}" stroke="{pal['mid_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="455" y="174" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#E0E7FF">MIDDLE LEVEL</text>
  <text x="455" y="193" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{dept_3}</text>

  <!-- Dept 4 -->
  <rect x="550" y="155" width="150" height="52" rx="5" fill="{pal['mid_bg']}" stroke="{pal['mid_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="625" y="174" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#E0E7FF">MIDDLE LEVEL</text>
  <text x="625" y="193" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{dept_4}</text>

  <!-- LOWER LEVEL MANAGEMENT NODES (Operational/Supervisory) -->
  <!-- Low 1 -->
  <rect x="40" y="245" width="150" height="46" rx="5" fill="{pal['low_bg']}" stroke="{pal['low_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="115" y="263" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="#CCFBF1">LOWER / OPERATIONAL</text>
  <text x="115" y="280" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{low_1}</text>

  <!-- Low 2 -->
  <rect x="210" y="245" width="150" height="46" rx="5" fill="{pal['low_bg']}" stroke="{pal['low_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="285" y="263" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="#CCFBF1">LOWER / OPERATIONAL</text>
  <text x="285" y="280" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{low_2}</text>

  <!-- Low 3 -->
  <rect x="380" y="245" width="150" height="46" rx="5" fill="{pal['low_bg']}" stroke="{pal['low_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="455" y="263" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="#CCFBF1">LOWER / OPERATIONAL</text>
  <text x="455" y="280" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{low_3}</text>

  <!-- Low 4 -->
  <rect x="550" y="245" width="150" height="46" rx="5" fill="{pal['low_bg']}" stroke="{pal['low_border']}" stroke-width="1.2" filter="url(#shadow)"/>
  <text x="625" y="263" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="#CCFBF1">LOWER / OPERATIONAL</text>
  <text x="625" y="280" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="#FFFFFF">{low_4}</text>

  <!-- Legend & Control Invariant -->
  <rect x="40" y="310" width="660" height="32" rx="4" fill="#F8FAFC" stroke="#E2E8F0"/>
  <circle cx="55" cy="326" r="5" fill="#10B981"/>
  <text x="68" y="330" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#0F172A">Control Invariant: Complete / Full Control by Business Management (Internal Operating System)</text>
</svg>"""


def build_micro_wheel_svg(
    company_name: str,
    highlight_function: str,
    function_labels: List[str],
    seed: int,
) -> str:
    """Draws a circular radial diagram showing General Management coordinating the Eight Business Functions."""
    palette = [
        {"center_bg": "#1E293B", "center_text": "#F8FAFC", "ring_stroke": "#CBD5E1", "node_bg": "#EEF2FF", "node_stroke": "#6366F1", "hi_bg": "#DC2626", "hi_text": "#FFFFFF"},
        {"center_bg": "#0F172A", "center_text": "#F8FAFC", "ring_stroke": "#94A3B8", "node_bg": "#F0FDF4", "node_stroke": "#22C55E", "hi_bg": "#EA580C", "hi_text": "#FFFFFF"},
        {"center_bg": "#1E1B4B", "center_text": "#F8FAFC", "ring_stroke": "#A5B4FC", "node_bg": "#EFF6FF", "node_stroke": "#3B82F6", "hi_bg": "#7C3AED", "hi_text": "#FFFFFF"},
    ]
    pal = palette[seed % len(palette)]

    # 8 functions around a circle of radius 110 from center (370, 185)
    # Positions computed trigonometrically
    coords = [
        (370, 75),   # Top (0 deg)
        (450, 105),  # Top-Right (45 deg)
        (480, 185),  # Right (90 deg)
        (450, 265),  # Bottom-Right (135 deg)
        (370, 295),  # Bottom (180 deg)
        (290, 265),  # Bottom-Left (225 deg)
        (260, 185),  # Left (270 deg)
        (290, 105),  # Top-Left (315 deg)
    ]

    all_8_funcs = [
        "General Management",
        "Purchasing",
        "Production",
        "Marketing",
        "Public Relations",
        "Human Resources",
        "Administration",
        "Financial",
    ]
    if function_labels and len(function_labels) == 8:
        funcs = function_labels
    else:
        funcs = all_8_funcs

    nodes_svg = []
    lines_svg = []

    for i, (cx, cy) in enumerate(coords):
        fname = funcs[i]
        is_hi = (fname.lower() == highlight_function.lower()) or (highlight_function.lower() in fname.lower())
        bg = pal["hi_bg"] if is_hi else pal["node_bg"]
        stroke = pal["hi_bg"] if is_hi else pal["node_stroke"]
        text_fill = pal["hi_text"] if is_hi else "#1E293B"

        # connecting line to center
        lines_svg.append(f'<line x1="370" y1="185" x2="{cx}" y2="{cy}" stroke="{pal["ring_stroke"]}" stroke-width="1.8"/>')

        nodes_svg.append(f"""
    <g>
      <rect x="{cx - 55}" y="{cy - 18}" width="110" height="36" rx="5" fill="{bg}" stroke="{stroke}" stroke-width="1.5"/>
      <text x="{cx}" y="{cy + 4}" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="{text_fill}">{fname}</text>
    </g>""")

    lines_str = "\n".join(lines_svg)
    nodes_str = "\n".join(nodes_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Coordination of the Eight Business Functions</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#4338CA">INTERNAL OPERATING SYSTEM</text>

  <!-- Concentric Inner Circle Ring -->
  <circle cx="370" cy="185" r="110" fill="none" stroke="{pal['ring_stroke']}" stroke-width="1.5" stroke-dasharray="4 4"/>

  <!-- Radial Connector Lines -->
  {lines_str}

  <!-- Center Hub: General Management -->
  <circle cx="370" cy="185" r="48" fill="{pal['center_bg']}" stroke="#0F172A" stroke-width="2" filter="url(#shadow)"/>
  <text x="370" y="178" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#93C5FD">GENERAL</text>
  <text x="370" y="193" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#FFFFFF">MANAGEMENT</text>
  <text x="370" y="206" font-family="system-ui, -apple-system, sans-serif" font-size="8" font-weight="bold" text-anchor="middle" fill="#CBD5E1">(POLC)</text>

  <!-- Peripheral Business Function Badges -->
  {nodes_str}

  <!-- Footer Tagline -->
  <rect x="40" y="325" width="660" height="22" rx="4" fill="#F8FAFC"/>
  <text x="370" y="340" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#64748B">The micro environment encompasses all internal functions over which management exercises full control.</text>
</svg>"""


def build_resource_matrix_svg(
    company_name: str,
    human_desc: str,
    physical_desc: str,
    financial_desc: str,
    tech_desc: str,
    seed: int,
) -> str:
    """Draws a 4-quadrant organisational resource classification matrix."""
    colors = [
        {"hr": "#EFF6FF", "hr_b": "#3B82F6", "hr_t": "#1D4ED8", "ph": "#F0FDF4", "ph_b": "#22C55E", "ph_t": "#15803D", "fn": "#FEFCE8", "fn_b": "#EAB308", "fn_t": "#A16207", "tc": "#F5F3FF", "tc_b": "#8B5CF6", "tc_t": "#6D28D9"},
        {"hr": "#F0F9FF", "hr_b": "#0284C7", "hr_t": "#0369A1", "ph": "#ECFDF5", "ph_b": "#10B981", "ph_t": "#047857", "fn": "#FFFBEB", "fn_b": "#F59E0B", "fn_t": "#B45309", "tc": "#FAF5FF", "tc_b": "#A855F7", "tc_t": "#7E22CE"},
    ]
    c = colors[seed % len(colors)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Four Organisational Resource Categories</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#047857">CAPS RESOURCE MATRIX</text>

  <!-- Quadrant 1: Human Resources (Top-Left) -->
  <rect x="35" y="72" width="325" height="115" rx="6" fill="{c['hr']}" stroke="{c['hr_b']}" stroke-width="1.5"/>
  <rect x="35" y="72" width="325" height="28" rx="6" fill="{c['hr_b']}"/>
  <text x="50" y="91" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">1. HUMAN RESOURCES (Workforce)</text>
  <text x="50" y="120" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['hr_t']}">Asset: {human_desc}</text>
  <text x="50" y="142" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Employees, managers, technical skills, labor</text>
  <text x="50" y="162" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Focus: Recruitment, training, retention, performance</text>

  <!-- Quadrant 2: Physical Resources (Top-Right) -->
  <rect x="380" y="72" width="325" height="115" rx="6" fill="{c['ph']}" stroke="{c['ph_b']}" stroke-width="1.5"/>
  <rect x="380" y="72" width="325" height="28" rx="6" fill="{c['ph_b']}"/>
  <text x="395" y="91" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">2. PHYSICAL RESOURCES (Tangible Assets)</text>
  <text x="395" y="120" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['ph_t']}">Asset: {physical_desc}</text>
  <text x="395" y="142" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Raw materials, premises/buildings, machinery, fleet</text>
  <text x="395" y="162" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Focus: Operational maintenance, plant capacity</text>

  <!-- Quadrant 3: Financial Resources (Bottom-Left) -->
  <rect x="35" y="200" width="325" height="115" rx="6" fill="{c['fn']}" stroke="{c['fn_b']}" stroke-width="1.5"/>
  <rect x="35" y="200" width="325" height="28" rx="6" fill="{c['fn_b']}"/>
  <text x="50" y="219" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">3. FINANCIAL RESOURCES (Capital &amp; Funds)</text>
  <text x="50" y="248" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['fn_t']}">Funding: {financial_desc}</text>
  <text x="50" y="270" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Owner capital, retained profits, overdraft, bank loans</text>
  <text x="50" y="290" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Focus: Liquidity management, solvency, cash flow</text>

  <!-- Quadrant 4: Technological Resources (Bottom-Right) -->
  <rect x="380" y="200" width="325" height="115" rx="6" fill="{c['tc']}" stroke="{c['tc_b']}" stroke-width="1.5"/>
  <rect x="380" y="200" width="325" height="28" rx="6" fill="{c['tc_b']}"/>
  <text x="395" y="219" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">4. TECHNOLOGICAL RESOURCES (Digital/Intellectual)</text>
  <text x="395" y="248" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="{c['tc_t']}">Systems: {tech_desc}</text>
  <text x="395" y="270" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Proprietary software, online portal, automation, patents</text>
  <text x="395" y="290" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">• Focus: Competitive advantage, efficiency, cybersecurity</text>

  <!-- Footer -->
  <text x="370" y="338" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#64748B">Organisational resources are combined within the micro environment to generate sustainable competitive advantage.</text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_micro_env_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "organogram",
    organogram_vals: Optional[Tuple[str, str, List[str], List[str]]] = None,
    wheel_vals: Optional[Tuple[str, str, List[str]]] = None,
    matrix_vals: Optional[Tuple[str, str, str, str, str]] = None,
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

    if diagram_type == "wheel" and wheel_vals is not None:
        svg_content = build_micro_wheel_svg(wheel_vals[0], wheel_vals[1], wheel_vals[2], seed)
    elif diagram_type == "matrix" and matrix_vals is not None:
        svg_content = build_resource_matrix_svg(matrix_vals[0], matrix_vals[1], matrix_vals[2], matrix_vals[3], matrix_vals[4], seed)
    elif organogram_vals is not None:
        svg_content = build_organogram_svg(organogram_vals[0], organogram_vals[1], organogram_vals[2], organogram_vals[3], seed)
    else:
        svg_content = build_organogram_svg(
            "Apex Enterprises",
            "Chief Executive Officer (CEO)",
            ["Marketing Manager", "Production Manager", "Financial Manager", "HR Manager"],
            ["Sales Team", "Plant Supervisors", "Accounts Clerks", "Recruitment Officer"],
            seed,
        )

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Micro environment",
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
                {"step": "Identification of micro environment principles & definitions", "marks": 2},
                {"step": "Application of business function, organogram level, or resource analysis", "marks": 2},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"micro_environment_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["micro_environment_components_control"],
        "business_studies_format": {
            "modality": "rubric_concept_matching",
            "requires_organogram": (diagram_type == "organogram"),
            "requires_case_quote": True,
        },
    }
