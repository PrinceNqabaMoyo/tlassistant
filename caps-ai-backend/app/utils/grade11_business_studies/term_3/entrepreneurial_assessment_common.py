"""Grade 11 Business Studies - Term 3 - Topic 19: Assessment of enterpreneural qualities in business.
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
# South African Enterprise Benchmarking Scenario Bank
# ---------------------------------------------------------------------------

ENTREPRENEUR_SCENARIOS = [
    {
        "name": "Bontle Organic Skincare Labs",
        "location": "Polokwane, Limpopo",
        "founder": "Dr. Tebogo Matlala",
        "product": "marula oil dermatological cosmetics and indigenous sunscreens",
        "quality_highlight": "passion and product focus",
        "strength": "loyal customer base and eco-friendly packaging",
        "weakness": "slow cash flow collection and high inventory holding costs",
        "radar_scores": [85, 70, 95, 80, 65, 90],
    },
    {
        "name": "Veld & Forge Architectural Steelworks",
        "location": "Bloemfontein, Free State",
        "founder": "Kobus du Preez",
        "product": "bespoke laser-cut security gates and structural steel pergolas",
        "quality_highlight": "taking calculated risks and perseverance",
        "strength": "unique product design and master craftsmanship",
        "weakness": "volatile monthly operating cash flows and lack of formal customer surveys",
        "radar_scores": [90, 85, 75, 70, 60, 85],
    },
    {
        "name": "KasiTech Mobile Device Repairs & Hub",
        "location": "Tembisa, Gauteng",
        "founder": "Ntsako Chauke",
        "product": "rapid smartphone motherboard repairs and certified refurbished electronics",
        "quality_highlight": "recognising opportunities and willpower",
        "strength": "high energy levels and rapid turnaround time",
        "weakness": "informal bookkeeping and absence of long-term succession planning",
        "radar_scores": [95, 75, 85, 65, 55, 90],
    },
    {
        "name": "Ubuntu Agro-Processing & Canning Co.",
        "location": "Ceres, Western Cape",
        "founder": "Fatima Davids",
        "product": "organic dried fruit rolls and bottled artisanal berry preserves",
        "quality_highlight": "sustainability and social responsibility",
        "strength": "ethical fair-trade sourcing and low staff turnover",
        "weakness": "under-utilized factory capacity during off-season winter months",
        "radar_scores": [75, 80, 90, 85, 80, 85],
    },
    {
        "name": "Khanyisa Solar Mini-Grid Solutions",
        "location": "Empangeni, KwaZulu-Natal",
        "founder": "Sipho Sithole",
        "product": "modular off-grid lithium battery solar stations for rural spaza shops",
        "quality_highlight": "creativity and clear vision",
        "strength": "innovative patent-pending power meters and high market growth",
        "weakness": "high reliance on imported micro-inverter chips creating currency risk",
        "radar_scores": [95, 90, 80, 85, 70, 80],
    },
    {
        "name": "Karoo Silk Mohair Weavers",
        "location": "Graaff-Reinet, Eastern Cape",
        "founder": "Ansie Oberholzer",
        "product": "hand-spun luxury mohair throws and bespoke winter knitwear",
        "quality_highlight": "desire for responsibility and high commitment",
        "strength": "export prestige across European boutique stores",
        "weakness": "excessive dependence on an aging artisan workforce without youth apprentices",
        "radar_scores": [80, 65, 90, 75, 85, 75],
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders
# ---------------------------------------------------------------------------

def build_entrepreneurial_assessment_spider_svg(
    seed: int,
    scores: Optional[List[int]] = None,
    active_axis: Optional[str] = None,
) -> str:
    """Generates an authoritative 6-axis spider/radar chart SVG benchmarking business capabilities.
    
    Axes:
    1. Innovation & Creativity (Top)
    2. Calculated Risk-Taking (Top-Right)
    3. Customer Centricity (Bottom-Right)
    4. Operational Discipline (Bottom)
    5. Leadership & Vision (Bottom-Left)
    6. Resilience & Perseverance (Top-Left)
    
    Dynamic seed variance modifies scores, polygon points, highlighted axis, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    if not scores or len(scores) != 6:
        base = [75, 80, 85, 70, 75, 90]
        scores = [max(40, min(95, b + rng.randint(-15, 12))) for b in base]

    # Center is at (380, 255), radius = 150
    cx, cy = 380.0, 255.0
    r_max = 145.0

    # 6 angles in degrees: -90, -30, 30, 90, 150, 210
    angles_rad = [-1.5708, -0.5236, 0.5236, 1.5708, 2.6180, 3.6652]

    # Coordinates for scores polygon
    poly_points = []
    for score, ang in zip(scores, angles_rad):
        import math
        dist = (score / 100.0) * r_max
        px = cx + dist * math.cos(ang)
        py = cy + dist * math.sin(ang)
        poly_points.append(f"{px:.1f},{py:.1f}")
    poly_str = " ".join(poly_points)

    # Web ring radiuses: 25%, 50%, 75%, 100%
    web_rings = []
    for pct in [0.25, 0.50, 0.75, 1.0]:
        r = r_max * pct
        import math
        ring_pts = [f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}" for a in angles_rad]
        web_rings.append(" ".join(ring_pts))

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="spiderHead" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <radialGradient id="polyGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#0284C7" stop-opacity="0.25"/>
    </radialGradient>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#spiderHead)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">ENTREPRENEURIAL CAPABILITY BENCHMARKING (RADAR AUDIT)</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Spider Grid Web Rings -->
  <polygon points="{web_rings[3]}" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <polygon points="{web_rings[2]}" fill="none" stroke="#E2E8F0" stroke-width="1.2" stroke-dasharray="3,3"/>
  <polygon points="{web_rings[1]}" fill="none" stroke="#E2E8F0" stroke-width="1.2" stroke-dasharray="3,3"/>
  <polygon points="{web_rings[0]}" fill="none" stroke="#E2E8F0" stroke-width="1.2" stroke-dasharray="3,3"/>

  <!-- Axis Spoke Lines -->
  <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - r_max}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{cx}" y1="{cy}" x2="{cx + r_max * 0.866:.1f}" y2="{cy - r_max * 0.5:.1f}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{cx}" y1="{cy}" x2="{cx + r_max * 0.866:.1f}" y2="{cy + r_max * 0.5:.1f}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy + r_max}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{cx}" y1="{cy}" x2="{cx - r_max * 0.866:.1f}" y2="{cy + r_max * 0.5:.1f}" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="{cx}" y1="{cy}" x2="{cx - r_max * 0.866:.1f}" y2="{cy - r_max * 0.5:.1f}" stroke="#94A3B8" stroke-width="1.5"/>

  <!-- Scored Capability Polygon -->
  <polygon points="{poly_str}" fill="url(#polyGrad)" stroke="#0284C7" stroke-width="3"/>

  <!-- Corner Dots on Polygon -->
  {" ".join([f'<circle cx="{pt.split(",")[0]}" cy="{pt.split(",")[1]}" r="5" fill="#0284C7" stroke="#FFFFFF" stroke-width="2"/>' for pt in poly_points])}

  <!-- Axis Metric Labels -->
  <!-- 1. Top: Innovation & Creativity -->
  <text x="{cx}" y="{cy - r_max - 18}" font-size="12" font-weight="700" fill="#0F172A" text-anchor="middle">1. Innovation &amp; Creativity</text>
  <text x="{cx}" y="{cy - r_max - 5}" font-size="11" font-weight="600" fill="#0284C7" text-anchor="middle">{scores[0]}%</text>

  <!-- 2. Top-Right: Calculated Risk-Taking -->
  <text x="{cx + r_max * 0.866 + 15:.1f}" y="{cy - r_max * 0.5 - 5:.1f}" font-size="12" font-weight="700" fill="#0F172A">2. Calculated Risk-Taking</text>
  <text x="{cx + r_max * 0.866 + 15:.1f}" y="{cy - r_max * 0.5 + 10:.1f}" font-size="11" font-weight="600" fill="#0284C7">{scores[1]}%</text>

  <!-- 3. Bottom-Right: Customer Focus -->
  <text x="{cx + r_max * 0.866 + 15:.1f}" y="{cy + r_max * 0.5 + 5:.1f}" font-size="12" font-weight="700" fill="#0F172A">3. Customer Focus</text>
  <text x="{cx + r_max * 0.866 + 15:.1f}" y="{cy + r_max * 0.5 + 20:.1f}" font-size="11" font-weight="600" fill="#0284C7">{scores[2]}%</text>

  <!-- 4. Bottom: Operational Discipline -->
  <text x="{cx}" y="{cy + r_max + 22}" font-size="12" font-weight="700" fill="#0F172A" text-anchor="middle">4. Operational Discipline</text>
  <text x="{cx}" y="{cy + r_max + 36}" font-size="11" font-weight="600" fill="#0284C7" text-anchor="middle">{scores[3]}%</text>

  <!-- 5. Bottom-Left: Leadership & Vision -->
  <text x="{cx - r_max * 0.866 - 15:.1f}" y="{cy + r_max * 0.5 + 5:.1f}" font-size="12" font-weight="700" fill="#0F172A" text-anchor="end">5. Leadership &amp; Vision</text>
  <text x="{cx - r_max * 0.866 - 15:.1f}" y="{cy + r_max * 0.5 + 20:.1f}" font-size="11" font-weight="600" fill="#0284C7" text-anchor="end">{scores[4]}%</text>

  <!-- 6. Top-Left: Resilience & Perseverance -->
  <text x="{cx - r_max * 0.866 - 15:.1f}" y="{cy - r_max * 0.5 - 5:.1f}" font-size="12" font-weight="700" fill="#0F172A" text-anchor="end">6. Resilience &amp; Perseverance</text>
  <text x="{cx - r_max * 0.866 - 15:.1f}" y="{cy - r_max * 0.5 + 10:.1f}" font-size="11" font-weight="600" fill="#0284C7" text-anchor="end">{scores[5]}%</text>

  <!-- Legend -->
  <rect x="220" y="442" width="320" height="26" rx="6" fill="#F1F5F9"/>
  <circle cx="240" cy="455" r="5" fill="#0284C7"/>
  <text x="252" y="459" font-size="11" fill="#334155">Current Enterprise Capabilities Score</text>
