"""Grade 11 Business Studies - Term 2 - Topic 16: The production function.
Common Scenario Bank, SVG Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Manufacturing Enterprises Scenario Bank
# ---------------------------------------------------------------------------

MANUFACTURING_SCENARIOS = [
    {
        "name": "Ethekwini Automotive Assembly (Pty) Ltd",
        "location": "Prospecton, Durban",
        "product": "passenger vehicles and bakkies",
        "system": "mass",
        "leader": "Sipho Khumalo (Operations Director)",
        "fixed_cost": 450000,
        "variable_cost": 1800,
        "selling_price": 2800,
        "hazard": "robotic welding arms, automated stamping presses, high-voltage lines",
    },
    {
        "name": "Highveld Steel & Industrial Foundry",
        "location": "eMalahleni, Mpumalanga",
        "product": "structural steel beams and reinforcing bars",
        "system": "mass",
        "leader": "Johan van der Merwe (Plant Manager)",
        "fixed_cost": 320000,
        "variable_cost": 650,
        "selling_price": 1050,
        "hazard": "blast furnaces, molten metal slag, overhead gantry cranes",
    },
    {
        "name": "Boland Boutique Joinery & Cabinetmakers",
        "location": "Paarl, Western Cape",
        "product": "custom handcrafted oak dining tables and wine cellars",
        "system": "job",
        "leader": "Ansie Brink (Master Artisan & Founder)",
        "fixed_cost": 85000,
        "variable_cost": 3200,
        "selling_price": 6800,
        "hazard": "spindle molders, table saws, toxic wood varnishes and sawdust inhalation",
    },
    {
        "name": "Zululand Couture Bridal Studio",
        "location": "Morningside, Durban",
        "product": "bespoke hand-beaded traditional wedding gowns",
        "system": "job",
        "leader": "Zodwa Cele (Lead Couturier)",
        "fixed_cost": 45000,
        "variable_cost": 1500,
        "selling_price": 4200,
        "hazard": "industrial needle punchers, fabric steamers, repetitive strain injury",
    },
    {
        "name": "Soweto Pride Bakeries & Confectionery",
        "location": "Klipspruit, Soweto",
        "product": "fresh bread loaves, artisanal rolls, and celebration cakes",
        "system": "batch",
        "leader": "Kagiso Molefe (Production Head)",
        "fixed_cost": 120000,
        "variable_cost": 12,
        "selling_price": 22,
        "hazard": "commercial rotary ovens, dough mixers with spinning blades, flour dust explosions",
    },
    {
        "name": "Karoo Eco Wool & Textile Mills",
        "location": "Graaff-Reinet, Eastern Cape",
        "product": "seasonal merino wool blankets and school uniform jerseys",
        "system": "batch",
        "leader": "Noluthando Dyani (Factory Manager)",
        "fixed_cost": 160000,
        "variable_cost": 85,
        "selling_price": 165,
        "hazard": "high-speed textile spinning looms, carding drums, chemical dye vats",
    },
    {
        "name": "Ubuntu Beverages & Pure Spring Bottlers",
        "location": "Franschhoek, Western Cape",
        "product": "bottled natural mineral water and flavored sparkling water",
        "system": "mass",
        "leader": "Francois du Plessis (Production Superintendent)",
        "fixed_cost": 280000,
        "variable_cost": 3.50,
        "selling_price": 7.50,
        "hazard": "automated bottle blow-molding machines, pallet wrapping rotators, slippery floors",
    },
    {
        "name": "Pretoria Precision Tool & Die Works",
        "location": "Silverton, Pretoria",
        "product": "custom industrial stamping dies and injection molds",
        "system": "job",
        "leader": "Gerhard Venter (Chief Toolmaker)",
        "fixed_cost": 140000,
        "variable_cost": 4500,
        "selling_price": 9500,
        "hazard": "CNC milling cutters, wire spark erosion machines, flying metal swarf",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders
# ---------------------------------------------------------------------------

def build_production_systems_matrix_svg(seed: int, highlight_system: Optional[str] = None) -> str:
    """Generates an authoritative, seed-varied vector SVG comparing Job, Batch, and Mass production systems.
    
    Includes comparative dimensions: Volume, Variety, Unit Cost, Capital Investment, and Worker Skill.
    Dynamic seed variance modifies highlighted rows, color saturation, and reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000
    
    systems = ["job", "batch", "mass"]
    if not highlight_system or highlight_system.lower() not in systems:
        highlight_system = rng.choice(systems)
    highlight_system = highlight_system.lower()

    # Dynamic styling accents
    job_bg = "#EDE9FE" if highlight_system == "job" else "#F8FAFC"
    job_border = "#7C3AED" if highlight_system == "job" else "#CBD5E1"
    job_badge = "★ ACTIVE FOCUS" if highlight_system == "job" else "BESPOKE"
    
    batch_bg = "#FEF3C7" if highlight_system == "batch" else "#F8FAFC"
    batch_border = "#D97706" if highlight_system == "batch" else "#CBD5E1"
    batch_badge = "★ ACTIVE FOCUS" if highlight_system == "batch" else "INTERMITTENT"

    mass_bg = "#E0F2FE" if highlight_system == "mass" else "#F8FAFC"
    mass_border = "#0284C7" if highlight_system == "mass" else "#CBD5E1"
    mass_badge = "★ ACTIVE FOCUS" if highlight_system == "mass" else "CONTINUOUS"

    seed_bar_width = 80 + (seed % 60)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="headerGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Title Header Banner -->
  <rect x="20" y="15" width="720" height="52" rx="8" fill="url(#headerGrad)"/>
  <text x="35" y="47" font-size="17" font-weight="700" fill="#FFFFFF">PRODUCTION SYSTEMS COMPARATIVE SPECTRUM</text>
  <rect x="580" y="27" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="44" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Column 1: Job Production -->
  <g transform="translate(30, 80)" filter="url(#shadow)">
    <rect width="220" height="375" rx="8" fill="{job_bg}" stroke="{job_border}" stroke-width="{ '3' if highlight_system == 'job' else '1.5' }"/>
    <rect x="0" y="0" width="220" height="42" rx="8" fill="#7C3AED"/>
    <rect x="0" y="32" width="220" height="10" fill="#7C3AED"/>
    <text x="110" y="26" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">JOB PRODUCTION</text>
    
    <rect x="55" y="48" width="110" height="20" rx="10" fill="#DDD6FE"/>
    <text x="110" y="62" font-size="10" font-weight="700" fill="#5B21B6" text-anchor="middle">{job_badge}</text>

    <!-- Metrics -->
    <text x="18" y="95" font-size="12" font-weight="700" fill="#1E293B">Product Variety:</text>
    <text x="18" y="112" font-size="11" fill="#4B5563">Extreme (100% Unique/Bespoke)</text>
    
    <text x="18" y="138" font-size="12" font-weight="700" fill="#1E293B">Production Volume:</text>
    <text x="18" y="155" font-size="11" fill="#4B5563">Single unit or tiny batch</text>

    <text x="18" y="181" font-size="12" font-weight="700" fill="#1E293B">Unit Cost:</text>
    <text x="18" y="198" font-size="11" fill="#B91C1C" font-weight="600">Very High (Craft labour)</text>

    <text x="18" y="224" font-size="12" font-weight="700" fill="#1E293B">Equipment Type:</text>
    <text x="18" y="241" font-size="11" fill="#4B5563">General purpose machinery</text>

    <text x="18" y="267" font-size="12" font-weight="700" fill="#1E293B">Worker Skill Level:</text>
    <text x="18" y="284" font-size="11" fill="#4B5563">Highly skilled master artisans</text>

    <text x="18" y="310" font-size="12" font-weight="700" fill="#1E293B">CAPS Exemplar:</text>
    <text x="18" y="327" font-size="11" fill="#6B21A8" font-style="italic">Bespoke gowns, yachts, statues</text>

    <line x1="15" y1="345" x2="205" y2="345" stroke="#DDD6FE" stroke-width="1"/>
    <text x="110" y="365" font-size="10" fill="#6B7280" text-anchor="middle">Flexibility: Max | Setup: Low</text>
  </g>

  <!-- Column 2: Batch Production -->
  <g transform="translate(270, 80)" filter="url(#shadow)">
    <rect width="220" height="375" rx="8" fill="{batch_bg}" stroke="{batch_border}" stroke-width="{ '3' if highlight_system == 'batch' else '1.5' }"/>
    <rect x="0" y="0" width="220" height="42" rx="8" fill="#D97706"/>
    <rect x="0" y="32" width="220" height="10" fill="#D97706"/>
    <text x="110" y="26" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">BATCH PRODUCTION</text>

    <rect x="55" y="48" width="110" height="20" rx="10" fill="#FDE68A"/>
    <text x="110" y="62" font-size="10" font-weight="700" fill="#92400E" text-anchor="middle">{batch_badge}</text>

    <!-- Metrics -->
    <text x="18" y="95" font-size="12" font-weight="700" fill="#1E293B">Product Variety:</text>
    <text x="18" y="112" font-size="11" fill="#4B5563">Moderate (Identical groups)</text>
    
    <text x="18" y="138" font-size="12" font-weight="700" fill="#1E293B">Production Volume:</text>
    <text x="18" y="155" font-size="11" fill="#4B5563">Medium runs / intermittent</text>

    <text x="18" y="181" font-size="12" font-weight="700" fill="#1E293B">Unit Cost:</text>
    <text x="18" y="198" font-size="11" fill="#D97706" font-weight="600">Moderate (Bulk raw materials)</text>

    <text x="18" y="224" font-size="12" font-weight="700" fill="#1E293B">Equipment Type:</text>
    <text x="18" y="241" font-size="11" fill="#4B5563">Flexible multi-purpose tools</text>

    <text x="18" y="267" font-size="12" font-weight="700" fill="#1E293B">Worker Skill Level:</text>
    <text x="18" y="284" font-size="11" fill="#4B5563">Semi-skilled, process-specific</text>

    <text x="18" y="310" font-size="12" font-weight="700" fill="#1E293B">CAPS Exemplar:</text>
    <text x="18" y="327" font-size="11" fill="#B45309" font-style="italic">Bakeries, sports uniforms, flyers</text>

    <line x1="15" y1="345" x2="205" y2="345" stroke="#FDE68A" stroke-width="1"/>
    <text x="110" y="365" font-size="10" fill="#6B7280" text-anchor="middle">Downtime between batches</text>
  </g>

  <!-- Column 3: Mass Production -->
  <g transform="translate(510, 80)" filter="url(#shadow)">
    <rect width="220" height="375" rx="8" fill="{mass_bg}" stroke="{mass_border}" stroke-width="{ '3' if highlight_system == 'mass' else '1.5' }"/>
    <rect x="0" y="0" width="220" height="42" rx="8" fill="#0284C7"/>
    <rect x="0" y="32" width="220" height="10" fill="#0284C7"/>
    <text x="110" y="26" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">MASS PRODUCTION</text>

    <rect x="55" y="48" width="110" height="20" rx="10" fill="#BAE6FD"/>
    <text x="110" y="62" font-size="10" font-weight="700" fill="#0369A1" text-anchor="middle">{mass_badge}</text>

    <!-- Metrics -->
    <text x="18" y="95" font-size="12" font-weight="700" fill="#1E293B">Product Variety:</text>
    <text x="18" y="112" font-size="11" fill="#4B5563">Extremely Low (Standardised)</text>
    
    <text x="18" y="138" font-size="12" font-weight="700" fill="#1E293B">Production Volume:</text>
    <text x="18" y="155" font-size="11" fill="#4B5563">Massive / continuous flow</text>

    <text x="18" y="181" font-size="12" font-weight="700" fill="#1E293B">Unit Cost:</text>
    <text x="18" y="198" font-size="11" fill="#059669" font-weight="600">Lowest (Economies of scale)</text>

    <text x="18" y="224" font-size="12" font-weight="700" fill="#1E293B">Equipment Type:</text>
    <text x="18" y="241" font-size="11" fill="#4B5563">Dedicated automated lines</text>

    <text x="18" y="267" font-size="12" font-weight="700" fill="#1E293B">Worker Skill Level:</text>
    <text x="18" y="284" font-size="11" fill="#4B5563">Repetitive single-task workers</text>

    <text x="18" y="310" font-size="12" font-weight="700" fill="#1E293B">CAPS Exemplar:</text>
    <text x="18" y="327" font-size="11" fill="#0369A1" font-style="italic">Bottled water, cars, pencils</text>

    <line x1="15" y1="345" x2="205" y2="345" stroke="#BAE6FD" stroke-width="1"/>
    <text x="110" y="365" font-size="10" fill="#6B7280" text-anchor="middle">Zero flexibility | High initial R</text>
  </g>
</svg>"""
    return svg


def build_break_even_analysis_chart_svg(
    seed: int,
    fixed_cost: float,
    variable_cost: float,
    selling_price: float,
    bep_units: float,
    currency_symbol: str = "R",
) -> str:
    """Generates an authoritative, mathematically calibrated Break-Even Analysis Chart SVG.
    
    Plots:
    - Cartesian axes (Output / Sales Volume in Units vs Total Revenue & Costs in Rand)
    - Fixed Cost (FC) horizontal reference line
    - Total Cost (TC) line starting at (0, FC) with slope VC
    - Total Revenue (TR) line starting at (0, 0) with slope SP
    - Break-Even Point (BEP) intersection circle with dotted coordinates
    - Shaded Loss Zone (red) below BEP and Shaded Profit Zone (green) above BEP
    - Dynamic seed variance in scale, styling, and reference badge.
    """
    ref_num = seed % 10000
    
    # Safe bounds
    if selling_price <= variable_cost:
        selling_price = variable_cost + 10.0
    cm = selling_price - variable_cost
    calculated_bep = fixed_cost / cm

    # Coordinate system bounds
    # Graph area: X from 120 to 680 (width 560), Y from 380 (origin y) up to 90 (height 290)
    max_units = calculated_bep * 2.0
    max_rev = max_units * selling_price

    # Scaler
    def x_px(units: float) -> float:
        return 120.0 + (units / max_units) * 540.0

    def y_px(cost: float) -> float:
        return 380.0 - (cost / max_rev) * 280.0

    # Key points
    x_origin = 120.0
    y_origin = 380.0

    x_bep = x_px(calculated_bep)
    y_bep = y_px(calculated_bep * selling_price)
    y_fc = y_px(fixed_cost)

    x_max = x_px(max_units)
    y_tc_max = y_px(fixed_cost + variable_cost * max_units)
    y_tr_max = y_px(max_rev)

    # Shaded polygon for Loss zone (between TR and TC from 0 to BEP)
    loss_polygon = f"{x_origin},{y_origin} {x_origin},{y_fc:.1f} {x_bep:.1f},{y_bep:.1f} {x_origin},{y_origin}"
    # Shaded polygon for Profit zone (between TR and TC from BEP to max)
    profit_polygon = f"{x_bep:.1f},{y_bep:.1f} {x_max:.1f},{y_tc_max:.1f} {x_max:.1f},{y_tr_max:.1f} {x_bep:.1f},{y_bep:.1f}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="chartHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#chartHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">BREAK-EVEN ANALYSIS (COST-VOLUME-PROFIT CHART)</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Shaded Zones -->
  <polygon points="{loss_polygon}" fill="#FEE2E2" opacity="0.75"/>
  <polygon points="{profit_polygon}" fill="#DCFCE7" opacity="0.75"/>

  <!-- Zone Watermark Labels -->
  <text x="{(x_origin + x_bep)/2 - 15:.1f}" y="{(y_fc + y_bep)/2 + 25:.1f}" font-size="13" font-weight="700" fill="#EF4444" opacity="0.85">LOSS ZONE</text>
  <text x="{(x_bep + x_max)/2 - 20:.1f}" y="{(y_tc_max + y_tr_max)/2 + 10:.1f}" font-size="13" font-weight="700" fill="#16A34A" opacity="0.85">PROFIT ZONE</text>

  <!-- Grid Lines -->
  <line x1="{x_origin}" y1="{y_origin}" x2="{x_max + 20}" y2="{y_origin}" stroke="#475569" stroke-width="2"/>
  <line x1="{x_origin}" y1="{y_origin}" x2="{x_origin}" y2="80" stroke="#475569" stroke-width="2"/>

  <!-- Fixed Cost Line (Horizontal) -->
  <line x1="{x_origin}" y1="{y_fc:.1f}" x2="{x_max + 15}" y2="{y_fc:.1f}" stroke="#9333EA" stroke-width="2.5" stroke-dasharray="6,4"/>
  <text x="{x_max + 20}" y="{y_fc + 4:.1f}" font-size="11" font-weight="700" fill="#9333EA">Fixed Cost (FC)</text>

  <!-- Total Cost Line (Starts at FC) -->
  <line x1="{x_origin}" y1="{y_fc:.1f}" x2="{x_max}" y2="{y_tc_max:.1f}" stroke="#DC2626" stroke-width="3"/>
  <text x="{x_max + 8}" y="{y_tc_max + 4:.1f}" font-size="11" font-weight="700" fill="#DC2626">Total Cost (TC)</text>

  <!-- Total Revenue Line (Starts at (0,0)) -->
  <line x1="{x_origin}" y1="{y_origin}" x2="{x_max}" y2="{y_tr_max:.1f}" stroke="#16A34A" stroke-width="3"/>
  <text x="{x_max + 8}" y="{y_tr_max + 4:.1f}" font-size="11" font-weight="700" fill="#16A34A">Total Revenue (TR)</text>

  <!-- Dotted coordinate guides to BEP -->
  <line x1="{x_bep:.1f}" y1="{y_origin}" x2="{x_bep:.1f}" y2="{y_bep:.1f}" stroke="#0F172A" stroke-width="1.5" stroke-dasharray="4,3"/>
  <line x1="{x_origin}" y1="{y_bep:.1f}" x2="{x_bep:.1f}" y2="{y_bep:.1f}" stroke="#0F172A" stroke-width="1.5" stroke-dasharray="4,3"/>

  <!-- BEP Marker Dot -->
  <circle cx="{x_bep:.1f}" cy="{y_bep:.1f}" r="7" fill="#0284C7" stroke="#FFFFFF" stroke-width="2"/>

  <!-- BEP Callout Badge -->
  <rect x="{x_bep - 75:.1f}" y="{y_bep - 42:.1f}" width="150" height="32" rx="6" fill="#0F172A" opacity="0.92"/>
  <text x="{x_bep:.1f}" y="{y_bep - 28:.1f}" font-size="11" font-weight="700" fill="#F8FAFC" text-anchor="middle">BREAK-EVEN POINT (BEP)</text>
  <text x="{x_bep:.1f}" y="{y_bep - 15:.1f}" font-size="10" fill="#38BDF8" text-anchor="middle">{calculated_bep:,.1f} Units | {currency_symbol}{calculated_bep * selling_price:,.0f}</text>

  <!-- Axis Labels -->
  <text x="400" y="425" font-size="13" font-weight="700" fill="#0F172A" text-anchor="middle">Production Output / Sales Volume (Units)</text>
  <text x="35" y="240" font-size="13" font-weight="700" fill="#0F172A" transform="rotate(-90 35 240)" text-anchor="middle">Total Revenue &amp; Costs ({currency_symbol})</text>

  <!-- Axis Coordinate Marks -->
  <text x="{x_origin}" y="398" font-size="10" fill="#64748B" text-anchor="middle">0</text>
  <text x="{x_bep:.1f}" y="398" font-size="11" font-weight="700" fill="#0284C7" text-anchor="middle">{calculated_bep:,.0f}</text>
  <text x="{x_max:.1f}" y="398" font-size="10" fill="#64748B" text-anchor="middle">{max_units:,.0f}</text>

  <text x="{x_origin - 10}" y="{y_fc + 4:.1f}" font-size="10" font-weight="600" fill="#9333EA" text-anchor="end">{currency_symbol}{fixed_cost:,.0f}</text>
  <text x="{x_origin - 10}" y="{y_bep + 4:.1f}" font-size="10" font-weight="700" fill="#0284C7" text-anchor="end">{currency_symbol}{calculated_bep * selling_price:,.0f}</text>

  <!-- Legend Bar -->
  <rect x="120" y="442" width="540" height="28" rx="6" fill="#F1F5F9"/>
  <circle cx="140" cy="456" r="5" fill="#9333EA"/>
  <text x="152" y="460" font-size="10" fill="#334155">Fixed Cost</text>
  <circle cx="230" cy="456" r="5" fill="#DC2626"/>
  <text x="242" y="460" font-size="10" fill="#334155">Total Cost (FC + VC)</text>
  <circle cx="370" cy="456" r="5" fill="#16A34A"/>
  <text x="382" y="460" font-size="10" fill="#334155">Total Revenue (SP × Q)</text>
  <circle cx="530" cy="456" r="5" fill="#0284C7"/>
  <text x="542" y="460" font-size="10" fill="#334155">Break-Even Intersection</text>
</svg>"""
    return svg


