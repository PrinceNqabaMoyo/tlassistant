"""Grade 11 Life Sciences: Excretion in Humans Archetypes 26 to 50.

Covers:
- 26: Opposing pressures: capsular hydrostatic and colloid osmotic
- 27: Net filtration pressure calculation and Starling forces
- 28: Glomerular filtration barrier three-layer sieve mechanics
- 29: Glomerular filtrate composition vs blood plasma retention
- 30: Clinical proteinuria and haematuria filtration slit damage
- 31: Tubular reabsorption PCT complete active glucose recovery
- 32: Sodium-potassium ATPase and secondary active transport
- 33: Obligatory versus facultative water reabsorption pathways
- 34: Countercurrent multiplier mechanism medullary hypertonicity
- 35: Tubular secretion: potassium, hydrogen, and creatinine clearance
- 36: Blood pH homeostatic regulation: H+ and bicarbonate balance
- 37: Osmoregulation: hypothalamic osmoreceptors and thirst centre
- 38: ADH release from posterior pituitary and target aquaporins
- 39: ADH negative feedback loop: dehydration and concentrated urine
- 40: ADH negative feedback loop: overhydration and dilute urine
- 41: Aldosterone mineralocorticoid: sodium retention and RAAS
- 42: Quantitative urine volume and specific gravity analysis
- 43: Kidney stones: calcium oxalate urolithiasis and lithotripsy
- 44: Bilharzia: Schistosoma haematobium life cycle and haematuria
- 45: Acute and chronic renal failure causes and uraemia
- 46: Haemodialysis: artificial kidney dialyser circuit and countercurrent flow
- 47: Dialysis fluid composition: isotonicity and diffusion gradients
- 48: Peritoneal dialysis: peritoneum as natural semipermeable membrane
- 49: Kidney transplantation: HLA tissue typing and immunosuppression
- 50: Scientific investigation: urinalysis glucose, protein, and salt tests

Zero _subskill_N shims. Strictly complies with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_excretion_humans_common import (
    _fmt_sa,
    _make_id,
    build_adh_osmoregulation_feedback_loop_svg,
    build_bilharzia_life_cycle_svg,
    build_haemodialysis_circuit_svg,
    build_kidney_gross_section_svg,
    build_renal_corpuscle_filtration_svg,
    build_urine_composition_barchart_svg,
)


# =============================================================================
# ARCHETYPES 26 - 50
# =============================================================================

def build_26_opposing_pressures_capsular_hydrostatic_and_colloid_osmotic(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_26", seed, 26)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        "During ultrafiltration in the renal corpuscle, glomerular hydrostatic blood pressure is opposed by two counter-pressures.\n\n"
        "1. Identify the TWO physiological pressures that oppose the outward movement of fluid from the glomerulus into Bowman's capsule.\n"
        "2. Explain why blood colloid osmotic (oncotic) pressure pulls water back into the glomerular capillaries.\n"
        "3. State the consequence on ultrafiltration if systemic arterial blood pressure drops severely (e.g. during haemorrhagic shock)."
    )
    ans = (
        "1. 1. Blood colloid osmotic (oncotic) pressure, 2. Capsular hydrostatic pressure; "
        "2. Large plasma proteins (especially albumin) cannot cross the filtration membrane, creating a higher solute concentration inside the capillaries that exerts an osmotic pull drawing water back into the blood; "
        "3. Glomerular hydrostatic pressure drops below the sum of opposing pressures, net filtration pressure drops to zero, and ultrafiltration halts (anuria / acute renal shutdown)."
    )
    memo = (
        "1. Two opposing pressures [2]:\n"
        "   - Blood colloid osmotic pressure / plasma oncotic pressure (approx. 30-32 mmHg) [1]\n"
        "   - Capsular hydrostatic pressure / fluid pressure inside Bowman's capsule space (approx. 15-18 mmHg) [1]\n"
        "2. Colloid osmotic pull explanation [2]: Plasma proteins (albumin, globulin) are too large to filter through podocyte slits [1]; their retention creates an oncotic gradient that draws water back into capillary lumens by osmosis [1].\n"
        "3. Consequence of severe hypotension [2]: If glomerular hydrostatic pressure drops below approx. 45-50 mmHg, net filtration pressure becomes zero or negative [1]; ultrafiltration ceases completely, leading to anuria and acute renal failure [1]."
    )
    hints = {
        "tier_1": "Albumin stays in blood and pulls water in (osmotic). Fluid in the capsule pushes back (hydrostatic).",
        "tier_2": "Opposing pressures are colloid osmotic (~32 mmHg) and capsular hydrostatic (~18 mmHg). Low BP stops filtration.",
        "tier_3": "1. Blood colloid osmotic pressure + Capsular hydrostatic pressure. 2. Retained plasma proteins pull water back by osmosis. 3. Ultrafiltration ceases (acute renal failure).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "26_opposing_pressures_capsular_hydrostatic_and_colloid_osmotic", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["all_pressures_push_fluid_out", "colloid_osmotic_pressure_caused_by_salts"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Two opposing pressures identified", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Colloid osmotic pull mechanism explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Cessation of filtration during hypotension explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_27_net_filtration_pressure_calculation_and_starling_forces(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_27", seed, 27)
    rng = random.Random(seed)
    p_hydro = rng.choice([55, 58, 60, 62])
    p_colloid = rng.choice([28, 30, 32])
    p_capsular = rng.choice([15, 16, 18])
    nfp = p_hydro - (p_colloid + p_capsular)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        f"In a renal corpuscle, physiological measurements recorded the following Starling pressures:\n"
        f"- Glomerular hydrostatic pressure ($P_G$) = {p_hydro} mmHg\n"
        f"- Blood colloid osmotic pressure ($\\Pi_G$) = {p_colloid} mmHg\n"
        f"- Capsular hydrostatic pressure ($P_C$) = {p_capsular} mmHg\n\n"
        "1. Write down the mathematical formula used to calculate Net Filtration Pressure (NFP).\n"
        "2. Calculate the Net Filtration Pressure in mmHg for this patient.\n"
        "3. State whether ultrafiltration will proceed under these specific pressure values."
    )
    ans = (
        f"1. NFP = PG - (PiG + PC); "
        f"2. {nfp} mmHg; "
        f"3. Yes, ultrafiltration will proceed because NFP is positive (+{nfp} mmHg)."
    )
    memo = (
        "1. Starling NFP formula [1]:\n"
        "   $$\\text{NFP} = P_G - (\\Pi_G + P_C)$$ [1]\n"
        "2. Numerical calculation [2]:\n"
        f"   $$\\text{{NFP}} = {p_hydro} - ({p_colloid} + {p_capsular}) = {p_hydro} - {p_colloid + p_capsular} = +{nfp}\\text{{ mmHg}}$$ [2]\n"
        f"3. Feasibility of ultrafiltration [1]: Yes, filtration proceeds normally because there is a positive net forward pressure (+{nfp} mmHg) forcing fluid into the capsular space [1]."
    )
    hints = {
        "tier_1": "NFP = Glomerular pressure minus (osmotic pressure + capsular pressure).",
        "tier_2": f"NFP = {p_hydro} - ({p_colloid} + {p_capsular}). If positive, filtration happens.",
        "tier_3": f"1. NFP = PG - (PiG + PC). 2. {nfp} mmHg. 3. Yes, positive NFP drives filtration.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "27_net_filtration_pressure_calculation_and_starling_forces", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["pressures_added_instead_of_subtracted", "negative_nfp_misinterpreted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "NFP formula correctly stated", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Accurate calculation with units", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Feasibility deduction based on positive pressure", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_28_glomerular_filtration_barrier_three_layer_sieve_mechanics(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_28", seed, 28)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        "To enter the capsular space, blood plasma must pass through the three microscopic layers of the glomerular filtration barrier.\n\n"
        "1. List the THREE layers of this biological sieve in the order from blood to capsular space.\n"
        "2. Explain how the basement membrane physically and chemically prevents serum albumin from entering the filtrate."
    )
    ans = (
        "1. 1. Fenestrated capillary endothelium, 2. Glomerular basement membrane (basal lamina), 3. Visceral podocyte layer with filtration slits; "
        "2. The basement membrane acts as a physical mesh with small pore sizes (< 8 nm) and contains negatively charged proteoglycans/glycoproteins that electrostatically repel negatively charged albumin molecules."
    )
    memo = (
        "1. Three sieve layers in sequence [3]:\n"
        "   - Fenestrated endothelium of glomerular capillaries [1]\n"
        "   - Acellular glomerular basement membrane (basal lamina) [1]\n"
        "   - Visceral layer of Bowman's capsule containing podocyte pedicels and filtration slits [1]\n"
        "2. Basement membrane exclusion mechanism [2]:\n"
        "   - Physical filtration: Gel-like collagen network blocks molecules larger than 7-8 nm [1].\n"
        "   - Electrostatic repulsion: Negatively charged heparan sulfate proteoglycans repel negatively charged serum proteins (albumin) despite their marginal diameter [1]."
    )
    hints = {
        "tier_1": "Endothelium -> Basement membrane -> Podocyte slits.",
        "tier_2": "The middle layer is negatively charged, repelling albumin.",
        "tier_3": "1. Fenestrated endothelium, basement membrane, podocyte filtration slits. 2. Physical pore size mesh + negative charge repulsion.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "28_glomerular_filtration_barrier_three_layer_sieve_mechanics", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["podocytes_face_the_bloodstream", "filtration_barrier_has_only_one_layer"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Three filtration layers in correct order", "marks": 3, "editable": True},
                {"id": "mp2", "desc": "Physical pore restriction and negative charge repulsion", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_29_glomerular_filtrate_composition_vs_blood_plasma_retention(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_29", seed, 29)
    svg_data = build_urine_composition_barchart_svg(seed)

    prompt = (
        "Construct a detailed comparative analysis between the composition of blood plasma in the glomerulus and glomerular filtrate in Bowman's capsule.\n\n"
        "Tabulate your answer using the following four chemical constituents:\n"
        "1. Blood cells (erythrocytes, leucocytes).\n"
        "2. Large plasma proteins (albumin).\n"
        "3. Glucose.\n"
        "4. Urea."
    )
    ans = (
        "Table comparing Plasma vs Filtrate: "
        "1. Blood cells: Present in plasma; Completely absent in filtrate; "
        "2. Proteins: Present in plasma (~7-8 g/100 cm³); Absent in filtrate (0 g); "
        "3. Glucose: Present in plasma (~0.1 g/100 cm³); Present in filtrate at identical concentration (~0.1 g/100 cm³); "
        "4. Urea: Present in plasma (~0.03 g/100 cm³); Present in filtrate at identical concentration (~0.03 g/100 cm³)."
    )
    memo = (
        "Comparative Table [8]:\n\n"
        "| Constituent | Blood Plasma | Glomerular Filtrate |\n"
        "| :--- | :--- | :--- |\n"
        "| **Blood cells** | Present [1] | Absent (0) [1] |\n"
        "| **Plasma proteins** | Present (~7-8 g/100 cm³) [1] | Absent (0) [1] |\n"
        "| **Glucose** | Present (~0,1 g/100 cm³) [1] | Present in identical concentration [1] |\n"
        "| **Urea** | Present (~0,03 g/100 cm³) [1] | Present in identical concentration [1] |\n\n"
        "*(Marking note: award 1 mark per correct cell; format must be tabular with appropriate headings)*"
    )
    hints = {
        "tier_1": "Cells and proteins stay in blood. Small things like glucose and urea filter at same concentration.",
        "tier_2": "Glomerular filtrate is protein-free plasma.",
        "tier_3": "Table: Cells: present vs absent; Proteins: present vs absent; Glucose: equal in both; Urea: equal in both.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 6,
        "subskill": "29_glomerular_filtrate_composition_vs_blood_plasma_retention", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 8,
        "hints": hints, "misconception_tags": ["glucose_blocked_during_ultrafiltration", "urea_concentrated_in_bowmans_capsule"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 8,
            "marking_points": [
                {"id": "mp1", "desc": "Blood cells comparison", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Plasma proteins comparison", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Glucose comparison (identical concentrations)", "marks": 2, "editable": True},
                {"id": "mp4", "desc": "Urea comparison (identical concentrations)", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_30_clinical_proteinuria_and_haematuria_filtration_slit_damage(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_30", seed, 30)
    svg_data = build_urine_composition_barchart_svg(seed)

    prompt = (
        "A clinical urinalysis of a hypertensive patient reveals abnormal levels of albumin (proteinuria) and intact erythrocytes (haematuria) in the urine.\n\n"
        "1. Identify the specific anatomical structure within the nephron that has suffered pathological damage.\n"
        "2. Explain why chronic untreated hypertension causes albumin and blood cells to leak into the urine.\n"
        "3. Explain why the loss of plasma albumin into urine causes generalized systemic swelling (oedema) in the patient's tissues."
    )
    ans = (
        "1. Glomerular filtration barrier (podocytes, filtration slits, and basement membrane); "
        "2. Chronic high blood pressure exerts excessive shear stress on glomerular capillaries, tearing fenestrations and detaching podocyte pedicels, widening filtration slits and allowing large proteins and red blood cells to filter through; "
        "3. Loss of albumin lowers blood colloid osmotic pressure, reducing the osmotic draw of fluid back into systemic capillaries, causing excess interstitial fluid to accumulate in body tissues (oedema)."
    )
    memo = (
        "1. Damaged structure [1]: Glomerular filtration membrane / podocytes / basement membrane [1].\n"
        "2. Mechanism of leakage [2]: Chronic high hydrostatic pressure exerts extreme physical strain on delicate capillaries, rupturing the fenestrations and basement membrane [1], widening filtration slits so large albumin and erythrocytes leak through [1].\n"
        "3. Mechanism of oedema [2]: Plasma albumin maintains oncotic pressure; when albumin is lost in urine (hypoalbuminaemia), capillary colloid osmotic pressure drops significantly [1]; fluid remains trapped in tissue spaces because venous resorption fails, causing generalized oedema [1]."
    )
    hints = {
        "tier_1": "High BP tears the glomerulus membrane. Losing albumin lowers blood oncotic pressure, causing swelling.",
        "tier_2": "Damaged podocyte slits leak blood and protein. Less protein in blood = fluid leaks into tissues (oedema).",
        "tier_3": "1. Glomerular filtration barrier. 2. Hypertension tears basement membrane and slits. 3. Low albumin drops blood oncotic pressure, causing tissue oedema.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "30_clinical_proteinuria_and_haematuria_filtration_slit_damage", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["proteinuria_caused_by_bladder_infection_only", "oedema_caused_by_excess_drinking"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Glomerular filtration barrier identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Hypertensive shear stress and leakage explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Hypoalbuminaemia and tissue oedema explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_31_tubular_reabsorption_pct_complete_active_glucose_recovery(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_31", seed, 31)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        "In a healthy human, approximately 180 dm³ of glomerular filtrate is formed daily, containing ~180 g of glucose.\n\n"
        "1. State the exact location along the nephron where glucose is reabsorbed back into the bloodstream.\n"
        "2. Explain why the presence of glucose in the final urine (glycosuria) is a classic clinical indicator of diabetes mellitus.\n"
        "3. Name the concept that describes the maximum rate (in mg/min) at which carrier proteins in the tubule can reabsorb a solute."
    )
    ans = (
        "1. Proximal convoluted tubule (PCT); "
        "2. In diabetes mellitus, blood glucose exceeds the renal threshold (transport maximum); glucose carriers in the PCT become completely saturated, leaving excess unabsorbed glucose to pass into the urine; "
        "3. Renal threshold / Transport maximum (Tm)."
    )
    memo = (
        "1. Reabsorption site [1]: Proximal convoluted tubule (PCT) [1].\n"
        "2. Glycosuria mechanism in diabetes [3]:\n"
        "   - In diabetes mellitus, blood glucose concentration rises well above normal (> 10 mmol/L) [1].\n"
        "   - The filtered glucose load exceeds the capacity of sodium-glucose cotransporter proteins ($SGLT2$) in the PCT [1].\n"
        "   - Because carriers are fully saturated, excess glucose cannot be reabsorbed and spills over into urine [1].\n"
        "3. Physiological term [1]: Transport maximum ($T_m$) / Renal threshold [1]."
    )
    hints = {
        "tier_1": "Glucose is reabsorbed in the PCT. In diabetes, blood sugar is so high carriers are overwhelmed.",
        "tier_2": "Carrier saturation is called the renal threshold or transport maximum (Tm).",
        "tier_3": "1. Proximal convoluted tubule. 2. Filtered load exceeds carrier capacity (saturation). 3. Transport maximum (Tm) / Renal threshold.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "31_tubular_reabsorption_pct_complete_active_glucose_recovery", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["glucose_normally_present_in_urine", "kidney_produces_insulin"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "PCT named as site of glucose reabsorption", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Carrier saturation in diabetes mellitus explained", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Transport maximum (Tm) named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_32_sodium_potassium_atpase_and_secondary_active_transport(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_32", seed, 32)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        "Reabsorption in the proximal convoluted tubule is energized by primary and secondary active transport mechanisms.\n\n"
        "1. Identify the ATP-driven ion pump located on the basolateral membrane of PCT cells that powers reabsorption.\n"
        "2. Explain how this pump establishes a low intracellular sodium concentration that drives secondary active transport across the apical membrane.\n"
        "3. Name TWO valuable organic nutrients cotransported with sodium ions across the apical membrane."
    )
    ans = (
        "1. Sodium-potassium pump (Na+/K+ ATPase); "
        "2. The pump actively expels 3 Na+ ions out of the cell into the interstitial fluid while importing 2 K+ ions, creating a steep chemical and electrical gradient that draws luminal Na+ into the cell via symporters; "
        "3. Glucose and amino acids (plus vitamins and lactate)."
    )
    memo = (
        "1. Primary pump [1]: Sodium-potassium pump / $Na^+/K^+$ ATPase [1].\n"
        "2. Gradient establishment [3]:\n"
        "   - Hydrolyzes ATP to actively pump $3\\text{ Na}^+$ out of the cell into peritubular fluid and $2\\text{ K}^+$ into the cell [1].\n"
        "   - Keeps intracellular sodium concentration extremely low compared to the tubular filtrate [1].\n"
        "   - The resulting electrochemical gradient pulls sodium from filtrate through apical symporters, carrying other solutes against their concentration gradient [1].\n"
        "3. Cotransported nutrients [1]: Glucose [0,5] and amino acids [0,5]."
    )
    hints = {
        "tier_1": "Na+/K+ ATPase on the bottom membrane pumps Na+ out. Na+ rushes in through the top, pulling glucose.",
        "tier_2": "Secondary active transport couples Na+ influx to glucose and amino acid reabsorption.",
        "tier_3": "1. Na+/K+ ATPase. 2. Pumping Na+ out creates gradient pulling luminal Na+ in via symporters. 3. Glucose and amino acids.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "32_sodium_potassium_atpase_and_secondary_active_transport", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["glucose_transport_uses_direct_atp_hydrolysis", "sodium_pumps_located_on_apical_brush_border"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Na+/K+ ATPase pump named", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Electrochemical gradient mechanism explained", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Glucose and amino acids identified", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_33_obligatory_versus_facultative_water_reabsorption_pathways(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_33", seed, 33)
    svg_data = build_adh_osmoregulation_feedback_loop_svg(seed)

    prompt = (
        "Water reabsorption in the nephron occurs through two physiologically distinct pathways: obligatory and facultative.\n\n"
        "1. Distinguish between **obligatory water reabsorption** and **facultative water reabsorption** in terms of nephron location and hormonal dependency.\n"
        "2. State the percentage of filtered water reabsorbed through obligatory reabsorption versus facultative reabsorption.\n"
        "3. Explain why obligatory reabsorption is physically linked to solute reabsorption in the proximal tubule."
    )
    ans = (
        "1. Obligatory reabsorption occurs in the PCT and descending Loop of Henle, independently of hormones; Facultative reabsorption occurs in the DCT and collecting ducts, strictly regulated by Anti-Diuretic Hormone (ADH); "
        "2. Obligatory: ~85% (65% in PCT + 15-20% in Loop of Henle); Facultative: ~10% to 15%; "
        "3. As active transport pumps solutes (Na+, glucose) out of the tubule into peritubular capillaries, water automatically follows by osmosis down its water potential gradient ('water follows salt')."
    )
    memo = (
        "1. Distinction [2]:\n"
        "   - **Obligatory**: In PCT and descending Loop of Henle; occurs automatically via constitutive aquaporin-1 channels regardless of hydration status (hormone-independent) [1].\n"
        "   - **Facultative**: In DCT and collecting ducts; occurs only when ADH inserts aquaporin-2 channels into luminal membranes (hormone-dependent) [1].\n"
        "2. Percentages [1]: Obligatory = approx. 85% [0,5]; Facultative = approx. 10-15% [0,5].\n"
        "3. Osmotic coupling [2]: Bulk active reabsorption of sodium and glucose lowers tubular osmolarity and increases interstitial osmolarity [1]; water obligatorily diffuses out by osmosis to balance water potential [1]."
    )
    hints = {
        "tier_1": "Obligatory happens automatically in PCT (~85%). Facultative is adjusted by ADH in collecting duct (~15%).",
        "tier_2": "Water follows reabsorbed solutes by osmosis in the PCT. ADH controls the remaining water.",
        "tier_3": "1. Obligatory: hormone-independent in PCT/Loop; Facultative: ADH-controlled in DCT/CD. 2. 85% vs 15%. 3. Water follows active solute transport by osmosis.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "33_obligatory_versus_facultative_water_reabsorption_pathways", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["all_water_reabsorption_is_controlled_by_adh", "pct_impermeable_to_water"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Obligatory vs facultative distinguished by site and hormonal control", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Percentage split stated (85% vs 15%)", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Osmotic coupling with solute transport explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_34_countercurrent_multiplier_mechanism_medullary_hypertonicity(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_34", seed, 34)
    svg_data = build_kidney_gross_section_svg(seed)

    prompt = (
        "The Loop of Henle functions as a countercurrent multiplier to establish a steep osmotic gradient in the renal medulla.\n\n"
        "1. Explain what is meant by the term **countercurrent** in the context of the Loop of Henle.\n"
        "2. Explain what is meant by the term **multiplier**.\n"
        "3. State the value of the medullary interstitial osmolarity at the tip of the renal papilla in humans (in mOsm/L) compared to normal blood plasma (300 mOsm/L)."
    )
    ans = (
        "1. Fluid flows in opposite directions in parallel, adjacent limbs: downward in the descending limb and upward in the ascending limb; "
        "2. Active pumping of salt by the ascending limb increases interstitial osmolarity, multiplying the concentration difference between cortex and inner medulla along the length of the loop; "
        "3. Approximately 1200 mOsm/L (a fourfold increase over plasma's 300 mOsm/L)."
    )
    memo = (
        "1. Countercurrent definition [1]: Fluid flows in opposite directions in closely apposed tubes (downward in descending, upward in ascending) [1].\n"
        "2. Multiplier mechanism [2]: The active transport of $NaCl$ from ascending limb creates a horizontal gradient of ~200 mOsm/L at each level [1]; because fluid continually moves, this small transverse gradient is multiplied along the longitudinal axis, building a steep vertical gradient [1].\n"
        "3. Papillary osmolarity [1]: Approx. 1200 mOsm/L (or 1200 to 1400 mOsm/L) [1] (four times normal plasma osmolarity of 300 mOsm/L)."
    )
    hints = {
        "tier_1": "Countercurrent = opposite flow directions. Multiplier = building a steep gradient from 300 to 1200 mOsm/L.",
        "tier_2": "Opposite flows amplify the active salt transport into an osmotic gradient reaching 1200 mOsm/L.",
        "tier_3": "1. Fluid flows in opposite directions. 2. Amplifies transverse gradient into vertical gradient. 3. Approx. 1200 mOsm/L.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "34_countercurrent_multiplier_mechanism_medullary_hypertonicity", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["countercurrent_means_flowing_backwards", "medullary_osmolarity_same_as_cortex"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Countercurrent opposite flow defined", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Multiplier amplification explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Papillary osmolarity stated (1200 mOsm/L)", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_35_tubular_secretion_potassium_hydrogen_and_creatinine_clearance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_35", seed, 35)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        "Tubular secretion is the third key stage in the formation of urine by the nephron.\n\n"
        "1. Define the physiological process of tubular secretion and identify the primary tubules where it occurs.\n"
        "2. List THREE specific substances actively secreted from peritubular capillaries into the tubular lumen.\n"
        "3. Explain why drug dosages (such as penicillin or antibiotics) must be administered repeatedly throughout the day."
    )
    ans = (
        "1. Tubular secretion is the active transfer of substances from peritubular blood capillaries across epithelial cells directly into the tubular filtrate; occurs primarily in the PCT and DCT; "
        "2. Hydrogen ions (H+), potassium ions (K+), and creatinine (plus ammonium, uric acid, and penicillin); "
        "3. Antibiotics like penicillin are rapidly and actively secreted by tubular cells into the urine, clearing the drug from plasma quickly, so repeated doses are required to maintain therapeutic blood levels."
    )
    memo = (
        "1. Definition and sites [2]: Active transport of solutes from peritubular capillary blood into the tubular lumen [1]; occurs predominantly in the proximal convoluted tubule (PCT) and distal convoluted tubule (DCT) [1].\n"
        "2. Secreted substances (any three) [3]: Hydrogen ions ($H^+$) [1], potassium ions ($K^+$) [1], creatinine [1], ammonium ($NH_4^+$) [1], or foreign chemicals/drugs (penicillin) [1].\n"
        "3. Pharmacological clearance rationale [1]: Active tubular secretion clears therapeutic drugs rapidly into urine, requiring maintenance doses to preserve effective antimicrobial blood concentration [1]."
    )
    hints = {
        "tier_1": "Tubular secretion moves substances from blood into tubule (opposite of reabsorption). Wastes include H+, K+, creatinine.",
        "tier_2": "Drugs like penicillin are rapidly cleared by secretion into urine, requiring repeat doses.",
        "tier_3": "1. Active transport from peritubular capillaries into tubule lumen (PCT and DCT). 2. H+, K+, creatinine. 3. Rapid clearance requires repeat dosing.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "35_tubular_secretion_potassium_hydrogen_and_creatinine_clearance", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["tubular_secretion_confused_with_glandular_secretion", "all_drugs_eliminated_only_by_filtration"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Definition and sites (PCT/DCT)", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Three secreted substances named", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Rapid drug clearance explanation", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_36_blood_ph_homeostatic_regulation_h_plus_and_bicarbonate(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_36", seed, 36)
    svg_data = build_renal_corpuscle_filtration_svg(seed)

    prompt = (
        "The kidneys play a paramount homeostatic role in maintaining systemic arterial blood pH within the narrow physiological range of 7,35 to 7,45.\n\n"
        "1. Describe the corrective response of tubular epithelial cells when blood pH falls below 7,35 (metabolic acidosis).\n"
        "2. Describe the corrective response of tubular epithelial cells when blood pH rises above 7,45 (metabolic alkalosis).\n"
        "3. Name the enzyme present inside renal tubule cells that catalyzes the hydration of CO2 to form carbonic acid."
    )
    ans = (
        "1. During acidosis: Tubule cells actively secrete more hydrogen ions (H+) into the urine and reabsorb/synthesize bicarbonate ions (HCO3-) into blood to raise pH; "
        "2. During alkalosis: Tubule cells decrease H+ secretion and excrete bicarbonate ions (HCO3-) in urine to lower blood pH back to normal; "
        "3. Carbonic anhydrase."
    )
    memo = (
        "1. Acidosis correction [2]:\n"
        "   - Actively secrete excess $H^+$ ions into tubular filtrate for excretion [1].\n"
        "   - Reabsorb all filtered bicarbonate ($HCO_3^-$) and synthesize new bicarbonate ions to buffer systemic blood, raising pH [1].\n"
        "2. Alkalosis correction [2]:\n"
        "   - Reduce or halt $H^+$ secretion into tubular fluid [1].\n"
        "   - Excrete bicarbonate ions ($HCO_3^-$) in urine, lowering systemic blood pH back to 7,35-7,45 [1].\n"
        "3. Catalytic enzyme [1]: Carbonic anhydrase [1]."
    )
    hints = {
        "tier_1": "Acidic blood = kidneys dump H+ into urine and save bicarbonate. Alkaline blood = kidneys excrete bicarbonate.",
        "tier_2": "Carbonic anhydrase catalyzes CO2 + H2O <-> H2CO3.",
        "tier_3": "1. Acidosis: secrete H+, reabsorb HCO3-. 2. Alkalosis: retain H+, excrete HCO3-. 3. Carbonic anhydrase.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "36_blood_ph_homeostatic_regulation_h_plus_and_bicarbonate", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["kidneys_adjust_ph_instantaneously_like_buffers", "bicarbonate_is_acidic"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Acidosis response (secrete H+, reabsorb HCO3-)", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Alkalosis response (conserve H+, excrete HCO3-)", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Carbonic anhydrase named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_37", seed, 37)
    svg_data = build_adh_osmoregulation_feedback_loop_svg(seed)

    prompt = (
        "Osmoregulation maintains the water potential and solute concentration of body fluids within strict physiological limits.\n\n"
        "1. Name the precise region of the human brain containing specialized osmoreceptor sensory neurons.\n"
        "2. Explain what physical change occurs in osmoreceptor cells when blood osmolarity increases (e.g. following heavy sweating).\n"
        "3. Name the behavioral homeostatic mechanism triggered by the hypothalamus alongside the hormonal response."
    )
    ans = (
        "1. Hypothalamus; "
        "2. Water leaves the osmoreceptor cells by osmosis into the hypertonic blood, causing the osmoreceptor cells to shrink; this cellular shrinkage generates nerve impulses that stimulate ADH release; "
        "3. Thirst mechanism (stimulation of the hypothalamic thirst centre driving water intake)."
    )
    memo = (
        "1. Sensory brain region [1]: Hypothalamus [1].\n"
        "2. Cellular osmotic mechanism [2]: High blood solute concentration creates a lower water potential in plasma [1]; water diffuses out of osmoreceptor cells by osmosis, causing them to shrink and fire action potentials [1].\n"
        "3. Behavioral response [1]: Thirst centre activation / conscious desire to drink water [1]."
    )
    hints = {
        "tier_1": "Hypothalamus detects blood concentration. Cells shrink when water leaves them by osmosis.",
        "tier_2": "Hypothalamus triggers ADH release and the sensation of thirst.",
        "tier_3": "1. Hypothalamus. 2. Osmoreceptor cells shrink as water exits by osmosis. 3. Thirst sensation / drinking behavior.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["osmoreceptors_located_in_kidneys", "osmoreceptors_swell_during_dehydration"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Hypothalamus identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Osmoreceptor cell shrinkage mechanism explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Thirst center activation named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_38_adh_release_from_posterior_pituitary_and_target_aquaporins(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_38", seed, 38)
    svg_data = build_adh_osmoregulation_feedback_loop_svg(seed)

    prompt = (
        "Anti-diuretic hormone (ADH), also termed vasopressin, is the master hormonal regulator of renal water retention.\n\n"
        "1. Identify the organ where ADH is synthesized and the endocrine gland from which it is released into the bloodstream.\n"
        "2. Identify the target nephron tubules on which ADH exerts its physiological effect.\n"
        "3. Describe the cellular mechanism by which ADH increases the water permeability of these target tubule epithelial cells."
    )
    ans = (
        "1. Synthesized by neurosecretory cells in the hypothalamus; released into blood from the posterior lobe of the pituitary gland (neurohypophysis); "
        "2. Distal convoluted tubules (DCT) and Collecting ducts; "
        "3. ADH binds to V2 receptors, triggering intracellular cAMP signaling that causes storage vesicles containing aquaporin-2 water channel proteins to fuse with the apical luminal membrane."
    )
    memo = (
        "1. Synthesis and release sites [2]: Synthesized in the hypothalamus [1]; stored and released from the posterior pituitary gland [1].\n"
        "2. Target structures [1]: Distal convoluted tubules and collecting ducts [1].\n"
        "3. Aquaporin translocation mechanism [2]: ADH stimulates intracellular signaling that triggers cytoplasmic vesicles containing aquaporin-2 water channels to fuse with the luminal cell membrane [1], dramatically increasing water permeability [1]."
    )
    hints = {
        "tier_1": "Made in hypothalamus, stored in posterior pituitary. Targets collecting ducts using aquaporins.",
        "tier_2": "ADH causes aquaporin water channels to be inserted into the collecting duct membrane.",
        "tier_3": "1. Made in hypothalamus; released from posterior pituitary. 2. DCT and collecting ducts. 3. Translocation and insertion of aquaporin water channels.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "38_adh_release_from_posterior_pituitary_and_target_aquaporins", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["adh_synthesized_by_anterior_pituitary", "adh_acts_on_proximal_tubule"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Hypothalamus synthesis and posterior pituitary release", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "DCT and collecting ducts named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Aquaporin channel insertion mechanism explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_39_adh_negative_feedback_loop_dehydration_concentrated_urine(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_39", seed, 39)
    svg_data = build_adh_osmoregulation_feedback_loop_svg(seed)

    prompt = (
        "On a hot summer day, a student engages in vigorous physical exercise without consuming water, resulting in profuse sweating.\n\n"
        "Construct a complete step-by-step description of the homeostatic negative feedback loop that restores normal blood water levels, including:\n"
        "1. The stimulus and receptor.\n"
        "2. The endocrine hormone released.\n"
        "3. The response of the kidneys and the resulting volume and concentration of urine produced."
    )
    ans = (
        "1. Stimulus: Water loss through sweating causes blood osmolarity to rise (blood water potential falls); Receptor: Hypothalamic osmoreceptors detect hypertonicity; "
        "2. Endocrine response: Posterior pituitary gland releases more ADH into the bloodstream; "
        "3. Kidney response: ADH increases permeability of DCT and collecting ducts to water; more water is reabsorbed by osmosis into peritubular capillaries, restoring normal blood water levels, while producing a small volume of dark, highly concentrated (hypertonic) urine."
    )
    memo = (
        "Negative feedback sequence [6]:\n"
        "1. **Stimulus** [1]: Excessive sweating causes blood volume to decrease and blood solute concentration (osmolarity) to rise above normal [1].\n"
        "2. **Receptor** [1]: Osmoreceptors in the hypothalamus detect the increased osmotic pressure of blood [1].\n"
        "3. **Endocrine effector** [1]: Hypothalamus stimulates the posterior pituitary gland to secrete more Anti-Diuretic Hormone (ADH) into the blood [1].\n"
        "4. **Target action** [1]: ADH reaches the kidneys and increases the permeability of the distal convoluted tubules and collecting ducts to water [1].\n"
        "5. **Reabsorption** [1]: More water is reabsorbed from filtrate by osmosis into the medullary blood capillaries [1].\n"
        "6. **Outcome** [1]: Blood water potential returns to normal set-point, producing a small volume of concentrated, hypertonic urine [1]."
    )
    hints = {
        "tier_1": "Sweating -> high blood salt -> hypothalamus -> pituitary releases more ADH -> kidneys save water -> dark concentrated urine.",
        "tier_2": "Describe the full chain: Stimulus, Receptor, Hormone, Target organ, Corrective action, and Urine characteristics.",
        "tier_3": "1. Sweating increases blood osmolarity. 2. Hypothalamus detects. 3. Pituitary secretes more ADH. 4. Collecting ducts become more permeable. 5. Water reabsorbed into blood. 6. Small volume of concentrated urine.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 6,
        "subskill": "39_adh_negative_feedback_loop_dehydration_concentrated_urine", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["adh_decreases_during_dehydration", "large_volume_of_dilute_urine_produced"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Stimulus (increased osmolarity) stated", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Receptor (hypothalamic osmoreceptors) stated", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Pituitary ADH secretion stated", "marks": 1, "editable": True},
                {"id": "mp4", "desc": "DCT and collecting duct permeability increase", "marks": 1, "editable": True},
                {"id": "mp5", "desc": "Osmotic water reabsorption into blood", "marks": 1, "editable": True},
                {"id": "mp6", "desc": "Small volume concentrated urine outcome", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_40_adh_negative_feedback_loop_overhydration_dilute_urine(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_40", seed, 40)
    svg_data = build_adh_osmoregulation_feedback_loop_svg(seed)

    prompt = (
        "A person rapidly consumes 2 dm³ of pure water while resting in a cool environment.\n\n"
        "1. State what happens to the osmolarity (solute concentration) of the person's blood plasma.\n"
        "2. Describe the response of the posterior pituitary gland to this sensory input.\n"
        "3. Explain the consequence of this hormonal change on the collecting ducts of the nephron.\n"
        "4. Describe the volume and appearance of the urine excreted as a result."
    )
    ans = (
        "1. Blood plasma osmolarity drops below normal (blood becomes dilute / hypotonic);\n"
        "2. The posterior pituitary gland secretes less ADH (ADH release is inhibited);\n"
        "3. Collecting duct walls remain impermeable to water (aquaporins are removed from luminal membranes), so water cannot leave the filtrate;\n"
        "4. A large volume of pale, dilute (hypotonic) urine is excreted."
    )
    memo = (
        "1. Blood osmolarity change [1]: Blood solute concentration drops / blood becomes dilute / water potential rises [1].\n"
        "2. Endocrine response [1]: Hypothalamic osmoreceptors detect dilution and inhibit the posterior pituitary, which secretes less ADH / stops releasing ADH [1].\n"
        "3. Collecting duct consequence [1]: Without ADH, aquaporin channels are endocytosed, making collecting duct membranes virtually impermeable to water [1]; tubular fluid cannot leave by osmosis [1].\n"
        "4. Urine characteristics [1]: A large volume of clear / pale, dilute (hypotonic) urine is produced (water diuresis) [1]."
    )
    hints = {
        "tier_1": "Drinking lots of water = dilute blood = less ADH = collecting ducts stay waterproof = lots of pale urine.",
        "tier_2": "Inhibition of ADH causes water diuresis.",
        "tier_3": "1. Blood osmolarity decreases. 2. Pituitary secretes less ADH. 3. Collecting duct becomes impermeable to water. 4. Large volume of dilute urine.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "40_adh_negative_feedback_loop_overhydration_dilute_urine", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["overhydration_increases_adh", "urine_becomes_more_concentrated"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Blood dilution stated", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Inhibition of ADH secretion", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Collecting duct impermeability to water explained", "marks": 1, "editable": True},
                {"id": "mp4", "desc": "Large volume dilute urine described", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_41_aldosterone_mineralocorticoid_sodium_retention_and_raas(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_41", seed, 41)
    svg_data = build_adh_osmoregulation_feedback_loop_svg(seed)

    prompt = (
        "Alongside osmoregulation, the kidneys regulate systemic blood pressure and mineral electrolyte balance.\n\n"
        "1. Name the endocrine gland that secretes the steroid hormone aldosterone.\n"
        "2. Identify the stimulus that triggers increased secretion of aldosterone (in terms of blood sodium levels or blood pressure).\n"
        "3. Describe the specific physiological actions of aldosterone on the distal convoluted tubule and collecting duct.\n"
        "4. Explain how aldosterone secretion ultimately restores systemic arterial blood pressure."
    )
    ans = (
        "1. Adrenal cortex (outer cortex of adrenal gland);\n"
        "2. Low blood sodium (Na+) levels or a drop in blood volume / blood pressure;\n"
        "3. Increases the reabsorption of sodium ions (Na+) from the tubular fluid into blood, while promoting the excretion of potassium ions (K+);\n"
        "4. As sodium ions are actively reabsorbed into blood, water follows by osmosis, expanding total blood plasma volume, which raises systemic arterial blood pressure back to normal."
    )
    memo = (
        "1. Endocrine gland [1]: Adrenal cortex [1].\n"
        "2. Stimulus [1]: Low blood sodium ($Na^+$) concentration / hyponatraemia OR a drop in blood volume / blood pressure [1].\n"
        "3. Tubular action [2]: Stimulates synthesis and insertion of $Na^+/K^+$ ATPase pumps and epithelial sodium channels ($ENaC$) [1]; increases active reabsorption of $Na^+$ into blood and stimulates secretion of $K^+$ into urine [1].\n"
        "4. Blood pressure restoration [1]: Water obligatorily follows reabsorbed sodium by osmosis, increasing blood plasma volume and venous return, restoring blood pressure [1]."
    )
    hints = {
        "tier_1": "Adrenal cortex makes aldosterone. Low blood pressure or low salt triggers it. Aldosterone saves Na+ and dumps K+.",
        "tier_2": "Water follows reabsorbed salt into blood, increasing blood volume and raising blood pressure.",
        "tier_3": "1. Adrenal cortex. 2. Low blood sodium or low blood pressure. 3. Reabsorbs Na+ and excretes K+. 4. Water follows Na+ by osmosis, expanding blood volume and raising BP.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "41_aldosterone_mineralocorticoid_sodium_retention_and_raas", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["aldosterone_causes_potassium_reabsorption", "aldosterone_secreted_by_adrenal_medulla"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Adrenal cortex identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Low sodium or low blood pressure stimulus identified", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Na+ reabsorption and K+ excretion explained", "marks": 2, "editable": True},
                {"id": "mp4", "desc": "Blood volume expansion and BP restoration explained", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_42_quantitative_urine_volume_and_specific_gravity_analysis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_42", seed, 42)
    rng = random.Random(seed)
    vol_a = rng.choice([450, 500, 550])
    sg_a = round(1.028 + rng.uniform(0.002, 0.006), 3)
    vol_b = rng.choice([2200, 2400, 2600])
    sg_b = round(1.003 + rng.uniform(0.001, 0.003), 3)
    svg_data = build_urine_composition_barchart_svg(seed)

    prompt = (
        f"A laboratory analysis compared the 24-hour urine output of two individuals:\n"
        f"- **Individual A**: 24-hour volume = {vol_a} cm³, Specific gravity = {_fmt_sa(sg_a, 3)} (Normal range: 1,010 to 1,025)\n"
        f"- **Individual B**: 24-hour volume = {vol_b} cm³, Specific gravity = {_fmt_sa(sg_b, 3)}\n\n"
        "1. Define the clinical parameter **urine specific gravity**.\n"
        "2. Which individual (A or B) has an elevated level of circulating ADH? Justify your choice using both volume and specific gravity data.\n"
        "3. Provide ONE realistic environmental or behavioral explanation for the urinary profile of Individual A."
    )
    ans = (
        f"1. Urine specific gravity is the ratio of the density of urine compared to the density of pure water (reflects solute concentration);\n"
        f"2. Individual A; high ADH causes maximum water reabsorption, resulting in oliguria (low urine volume: {vol_a} cm³) and concentrated urine with high specific gravity ({_fmt_sa(sg_a, 3)});\n"
        "3. Dehydration due to restricted fluid intake, heavy exercise with profuse sweating, or high ambient summer temperatures."
    )
    memo = (
        "1. Specific gravity definition [1]: The ratio of the density of urine relative to pure distilled water [1] (measures total dissolved solute concentration).\n"
        f"2. Individual with elevated ADH and justification [3]:\n"
        f"   - Individual A [1].\n"
        f"   - Justification: Low 24-hour urine volume ({vol_a} cm³ < normal ~1500 cm³) indicates extensive facultative water reabsorption [1]; high specific gravity ({_fmt_sa(sg_a, 3)} > 1,025) indicates highly concentrated urine with high solute-to-water ratio [1].\n"
        "3. Environmental/behavioral cause [1]: Fluid restriction / dehydration / intense exercise with heavy sweat loss / high environmental temperature [1]."
    )
    hints = {
        "tier_1": "High specific gravity = dense with solutes. Low volume = lots of water reabsorbed (high ADH).",
        "tier_2": "Individual A has low volume and high specific gravity, meaning high ADH.",
        "tier_3": f"1. Density of urine relative to water. 2. Individual A (low volume {vol_a} cm³, high specific gravity {_fmt_sa(sg_a, 3)}). 3. Dehydration or heavy sweating.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "42_quantitative_urine_volume_and_specific_gravity_analysis", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["high_specific_gravity_means_dilute_urine", "individual_b_has_higher_adh"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Specific gravity defined", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Individual A identified with volume and specific gravity justification", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Dehydration cause stated", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_43_kidney_stones_calcium_oxalate_urolithiasis_and_lithotripsy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_43", seed, 43)
    svg_data = build_kidney_gross_section_svg(seed)

    prompt = (
        "Kidney stones (renal calculi / nephrolithiasis) are solid mineral deposits that crystallize within the urinary tract.\n\n"
        "1. Name the most common chemical compound responsible for kidney stone formation.\n"
        "2. State TWO major lifestyle or dietary risk factors that promote the precipitation of kidney stones.\n"
        "3. Name the non-invasive medical procedure that uses high-energy acoustic shock waves to pulverize kidney stones into passable fragments."
    )
    ans = (
        "1. Calcium oxalate (calcium phosphate / uric acid); "
        "2. 1. Chronic dehydration / low daily water intake; 2. High dietary intake of animal protein, salt, or oxalate-rich foods (spinach, chocolate); "
        "3. Extracorporeal Shock Wave Lithotripsy (ESWL)."
    )
    memo = (
        "1. Chemical compound [1]: Calcium oxalate [1] (accept calcium phosphate or uric acid).\n"
        "2. Risk factors (any two) [2]:\n"
        "   - Insufficient daily water intake / chronic dehydration [1]\n"
        "   - High dietary sodium or animal protein intake [1]\n"
        "   - Diet rich in oxalates (spinach, nuts, tea) [1]\n"
        "3. Medical procedure [1]: Extracorporeal Shock Wave Lithotripsy (ESWL) / Lithotripsy [1]."
    )
    hints = {
        "tier_1": "Most stones are calcium oxalate. Low water intake causes crystals to form. Sound waves smash them (lithotripsy).",
        "tier_2": "Calcium oxalate crystals form when urine is concentrated. Lithotripsy breaks stones into sand.",
        "tier_3": "1. Calcium oxalate. 2. Dehydration and high salt/oxalate diet. 3. Lithotripsy (ESWL).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "43_kidney_stones_calcium_oxalate_urolithiasis_and_lithotripsy", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["kidney_stones_made_of_cholesterol", "stones_always_require_major_open_surgery"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Calcium oxalate named", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Two risk factors stated", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Lithotripsy / ESWL named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_44_bilharzia_schistosoma_haematobium_life_cycle_and_haematuria(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_44", seed, 44)
    svg_data = build_bilharzia_life_cycle_svg(seed)

    prompt = (
        "Bilharzia (schistosomiasis) is a widespread parasitic disease in many freshwater systems of South Africa.\n\n"
        "1. Name the specific species of blood fluke responsible for urinary bilharzia.\n"
        "2. Identify the intermediate host snail and describe how free-swimming cercariae infect human hosts.\n"
        "3. Explain why blood appears in the urine (haematuria) of infected individuals."
    )
    ans = (
        "1. Schistosoma haematobium; "
        "2. Freshwater snail of the genus Bulinus; fork-tailed cercariae released from the snail penetrate intact human skin while swimming or wading in contaminated water; "
        "3. Adult female worms live in the venules surrounding the urinary bladder and lay spined eggs; these sharp terminal spines tear through the bladder wall blood vessels to enter the urine, causing bleeding and haematuria."
    )
    memo = (
        "1. Parasite species [1]: Schistosoma haematobium [1].\n"
        "2. Intermediate host and transmission [2]: Freshwater snail (Bulinus species) [1]; free-swimming cercariae burrow directly through intact human skin during contact with freshwater [1].\n"
        "3. Mechanism of haematuria [2]: Adult flukes lodge in veins of the urinary bladder and lay eggs with sharp terminal spines [1]; as eggs tear through the mucosal blood vessels into the bladder lumen, hemorrhage occurs, producing visible blood in urine (haematuria) [1]."
    )
    hints = {
        "tier_1": "Schistosoma haematobium uses freshwater snails. Larvae burrow through skin. Spined eggs tear bladder veins, causing blood in urine.",
        "tier_2": "Bulinus snail is intermediate host. Terminal spined eggs tear into bladder, causing haematuria.",
        "tier_3": "1. Schistosoma haematobium. 2. Bulinus snail; cercariae penetrate skin. 3. Terminal spined eggs tear bladder wall blood vessels.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "44_bilharzia_schistosoma_haematobium_life_cycle_and_haematuria", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["bilharzia_caused_by_drinking_eggs", "bilharzia_flukes_live_in_kidneys"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Schistosoma haematobium species named", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Bulinus snail and cercarial skin penetration explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Terminal spined egg vascular rupture causing haematuria explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_45_acute_and_chronic_renal_failure_causes_and_uraemia(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_45", seed, 45)
    svg_data = build_haemodialysis_circuit_svg(seed)

    prompt = (
        "When both kidneys lose the ability to maintain homeostasis, renal failure develops.\n\n"
        "1. Distinguish between **acute renal failure** and **chronic renal failure** in terms of onset and reversibility.\n"
        "2. Identify the TWO leading clinical causes of chronic kidney disease worldwide.\n"
        "3. Name the toxic clinical syndrome that develops when urea and other nitrogenous wastes accumulate to dangerous concentrations in blood."
    )
    ans = (
        "1. Acute renal failure: Sudden onset (hours/days), potentially reversible with treatment; Chronic renal failure: Gradual, progressive, irreversible loss of nephrons over months or years; "
        "2. Chronic hypertension (high blood pressure) and Diabetes mellitus (diabetic nephropathy); "
        "3. Uraemia (uremic syndrome)."
    )
    memo = (
        "1. Onset and reversibility [2]:\n"
        "   - **Acute**: Sudden, rapid decline in renal function (hours to days) often caused by trauma, shock, or toxins; potentially reversible with prompt medical intervention [1].\n"
        "   - **Chronic**: Gradual, progressive destruction of nephrons over months to years; irreversible, eventually requiring dialysis or kidney transplant [1].\n"
        "2. Leading causes [2]: Diabetes mellitus (diabetic glomerulopathy) [1] and chronic hypertension (arteriosclerosis of renal arterioles) [1].\n"
        "3. Clinical syndrome [1]: Uraemia / uremic poisoning [1]."
    )
    hints = {
        "tier_1": "Acute is sudden and reversible; chronic is slow and permanent. Diabetes and high BP cause it.",
        "tier_2": "Buildup of urea in blood is called uraemia.",
        "tier_3": "1. Acute: sudden/reversible; Chronic: slow/irreversible. 2. Hypertension and diabetes mellitus. 3. Uraemia.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "45_acute_and_chronic_renal_failure_causes_and_uraemia", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["chronic_renal_failure_can_be_cured_with_antibiotics", "uraemia_means_blood_in_urine"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Acute vs chronic onset and reversibility distinguished", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Hypertension and diabetes mellitus named as causes", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Uraemia named as toxic syndrome", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_46", seed, 46)
    svg_data = build_haemodialysis_circuit_svg(seed)

    prompt = (
        "In patients with end-stage renal disease, haemodialysis serves as an artificial external kidney.\n\n"
        "1. Identify the material used for the dialysis tubing inside the dialyser and state its permeability property.\n"
        "2. Explain why blood and dialysis fluid (dialysate) are pumped in opposite directions through the machine (countercurrent flow).\n"
        "3. Name the drug added to the patient's blood as it enters the dialysis machine and state its purpose."
    )
    ans = (
        "1. Cellophane (cellulose acetate); selectively permeable (semipermeable) allowing small solutes like urea to diffuse through while blocking blood cells and large proteins; "
        "2. Countercurrent flow maintains a continuous concentration gradient for urea along the entire length of the dialyser, maximizing diffusion efficiency and waste removal; "
        "3. Heparin (anticoagulant); prevents blood from clotting when contacting the artificial plastic tubing and foreign surfaces."
    )
    memo = (
        "1. Membrane material and permeability [2]: Cellophane / cellulose hollow fibres [1]; selectively permeable / semipermeable, permitting diffusion of small molecules (urea, ions) while retaining erythrocytes and albumin [1].\n"
        "2. Countercurrent flow rationale [2]: Ensures blood always encounters dialysate with a lower solute concentration along the entire length of the tube [1]; maintains a concentration gradient throughout, preventing equilibrium and maximizing waste clearance [1].\n"
        "3. Anticoagulant drug [2]: Heparin [1]; prevents blood clotting / thrombosis inside the foreign dialysis tubing and dialyser fibers [1]."
    )
    hints = {
        "tier_1": "Cellophane is semipermeable. Countercurrent maintains diffusion gradient. Heparin stops blood clotting.",
        "tier_2": "Opposite flow directions prevent equilibrium so urea diffuses out continuously. Heparin is an anticoagulant.",
        "tier_3": "1. Cellophane (semipermeable). 2. Countercurrent flow maintains concentration gradient across full length. 3. Heparin prevents clotting.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["dialysis_tubing_filters_cells_out_of_body", "blood_and_dialysate_flow_in_same_direction"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Cellophane and semipermeability stated", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Countercurrent diffusion gradient maintenance explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Heparin named and anticoagulant action explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_47_dialysis_fluid_composition_isotonicity_and_diffusion_gradients(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_47", seed, 47)
    svg_data = build_haemodialysis_circuit_svg(seed)

    prompt = (
        "The chemical composition of fresh dialysis fluid (dialysate) is strictly calibrated.\n\n"
        "1. State the concentration of urea in fresh dialysis fluid and explain the reason for this concentration.\n"
        "2. Explain why fresh dialysis fluid must contain glucose and mineral salts at concentrations identical to healthy blood plasma.\n"
        "3. Predict what would happen to the patient's blood cells if pure distilled water were accidentally used as the dialysate."
    )
    ans = (
        "1. Zero urea (0 g/dm³); ensures a maximum concentration gradient between patient blood and dialysate, driving rapid diffusion of urea out of the blood; "
        "2. To make the dialysate isotonic with normal blood plasma, preventing the net loss of valuable glucose and essential mineral salts by diffusion; "
        "3. Water would rapidly enter the red blood cells by osmosis down the steep water potential gradient, causing erythrocytes to swell and burst (haemolysis), leading to death."
    )
    memo = (
        "1. Urea concentration and rationale [2]: Zero (0%) urea in fresh fluid [1]; creates the steepest possible diffusion gradient so urea rapidly moves out of the patient's blood into the dialysate [1].\n"
        "2. Glucose and salt isotonicity [2]: Dialysate contains glucose (~0,1%) and mineral salts matching normal blood [1]; being isotonic, there is no net diffusion of glucose or vital electrolytes out of the patient's blood [1].\n"
        "3. Distilled water disaster prediction [2]: Distilled water has a much higher water potential (hypotonic) than red blood cells [1]; water would rush into erythrocytes by osmosis, causing massive cellular swelling and fatal haemolysis (bursting) [1]."
    )
    hints = {
        "tier_1": "Dialysate has 0% urea so urea diffuses out. It has normal glucose/salt so they don't diffuse out.",
        "tier_2": "Pure water would cause red blood cells to swell and burst (haemolysis) by osmosis.",
        "tier_3": "1. 0% urea creates max diffusion gradient. 2. Isotonic glucose/salt prevents nutrient loss. 3. Red blood cells swell and burst (haemolysis).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "47_dialysis_fluid_composition_isotonicity_and_diffusion_gradients", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["dialysate_contains_high_urea", "glucose_absorbed_from_dialysis_fluid"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Zero urea concentration and diffusion gradient rationale", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Isotonic glucose/salt preventing loss explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Haemolysis prediction and osmotic influx explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_48_peritoneal_dialysis_peritoneum_as_natural_semipermeable_membrane(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_48", seed, 48)
    svg_data = build_haemodialysis_circuit_svg(seed)

    prompt = (
        "Continuous Ambulatory Peritoneal Dialysis (CAPD) is an alternative to clinic-based haemodialysis.\n\n"
        "1. Name the natural serous membrane lining the abdominal cavity that serves as the biological semipermeable filter in peritoneal dialysis.\n"
        "2. Describe the procedure of peritoneal dialysis (instillation, dwell time, and drainage via catheter).\n"
        "3. Name the most common serious clinical complication associated with peritoneal dialysis."
    )
    ans = (
        "1. Peritoneum (peritoneal membrane); "
        "2. Sterile dialysate fluid is infused into the abdominal peritoneal cavity through a surgically implanted catheter; the fluid is allowed to dwell for several hours while metabolic wastes diffuse from mesenteric capillary blood across the peritoneum into the fluid; the spent fluid is then drained out by gravity and replaced; "
        "3. Peritonitis (bacterial infection and inflammation of the peritoneal membrane)."
    )
    memo = (
        "1. Biological membrane [1]: Peritoneum / peritoneal membrane [1].\n"
        "2. Procedure description [3]:\n"
        "   - Dialysate fluid is infused into the peritoneal cavity through a permanent catheter [1].\n"
        "   - During the dwell period (4-6 hours), urea and toxic wastes diffuse down concentration gradients across the rich vascular peritoneal membrane into the fluid [1].\n"
        "   - The waste-laden fluid is drained out by gravity and replaced with fresh dialysate [1].\n"
        "3. Primary complication [1]: Peritonitis (bacterial infection of the peritoneum) [1]."
    )
    hints = {
        "tier_1": "Peritoneum is the membrane around abdominal organs. Infection of it is peritonitis.",
        "tier_2": "Dialysate dwells in the abdomen while wastes diffuse across the peritoneum, then drains out.",
        "tier_3": "1. Peritoneum. 2. Infused into abdomen, dwells while wastes diffuse, drains out by gravity. 3. Peritonitis.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "48_peritoneal_dialysis_peritoneum_as_natural_semipermeable_membrane", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["peritoneal_dialysis_requires_external_blood_pumps", "dialysate_injected_into_stomach"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Peritoneum membrane identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Infusion, dwell time, and drainage procedure explained", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Peritonitis named as primary complication", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_49_kidney_transplantation_hla_tissue_typing_and_immunosuppression(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_49", seed, 49)
    svg_data = build_kidney_gross_section_svg(seed)

    prompt = (
        "Renal transplantation offers the most effective long-term treatment for end-stage kidney failure.\n\n"
        "1. Explain why ABO blood group matching and Human Leukocyte Antigen (HLA) tissue typing are performed prior to transplantation.\n"
        "2. Explain why kidney transplant recipients must take immunosuppressive medications (such as cyclosporine) for the remainder of their lives.\n"
        "3. State the major medical risk associated with long-term immunosuppressive therapy."
    )
    ans = (
        "1. To ensure immunological compatibility between donor and recipient, minimizing the risk of host cytotoxic T-lymphocytes recognizing foreign donor antigens and mounting an acute graft rejection response; "
        "2. To suppress the recipient's immune system (T-lymphocytes and antibody production) so that the host immune system does not attack and destroy the foreign donor kidney; "
        "3. Increased vulnerability to opportunistic bacterial, viral, and fungal infections, and an elevated risk of certain cancers."
    )
    memo = (
        "1. Tissue typing rationale [2]: Ensures donor and recipient share major histocompatibility complex (HLA) markers [1]; prevents the recipient's immune system from identifying foreign cell-surface glycoproteins as non-self antigens, reducing graft rejection risk [1].\n"
        "2. Immunosuppressive rationale [2]: Blocks T-cell activation and antibody synthesis [1], preventing the host immune defense from mounting a cell-mediated attack that would destroy the donor kidney graft [1].\n"
        "3. Long-term medical risk [1]: High susceptibility to opportunistic infections (pneumonia, cytomegalovirus) / increased risk of malignancies [1]."
    )
    hints = {
        "tier_1": "Tissue typing matches HLA markers so the immune system doesn't reject the organ. Drugs suppress immune attacks.",
        "tier_2": "Immunosuppressants stop T-cells attacking the new kidney, but leave the patient open to infections.",
        "tier_3": "1. Matches antigens to prevent graft rejection. 2. Stops host immune attack on donor organ. 3. Increased vulnerability to opportunistic infections.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "49_kidney_transplantation_hla_tissue_typing_and_immunosuppression", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["transplant_recipient_cured_and_needs_no_meds", "donor_kidney_must_always_come_from_identical_twin"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "HLA tissue typing and graft rejection prevention explained", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Immunosuppressive T-cell blockade explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Vulnerability to opportunistic infections stated", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_50_scientific_investigation_urinalysis_glucose_protein_and_salt_tests(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_50", seed, 50)
    svg_data = build_urine_composition_barchart_svg(seed)

    prompt = (
        "Learners conducted chemical urinalysis tests on three simulated urine samples (P, Q, and R) to diagnose potential medical conditions:\n"
        "- Sample P turned brick-red upon boiling with Benedict's solution and remained clear with Biuret reagent.\n"
        "- Sample Q remained blue with Benedict's solution and turned violet-purple with Biuret reagent.\n"
        "- Sample R remained blue with Benedict's solution and blue with Biuret reagent.\n\n"
        "1. Identify the abnormal chemical solute present in Sample P and state the most probable medical condition diagnosed.\n"
        "2. Identify the abnormal chemical solute present in Sample Q and state the probable renal damage causing this result.\n"
        "3. State which sample (P, Q, or R) represents a healthy individual with normal renal function and justify your answer."
    )
    ans = (
        "1. Glucose (reducing sugar); Diabetes mellitus (glycosuria);\n"
        "2. Protein (albumin); Damage to the glomerular filtration barrier / podocytes / glomerulonephritis (proteinuria);\n"
        "3. Sample R; healthy urine should be completely free of both reducing sugars (glucose) and proteins (albumin), as glucose is 100% reabsorbed in the PCT and proteins are prevented from filtering through the glomerulus."
    )
    memo = (
        "1. Sample P diagnosis [2]: Reducing sugar / glucose [1]; indicates diabetes mellitus / glycosuria [1].\n"
        "2. Sample Q diagnosis [2]: Protein / albumin [1]; indicates damaged glomerular capillaries / basement membrane / podocytes allowing proteins to filter through (proteinuria) [1].\n"
        "3. Normal sample identification and justification [2]: Sample R [1]; negative for both glucose (reabsorbed 100% in PCT) and protein (too large to cross healthy filtration barrier) [1]."
    )
    hints = {
        "tier_1": "Benedict's tests for glucose (brick red). Biuret tests for protein (violet). Neither should be in healthy urine.",
        "tier_2": "Sample P has glucose (diabetes). Sample Q has protein (damaged glomerulus). Sample R is normal.",
        "tier_3": "1. Glucose; Diabetes mellitus. 2. Protein; Glomerular filtration damage. 3. Sample R (healthy urine contains no glucose or protein).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 6,
        "subskill": "50_scientific_investigation_urinalysis_glucose_protein_and_salt_tests", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["healthy_urine_contains_trace_glucose", "biuret_reagent_tests_for_starch"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Sample P glucose and diabetes mellitus diagnosis", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Sample Q protein and glomerular damage diagnosis", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Sample R healthy baseline with justification", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }
