"""Common types, helpers, and vector SVG builders for Grade 12 Life Sciences: Evolution by natural selection.

Covers:
- Scientific concepts of evolution: microevolution vs macroevolution, hypothesis vs theory vs law
- Sources of variation: meiosis (crossing over, random assortment), mutations, random fertilization
- Theories of evolution: Jean-Baptiste Lamarck (Use & Disuse, Inheritance of Acquired Traits) vs Charles Darwin (Natural Selection)
- Evidence for evolution: Fossil record (Archaeopteryx, Tiktaalik), Comparative Anatomy (Homologous vs Analogous structures, Pentadactyl limb), Vestigial structures, Biogeography, Molecular evidence
- Contemporary examples: Peppered moth (industrial melanism), Antibiotic resistance (MRSA, MDR-TB), Pesticide resistance (DDT), Galapagos finch beak morphometrics
- Punctuated Equilibrium (Eldredge & Gould) vs Phyletic Gradualism
- Speciation: Allopatric speciation mechanism, Reproductive isolation mechanisms (Pre-zygotic vs Post-zygotic)
- Artificial selection (selective breeding in animals and crops) vs Natural selection
"""

from __future__ import annotations

import random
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
        "Consider evolutionary mechanisms, selective pressures, comparative anatomy, and reproductive isolation.",
        "Eliminate options that confuse Lamarckian acquired traits with Darwinian differential survival or misidentify isolation barriers.",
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
        "term": 3,
        "topic": "Evolution by natural selection",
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
            {"step": "State evolutionary principle, mechanism, or anatomical structure", "marks": 1},
            {"step": "Explain selective advantage, speciation stage, or genetic basis", "marks": 1},
        ],
    }

    if item.diagram_spec:
        res["diagram_spec"] = item.diagram_spec

    return res


# ============================================================================
# VECTOR 2D / GRAPH SVG BUILDERS (Dynamic Seed Variance via Jitter & IDs)
# ============================================================================