</svg>"""
    return svg


def build_business_sustainability_pillars_svg(
    seed: int,
    highlight_pillar: Optional[int] = None,
) -> str:
    """Generates an architectural temple/pediment SVG showing the 5 key success factors of business sustainability.
    
    Pillars:
    1. Profitability (ROI & Cash Flow)
    2. Loyal Customer Base
    3. Good Governance & Ethics
    4. Stable & Skilled Workforce
    5. Scarce Resource Efficiency
    
    Dynamic seed variance modifies the highlighted pillar and reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    if highlight_pillar is None or highlight_pillar not in [1, 2, 3, 4, 5]:
        highlight_pillar = rng.choice([1, 2, 3, 4, 5])

    pillar_titles = [
        ("1. PROFITABILITY", "ROI & Cash Flow"),
        ("2. CUSTOMER BASE", "Loyalty & Retention"),
        ("3. GOOD GOVERNANCE", "Ethics & King IV"),
        ("4. STABLE WORKFORCE", "Skilled & Low Turnover"),
        ("5. RESOURCE STEWARD", "Triple Bottom Line"),
    ]

    pillar_x_coords = [45, 185, 325, 465, 605]

    pillar_svgs = []
    for i, ((t1, t2), px) in enumerate(zip(pillar_titles, pillar_x_coords), start=1):
        is_active = (i == highlight_pillar)
        bg = "#EDE9FE" if is_active else "#F8FAFC"
        border = "#7C3AED" if is_active else "#94A3B8"
        fill_top = "#7C3AED" if is_active else "#475569"
        border_w = "2.5" if is_active else "1.5"

        pillar_svgs.append(f"""
    <!-- Pillar {i} -->
    <g transform="translate({px}, 160)">
      <rect width="115" height="230" rx="6" fill="{bg}" stroke="{border}" stroke-width="{border_w}"/>
      <rect x="0" y="0" width="115" height="30" rx="6" fill="{fill_top}"/>
      <text x="57" y="20" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">PILLAR {i}</text>
      
      <text x="57" y="60" font-size="10" font-weight="700" fill="#0F172A" text-anchor="middle">{t1.split(". ")[1]}</text>
      <text x="57" y="80" font-size="9" fill="#64748B" text-anchor="middle">{t2}</text>

      <line x1="15" y1="100" x2="100" y2="100" stroke="{border}" stroke-width="1"/>
      <circle cx="57" cy="140" r="18" fill="{'#DDD6FE' if is_active else '#E2E8F0'}"/>
      <text x="57" y="145" font-size="12" font-weight="700" fill="{fill_top}" text-anchor="middle">{'★' if is_active else '✓'}</text>
      
      <text x="57" y="195" font-size="9" font-weight="600" fill="{'#7C3AED' if is_active else '#475569'}" text-anchor="middle">{'CORE FOCUS' if is_active else 'STANDARD'}</text>
    </g>""")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="templeHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#templeHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">THE 5 PILLARS OF LONG-TERM BUSINESS SUSTAINABILITY</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Roof / Pediment Triangle -->
  <polygon points="380,80 30,140 730,140" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>
  <rect x="30" y="135" width="700" height="15" fill="#334155"/>
  <text x="380" y="122" font-size="14" font-weight="700" fill="#38BDF8" text-anchor="middle">LONG-TERM BUSINESS VIABILITY, SURVIVAL &amp; COMPETITIVENESS</text>

  <!-- 5 Columns -->
  {"".join(pillar_svgs)}

  <!-- Foundation Base -->
  <rect x="25" y="400" width="710" height="30" rx="4" fill="#1E293B"/>
  <rect x="15" y="430" width="730" height="22" rx="4" fill="#0F172A"/>
  <text x="380" y="420" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">FOUNDATION: STRATEGIC FOCUS, SOUND FINANCIAL MANAGEMENT &amp; PLANNING</text>
