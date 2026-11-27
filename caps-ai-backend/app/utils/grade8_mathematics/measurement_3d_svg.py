"""Grade 8 Mathematics — Surface Area & Volume of 3D Objects Blender 5.2.3 + Vector SVG Visualizations.
Embeds verified orthographic Blender 5.2.3 renders (/diagrams/blender_3d_*.jpg)
and 3D glTF models (/models/blender_3d_*.glb) alongside dynamic seeded dimension callouts:
  - Cube with side length s and right-prism geometry.
  - Rectangular prism (cuboid) with length, breadth, and height.
  - Triangular prism with triangular cross-section (base, height) and prism length.
  - Liquid container / fish tank with water level.
  - Composite 3D object (cube mounted on top of rectangular prism / L-shaped prism).
"""
from __future__ import annotations

import random
from typing import Dict, Any
from xml.sax.saxutils import escape as _esc


def _blender_attrs_and_bg(solid_key: str, w: int, h: int, seed: int) -> tuple[str, str]:
    exam_plate = f"/diagrams/blender_3d_{solid_key}_exam_stipple.jpg"
    tb_plate = f"/diagrams/blender_3d_{solid_key}_textbook.jpg"
    glb_model = f"/models/blender_3d_{solid_key}.glb"
    open_tag = (
        f'<!-- seed: {seed} -->'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" '
        f'data-blender-plate="{exam_plate}" data-blender-textbook="{tb_plate}" data-model-glb="{glb_model}" '
        f'style="background:#ffffff; font-family:system-ui,sans-serif;">'
    )
    bg_img = (
        f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<image href="{exam_plate}" x="24" y="14" width="{w - 48}" height="{h - 44}" preserveAspectRatio="xMidYMid meet" opacity="0.28"/>'
    )
    return open_tag, bg_img


def draw_cube_3d_svg(s: float | int, seed: int = 101) -> str:
    """Renders a Blender-backed 3D cube with edge length s."""
    rng = random.Random(seed)
    w, h = 340, 245
    dx = rng.choice([-6, 0, 6])
    dy = rng.choice([-4, 0, 4])

    ox, oy = 115 + dx, 155 + dy
    size = 88
    iso_x, iso_y = 44, 25

    f_bl, f_br = (ox, oy), (ox + size, oy)
    f_tr, f_tl = (ox + size, oy - size), (ox, oy - size)
    t_tr, t_tl = (f_tr[0] + iso_x, f_tr[1] - iso_y), (f_tl[0] + iso_x, f_tl[1] - iso_y)
    r_br = (f_br[0] + iso_x, f_br[1] - iso_y)

    open_tag, bg_img = _blender_attrs_and_bg("cube", w, h, seed)
    lines = [
        open_tag,
        bg_img,
        f'  <polygon points="{f_bl[0]},{f_bl[1]} {f_br[0]},{f_br[1]} {f_tr[0]},{f_tr[1]} {f_tl[0]},{f_tl[1]}" fill="#93c5fd" fill-opacity="0.45" stroke="#1e3a8a" stroke-width="2"/>',
        f'  <polygon points="{f_tl[0]},{f_tl[1]} {f_tr[0]},{f_tr[1]} {t_tr[0]},{t_tr[1]} {t_tl[0]},{t_tl[1]}" fill="#bfdbfe" fill-opacity="0.55" stroke="#1e3a8a" stroke-width="2"/>',
        f'  <polygon points="{f_tr[0]},{f_tr[1]} {t_tr[0]},{t_tr[1]} {r_br[0]},{r_br[1]} {f_br[0]},{f_br[1]}" fill="#60a5fa" fill-opacity="0.38" stroke="#1e3a8a" stroke-width="2"/>',
        f'  <text x="{(f_bl[0]+f_br[0])/2}" y="{f_bl[1]+20}" font-size="12" font-weight="bold" fill="#1e3a8a" text-anchor="middle">s = {s} cm</text>',
        f'  <text x="{f_bl[0]-12}" y="{(f_bl[1]+f_tl[1])/2}" font-size="12" font-weight="bold" fill="#1e3a8a" text-anchor="end">s = {s} cm</text>',
        f'  <text x="{(t_tr[0]+r_br[0])/2+14}" y="{(t_tr[1]+r_br[1])/2}" font-size="12" font-weight="bold" fill="#1e3a8a">s = {s} cm</text>',
        f'  <text x="{w/2}" y="{h-10}" font-size="11" fill="#475569" text-anchor="middle">Cube (6 congruent square faces, edge {s} cm)</text>',
        '</svg>',
    ]
    return "\n".join(lines)


