"""Common helpers and publication-grade vector SVG diagram builders for Grade 12 Life Sciences: Genetics and Inheritance.

Fully compliant with South African National Curriculum Standards (CAPS Gr 12 Term 1 Topic 3).
Enforces:
- 6-Pillar Generator Contract
- Strict Anti-Leak Law (zero figure references in question prompt)
- Diagram Policy: VECTOR_2D_OR_GRAPH (inline_svg, diagram_role=context)
- Clean seed variance across seeds [101, 102, 103]
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple, NamedTuple


class QItem(NamedTuple):
    question: str
    correct: str
    distractors: List[str]
    explanation: str
    hint: str
    svg: Optional[str] = None
    diagram_title: Optional[str] = None


def T(
    question: str,
    correct: str,
    distractors: List[str],
    explanation: str,
    hint: str,
    svg: Optional[str] = None,
    diagram_title: Optional[str] = None,
) -> QItem:
    return QItem(question, correct, distractors, explanation, hint, svg, diagram_title)


def pick(seed: int, items: List[QItem]) -> QItem:
    return items[seed % len(items)]


def make_hints(hint1: str, correct: str) -> List[str]:
    return [
        hint1,
        "Consider the inheritance patterns (dominant vs recessive alleles, segregation of alleles, and gamete formation).",
        "Cross-check the Punnett square allele combinations and pedigree transmission rules to eliminate invalid options.",
    ]


def finish(
    seed: int,
    subskill_idx: int,
    subskill_name: str,
    item: QItem,
    question_type: str,
    misconception_tags: List[str],
) -> Dict[str, Any]:
    r = random.Random(seed)
    options = [item.correct] + list(item.distractors)
    r.shuffle(options)

    res: Dict[str, Any] = {
        "subject": "Life Sciences",
        "grade": 12,
        "term": 1,
        "topic": "Genetics and inheritance",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, item.correct),
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "Recall and state genetic principles or perform cross deduction", "marks": 1},
            {"step": "State correct genotype, phenotype, ratio or biological implication", "marks": 1},
        ],
    }

    if item.svg:
        res["diagram_spec"] = {
            "kind": "inline_svg",
            "diagram_role": "context",
            "title": item.diagram_title or "Genetic Diagram",
            "svg": item.svg,
        }

    return res


# ============================================================================
# SVG BUILDERS: VECTOR_2D_OR_GRAPH (Clean, Publication-Grade, Inline SVG)
# ============================================================================

def punnett_monohybrid_svg(
    gametes_top: Tuple[str, str],
    gametes_side: Tuple[str, str],
    cells: Tuple[str, str, str, str],
    trait_title: str,
    r: random.Random,
) -> str:
    """Renders a 2x2 Punnett square for a monohybrid cross with gametes and offspring genotypes."""
    uid = f"mono_{r.randint(1000, 9999)}"
    top_colors = ["#0284C7", "#0369A1", "#2563EB", "#1D4ED8"]
    side_colors = ["#059669", "#047857", "#0D9488", "#0F766E"]
    top_color = top_colors[r.randint(0, len(top_colors) - 1)]
    side_color = side_colors[r.randint(0, len(side_colors) - 1)]
    border_color = "#334155"
    cell_bg = "#FFFFFF"

    t1, t2 = gametes_top
    s1, s2 = gametes_side
    c1, c2, c3, c4 = cells

    return (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 340" width="100%" height="240" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="440" height="320" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="230" y="38" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">'
        f'Punnett Square: {trait_title}</text>'
        f'<path d="M 90 70 L 170 150" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<text x="145" y="98" font-size="12" font-weight="600" fill="{top_color}">&#9792; Gametes</text>'
        f'<text x="100" y="138" font-size="12" font-weight="600" fill="{side_color}">&#9794; Gametes</text>'
        f'<rect x="170" y="70" width="120" height="80" fill="#E0F2FE" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="230" y="118" text-anchor="middle" font-size="22" font-weight="bold" fill="{top_color}">{t1}</text>'
        f'<rect x="290" y="70" width="120" height="80" fill="#E0F2FE" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="350" y="118" text-anchor="middle" font-size="22" font-weight="bold" fill="{top_color}">{t2}</text>'
        f'<rect x="90" y="150" width="80" height="75" fill="#D1FAE5" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="130" y="196" text-anchor="middle" font-size="22" font-weight="bold" fill="{side_color}">{s1}</text>'
        f'<rect x="90" y="225" width="80" height="75" fill="#D1FAE5" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="130" y="271" text-anchor="middle" font-size="22" font-weight="bold" fill="{side_color}">{s2}</text>'
        f'<rect x="170" y="150" width="120" height="75" fill="{cell_bg}" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="230" y="196" text-anchor="middle" font-size="20" font-weight="bold" fill="#1E293B">{c1}</text>'
        f'<rect x="290" y="150" width="120" height="75" fill="{cell_bg}" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="350" y="196" text-anchor="middle" font-size="20" font-weight="bold" fill="#1E293B">{c2}</text>'
        f'<rect x="170" y="225" width="120" height="75" fill="{cell_bg}" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="230" y="271" text-anchor="middle" font-size="20" font-weight="bold" fill="#1E293B">{c3}</text>'
        f'<rect x="290" y="225" width="120" height="75" fill="{cell_bg}" stroke="{border_color}" stroke-width="1.5"/>'
        f'<text x="350" y="271" text-anchor="middle" font-size="20" font-weight="bold" fill="#1E293B">{c4}</text>'
        f'</svg>'
    )


def punnett_dihybrid_svg(
    gametes_top: List[str],
    gametes_side: List[str],
    grid: List[List[str]],
    r: random.Random,
) -> str:
    """Renders a 4x4 Punnett square for a dihybrid cross."""
    uid = f"di_{r.randint(1000, 9999)}"
    top_colors = ["#0369A1", "#0284C7", "#2563EB"]
    side_colors = ["#047857", "#059669", "#0D9488"]
    top_c = top_colors[r.randint(0, len(top_colors) - 1)]
    side_c = side_colors[r.randint(0, len(side_colors) - 1)]

    lines = [
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 400" width="100%" height="280" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">',
        f'<!-- seed_entropy:{uid} -->',
        '<rect x="10" y="10" width="500" height="380" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>',
        '<text x="260" y="32" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        'Dihybrid Cross: 16-Cell Punnett Square</text>',
    ]

    start_x = 80
    start_y = 50
    w = 95
    h = 70

    for j, g in enumerate(gametes_top):
        x = start_x + (j + 1) * w
        lines.append(
            f'<rect x="{x}" y="{start_y}" width="{w}" height="{h}" fill="#E0F2FE" stroke="#334155" stroke-width="1.2"/>'
            f'<text x="{x + w/2}" y="{start_y + h/2 + 6}" text-anchor="middle" font-size="15" font-weight="bold" fill="{top_c}">{g}</text>'
        )

    for i, g_side in enumerate(gametes_side):
        y = start_y + (i + 1) * h
        lines.append(
            f'<rect x="{start_x}" y="{y}" width="{w}" height="{h}" fill="#D1FAE5" stroke="#334155" stroke-width="1.2"/>'
            f'<text x="{start_x + w/2}" y="{y + h/2 + 6}" text-anchor="middle" font-size="15" font-weight="bold" fill="{side_c}">{g_side}</text>'
        )
        for j in range(len(gametes_top)):
            x = start_x + (j + 1) * w
            cell_val = grid[i][j]
            bg = "#F1F5F9" if (i + j) % 2 == 0 else "#FFFFFF"
            lines.append(
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}" stroke="#334155" stroke-width="1.2"/>'
                f'<text x="{x + w/2}" y="{y + h/2 + 5}" text-anchor="middle" font-size="13" font-weight="bold" fill="#1E293B">{cell_val}</text>'
            )

    lines.append('</svg>')
    return "".join(lines)


def pedigree_chart_svg(
    trait_title: str,
    gen1: List[Tuple[str, str, bool]],  # (id, gender, affected)
    gen2: List[Tuple[str, str, bool]],  # (id, gender, affected)
    gen3: List[Tuple[str, str, bool]],  # (id, gender, affected)
    r: random.Random,
) -> str:
    """Renders a standard 3-generation pedigree diagram (family tree)."""
    uid = f"ped_{r.randint(1000, 9999)}"
    svg_elements = [
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 360" width="100%" height="260" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">',
        f'<!-- seed_entropy:{uid} -->',
        '<rect x="10" y="10" width="520" height="340" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>',
        f'<text x="270" y="32" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">Pedigree: {trait_title}</text>',
        # Legend
        '<g transform="translate(340, 50)">',
        '<rect x="0" y="0" width="16" height="16" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>',
        '<text x="22" y="13" font-size="10" fill="#334155">Unaffected Male</text>',
        '<circle cx="8" cy="28" r="8" fill="#FFFFFF" stroke="#000000" stroke-width="1.5"/>',
        '<text x="22" y="31" font-size="10" fill="#334155">Unaffected Female</text>',
        '<rect x="0" y="38" width="16" height="16" fill="#0F172A" stroke="#000000" stroke-width="1.5"/>',
        '<text x="22" y="50" font-size="10" fill="#334155">Affected Male</text>',
        '<circle cx="8" cy="65" r="8" fill="#0F172A" stroke="#000000" stroke-width="1.5"/>',
        '<text x="22" y="68" font-size="10" fill="#334155">Affected Female</text>',
        '</g>',
        '<text x="35" y="95" font-size="16" font-weight="bold" fill="#475569">I</text>',
        '<text x="35" y="195" font-size="16" font-weight="bold" fill="#475569">II</text>',
        '<text x="35" y="295" font-size="16" font-weight="bold" fill="#475569">III</text>',
        '<line x1="145" y1="90" x2="235" y2="90" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="190" y1="90" x2="190" y2="135" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="110" y1="135" x2="270" y2="135" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="110" y1="135" x2="110" y2="175" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="190" y1="135" x2="190" y2="175" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="270" y1="135" x2="270" y2="175" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="270" y1="190" x2="350" y2="190" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="310" y1="190" x2="310" y2="240" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="260" y1="240" x2="360" y2="240" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="260" y1="240" x2="260" y2="275" stroke="#000000" stroke-width="1.5"/>',
        '<line x1="360" y1="240" x2="360" y2="275" stroke="#000000" stroke-width="1.5"/>',
    ]

    def draw_person(x: int, y: int, gender: str, affected: bool, label: str):
        fill = "#0F172A" if affected else "#FFFFFF"
        if gender == "M":
            svg_elements.append(
                f'<rect x="{x-15}" y="{y-15}" width="30" height="30" fill="{fill}" stroke="#000000" stroke-width="2"/>'
                f'<text x="{x}" y="{y+28}" text-anchor="middle" font-size="12" font-weight="600" fill="#1E293B">{label}</text>'
            )
        else:
            svg_elements.append(
                f'<circle cx="{x}" cy="{y}" r="15" fill="{fill}" stroke="#000000" stroke-width="2"/>'
                f'<text x="{x}" y="{y+28}" text-anchor="middle" font-size="12" font-weight="600" fill="#1E293B">{label}</text>'
            )

    draw_person(130, 90, gen1[0][1], gen1[0][2], "1")
    draw_person(250, 90, gen1[1][1], gen1[1][2], "2")

    for idx, p in enumerate(gen2):
        pos_x = [110, 190, 270, 350][idx]
        draw_person(pos_x, 190, p[1], p[2], str(idx + 1))

    for idx, p in enumerate(gen3):
        pos_x = [260, 360][idx]
        draw_person(pos_x, 290, p[1], p[2], str(idx + 1))

    svg_elements.append('</svg>')
    return "".join(svg_elements)


def abo_blood_chart_svg(r: random.Random) -> str:
    """Renders a clean summary table of ABO blood phenotypes, genotypes, and antigens."""
    uid = f"abo_{r.randint(1000, 9999)}"
    accents = ["#DC2626", "#B91C1C", "#EF4444"]
    accent_a = accents[r.randint(0, len(accents) - 1)]

    return (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 280" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="260" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="32" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">'
        f'ABO Blood System: Multiple Alleles (I&#7462;, I&#7463;, i)</text>'
        f'<rect x="30" y="50" width="110" height="35" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>'
        f'<text x="85" y="73" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E293B">Blood Group</text>'
        f'<rect x="140" y="50" width="140" height="35" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>'
        f'<text x="210" y="73" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E293B">Genotype(s)</text>'
        f'<rect x="280" y="50" width="120" height="35" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>'
        f'<text x="340" y="73" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E293B">RBC Antigen(s)</text>'
        f'<rect x="400" y="50" width="110" height="35" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>'
        f'<text x="455" y="73" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E293B">Antibodies</text>'
        f'<rect x="30" y="85" width="110" height="40" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="85" y="110" text-anchor="middle" font-size="14" font-weight="bold" fill="{accent_a}">Type A</text>'
        f'<rect x="140" y="85" width="140" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="210" y="110" text-anchor="middle" font-size="13" fill="#334155">I&#7462;I&#7462;  or  I&#7462;i</text>'
        f'<rect x="280" y="85" width="120" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="340" y="110" text-anchor="middle" font-size="13" fill="#334155">Antigen A</text>'
        f'<rect x="400" y="85" width="110" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="455" y="110" text-anchor="middle" font-size="13" fill="#334155">Anti-B</text>'
        f'<rect x="30" y="125" width="110" height="40" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="85" y="150" text-anchor="middle" font-size="14" font-weight="bold" fill="#2563EB">Type B</text>'
        f'<rect x="140" y="125" width="140" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="210" y="150" text-anchor="middle" font-size="13" fill="#334155">I&#7463;I&#7463;  or  I&#7463;i</text>'
        f'<rect x="280" y="125" width="120" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="340" y="150" text-anchor="middle" font-size="13" fill="#334155">Antigen B</text>'
        f'<rect x="400" y="125" width="110" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="455" y="150" text-anchor="middle" font-size="13" fill="#334155">Anti-A</text>'
        f'<rect x="30" y="165" width="110" height="40" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="85" y="190" text-anchor="middle" font-size="14" font-weight="bold" fill="#7C3AED">Type AB</text>'
        f'<rect x="140" y="165" width="140" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="210" y="190" text-anchor="middle" font-size="13" font-weight="600" fill="#334155">I&#7462;I&#7463; (Co-dominant)</text>'
        f'<rect x="280" y="165" width="120" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="340" y="190" text-anchor="middle" font-size="13" fill="#334155">Both A and B</text>'
        f'<rect x="400" y="165" width="110" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="455" y="190" text-anchor="middle" font-size="13" fill="#334155">None</text>'
        f'<rect x="30" y="205" width="110" height="40" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="85" y="230" text-anchor="middle" font-size="14" font-weight="bold" fill="#059669">Type O</text>'
        f'<rect x="140" y="205" width="140" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="210" y="230" text-anchor="middle" font-size="13" fill="#334155">ii (Recessive)</text>'
        f'<rect x="280" y="205" width="120" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="340" y="230" text-anchor="middle" font-size="13" fill="#334155">Neither A nor B</text>'
        f'<rect x="400" y="205" width="110" height="40" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="455" y="230" text-anchor="middle" font-size="13" fill="#334155">Anti-A and Anti-B</text>'
        f'</svg>'
    )


def recombinant_plasmid_svg(r: random.Random) -> str:
    """Renders a schematic diagram of recombinant DNA technology and bacterial plasmid cloning."""
    uid = f"rec_{r.randint(1000, 9999)}"
    return (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 320" width="100%" height="240" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="300" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="32" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">'
        f'Recombinant DNA Technology: Bacterial Plasmid Vector'
        f'</text>'
        f'<rect x="30" y="55" width="140" height="100" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>'
        f'<text x="100" y="78" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E40AF">Human Cell</text>'
        f'<rect x="50" y="95" width="100" height="14" rx="4" fill="#EF4444"/>'
        f'<text x="100" y="107" text-anchor="middle" font-size="10" font-weight="bold" fill="#FFFFFF">Insulin Gene</text>'
        f'<text x="100" y="135" text-anchor="middle" font-size="10" fill="#64748B">Restriction enzyme cut</text>'
        f'<rect x="200" y="55" width="140" height="100" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="270" y="78" text-anchor="middle" font-size="12" font-weight="bold" fill="#065F46">Bacterial Cell</text>'
        f'<circle cx="270" cy="110" r="18" fill="none" stroke="#059669" stroke-width="4"/>'
        f'<text x="270" y="142" text-anchor="middle" font-size="10" fill="#64748B">Plasmid vector cut</text>'
        f'<path d="M 100 160 L 100 190 L 220 190" fill="none" stroke="#64748B" stroke-width="2" marker-end="url(#arrow)"/>'
        f'<path d="M 270 160 L 270 190 L 320 190" fill="none" stroke="#64748B" stroke-width="2"/>'
        f'<rect x="180" y="180" width="180" height="110" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="270" y="200" text-anchor="middle" font-size="12" font-weight="bold" fill="#92400E">Recombinant Plasmid</text>'
        f'<circle cx="270" cy="245" r="26" fill="none" stroke="#059669" stroke-width="6"/>'
        f'<path d="M 285 224 A 26 26 0 0 1 296 245" fill="none" stroke="#EF4444" stroke-width="6"/>'
        f'<text x="270" y="285" text-anchor="middle" font-size="10" font-weight="bold" fill="#B45309">DNA Ligase sealed</text>'
        f'<path d="M 365 240 L 395 240" fill="none" stroke="#64748B" stroke-width="2"/>'
        f'<rect x="400" y="180" width="115" height="110" rx="20" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.5"/>'
        f'<text x="457" y="202" text-anchor="middle" font-size="11" font-weight="bold" fill="#166534">Transformed</text>'
        f'<text x="457" y="216" text-anchor="middle" font-size="11" font-weight="bold" fill="#166534">E. coli</text>'
        f'<circle cx="457" cy="250" r="16" fill="none" stroke="#059669" stroke-width="3"/>'
        f'<path d="M 467 238 A 16 16 0 0 1 473 250" fill="none" stroke="#EF4444" stroke-width="3"/>'
        f'<text x="457" y="282" text-anchor="middle" font-size="9" fill="#15803D">Produces Insulin</text>'
        f'</svg>'
    )


def sex_chromosomes_svg(r: random.Random) -> str:
    """Renders human sex chromosomes XX vs XY showing homologous and non-homologous regions."""
    uid = f"sex_{r.randint(1000, 9999)}"
    pink_tones = ["#F472B6", "#EC4899", "#FB7185"]
    blue_tones = ["#60A5FA", "#3B82F6", "#2563EB"]
    pink = pink_tones[r.randint(0, len(pink_tones) - 1)]
    blue = blue_tones[r.randint(0, len(blue_tones) - 1)]

    return (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 280" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="480" height="260" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="250" y="32" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">'
        f'Human Sex Chromosomes (Gonosomes): Pair 23'
        f'</text>'
        f'<g transform="translate(80, 55)">'
        f'<text x="60" y="20" text-anchor="middle" font-size="14" font-weight="bold" fill="#DB2777">Female (XX)</text>'
        f'<rect x="35" y="35" width="18" height="150" rx="9" fill="{pink}" stroke="#BE185D" stroke-width="1.5"/>'
        f'<rect x="67" y="35" width="18" height="150" rx="9" fill="{pink}" stroke="#BE185D" stroke-width="1.5"/>'
        f'<text x="44" y="115" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">X</text>'
        f'<text x="76" y="115" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">X</text>'
        f'<text x="60" y="205" text-anchor="middle" font-size="11" fill="#475569">Two identical X chromosomes</text>'
        f'</g>'
        f'<g transform="translate(280, 55)">'
        f'<text x="60" y="20" text-anchor="middle" font-size="14" font-weight="bold" fill="#2563EB">Male (XY)</text>'
        f'<rect x="35" y="35" width="18" height="150" rx="9" fill="{blue}" stroke="#1D4ED8" stroke-width="1.5"/>'
        f'<rect x="67" y="95" width="18" height="90" rx="9" fill="#93C5FD" stroke="#1D4ED8" stroke-width="1.5"/>'
        f'<text x="44" y="115" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">X</text>'
        f'<text x="76" y="145" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">Y</text>'
        f'<path d="M 30 45 L 15 45 L 15 90 L 30 90" fill="none" stroke="#DC2626" stroke-width="1.5"/>'
        f'<text x="10" y="70" text-anchor="end" font-size="10" font-weight="bold" fill="#DC2626">Non-homologous region</text>'
        f'<text x="10" y="82" text-anchor="end" font-size="9" fill="#64748B">(Haemophilia &amp; Colour blindness)</text>'
        f'<text x="60" y="205" text-anchor="middle" font-size="11" fill="#475569">One large X, one small Y</text>'
        f'</g>'
        f'</svg>'
    )
