"""Grade 10 Life Sciences: Support systems in animals (Archetypes 26-50)

Grounding:
  - curriculum_docs_auto/LifeSciences_Gr10/Term 2/05. support systems in animals.md
  - CAPS Life Sciences Grade 10 Term 2: Support systems in animals
  - High-precision inline vector SVGs for joints, muscle ultrastructure, sliding filament,
    biomechanical levers, and investigative bone assays.

Covers:
  26: Joint classification: fibrous (fixed), cartilaginous (semi-movable), and synovial (freely movable)
  27: Synovial joint anatomy: capsule, synovial membrane, fluid, articular cartilage [Vector SVG]
  28: Ball-and-socket joint: triaxial spherical mobility at shoulder and hip [Vector SVG]
  29: Hinge joint: uniaxial movement and stabilizing collateral ligaments [Vector SVG]
  30: Pivot joint: rotational articulation at atlantoaxial and radioulnar joints
  31: Gliding / planar joint: multi-directional sliding across flat surfaces
  32: Skeletal muscle hierarchical anatomy: epimysium, perimysium, fascicles, myofibrils [Vector SVG]
  33: Sarcomere microscopic ultrastructure: Z-discs, A-band, I-band, H-zone, M-line [Vector SVG]
  34: Sliding filament model: actin and myosin cross-bridge mechanics [Vector SVG]
  35: Calcium regulatory switch: sarcoplasmic reticulum, troponin, and tropomyosin
  36: ATP hydrolysis cycle: cross-bridge power stroke and detachment energetics
  37: Rigor mortis: postmortem ATP depletion and persistent actomyosin binding
  38: Antagonistic muscle pairs: biceps flexor vs triceps extensor mechanics [Vector SVG]
  39: Quadriceps femoris and hamstrings antagonism in knee flexion/extension
  40: Biomechanical lever classes in human anatomy: first, second, and third class [Vector SVG]
  41: Rickets: vitamin D / calcium deficiency and pediatric bone softening
  42: Osteoporosis: osteoclast resorption exceeding osteoblast deposition in aging
  43: Osteoarthritis: degenerative mechanical wear of articular hyaline cartilage
  44: Rheumatoid arthritis: autoimmune inflammation of synovial membrane
  45: Arthroplasty: prosthetic joint replacement surgery and biomaterials
  46: Investigation: Bone decalcification assay in dilute acid [Vector SVG]
  47: Investigation: Bone roasting assay for organic collagen combustion [Vector SVG]
  48: Locomotion energetics: bipedal struts, pendulum mechanics, and elastic tendons
  49: Capstone synthesis: integrated musculoskeletal motor activation chain
  50: Diagnostic misconception autopsy: locomotion fallacies and physiological errors
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List


def _build_synovial_joint_svg(seed: int) -> str:
    """Generates an inline vector SVG of a typical synovial joint."""
    r = random.Random(seed)
    cavity_w = r.choice([26, 30, 34])
    return (
        f'<svg viewBox="0 0 380 270" width="100%" height="250" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Synovial Joint: Structural Anatomy [Specimen {seed % 1000}]</text>'
        f'<rect x="135" y="45" width="110" height="60" rx="8" fill="#334155" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="190" y="78" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">Articulating Bone 1</text>'
        f'<path d="M 135 105 Q 190 120 245 105 L 245 112 Q 190 127 135 112 Z" fill="#0284C7"/>'
        f'<path d="M 120 95 C 105 130, 105 155, 120 185 L 260 185 C 275 155, 275 130, 260 95" fill="none" stroke="#F59E0B" stroke-width="2.5"/>'
        f'<path d="M 125 105 C 115 130, 115 150, 125 175 L 255 175 C 265 150, 265 130, 255 105" fill="none" stroke="#EC4899" stroke-width="1.5" stroke-dasharray="3,2"/>'
        f'<ellipse cx="190" cy="140" rx="{cavity_w + 30}" ry="{cavity_w//2 + 5}" fill="#0284C7" opacity="0.35"/>'
        f'<text x="190" y="144" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Synovial Cavity (Fluid)</text>'
        f'<path d="M 135 175 Q 190 160 245 175 L 245 168 Q 190 153 135 168 Z" fill="#0284C7"/>'
        f'<rect x="135" y="175" width="110" height="60" rx="8" fill="#334155" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="190" y="210" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">Articulating Bone 2</text>'
        f'<line x1="108" y1="140" x2="45" y2="140" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="40" y="144" fill="#F59E0B" font-size="9" text-anchor="end">Fibrous Capsule</text>'
        f'<line x1="262" y1="125" x2="325" y2="105" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="330" y="108" fill="#38BDF8" font-size="9">Hyaline Cartilage</text>'
        f'<line x1="262" y1="150" x2="325" y2="170" stroke="#EC4899" stroke-width="1.5"/>'
        f'<text x="330" y="174" fill="#EC4899" font-size="9">Synovial Membrane</text>'
        f'<text x="190" y="255" fill="#94A3B8" font-size="9" text-anchor="middle">Synovial fluid reduces friction and absorbs mechanical shocks during motion</text>'
        f'</svg>'
    )


def _build_ball_and_socket_svg(seed: int) -> str:
    """Generates an inline vector SVG of a ball and socket joint."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Ball-and-Socket Joint: Triaxial Articulation</text>'
        f'<path d="M 120 70 C 120 135, 170 170, 220 170 C 270 170, 310 135, 310 70 L 330 70 C 330 150, 275 190, 220 190 C 165 190, 100 150, 100 70 Z" fill="#334155" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="215" y="210" fill="#94A3B8" font-size="10" text-anchor="middle">Socket (e.g. Acetabulum / Glenoid Cavity)</text>'
        f'<circle cx="215" cy="120" r="45" fill="#0284C7" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="215" y="124" fill="#F8FAFC" font-size="10" font-weight="bold" text-anchor="middle">Spherical Head</text>'
        f'<rect x="200" y="30" width="30" height="50" rx="4" fill="#64748B"/>'
        f'<text x="215" y="55" fill="#F8FAFC" font-size="9" text-anchor="middle">Neck</text>'
        f'<path d="M 90 120 A 40 40 0 1 1 120 155" fill="none" stroke="#F59E0B" stroke-width="2" stroke-dasharray="3,3"/>'
        f'<text x="65" y="100" fill="#F59E0B" font-size="9" text-anchor="middle">360° Rotation</text>'
        f'<text x="190" y="240" fill="#CBD5E1" font-size="9" text-anchor="middle">Permits flexion, extension, adduction, abduction, and circumduction</text>'
        f'</svg>'
    )


def _build_hinge_joint_svg(seed: int) -> str:
    """Generates an inline vector SVG of a hinge joint."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Hinge Joint: Uniaxial Planar Motion</text>'
        f'<rect x="140" y="45" width="100" height="60" rx="8" fill="#334155" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="190" y="78" fill="#F8FAFC" font-size="10" font-weight="bold" text-anchor="middle">Humerus / Femur</text>'
        f'<circle cx="190" cy="120" r="16" fill="#F59E0B" stroke="#B45309" stroke-width="2"/>'
        f'<rect x="175" y="136" width="30" height="75" rx="6" transform="rotate(-30 190 120)" fill="#0284C7" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="235" y="195" fill="#38BDF8" font-size="10" font-weight="bold">Ulna / Tibia</text>'
        f'<path d="M 230 130 A 60 60 0 0 1 210 205" fill="none" stroke="#10B981" stroke-width="2.5" marker-end="url(#arr)"/>'
        f'<text x="270" y="165" fill="#10B981" font-size="9" text-anchor="middle">Flexion / Extension</text>'
        f'<text x="190" y="240" fill="#CBD5E1" font-size="9" text-anchor="middle">Restricted strictly to a single plane like a door hinge (elbow / knee)</text>'
        f'</svg>'
    )


def _build_muscle_fascicle_svg(seed: int) -> str:
    """Generates an inline vector SVG of muscle connective tissue hierarchy."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Skeletal Muscle: Connective Tissue Sheaths</text>'
        f'<rect x="30" y="45" width="320" height="150" rx="12" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="70" y="65" fill="#EF4444" font-size="10" font-weight="bold">Epimysium</text>'
        f'<circle cx="110" cy="120" r="45" fill="#334155" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="110" y="90" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Perimysium</text>'
        f'<circle cx="95" cy="115" r="10" fill="#881337"/>'
        f'<circle cx="125" cy="115" r="10" fill="#881337"/>'
        f'<circle cx="110" cy="140" r="10" fill="#881337"/>'
        f'<circle cx="260" cy="120" r="45" fill="#334155" stroke="#F59E0B" stroke-width="2"/>'
        f'<rect x="250" y="105" width="20" height="30" rx="4" fill="#0284C7" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<line x1="260" y1="120" x2="340" y2="120" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="345" y="124" fill="#38BDF8" font-size="9">Muscle Fibre</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Epimysium envelopes whole muscle; Perimysium groups fascicles; Endomysium sheaths fibres</text>'
        f'</svg>'
    )


def _build_sarcomere_svg(seed: int) -> str:
    """Generates an inline vector SVG of a sarcomere."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Sarcomere Ultrastructure: Sliding Filament Unit</text>'
        f'<line x1="50" y1="40" x2="50" y2="170" stroke="#EC4899" stroke-width="4"/>'
        f'<text x="50" y="190" fill="#EC4899" font-size="10" font-weight="bold" text-anchor="middle">Z-Line</text>'
        f'<line x1="330" y1="40" x2="330" y2="170" stroke="#EC4899" stroke-width="4"/>'
        f'<text x="330" y="190" fill="#EC4899" font-size="10" font-weight="bold" text-anchor="middle">Z-Line</text>'
        f'<line x1="50" y1="70" x2="160" y2="70" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<line x1="50" y1="110" x2="160" y2="110" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<line x1="50" y1="145" x2="160" y2="145" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<line x1="330" y1="70" x2="220" y2="70" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<line x1="330" y1="110" x2="220" y2="110" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<line x1="330" y1="145" x2="220" y2="145" stroke="#38BDF8" stroke-width="2.5"/>'
        f'<line x1="120" y1="90" x2="260" y2="90" stroke="#EF4444" stroke-width="6"/>'
        f'<line x1="120" y1="130" x2="260" y2="130" stroke="#EF4444" stroke-width="6"/>'
        f'<line x1="190" y1="50" x2="190" y2="165" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3,3"/>'
        f'<text x="190" y="180" fill="#94A3B8" font-size="9" text-anchor="middle">M-Line</text>'
        f'<rect x="120" y="200" width="140" height="15" fill="#EF4444" opacity="0.4"/>'
        f'<text x="190" y="212" fill="#F8FAFC" font-size="9" text-anchor="middle">A-Band (Thick Myosin)</text>'
        f'<text x="190" y="240" fill="#CBD5E1" font-size="9" text-anchor="middle">Actin slides over myosin; H-zone and I-band narrow; A-band length stays constant</text>'
        f'</svg>'
    )


def _build_biceps_triceps_svg(seed: int) -> str:
    """Generates an inline vector SVG of antagonistic biceps and triceps muscles in the arm."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Antagonistic Arm Mechanics: Biceps vs Triceps</text>'
        f'<rect x="90" y="40" width="22" height="90" rx="6" fill="#64748B"/>'
        f'<text x="80" y="85" fill="#94A3B8" font-size="9" text-anchor="end">Humerus</text>'
        f'<circle cx="101" cy="135" r="8" fill="#F59E0B"/>'
        f'<text x="75" y="145" fill="#F59E0B" font-size="9">Elbow Joint</text>'
        f'<rect x="105" y="130" width="100" height="18" rx="4" transform="rotate(-30 101 135)" fill="#64748B"/>'
        f'<text x="180" y="170" fill="#94A3B8" font-size="9">Forearm (Radius/Ulna)</text>'
        f'<path d="M 98 45 Q 140 75 145 110" fill="none" stroke="#EF4444" stroke-width="12" stroke-linecap="round"/>'
        f'<text x="155" y="80" fill="#EF4444" font-size="10" font-weight="bold">Biceps (Flexor: Contracted)</text>'
        f'<path d="M 92 45 Q 65 85 92 135" fill="none" stroke="#3B82F6" stroke-width="6" stroke-linecap="round"/>'
        f'<text x="50" y="110" fill="#3B82F6" font-size="9" text-anchor="end">Triceps (Relaxed)</text>'
        f'<text x="190" y="245" fill="#CBD5E1" font-size="9" text-anchor="middle">Muscles pull, never push: flexor contracts to bend arm, extensor contracts to straighten it</text>'
        f'</svg>'
    )


def _build_lever_classes_svg(seed: int) -> str:
    """Generates an inline vector SVG comparing first, second, and third class levers in the body."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Biomechanical Levers in the Human Musculoskeletal System</text>'
        f'<rect x="20" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="72" y="65" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Class 1: Neck</text>'
        f'<line x1="30" y1="120" x2="115" y2="120" stroke="#CBD5E1" stroke-width="3"/>'
        f'<polygon points="72,120 62,135 82,135" fill="#F59E0B"/>'
        f'<text x="72" y="150" fill="#F59E0B" font-size="8" text-anchor="middle">Fulcrum (Atlas)</text>'
        f'<text x="72" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">Load - Fulcrum - Effort</text>'
        f'<rect x="137" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="189" y="65" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Class 2: Calf/Toes</text>'
        f'<line x1="147" y1="120" x2="232" y2="120" stroke="#CBD5E1" stroke-width="3"/>'
        f'<polygon points="152,120 142,135 162,135" fill="#F59E0B"/>'
        f'<text x="152" y="150" fill="#F59E0B" font-size="8" text-anchor="middle">Fulcrum</text>'
        f'<text x="189" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">Fulcrum - Load - Effort</text>'
        f'<rect x="254" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#EC4899" stroke-width="1.5"/>'
        f'<text x="306" y="65" fill="#EC4899" font-size="10" font-weight="bold" text-anchor="middle">Class 3: Biceps/Elbow</text>'
        f'<line x1="264" y1="120" x2="349" y2="120" stroke="#CBD5E1" stroke-width="3"/>'
        f'<polygon points="269,120 259,135 279,135" fill="#F59E0B"/>'
        f'<text x="269" y="150" fill="#F59E0B" font-size="8" text-anchor="middle">Fulcrum</text>'
        f'<text x="306" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">Fulcrum - Effort - Load</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Most human limb joints function as Class 3 levers maximizing speed and excursion</text>'
        f'</svg>'
    )


def _build_bone_experiment_svg(seed: int) -> str:
    """Generates an inline vector SVG representing bone decalcification vs roasting investigation."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Investigation: Organic vs Inorganic Bone Matrix</text>'
        f'<rect x="40" y="45" width="135" height="150" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="107" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Flask A: Dilute Acid</text>'
        f'<path d="M 85 90 C 80 130, 135 130, 130 90" fill="none" stroke="#F59E0B" stroke-width="4"/>'
        f'<text x="107" y="155" fill="#94A3B8" font-size="8" text-anchor="middle">Minerals Dissolved</text>'
        f'<text x="107" y="175" fill="#FDE047" font-size="9" font-weight="bold" text-anchor="middle">Bone Soft &amp; Flexible</text>'
        f'<rect x="205" y="45" width="135" height="150" rx="8" fill="#1E293B" stroke="#EF4444" stroke-width="1.5"/>'
        f'<text x="272" y="68" fill="#EF4444" font-size="10" font-weight="bold" text-anchor="middle">Stand B: Flame Roasting</text>'
        f'<line x1="240" y1="110" x2="305" y2="110" stroke="#CBD5E1" stroke-width="4"/>'
        f'<text x="272" y="155" fill="#94A3B8" font-size="8" text-anchor="middle">Collagen Burned Off</text>'
        f'<text x="272" y="175" fill="#F87171" font-size="9" font-weight="bold" text-anchor="middle">Bone Hard &amp; Brittle</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Collagen provides tensile flexibility; Calcium phosphate minerals provide compressive hardness</text>'
        f'</svg>'
    )