def draw_rectangular_prism_3d_svg(
    l: float | int,
    b: float | int,
    h_val: float | int,
    unit: str = "cm",
    seed: int = 101,
) -> str:
    """Renders a Blender-backed 3D rectangular prism (cuboid) with length, breadth, and height."""
    rng = random.Random(seed)
    w, h = 350, 245
    dx = rng.choice([-8, 0, 8])
    dy = rng.choice([-5, 0, 5])

    ox, oy = 78 + dx, 166 + dy
    pw, ph = 138, 70
    iso_x, iso_y = 54, 28

    f_bl, f_br = (ox, oy), (ox + pw, oy)
    f_tr, f_tl = (ox + pw, oy - ph), (ox, oy - ph)
    t_tr, t_tl = (f_tr[0] + iso_x, f_tr[1] - iso_y), (f_tl[0] + iso_x, f_tl[1] - iso_y)
    r_br = (f_br[0] + iso_x, f_br[1] - iso_y)

    open_tag, bg_img = _blender_attrs_and_bg("rectangular_prism", w, h, seed)
    lines = [
        open_tag,
        bg_img,
        f'  <polygon points="{f_bl[0]},{f_bl[1]} {f_br[0]},{f_br[1]} {f_tr[0]},{f_tr[1]} {f_tl[0]},{f_tl[1]}" fill="#fed7aa" fill-opacity="0.45" stroke="#c2410c" stroke-width="2"/>',
        f'  <polygon points="{f_tl[0]},{f_tl[1]} {f_tr[0]},{f_tr[1]} {t_tr[0]},{t_tr[1]} {t_tl[0]},{t_tl[1]}" fill="#ffedd5" fill-opacity="0.65" stroke="#c2410c" stroke-width="2"/>',
        f'  <polygon points="{f_tr[0]},{f_tr[1]} {t_tr[0]},{t_tr[1]} {r_br[0]},{r_br[1]} {f_br[0]},{f_br[1]}" fill="#fdba74" fill-opacity="0.38" stroke="#c2410c" stroke-width="2"/>',
        f'  <text x="{(f_bl[0]+f_br[0])/2}" y="{f_bl[1]+18}" font-size="12" font-weight="bold" fill="#9a3412" text-anchor="middle">l = {l} {unit}</text>',
        f'  <text x="{f_bl[0]-10}" y="{(f_bl[1]+f_tl[1])/2}" font-size="12" font-weight="bold" fill="#9a3412" text-anchor="end">h = {h_val} {unit}</text>',
        f'  <text x="{(r_br[0]+f_br[0])/2+12}" y="{(r_br[1]+f_br[1])/2+14}" font-size="12" font-weight="bold" fill="#9a3412">b = {b} {unit}</text>',
        f'  <text x="{w/2}" y="{h-10}" font-size="11" fill="#475569" text-anchor="middle">Rectangular Prism ({l} × {b} × {h_val} {unit})</text>',
        '</svg>',
    ]
    return "\n".join(lines)