def build_production_planning_and_control_cycle_svg(
    seed: int,
    highlight_stage: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating the dual-loop Production Planning & Control cycle.
    
    Shows:
    - Left Loop: Production Planning (Routing -> Scheduling -> Loading -> Planning)
    - Right Loop: Production Control (Dispatching -> Following-up -> Inspection -> Corrective Action)
    - Dynamic seed variance in active stage highlight and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    stages = [
        "planning", "routing", "scheduling", "loading",
        "dispatching", "following_up", "inspection", "corrective_action"
    ]
    if not highlight_stage or highlight_stage.lower() not in stages:
        highlight_stage = rng.choice(stages)
    highlight_stage = highlight_stage.lower()

    def get_color(stage_id: str, default_color: str, active_color: str) -> str:
        return active_color if highlight_stage == stage_id else default_color

    plan_color = get_color("planning", "#1E293B", "#7C3AED")
    route_color = get_color("routing", "#0284C7", "#2563EB")
    sched_color = get_color("scheduling", "#0D9488", "#059669")
    load_color = get_color("loading", "#D97706", "#EA580C")

    disp_color = get_color("dispatching", "#0284C7", "#2563EB")
    foll_color = get_color("following_up", "#0D9488", "#059669")
    insp_color = get_color("inspection", "#D97706", "#EA580C")
    corr_color = get_color("corrective_action", "#DC2626", "#B91C1C")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="ppcHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="cardShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
  </defs>

  <!-- Title Header -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#ppcHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">PRODUCTION PLANNING &amp; CONTROL ARCHITECTURE</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Panel 1: Production Planning (Left) -->
  <rect x="30" y="75" width="340" height="385" rx="8" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5" filter="url(#cardShadow)"/>
  <rect x="30" y="75" width="340" height="38" rx="8" fill="#3B82F6"/>
  <rect x="30" y="103" width="340" height="10" fill="#3B82F6"/>
  <text x="200" y="100" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">PHASE 1: PRODUCTION PLANNING</text>

  <!-- Planning Steps -->
  <!-- 1. Factory Planning -->
  <g transform="translate(45, 125)">
    <rect width="310" height="65" rx="6" fill="{ '#EDE9FE' if highlight_stage == 'planning' else '#FFFFFF' }" stroke="{plan_color}" stroke-width="{ '2.5' if highlight_stage == 'planning' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{plan_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">1</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Factory Layout &amp; Resource Planning</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Determine plant layout, flow of materials, equipment budgets.</text>
  </g>

  <!-- 2. Routing -->
  <g transform="translate(45, 200)">
    <rect width="310" height="65" rx="6" fill="{ '#E0F2FE' if highlight_stage == 'routing' else '#FFFFFF' }" stroke="{route_color}" stroke-width="{ '2.5' if highlight_stage == 'routing' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{route_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">2</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Routing (Sequence of Operations)</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Establish best &amp; cheapest sequence from raw input to finished good.</text>
  </g>

  <!-- 3. Scheduling -->
  <g transform="translate(45, 275)">
    <rect width="310" height="65" rx="6" fill="{ '#CCFBF1' if highlight_stage == 'scheduling' else '#FFFFFF' }" stroke="{sched_color}" stroke-width="{ '2.5' if highlight_stage == 'scheduling' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{sched_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">3</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Scheduling (Timing &amp; Prioritisation)</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Calculate operational durations, start/end dates, delivery dates.</text>
  </g>

  <!-- 4. Loading -->
  <g transform="translate(45, 350)">
    <rect width="310" height="65" rx="6" fill="{ '#FEF3C7' if highlight_stage == 'loading' else '#FFFFFF' }" stroke="{load_color}" stroke-width="{ '2.5' if highlight_stage == 'loading' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{load_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">4</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Loading (Work &amp; Machine Allocation)</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Assign tasks to workers and machines to prevent overloading.</text>
  </g>

  <text x="200" y="445" font-size="11" font-weight="600" fill="#2563EB" text-anchor="middle">Objective: Decrease cost &amp; time | Increase output</text>

  <!-- Panel 2: Production Control (Right) -->
  <rect x="390" y="75" width="340" height="385" rx="8" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5" filter="url(#cardShadow)"/>
  <rect x="390" y="75" width="340" height="38" rx="8" fill="#10B981"/>
  <rect x="390" y="103" width="340" height="10" fill="#10B981"/>
  <text x="560" y="100" font-size="14" font-weight="700" fill="#FFFFFF" text-anchor="middle">PHASE 2: PRODUCTION CONTROL</text>

  <!-- Control Steps -->
  <!-- 1. Dispatching -->
  <g transform="translate(405, 125)">
    <rect width="310" height="65" rx="6" fill="{ '#E0F2FE' if highlight_stage == 'dispatching' else '#FFFFFF' }" stroke="{disp_color}" stroke-width="{ '2.5' if highlight_stage == 'dispatching' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{disp_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">A</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Dispatching (Converting Plan to Action)</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Issue work orders, materials, drawings, tools to machine stations.</text>
  </g>

  <!-- 2. Following-up -->
  <g transform="translate(405, 200)">
    <rect width="310" height="65" rx="6" fill="{ '#CCFBF1' if highlight_stage == 'following_up' else '#FFFFFF' }" stroke="{foll_color}" stroke-width="{ '2.5' if highlight_stage == 'following_up' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{foll_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">B</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Following-Up / Expediting</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Monitor actual progress against schedules to eliminate bottlenecks.</text>
  </g>

  <!-- 3. Inspection -->
  <g transform="translate(405, 275)">
    <rect width="310" height="65" rx="6" fill="{ '#FEF3C7' if highlight_stage == 'inspection' else '#FFFFFF' }" stroke="{insp_color}" stroke-width="{ '2.5' if highlight_stage == 'inspection' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{insp_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">C</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Inspection (Quality Audits)</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Inspect raw inputs, work-in-progress, and final product standards.</text>
  </g>

  <!-- 4. Corrective Action -->
  <g transform="translate(405, 350)">
    <rect width="310" height="65" rx="6" fill="{ '#FEE2E2' if highlight_stage == 'corrective_action' else '#FFFFFF' }" stroke="{corr_color}" stroke-width="{ '2.5' if highlight_stage == 'corrective_action' else '1' }"/>
    <rect x="10" y="12" width="28" height="28" rx="14" fill="{corr_color}"/>
    <text x="24" y="30" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">D</text>
    <text x="48" y="26" font-size="12" font-weight="700" fill="#0F172A">Corrective Action</text>
    <text x="48" y="42" font-size="10" fill="#64748B">Repair machinery, retrain workers, adjust routing and schedules.</text>
  </g>

  <text x="560" y="445" font-size="11" font-weight="600" fill="#059669" text-anchor="middle">Objective: Supervise &amp; ensure adherence to standard</text>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory Helper
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    title: str,
    question_text: str,
    options: List[str],
    correct_idx: int,
    explanation: str,
    hints: List[str],
    marking_schema: List[Dict[str, Any]],
    misconception_tags: List[str],
    diagram_spec: Optional[Dict[str, Any]] = None,
    term: int = 2,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    blooms_taxonomy: str = "Applying",
) -> Dict[str, Any]:
    """Helper factory for 6-pillar compliant question payloads."""
    correct_answer = options[correct_idx]
    
    # Validation
    if not hints or len(hints) < 3:
        hints = [
            f"Review the fundamental concepts of {title}.",
            "Identify the key production, planning, safety, or cost principle involved.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ]

    return {
        "subskill_id": subskill_id,
        "title": title,
        "question_text": question_text,
        "options": options,
        "correct_answer": correct_answer,
        "correct_idx": correct_idx,
        "explanation": explanation,
        "hints": hints,
        "marking_schema": marking_schema,
        "misconception_tags": misconception_tags,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "blooms_taxonomy": blooms_taxonomy,
        "mode": f"elementary_{subskill_id}",
        "diagram_spec": diagram_spec,
    }