def builder_26_joint_classification_fibrous_cartilaginous_synovial(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Human skeletal joints are anatomically and functionally grouped into three major categories based on their structural material and degree of mobility. "
        "Which row correctly pairs the joint category, its structural feature, and an authentic anatomical example in the human body?"
    )
    correct = (
        "1. Fibrous joints: Immovable, bones held tightly by dense fibrous connective tissue (e.g. cranial sutures); "
        "2. Cartilaginous joints: Slightly movable, bones separated by fibrocartilaginous pads (e.g. intervertebral discs, pubic symphysis); "
        "3. Synovial joints: Freely movable, bones separated by a fluid-filled joint cavity (e.g. shoulder, knee, elbow)."
    )
    distractors = [
        (
            "1. Fibrous joints: Freely rotating ball joints in the hip; "
            "2. Cartilaginous joints: Fully immovable skull sutures made of pure glass; "
            "3. Synovial joints: Slightly movable joints in the teeth only."
        ),
        (
            "1. Fibrous joints: Filled with bile; "
            "2. Cartilaginous joints: Connected by iron wires; "
            "3. Synovial joints: Solid fused rock preventing all movement."
        ),
        (
            "All human joints belong to a single category containing no cartilage, ligaments, or fluid."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_26",
        "archetype": "26_joint_classification_fibrous_cartilaginous_synovial",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "26_joint_classification_fibrous_cartilaginous_synovial",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "joint_classification_error",
            "cranial_suture_mobility_confusion",
        ],
        "hints": [
            "Fibrous = immovable (cranial sutures).",
            "Cartilaginous = slightly movable (intervertebral discs, pubic symphysis).",
            "Synovial = freely movable (limbs).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Fibrous = immovable sutures.\n"
            "Step 2: Cartilaginous = slightly movable fibrocartilage.\n"
            "Step 3: Synovial = freely movable fluid cavity.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Review 3 structural joint classes.",
            "Step 2: Match each to mobility and human example.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_27_synovial_joint_structural_anatomy_capsule_synovial_fluid(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_synovial_joint_svg(seed)
    prompt = (
        "Examine the accompanying diagram of an articulated synovial joint. "
        "What are the precise physiological roles of the **synovial membrane**, **synovial fluid**, and **articular hyaline cartilage**?"
    )
    correct = (
        "The **synovial membrane** secretes viscous **synovial fluid** into the joint cavity to lubricate articulating surfaces, nourish avascular cartilage, and absorb shock; "
        "while **articular hyaline cartilage** coats the bone ends with a frictionless, compressible glassy buffer to prevent bone-on-bone abrasion."
    )
    distractors = [
        (
            "The synovial membrane secretes hydrochloric acid to digest worn-out bones; synovial fluid cements the bones permanently together."
        ),
        (
            "The articular cartilage produces red blood cells that pump air into the synovial capsule."
        ),
        (
            "Synovial fluid is an electrical nerve transmitter that sends pain signals whenever a joint bends."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_27",
        "archetype": "27_synovial_joint_structural_anatomy_capsule_synovial_fluid",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "27_synovial_joint_structural_anatomy_capsule_synovial_fluid",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "synovial_fluid_origin_misconception",
            "articular_cartilage_vascularity_error",
        ],
        "hints": [
            "The inner lining of the joint capsule is the synovial membrane.",
            "It produces synovial fluid that acts as an egg-white-like lubricant.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that synovial membrane secretes lubricating synovial fluid.\n"
            "Step 2: Recognize hyaline cartilage as an avascular glassy buffer on articulating bone surfaces.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State role of synovial membrane.",
            "Step 2: State function of synovial fluid.",
            "Step 3: State function of articular hyaline cartilage.",
            f"Step 4: Select {correct}.",
        ],
    }


def builder_28_ball_and_socket_joint_triaxial_mobility_shoulder_hip(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_ball_and_socket_svg(seed)
    joint_pair = r.choice(
        [
            ("shoulder joint", "glenoid cavity of the scapula", "head of the humerus", "shallower socket granting maximum mobility at the cost of higher dislocation risk"),
            ("hip joint", "acetabulum of the pelvis", "head of the femur", "deep socket granting massive weight-bearing stability with slightly reduced range of motion"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of a ball-and-socket synovial joint. "
        f"Consider the **{joint_pair[0]}**, where the {joint_pair[1]} receives the {joint_pair[2]}. "
        "Which biomechanical principle explains the structural trade-off in this joint?"
    )
    correct = (
        f"The {joint_pair[0]} is characterized by a {joint_pair[3]}; "
        "demonstrating the fundamental architectural inverse relationship between joint mobility and structural stability."
    )
    distractors = [
        f"The {joint_pair[0]} allows movement in only a single plane like a door hinge and cannot circumduct.",
        f"The {joint_pair[0]} contains no articular cartilage and articulates via dry calcium crystals.",
        f"The {joint_pair[0]} is permanently locked by cranial sutures.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_28",
        "archetype": "28_ball_and_socket_joint_triaxial_mobility_shoulder_hip",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "28_ball_and_socket_joint_triaxial_mobility_shoulder_hip",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "shoulder_vs_hip_socket_depth_confusion",
            "mobility_vs_stability_tradeoff_error",
        ],
        "hints": [
            "Ball-and-socket joints permit multi-axial rotation (circumduction).",
            "Shoulder = shallow glenoid (high mobility, prone to dislocation). Hip = deep acetabulum (stable weight-bearing).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Analyze {joint_pair[0]}.\n"
            f"Step 2: Contrast depth of {joint_pair[1]} with range of motion.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify ball-and-socket structure.",
            "Step 2: Connect socket depth to stability versus mobility.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_29_hinge_joint_uniaxial_articulation_elbow_knee(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_hinge_joint_svg(seed)
    joint_target = r.choice(
        [
            ("elbow joint", "trochlea of humerus articulating with trochlear notch of ulna", "collateral ligaments"),
            ("knee joint", "condyles of femur articulating with tibial plateau", "cruciate and collateral ligaments"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of a hinge synovial joint. "
        f"In the human body, the **{joint_target[0]}** operates as a hinge joint. "
        "Which anatomical feature restricts its motion strictly to a single plane (flexion and extension)?"
    )
    correct = (
        f"The {joint_target[1]} fits like a door hinge, reinforced laterally and medially by strong {joint_target[2]} that prevent lateral deviation or rotation."
    )
    distractors = [
        "The joint is fused by calcified cement that allows only 360-degree circular spinning.",
        "The joint lacks muscles and moves only when pushed by external water currents.",
        "The joint contains no ligaments and relies exclusively on suction from the lungs.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_29",
        "archetype": "29_hinge_joint_uniaxial_articulation_elbow_knee",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "29_hinge_joint_uniaxial_articulation_elbow_knee",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "hinge_joint_plane_of_motion_error",
            "collateral_ligament_role_confusion",
        ],
        "hints": [
            "Hinge joints operate in one plane only (uniaxial).",
            "Strong side ligaments (collaterals) prevent the joint from bending sideways.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify {joint_target[0]} as a uniaxial hinge.\n"
            f"Step 2: Relate {joint_target[2]} to preventing sideways displacement.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Classify hinge joint mechanics.",
            "Step 2: Identify stabilizing ligaments.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_30_pivot_joint_rotational_mobility_atlas_axis_radioulnar(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "A **pivot joint** permits rotational movement around a single longitudinal axis. "
        "Which of the following pairs two authentic anatomical examples of pivot joints in the human body with their precise motions?"
    )
    correct = (
        "1. Atlantoaxial joint (atlas C1 ring rotating around the odontoid dens of axis C2 to shake head 'no'); "
        "2. Proximal radioulnar joint (head of radius pivoting within the radial notch of the ulna for forearm pronation and supination)."
    )
    distractors = [
        (
            "1. Shoulder joint rotating 360°; "
            "2. Hip joint walking forwards."
        ),
        (
            "1. Cranial sutures expanding during chewing; "
            "2. Intervertebral discs flattening during jumping."
        ),
        (
            "1. Knee bending backwards; "
            "2. Thumb bending forwards."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_30",
        "archetype": "30_pivot_joint_rotational_mobility_atlas_axis_radioulnar",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "30_pivot_joint_rotational_mobility_atlas_axis_radioulnar",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "pivot_joint_examples_confusion",
            "pronation_supination_articulation_error",
        ],
        "hints": [
            "A pivot joint features a ring rotating around a central peg.",
            "Think of turning the head side-to-side (C1/C2) and turning the palm up/down (radius/ulna).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify pivot mechanism: bone ring rotating around axial peg.\n"
            "Step 2: Examples: C1/C2 atlantoaxial rotation and radioulnar pronation/supination.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define pivot joint action.",
            "Step 2: Verify human examples (atlantoaxial and radioulnar).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_31_gliding_planar_joints_carpals_and_tarsals(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Gliding (planar) joints** are found between bones with flat or slightly curved articulating surfaces. "
        "Where are gliding joints located in the human body, and what subtle biomechanical function do they perform?"
    )
    correct = (
        "They occur between the eight **carpal bones** of the wrist and between the **tarsal bones** of the ankle; "
        "permitting multi-directional sliding and shifting movements that absorb fine torsional shocks and adjust hand/foot curvature to uneven surfaces."
    )
    distractors = [
        (
            "They occur between the cranium and brain to allow the brain to slide forward during sleep."
        ),
        (
            "They are located in the heart valves to pump oxygen into coronary arteries."
        ),
        (
            "They are found exclusively in the femur shaft to allow the thigh bone to telescope freely in longitudinal length."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_31",
        "archetype": "31_gliding_planar_joints_carpals_and_tarsals",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "31_gliding_planar_joints_carpals_and_tarsals",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "gliding_joint_location_error",
            "carpal_tarsal_mobility_misconception",
        ],
        "hints": [
            "Carpals (wrist) and tarsals (ankle) slide smoothly over each other.",
            "These planar surfaces provide flexibility without wide-angle pivoting.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Gliding joints feature flat facets sliding across each other.\n"
            "Step 2: Located between carpal bones (wrist) and tarsal bones (ankle).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify gliding joint surfaces.",
            "Step 2: Name locations in wrist and ankle.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_32_skeletal_muscle_hierarchical_organization_epimysium_fascicles(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_muscle_fascicle_svg(seed)
    prompt = (
        "Examine the accompanying diagram of skeletal muscle structural hierarchy. "
        "Which sequence accurately traces the organization from largest outer structure down to microscopic contractile elements?"
    )
    correct = (
        "Whole muscle (enveloped by **epimysium**) -> Muscle fascicles (bundles wrapped by **perimysium**) -> "
        "Muscle fibres (multinucleated cells sheathed by **endomysium**) -> **Myofibrils** -> **Sarcomeres** (actin and myosin myofilaments)."
    )
    distractors = [
        (
            "Myofibril -> Epimysium -> Tendon -> Bone marrow -> Heart."
        ),
        (
            "Sarcomere -> Whole muscle -> Osteon -> Haversian canal -> Skin."
        ),
        (
            "Endomysium -> Epimysium -> Perimysium -> Synovial capsule fluid -> Outer epithelial hair shaft."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_32",
        "archetype": "32_skeletal_muscle_hierarchical_organization_epimysium_fascicles",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "32_skeletal_muscle_hierarchical_organization_epimysium_fascicles",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "muscle_connective_tissue_hierarchy_error",
            "epimysium_perimysium_endomysium_inversion",
        ],
        "hints": [
            "Epi = outer (whole muscle).",
            "Peri = around (fascicle bundles).",
            "Endo = inner (individual muscle fibre cells).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Order connective tissue sheaths: Epimysium -> Perimysium -> Endomysium.\n"
            "Step 2: Order cellular units: Whole muscle -> Fascicles -> Fibres -> Myofibrils -> Sarcomeres.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Trace hierarchical levels of muscle organization.",
            "Step 2: Verify sheath names.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_33_sarcomere_microscopic_ultrastructure_z_a_i_h_bands(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_sarcomere_svg(seed)
    band_target = r.choice(
        [
            ("A-band", "dark central region spanning the entire length of thick myosin filaments (overlapping with thin actin at edges)"),
            ("I-band", "light region containing exclusively thin actin filaments, bisected by the dark Z-line"),
            ("H-zone", "lighter central sector of the A-band containing exclusively thick myosin without actin overlap"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of a sarcomere ultrastructure. "
        f"Which statement correctly defines the histological boundaries and composition of the **{band_target[0]}**?"
    )
    correct = (
        f"The **{band_target[0]}** is the {band_target[1]}."
    )
    distractors = [
        f"The **{band_target[0]}** is composed entirely of blood capillaries and adipose cells with no protein filaments.",
        f"The **{band_target[0]}** is a non-living mineral crystal line that dissolves during muscle contraction.",
        f"The **{band_target[0]}** represents the nerve axon transmitting electrical sparks to the tendons.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_33",
        "archetype": "33_sarcomere_microscopic_ultrastructure_z_a_i_h_bands",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "33_sarcomere_microscopic_ultrastructure_z_a_i_h_bands",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "sarcomere_banding_pattern_error",
            "a_band_vs_i_band_composition_confusion",
        ],
        "hints": [
            "A-band = Anisotropic (dark, myosin length).",
            "I-band = Isotropic (light, actin only, spans across Z-line).",
            "H-zone = Helles/clear (central myosin only).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify definition of {band_target[0]}.\n"
            f"Step 2: Confirm it matches: {band_target[1]}.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Locate target band on sarcomere diagram.",
            "Step 2: Verify filament composition.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_34_sliding_filament_model_actin_myosin_cross_bridges(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_sarcomere_svg(seed)
    prompt = (
        "According to the **sliding filament model** of muscle contraction, what happens to the lengths of individual protein filaments and the dimensions of sarcomere bands during active contraction?"
    )
    correct = (
        "The absolute lengths of thick myosin filaments and thin actin filaments do not change; "
        "rather, thin actin filaments slide past thick myosin filaments toward the M-line, causing Z-lines to move closer together, the H-zone and I-bands to narrow, while the A-band length remains completely unchanged."
    )
    distractors = [
        (
            "Myosin filaments shrink by 50% like melting plastic while actin filaments expand into balloons."
        ),
        (
            "The A-band doubles in length while Z-lines move further apart, stretching the muscle."
        ),
        (
            "All protein myofilaments dissolve into free amino acid soup during contraction and re-condense after the muscle relaxes."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_34",
        "archetype": "34_sliding_filament_model_actin_myosin_cross_bridges",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "34_sliding_filament_model_actin_myosin_cross_bridges",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "filament_length_shortening_misconception",
            "a_band_constancy_error",
        ],
        "hints": [
            "Filaments slide past each other—they DO NOT shorten themselves!",
            "Because myosin doesn't shorten, the A-band length stays constant.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Note that actin and myosin filaments maintain constant physical length.\n"
            "Step 2: Recognize that actin slides inward, shortening the sarcomere from Z-line to Z-line.\n"
            "Step 3: A-band stays constant; I-band and H-zone shorten.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State sliding filament principle (invariable filament lengths).",
            "Step 2: Deduce changes in band widths (A-band constant, I-band/H-zone narrow).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_35_calcium_troponin_tropomyosin_regulatory_switch(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In resting skeletal muscle fibres, active cross-bridge formation between myosin heads and actin is physically blocked. "
        "What physiological event unblocks these binding sites to initiate contraction?"
    )
    correct = (
        "An action potential depolarizes the sarcolemma and T-tubules, triggering the release of $Ca^{2+}$ ions from the sarcoplasmic reticulum; "
        "$Ca^{2+}$ binds to **troponin**, causing a conformational shift in **tropomyosin** that pulls it away from actin's myosin-binding sites."
    )
    distractors = [
        (
            "Sodium ions flood into the mitochondria, converting actin into pure glucose."
        ),
        (
            "Hydrochloric acid dissolves tropomyosin so that myosin can fuse with bone marrow."
        ),
        (
            "Oxygen gas bubbles push troponin proteins out of the muscle cell cytoplasm into surrounding lymphatic vessels."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_35",
        "archetype": "35_calcium_troponin_tropomyosin_regulatory_switch",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "35_calcium_troponin_tropomyosin_regulatory_switch",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "calcium_troponin_interaction_error",
            "tropomyosin_blocking_function_confusion",
        ],
        "hints": [
            "Resting state: Tropomyosin covers the active sites on actin.",
            "Calcium ($Ca^{2+}$) binds troponin -> changes shape -> rolls tropomyosin aside.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Resting muscle: tropomyosin obstructs myosin binding sites on actin.\n"
            "Step 2: Excitation triggers sarcoplasmic reticulum $Ca^{2+}$ efflux.\n"
            "Step 3: $Ca^{2+}$-troponin binding shifts tropomyosin, exposing active sites.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Explain role of sarcoplasmic reticulum calcium release.",
            "Step 2: Trace troponin-tropomyosin conformational shift.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_36_atp_hydrolysis_myosin_power_stroke_and_detachment(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Adenosine triphosphate (ATP) plays two distinct, essential roles during the cyclic interaction of actin and myosin cross-bridges. "
        "Which statement accurately delineates the specific role of ATP hydrolysis versus the binding of a fresh ATP molecule?"
    )
    correct = (
        "ATP hydrolysis ($ATP \\rightarrow ADP + P_i$) cocks the myosin head into its energized high-energy conformation ready for the power stroke; "
        "whereas the binding of a new ATP molecule to the myosin head is required to break the actomyosin cross-bridge and detach myosin from actin."
    )
    distractors = [
        (
            "ATP binding freezes the skeletal muscle permanently, while ATP hydrolysis converts muscle fibres into solid bone."
        ),
        (
            "ATP is needed only to cool down the muscle; contraction itself requires no energy."
        ),
        (
            "ATP hydrolysis pulls the bones together, while breathing air pushes them apart."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_36",
        "archetype": "36_atp_hydrolysis_myosin_power_stroke_and_detachment",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "36_atp_hydrolysis_myosin_power_stroke_and_detachment",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "atp_hydrolysis_vs_binding_confusion",
            "cross_bridge_detachment_energetics_error",
        ],
        "hints": [
            "Hydrolysis cocks the spring (energizes the myosin head).",
            "A fresh ATP molecule is required to detach the myosin head from actin.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: ATP hydrolysis (to ADP + Pi) primes the myosin head into high-energy cocked state.\n"
            "Step 2: Release of Pi triggers power stroke.\n"
            "Step 3: New ATP binding is mandatory to dissociate cross-bridge.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State role of ATP hydrolysis in cocking myosin head.",
            "Step 2: State role of new ATP binding in cross-bridge detachment.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_37_rigor_mortis_postmortem_atp_depletion_mechanism(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Following clinical death, skeletal muscles gradually become rigid and stiff—a physiological condition termed **rigor mortis**. "
        "Which biochemical sequence explains why muscles lock in a rigid state several hours after death?"
    )
    correct = (
        "Postmortem cessation of respiration stops cellular ATP synthesis; without ATP, active calcium pumps in the sarcoplasmic reticulum fail, "
        "causing $Ca^{2+}$ to leak into sarcoplasm and bind troponin; myosin heads attach to actin, but without fresh ATP to detach them, cross-bridges remain permanently locked."
    )
    distractors = [
        (
            "Body temperature drops to absolute zero immediately, causing venous blood to freeze into solid ice spikes inside muscle fibers."
        ),
        (
            "Bones grow rapidly after death and pierce into muscle tendons, nailing the joints shut."
        ),
        (
            "Bacteria inject concrete into skeletal muscles to build nests."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_37",
        "archetype": "37_rigor_mortis_postmortem_atp_depletion_mechanism",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "37_rigor_mortis_postmortem_atp_depletion_mechanism",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "rigor_mortis_etiology_error",
            "atp_absence_and_cross_bridge_locking_confusion",
        ],
        "hints": [
            "Rigor mortis occurs because cross-bridges CANNOT detach.",
            "Detachment requires ATP; without ATP synthesis after death, myosin remains locked to actin.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Cellular respiration stops -> ATP synthesis ceases.\n"
            "Step 2: Sarcoplasmic reticulum leaks $Ca^{2+}$, maintaining exposed binding sites.\n"
            "Step 3: In the absence of ATP, cross-bridge detachment cannot occur, producing persistent actomyosin stiffness.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify cessation of ATP synthesis.",
            "Step 2: Relate lack of ATP to inability of myosin to detach from actin.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_biceps_triceps_svg(seed)
    action = r.choice(
        [
            ("bending (flexing) the forearm at the elbow", "biceps brachii contracts (acts as flexor agonist) while triceps brachii relaxes (acts as antagonist)"),
            ("straightening (extending) the forearm at the elbow", "triceps brachii contracts (acts as extensor agonist) while biceps brachii relaxes (acts as antagonist)"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of the upper arm musculature. "
        "Muscles can only exert a tensile force by contracting (pulling); they cannot push. "
        f"During the action of **{action[0]}**, what coordinated muscular activity occurs?"
    )
    correct = f"During this movement, the {action[1]}."
    distractors = [
        "Both the biceps and triceps push outward simultaneously with compressive hydraulic force.",
        "The humerus bone contracts into a spiral while both muscles remain completely limp.",
        "The forearm bones detach from the elbow and float upward using lung air pressure.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_38",
        "archetype": "38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "muscle_pushing_fallacy",
            "flexor_vs_extensor_antagonism_inversion",
        ],
        "hints": [
            "Muscles only pull as they contract.",
            "Biceps = flexor (bends elbow). Triceps = extensor (straightens elbow).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify that {action[0]} requires antagonistic coordination.\n"
            f"Step 2: Confirm {action[1]}.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Recognize pulling-only nature of muscle contraction.",
            "Step 2: Identify agonist and antagonist for target action.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_39_quadriceps_and_hamstrings_antagonism_locomotion(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During human bipedal locomotion (such as running or kicking a soccer ball), the muscles of the thigh act antagonistically across the knee joint. "
        "Which statement accurately contrasts the actions of the **quadriceps femoris** and the **hamstrings**?"
    )
    correct = (
        "The **quadriceps femoris** (located on the anterior thigh) contracts to extend (straighten) the lower leg at the knee joint; "
        "whereas the **hamstrings** (located on the posterior thigh) contract to flex (bend) the knee joint, pulling the heel upward toward the buttocks."
    )
    distractors = [
        (
            "The quadriceps flexes the knee joint while the hamstrings extend it; both muscles push rather than pull on bones."
        ),
        (
            "The quadriceps rotates the skull 180 degrees while the hamstrings control the eyelids."
        ),
        (
            "Both muscles are located in the calf and attach directly to the toes with no action at the knee."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_39",
        "archetype": "39_quadriceps_and_hamstrings_antagonism_locomotion",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "39_quadriceps_and_hamstrings_antagonism_locomotion",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "quadriceps_vs_hamstrings_action_inversion",
            "knee_extension_flexion_mechanics_error",
        ],
        "hints": [
            "Front of thigh (quadriceps) = straightens (extends) the knee.",
            "Back of thigh (hamstrings) = bends (flexes) the knee.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Anterior thigh = quadriceps femoris (knee extensor).\n"
            "Step 2: Posterior thigh = hamstrings (knee flexor).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify anterior and posterior thigh muscle groups.",
            "Step 2: Match to knee extension versus flexion.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_40_biomechanical_levers_in_human_body_first_second_third_class(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_lever_classes_svg(seed)
    lever_target = r.choice(
        [
            ("First-class lever (Load - Fulcrum - Effort)", "tilting the head backwards (Fulcrum = atlanto-occipital joint, Effort = posterior neck muscles, Load = weight of anterior facial skull)"),
            ("Second-class lever (Fulcrum - Load - Effort)", "standing on tiptoes (Fulcrum = metatarsophalangeal ball of foot, Load = body weight through tibia, Effort = calf gastrocnemius pulling via Achilles tendon)"),
            ("Third-class lever (Fulcrum - Effort - Load)", "flexing the forearm with the biceps (Fulcrum = elbow joint, Effort = biceps tendon insertion on radius, Load = weight of forearm and held object)"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of lever classes in the human body. "
        f"Which anatomical movement represents a **{lever_target[0]}**?"
    )
    correct = f"A prominent anatomical example of a {lever_target[0]} is {lever_target[1]}."
    distractors = [
        "A prominent anatomical example is swallowing food down the esophagus using smooth muscle.",
        "A prominent anatomical example is blood flowing through capillaries under arterial pressure.",
        "A prominent anatomical example is sweating through epidermal pores during exercise.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_40",
        "archetype": "40_biomechanical_levers_in_human_body_first_second_third_class",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "40_biomechanical_levers_in_human_body_first_second_third_class",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "lever_class_component_order_confusion",
            "third_class_lever_prevalence_error",
        ],
        "hints": [
            "Class 1: Fulcrum in middle (neck).",
            "Class 2: Load in middle (standing on tiptoes).",
            "Class 3: Effort in middle (biceps elbow flexion).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify component arrangement for {lever_target[0]}.\n"
            f"Step 2: Confirm human example: {lever_target[1]}.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: State fulcrum, load, and effort order for target lever class.",
            "Step 2: Identify corresponding musculoskeletal movement.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_41_rickets_vitamin_d_calcium_deficiency_bone_softening(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Rickets** is a metabolic bone disorder occurring in infants and growing children. "
        "What is the primary nutritional etiology of rickets, and what pathognomonic skeletal deformity results from this pathology?"
    )
    correct = (
        "It is caused by a nutritional deficiency of **vitamin D**, calcium, or phosphate, impairing intestinal calcium absorption and preventing mineralization of osteoid matrix; "
        "the soft, uncalcified long bones bend under the child's body weight, resulting in characteristic outward bowing of the legs (genu varum)."
    )
    distractors = [
        (
            "It is caused by excessive dietary sugar consumption, causing growing long bones to expand into soft tissue that dissolves in blood."
        ),
        (
            "It is caused by wearing tight shoes, which stops blood circulation to the brain."
        ),
        (
            "It is an autoimmune virus that replaces all human bones with chitin exoskeleton plates."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_41",
        "archetype": "41_rickets_vitamin_d_calcium_deficiency_bone_softening",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "41_rickets_vitamin_d_calcium_deficiency_bone_softening",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "rickets_nutritional_etiology_error",
            "osteoid_mineralization_failure_confusion",
        ],
        "hints": [
            "Vitamin D is vital for absorbing calcium from the gut.",
            "Without calcium minerals, newly formed bone matrix remains soft and bows under weight.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Etiology = vitamin D / calcium deficiency.\n"
            "Step 2: Pathophysiology = failure to mineralize osteoid with calcium hydroxyapatite.\n"
            "Step 3: Manifestation = bowed legs in weight-bearing children.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify dietary and environmental causes of rickets.",
            "Step 2: Describe pathological consequence on weight-bearing bones.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Osteoporosis** is a systemic skeletal disorder characterized by low bone mineral density and microarchitectural deterioration of bone tissue. "
        "Which cellular imbalance between osteoclasts and osteoblasts drives osteoporosis, and why are postmenopausal women especially vulnerable?"
    )
    correct = (
        "Bone resorption by **osteoclasts** exceeds bone deposition by **osteoblasts**, creating porous, brittle bones with thinned trabeculae; "
        "postmenopausal women are particularly susceptible because declining **estrogen** levels remove the normal hormonal inhibition on osteoclast activity."
    )
    distractors = [
        (
            "Osteoblasts eat up all bone minerals while osteoclasts fail to produce sweat, causing bones to melt."
        ),
        (
            "It is caused exclusively by walking too much, which grinds the skeleton into fine dust."
        ),
        (
            "Estrogen is a catabolic hormone that weakens bones; when estrogen drops after menopause, bones become completely indestructible."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_42",
        "archetype": "42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "osteoclast_vs_osteoblast_roles_inversion",
            "estrogen_bone_remodeling_role_confusion",
        ],
        "hints": [
            "Osteoclasts = break down bone (resorption). Osteoblasts = build bone.",
            "Estrogen normally restrains osteoclasts. When estrogen falls, bone breakdown outpaces deposition.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Imbalance: osteoclastic bone resorption > osteoblastic matrix formation.\n"
            "Step 2: Menopause: decline in protective estrogen unleashes osteoclast activity.\n"
            "Step 3: Result: porous, fragile bones vulnerable to hip and spine fractures.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Contrast osteoclast and osteoblast activities.",
            "Step 2: Explain hormonal role of estrogen decline.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_43_osteoarthritis_degenerative_articular_cartilage_wear(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Osteoarthritis** is the most prevalent chronic articular disorder affecting elderly populations and high-impact athletes. "
        "What is the primary pathological mechanism of osteoarthritis, and what secondary anatomical changes occur at the joint margins?"
    )
    correct = (
        "Progressive mechanical wear-and-tear degrades and erodes the protective **articular hyaline cartilage**, leading to bone-on-bone friction; "
        "in response to abnormal joint stresses, the subchondral bone thickens and produces reactive jagged bony spurs (**osteophytes**) causing pain and stiffness."
    )
    distractors = [
        (
            "Synovial fluid turns into solid diamond spikes that sever all leg tendons."
        ),
        (
            "The joint capsule dissolves completely, causing the limb to fall off during sleep."
        ),
        (
            "It is caused by a fungal infection inside the joint capsule that replaces clear synovial fluid with boiling steam and gas."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_43",
        "archetype": "43_osteoarthritis_degenerative_articular_cartilage_wear",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "43_osteoarthritis_degenerative_articular_cartilage_wear",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "osteoarthritis_degenerative_etiology_error",
            "osteophyte_formation_misunderstanding",
        ],
        "hints": [
            "Osteoarthritis is wear-and-tear of articular cartilage.",
            "Eroded cartilage exposes bone, producing friction and reactive bone spurs (osteophytes).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Primary defect = progressive loss of articular hyaline cartilage.\n"
            "Step 2: Secondary response = bone-on-bone rubbing and osteophyte formation.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify wear-and-tear of hyaline cartilage.",
            "Step 2: Relate to friction, pain, and osteophyte spurs.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_44_rheumatoid_arthritis_autoimmune_synovial_pannus(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Unlike degenerative osteoarthritis, **rheumatoid arthritis** is an autoimmune disorder. "
        "Which statement accurately delineates the immune-mediated pathogenesis of rheumatoid arthritis?"
    )
    correct = (
        "The body's immune system erroneously attacks self-antigens in the **synovial membrane**, producing chronic inflammation (synovitis); "
        "the inflamed membrane proliferates into an invasive granulation tissue (**pannus**) that releases proteolytic enzymes, eroding articular cartilage and underlying bone."
    )
    distractors = [
        (
            "It is caused by lifting heavy weights at a young age, which directly bends the bones into knots without immune involvement."
        ),
        (
            "It is caused by eating excessive fruit, causing fructose crystals to block the ear canal."
        ),
        (
            "The immune system produces extra cartilage until joints are completely buried in normal skin."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_44",
        "archetype": "44_rheumatoid_arthritis_autoimmune_synovial_pannus",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "44_rheumatoid_arthritis_autoimmune_synovial_pannus",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "rheumatoid_vs_osteoarthritis_differentiation_error",
            "autoimmune_synovial_pannus_confusion",
        ],
        "hints": [
            "Rheumatoid arthritis is an AUTOIMMUNE disorder.",
            "Immune cells attack the synovial membrane, forming an erosive inflammatory tissue (pannus).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Autoimmune etiology: antibodies target synovial lining.\n"
            "Step 2: Chronic inflammation creates invasive pannus tissue.\n"
            "Step 3: Enzymes destroy articular cartilage and joint architecture.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Distinguish autoimmune from degenerative joint disease.",
            "Step 2: Trace synovial inflammation to pannus erosion of cartilage.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_45_joint_replacement_arthroplasty_biomechanical_prosthesis(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    joint = r.choice(["hip (total hip arthroplasty)", "knee (total knee arthroplasty)"])
    prompt = (
        f"In advanced end-stage arthritis where medical therapy fails, patients may undergo prosthetic joint replacement surgery (**arthroplasty**) of the {joint}. "
        "Which materials and mechanical designs are utilized in modern arthroplasty to replicate natural joint biomechanics?"
    )
    correct = (
        "Damaged articulating surfaces are surgically excised and replaced with biocompatible implants: "
        "a metallic femoral stem/head (titanium or cobalt-chromium alloy) articulating against a high-density ultra-high-molecular-weight polyethylene or ceramic cup socket, "
        "anchored with acrylic bone cement or biological porous osseointegration."
    )
    distractors = [
        (
            "Articulating bone surfaces are excised and replaced with wooden pegs soaked in concentrated saline solution and anchored with epoxy glue."
        ),
        (
            "The damaged leg is amputated and replaced with an external rubber tire."
        ),
        (
            "Plastic balloons filled with air are glued between bones to float the joints."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_45",
        "archetype": "45_joint_replacement_arthroplasty_biomechanical_prosthesis",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "45_joint_replacement_arthroplasty_biomechanical_prosthesis",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "arthroplasty_biomaterials_error",
            "prosthetic_joint_anchorage_confusion",
        ],
        "hints": [
            "Arthroplasty replaces eroded bone ends with biocompatible metal/ceramic heads and durable polyethylene sockets.",
            "The implant is fixed by cement or porous osseointegration.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify arthroplasty as surgical excision of damaged joint surfaces.\n"
            "Step 2: Recognize prosthetic components: metal/ceramic femoral head and polyethylene socket.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Describe objective of joint replacement surgery.",
            "Step 2: Identify modern biocompatible materials.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_46_investigation_organic_vs_inorganic_bone_matrix_decalcification(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bone_experiment_svg(seed)
    prompt = (
        "In a laboratory inquiry, learners place a chicken bone in a beaker of dilute hydrochloric acid (HCl) for several days, while a control bone remains in water. "
        "What chemical reaction occurs in the acid-treated bone, and how do its physical properties alter as a consequence?"
    )
    correct = (
        "The acid chemically reacts with and dissolves the **inorganic mineral salts** (calcium phosphate and calcium carbonate); "
        "leaving only the **organic matrix (collagen fibres)**, which renders the bone soft, pliable, and flexible enough to be tied into a knot."
    )
    distractors = [
        (
            "The dilute hydrochloric acid burns away the organic collagen, leaving pure brittle chalk that turns to powder."
        ),
        (
            "The acid turns the bone into liquid mercury that evaporates into chlorine gas."
        ),
        (
            "The acid causes the bone to double in weight and become as hard as diamond."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_46",
        "archetype": "46_investigation_organic_vs_inorganic_bone_matrix_decalcification",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "46_investigation_organic_vs_inorganic_bone_matrix_decalcification",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "acid_decalcification_product_confusion",
            "organic_collagen_flexibility_misconception",
        ],
        "hints": [
            "Acid dissolves calcium minerals.",
            "When minerals are removed, only organic collagen remains, making the bone bendable like rubber.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Dilute HCl reacts with mineral salts (calcium phosphate/carbonate).\n"
            "Step 2: Decalcified bone retains its organic collagen framework.\n"
            "Step 3: Result: bone loses rigidity and becomes flexible/knot-tying soft.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify chemical effect of acid on bone minerals.",
            "Step 2: Relate residual collagen to flexibility and softness.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_47_investigation_roasting_bone_collagen_denaturation(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bone_experiment_svg(seed)
    prompt = (
        "In a complementary laboratory assay, learners place a dry chicken bone on wire gauze and strongly roast it over a Bunsen burner flame for 10 minutes. "
        "What chemical transformation takes place during strong heating, and how do the bone's mechanical properties change?"
    )
    correct = (
        "The intense heat burns off and combusts the **organic protein component (collagen)**; "
        "leaving behind solely the **inorganic mineral salts (calcium phosphate)**, which renders the cooled roasted bone hard but extremely fragile and brittle, crumbling readily under pressure."
    )
    distractors = [
        (
            "The open Bunsen flame melts the calcium phosphate minerals into liquid, leaving only flexible elastic rubber."
        ),
        (
            "Roasting turns the bone into living muscle fibers that twitch on the tripod stand."
        ),
        (
            "Heating has zero effect on bone composition because bones are completely immune to fire."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_47",
        "archetype": "47_investigation_roasting_bone_collagen_denaturation",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "47_investigation_roasting_bone_collagen_denaturation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "roasting_combustion_target_confusion",
            "mineral_brittleness_misunderstanding",
        ],
        "hints": [
            "Combustion burns organic carbon molecules (collagen protein).",
            "Without collagen to hold the crystals together, the remaining calcium mineral matrix is brittle and shatters easily.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Flame roasting combusts organic protein (collagen).\n"
            "Step 2: Remaining matrix consists exclusively of mineral calcium salts.\n"
            "Step 3: Result: hard, chalky, highly brittle structure that crumbles easily.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify thermal destruction of collagen.",
            "Step 2: Relate residual inorganic minerals to brittleness.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_48_locomotion_energy_efficiency_struts_and_bipedalism(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Human upright bipedal locomotion exhibits extraordinary metabolic energy efficiency during distance running and walking. "
        "Which anatomical adaptation contributes significantly to conserving metabolic energy during the bipedal stride cycle?"
    )
    correct = (
        "The elongated **Achilles tendon** and plantar foot arches function as biological springs, storing elastic strain energy during foot strike and releasing it via elastic recoil during toe-off, "
        "reducing the active metabolic work required from calf muscles."
    )
    distractors = [
        (
            "Humans possess heavy iron wheels built into the kneecaps that spin passively during running."
        ),
        (
            "The lungs contract around the thigh bones to push legs forward without using muscles."
        ),
        (
            "Bipedal locomotion requires 100 times more energy than sprawling quadrupedal crawling, making humans the least efficient runners."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_48",
        "archetype": "48_locomotion_energy_efficiency_struts_and_bipedalism",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "48_locomotion_energy_efficiency_struts_and_bipedalism",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "elastic_strain_energy_misconception",
            "bipedal_biomechanics_error",
        ],
        "hints": [
            "Tendons act like rubber bands, storing elastic energy during impact.",
            "The Achilles tendon recoil propels the body forward with minimal extra ATP consumption.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify elastic properties of tendon connective tissue.\n"
            "Step 2: Connect Achilles tendon and plantar arch elastic recoil to conservation of metabolic ATP in stride.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Explain mechanical spring role of Achilles tendon.",
            "Step 2: Connect elastic recoil to metabolic efficiency in bipedal gait.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_49_capstone_musculoskeletal_integration_rider(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a clinical physiological evaluation, a learner traces the step-by-step biological cascade required to flex the forearm to lift a weight. "
        "Which sequence accurately integrates neural excitation, cellular contraction, and skeletal biomechanics?"
    )
    correct = (
        "1. Action potential releases acetylcholine at neuromuscular junction; "
        "2. $Ca^{2+}$ shifts troponin/tropomyosin; 3. Myosin hydrolyzes ATP and pulls actin; "
        "4. Biceps tendon pulls radius, flexing the elbow (Class 3 lever)."
    )
    distractors = [
        (
            "1. Brain melts bone minerals; 2. Ligament turns into gas; 3. Radius bone breaks; 4. Muscle pushes elbow open."
        ),
        (
            "1. Tendon pulls the skull; 2. Myosin digests actin; 3. Troponin turns into fat; 4. Arm drops down."
        ),
        (
            "1. Stomach secretes acid into joint; 2. Synovial fluid freezes; 3. Cartilage turns into teeth; 4. Arm rotates."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_49",
        "archetype": "49_capstone_musculoskeletal_integration_rider",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 4,
        "subskill": "49_capstone_musculoskeletal_integration_rider",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "excitation_contraction_coupling_sequence_error",
            "musculoskeletal_force_transmission_confusion",
        ],
        "hints": [
            "Trace from nerve impulse -> calcium release -> sarcomere sliding -> tendon pull -> lever bone rotation.",
            "Verify all 6 steps are ordered chronologically and anatomically.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 3,
        "worked_solution": (
            "Step 1: Excitation-contraction coupling: action potential -> $Ca^{2+}$ release -> cross-bridge cycling.\n"
            "Step 2: Biomechanical force transmission: sarcomere tension -> myofibril -> tendon -> skeletal lever.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Order electrical and biochemical events.",
            "Step 2: Order mechanical force transmission to bone lever.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_50_diagnostic_misconception_autopsy_locomotion_pathology(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During a diagnostic debrief, a learner asserts: 'When you straighten your arm at the elbow, the biceps muscle pushes the forearm bones back into place.' "
        "What fundamental anatomical and physiological misconception does this learner hold, and what is the scientific reality?"
    )
    correct = (
        "The learner incorrectly believes that muscles can actively push bones; "
        "the physiological reality is that skeletal muscles can ONLY generate tensile pulling force by contracting—they cannot push. "
        "Straightening the forearm is accomplished by the active contraction of an antagonistic muscle, the **triceps brachii** (extensor), while the biceps relaxes."
    )
    distractors = [
        (
            "The learner is fully correct; muscles push when extending and pull only when jumping."
        ),
        (
            "The error is that the elbow is a ball-and-socket joint that never bends or straightens."
        ),
        (
            "The fundamental error is that skeletal bones contain internal hydraulic motors and move voluntarily without any active skeletal muscle attachments."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_50",
        "archetype": "50_diagnostic_misconception_autopsy_locomotion_pathology",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "50_diagnostic_misconception_autopsy_locomotion_pathology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "muscle_pushing_fallacy",
            "antagonistic_pairing_concept_failure",
        ],
        "hints": [
            "Muscles only pull—never push!",
            "Antagonistic pairs solve this problem: one pulls to bend, the other pulls to straighten.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify the fallacy: muscles cannot exert compressive pushing force.\n"
            "Step 2: State scientific law: muscles exert force strictly via contractile pull.\n"
            "Step 3: Resolve: extension requires active contraction of antagonist (triceps).\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Expose the muscle-pushing fallacy.",
            "Step 2: Formulate the correct antagonistic pairing mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


BUILDERS_26_50: Dict[str, Any] = {
    "26_joint_classification_fibrous_cartilaginous_synovial": builder_26_joint_classification_fibrous_cartilaginous_synovial,
    "27_synovial_joint_structural_anatomy_capsule_synovial_fluid": builder_27_synovial_joint_structural_anatomy_capsule_synovial_fluid,
    "28_ball_and_socket_joint_triaxial_mobility_shoulder_hip": builder_28_ball_and_socket_joint_triaxial_mobility_shoulder_hip,
    "29_hinge_joint_uniaxial_articulation_elbow_knee": builder_29_hinge_joint_uniaxial_articulation_elbow_knee,
    "30_pivot_joint_rotational_mobility_atlas_axis_radioulnar": builder_30_pivot_joint_rotational_mobility_atlas_axis_radioulnar,
    "31_gliding_planar_joints_carpals_and_tarsals": builder_31_gliding_planar_joints_carpals_and_tarsals,
    "32_skeletal_muscle_hierarchical_organization_epimysium_fascicles": builder_32_skeletal_muscle_hierarchical_organization_epimysium_fascicles,
    "33_sarcomere_microscopic_ultrastructure_z_a_i_h_bands": builder_33_sarcomere_microscopic_ultrastructure_z_a_i_h_bands,
    "34_sliding_filament_model_actin_myosin_cross_bridges": builder_34_sliding_filament_model_actin_myosin_cross_bridges,
    "35_calcium_troponin_tropomyosin_regulatory_switch": builder_35_calcium_troponin_tropomyosin_regulatory_switch,
    "36_atp_hydrolysis_myosin_power_stroke_and_detachment": builder_36_atp_hydrolysis_myosin_power_stroke_and_detachment,
    "37_rigor_mortis_postmortem_atp_depletion_mechanism": builder_37_rigor_mortis_postmortem_atp_depletion_mechanism,
    "38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor": builder_38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor,
    "39_quadriceps_and_hamstrings_antagonism_locomotion": builder_39_quadriceps_and_hamstrings_antagonism_locomotion,
    "40_biomechanical_levers_in_human_body_first_second_third_class": builder_40_biomechanical_levers_in_human_body_first_second_third_class,
    "41_rickets_vitamin_d_calcium_deficiency_bone_softening": builder_41_rickets_vitamin_d_calcium_deficiency_bone_softening,
    "42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal": builder_42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal,
    "43_osteoarthritis_degenerative_articular_cartilage_wear": builder_43_osteoarthritis_degenerative_articular_cartilage_wear,
    "44_rheumatoid_arthritis_autoimmune_synovial_pannus": builder_44_rheumatoid_arthritis_autoimmune_synovial_pannus,
    "45_joint_replacement_arthroplasty_biomechanical_prosthesis": builder_45_joint_replacement_arthroplasty_biomechanical_prosthesis,
    "46_investigation_organic_vs_inorganic_bone_matrix_decalcification": builder_46_investigation_organic_vs_inorganic_bone_matrix_decalcification,
    "47_investigation_roasting_bone_collagen_denaturation": builder_47_investigation_roasting_bone_collagen_denaturation,
    "48_locomotion_energy_efficiency_struts_and_bipedalism": builder_48_locomotion_energy_efficiency_struts_and_bipedalism,
    "49_capstone_musculoskeletal_integration_rider": builder_49_capstone_musculoskeletal_integration_rider,
    "50_diagnostic_misconception_autopsy_locomotion_pathology": builder_50_diagnostic_misconception_autopsy_locomotion_pathology,
}
