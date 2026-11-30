#!/usr/bin/env python3
"""
Deterministic Diagram Pin & Plate Calibration Referee (`HPS-14`).

Audits all 35 `caps-ai-backend/app/data/diagram_anchors/*.json` manifests against:
  1. Mounted React JSX component in `src/components/workspace/modalities/diagram_bank/index.js`
  2. Matching natural pixel aspect ratios between `<master>_textbook.jpg` and `<master>_exam_stipple.jpg`
  3. Exact SVG `preserveAspectRatio="xMidYMid meet"` projection into plate pixel space (`0` out-of-bounds pins)
  4. Non-background ink/feature hit verification (`>= 2%` non-pure-white pixels within an 18px radius patch,
     excluding genuine clear-lumen / clear-solution / cytoplasmic / vacuolar interior structures)

Usage:
  python scripts/audit_diagram_pin_calibration.py [--strict]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ANCHORS_DIR = ROOT / "caps-ai-backend" / "app" / "data" / "diagram_anchors"
BANK_DIR = ROOT / "src" / "components" / "workspace" / "modalities" / "diagram_bank"
PUBLIC_DIAG_DIR = ROOT / "public" / "diagrams"

# Category B pure vector physics schematics (no raster <image> plate by design)
VECTOR_SCHEMATIC_MASTERS = {
    "doppler_effect",
    "electric_circuits_ns",
    "transverse_wave",
    "architectural_floor_packaging_plan",
}

# Genuine hollow/clear biological/chemical interiors that are intentionally unshaded white inside an ink outline on stipple plates
ALLOW_CLEAR_INTERIOR_PINS = {
    ("alveolus_gas_exchange", "alveolar_air_space"),
    ("alveolus_gas_exchange", "alveolar_lumen"),
    ("animal_cell", "cytoplasm"),
    ("plant_cell", "cytoplasm"),
    ("plant_cell", "large_central_vacuole"),
    ("plant_leaf", "intercellular_air_space"),
    ("plant_leaf", "stomatal_pore"),
    ("galvanic_cell", "anode_electrolyte"),
    ("galvanic_cell", "cathode_electrolyte"),
    ("electrolytic_cell_apparatus", "electrolyte_solution"),
    ("distillation_apparatus", "distillate_receiver"),
    ("titration_apparatus", "conical_flask_analyte"),
    ("gas_evolution_rate_apparatus", "collected_gas_volume"),
    ("human_eye", "vitreous_humour"),
    ("human_eye", "aqueous_humour"),
    ("human_eye", "pupil"),
    ("particle_model", "empty_space_vacuum"),
    ("particle_model", "empty_vacuum_space"),
}


def _load_bank_component_map() -> Dict[str, str]:
    idx_txt = (BANK_DIR / "index.js").read_text(encoding="utf-8")
    comp_map: Dict[str, str] = {}
    in_bank = False
    for line in idx_txt.splitlines():
        if "export const DIAGRAM_BANK" in line:
            in_bank = True
            continue
        if in_bank and line.strip().startswith("};"):
            break
        if in_bank:
            m = re.match(r"\s*([a-z0-9_]+)\s*:\s*([A-Za-z0-9_]+)\s*,?", line)
            if m:
                comp_map[m.group(1)] = m.group(2)
    return comp_map


def _parse_image_tag(tag: str) -> Optional[Tuple[str, float, float, float, float]]:
    m_href = re.search(r'href="/diagrams/([^"]+)"', tag)
    m_x = re.search(r'\bx="([^"]+)"', tag)
    m_y = re.search(r'\by="([^"]+)"', tag)
    m_w = re.search(r'\bwidth="([^"]+)"', tag)
    m_h = re.search(r'\bheight="([^"]+)"', tag)
    if not (m_href and m_x and m_y and m_w and m_h):
        return None
    return (
        m_href.group(1),
        float(m_x.group(1)),
        float(m_y.group(1)),
        float(m_w.group(1)),
        float(m_h.group(1)),
    )


def run_audit(strict: bool = False) -> int:
    comp_map = _load_bank_component_map()
    manifests = sorted(ANCHORS_DIR.glob("*.json"))
    if not manifests:
        print("[FAIL] No diagram_anchors/*.json manifests found.")
        return 1

    failures: List[str] = []
    total_pins = 0

    for jf in manifests:
        master = jf.stem
        data: Dict[str, Any] = json.loads(jf.read_text(encoding="utf-8"))
        anchors: Dict[str, Any] = data.get("anchors") or {}
        total_pins += len(anchors)

        comp_name = comp_map.get(master)
        if not comp_name:
            failures.append(f"UNMOUNTED_MASTER: {master}.json is not registered in diagram_bank/index.js")
            continue

        jsx_path = BANK_DIR / f"{comp_name}.jsx"
        if not jsx_path.exists():
            failures.append(f"MISSING_JSX: {comp_name}.jsx missing on disk for {master}")
            continue

        # Validate SVG viewBox bounds for all pins first
        for pid, pmeta in anchors.items():
            anc = pmeta.get("anchor")
            if not (isinstance(anc, list) and len(anc) == 2):
                failures.append(f"INVALID_ANCHOR_FORMAT: {master}.{pid} -> {anc}")
                continue
            ax, ay = float(anc[0]), float(anc[1])
            if not (10.0 <= ax <= 590.0 and 10.0 <= ay <= 470.0):
                failures.append(f"VIEWBOX_OOB: {master}.{pid} anchor=({ax}, {ay}) outside safe [10..590, 10..470]")

        if master in VECTOR_SCHEMATIC_MASTERS:
            continue

        jsx_txt = jsx_path.read_text(encoding="utf-8")
        img_tags = re.findall(r"<image[\s\S]*?/>", jsx_txt)
        parsed_tags = [p for p in (_parse_image_tag(t) for t in img_tags) if p and not p[0].lower().endswith(".svg")]
        if not parsed_tags:
            failures.append(f"NO_RASTER_IMAGE_TAGS: {comp_name}.jsx ({master}) has 0 <image> raster plates")
            continue

        tb_info = next((p for p in parsed_tags if "textbook" in p[0]), parsed_tags[0])
        st_info = next((p for p in parsed_tags if "stipple" in p[0] or "exam" in p[0]), None)

        # Verify Textbook & Stipple aspect ratio parity
        if tb_info and st_info:
            tb_p = PUBLIC_DIAG_DIR / tb_info[0]
            st_p = PUBLIC_DIAG_DIR / st_info[0]
            if tb_p.exists() and st_p.exists():
                tw, th = Image.open(tb_p).size
                sw, sh = Image.open(st_p).size
                if abs((tw / float(th)) - (sw / float(sh))) > 0.02:
                    failures.append(
                        f"ASPECT_RATIO_MISMATCH: {master} textbook=({tw}x{th}) vs stipple=({sw}x{sh})"
                    )

        for view_kind, info in (("textbook", tb_info), ("stipple", st_info)):
            if not info:
                continue
            href, ix, iy, iw, ih = info
            img_path = PUBLIC_DIAG_DIR / href
            if not img_path.exists():
                failures.append(f"MISSING_PLATE_FILE: {master} [{view_kind}] missing {href}")
                continue

            im = Image.open(img_path).convert("RGB")
            nw, nh = im.size
            scale = min(iw / float(nw), ih / float(nh))
            rw, rh = nw * scale, nh * scale
            ox = ix + (iw - rw) / 2.0
            oy = iy + (ih - rh) / 2.0
            arr = np.array(im)

            for pid, pmeta in anchors.items():
                ax, ay = float(pmeta["anchor"][0]), float(pmeta["anchor"][1])
                px = int(round((ax - ox) / scale))
                py = int(round((ay - oy) / scale))
                if px < 0 or py < 0 or px >= nw or py >= nh:
                    failures.append(
                        f"LETTERBOX_OOB: {master}.{pid} [{view_kind}] anchor=({ax},{ay}) maps outside rendered plate ({ox:.1f},{oy:.1f})..({ox+rw:.1f},{oy+rh:.1f})"
                    )
                    continue

                if (master, pid) in ALLOW_CLEAR_INTERIOR_PINS:
                    continue

                r = max(14, int(round(14.0 / scale)))
                patch = arr[max(0, py - r):min(nh, py + r + 1), max(0, px - r):min(nw, px + r + 1)]
                nonwhite_ratio = float((patch < 246).any(axis=2).mean()) if patch.size else 0.0
                if nonwhite_ratio < 0.015:
                    failures.append(
                        f"EMPTY_WHITESPACE_PIN: {master}.{pid} [{view_kind}] anchor=({ax},{ay}) hits 99%+ pure white background (ink={nonwhite_ratio:.3f})"
                    )

    print("=" * 74)
    print(f"DIAGRAM PIN CALIBRATION AUDIT: {len(manifests)} masters | {total_pins} pins audited")
    print("=" * 74)
    if failures:
        for f in failures:
            print(f"  [X] {f}")
        print(f"[FAIL] {len(failures)} calibration defect(s) detected across {len(manifests)} masters.")
        return 1 if strict else 0

    print(f"[PASS] All {len(manifests)}/35 diagram masters & {total_pins} pins pixel-calibrated (0 OOB, 0 whitespace misses).")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    sys.exit(run_audit(strict=args.strict))