def pentadactyl_limb_homology_svg(r: random.Random) -> Dict[str, Any]:
    """Renders comparative homologous bone plans of the vertebrate pentadactyl limb across human, bat, whale, and cat."""
    uid = f"penta_{r.randint(1000, 9999)}"
    color_humerus = r.choice(["#EF4444", "#DC2626", "#B91C1C"])
    color_radius = r.choice(["#3B82F6", "#2563EB", "#1D4ED8"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Homologous Pentadactyl Limb Plans (Divergent Evolution from Common Ancestor)</text>'
        f'<g transform="translate(30, 45)">'
        f'<text x="50" y="15" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Human Arm</text>'
        f'<rect x="42" y="25" width="16" height="40" rx="2" fill="{color_humerus}"/>'
        f'<rect x="36" y="70" width="10" height="35" rx="2" fill="{color_radius}"/>'
        f'<rect x="52" y="70" width="10" height="35" rx="2" fill="#EAB308"/>'
        f'<rect x="38" y="110" width="24" height="12" rx="2" fill="#10B981"/>'
        f'<line x1="38" y1="125" x2="32" y2="155" stroke="#8B5CF6" stroke-width="3"/>'
        f'<line x1="44" y1="125" x2="42" y2="160" stroke="#8B5CF6" stroke-width="3"/>'
        f'<line x1="50" y1="125" x2="50" y2="162" stroke="#8B5CF6" stroke-width="3"/>'
        f'<line x1="56" y1="125" x2="58" y2="158" stroke="#8B5CF6" stroke-width="3"/>'
        f'<line x1="62" y1="125" x2="66" y2="150" stroke="#8B5CF6" stroke-width="3"/>'
        f'<text x="50" y="175" text-anchor="middle" font-size="8" fill="#475569">Manipulation</text>'
        f'</g>'
        f'<g transform="translate(155, 45)">'
        f'<text x="50" y="15" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Bat Wing</text>'
        f'<rect x="42" y="25" width="14" height="25" rx="2" fill="{color_humerus}"/>'
        f'<rect x="40" y="55" width="8" height="40" rx="2" fill="{color_radius}"/>'
        f'<rect x="50" y="55" width="6" height="30" rx="2" fill="#EAB308"/>'
        f'<rect x="40" y="100" width="18" height="8" rx="2" fill="#10B981"/>'
        f'<line x1="40" y1="110" x2="10" y2="160" stroke="#8B5CF6" stroke-width="2"/>'
        f'<line x1="44" y1="110" x2="30" y2="165" stroke="#8B5CF6" stroke-width="2"/>'
        f'<line x1="50" y1="110" x2="60" y2="165" stroke="#8B5CF6" stroke-width="2"/>'
        f'<line x1="56" y1="110" x2="90" y2="160" stroke="#8B5CF6" stroke-width="2"/>'
        f'<text x="50" y="175" text-anchor="middle" font-size="8" fill="#475569">Powered Flight</text>'
        f'</g>'
        f'<g transform="translate(280, 45)">'
        f'<text x="50" y="15" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Whale Flipper</text>'
        f'<rect x="38" y="25" width="24" height="25" rx="3" fill="{color_humerus}"/>'
        f'<rect x="34" y="55" width="14" height="28" rx="2" fill="{color_radius}"/>'
        f'<rect x="52" y="55" width="14" height="28" rx="2" fill="#EAB308"/>'
        f'<rect x="36" y="88" width="28" height="15" rx="2" fill="#10B981"/>'
        f'<line x1="36" y1="108" x2="30" y2="155" stroke="#8B5CF6" stroke-width="4"/>'
        f'<line x1="42" y1="108" x2="40" y2="160" stroke="#8B5CF6" stroke-width="4"/>'
        f'<line x1="50" y1="108" x2="50" y2="160" stroke="#8B5CF6" stroke-width="4"/>'
        f'<line x1="58" y1="108" x2="60" y2="155" stroke="#8B5CF6" stroke-width="4"/>'
        f'<text x="50" y="175" text-anchor="middle" font-size="8" fill="#475569">Steering / Swimming</text>'
        f'</g>'
        f'<g transform="translate(405, 45)">'
        f'<text x="50" y="15" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Cat Leg</text>'
        f'<rect x="42" y="25" width="16" height="38" rx="2" fill="{color_humerus}"/>'
        f'<rect x="38" y="68" width="10" height="38" rx="2" fill="{color_radius}"/>'
        f'<rect x="52" y="68" width="10" height="38" rx="2" fill="#EAB308"/>'
        f'<rect x="40" y="110" width="20" height="12" rx="2" fill="#10B981"/>'
        f'<line x1="42" y1="125" x2="38" y2="155" stroke="#8B5CF6" stroke-width="3"/>'
        f'<line x1="48" y1="125" x2="48" y2="158" stroke="#8B5CF6" stroke-width="3"/>'
        f'<line x1="54" y1="125" x2="58" y2="155" stroke="#8B5CF6" stroke-width="3"/>'
        f'<text x="50" y="175" text-anchor="middle" font-size="8" fill="#475569">Running / Prowling</text>'
        f'</g>'
        f'<g transform="translate(100, 210)">'
        f'<circle cx="0" cy="0" r="5" fill="{color_humerus}"/>'
        f'<text x="8" y="3" font-size="8" fill="#334155">Humerus</text>'
        f'<circle cx="70" cy="0" r="5" fill="{color_radius}"/>'
        f'<text x="78" y="3" font-size="8" fill="#334155">Radius</text>'
        f'<circle cx="130" cy="0" r="5" fill="#EAB308"/>'
        f'<text x="138" y="3" font-size="8" fill="#334155">Ulna</text>'
        f'<circle cx="180" cy="0" r="5" fill="#10B981"/>'
        f'<text x="188" y="3" font-size="8" fill="#334155">Carpals</text>'
        f'<circle cx="245" cy="0" r="5" fill="#8B5CF6"/>'
        f'<text x="253" y="3" font-size="8" fill="#334155">Metacarpals &amp; Phalanges</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def allopatric_speciation_flowchart_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a 4-step flowchart showing allopatric speciation via geographic isolation."""
    uid = f"allo_{r.randint(1000, 9999)}"
    barrier = r.choice(["Mountain range / River", "Continental drift / Ocean", "Geographic barrier"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Stages of Allopatric (Geographic) Speciation</text>'
        f'<g transform="translate(25, 48)">'
        f'<rect x="0" y="0" width="105" height="135" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>'
        f'<text x="52" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#0F172A">1. Population</text>'
        f'<circle cx="35" cy="50" r="12" fill="#3B82F6"/>'
        f'<circle cx="70" cy="50" r="12" fill="#3B82F6"/>'
        f'<circle cx="52" cy="75" r="12" fill="#3B82F6"/>'
        f'<text x="52" y="105" text-anchor="middle" font-size="8" fill="#475569">Single interbreeding</text>'
        f'<text x="52" y="117" text-anchor="middle" font-size="8" fill="#475569">ancestral species</text>'
        f'</g>'
        f'<g transform="translate(150, 48)">'
        f'<rect x="0" y="0" width="105" height="135" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>'
        f'<text x="52" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#92400E">2. Barrier</text>'
        f'<rect x="47" y="30" width="10" height="60" fill="#78350F" rx="2"/>'
        f'<circle cx="25" cy="60" r="10" fill="#3B82F6"/>'
        f'<circle cx="80" cy="60" r="10" fill="#3B82F6"/>'
        f'<text x="52" y="105" text-anchor="middle" font-size="8" fill="#92400E">{barrier}</text>'
        f'<text x="52" y="117" text-anchor="middle" font-size="8" fill="#B45309">Gene flow ceases</text>'
        f'</g>'
        f'<g transform="translate(275, 48)">'
        f'<rect x="0" y="0" width="115" height="135" rx="4" fill="#E0F2FE" stroke="#0284C7"/>'
        f'<text x="57" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#075985">3. Divergence</text>'
        f'<rect x="52" y="30" width="10" height="60" fill="#78350F" rx="2"/>'
        f'<circle cx="25" cy="60" r="10" fill="#2563EB"/>'
        f'<circle cx="85" cy="60" r="10" fill="#DC2626"/>'
        f'<text x="57" y="105" text-anchor="middle" font-size="8" fill="#0369A1">Different selective</text>'
        f'<text x="57" y="117" text-anchor="middle" font-size="8" fill="#0369A1">pressures &amp; mutations</text>'
        f'</g>'
        f'<g transform="translate(410, 48)">'
        f'<rect x="0" y="0" width="105" height="135" rx="4" fill="#DCFCE7" stroke="#16A34A"/>'
        f'<text x="52" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">4. New Species</text>'
        f'<circle cx="35" cy="60" r="12" fill="#2563EB"/>'
        f'<circle cx="70" cy="60" r="12" fill="#DC2626"/>'
        f'<text x="52" y="90" text-anchor="middle" font-size="8" font-weight="bold" fill="#15803D">Species A &amp; B</text>'
        f'<text x="52" y="105" text-anchor="middle" font-size="8" fill="#166534">Reproductive</text>'
        f'<text x="52" y="117" text-anchor="middle" font-size="8" fill="#166534">isolation complete</text>'
        f'</g>'
        f'<text x="270" y="215" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">'
        f'Geographic Barrier -> No Gene Flow -> Independent Selection -> Reproductive Incompatibility</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def peppered_moth_frequency_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the classic industrial melanism selection dynamic in the Peppered Moth (Biston betularia)."""
    uid = f"moth_{r.randint(1000, 9999)}"
    tree_type = r.choice(["Unpolluted vs Polluted Bark", "Rural Woods vs Industrial Soot"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Natural Selection in Peppered Moths (*Biston betularia*) ({tree_type})</text>'
        f'<g transform="translate(40, 45)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#E2E8F0" stroke="#94A3B8"/>'
        f'<text x="100" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#334155">Unpolluted Forest (Lichen Bark)</text>'
        f'<ellipse cx="50" cy="70" rx="20" ry="12" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="2"/>'
        f'<text x="50" y="98" text-anchor="middle" font-size="8" fill="#15803D" font-weight="bold">Light morph: Camouflaged</text>'
        f'<ellipse cx="150" cy="70" rx="20" ry="12" fill="#0F172A"/>'
        f'<text x="150" y="98" text-anchor="middle" font-size="8" fill="#DC2626" font-weight="bold">Dark morph: High Predation</text>'
        f'<text x="100" y="130" text-anchor="middle" font-size="9" fill="#15803D">Light allele frequency high (~95%)</text>'
        f'</g>'
        f'<g transform="translate(290, 45)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#334155" stroke="#0F172A"/>'
        f'<text x="100" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#F8FAFC">Industrial Forest (Soot-Covered)</text>'
        f'<ellipse cx="50" cy="70" rx="20" ry="12" fill="#F8FAFC" stroke="#FFFFFF" stroke-width="2"/>'
        f'<text x="50" y="98" text-anchor="middle" font-size="8" fill="#F87171" font-weight="bold">Light morph: High Predation</text>'
        f'<ellipse cx="150" cy="70" rx="20" ry="12" fill="#0F172A" stroke="#475569" stroke-width="1"/>'
        f'<text x="150" y="98" text-anchor="middle" font-size="8" fill="#86EFAC" font-weight="bold">Dark morph: Camouflaged</text>'
        f'<text x="100" y="130" text-anchor="middle" font-size="9" fill="#F8FAFC">Dark melanic allele frequency high</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def gradualism_vs_punctuated_equilibrium_svg(r: random.Random) -> Dict[str, Any]:
    """Renders comparative phylogenetic tree models: Phyletic Gradualism vs Punctuated Equilibrium."""
    uid = f"tree_{r.randint(1000, 9999)}"
    tree_label = r.choice(["Macroevolutionary Speciation Patterns", "Tempo and Mode of Evolution"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'{tree_label}</text>'
        f'<g transform="translate(40, 45)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#F8FAFC" stroke="#94A3B8"/>'
        f'<text x="100" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Phyletic Gradualism</text>'
        f'<path d="M 100 135 L 100 100 L 40 40" fill="none" stroke="#2563EB" stroke-width="3"/>'
        f'<path d="M 100 100 L 160 40" fill="none" stroke="#2563EB" stroke-width="3"/>'
        f'<path d="M 70 70 L 100 40" fill="none" stroke="#2563EB" stroke-width="3"/>'
        f'<text x="100" y="130" text-anchor="middle" font-size="9" fill="#475569">Smooth, continuous transitions</text>'
        f'<text x="100" y="142" text-anchor="middle" font-size="8" fill="#64748B">Darwinian slow divergence</text>'
        f'</g>'
        f'<g transform="translate(290, 45)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#F8FAFC" stroke="#94A3B8"/>'
        f'<text x="100" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Punctuated Equilibrium</text>'
        f'<path d="M 70 135 L 70 40" fill="none" stroke="#DC2626" stroke-width="3"/>'
        f'<path d="M 70 90 L 150 90 L 150 40" fill="none" stroke="#DC2626" stroke-width="3"/>'
        f'<text x="100" y="130" text-anchor="middle" font-size="9" fill="#991B1B">Long stasis + rapid bursts</text>'
        f'<text x="100" y="142" text-anchor="middle" font-size="8" fill="#64748B">Eldredge &amp; Gould (1972)</text>'
        f'</g>'
        f'<text x="270" y="215" text-anchor="middle" font-size="9" fill="#64748B">Vertical axis: Time | Horizontal axis: Morphological Change</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def antibiotic_resistance_selection_svg(r: random.Random) -> Dict[str, Any]:
    """Renders bacterial population dynamics under antibiotic selective pressure."""
    uid = f"anti_{r.randint(1000, 9999)}"
    pathogen = r.choice(["Staphylococcus aureus (MRSA)", "Mycobacterium tuberculosis (MDR-TB)"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Natural Selection: Antibiotic Resistance Dynamics ({pathogen})</text>'
        f'<g transform="translate(35, 45)">'
        f'<circle cx="65" cy="65" r="50" fill="#F1F5F9" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="65" y="130" text-anchor="middle" font-size="9" font-weight="bold" fill="#0F172A">1. Pre-Treatment</text>'
        f'<circle cx="45" cy="50" r="5" fill="#3B82F6"/>'
        f'<circle cx="60" cy="70" r="5" fill="#3B82F6"/>'
        f'<circle cx="75" cy="45" r="5" fill="#3B82F6"/>'
        f'<circle cx="85" cy="65" r="5" fill="#3B82F6"/>'
        f'<circle cx="55" cy="85" r="5" fill="#DC2626"/>'
        f'<text x="65" y="142" text-anchor="middle" font-size="8" fill="#DC2626">Rare mutant (Red)</text>'
        f'</g>'
        f'<g transform="translate(205, 45)">'
        f'<circle cx="65" cy="65" r="50" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="65" y="130" text-anchor="middle" font-size="9" font-weight="bold" fill="#92400E">2. Antibiotic Applied</text>'
        f'<circle cx="45" cy="50" r="3" fill="#94A3B8" stroke-dasharray="2,2"/>'
        f'<circle cx="60" cy="70" r="3" fill="#94A3B8" stroke-dasharray="2,2"/>'
        f'<circle cx="75" cy="45" r="3" fill="#94A3B8" stroke-dasharray="2,2"/>'
        f'<circle cx="55" cy="85" r="6" fill="#DC2626"/>'
        f'<text x="65" y="142" text-anchor="middle" font-size="8" fill="#B45309">Sensitive die; mutant survives</text>'
        f'</g>'
        f'<g transform="translate(375, 45)">'
        f'<circle cx="65" cy="65" r="50" fill="#FEE2E2" stroke="#DC2626" stroke-width="2"/>'
        f'<text x="65" y="130" text-anchor="middle" font-size="9" font-weight="bold" fill="#7F1D1D">3. Resistant Culture</text>'
        f'<circle cx="45" cy="50" r="5" fill="#DC2626"/>'
        f'<circle cx="60" cy="70" r="5" fill="#DC2626"/>'
        f'<circle cx="75" cy="45" r="5" fill="#DC2626"/>'
        f'<circle cx="85" cy="65" r="5" fill="#DC2626"/>'
        f'<circle cx="55" cy="85" r="5" fill="#DC2626"/>'
        f'<text x="65" y="142" text-anchor="middle" font-size="8" fill="#DC2626">100% Resistant strain</text>'
        f'</g>'
        f'<text x="270" y="215" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">'
        f'Antibiotic does NOT cause the mutation; it selects for pre-existing resistant alleles</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def reproductive_isolation_mechanisms_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a schematic classifying pre-zygotic and post-zygotic reproductive barriers."""
    uid = f"repro_{r.randint(1000, 9999)}"
    highlight_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Mechanisms of Reproductive Isolation</text>'
        f'<g transform="translate(25, 48)">'
        f'<rect x="0" y="0" width="235" height="150" rx="5" fill="#EFF6FF" stroke="{highlight_color}" stroke-width="2"/>'
        f'<text x="117" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E40AF">Pre-Zygotic Barriers</text>'
        f'<text x="117" y="34" text-anchor="middle" font-size="8" fill="#3B82F6">(Prevent Mating or Fertilisation)</text>'
        f'<text x="15" y="55" font-size="9" fill="#1E3A8A">• Temporal / Seasonal (different breeding times)</text>'
        f'<text x="15" y="75" font-size="9" fill="#1E3A8A">• Behavioural (courtship rituals, displays, calls)</text>'
        f'<text x="15" y="95" font-size="9" fill="#1E3A8A">• Ecological / Habitat (niche separation)</text>'
        f'<text x="15" y="115" font-size="9" fill="#1E3A8A">• Mechanical (structural genital incompatibility)</text>'
        f'<text x="15" y="135" font-size="9" fill="#1E3A8A">• Gametic (gametes fail to fuse/recognize)</text>'
        f'</g>'
        f'<g transform="translate(280, 48)">'
        f'<rect x="0" y="0" width="235" height="150" rx="5" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="117" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#991B1B">Post-Zygotic Barriers</text>'
        f'<text x="117" y="34" text-anchor="middle" font-size="8" fill="#DC2626">(Reduce Hybrid Viability or Fertility)</text>'
        f'<text x="15" y="60" font-size="9" fill="#7F1D1D">• Hybrid Inviability (embryo aborts early)</text>'
        f'<text x="15" y="85" font-size="9" fill="#7F1D1D">• Hybrid Sterility (viable adult but infertile)</text>'
        f'<text x="25" y="100" font-size="8" fill="#B91C1C">e.g., Horse (2n=64) × Donkey (2n=62) → Mule (2n=63)</text>'
        f'<text x="15" y="125" font-size="9" fill="#7F1D1D">• Hybrid Breakdown (F1 fertile, F2 weak/sterile)</text>'
        f'</g>'
        f'<text x="270" y="222" text-anchor="middle" font-size="9" fill="#64748B">'
        f'Barriers maintain distinct species gene pools by halting gene flow</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def brassica_divergence_svg(r: random.Random) -> Dict[str, Any]:
    """Renders artificial selection from wild mustard (Brassica oleracea) into diverse crops."""
    uid = f"bras_{r.randint(1000, 9999)}"
    accent = r.choice(["#16A34A", "#059669", "#15803D"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Artificial Selection (Selective Breeding): Brassica oleracea Radiations</text>'
        f'<g transform="translate(200, 45)">'
        f'<rect x="0" y="0" width="140" height="42" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>'
        f'<text x="70" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="#92400E">Wild Mustard</text>'
        f'<text x="70" y="32" text-anchor="middle" font-size="8" fill="#B45309">Ancestral B. oleracea</text>'
        f'</g>'
        f'<path d="M 270 87 L 65 130" stroke="#94A3B8" stroke-width="2"/>'
        f'<path d="M 270 87 L 165 130" stroke="#94A3B8" stroke-width="2"/>'
        f'<path d="M 270 87 L 270 130" stroke="#94A3B8" stroke-width="2"/>'
        f'<path d="M 270 87 L 375 130" stroke="#94A3B8" stroke-width="2"/>'
        f'<path d="M 270 87 L 475 130" stroke="#94A3B8" stroke-width="2"/>'
        f'<g transform="translate(15, 130)">'
        f'<rect x="0" y="0" width="95" height="65" rx="3" fill="#DCFCE7" stroke="{accent}"/>'
        f'<text x="47" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">Cabbage</text>'
        f'<text x="47" y="34" text-anchor="middle" font-size="7" fill="#15803D">Selected for:</text>'
        f'<text x="47" y="48" text-anchor="middle" font-size="8" font-weight="bold" fill="#047857">Terminal buds</text>'
        f'</g>'
        f'<g transform="translate(120, 130)">'
        f'<rect x="0" y="0" width="95" height="65" rx="3" fill="#DCFCE7" stroke="{accent}"/>'
        f'<text x="47" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">Brussels Sprouts</text>'
        f'<text x="47" y="34" text-anchor="middle" font-size="7" fill="#15803D">Selected for:</text>'
        f'<text x="47" y="48" text-anchor="middle" font-size="8" font-weight="bold" fill="#047857">Lateral buds</text>'
        f'</g>'
        f'<g transform="translate(225, 130)">'
        f'<rect x="0" y="0" width="95" height="65" rx="3" fill="#DCFCE7" stroke="{accent}"/>'
        f'<text x="47" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">Broccoli</text>'
        f'<text x="47" y="34" text-anchor="middle" font-size="7" fill="#15803D">Selected for:</text>'
        f'<text x="47" y="48" text-anchor="middle" font-size="8" font-weight="bold" fill="#047857">Flowers &amp; stems</text>'
        f'</g>'
        f'<g transform="translate(330, 130)">'
        f'<rect x="0" y="0" width="95" height="65" rx="3" fill="#DCFCE7" stroke="{accent}"/>'
        f'<text x="47" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">Kale</text>'
        f'<text x="47" y="34" text-anchor="middle" font-size="7" fill="#15803D">Selected for:</text>'
        f'<text x="47" y="48" text-anchor="middle" font-size="8" font-weight="bold" fill="#047857">Enlarged leaves</text>'
        f'</g>'
        f'<g transform="translate(435, 130)">'
        f'<rect x="0" y="0" width="95" height="65" rx="3" fill="#DCFCE7" stroke="{accent}"/>'
        f'<text x="47" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">Kohlrabi</text>'
        f'<text x="47" y="34" text-anchor="middle" font-size="7" fill="#15803D">Selected for:</text>'
        f'<text x="47" y="48" text-anchor="middle" font-size="8" font-weight="bold" fill="#047857">Bulbous stem</text>'
        f'</g>'
        f'<text x="270" y="222" text-anchor="middle" font-size="9" fill="#475569">'
        f'Human preference directs selection; rapid morphological divergence without speciation</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }

