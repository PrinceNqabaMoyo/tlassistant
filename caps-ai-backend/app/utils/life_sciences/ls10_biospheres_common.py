"""Shared plumbing for Grade 10 Life Sciences Term 3: Biospheres to ecosystems.

Contains the question envelope (6-pillar fields), deterministic variant selection,
and seed-varied inline vector SVG builders (pyramids, node/arrow graphs for food chains,
food webs and nutrient cycles, and climate charts). No LLM, no network, no clocks.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional, Tuple

TOPIC = "Biospheres to ecosystems"


def make_q(seed: int, num: str, archetype: str, prompt: str, correct: str, options: List[str],
           diagram_spec: Any = None, tags: Optional[List[str]] = None, hints: Optional[List[str]] = None,
           marks: int = 2, worked_solution: str = "", steps: Optional[List[str]] = None,
           difficulty: str = "medium") -> Dict[str, Any]:
    return {
        "id": f"ls10_bio_{seed}_{num}",
        "archetype": archetype,
        "subskill": archetype,
        "topic": TOPIC,
        "grade": 10,
        "subject": "Life Sciences",
        "term": 3,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "multiple_choice",
        "question_type": "multiple_choice",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags or [],
        "hints": hints or [],
        "marks": marks,
        "total_marks": marks,
        "sample_answer": correct,
        "worked_solution": worked_solution or correct,
        "canonical_solution": correct,
        "solution_steps": steps or [],
        "difficulty": difficulty,
        "mode": "compound",
    }


def from_variants(seed: int, num: str, archetype: str, variants: List[Dict[str, Any]],
                  tags: List[str], hints: List[str], marks: int = 2,
                  diagram_fn: Optional[Callable[[int, Dict[str, Any]], Dict[str, Any]]] = None,
                  steps: Optional[List[str]] = None, difficulty: str = "medium") -> Dict[str, Any]:
    """Pick variant (consecutive seeds give different variants), shuffle options with the seed."""
    rng = random.Random(seed * 7919 + int(num))
    v = variants[seed % len(variants)]
    correct = v["a"]
    options = [correct] + list(v["d"])
    rng.shuffle(options)
    spec = diagram_fn(seed, v) if diagram_fn else None
    ws = v.get("ws") or correct
    return make_q(
        seed=seed, num=num, archetype=archetype, prompt=v["q"], correct=correct, options=options,
        diagram_spec=spec, tags=tags, hints=hints, marks=marks, worked_solution=ws,
        steps=steps or ["Identify the ecological concept being tested", "Apply the relevant biological principle",
                        "State the conclusion using correct terminology"],
        difficulty=difficulty,
    )


# ---------------------------------------------------------------------------
# Inline vector SVG helpers
# ---------------------------------------------------------------------------

def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wrap_svg(seed: int, w: int, h: int, title: str, body: str) -> str:
    return (
        f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" width="100%" height="{h}"><!-- seed:{seed} -->'
        f'<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
        f'<path d="M0,0 L8,4 L0,8 z" fill="#334155"/></marker></defs>'
        f'<rect width="{w}" height="{h}" fill="#FFFFFF" stroke="#CBD5E1" rx="8"/>'
        f'<text x="{w // 2}" y="22" font-family="sans-serif" font-size="14" font-weight="bold" '
        f'fill="#1E293B" text-anchor="middle">{_esc(title)}</text>{body}</svg>'
    )


def spec(svg: str, title: str) -> Dict[str, Any]:
    return {"kind": "inline_svg", "svg": svg, "diagram_role": "context", "title": title}


def svg_pyramid(seed: int, title: str, levels: List[Tuple[str, str]], inverted: bool = False,
                color: str = "#16A34A") -> Dict[str, Any]:
    """levels: bottom-to-top list of (label, value text). Bars are drawn as centred trapezoid-like rects."""
    n = len(levels)
    h = 60 + n * 52
    body = []
    for i, (label, val) in enumerate(levels):
        rank = (n - 1 - i) if not inverted else i  # bottom bar widest unless inverted
        width = 120 + rank * (380 // max(n - 1, 1))
        y = h - 40 - (i + 1) * 50
        x = 350 - width // 2
        body.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="44" fill="{color}" fill-opacity="{0.35 + 0.15 * (i % 4)}" '
            f'stroke="#14532D" stroke-width="1.5" rx="3"/>'
            f'<text x="350" y="{y + 19}" font-family="sans-serif" font-size="11" font-weight="bold" fill="#052E16" '
            f'text-anchor="middle">{_esc(label)}</text>'
            f'<text x="350" y="{y + 35}" font-family="sans-serif" font-size="11" fill="#052E16" '
            f'text-anchor="middle">{_esc(val)}</text>'
        )
    return spec(wrap_svg(seed, 700, h, title, "".join(body)), title)


def svg_graph(seed: int, title: str, nodes: Dict[str, Tuple[int, int]], edges: List[Tuple[str, str]],
              edge_labels: Optional[Dict[Tuple[str, str], str]] = None, w: int = 700, h: int = 360,
              fill: str = "#ECFDF5", stroke: str = "#059669") -> Dict[str, Any]:
    """Nodes are centred (x, y) boxes; edges are arrows from the first to the second node."""
    bw, bh = 118, 34
    body = []
    for a, b in edges:
        ax, ay = nodes[a]
        bx, by = nodes[b]
        dx, dy = bx - ax, by - ay
        norm = max((dx * dx + dy * dy) ** 0.5, 1.0)
        sx = ax + dx / norm * (bw / 2 if abs(dx) >= abs(dy) else bh / 2 * abs(dx) / max(abs(dy), 1))
        sy = ay + dy / norm * (bh / 2 if abs(dy) > abs(dx) else bh / 2)
        ex = bx - dx / norm * (bw / 2 if abs(dx) >= abs(dy) else bh / 2 * abs(dx) / max(abs(dy), 1))
        ey = by - dy / norm * bh / 2
        body.append(f'<line x1="{sx:.0f}" y1="{sy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="#334155" '
                    f'stroke-width="2" marker-end="url(#ah)"/>')
        if edge_labels and (a, b) in edge_labels:
            body.append(f'<text x="{(ax + bx) / 2:.0f}" y="{(ay + by) / 2 - 4:.0f}" font-family="sans-serif" '
                        f'font-size="10" fill="#B45309" text-anchor="middle">{_esc(edge_labels[(a, b)])}</text>')
    for name, (x, y) in nodes.items():
        body.append(f'<rect x="{x - bw // 2}" y="{y - bh // 2}" width="{bw}" height="{bh}" fill="{fill}" '
                    f'stroke="{stroke}" stroke-width="1.5" rx="6"/>'
                    f'<text x="{x}" y="{y + 4}" font-family="sans-serif" font-size="11" font-weight="bold" '
                    f'fill="#064E3B" text-anchor="middle">{_esc(name)}</text>')
    return spec(wrap_svg(seed, w, h, title, "".join(body)), title)


def svg_climate(seed: int, title: str, rain: List[int], temp: List[int]) -> Dict[str, Any]:
    months = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    mx = max(rain) or 1
    body = ['<line x1="60" y1="260" x2="660" y2="260" stroke="#334155"/>',
            '<line x1="60" y1="50" x2="60" y2="260" stroke="#334155"/>',
            '<text x="20" y="150" font-family="sans-serif" font-size="10" fill="#1D4ED8" '
            'transform="rotate(-90 20 150)" text-anchor="middle">Rainfall (mm)</text>',
            '<text x="685" y="150" font-family="sans-serif" font-size="10" fill="#B91C1C" '
            'transform="rotate(90 685 150)" text-anchor="middle">Temperature (&#176;C)</text>']
    pts = []
    for i, (r, t) in enumerate(zip(rain, temp)):
        x = 80 + i * 48
        bh = int(200 * r / mx)
        body.append(f'<rect x="{x - 14}" y="{260 - bh}" width="28" height="{bh}" fill="#60A5FA" stroke="#1D4ED8"/>')
        body.append(f'<text x="{x}" y="276" font-family="sans-serif" font-size="10" text-anchor="middle">{months[i]}</text>')
        ty = 260 - int(t * 5)
        pts.append(f"{x},{ty}")
    body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#DC2626" stroke-width="2.5"/>')
    body.append(f'<text x="350" y="300" font-family="sans-serif" font-size="11" fill="#475569" text-anchor="middle">'
                f'Peak monthly rainfall {mx} mm; annual total {sum(rain)} mm; mean temperature {sum(temp) // 12} &#176;C</text>')
    return spec(wrap_svg(seed, 700, 320, title, "".join(body)), title)