def draw_triangular_prism_3d_svg(
    b_tri: float | int,
    h_tri: float | int,
    hyp_tri: float | int,
    l_prism: float | int,
    unit: str = "cm",
    seed: int = 101,
) -> str:
    """Renders a Blender-backed right triangular prism with triangular cross-section."""
    rng = random.Random(seed)
    w, h = 350, 245
    dx = rng.choice([-8, 0, 8])
    dy = rng.choice([-5, 0, 5])

    ox, oy = 82 + dx, 170 + dy
    tw, th = 90, 75
    ext_x, ext_y = 108, 44

    p_b, p_c, p_a = (ox, oy), (ox + tw, oy), (ox, oy - th)
    p_c_back = (p_c[0] + ext_x, p_c[1] - ext_y)
    p_a_back = (p_a[0] + ext_x, p_a[1] - ext_y)

    open_tag, bg_img = _blender_attrs_and_bg("triangular_prism", w, h, seed)
    lines = [
        open_tag,
        bg_img,
        f'  <polygon points="{p_a[0]},{p_a[1]} {p_c[0]},{p_c[1]} {p_c_back[0]},{p_c_back[1]} {p_a_back[0]},{p_a_back[1]}" fill="#bbf7d0" fill-opacity="0.48" stroke="#15803d" stroke-width="2"/>',
        f'  <polygon points="{p_b[0]},{p_b[1]} {p_c[0]},{p_c[1]} {p_a[0]},{p_a[1]}" fill="#86efac" fill-opacity="0.65" stroke="#15803d" stroke-width="2"/>',
        f'  <polyline points="{p_b[0]},{p_b[1]-12} {p_b[0]+12},{p_b[1]-12} {p_b[0]+12},{p_b[1]}" fill="none" stroke="#166534" stroke-width="1.5"/>',
        f'  <line x1="{p_c[0]}" y1="{p_c[1]}" x2="{p_c_back[0]}" y2="{p_c_back[1]}" stroke="#15803d" stroke-width="2"/>',
        f'  <line x1="{p_c_back[0]}" y1="{p_c_back[1]}" x2="{p_a_back[0]}" y2="{p_a_back[1]}" stroke="#15803d" stroke-width="1.5" stroke-dasharray="3,3"/>',
        f'  <text x="{(p_b[0]+p_c[0])/2}" y="{p_b[1]+18}" font-size="12" font-weight="bold" fill="#14532d" text-anchor="middle">base = {b_tri} {unit}</text>',
        f'  <text x="{p_b[0]-10}" y="{(p_b[1]+p_a[1])/2}" font-size="12" font-weight="bold" fill="#14532d" text-anchor="end">h = {h_tri} {unit}</text>',
        f'  <text x="{(p_c[0]+p_c_back[0])/2+14}" y="{(p_c[1]+p_c_back[1])/2+12}" font-size="12" font-weight="bold" fill="#14532d">H = {l_prism} {unit}</text>',
        f'  <text x="{(p_a[0]+p_c[0])/2-8}" y="{(p_a[1]+p_c[1])/2-6}" font-size="11" font-weight="bold" fill="#166534">{hyp_tri} {unit}</text>',
        '</svg>',
    ]
    return "\n".join(lines)


def draw_tank_water_svg(
    l: float | int,
    b: float | int,
    h_val: float | int,
    water_h: float | int,
    seed: int = 101,
) -> str:
    """Renders a Blender-backed rectangular tank partially filled with water."""
    rng = random.Random(seed)
    w, h = 350, 245
    dx = rng.choice([-6, 0, 6])
    dy = rng.choice([-4, 0, 4])

    ox, oy = 82 + dx, 172 + dy
    pw, ph = 138, 88
    iso_x, iso_y = 48, 24

    frac = min(1.0, max(0.1, float(water_h) / float(h_val))) if h_val > 0 else 0.5
    w_ph = ph * frac

    open_tag, bg_img = _blender_attrs_and_bg("rectangular_prism", w, h, seed)
    lines = [
        open_tag,
        bg_img,
        f'  <polygon points="{ox},{oy} {ox+pw},{oy} {ox+pw},{oy-w_ph} {ox},{oy-w_ph}" fill="#38bdf8" fill-opacity="0.55"/>',
        f'  <polygon points="{ox},{oy-w_ph} {ox+pw},{oy-w_ph} {ox+pw+iso_x},{oy-w_ph-iso_y} {ox+iso_x},{oy-w_ph-iso_y}" fill="#0284c7" fill-opacity="0.45"/>',
        f'  <polygon points="{ox+pw},{oy} {ox+pw+iso_x},{oy-iso_y} {ox+pw+iso_x},{oy-w_ph-iso_y} {ox+pw},{oy-w_ph}" fill="#0369a1" fill-opacity="0.45"/>',
        f'  <polygon points="{ox},{oy} {ox+pw},{oy} {ox+pw},{oy-ph} {ox},{oy-ph}" fill="none" stroke="#334155" stroke-width="2"/>',
        f'  <polygon points="{ox},{oy-ph} {ox+pw},{oy-ph} {ox+pw+iso_x},{oy-ph-iso_y} {ox+iso_x},{oy-ph-iso_y}" fill="none" stroke="#334155" stroke-width="1.5"/>',
        f'  <polygon points="{ox+pw},{oy} {ox+pw+iso_x},{oy-iso_y} {ox+pw+iso_x},{oy-ph-iso_y} {ox+pw},{oy-ph}" fill="none" stroke="#334155" stroke-width="1.5"/>',
        f'  <text x="{(ox+ox+pw)/2}" y="{oy+18}" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">l = {l} cm, b = {b} cm</text>',
        f'  <text x="{ox+pw+iso_x+8}" y="{oy-w_ph/2}" font-size="11" font-weight="bold" fill="#0284c7">Depth = {water_h} cm</text>',
        '</svg>',
    ]
    return "\n".join(lines)


def draw_composite_prism_svg(
    base_l: float | int,
    base_b: float | int,
    base_h: float | int,
    cube_s: float | int,
    seed: int = 101,
) -> str:
    """Renders a Blender-backed composite solid."""
    rng = random.Random(seed)
    w, h = 350, 250
    dx = rng.choice([-6, 0, 6])
    dy = rng.choice([-4, 0, 4])

    ox, oy = 82 + dx, 185 + dy
    pw, ph = 138, 54
    iso_x, iso_y = 44, 22
    cs = 44
    c_ox, c_oy = ox + (pw - cs) / 2, oy - ph
    c_iso_x, c_iso_y = 24, 12

    open_tag, bg_img = _blender_attrs_and_bg("l_shaped_prism", w, h, seed)
    lines = [
        open_tag,
        bg_img,
        f'  <polygon points="{ox},{oy} {ox+pw},{oy} {ox+pw},{oy-ph} {ox},{oy-ph}" fill="#cbd5e1" fill-opacity="0.7" stroke="#334155" stroke-width="2"/>',
        f'  <polygon points="{ox},{oy-ph} {ox+pw},{oy-ph} {ox+pw+iso_x},{oy-ph-iso_y} {ox+iso_x},{oy-ph-iso_y}" fill="#e2e8f0" fill-opacity="0.75" stroke="#334155" stroke-width="2"/>',
        f'  <polygon points="{ox+pw},{oy-ph} {ox+pw+iso_x},{oy-ph-iso_y} {ox+pw+iso_x},{oy-iso_y} {ox+pw},{oy}" fill="#94a3b8" fill-opacity="0.7" stroke="#334155" stroke-width="2"/>',
        f'  <polygon points="{c_ox},{c_oy} {c_ox+cs},{c_oy} {c_ox+cs},{c_oy-cs} {c_ox},{c_oy-cs}" fill="#fbcfe8" fill-opacity="0.8" stroke="#be185d" stroke-width="2"/>',
        f'  <polygon points="{c_ox},{c_oy-cs} {c_ox+cs},{c_oy-cs} {c_ox+cs+c_iso_x},{c_oy-cs-c_iso_y} {c_ox+c_iso_x},{c_oy-cs-c_iso_y}" fill="#fdf2f8" stroke="#be185d" stroke-width="2"/>',
        f'  <polygon points="{c_ox+cs},{c_oy-cs} {c_ox+cs+c_iso_x},{c_oy-cs-c_iso_y} {c_ox+cs+c_iso_x},{c_oy-c_iso_y} {c_ox+cs},{c_oy}" fill="#f472b6" stroke="#be185d" stroke-width="2"/>',
        f'  <text x="{ox+pw/2}" y="{oy+18}" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">Base: {base_l} × {base_b} × {base_h} cm</text>',
        f'  <text x="{c_ox-8}" y="{c_oy-cs/2}" font-size="11" font-weight="bold" fill="#be185d" text-anchor="end">Cube: {cube_s} cm</text>',
        '</svg>',
    ]
    return "\n".join(lines)


def build_gr8_blender_plate_spec(
    solid_key: str,
    header_label: str,
    footer_label: str,
    seed: int,
) -> Dict[str, Any]:
    """Build a direct Blender 5.2.3 plate + .glb inline_svg diagram_spec for Gr8 3D mensuration."""
    exam_plate = f"/diagrams/blender_3d_{solid_key}_exam_stipple.jpg"
    tb_plate = f"/diagrams/blender_3d_{solid_key}_textbook.jpg"
    glb_model = f"/models/blender_3d_{solid_key}.glb"
    pad = 18 + (seed % 5) * 2
    svg = (
        f'<!-- s:{seed} -->'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300" width="100%" '
        f'data-blender-plate="{exam_plate}" data-blender-textbook="{tb_plate}" data-model-glb="{glb_model}" '
        f'style="max-width:400px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="4" y="4" width="392" height="292" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>'
        f'<rect x="4" y="4" width="392" height="28" rx="6" fill="#13519C"/>'
        f'<text x="200" y="22" text-anchor="middle" font-size="11" font-weight="bold" fill="#FFFFFF">{_esc(header_label)}</text>'
        f'<image href="{exam_plate}" x="{pad}" y="36" width="{400 - 2 * pad}" height="228" preserveAspectRatio="xMidYMid meet"/>'
        f'<line x1="14" y1="38" x2="26" y2="38" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="14" y1="38" x2="14" y2="50" stroke="#64748B" stroke-width="1.5"/>'
        f'<text x="200" y="282" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">{_esc(footer_label)}</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "blender_plate": exam_plate,
        "model_glb": glb_model,
        "svg": svg,
    }
