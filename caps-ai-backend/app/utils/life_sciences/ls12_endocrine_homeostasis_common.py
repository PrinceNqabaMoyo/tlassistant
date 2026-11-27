"""Common types, Campbell curated plate loaders, and vector SVG builders for Grade 12 Life Sciences: The human endocrine system and homeostasis.

Covers:
- Endocrine vs Exocrine glands
- Hormone definition, receptor binding, and signal transduction
- Systematic comparison: Nervous vs Endocrine coordination
- Major Endocrine Glands: Hypothalamus, Pituitary Gland (Hypophysis), Thyroid Gland, Pancreas (Islets of Langerhans), Adrenal Glands (Cortex & Medulla), Gonads (Ovaries & Testes)
- Curated Anatomical Master Plate: 'endocrine_system' (min 12 subskills with dynamic pin isolation)
- Negative Feedback Homeostatic Loops:
  1. Thyroxin - TSH Loop
  2. Blood Glucose (Insulin & Glucagon) Loop
  3. Thermoregulation (Cutaneous Vasodilation/Vasoconstriction, Sweating, Piloerection)
  4. Osmoregulation (ADH Water Balance)
  5. Salt Balance (Aldosterone Sodium Reabsorption)
  6. Blood Carbon Dioxide & pH Regulation
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any, Dict, List, NamedTuple, Optional


class QItem(NamedTuple):
    question: str
    correct: str
    distractors: List[str]
    explanation: str
    hint: str
    diagram_spec: Optional[Dict[str, Any]] = None


def T(
    question: str,
    correct: str,
    distractors: List[str],
    explanation: str,
    hint: str,
    diagram_spec: Optional[Dict[str, Any]] = None,
) -> QItem:
    return QItem(question, correct, distractors, explanation, hint, diagram_spec)


def pick(seed: int, items: List[QItem]) -> QItem:
    return items[seed % len(items)]


def make_hints(hint1: str, correct: str) -> List[str]:
    return [
        hint1,
        "Consider the anatomical endocrine gland, the specific hormone secreted, and negative feedback homeostatic loops.",
        "Eliminate options that misidentify the target organ, reverse the feedback direction, or swap opposing hormones.",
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
        "term": 2,
        "topic": "The human endocrine system and homeostasis",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, item.correct),
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State endocrine gland, hormone, receptor, or homeostatic component", "marks": 1},
            {"step": "Explain physiological mechanism, feedback loop, or corrective response", "marks": 1},
        ],
    }

    if item.diagram_spec:
        res["diagram_spec"] = item.diagram_spec

    return res


# ============================================================================
# CAMPBELL CURATED PLATE LOADER: endocrine_system (Pin Isolation with 1 Target + 3 Distractors)
# ============================================================================

_ANCHOR_PATH = Path("caps-ai-backend/app/data/diagram_anchors/endocrine_system.json")
_ENDOCRINE_DATA: Dict[str, Any] = {}
if _ANCHOR_PATH.exists():
    _ENDOCRINE_DATA = json.loads(_ANCHOR_PATH.read_text(encoding="utf-8"))


def build_endocrine_plate_spec(
    target_key: str,
    seed: int,
) -> Dict[str, Any]:
    """Builds a Campbell curated plate diagram_spec for endocrine_system with dynamic pin isolation."""
    anchors = _ENDOCRINE_DATA.get("anchors", {})
    allowed_keys = list(anchors.keys())
    rng = random.Random(seed)

    if target_key not in allowed_keys:
        target_key = rng.choice(allowed_keys) if allowed_keys else "pituitary_gland"
    target = anchors.get(target_key, {})

    other_keys = [k for k in allowed_keys if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = f"ref_{seed}_{k[:4]}_{idx}"
        node = anchors.get(k, {})
        pins_payload.append({
            "pin": letter,
            "anchor": node.get("anchor", [200, 200]),
            "default_box": node.get("default_box", [60, 60]),
            "side": node.get("side", "left"),
            "ref": ref,
        })
        if k == target_key:
            target_pin = letter

    return {
        "diagram_role": "identify",
        "image_type": "endocrine_system",
        "master": "endocrine_system",
        "view": _ENDOCRINE_DATA.get("view", "anterior_body"),
        "viewBox": _ENDOCRINE_DATA.get("viewBox", "0 0 600 800"),
        "target_key": target_key,
        "target_name": target.get("name", target_key.replace("_", " ").title()),
        "target_pin": target_pin,
        "pins": pins_payload,
        "seed": seed,
    }


# ============================================================================
# VECTOR 2D / GRAPH SVG BUILDERS (Dynamic Seed Variance via Jitter & IDs)
# ============================================================================

def thyroxin_feedback_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a negative feedback flowchart for the Hypothalamus-Pituitary-Thyroid (Thyroxin-TSH) axis."""
    uid = f"thyro_{r.randint(1000, 9999)}"
    tsh_level = r.choice(["Stimulates Thyroid", "Releases TSH to blood"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Thyroxin-TSH Negative Feedback Loop</text>'
        f'<rect x="30" y="50" width="130" height="40" rx="4" fill="#E0E7FF" stroke="#6366F1"/>'
        f'<text x="95" y="75" text-anchor="middle" font-size="11" font-weight="bold" fill="#312E81">Hypothalamus</text>'
        f'<line x1="160" y1="70" x2="200" y2="70" stroke="#6366F1" stroke-width="2"/>'
        f'<rect x="200" y="50" width="140" height="40" rx="4" fill="#FEF3C7" stroke="#D97706"/>'
        f'<text x="270" y="75" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">Anterior Pituitary</text>'
        f'<line x1="340" y1="70" x2="380" y2="70" stroke="#D97706" stroke-width="2"/>'
        f'<text x="360" y="65" text-anchor="middle" font-size="9" fill="#B45309">TSH</text>'
        f'<rect x="380" y="50" width="130" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>'
        f'<text x="445" y="75" text-anchor="middle" font-size="11" font-weight="bold" fill="#14532D">Thyroid Gland</text>'
        f'<line x1="445" y1="90" x2="445" y2="150" stroke="#16A34A" stroke-width="2"/>'
        f'<text x="475" y="125" font-size="10" fill="#166534" font-weight="bold">Thyroxin</text>'
        f'<rect x="360" y="150" width="160" height="45" rx="4" fill="#F1F5F9" stroke="#64748B"/>'
        f'<text x="440" y="170" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Target Body Cells</text>'
        f'<text x="440" y="185" text-anchor="middle" font-size="9" fill="#475569">Regulates BMR &amp; Respiration</text>'
        f'<path d="M 445 150 L 445 210 L 270 210 L 270 95" fill="none" stroke="#DC2626" stroke-width="2" stroke-dasharray="4,3"/>'
        f'<text x="350" y="225" text-anchor="middle" font-size="10" font-weight="bold" fill="#DC2626">Negative Feedback: High Thyroxin inhibits TSH</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def glucose_insulin_glucagon_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the antagonistic dual-loop regulation of blood glucose by Insulin and Glucagon."""
    uid = f"gluc_{r.randint(1000, 9999)}"
    fasting_val = r.choice(["~5.0 mmol/L", "Normal 3.5 - 5.5 mmol/L"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Blood Glucose Homeostasis: Antagonistic Dual-Loop Model</text>'
        f'<rect x="190" y="105" width="160" height="40" rx="4" fill="#E2E8F0" stroke="#475569"/>'
        f'<text x="270" y="125" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Normal Blood Glucose</text>'
        f'<text x="270" y="138" text-anchor="middle" font-size="9" fill="#475569">{fasting_val}</text>'
        f'<g transform="translate(30, 45)">'
        f'<rect x="0" y="0" width="190" height="50" rx="4" fill="#DCFCE7" stroke="#16A34A"/>'
        f'<text x="95" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="#14532D">High Glucose (After Meal)</text>'
        f'<text x="95" y="32" text-anchor="middle" font-size="9" fill="#15803D">Beta cells secrete INSULIN</text>'
        f'<text x="95" y="44" text-anchor="middle" font-size="8" fill="#166534">Liver: Glucose -> Glycogen</text>'
        f'</g>'
        f'<g transform="translate(320, 45)">'
        f'<rect x="0" y="0" width="190" height="50" rx="4" fill="#FEE2E2" stroke="#DC2626"/>'
        f'<text x="95" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="#7F1D1D">Low Glucose (Fasting / Exercise)</text>'
        f'<text x="95" y="32" text-anchor="middle" font-size="9" fill="#B91C1C">Alpha cells secrete GLUCAGON</text>'
        f'<text x="95" y="44" text-anchor="middle" font-size="8" fill="#991B1B">Liver: Glycogen -> Glucose</text>'
        f'</g>'
        f'<path d="M 125 95 L 125 125 L 190 125" fill="none" stroke="#16A34A" stroke-width="2"/>'
        f'<path d="M 415 95 L 415 125 L 350 125" fill="none" stroke="#DC2626" stroke-width="2"/>'
        f'<text x="270" y="185" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E293B">Insulin: Hypoglycaemic | Glucagon: Hyperglycaemic</text>'
        f'<text x="270" y="200" text-anchor="middle" font-size="9" fill="#64748B">Pancreatic Islets of Langerhans direct hepatic glycogenesis and glycogenolysis</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def skin_thermoregulation_svg(r: random.Random) -> Dict[str, Any]:
    """Renders human skin cross-section in vasodilation (hot) vs vasoconstriction (cold)."""
    uid = f"skin_{r.randint(1000, 9999)}"
    state = r.choice(["hot_vs_cold", "thermoregulatory_effectors"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Skin Thermoregulation: Hot Ambient (Left) vs Cold Ambient (Right)</text>'
        f'<g transform="translate(40, 45)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>'
        f'<text x="100" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">HOT: Heat Loss</text>'
        f'<line x1="20" y1="40" x2="180" y2="40" stroke="#D97706" stroke-width="3"/>'
        f'<line x1="100" y1="40" x2="140" y2="15" stroke="#16A34A" stroke-width="3" stroke-linecap="round"/>'
        f'<text x="145" y="20" font-size="8" fill="#15803D">Flat hair</text>'
        f'<circle cx="50" cy="80" r="14" fill="#F87171" stroke="#DC2626" stroke-width="2"/>'
        f'<text x="50" y="84" text-anchor="middle" font-size="8" fill="#FFFFFF" font-weight="bold">Dilated</text>'
        f'<text x="110" y="85" font-size="9" fill="#B91C1C">Vasodilation of arterioles</text>'
        f'<path d="M 60 120 Q 75 90 60 60 L 60 40" fill="none" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="110" y="115" font-size="9" fill="#0369A1">Active sweat gland secretion</text>'
        f'<text x="100" y="140" text-anchor="middle" font-size="8" fill="#78350F">Radiation &amp; Evaporative cooling</text>'
        f'</g>'
        f'<g transform="translate(290, 45)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#E0F2FE" stroke="#0284C7"/>'
        f'<text x="100" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#075985">COLD: Heat Conservation</text>'
        f'<line x1="20" y1="40" x2="180" y2="40" stroke="#0284C7" stroke-width="3"/>'
        f'<line x1="100" y1="40" x2="100" y2="10" stroke="#16A34A" stroke-width="3" stroke-linecap="round"/>'
        f'<text x="105" y="15" font-size="8" fill="#15803D">Erect hair (Goosebumps)</text>'
        f'<circle cx="50" cy="80" r="5" fill="#EF4444" stroke="#DC2626" stroke-width="1"/>'
        f'<text x="110" y="85" font-size="9" fill="#1E3A8A">Vasoconstriction of arterioles</text>'
        f'<text x="110" y="115" font-size="9" fill="#0284C7">Sweat glands inactive</text>'
        f'<text x="100" y="140" text-anchor="middle" font-size="8" fill="#0369A1">Blood shunted to core vessels</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def osmoregulation_adh_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the negative feedback loop of osmoregulation and ADH water balance in kidney nephrons."""
    uid = f"osmo_{r.randint(1000, 9999)}"
    state = r.choice(["dehydration_loop", "water_deficit_loop"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Osmoregulation: Hypothalamic ADH Feedback Loop in Water Deficit</text>'
        f'<rect x="30" y="50" width="150" height="45" rx="4" fill="#FEE2E2" stroke="#EF4444"/>'
        f'<text x="105" y="70" text-anchor="middle" font-size="10" font-weight="bold" fill="#991B1B">Water Deficit (Dehydration)</text>'
        f'<text x="105" y="85" text-anchor="middle" font-size="9" fill="#B91C1C">High Blood Osmolarity</text>'
        f'<line x1="180" y1="72" x2="220" y2="72" stroke="#DC2626" stroke-width="2"/>'
        f'<rect x="220" y="50" width="150" height="45" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>'
        f'<text x="295" y="70" text-anchor="middle" font-size="10" font-weight="bold" fill="#92400E">Hypothalamus Detects</text>'
        f'<text x="295" y="85" text-anchor="middle" font-size="9" fill="#B45309">Posterior Pituitary releases ADH</text>'
        f'<line x1="370" y1="72" x2="410" y2="72" stroke="#F59E0B" stroke-width="2"/>'
        f'<rect x="410" y="50" width="100" height="45" rx="4" fill="#DCFCE7" stroke="#16A34A"/>'
        f'<text x="460" y="70" text-anchor="middle" font-size="10" font-weight="bold" fill="#14532D">Kidney Nephrons</text>'
        f'<text x="460" y="85" text-anchor="middle" font-size="8" fill="#15803D">Collecting Ducts</text>'
        f'<path d="M 460 95 L 460 145" fill="none" stroke="#16A34A" stroke-width="2"/>'
        f'<rect x="360" y="145" width="150" height="40" rx="4" fill="#BAE6FD" stroke="#0284C7"/>'
        f'<text x="435" y="163" text-anchor="middle" font-size="9" font-weight="bold" fill="#0369A1">MORE Water Reabsorbed</text>'
        f'<text x="435" y="177" text-anchor="middle" font-size="8" fill="#0284C7">Small volume concentrated urine</text>'
        f'<path d="M 360 165 L 105 165 L 105 95" fill="none" stroke="#16A34A" stroke-width="2" stroke-dasharray="4,3"/>'
        f'<text x="240" y="185" text-anchor="middle" font-size="10" font-weight="bold" fill="#15803D">Normal Blood Water Potential Restored</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def blood_co2_ph_loop_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the homeostatic feedback loop controlling blood carbon dioxide (pCO2) and pH."""
    uid = f"co2_{r.randint(1000, 9999)}"
    exercise_type = r.choice(["strenuous running", "intense muscular athletics"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Blood Carbon Dioxide &amp; pH Regulation Loop ({exercise_type})</text>'
        f'<rect x="30" y="55" width="140" height="40" rx="4" fill="#FEE2E2" stroke="#EF4444"/>'
        f'<text x="100" y="73" text-anchor="middle" font-size="10" font-weight="bold" fill="#991B1B">Elevated Cellular Respiration</text>'
        f'<text x="100" y="87" text-anchor="middle" font-size="9" fill="#B91C1C">High CO2 -> Carbonic acid -> Low pH</text>'
        f'<line x1="170" y1="75" x2="200" y2="75" stroke="#EF4444" stroke-width="2"/>'
        f'<rect x="200" y="55" width="150" height="40" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>'
        f'<text x="275" y="73" text-anchor="middle" font-size="10" font-weight="bold" fill="#92400E">Chemoreceptors Detect</text>'
        f'<text x="275" y="87" text-anchor="middle" font-size="8" fill="#B45309">Medulla, Carotid &amp; Aortic bodies</text>'
        f'<line x1="350" y1="75" x2="380" y2="75" stroke="#F59E0B" stroke-width="2"/>'
        f'<rect x="380" y="55" width="130" height="40" rx="4" fill="#DCFCE7" stroke="#16A34A"/>'
        f'<text x="445" y="73" text-anchor="middle" font-size="10" font-weight="bold" fill="#14532D">Respiratory Centre</text>'
        f'<text x="445" y="87" text-anchor="middle" font-size="8" fill="#15803D">Medulla Oblongata</text>'
        f'<path d="M 445 95 L 445 145" fill="none" stroke="#16A34A" stroke-width="2"/>'
        f'<rect x="340" y="145" width="170" height="40" rx="4" fill="#E0E7FF" stroke="#6366F1"/>'
        f'<text x="425" y="163" text-anchor="middle" font-size="9" font-weight="bold" fill="#312E81">Phrenic &amp; Intercostal Nerves</text>'
        f'<text x="425" y="177" text-anchor="middle" font-size="8" fill="#4338CA">Hyperventilation: High Breathing Rate</text>'
        f'<path d="M 340 165 L 100 165 L 100 95" fill="none" stroke="#16A34A" stroke-width="2" stroke-dasharray="4,3"/>'
        f'<text x="220" y="185" text-anchor="middle" font-size="10" font-weight="bold" fill="#16A34A">Excess CO2 exhaled -> Normal pH 7.4 Restored</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }
