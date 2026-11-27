"""Grade 11 Life Sciences: Excretion in Humans Archetypes 01 to 25.

Covers:
- 01: Excretion biological definition and metabolic waste distinction
- 02: Human excretory organs and excretory products matrix
- 03: Liver deamination of amino acids and urea formation
- 04: Skin sweat glands excretion and thermoregulation
- 05: Lungs carbon dioxide and water vapour excretion
- 06: Distinction between excretion, secretion, and egestion
- 07: Urinary system macroscopic organs anatomical layout
- 08: Kidney longitudinal section (cortex, medulla, pyramids, pelvis)
- 09: Renal artery and renal vein blood composition comparison
- 10: Ureters peristaltic urine propulsion to urinary bladder
- 11: Urinary bladder transitional epithelium and detrusor muscle
- 12: Urethra anatomy and internal/external sphincter reflexes
- 13: Nephron as structural and functional unit of kidney (Campbell plate)
- 14: Renal corpuscle / Malpighian body composition (Campbell plate)
- 15: Bowman's capsule double-walled cup and podocytes (Campbell plate)
- 16: Glomerulus capillary knot and fenestrated endothelium (Campbell plate)
- 17: Afferent versus efferent arteriole diameter disparity (Campbell plate)
- 18: Podocytes, pedicels, and ultrafiltration slits (Campbell plate)
- 19: Proximal convoluted tubule microvilli and mitochondria (Campbell plate)
- 20: Loop of Henle hairpin descending limb water permeability (Campbell plate)
- 21: Loop of Henle ascending limb active salt pumping (Campbell plate)
- 22: Distal convoluted tubule cortex location and structure (Campbell plate)
- 23: Collecting duct medullary pathway and aquaporins (Campbell plate)
- 24: Cortical versus juxtamedullary nephrons medullary depth (Campbell plate)
- 25: Ultrafiltration high hydrostatic pressure generation (Campbell plate)

Zero _subskill_N shims. Strictly complies with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_excretion_humans_common import (
    _fmt_sa,
    _make_id,
    build_curated_nephron_plate_spec,
    build_excretory_organs_overview_svg,
    build_kidney_gross_section_svg,
    build_urinary_system_macroscopic_svg,
)


# =============================================================================
# ARCHETYPES 01 - 25
# =============================================================================

def build_01_excretion_biological_definition_and_metabolic_waste_distinction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_01", seed, 1)
    svg_data = build_excretory_organs_overview_svg(seed)

    prompt = (
        "Cellular metabolism continuously produces chemical byproducts that would disrupt homeostasis if allowed to accumulate.\n\n"
        "1. Define the biological process of excretion.\n"
        "2. Explain why the removal of undigested dietary fiber (cellulose) in faeces is not classified as excretion.\n"
        "3. Name the general biochemical category of nitrogenous wastes formed from the catabolism of surplus proteins."
    )
    ans = (
        "1. Excretion is the removal from the body of the waste products of metabolic pathways, toxic substances, and substances in excess of requirements; "
        "2. Dietary fiber in faeces was never absorbed through the gut wall into body cells and was never part of cellular metabolism (it is egestion, not excretion); "
        "3. Nitrogenous wastes (urea, uric acid, creatinine)."
    )
    memo = (
        "1. Excretion formal definition [2]: The process by which the waste products of cellular metabolism [1], toxic substances, and substances in excess of requirements are eliminated from an organism [1].\n"
        "2. Egestion distinction [2]: Faeces contains undigested and unabsorbed food residues that merely passed through the lumen of the alimentary canal [1]; because this material never crossed into body cells or participated in metabolic reactions, its elimination is egestion, not excretion [1].\n"
        "3. Nitrogenous wastes [1]: Nitrogenous metabolic wastes (primarily urea, along with uric acid and creatinine) [1]."
    )
    hints = {
        "tier_1": "Excretion removes cellular metabolic waste. Fiber never enters cells.",
        "tier_2": "Metabolic wastes come from cell reactions. Nitrogenous wastes come from amino acids.",
        "tier_3": "1. Elimination of metabolic wastes from cells. 2. Fiber was never inside cells (egestion). 3. Nitrogenous wastes (urea).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "01_excretion_biological_definition_and_metabolic_waste_distinction", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["confused_excretion_with_egestion", "defaecation_classified_as_excretion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Formal definition of excretion", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Exclusion of dietary fiber (egestion)", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Nitrogenous wastes identified", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_02_human_excretory_organs_and_excretory_products_matrix(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_02", seed, 2)
    svg_data = build_excretory_organs_overview_svg(seed)

    prompt = (
        "Human physiology relies on four principal excretory organs to eliminate various metabolic byproducts.\n\n"
        "1. Identify the primary metabolic waste gas excreted by the lungs.\n"
        "2. Name TWO distinct metabolic waste solutes excreted by the skin in sweat.\n"
        "3. List the THREE primary nitrogenous excretory products found in human urine."
    )
    ans = (
        "1. Carbon dioxide (CO2); "
        "2. Mineral salts (sodium chloride) and trace urea (plus lactic acid); "
        "3. Urea, uric acid, and creatinine."
    )
    memo = (
        "1. Lung waste gas [1]: Carbon dioxide ($CO_2$) [1].\n"
        "2. Sweat solutes (any two) [2]: Sodium chloride (mineral salts) [1], trace amounts of urea [1], and lactic acid [1].\n"
        "3. Nitrogenous solutes in urine [3]: Urea [1], uric acid [1], and creatinine [1]."
    )
    hints = {
        "tier_1": "Lungs breathe out CO2. Sweat contains salt and trace urea. Urine contains urea, uric acid, creatinine.",
        "tier_2": "Think of cellular respiration byproducts and protein breakdown byproducts.",
        "tier_3": "1. CO2. 2. Mineral salts (NaCl) and urea. 3. Urea, uric acid, creatinine.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "02_human_excretory_organs_and_excretory_products_matrix", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["sweat_contains_no_metabolic_waste", "confused_uric_acid_with_urea"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Carbon dioxide named for lungs", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Two sweat solutes identified", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Three nitrogenous wastes in urine named", "marks": 3, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_03_liver_deamination_of_amino_acids_and_urea_formation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_03", seed, 3)
    svg_data = build_excretory_organs_overview_svg(seed)

    prompt = (
        "Excess dietary amino acids cannot be stored in the human body and must be metabolically processed in the liver.\n\n"
        "1. Name the biochemical process carried out by liver hepatocytes to remove the amino group from excess amino acids.\n"
        "2. State the highly toxic intermediate compound formed immediately upon removal of the amino group.\n"
        "3. Name the less toxic nitrogenous compound into which this toxic intermediate is rapidly converted for safe transport in blood."
    )
    ans = (
        "1. Deamination; "
        "2. Ammonia (NH3); "
        "3. Urea."
    )
    memo = (
        "1. Biochemical process [1]: Deamination [1].\n"
        "2. Toxic intermediate [1]: Ammonia ($NH_3$) [1].\n"
        "3. Converted transport compound [2]: Urea [1]; hepatocytes combine ammonia with carbon dioxide via the ornithine cycle to produce urea, which is far less toxic and highly water-soluble [1]."
    )
    hints = {
        "tier_1": "The liver removes the amine group. Ammonia is very toxic, so it becomes urea.",
        "tier_2": "Deamination produces ammonia, which is converted to urea.",
        "tier_3": "1. Deamination. 2. Ammonia (NH3). 3. Urea.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 4,
        "subskill": "03_liver_deamination_of_amino_acids_and_urea_formation", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["kidneys_produce_urea", "amino_acids_stored_in_liver"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Deamination identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Ammonia named as toxic intermediate", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Urea named and lower toxicity explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_04_skin_sweat_glands_excretion_and_thermoregulation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_04", seed, 4)
    svg_data = build_excretory_organs_overview_svg(seed)

    prompt = (
        "The skin contains millions of coiled tubular eccrine sweat glands embedded in the dermis.\n\n"
        "1. State the dual physiological role of human sweat glands (one excretory and one homeostatic).\n"
        "2. Explain the physical mechanism by which the secretion of sweat cools the human body during heat stress.\n"
        "3. Name the predominant inorganic solute excreted in sweat."
    )
    ans = (
        "1. Excretory role: elimination of water, salts, and trace metabolic wastes (urea); Homeostatic role: thermoregulation (body temperature cooling); "
        "2. Evaporative cooling: water in sweat absorbs high latent heat of vaporization from the skin capillary blood and evaporates, dissipating thermal energy; "
        "3. Sodium chloride (NaCl)."
    )
    memo = (
        "1. Dual role [2]: Excretory elimination of metabolic wastes (urea, salts, excess water) [1]; thermoregulation / cooling of body temperature [1].\n"
        "2. Evaporative cooling mechanism [2]: Sweat secreted onto the epidermal surface absorbs latent heat of vaporization from cutaneous blood vessels [1]; as liquid water evaporates into water vapour, heat energy is drawn away, lowering blood temperature [1].\n"
        "3. Predominant solute [1]: Sodium chloride / mineral salts ($NaCl$) [1]."
    )
    hints = {
        "tier_1": "Sweating removes wastes and cools you down through evaporation.",
        "tier_2": "Evaporation requires latent heat drawn from skin capillaries. Salt is the main solute.",
        "tier_3": "1. Excretion of wastes + thermoregulation. 2. Evaporation draws latent heat from blood. 3. Sodium chloride.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "04_skin_sweat_glands_excretion_and_thermoregulation", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["sweat_functions_only_for_cooling", "sweat_contains_pure_water_only"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Dual role stated (excretion + thermoregulation)", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Latent heat of vaporization mechanism explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Sodium chloride identified", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_05_lungs_carbon_dioxide_and_water_vapour_excretion(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_05", seed, 5)
    svg_data = build_excretory_organs_overview_svg(seed)

    prompt = (
        "Although primarily considered organs of gaseous exchange, the lungs function as vital excretory organs.\n\n"
        "1. Identify the metabolic pathway that generates the carbon dioxide and water excreted by the lungs.\n"
        "2. Explain why the failure to excrete carbon dioxide rapidly leads to life-threatening respiratory acidosis.\n"
        "3. Describe a simple school laboratory test using a chemical reagent to confirm that exhaled human breath contains carbon dioxide."
    )
    ans = (
        "1. Aerobic cellular respiration (Krebs cycle and link reaction); "
        "2. Accumulated CO2 reacts with water to form carbonic acid (H2CO3), which dissociates into H+ and HCO3-, lowering blood pH below the normal range of 7.35 to 7.45; "
        "3. Exhale breath through a straw into clear limewater (calcium hydroxide); the limewater turns milky/cloudy white."
    )
    memo = (
        "1. Originating metabolic pathway [1]: Aerobic cellular respiration [1] (specifically Krebs cycle and link reaction).\n"
        "2. Mechanism of respiratory acidosis [3]:\n"
        "   - Retained $CO_2$ reacts with $H_2O$ in blood plasma and red blood cells: $\\text{CO}_2 + \\text{H}_2\\text{O} \\rightleftharpoons \\text{H}_2\\text{CO}_3$ [1].\n"
        "   - Carbonic acid dissociates into hydrogen ions and bicarbonate: $\\text{H}_2\\text{CO}_3 \\rightleftharpoons \\text{H}^+ + \\text{HCO}_3^-$ [1].\n"
        "   - High concentration of $H^+$ ions decreases arterial blood pH below 7,35, denaturing enzymes and depressing neural function [1].\n"
        "3. Limewater confirmation test [1]: Bubble exhaled air through clear limewater (calcium hydroxide solution), which turns milky / cloudy [1]."
    )
    hints = {
        "tier_1": "CO2 comes from cellular respiration. CO2 in water makes carbonic acid, which drops pH.",
        "tier_2": "Clear limewater turns milky with CO2. Acidosis means low blood pH.",
        "tier_3": "1. Aerobic cellular respiration. 2. CO2 forms carbonic acid, lowering blood pH (acidosis). 3. Limewater turns milky.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "05_lungs_carbon_dioxide_and_water_vapour_excretion", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["co2_is_an_inert_gas", "lungs_not_considered_excretory"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Aerobic cellular respiration identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Carbonic acid formation and blood acidosis explained", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Limewater test described", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_06_distinction_between_excretion_secretion_and_egestion(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_06", seed, 6)
    svg_data = build_excretory_organs_overview_svg(seed)

    prompt = (
        "Learners frequently confuse the biological terms excretion, secretion, and egestion.\n\n"
        "Construct a concise explanation that clearly distinguishes between these three processes, giving ONE authentic biological example for each."
    )
    ans = (
        "1. Excretion: Removal of metabolic cellular waste products (e.g. urea in urine, CO2 in breath); "
        "2. Secretion: Release of useful chemical substances manufactured by specialized cells/glands to perform a specific function (e.g. saliva, enzymes, hormones like insulin); "
        "3. Egestion: Expulsion of undigested, unabsorbed food material from the alimentary canal via the anus (e.g. dietary cellulose in faeces)."
    )
    memo = (
        "Distinction and Examples [6]:\n"
        "1. **Excretion** [2]: Elimination of harmful metabolic wastes produced by cellular reactions [1]; Example: Urea eliminated in urine / Carbon dioxide exhaled by lungs [1].\n"
        "2. **Secretion** [2]: Production and active release of useful chemical substances synthesized by glandular cells to carry out physiological functions [1]; Example: Saliva / Digestive enzymes / Hormones (insulin/ADH) / Mucus [1].\n"
        "3. **Egestion** [2]: Elimination of undigested and unabsorbed food residues that never entered body cells from the gut via the anus [1]; Example: Dietary plant cellulose / roughage in faeces [1]."
    )
    hints = {
        "tier_1": "Excretion = metabolic waste; Secretion = useful substance; Egestion = undigested food.",
        "tier_2": "Think of urine (excretion), hormones/enzymes (secretion), and faeces (egestion).",
        "tier_3": "1. Excretion: waste from cells (urea). 2. Secretion: useful substance (enzymes/hormones). 3. Egestion: undigested food (faeces).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 6,
        "subskill": "06_distinction_between_excretion_secretion_and_egestion", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints, "misconception_tags": ["secretion_confused_with_excretion", "faeces_labeled_as_excretion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Excretion definition and example", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Secretion definition and example", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Egestion definition and example", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_07_urinary_system_macroscopic_organs_anatomical_layout(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_07", seed, 7)
    svg_data = build_urinary_system_macroscopic_svg(seed)

    prompt = (
        "Observe the macroscopic arrangement of the human urinary system.\n\n"
        "1. List the FOUR principal anatomical organs that comprise the human urinary system in the correct sequence of urine flow.\n"
        "2. State why the right kidney is anatomically situated slightly lower in the abdominal cavity than the left kidney.\n"
        "3. Name the major blood vessel that delivers oxygenated, unfiltered blood directly from the abdominal aorta into each kidney."
    )
    ans = (
        "1. Kidneys -> Ureters -> Urinary bladder -> Urethra; "
        "2. The right kidney is displaced downward by the large size and mass of the liver located directly above it; "
        "3. Renal artery."
    )
    memo = (
        "1. Sequence of urine flow [2]: Kidneys [0,5] $\\longrightarrow$ Ureters [0,5] $\\longrightarrow$ Urinary bladder [0,5] $\\longrightarrow$ Urethra [0,5].\n"
        "2. Anatomical position rationale [1]: The right lobe of the liver occupies substantial space in the right hypochondriac region, displacing the right kidney slightly inferiorly [1].\n"
        "3. Inflowing blood vessel [1]: Renal artery [1]."
    )
    hints = {
        "tier_1": "Urine starts in kidneys, travels down tubes to bladder, then exits. Liver sits above right kidney.",
        "tier_2": "The sequence is Kidneys -> Ureters -> Bladder -> Urethra. The vessel is the renal artery.",
        "tier_3": "1. Kidneys, Ureters, Bladder, Urethra. 2. Liver sits above right kidney. 3. Renal artery.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "07_urinary_system_macroscopic_organs_anatomical_layout", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["ureter_confused_with_urethra", "kidneys_located_in_pelvic_cavity"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Four organs in correct sequence", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Liver displacement rationale", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Renal artery identified", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_08_kidney_longitudinal_section_cortex_medulla_and_pelvis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_08", seed, 8)
    svg_data = build_kidney_gross_section_svg(seed)

    prompt = (
        "In a coronal longitudinal section of a mammalian kidney, distinct anatomical zones are visible.\n\n"
        "1. Name the outer, dark reddish-brown granular region of the kidney parenchyma.\n"
        "2. Name the inner region composed of 8 to 18 striated, cone-shaped renal pyramids.\n"
        "3. Name the central funnel-shaped chamber that collects urine from the calyces and channels it into the ureter.\n"
        "4. Name the tough, fibrous connective tissue membrane that encloses and protects the exterior of the kidney."
    )
    ans = (
        "1. Renal cortex; "
        "2. Renal medulla; "
        "3. Renal pelvis; "
        "4. Renal capsule (fibrous capsule)."
    )
    memo = (
        "1. Outer granular region [1]: Renal cortex [1].\n"
        "2. Striated inner region [1]: Renal medulla [1].\n"
        "3. Central collecting chamber [1]: Renal pelvis [1].\n"
        "4. Protective outer membrane [1]: Renal capsule / fibrous capsule [1]."
    )
    hints = {
        "tier_1": "Outer is cortex, inner is medulla, funnel is pelvis, outer coat is capsule.",
        "tier_2": "Cortex contains Bowman's capsules; medulla contains pyramids; pelvis empties into ureter.",
        "tier_3": "1. Renal cortex. 2. Renal medulla. 3. Renal pelvis. 4. Renal capsule.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 4,
        "subskill": "08_kidney_longitudinal_section_cortex_medulla_and_pelvis", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["pelvis_confused_with_pyramid", "cortex_located_inside_medulla"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Renal cortex named", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Renal medulla named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Renal pelvis named", "marks": 1, "editable": True},
                {"id": "mp4", "desc": "Renal capsule named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_09_renal_artery_and_renal_vein_blood_composition_comparison(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_09", seed, 9)
    svg_data = build_urinary_system_macroscopic_svg(seed)

    prompt = (
        "Blood enters the kidney via the renal artery and exits via the renal vein.\n\n"
        "Construct a detailed comparison of the chemical composition of blood in the renal artery versus the renal vein for:\n"
        "1. Urea concentration.\n"
        "2. Glucose concentration.\n"
        "3. Oxygen and carbon dioxide content."
    )
    ans = (
        "1. Urea: Much higher in renal artery; significantly lower (cleared) in renal vein; "
        "2. Glucose: Slightly higher in renal artery; slightly lower in renal vein because kidney cells consume glucose for aerobic respiration; "
        "3. Oxygen is high and CO2 is low in renal artery; Oxygen is lower and CO2 is higher in renal vein due to cellular respiration of renal tissue."
    )
    memo = (
        "Composition comparison [5]:\n"
        "1. Urea [2]: High in renal artery (unfiltered systemic blood) [1]; very low in renal vein because approx. 80-90% is filtered into nephrons and excreted in urine [1].\n"
        "2. Glucose [1]: Slightly higher in renal artery than renal vein, because active transport enzymes in renal tubule cells consume glucose to power ATP synthesis [1].\n"
        "3. Respiratory gases [2]: Renal artery carries oxygenated blood ($O_2$ high, $CO_2$ low) [1]; renal vein carries deoxygenated blood ($O_2$ low, $CO_2$ high) following metabolic respiration of living kidney cells [1]."
    )
    hints = {
        "tier_1": "The kidney removes urea. The kidney is also living tissue that respires glucose and oxygen.",
        "tier_2": "Renal vein has less urea, slightly less glucose, less oxygen, and more CO2.",
        "tier_3": "1. Urea: high in artery, low in vein. 2. Glucose: slightly lower in vein (used for respiration). 3. Artery high O2/low CO2; vein low O2/high CO2.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "09_renal_artery_and_renal_vein_blood_composition_comparison", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["renal_vein_contains_zero_urea", "glucose_excreted_in_healthy_urine"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Urea difference explained", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Glucose difference due to metabolic consumption explained", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Oxygen and carbon dioxide exchange explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_10_ureters_peristaltic_urine_propulsion_to_urinary_bladder(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_10", seed, 10)
    svg_data = build_urinary_system_macroscopic_svg(seed)

    prompt = (
        "Urine produced continuously in the kidneys is transported to the urinary bladder via the ureters.\n\n"
        "1. Describe the physiological mechanism by which urine travels down the ureters against gravity (e.g. when lying flat).\n"
        "2. Name the muscle tissue in the ureter walls responsible for this active propulsion.\n"
        "3. Explain how the anatomical entry angle of the ureters into the bladder wall prevents the backflow (reflux) of urine into the kidneys during bladder contraction."
    )
    ans = (
        "1. Peristalsis (rhythmic contractions of muscular walls); "
        "2. Smooth muscle (inner longitudinal and outer circular smooth muscle layers); "
        "3. Ureters pierce the bladder wall obliquely; as the bladder fills and contracts, internal bladder pressure compresses the ureter walls shut like physiological one-way valves, preventing vesicoureteral reflux."
    )
    memo = (
        "1. Propulsion mechanism [1]: Peristalsis / peristaltic waves of contraction [1].\n"
        "2. Responsible tissue [1]: Smooth muscle / involuntary visceral muscle [1].\n"
        "3. Anti-reflux valve mechanism [2]:\n"
        "   - Ureters enter the posterior base of the bladder at an oblique / diagonal angle through the muscular bladder wall [1].\n"
        "   - When intravesical pressure rises during urine accumulation or micturition, the detrusor muscle compresses the terminal ureter lumens closed, preventing retrograde flow back to the kidneys [1]."
    )
    hints = {
        "tier_1": "Urine doesn't just flow by gravity; smooth muscle uses peristalsis.",
        "tier_2": "The ureters enter at an angle so filling the bladder pinches them shut.",
        "tier_3": "1. Peristalsis. 2. Smooth muscle. 3. Oblique angle entry creates a one-way flap valve when bladder expands.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "10_ureters_peristaltic_urine_propulsion_to_urinary_bladder", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["urine_travels_by_gravity_alone", "ureters_contain_skeletal_muscle"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Peristalsis identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Smooth muscle named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Oblique entry anti-reflux valve explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_11_urinary_bladder_transitional_epithelium_and_detrusor_muscle(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_11", seed, 11)
    svg_data = build_urinary_system_macroscopic_svg(seed)

    prompt = (
        "The urinary bladder is a hollow, distensible muscular sac located in the pelvic cavity.\n\n"
        "1. Name the specialized type of stratified epithelium lining the interior lumen of the urinary bladder.\n"
        "2. Explain how the histological structure of this epithelium allows the bladder to accommodate large volumes of urine without tearing.\n"
        "3. Name the three-layered smooth muscle coat of the bladder wall that contracts forcefully during urination."
    )
    ans = (
        "1. Transitional epithelium (urothelium); "
        "2. The epithelial cells can slide past one another and stretch, changing from rounded dome-shaped cells when empty to flattened squamous-like cells when full, providing great elasticity and an impermeable barrier to toxic urine; "
        "3. Detrusor muscle."
    )
    memo = (
        "1. Epithelial lining [1]: Transitional epithelium / urothelium [1].\n"
        "2. Structural adaptation for distension [2]: In an empty bladder, transitional epithelial cells are multiple layers thick and dome-shaped [1]; as urine accumulates, cells stretch, slide past each other, and flatten into thin squamous layers, allowing huge volumetric expansion without leaking or tearing [1].\n"
        "3. Muscular coat [1]: Detrusor muscle [1]."
    )
    hints = {
        "tier_1": "Transitional epithelium changes shape from dome to flat. Detrusor is the muscle.",
        "tier_2": "Urothelium / transitional epithelium stretches. The bladder wall muscle is the detrusor.",
        "tier_3": "1. Transitional epithelium. 2. Cells flatten and slide to accommodate volume without tearing. 3. Detrusor muscle.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "11_urinary_bladder_transitional_epithelium_and_detrusor_muscle", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["bladder_lined_with_simple_columnar", "bladder_empties_by_gravity"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Transitional epithelium named", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Cell flattening and distensibility adaptation explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Detrusor muscle named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_12_urethra_anatomy_and_internal_external_sphincter_reflexes(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_12", seed, 12)
    svg_data = build_urinary_system_macroscopic_svg(seed)

    prompt = (
        "Urination (micturition) is controlled by dual muscular sphincters located at the base of the bladder and urethra.\n\n"
        "1. Distinguish between the **internal urethral sphincter** and the **external urethral sphincter** in terms of muscle type and nervous control.\n"
        "2. State why females are anatomically much more susceptible to urinary tract infections (cystitis) than males."
    )
    ans = (
        "1. Internal sphincter: Smooth muscle, under involuntary autonomic nervous control; External sphincter: Skeletal muscle, under voluntary somatic nervous control; "
        "2. The female urethra is much shorter (approx. 4 cm vs 20 cm in males) and its external orifice is located closer to the anal opening, allowing bacteria (like E. coli) to ascend rapidly into the bladder."
    )
    memo = (
        "1. Sphincter comparison [3]:\n"
        "   - **Internal urethral sphincter**: Involuntary smooth muscle [1], regulated by the autonomic nervous system (parasympathetic relaxes, sympathetic contracts) [0,5].\n"
        "   - **External urethral sphincter**: Voluntary skeletal muscle [1], regulated by the somatic nervous system (pudendal nerve), allowing conscious control over micturition [0,5].\n"
        "2. Female UTI susceptibility [2]:\n"
        "   - The female urethra is significantly shorter (3-4 cm) compared to males (approx. 20 cm) [1].\n"
        "   - The external urethral orifice is in close anatomical proximity to the anus, allowing fecal coliform bacteria to enter and ascend into the bladder easily [1]."
    )
    hints = {
        "tier_1": "Internal is involuntary smooth muscle; external is voluntary skeletal muscle. Short urethra = more infections.",
        "tier_2": "Voluntary control is via the external sphincter. Female urethra is only ~4cm long.",
        "tier_3": "1. Internal: involuntary smooth muscle; External: voluntary skeletal muscle. 2. Shorter female urethra closer to anus.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "12_urethra_anatomy_and_internal_external_sphincter_reflexes", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["both_sphincters_are_voluntary", "urethra_same_length_in_males_and_females"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Internal sphincter muscle type and control", "marks": 1.5, "editable": True},
                {"id": "mp2", "desc": "External sphincter muscle type and control", "marks": 1.5, "editable": True},
                {"id": "mp3", "desc": "Female UTI anatomical explanation", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_13_nephron_as_structural_and_functional_unit_of_kidney(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_13", seed, 13)
    spec = build_curated_nephron_plate_spec(seed, "glomerulus")
    pin = spec["target_pin"]

    prompt = (
        f"In the provided microscopic diagram of a human nephron, **Pin {pin}** indicates a key component of the renal corpuscle.\n\n"
        f"1. Identify the anatomical structure marked by **Pin {pin}**.\n"
        "2. State the approximate number of microscopic nephrons present in each healthy human kidney.\n"
        "3. Name the TWO fundamental parts into which every single nephron is divided."
    )
    ans = (
        f"1. {spec['target_name']}; "
        "2. Approximately 1 million (1 000 000) nephrons per kidney; "
        "3. Renal corpuscle (Malpighian body) and Renal tubule."
    )
    memo = (
        f"1. Identified structure [1]: {spec['target_name']} [1].\n"
        "2. Nephron population [1]: Approximately 1 000 000 (1 million) nephrons per kidney [1] (accept 800 000 - 1 200 000).\n"
        "3. Two fundamental divisions [2]: Renal corpuscle / Malpighian body (Bowman's capsule + glomerulus) [1] and the Renal tubule (PCT, Loop of Henle, DCT) [1]."
    )
    hints = {
        "tier_1": f"Pin {pin} points to the glomerulus capillary bed in the cortex.",
        "tier_2": "Each kidney has about 1 million nephrons, split into corpuscle and tubule.",
        "tier_3": f"1. {spec['target_name']}. 2. 1 million nephrons. 3. Renal corpuscle and renal tubule.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "13_nephron_as_structural_and_functional_unit_of_kidney", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["nephron_confused_with_neuron", "collecting_duct_counted_as_nephron_proper"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Glomerulus identified from pin", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "1 million nephrons per kidney stated", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Renal corpuscle and renal tubule named", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_14_renal_corpuscle_malpighian_body_anatomical_composition(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_14", seed, 14)
    spec = build_curated_nephron_plate_spec(seed, "bowmans_capsule")
    pin = spec["target_pin"]

    prompt = (
        f"In the high-resolution anatomical plate of the nephron, **Pin {pin}** marks an essential component of the Malpighian body.\n\n"
        f"1. Identify the structure indicated by **Pin {pin}**.\n"
        f"2. Name the other anatomical structure that, together with **Pin {pin}**, forms the complete renal corpuscle (Malpighian body).\n"
        "3. In which specific macroscopic zone of the kidney (cortex or medulla) are all renal corpuscles exclusively located?"
    )
    ans = (
        f"1. {spec['target_name']}; "
        "2. Glomerulus (capillary knot); "
        "3. Renal cortex."
    )
    memo = (
        f"1. Identified structure [1]: {spec['target_name']} [1].\n"
        "2. Paired structure [1]: Glomerulus (glomerular capillary knot) [1].\n"
        "3. Macroscopic location [1]: Renal cortex [1] (all Malpighian bodies are exclusively cortical, giving the cortex its granular appearance)."
    )
    hints = {
        "tier_1": f"Pin {pin} points to the cup-shaped Bowman's capsule.",
        "tier_2": "Bowman's capsule + glomerulus = renal corpuscle. They only exist in the cortex.",
        "tier_3": f"1. {spec['target_name']}. 2. Glomerulus. 3. Renal cortex.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 4,
        "subskill": "14_renal_corpuscle_malpighian_body_anatomical_composition", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 3,
        "hints": hints, "misconception_tags": ["corpuscles_located_in_medulla", "glomerulus_separate_from_corpuscle"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 3,
            "marking_points": [
                {"id": "mp1", "desc": "Bowman's capsule identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Glomerulus named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Renal cortex location stated", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_15_bowmans_capsule_double_walled_cup_and_capsular_space(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_15", seed, 15)
    spec = build_curated_nephron_plate_spec(seed, "bowmans_capsule")
    pin = spec["target_pin"]

    prompt = (
        f"Observe **Pin {pin}** pointing to Bowman's capsule on the master nephron plate.\n\n"
        "1. Describe the double-walled histology of Bowman's capsule (outer parietal layer vs inner visceral layer).\n"
        "2. Name the fluid that directly collects inside the capsular space between these two epithelial layers during ultrafiltration.\n"
        "3. Into which specific renal tubule does this collected fluid flow immediately upon exiting the capsular space?"
    )
    ans = (
        "1. Outer parietal layer consists of simple squamous epithelium; inner visceral layer consists of specialized podocyte cells with foot processes enveloping the glomerular capillaries; "
        "2. Glomerular filtrate; "
        "3. Proximal convoluted tubule (PCT)."
    )
    memo = (
        "1. Double-walled histology [2]: Outer parietal layer is simple squamous epithelium forming the structural wall [1]; inner visceral layer contains specialized podocyte cells whose pedicels closely wrap around the glomerular capillaries [1].\n"
        "2. Collected fluid [1]: Glomerular filtrate [1].\n"
        "3. Destination tubule [1]: Proximal convoluted tubule (PCT) [1]."
    )
    hints = {
        "tier_1": "Inner layer has podocytes; outer is simple squamous. Fluid is glomerular filtrate.",
        "tier_2": "The space collects glomerular filtrate, which leaves through the proximal convoluted tubule.",
        "tier_3": "1. Outer simple squamous; inner podocytes. 2. Glomerular filtrate. 3. Proximal convoluted tubule.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "15_bowmans_capsule_double_walled_cup_and_capsular_space", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["filtrate_called_urine_prematurely", "capsule_composed_of_ciliated_cells"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Parietal and visceral podocyte layers distinguished", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Glomerular filtrate named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Proximal convoluted tubule named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_16_glomerulus_capillary_knot_and_fenestrated_endothelium(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_16", seed, 16)
    spec = build_curated_nephron_plate_spec(seed, "glomerulus")
    pin = spec["target_pin"]

    prompt = (
        f"In the nephron diagram, **Pin {pin}** designates the glomerulus.\n\n"
        "1. Identify the type of blood vessel that constitutes the glomerulus.\n"
        "2. State TWO distinctive structural features of glomerular capillaries that make them 100 to 1000 times more permeable than ordinary systemic capillaries.\n"
        "3. Name the blood components that are strictly retained within the glomerular capillaries and prevented from entering the filtrate."
    )
    ans = (
        "1. Fenestrated capillary network (capillaries); "
        "2. Endothelial cells possess thousands of microscopic pores (fenestrations) and are subjected to high hydrostatic blood pressure; "
        "3. Blood cells (erythrocytes, leucocytes, platelets) and large plasma proteins (albumin, globulin, fibrinogen)."
    )
    memo = (
        "1. Vessel type [1]: Fenestrated capillaries / capillary network [1].\n"
        "2. High permeability adaptations [2]:\n"
        "   - Endothelium has numerous large pores / fenestrations (70-100 nm wide) [1].\n"
        "   - Abnormally high hydrostatic pressure inside capillaries forces rapid fluid movement [1].\n"
        "3. Retained blood components [2]: Blood cells (red cells, white cells, platelets) [1] and large plasma proteins (such as albumin and globulin) [1]."
    )
    hints = {
        "tier_1": "Glomerulus is a capillary knot with pores (fenestrations). Large proteins and cells cannot fit through.",
        "tier_2": "Fenestrations let water and small solutes pass. Red blood cells and albumin stay behind.",
        "tier_3": "1. Fenestrated capillaries. 2. Pores (fenestrations) + high pressure. 3. Blood cells and large plasma proteins.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "16_glomerulus_capillary_knot_and_fenestrated_endothelium", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["glomerulus_is_an_artery", "plasma_proteins_filter_freely"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Fenestrated capillaries identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Two permeability adaptations stated", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Retained cells and plasma proteins named", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_17_afferent_versus_efferent_arteriole_diameter_disparity(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_17", seed, 17)
    spec = build_curated_nephron_plate_spec(seed, "afferent_arteriole")
    pin = spec["target_pin"]

    prompt = (
        f"In the nephron plate, **Pin {pin}** marks the arteriole bringing blood into the glomerulus.\n\n"
        f"1. Identify the arteriole indicated by **Pin {pin}** and compare its internal lumen diameter to that of the efferent arteriole.\n"
        "2. Explain the physical consequence of this lumen diameter disparity on the blood pressure within the glomerular capillaries.\n"
        "3. State why this specific pressure is essential for the process of ultrafiltration."
    )
    ans = (
        f"1. {spec['target_name']}; the afferent arteriole has a significantly wider lumen diameter than the narrower efferent arteriole; "
        "2. Blood enters the glomerulus easily through the wide inlet but encounters high resistance leaving through the narrow outlet, creating high hydrostatic blood pressure (approx. 60 mmHg); "
        "3. High hydrostatic pressure is needed to overcome the opposing blood colloid osmotic pressure and capsular hydrostatic pressure, forcing water and small solutes through the filtration barrier."
    )
    memo = (
        f"1. Arteriole identification and diameter comparison [2]: {spec['target_name']} [1]; it has a wider lumen diameter compared to the narrower efferent arteriole [1].\n"
        "2. High hydrostatic pressure generation [2]: Blood enters the capillary knot faster than it can escape through the narrow efferent vessel [1]; this bottleneck creates an unusually high hydrostatic blood pressure (approx. 55-60 mmHg) [1].\n"
        "3. Requirement for ultrafiltration [1]: This pressure provides the driving force that overcomes opposing colloid osmotic and capsular hydrostatic pressures to force fluid out of blood into the capsular space [1]."
    )
    hints = {
        "tier_1": "Afferent is wide; efferent is narrow. Wide inlet + narrow outlet = high pressure.",
        "tier_2": "The bottleneck creates ~60 mmHg pressure, forcing fluid out of the blood.",
        "tier_3": f"1. {spec['target_name']} (wider than efferent). 2. Bottleneck creates high hydrostatic pressure (~60 mmHg). 3. Drives ultrafiltration against opposing pressures.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "17_afferent_versus_efferent_arteriole_diameter_disparity", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["efferent_arteriole_is_wider", "vein_exits_the_glomerulus"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Afferent arteriole and wider diameter identified", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Bottleneck hydrostatic pressure mechanism explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Starling force driving ultrafiltration explained", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_18_podocytes_pedicels_and_ultrafiltration_slits(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_18", seed, 18)
    spec = build_curated_nephron_plate_spec(seed, "efferent_arteriole")
    pin = spec["target_pin"]

    prompt = (
        "The visceral layer of Bowman's capsule is composed of specialized cells termed podocytes that wrap around the glomerular capillaries.\n\n"
        "1. Describe the morphological structure of a podocyte (cell body, primary processes, and pedicels).\n"
        "2. Name the narrow gaps formed between interdigitating pedicels through which filtrate must pass.\n"
        "3. Name the negatively charged acellular membrane sandwiched between the capillary endothelium and the podocytes that repels plasma proteins."
    )
    ans = (
        "1. Podocytes have an octopus-like cell body extending primary processes that branch into thousands of tiny foot-like projections called pedicels that interdigitate around capillaries; "
        "2. Filtration slits (slit pores); "
        "3. Glomerular basement membrane (basal lamina)."
    )
    memo = (
        "1. Podocyte morphology [2]: Specialized octopus-shaped epithelial cells [1] with radiating primary arms that terminate in intricate, interlocking foot processes (pedicels) wrapping around capillary loops [1].\n"
        "2. Intercellular gaps [1]: Filtration slits / slit pores [1].\n"
        "3. Sieve membrane [1]: Glomerular basement membrane (basal lamina) [1] (rich in negatively charged glycoproteins that electrostatically repel anionic albumin)."
    )
    hints = {
        "tier_1": "Podocytes have foot-like pedicels with filtration slits. The membrane between is the basement membrane.",
        "tier_2": "Pedicels leave filtration slits. The basement membrane has negative charges repelling proteins.",
        "tier_3": "1. Cell body with interlocking foot processes (pedicels). 2. Filtration slits. 3. Glomerular basement membrane.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "18_podocytes_pedicels_and_ultrafiltration_slits", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["podocytes_are_blood_cells", "basement_membrane_permeable_to_albumin"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Podocyte and pedicel morphology described", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Filtration slits named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Glomerular basement membrane named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_19_proximal_convoluted_tubule_microvilli_and_mitochondria(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_19", seed, 19)
    spec = build_curated_nephron_plate_spec(seed, "proximal_convoluted_tubule")
    pin = spec["target_pin"]

    prompt = (
        f"In the nephron master plate, **Pin {pin}** marks the proximal convoluted tubule (PCT).\n\n"
        f"1. Identify the tubule indicated by **Pin {pin}**.\n"
        "2. Describe TWO cytological adaptations of the simple cuboidal epithelial cells lining this tubule that enable intense active reabsorption.\n"
        "3. State the percentage of filtered glucose that is reabsorbed from this tubule in a healthy individual."
    )
    ans = (
        f"1. {spec['target_name']}; "
        "2. 1. A dense luminal brush border of microvilli that vastly increases surface area for transport proteins; 2. Abundant mitochondria to produce large quantities of ATP for active transport pumps; "
        "3. 100% (all filtered glucose is reabsorbed)."
    )
    memo = (
        f"1. Tubule identification [1]: {spec['target_name']} [1].\n"
        "2. Cytological adaptations [2]:\n"
        "   - Apical membrane is densely folded into a microvilli brush border, vastly expanding surface area for carrier proteins and cotransporters [1].\n"
        "   - Cytoplasm is packed with numerous large mitochondria to generate ATP required for active sodium-potassium pumps ($Na^+/K^+$ ATPase) [1].\n"
        "3. Glucose reabsorption percentage [1]: 100% [1] (completely reabsorbed via sodium-glucose secondary active cotransporters)."
    )
    hints = {
        "tier_1": f"Pin {pin} is the PCT. It has microvilli for surface area and mitochondria for ATP.",
        "tier_2": "Healthy kidneys reabsorb 100% of glucose in the PCT.",
        "tier_3": f"1. {spec['target_name']}. 2. Microvilli brush border (surface area) + abundant mitochondria (ATP). 3. 100%.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "19_proximal_convoluted_tubule_microvilli_and_mitochondria", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["glucose_partially_excreted_normally", "pct_cells_lack_mitochondria"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "PCT identified from pin", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Microvilli and mitochondria adaptations explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "100% glucose reabsorption stated", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_20_loop_of_henle_hairpin_countercurrent_descending_limb(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_20", seed, 20)
    spec = build_curated_nephron_plate_spec(seed, "loop_of_henle")
    pin = spec["target_pin"]

    prompt = (
        f"Observe **Pin {pin}** marking the Loop of Henle extending deep into the kidney.\n\n"
        f"1. Identify the anatomical structure designated by **Pin {pin}**.\n"
        "2. Describe the differential permeability of the **descending limb** of the Loop of Henle to water versus mineral salts (NaCl).\n"
        "3. Explain what happens to the osmolarity (concentration) of the tubular filtrate as it flows down towards the hairpin bend of the loop."
    )
    ans = (
        f"1. {spec['target_name']}; "
        "2. The descending limb is highly permeable to water (via aquaporins) but virtually impermeable to sodium chloride and other solutes; "
        "3. Water leaves the tubule by osmosis into the hypertonic medullary interstitial fluid, causing the tubular filtrate to become increasingly concentrated (hypertonic), reaching up to 1200 mOsm/L at the bend."
    )
    memo = (
        f"1. Structure identified [1]: {spec['target_name']} [1].\n"
        "2. Descending limb permeability [2]: Highly permeable to water [1]; impermeable to sodium chloride ($NaCl$) and urea [1].\n"
        "3. Tubular concentration change [2]: Water is progressively drawn out by osmosis into the hypertonic medullary tissue [1]; because solutes remain inside, the filtrate becomes progressively hypertonic (concentrated) as it approaches the hairpin bend [1]."
    )
    hints = {
        "tier_1": f"Pin {pin} is the Loop of Henle. Descending limb lets water out, so filtrate concentrates.",
        "tier_2": "Descending limb is permeable to water but not salt. Osmolarity rises up to 1200 mOsm/L.",
        "tier_3": f"1. {spec['target_name']}. 2. Permeable to water, impermeable to salt. 3. Water leaves by osmosis, so filtrate becomes concentrated/hypertonic.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "20_loop_of_henle_hairpin_countercurrent_descending_limb", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["descending_limb_pumps_salt", "filtrate_dilutes_in_descending_limb"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Loop of Henle identified from pin", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Descending limb permeability to water and impermeability to salt", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Filtrate concentration increase explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_21_loop_of_henle_ascending_limb_active_salt_pumping(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_21", seed, 21)
    spec = build_curated_nephron_plate_spec(seed, "loop_of_henle")
    pin = spec["target_pin"]

    prompt = (
        f"Continuing along the Loop of Henle marked by **Pin {pin}**, tubular filtrate ascends towards the cortex.\n\n"
        "1. Describe the permeability of the thick **ascending limb** of the Loop of Henle to water.\n"
        "2. Explain how sodium and chloride ions are transported out of the thick ascending limb into the surrounding medullary interstitium.\n"
        "3. State the physiological consequence of this salt transport on the osmolarity of the fluid entering the distal convoluted tubule."
    )
    ans = (
        "1. Impermeable to water; "
        "2. Sodium (Na+) and chloride (Cl-) ions are actively pumped out of the tubule lumen into the medullary interstitium by active transport (Na+-K+-2Cl- cotransporters); "
        "3. Because salt leaves while water cannot follow, the tubular fluid becomes diluted (hypotonic, ~100 mOsm/L) by the time it reaches the distal convoluted tubule."
    )
    memo = (
        "1. Water permeability [1]: The thick ascending limb is completely impermeable to water [1].\n"
        "2. Salt transport mechanism [2]: Sodium ($Na^+$) and chloride ($Cl^-$) ions are actively transported / pumped out of the tubular lumen into the interstitial fluid [1] using ATP-driven active transport [1].\n"
        "3. Consequence on tubular fluid [2]: Solutes leave while water is trapped inside [1]; this causes the fluid entering the DCT to become dilute / hypotonic (approx. 100 mOsm/L) [1]."
    )
    hints = {
        "tier_1": "Ascending limb is water-tight and pumps salt out, making the fluid inside dilute.",
        "tier_2": "Salt is actively pumped into medulla, creating the medullary osmotic gradient. Fluid inside becomes hypotonic.",
        "tier_3": "1. Impermeable to water. 2. Active transport of Na+ and Cl- out into interstitium. 3. Fluid becomes dilute / hypotonic.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "21_loop_of_henle_ascending_limb_active_salt_pumping", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["ascending_limb_is_permeable_to_water", "salt_moves_only_by_passive_diffusion"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Ascending limb water impermeability stated", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Active transport of Na+ and Cl- explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Hypotonic dilution of tubular fluid explained", "marks": 2, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_22_distal_convoluted_tubule_cortex_location_and_structure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_22", seed, 22)
    spec = build_curated_nephron_plate_spec(seed, "distal_convoluted_tubule")
    pin = spec["target_pin"]

    prompt = (
        f"In the nephron master plate, **Pin {pin}** indicates the distal convoluted tubule (DCT).\n\n"
        f"1. Identify the tubule indicated by **Pin {pin}** and state its macroscopic location (cortex or medulla).\n"
        "2. Contrast the luminal surface of DCT epithelial cells with that of the proximal convoluted tubule (PCT).\n"
        "3. Name the mineralocorticoid hormone secreted by the adrenal cortex that acts on the DCT to regulate sodium reabsorption."
    )
    ans = (
        f"1. {spec['target_name']}; located in the renal cortex; "
        "2. DCT epithelial cells have few, short, sparse microvilli and lack the dense brush border seen in the PCT, because bulk nutrient reabsorption has already occurred; "
        "3. Aldosterone."
    )
    memo = (
        f"1. Tubule and location [2]: {spec['target_name']} [1]; located in the renal cortex [1].\n"
        "2. Luminal comparison with PCT [1]: DCT cells possess very few, short microvilli (no dense brush border), giving the lumen a wider, clearer appearance under microscopy [1].\n"
        "3. Regulatory adrenal hormone [1]: Aldosterone [1]."
    )
    hints = {
        "tier_1": f"Pin {pin} points to the DCT in the cortex. Aldosterone acts on it.",
        "tier_2": "DCT lacks the dense brush border of the PCT. Aldosterone stimulates Na+ uptake.",
        "tier_3": f"1. {spec['target_name']} in renal cortex. 2. Few microvilli (no brush border). 3. Aldosterone.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "22_distal_convoluted_tubule_cortex_location_and_structure", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["dct_located_in_medulla", "aldosterone_acts_on_loop_of_henle"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "DCT and cortex location identified", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Sparse microvilli contrasted with PCT", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Aldosterone hormone named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_23_collecting_duct_medullary_pathway_to_renal_papilla(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_23", seed, 23)
    spec = build_curated_nephron_plate_spec(seed, "collecting_duct")
    pin = spec["target_pin"]

    prompt = (
        f"In the nephron master plate, **Pin {pin}** marks a large collecting duct receiving filtrate from multiple nephrons.\n\n"
        f"1. Identify the anatomical structure indicated by **Pin {pin}**.\n"
        "2. Trace the pathway of fluid exiting the base of the collecting duct until it enters the ureter.\n"
        "3. Name the pituitary hormone that regulates the insertion of aquaporin water channels into the membranes of this duct."
    )
    ans = (
        f"1. {spec['target_name']}; "
        "2. Collecting duct -> Renal papilla (tip of medullary pyramid) -> Minor calyx -> Major calyx -> Renal pelvis -> Ureter; "
        "3. Anti-diuretic hormone (ADH / Vasopressin)."
    )
    memo = (
        f"1. Structure identified [1]: {spec['target_name']} [1].\n"
        "2. Anatomical pathway [2]: Fluid passes from collecting duct into renal papilla [0,5] $\\longrightarrow$ calyces (minor/major) [0,5] $\\longrightarrow$ renal pelvis [0,5] $\\longrightarrow$ ureter [0,5].\n"
        "3. Regulatory hormone [1]: Anti-diuretic hormone (ADH) / Vasopressin [1]."
    )
    hints = {
        "tier_1": f"Pin {pin} is the collecting duct. ADH controls its water channels.",
        "tier_2": "Urine exits collecting duct into papilla, calyx, renal pelvis, then ureter.",
        "tier_3": f"1. {spec['target_name']}. 2. Papilla -> Calyx -> Renal pelvis -> Ureter. 3. ADH (Anti-diuretic hormone).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "23_collecting_duct_medullary_pathway_to_renal_papilla", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints, "misconception_tags": ["collecting_duct_part_of_single_nephron", "adh_produced_by_adrenal_cortex"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Collecting duct identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Pathway to ureter traced in order", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "ADH / Vasopressin named", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_24_cortical_versus_juxtamedullary_nephrons_medullary_depth(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_24", seed, 24)
    spec = build_curated_nephron_plate_spec(seed, "loop_of_henle")
    pin = spec["target_pin"]

    prompt = (
        f"Observe the Loop of Henle marked by **Pin {pin}**.\n\n"
        "1. Distinguish between **cortical nephrons** and **juxtamedullary nephrons** based on the depth to which their loops penetrate the kidney.\n"
        "2. Explain why desert mammals (such as the kangaroo rat) possess almost exclusively juxtamedullary nephrons with extremely long Loops of Henle.\n"
        "3. State the approximate percentage of nephrons in the human kidney that are juxtamedullary."
    )
    ans = (
        "1. Cortical nephrons have short Loops of Henle that only penetrate the outer medulla, whereas juxtamedullary nephrons have long Loops of Henle that extend deep into the inner medulla; "
        "2. Extremely long Loops of Henle establish a much steeper medullary osmotic gradient, allowing maximum water reabsorption by osmosis from collecting ducts to produce highly concentrated, hypertonic urine, conserving precious body water; "
        "3. Approximately 15% (15% to 20%)."
    )
    memo = (
        "1. Structural distinction [2]: Cortical nephrons (~85%) have corpuscles in outer cortex and short loops dipping only into outer medulla [1]; juxtamedullary nephrons (~15%) have corpuscles near corticomedullary junction with very long loops plunging deep into inner medulla [1].\n"
        "2. Desert adaptation [2]:\n"
        "   - Longer loops provide an extensive countercurrent multiplier system that establishes an extraordinarily hypertonic medullary osmotic gradient [1].\n"
        "   - This enables maximum osmotic reabsorption of water from collecting ducts, producing hyper-concentrated urine to prevent dehydration in arid habitats [1].\n"
        "3. Human percentage [1]: Approx. 15% [1] (accept 15% - 20%)."
    )
    hints = {
        "tier_1": "Cortical = short loops; Juxtamedullary = long loops deep in medulla. Long loops save water in deserts.",
        "tier_2": "Longer loops build a stronger salt gradient in medulla, pulling more water back into blood.",
        "tier_3": "1. Cortical have short loops; juxtamedullary have long loops deep in medulla. 2. Stronger osmotic gradient saves water. 3. ~15%.",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "24_cortical_versus_juxtamedullary_nephrons_medullary_depth", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["all_nephrons_have_equal_length_loops", "cortical_nephrons_produce_concentrated_urine"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Cortical vs juxtamedullary depth distinguished", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Desert adaptation for hypertonic urine explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Human percentage stated (approx 15%)", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_25_ultrafiltration_high_hydrostatic_pressure_generation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_excr_25", seed, 25)
    spec = build_curated_nephron_plate_spec(seed, "afferent_arteriole")
    pin = spec["target_pin"]

    prompt = (
        f"Ultrafiltration begins at the vascular junction indicated by **Pin {pin}** on the nephron plate.\n\n"
        "1. Define the physiological process of ultrafiltration.\n"
        "2. Explain why ultrafiltration is classified as a non-selective mechanical filtration process.\n"
        "3. State what chemical property exclusively determines whether a solute present in blood plasma will pass into the glomerular filtrate."
    )
    ans = (
        "1. Ultrafiltration is the non-selective filtration of blood plasma under high hydrostatic pressure across the glomerular-capsular filtration barrier into Bowman's capsule; "
        "2. Non-selective because all molecules smaller than the pores filter through purely by size, regardless of whether they are essential nutrients (glucose, amino acids) or harmful metabolic wastes (urea); "
        "3. Molecular size (molecular weight / diameter, typically solutes < 68 000 Da or < 4 nm) and electrical charge (negatively charged molecules are repelled)."
    )
    memo = (
        "1. Ultrafiltration definition [2]: Filtration of blood plasma under high hydrostatic pressure [1] across the fenestrated glomerular membrane and podocyte filtration slits into Bowman's capsule space [1].\n"
        "2. Non-selective rationale [2]: The process separates solutes mechanically based on size rather than biological value [1]; both toxic wastes (urea) and valuable nutrients (glucose, amino acids, vitamins) are forced into the filtrate [1].\n"
        "3. Determinant property [1]: Molecular size / diameter / molecular mass [1] (molecules with mass < 68 000 Da filter freely; accept electrical charge)."
    )
    hints = {
        "tier_1": "Ultrafiltration is filtration under high pressure. It is non-selective because it filters by size.",
        "tier_2": "Useful things like glucose filter through along with wastes like urea because both are small.",
        "tier_3": "1. High-pressure filtration into Bowman's capsule. 2. Filters by size, not biological usefulness. 3. Molecular size (molecular mass < 68 kDa).",
    }
    return {
        "id": qid, "question_id": qid, "term": 3, "caps_weight_percent": 15, "suggested_duration_mins": 5,
        "subskill": "25_ultrafiltration_high_hydrostatic_pressure_generation", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints, "misconception_tags": ["ultrafiltration_selectively_filters_only_waste", "proteins_filter_through_normally"],
        "diagram_spec": spec,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Ultrafiltration defined accurately", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Non-selective nature based on size explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Molecular size named as determinant", "marks": 1, "editable": True},
            ],
            "deductions": [], "carry_forward_rule": "consequential_accuracy",
        },
    }