</svg>"""
    return svg


def build_business_lifecycle_sustainability_flow_svg(
    seed: int,
    highlight_stage: Optional[str] = None,
) -> str:
    """Generates an authoritative business lifecycle curve SVG with the critical fork:
    Strategic Renewal vs Complacency & Terminal Decline.
    
    Dynamic seed variance modifies the active highlighted stage and reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    stages = ["startup", "growth", "maturity", "renewal", "decline"]
    if not highlight_stage or highlight_stage.lower() not in stages:
        highlight_stage = rng.choice(stages)
    highlight_stage = highlight_stage.lower()

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="lifeHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#lifeHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">BUSINESS LIFECYCLE &amp; STRATEGIC RENEWAL TRAJECTORY</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Grid Axes -->
  <line x1="80" y1="400" x2="700" y2="400" stroke="#475569" stroke-width="2"/>
  <line x1="80" y1="400" x2="80" y2="90" stroke="#475569" stroke-width="2"/>
  <text x="390" y="435" font-size="13" font-weight="700" fill="#0F172A" text-anchor="middle">Timeline / Operational Maturity</text>
  <text x="30" y="245" font-size="13" font-weight="700" fill="#0F172A" transform="rotate(-90 30 245)" text-anchor="middle">Sales Volume &amp; Profitability</text>

  <!-- Lifecycle Curve -->
  <!-- Startup: (80, 380) to (200, 310) -->
  <!-- Growth: (200, 310) to (380, 180) -->
  <!-- Maturity: (380, 180) to (500, 160) -->
  <!-- Fork 1 Renewal: (500, 160) to (680, 110) -->
  <!-- Fork 2 Decline: (500, 160) to (680, 350) -->
  <path d="M 80,380 C 130,370 170,330 220,300 C 280,260 330,195 400,175 C 450,165 480,165 520,165" fill="none" stroke="#0284C7" stroke-width="4"/>

  <!-- Renewal Curve (Upward Green) -->
  <path d="M 520,165 C 570,165 610,135 680,115" fill="none" stroke="#16A34A" stroke-width="4" stroke-dasharray="6,4"/>
  <circle cx="680" cy="115" r="6" fill="#16A34A"/>
  <text x="690" y="112" font-size="11" font-weight="700" fill="#16A34A">STRATEGIC RENEWAL &amp; INNOVATION</text>
  <text x="690" y="128" font-size="10" fill="#4B5563">R&amp;D, new markets, sustainability</text>

  <!-- Decline Curve (Downward Red) -->
  <path d="M 520,165 C 570,170 610,250 680,350" fill="none" stroke="#DC2626" stroke-width="4" stroke-dasharray="6,4"/>
  <circle cx="680" cy="350" r="6" fill="#DC2626"/>
  <text x="690" y="348" font-size="11" font-weight="700" fill="#DC2626">COMPLACENCY &amp; TERMINAL DECLINE</text>
  <text x="690" y="364" font-size="10" fill="#4B5563">Obsolete products, cash depletion</text>

  <!-- Stage Cards -->
  <!-- 1. Startup -->
  <rect x="90" y="315" width="110" height="55" rx="6" fill="{'#EDE9FE' if highlight_stage == 'startup' else '#F1F5F9'}" stroke="{'#7C3AED' if highlight_stage == 'startup' else '#CBD5E1'}" stroke-width="{'2' if highlight_stage == 'startup' else '1'}"/>
  <text x="145" y="335" font-size="11" font-weight="700" fill="#0F172A" text-anchor="middle">1. STARTUP</text>
  <text x="145" y="352" font-size="9" fill="#64748B" text-anchor="middle">Calculated risks &amp; passion</text>

  <!-- 2. Growth -->
  <rect x="235" y="210" width="120" height="55" rx="6" fill="{'#E0F2FE' if highlight_stage == 'growth' else '#F1F5F9'}" stroke="{'#0284C7' if highlight_stage == 'growth' else '#CBD5E1'}" stroke-width="{'2' if highlight_stage == 'growth' else '1'}"/>
  <text x="295" y="230" font-size="11" font-weight="700" fill="#0F172A" text-anchor="middle">2. RAPID GROWTH</text>
  <text x="295" y="247" font-size="9" fill="#64748B" text-anchor="middle">Customer base expansion</text>

  <!-- 3. Maturity -->
  <rect x="420" y="100" width="120" height="55" rx="6" fill="{'#FEF3C7' if highlight_stage == 'maturity' else '#F1F5F9'}" stroke="{'#D97706' if highlight_stage == 'maturity' else '#CBD5E1'}" stroke-width="{'2' if highlight_stage == 'maturity' else '1'}"/>
  <text x="480" y="120" font-size="11" font-weight="700" fill="#0F172A" text-anchor="middle">3. MATURITY</text>
  <text x="480" y="137" font-size="9" fill="#64748B" text-anchor="middle">Peak profit &amp; market share</text>

  <!-- Decision Fork Marker -->
  <circle cx="520" cy="165" r="9" fill="#D97706" stroke="#FFFFFF" stroke-width="2"/>
  <text x="520" y="195" font-size="10" font-weight="700" fill="#B45309" text-anchor="middle">DECISION FORK</text>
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
    term: int = 4,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    blooms_taxonomy: str = "Applying",
) -> Dict[str, Any]:
    """Helper factory for 6-pillar compliant question payloads."""
    correct_answer = options[correct_idx]

    if not hints or len(hints) < 3:
        hints = [
            f"Recall the core entrepreneurial qualities and success factors related to {title}.",
            "Assess whether the issue involves founder personality, operational benchmarks, or sustainability.",
            "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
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
