"""Grade 11 Business Studies - Term 3 - Topic 11: Transformation of a business plan into an action plan.
Common utilities, SA enterprise scenario bank, vector SVG diagram builders, and 6-pillar factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero diagram description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Scenarios Bank
# ---------------------------------------------------------------------------

SA_PROJECT_SCENARIOS = [
    {
        "company": "Inkwenkwezi Logistics (Pty) Ltd",
        "founder": "Sipho Ndlovu",
        "location": "Durban Harbour, KwaZulu-Natal",
        "sector": "Cold-chain Freight Logistics",
        "goal": "commission a 50-vehicle refrigerated fleet and depot within 9 months",
        "wbs_packages": ["Depot Lease & Cold Storage Retrofit", "Fleet Acquisition & Telematics", "Driver Recruitment & Compliance", "Client Distribution Contracts"],
        "critical_path_tasks": ["Secure Municipal Zoning", "Procure Refrigerated Trucks", "Install Cold Chain Solar Backup", "Commercial Fleet Launch"],
    },
    {
        "company": "Karoo Agri-Solar Solutions",
        "founder": "Annatjie van der Merwe",
        "location": "De Aar, Northern Cape",
        "sector": "Renewable Agrivoltaics",
        "goal": "install 12 commercial solar water pumping microgrids across livestock farms within 6 months",
        "wbs_packages": ["Geotechnical Land Surveys", "Inverter & Panel Procurement", "Borehole Piping & Electrical", "Farmer Cooperative Handover"],
        "critical_path_tasks": ["EIA Environmental Sign-off", "Import Tier-1 Inverters", "Commission Grid Inverters", "Final Operational Sign-off"],
    },
    {
        "company": "Soweto Digital Hub & MakerSpace",
        "founder": "Lerato Khumalo",
        "location": "Vilakazi Precinct, Orlando West, Gauteng",
        "sector": "Tech Incubator & Community Lab",
        "goal": "launch a 60-seat youth coding academy and 3D prototyping lab within 4 months",
        "wbs_packages": ["Heritage Building Renovation", "Fibre Backbone & Workstations", "Syllabus Accreditation & MICT SETA", "Cohort Marketing & Intake"],
        "critical_path_tasks": ["Lease Agreement Finalisation", "High-Speed Fibre Splicing", "Hardware Installation", "Academy Opening Ceremony"],
    },
    {
        "company": "Polokwane Fresh Harvest Agro-Processing",
        "founder": "Khomotso Phiri",
        "location": "Polokwane Industrial Park, Limpopo",
        "sector": "Subtropical Fruit Canning & Pulping",
        "goal": "automate a 2,000 litre/hour mango drying and packaging line within 8 months",
        "wbs_packages": ["Food Safety HACCP Facility Prep", "Industrial Dehydrator Import", "Quality Control Lab Setup", "Retail Listing with National Supermarkets"],
        "critical_path_tasks": ["Factory Floor Resurfacing", "Machinery Customs Clearance", "HACCP Audit Certification", "First Mass Production Run"],
    },
    {
        "company": "Ethekwini Eco-Apparel Cooperative",
        "founder": "Nomusa Zondi",
        "location": "Hammarsdale, KwaZulu-Natal",
        "sector": "Sustainable Textile & School Uniforms",
        "goal": "scale production to 15,000 organic cotton school uniforms per term within 5 months",
        "wbs_packages": ["Raw Cotton Sourcing from Makhatini", "Industrial Sewing Machine Leasing", "Pattern Cutting Digitisation", "Department of Education Tender Delivery"],
        "critical_path_tasks": ["Secure Cotton Supply Contract", "Install Cutting Plotters", "Operator Skills Upskilling", "Tender Consignment Delivery"],
    },
    {
        "company": "Kalahari Artisanal Salt & Botanicals",
        "founder": "Willem Bok",
        "location": "Upington, Northern Cape",
        "sector": "Specialty Food & Cosmetic Mineral Salts",
        "goal": "secure export accreditation to the European Union and build automated packaging line in 7 months",
        "wbs_packages": ["Mine Health & Safety Re-certification", "Automated Vacuum Packing Line", "EU Organic Certification Audit", "Rotterdam Logistics Channel Setup"],
        "critical_path_tasks": ["Brine Pan Extraction Upgrade", "Packaging Line Delivery", "International Organic Audit", "First Sea-Freight Container Dispatch"],
    },
]


# ---------------------------------------------------------------------------
# SVG Diagram Builders (VECTOR_2D_OR_GRAPH) with Seed-Varied Execution
# ---------------------------------------------------------------------------

def build_gantt_chart_timeline_svg(
    tasks: Optional[List[Dict[str, Any]]] = None,
    current_week: Optional[int] = None,
    seed: int = 101,
) -> Dict[str, Any]:
    """Builds a publication-grade multi-week Gantt chart SVG with dependencies,

    progress bars, milestone diamonds, seed badges, and critical path highlighting.
    """
    rng = random.Random(seed)
    if current_week is None:
        current_week = rng.choice([3, 4, 5])

    prog_t2 = rng.choice([70, 75, 80, 85])
    prog_t3 = rng.choice([40, 50, 55, 60])
    prog_t4 = rng.choice([20, 25, 30, 35])

    if not tasks:
        tasks = [
            {"name": "1. Strategic Project Scoping", "start": 1, "duration": 2, "progress": 100, "critical": True},
            {"name": "2. Lease & Municipal Permits", "start": 2, "duration": 3, "progress": prog_t2, "critical": True},
            {"name": "3. Procure Capital Equipment", "start": 3, "duration": 4, "progress": prog_t3, "critical": True},
            {"name": "4. Staff Recruitment & Training", "start": 4, "duration": 3, "progress": prog_t4, "critical": False},
            {"name": "5. Systems Testing & Dry Run", "start": 6, "duration": 2, "progress": 0, "critical": True},
            {"name": "6. Commercial Venture Launch", "start": 8, "duration": 1, "progress": 0, "critical": True, "milestone": True},
        ]

    total_weeks = 8
    width = 720
    height = 360
    left_margin = 220
    right_margin = 30
    chart_width = width - left_margin - right_margin
    week_width = chart_width / total_weeks
    header_y = 50
    row_height = 42

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        # Title and Seed Badge
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">PROJECT ACTION PLAN — MULTI-WEEK GANTT SCHEDULE</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="36" x2="{width - 20}" y2="36" stroke="#e2e8f0" stroke-width="1.5"/>',
        # Task header
        f'<rect x="20" y="{header_y}" width="{left_margin - 30}" height="30" fill="#0284c7" rx="4"/>',
        f'<text x="30" y="{header_y + 19}" font-size="12" font-weight="700" fill="#ffffff">WORK PACKAGE / TASK</text>',
    ]

    # Week column headers
    for w in range(1, total_weeks + 1):
        x = left_margin + (w - 1) * week_width
        is_current = (w == current_week)
        bg_col = "#38bdf8" if is_current else "#f1f5f9"
        text_col = "#0f172a" if not is_current else "#0369a1"
        svg_parts.append(
            f'<rect x="{x}" y="{header_y}" width="{week_width - 2}" height="30" fill="{bg_col}" rx="3"/>'
            f'<text x="{x + week_width / 2}" y="{header_y + 19}" text-anchor="middle" font-size="11" font-weight="700" fill="{text_col}">Wk {w}</text>'
        )

    # Grid vertical lines
    for w in range(total_weeks + 1):
        x = left_margin + w * week_width
        svg_parts.append(f'<line x1="{x}" y1="{header_y + 35}" x2="{x}" y2="{header_y + 35 + len(tasks) * row_height}" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="2,2"/>')

    # Current week indicator line
    now_x = left_margin + (current_week - 0.5) * week_width
    svg_parts.append(
        f'<line x1="{now_x}" y1="{header_y}" x2="{now_x}" y2="{header_y + 35 + len(tasks) * row_height + 15}" stroke="#ef4444" stroke-width="2" stroke-dasharray="4,3"/>'
        f'<text x="{now_x}" y="{header_y + 35 + len(tasks) * row_height + 26}" text-anchor="middle" font-size="10" font-weight="700" fill="#dc2626">Status Check: Wk {current_week}</text>'
    )

    # Task rows
    for idx, t in enumerate(tasks):
        y = header_y + 38 + idx * row_height
        is_crit = t.get("critical", False)
        is_mile = t.get("milestone", False)
        prog = t.get("progress", 0)

        # Alternating row background
        row_bg = "#ffffff" if idx % 2 == 0 else "#f8fafc"
        svg_parts.append(f'<rect x="20" y="{y}" width="{width - 40}" height="{row_height - 4}" fill="{row_bg}" rx="4"/>')

        # Task name label
        crit_badge = " [CRITICAL]" if is_crit else ""
        label_col = "#dc2626" if is_crit else "#1e293b"
        safe_name = html.escape(t["name"] + crit_badge)
        svg_parts.append(f'<text x="28" y="{y + 22}" font-size="11" font-weight="600" fill="{label_col}">{safe_name}</text>')

        # Bar positioning
        start_w = t["start"]
        dur = t["duration"]
        bar_x = left_margin + (start_w - 1) * week_width + 4
        bar_w = dur * week_width - 8
        bar_y = y + 8
        bar_h = row_height - 20

        if is_mile:
            # Milestone diamond
            cx = bar_x + 12
            cy = bar_y + bar_h / 2
            svg_parts.append(
                f'<polygon points="{cx},{cy - 10} {cx + 10},{cy} {cx},{cy + 10} {cx - 10},{cy}" fill="#f59e0b" stroke="#b45309" stroke-width="2"/>'
                f'<text x="{cx + 16}" y="{cy + 4}" font-size="10" font-weight="700" fill="#b45309">Milestone: Launch Gate</text>'
            )
        else:
            bar_fill = "#f87171" if is_crit else "#60a5fa"
            bar_stroke = "#b91c1c" if is_crit else "#1d4ed8"
            svg_parts.append(f'<rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" fill="{bar_fill}" stroke="{bar_stroke}" stroke-width="1.5" rx="4"/>')

            # Progress overlay
            if prog > 0:
                prog_w = bar_w * (prog / 100.0)
                prog_fill = "#b91c1c" if is_crit else "#1d4ed8"
                svg_parts.append(f'<rect x="{bar_x}" y="{bar_y}" width="{prog_w}" height="{bar_h}" fill="{prog_fill}" rx="4"/>')

            # Progress text
            svg_parts.append(f'<text x="{bar_x + bar_w / 2}" y="{bar_y + 13}" text-anchor="middle" font-size="9" font-weight="700" fill="#ffffff">{prog}% Done</text>')

    # Legend
    leg_y = height - 20
    svg_parts.extend([
        f'<rect x="30" y="{leg_y - 10}" width="14" height="10" fill="#f87171" stroke="#b91c1c" stroke-width="1"/>',
        f'<text x="50" y="{leg_y - 1}" font-size="10" fill="#334155">Critical Path (Zero Slack)</text>',
        f'<rect x="210" y="{leg_y - 10}" width="14" height="10" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1"/>',
        f'<text x="230" y="{leg_y - 1}" font-size="10" fill="#334155">Standard Task (With Float)</text>',
        f'<polygon points="410,{leg_y - 5} 416,{leg_y} 410,{leg_y + 5} 404,{leg_y}" fill="#f59e0b" stroke="#b45309" stroke-width="1"/>',
        f'<text x="424" y="{leg_y - 1}" font-size="10" fill="#334155">Key Milestone Target</text>',
        f'<line x1="560" y1="{leg_y - 5}" x2="585" y2="{leg_y - 5}" stroke="#ef4444" stroke-width="2" stroke-dasharray="3,2"/>',
        f'<text x="592" y="{leg_y - 1}" font-size="10" fill="#dc2626">Current Reporting Date</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


def build_work_breakdown_structure_tree_svg(
    project_title: str = "New Commercial Venture Launch",
    seed: int = 101,
) -> Dict[str, Any]:
    """Builds a publication-grade 3-tier hierarchical WBS diagram decomposing

    a business launch into Operations, Marketing, Legal, and Finance work packages.
    """
    rng = random.Random(seed)
    width = 720
    height = 360

    hl_branch = rng.choice(["1.0", "2.0", "3.0", "4.0"])

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">WORK BREAKDOWN STRUCTURE (WBS) — 3-TIER DECOMPOSITION</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="36" x2="{width - 20}" y2="36" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    # Level 1: Root Project Box
    root_w = 260
    root_h = 42
    root_x = (width - root_w) / 2
    root_y = 50
    svg_parts.extend([
        f'<rect x="{root_x}" y="{root_y}" width="{root_w}" height="{root_h}" fill="#1e3a8a" rx="6" stroke="#172554" stroke-width="2"/>',
        f'<text x="{width / 2}" y="{root_y + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#93c5fd">LEVEL 1: OVERALL PROJECT</text>',
        f'<text x="{width / 2}" y="{root_y + 33}" text-anchor="middle" font-size="12" font-weight="700" fill="#ffffff">{html.escape(project_title)}</text>',
    ])

    # Level 2: 4 Functional Branches
    branches = [
        {"code": "1.0", "title": "Operations & Tech", "packages": ["1.1 Premises Fitout", "1.2 Capital Machinery"]},
        {"code": "2.0", "title": "Marketing & Sales", "packages": ["2.1 Branding & Website", "2.2 Launch Campaign"]},
        {"code": "3.0", "title": "Legal & Compliance", "packages": ["3.1 CIPC & SARS Reg", "3.2 Health & Safety OHS"]},
        {"code": "4.0", "title": "Finance & Admin", "packages": ["4.1 Banking & POS", "4.2 Working Capital Loan"]},
    ]

    l2_y = 135
    l3_y = 220
    b_width = 150
    spacing = (width - 40 - (4 * b_width)) / 3

    # Main trunk lines from root
    trunk_split_y = 105
    svg_parts.append(f'<line x1="{width / 2}" y1="{root_y + root_h}" x2="{width / 2}" y2="{trunk_split_y}" stroke="#475569" stroke-width="2"/>')
    svg_parts.append(f'<line x1="{20 + b_width / 2}" y1="{trunk_split_y}" x2="{width - 20 - b_width / 2}" y2="{trunk_split_y}" stroke="#475569" stroke-width="2"/>')

    for i, b in enumerate(branches):
        bx = 20 + i * (b_width + spacing)
        cx = bx + b_width / 2
        is_hl = (b["code"] == hl_branch)

        # Connecting drop line to Level 2
        svg_parts.append(f'<line x1="{cx}" y1="{trunk_split_y}" x2="{cx}" y2="{l2_y}" stroke="#475569" stroke-width="2"/>')

        box_fill = "#0369a1" if is_hl else "#0284c7"
        box_stroke = "#f59e0b" if is_hl else "#0369a1"
        box_sw = "3" if is_hl else "1.5"

        # Level 2 Box
        svg_parts.extend([
            f'<rect x="{bx}" y="{l2_y}" width="{b_width}" height="48" fill="{box_fill}" rx="5" stroke="{box_stroke}" stroke-width="{box_sw}"/>',
            f'<text x="{cx}" y="{l2_y + 18}" text-anchor="middle" font-size="10" font-weight="700" fill="#e0f2fe">LEVEL 2: {b["code"]}</text>',
            f'<text x="{cx}" y="{l2_y + 34}" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">{b["title"]}</text>',
        ])

        # Connecting drop line from Level 2 to Level 3 packages
        svg_parts.append(f'<line x1="{cx}" y1="{l2_y + 48}" x2="{cx}" y2="{l3_y}" stroke="#64748b" stroke-width="1.5"/>')

        # Level 3 Work Packages (2 per branch)
        for j, pkg in enumerate(b["packages"]):
            py = l3_y + j * 54
            svg_parts.extend([
                f'<line x1="{cx}" y1="{l3_y}" x2="{cx}" y2="{py + 20}" stroke="#64748b" stroke-width="1.5"/>',
                f'<rect x="{bx + 5}" y="{py}" width="{b_width - 10}" height="42" fill="#ffffff" rx="4" stroke="#94a3b8" stroke-width="1.2"/>',
                f'<rect x="{bx + 5}" y="{py}" width="5" height="42" fill="#38bdf8" rx="2"/>',
                f'<text x="{bx + 14}" y="{py + 17}" font-size="9" font-weight="700" fill="#0284c7">LEVEL 3: PACKAGE</text>',
                f'<text x="{bx + 14}" y="{py + 32}" font-size="10" font-weight="600" fill="#1e293b">{pkg}</text>',
            ])

    # Footer note
    svg_parts.extend([
        f'<text x="{width / 2}" y="{height - 12}" text-anchor="middle" font-size="10" fill="#64748b">Hierarchy Rule: 100% Rule — Sub-tasks at Level 3 must collectively equal 100% of the parent deliverable at Level 2.</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


def build_critical_path_network_svg(
    nodes: Optional[List[Dict[str, Any]]] = None,
    seed: int = 101,
) -> Dict[str, Any]:
    """Builds an Activity-on-Node (AON) critical path network diagram SVG

    displaying Earliest Start (ES), Duration (D), and Latest Finish (LF).
    """
    rng = random.Random(seed)
    width = 720
    height = 360

    dur_a = rng.choice([2, 3, 4])
    dur_b = rng.choice([3, 4, 5])
    dur_c = rng.choice([2, 3])
    dur_d = rng.choice([4, 5, 6])
    dur_e = rng.choice([2, 3])
    dur_f = 1

    # Calculations
    es_a = 0
    lf_a = dur_a
    es_b = lf_a
    lf_b = es_b + dur_b
    es_c = lf_a
    es_d = lf_b
    lf_d = es_d + dur_d
    es_e = es_c + dur_c
    es_f = lf_d
    lf_f = es_f + dur_f
    lf_e = es_f
    lf_c = lf_e - dur_e

    net_nodes = [
        {"id": "A", "name": "Permits", "es": es_a, "dur": dur_a, "lf": lf_a, "x": 50, "y": 140, "crit": True},
        {"id": "B", "name": "Civil Works", "es": es_b, "dur": dur_b, "lf": lf_b, "x": 210, "y": 80, "crit": True},
        {"id": "C", "name": "Marketing", "es": es_c, "dur": dur_c, "lf": lf_c, "x": 210, "y": 200, "crit": False},
        {"id": "D", "name": "Equipment", "es": es_d, "dur": dur_d, "lf": lf_d, "x": 380, "y": 80, "crit": True},
        {"id": "E", "name": "Staff Train", "es": es_e, "dur": dur_e, "lf": lf_e, "x": 380, "y": 200, "crit": False},
        {"id": "F", "name": "Launch", "es": es_f, "dur": dur_f, "lf": lf_f, "x": 560, "y": 140, "crit": True},
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">CRITICAL PATH ANALYSIS (CPA) — ACTIVITY-ON-NODE NETWORK</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="36" x2="{width - 20}" y2="36" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    node_w = 90
    node_h = 60

    connections = [
        ("A", "B", True),
        ("A", "C", False),
        ("B", "D", True),
        ("C", "E", False),
        ("D", "F", True),
        ("E", "F", False),
    ]

    # Draw arrow connections first
    for src_id, dst_id, is_crit in connections:
        src = next(n for n in net_nodes if n["id"] == src_id)
        dst = next(n for n in net_nodes if n["id"] == dst_id)
        x1 = src["x"] + node_w
        y1 = src["y"] + node_h / 2
        x2 = dst["x"]
        y2 = dst["y"] + node_h / 2

        stroke_col = "#dc2626" if is_crit else "#94a3b8"
        stroke_w = "3" if is_crit else "1.5"
        dash = "" if is_crit else ' stroke-dasharray="4,3"'

        svg_parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke_col}" stroke-width="{stroke_w}"{dash}/>')
        # Arrowhead
        arr_col = "#dc2626" if is_crit else "#94a3b8"
        svg_parts.append(f'<polygon points="{x2},{y2} {x2 - 8},{y2 - 5} {x2 - 8},{y2 + 5}" fill="{arr_col}"/>')

    # Draw Node Boxes
    for n in net_nodes:
        nx = n["x"]
        ny = n["y"]
        is_crit = n["crit"]
        border_col = "#b91c1c" if is_crit else "#0284c7"
        bg_col = "#fef2f2" if is_crit else "#ffffff"

        svg_parts.extend([
            f'<rect x="{nx}" y="{ny}" width="{node_w}" height="{node_h}" fill="{bg_col}" stroke="{border_col}" stroke-width="2" rx="5"/>',
            f'<line x1="{nx}" y1="{ny + 22}" x2="{nx + node_w}" y2="{ny + 22}" stroke="{border_col}" stroke-width="1.2"/>',
            f'<line x1="{nx + node_w / 3}" y1="{ny + 22}" x2="{nx + node_w / 3}" y2="{ny + node_h}" stroke="{border_col}" stroke-width="1"/>',
            f'<line x1="{nx + 2 * node_w / 3}" y1="{ny + 22}" x2="{nx + 2 * node_w / 3}" y2="{ny + node_h}" stroke="{border_col}" stroke-width="1"/>',
            f'<text x="{nx + node_w / 2}" y="{ny + 15}" text-anchor="middle" font-size="11" font-weight="700" fill="{border_col}">{n["id"]}: {n["name"]}</text>',
            f'<text x="{nx + node_w / 6}" y="{ny + 36}" text-anchor="middle" font-size="8" fill="#64748b">ES</text>',
            f'<text x="{nx + node_w / 6}" y="{ny + 50}" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{n["es"]}</text>',
            f'<text x="{nx + node_w / 2}" y="{ny + 36}" text-anchor="middle" font-size="8" fill="#64748b">DUR</text>',
            f'<text x="{nx + node_w / 2}" y="{ny + 50}" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{n["dur"]}</text>',
            f'<text x="{nx + 5 * node_w / 6}" y="{ny + 36}" text-anchor="middle" font-size="8" fill="#64748b">LF</text>',
            f'<text x="{nx + 5 * node_w / 6}" y="{ny + 50}" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{n["lf"]}</text>',
        ])

    total_crit_dur = lf_f
    leg_y = height - 35
    svg_parts.extend([
        f'<rect x="30" y="{leg_y}" width="{width - 60}" height="28" fill="#e2e8f0" rx="4"/>',
        f'<line x1="45" y1="{leg_y + 14}" x2="75" y2="{leg_y + 14}" stroke="#dc2626" stroke-width="3"/>',
        f'<text x="85" y="{leg_y + 18}" font-size="10" font-weight="700" fill="#991b1b">Critical Path: A → B → D → F (Duration = {total_crit_dur} Weeks, Zero Float)</text>',
        f'<line x1="480" y1="{leg_y + 14}" x2="510" y2="{leg_y + 14}" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,3"/>',
        f'<text x="520" y="{leg_y + 18}" font-size="10" fill="#475569">Non-Critical Path (Float Available)</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    title: str,
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
    subskill_id: str,
    hints: List[str],
    misconception_tags: List[str],
    svg_diagram: Optional[Any] = None,
    term: int = 3,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    cognitive_level: str = "Application",
) -> Dict[str, Any]:
    """Constructs a fully-formed question conforming to the 6-pillar contract."""
    diagram_spec = None
    if svg_diagram:
        if isinstance(svg_diagram, dict):
            diagram_spec = svg_diagram
        else:
            diagram_spec = {
                "kind": "inline_svg",
                "svg": svg_diagram,
            }

    marking_schema = [
        {
            "criterion": "Correct Concept & Scenario Application",
            "marks": 2,
            "description": f"Identifies correct option: '{options[correct_index]}'.",
        },
        {
            "criterion": "Curriculum Justification & Project Logic",
            "marks": 2,
            "description": explanation,
        },
    ]

    return {
        "title": title,
        "prompt": prompt,
        "question_text": prompt,
        "options": options,
        "correct_index": correct_index,
        "correct_answer": options[correct_index],
        "explanation": explanation,
        "subskill_id": subskill_id,
        "subskill": subskill_id,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "cognitive_level": cognitive_level,
        "marking_schema": marking_schema,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "diagram_spec": diagram_spec,
    }
