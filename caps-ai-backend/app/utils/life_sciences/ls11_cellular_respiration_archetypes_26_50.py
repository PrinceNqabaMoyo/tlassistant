"""Grade 11 Life Sciences: Cellular Respiration Archetypes 26 to 50.
Covers fermentation, biotechnology, respirometers, limewater, and vacuum flask heat release.
Zero _subskill_N shims. Strictly complies with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_cellular_respiration_common import (
    _fmt_sa,
    _make_id,
    build_aerobic_pathway_overview_svg,
    build_anaerobic_yeast_paraffin_apparatus_svg,
    build_carbon_dioxide_limewater_apparatus_svg,
    build_fermentation_comparison_svg,
    build_respiration_temperature_curve_svg,
    build_respirometer_germinating_seeds_svg,
    build_vacuum_thermos_heat_release_svg,
)

# =============================================================================
# ARCHETYPES 26 - 50
# =============================================================================

def build_26_muscle_fatigue_cramping_and_lactic_acid_accumulation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_26", seed, 26)
    svg_data = build_fermentation_comparison_svg(seed, fermentation_type="lactic")

    athlete_types = ["sprinter running a 400 m sprint", "swimmer in an intense 200 m butterfly race", "rugby player sustaining a high-speed breakaway run"]
    rng = random.Random(seed)
    scenario = rng.choice(athlete_types)

    prompt = (
        f"During intense athletic exertion, such as a {scenario}, the circulatory system cannot deliver oxygen to skeletal muscle cells quickly enough to meet the high demand for ATP.\n\n"
        "1. Name the biochemical process that skeletal muscle cells utilize to generate ATP under these hypoxic conditions.\n"
        "2. Identify the organic end product that accumulates in skeletal muscle tissue as a consequence of this pathway.\n"
        "3. Explain why the accumulation of this organic product causes acute muscle fatigue and cramping."
    )
    ans = (
        "1. Lactic acid fermentation (anaerobic respiration); "
        "2. Lactic acid (lactate); "
        "3. Lactic acid dissociates releasing hydrogen ions (H+), lowering intracellular muscle pH, which inhibits key glycolytic enzymes and interferes with muscle contractile proteins (actin-myosin cross-bridges)."
    )
    memo = (
        "1. Pathway name [1]: Lactic acid fermentation / anaerobic respiration in animal tissue [1].\n"
        "2. Accumulating organic end product [1]: Lactic acid / lactate [1].\n"
        "3. Physiological mechanism of muscle fatigue [3]:\n"
        "   - Lactic acid dissociates, causing intracellular accumulation of $H^+$ ions and a drop in cellular pH (acidosis) [1].\n"
        "   - The acidic environment alters enzyme conformation, decreasing the activity of metabolic enzymes like phosphofructokinase [1].\n"
        "   - Acidosis also disrupts calcium ion binding to troponin, impairing actin-myosin cross-bridge cycling and inducing muscle fatigue and painful cramps [1]."
    )
    hints = {
        "tier_1": "Under low oxygen, muscles break down pyruvate anaerobically.",
        "tier_2": "The product is an acid that lowers muscle cell pH.",
        "tier_3": "1. Lactic acid fermentation. 2. Lactic acid. 3. Acid lowers pH, inhibiting enzymes and cross-bridge cycling.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "26_muscle_fatigue_cramping_and_lactic_acid_accumulation", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["lactic_acid_causes_permanent_damage", "confused_lactic_acid_with_ethanol"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Lactic acid fermentation identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Lactic acid named as end product", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Mechanism of fatigue: pH drop and enzyme/contractile inhibition", "marks": 3, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_27_oxygen_debt_recovery_and_hepatic_gluconeogenesis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_27", seed, 27)
    svg_data = build_fermentation_comparison_svg(seed, fermentation_type="lactic")

    rng = random.Random(seed)
    recovery_mins = rng.choice([8, 10, 12, 15])

    prompt = (
        f"Following an all-out 400 m sprint, an athlete continues to breathe heavily and deeply for approximately {recovery_mins} minutes, even while resting motionless on the track.\n\n"
        "1. State the physiological term used to describe this additional volume of oxygen consumed post-exercise.\n"
        "2. Name the organ to which accumulated lactic acid is transported via the bloodstream for processing.\n"
        "3. Describe the metabolic fate of lactic acid in this organ once oxygen becomes available."
    )
    ans = (
        "1. Oxygen debt (excess post-exercise oxygen consumption / EPOC); "
        "2. Liver; "
        "3. Approximately 20% of lactic acid is oxidized back to pyruvic acid and broken down in aerobic respiration to provide ATP; the remaining 80% is converted back into glucose and stored as glycogen (gluconeogenesis)."
    )
    memo = (
        "1. Physiological term [1]: Oxygen debt / Excess Post-exercise Oxygen Consumption (EPOC) [1].\n"
        "2. Target processing organ [1]: Liver / hepatic tissue [1].\n"
        "3. Metabolic fate in liver [3]:\n"
        "   - Lactic acid is converted back to pyruvic acid using available oxygen [1].\n"
        "   - A portion (approx. 20%) enters the Krebs cycle and oxidative phosphorylation to produce ATP [1].\n"
        "   - The majority (approx. 80%) is converted back into glucose and stored as glycogen in liver and muscle cells (gluconeogenesis) [1]."
    )
    hints = {
        "tier_1": "Heavy breathing after exercise repays the oxygen owed to the body.",
        "tier_2": "Lactate is carried to the liver, where it is converted back to pyruvate and glucose.",
        "tier_3": "1. Oxygen debt. 2. Liver. 3. Oxidized to pyruvate (20%) or converted to glucose/glycogen (80%).",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "27_oxygen_debt_recovery_and_hepatic_gluconeogenesis", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["oxygen_debt_confused_with_lung_capacity", "lactic_acid_excreted_in_urine"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Oxygen debt defined correctly", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Liver identified as site of lactate clearance", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Fate explained: oxidation to pyruvate and conversion to glucose", "marks": 3, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_28_alcoholic_fermentation_in_yeast_and_plant_tissues(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_28", seed, 28)
    svg_data = build_fermentation_comparison_svg(seed, fermentation_type="alcoholic")

    rng = random.Random(seed)
    organism = rng.choice(["baker's yeast (Saccharomyces cerevisiae)", "brewer's yeast cells", "waterlogged maize root cells in flooded soil"])

    prompt = (
        f"In oxygen-depleted environments, {organism} undergo alcoholic fermentation.\n\n"
        "1. Write down the complete word equation for alcoholic fermentation in plant and yeast cells.\n"
        "2. State the net number of ATP molecules generated per molecule of glucose during this pathway.\n"
        "3. Name the gas released as a byproduct during alcoholic fermentation and describe a simple chemical test to confirm its identity."
    )
    ans = (
        "1. Glucose -> Ethanol + Carbon dioxide + ATP (energy); "
        "2. 2 ATP; "
        "3. Carbon dioxide (CO2); bubble the gas through clear limewater (calcium hydroxide), which turns milky or cloudy."
    )
    memo = (
        "1. Word equation [3]: Glucose [1] $\\longrightarrow$ Ethanol (alcohol) [1] + Carbon dioxide [1] + 2 ATP (energy).\n"
        "2. Net ATP yield [1]: 2 ATP molecules per molecule of glucose [1].\n"
        "3. Byproduct gas and chemical confirmation [2]: Carbon dioxide ($CO_2$) [1]; bubble through clear limewater which turns milky/cloudy white [1]."
    )
    hints = {
        "tier_1": "Alcoholic fermentation produces alcohol and a gas that makes drinks bubbly.",
        "tier_2": "The products are ethanol, CO2, and 2 ATP. Clear limewater tests for CO2.",
        "tier_3": "1. Glucose -> Ethanol + CO2 + 2 ATP. 2. 2 ATP. 3. CO2; clear limewater turns milky.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "28_alcoholic_fermentation_in_yeast_and_plant_tissues", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints,
        "misconception_tags": ["water_listed_as_fermentation_product", "confused_alcoholic_and_lactic_fermentation"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Word equation components: glucose, ethanol, CO2", "marks": 3, "editable": True},
                {"id": "mp2", "desc": "Net ATP yield of 2 stated", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "CO2 gas named and limewater confirmation test given", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_29_industrial_biotechnology_brewing_and_wine_making(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_29", seed, 29)
    svg_data = build_anaerobic_yeast_paraffin_apparatus_svg(seed)

    rng = random.Random(seed)
    beverage = rng.choice(["sorghum beer in traditional South African brewing", "commercial grape wine fermentation", "cider fermentation from pressed apple must"])

    prompt = (
        f"The biotechnology sector utilizes anaerobic respiration by yeast in the production of {beverage}.\n\n"
        "1. Identify the microbial organism universally cultivated for alcoholic fermentation in brewing.\n"
        "2. Explain why brewing fermentation vats must be sealed to exclude atmospheric air.\n"
        "3. Explain why the ethanol concentration in naturally fermented beverages rarely exceeds 12% to 15% by volume."
    )
    ans = (
        "1. Yeast (Saccharomyces cerevisiae); "
        "2. Sealing excludes oxygen, forcing yeast to respire anaerobically to produce ethanol rather than respiring aerobically to produce water and CO2; "
        "3. Ethanol is a toxic organic solvent that disrupts yeast cell membranes and denatures enzymes, killing yeast cells once its concentration reaches 12% to 15%."
    )
    memo = (
        "1. Microorganism [1]: Yeast / Saccharomyces cerevisiae [1].\n"
        "2. Exclusion of air explanation [2]: If oxygen is present, yeast respires aerobically, breaking down sugars completely into $CO_2$ and $H_2O$ without producing ethanol [1]. Anaerobic conditions force the switch to alcoholic fermentation [1].\n"
        "3. Ethanol concentration limit [2]: High ethanol concentrations (above 12-15%) are toxic to living cells [1]; ethanol dissolves lipid bilayers of yeast membranes and denatures metabolic enzymes, halting further fermentation [1]."
    )
    hints = {
        "tier_1": "If oxygen is present, yeast will not make alcohol.",
        "tier_2": "Yeast respires aerobically when oxygen is available. Ethanol becomes toxic at high levels.",
        "tier_3": "1. Yeast. 2. Excludes O2 so yeast ferments anaerobically. 3. Alcohol becomes toxic to yeast cells.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "29_industrial_biotechnology_brewing_and_wine_making", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["yeast_respires_anaerobically_by_choice", "alcohol_percentage_limited_by_sugar_only"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Yeast identified as brewing organism", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Anaerobic requirement to produce ethanol explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Ethanol membrane toxicity and enzyme denaturation explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_30_industrial_biotechnology_baking_and_dough_rising(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_30", seed, 30)
    svg_data = build_anaerobic_yeast_paraffin_apparatus_svg(seed)

    rng = random.Random(seed)
    baked_item = rng.choice(["artisan sourdough bread", "traditional vetkoek dough", "wholewheat sandwich bread"])

    prompt = (
        f"In the commercial baking industry, yeast is kneaded into wheat flour dough to prepare {baked_item}.\n\n"
        "1. Name the gas produced by the yeast that causes the dough to rise and create a light, porous texture.\n"
        "2. Explain how this gas is physically trapped within the rising dough.\n"
        "3. Alcoholic fermentation produces ethanol alongside this gas. Explain why baked bread does not smell or taste alcoholic."
    )
    ans = (
        "1. Carbon dioxide (CO2); "
        "2. The CO2 gas forms bubbles that become trapped within the elastic gluten protein matrix of the kneaded wheat flour; "
        "3. Ethanol has a low boiling point (78.3°C) and completely evaporates during baking in the high-temperature oven (180-220°C)."
    )
    memo = (
        "1. Rising gas [1]: Carbon dioxide ($CO_2$) [1].\n"
        "2. Mechanism of trapping [2]: Kneading wheat flour develops an elastic network of gluten proteins [1]; expanding bubbles of $CO_2$ gas become trapped within this stretchy gluten matrix, causing the dough to expand and rise [1].\n"
        "3. Evaporation of alcohol [2]: The boiling point of ethanol (approx. 78°C) is far below oven baking temperatures (180-220°C) [1]; hence, all ethanol evaporates into the atmosphere during baking, leaving no alcoholic taste or intoxicating effect [1]."
    )
    hints = {
        "tier_1": "Yeast releases gas bubbles that expand the bread.",
        "tier_2": "Gluten proteins trap the CO2 bubbles. Alcohol evaporates at high oven heat.",
        "tier_3": "1. Carbon dioxide. 2. Trapped in elastic gluten network. 3. Alcohol evaporates during baking.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "30_industrial_biotechnology_baking_and_dough_rising", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["bread_rising_caused_by_steam_only", "baked_bread_retains_liquid_alcohol"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Carbon dioxide named as rising gas", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Gluten network trapping mechanism explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Ethanol evaporation during high temperature baking explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_31_comparative_matrix_aerobic_vs_anaerobic_respiration(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_31", seed, 31)
    svg_data = build_fermentation_comparison_svg(seed, fermentation_type="both")

    prompt = (
        "Construct a detailed comparative analysis between aerobic cellular respiration and anaerobic respiration.\n\n"
        "Tabulate your answer using the following four criteria:\n"
        "1. Oxygen requirement.\n"
        "2. Cellular location where the pathways occur.\n"
        "3. Chemical end products produced in plant/yeast cells versus animal muscle cells.\n"
        "4. Quantitative net ATP yield per single molecule of glucose oxidized."
    )
    ans = (
        "Table comparing Aerobic vs Anaerobic: "
        "1. Oxygen: Required vs Not required; "
        "2. Location: Cytoplasm and Mitochondria vs Cytoplasm only; "
        "3. End products: CO2 and H2O in all cells vs Ethanol + CO2 (yeast/plants) or Lactic acid (animals); "
        "4. ATP yield: 36 to 38 ATP vs 2 ATP."
    )
    memo = (
        "Comparative Table [8]:\n\n"
        "| Criterion | Aerobic Respiration | Anaerobic Respiration |\n"
        "| :--- | :--- | :--- |\n"
        "| **Oxygen requirement** | Requires molecular oxygen ($O_2$) [1] | Occurs in the complete absence of oxygen [1] |\n"
        "| **Cellular location** | Cytoplasm (glycolysis) and Mitochondria (Krebs + ETC) [1] | Cytoplasm / cytosol only [1] |\n"
        "| **End products** | Carbon dioxide ($CO_2$) and Water ($H_2O$) [1] | Plants/Yeast: Ethanol and $CO_2$; Animals: Lactic acid [1] |\n"
        "| **Net ATP yield** | High yield: 36 to 38 ATP per glucose [1] | Low yield: 2 ATP per glucose [1] |\n\n"
        "*(Marking note: award 1 mark per correct cell; format must be tabular with appropriate headings)*"
    )
    hints = {
        "tier_1": "Think about oxygen, where it happens in the cell, what comes out, and ATP count.",
        "tier_2": "Aerobic uses mitochondria and makes 36-38 ATP. Anaerobic stays in cytoplasm and makes 2 ATP.",
        "tier_3": "Table: O2 required vs not; Cytoplasm+mitochondria vs cytoplasm only; CO2+H2O vs Ethanol+CO2/Lactate; 36-38 ATP vs 2 ATP.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 8,
        "subskill": "31_comparative_matrix_aerobic_vs_anaerobic_respiration", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 8,
        "hints": hints,
        "misconception_tags": ["anaerobic_occurs_in_mitochondria", "equal_atp_yield_in_both_pathways"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 8,
            "marking_points": [
                {"id": "mp1", "desc": "Oxygen requirement comparison", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Cellular location comparison", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "End products comparison (both plant and animal branches)", "marks": 2, "editable": True},
                {"id": "mp4", "desc": "Net ATP yield comparison (36-38 vs 2)", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_32_evolutionary_significance_of_anaerobic_to_aerobic_transition(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_32", seed, 32)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "Evolutionary biologists consider glycolysis to be the most ancient metabolic pathway, while aerobic respiration evolved much later.\n\n"
        "1. State TWO pieces of biological evidence supporting the theory that glycolysis evolved before aerobic respiration.\n"
        "2. Identify the planetary event that allowed organisms to evolve aerobic cellular respiration.\n"
        "3. Explain why the evolution of aerobic respiration provided a tremendous evolutionary advantage that enabled the emergence of complex multicellular organisms."
    )
    ans = (
        "1. Glycolysis requires no oxygen and occurs in the cytoplasm of virtually all living organisms; "
        "2. The Great Oxidation Event (oxygenation of the atmosphere by photosynthetic cyanobacteria); "
        "3. Aerobic respiration produces 18 to 19 times more ATP per glucose (36-38 vs 2 ATP), providing the vast energy surplus required to support large, complex multicellular organisms with specialized tissues."
    )
    memo = (
        "1. Evidence for antiquity of glycolysis [2]:\n"
        "   - Glycolysis does not require oxygen, which was absent from Earth's early atmosphere [1].\n"
        "   - It takes place in the cytoplasm and is universal across all domains of life (Bacteria, Archaea, Eukarya), indicating a common ancestor [1].\n"
        "2. Atmospheric evolutionary event [1]: Rise of oxygen / Great Oxidation Event caused by photosynthetic cyanobacteria [1].\n"
        "3. Evolutionary advantage [2]: Aerobic respiration extracts up to 38 ATP per glucose compared to only 2 ATP in glycolysis [1]; this ~18-fold energy efficiency provided the metabolic energy necessary for cellular specialization, larger body size, and complex multicellular life [1]."
    )
    hints = {
        "tier_1": "Early Earth had no oxygen. Glycolysis works without oxygen.",
        "tier_2": "Cyanobacteria produced oxygen. 36-38 ATP is much more energy than 2 ATP.",
        "tier_3": "1. No O2 needed; universal to all life. 2. Great Oxidation Event. 3. ~18x more ATP supports complex multicellular life.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "32_evolutionary_significance_of_anaerobic_to_aerobic_transition", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["aerobic_respiration_evolved_first", "multicellularity_possible_with_glycolysis_alone"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Two pieces of evidence for glycolysis antiquity", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Great Oxidation Event / cyanobacteria named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "High ATP efficiency advantage for multicellularity explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_33_scientific_investigation_oxygen_consumption_germinating_seeds(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_33", seed, 33)
    svg_data = build_respirometer_germinating_seeds_svg(seed)

    rng = random.Random(seed)
    seed_type = rng.choice(["mung beans", "pea seeds", "sunflower seeds", "wheat grains"])

    prompt = (
        f"A group of Grade 11 learners set up an investigation using a closed respirometer containing {seed_type} to determine whether oxygen is consumed during cellular respiration.\n\n"
        "1. Formulate a suitable hypothesis for this scientific investigation.\n"
        "2. Explain why germinating seeds are selected for this investigation rather than dormant, dry seeds.\n"
        "3. Describe how a glowing wooden splint can be used to test the composition of the air inside the experimental tube after 24 hours."
    )
    ans = (
        "1. Germinating seeds consume oxygen during cellular respiration; "
        "2. Germinating seeds have a very high metabolic rate as cells actively divide and grow, requiring large amounts of ATP and consuming oxygen rapidly, whereas dry dormant seeds have near-zero metabolic activity; "
        "3. Unstopper the tube and insert a glowing wooden splint; if the splint is extinguished immediately, it confirms oxygen has been consumed by the respiring seeds."
    )
    memo = (
        "1. Hypothesis [2]: Germinating seeds consume oxygen during cellular respiration / If seeds are germinating, then oxygen levels in the sealed chamber will decrease [2]. (Must state relationship between independent and dependent variables).\n"
        "2. Justification of germinating seeds [2]: Germinating seeds undergo rapid cell division, DNA synthesis, and active elongation [1], requiring high rates of aerobic respiration and marked oxygen uptake, whereas dormant seeds have negligible respiration rates [1].\n"
        "3. Splint test procedure and result [2]: Insert a glowing wooden splint into the neck of the test tube [1]; the splint will extinguish / die out immediately because oxygen has been depleted by aerobic respiration [1]."
    )
    hints = {
        "tier_1": "State a testable relationship. Why do growing seeds need lots of energy?",
        "tier_2": "Hypothesis: Germinating seeds use oxygen. Splint dies out without oxygen.",
        "tier_3": "1. Germinating seeds use oxygen. 2. High metabolic rate for growth. 3. Insert glowing splint; it extinguishes.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "33_scientific_investigation_oxygen_consumption_germinating_seeds", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints,
        "misconception_tags": ["hypothesis_phrased_as_question", "confused_oxygen_test_with_hydrogen_pop"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Testable hypothesis with both variables", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Justification of germinating vs dormant seeds", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Glowing splint procedure and extinguishing result", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_34_respirometer_carbon_dioxide_absorbent_function(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_34", seed, 34)
    chem = "potassium hydroxide solution" if seed % 2 == 0 else "soda lime pellets"
    svg_data = build_respirometer_germinating_seeds_svg(seed)

    prompt = (
        f"In the provided respirometer apparatus, a chemical absorbent ({chem}) is placed at the base of the chamber beneath the wire mesh holding the germinating seeds.\n\n"
        f"1. State the exact function of the {chem} in this respirometer.\n"
        "2. In aerobic respiration, the respiratory quotient (RQ) for glucose is 1,0 (meaning 1 volume of CO2 is released for every 1 volume of O2 consumed).\n"
        f"   Explain what would happen to the manometer fluid level if the {chem} were omitted from the apparatus.\n"
        "3. Write down a word equation or chemical equation showing how carbon dioxide reacts with this absorbent."
    )
    ans = (
        f"1. To absorb carbon dioxide (CO2) gas released by the germinating seeds; "
        "2. The manometer fluid would not move; for every molecule of O2 consumed, an equal molecule of CO2 would be released, so total gas volume and internal pressure would remain constant; "
        f"3. Potassium hydroxide + Carbon dioxide -> Potassium carbonate + Water (or 2 KOH + CO2 -> K2CO3 + H2O)."
    )
    memo = (
        f"1. Absorbent function [1]: To absorb all carbon dioxide ($CO_2$) gas produced by the respiring seeds [1].\n"
        "2. Consequence of omission [3]:\n"
        "   - During complete aerobic respiration of carbohydrates, the volume of $O_2$ consumed equals the volume of $CO_2$ produced ($RQ = 1,0$) [1].\n"
        "   - Without an absorbent, the gas volume replaced by $CO_2$ equals the gas volume lost by $O_2$ uptake [1].\n"
        "   - Consequently, the internal gas pressure remains unchanged and the manometer fluid bead would not move at all [1].\n"
        "3. Reaction equation [1]: $2\\text{KOH} + \\text{CO}_2 \\longrightarrow \\text{K}_2\\text{CO}_3 + \\text{H}_2\\text{O}$ (or Soda lime: $\\text{Ca(OH)}_2 + \\text{CO}_2 \\longrightarrow \\text{CaCO}_3 + \\text{H}_2\\text{O}$) [1]."
    )
    hints = {
        "tier_1": "The chemical removes CO2 so we only measure oxygen decrease.",
        "tier_2": "Seeds take in O2 and release CO2. If CO2 is not absorbed, gas volume doesn't change.",
        "tier_3": "1. Absorbs CO2. 2. No fluid movement because CO2 volume equals O2 consumed. 3. 2KOH + CO2 -> K2CO3 + H2O.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "34_respirometer_carbon_dioxide_absorbent_function", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["absorbent_releases_oxygen", "manometer_moves_even_without_co2_absorbent"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "CO2 absorption function identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Zero net volume change and stationary fluid explained", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Balanced absorption chemical equation", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_35_respirometer_manometer_fluid_movement_and_pressure_drop(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_35", seed, 35)
    rng = random.Random(seed)
    dist_mm = rng.choice([24, 30, 36, 42, 48])
    svg_data = build_respirometer_germinating_seeds_svg(seed, manometer_mm=dist_mm)

    prompt = (
        f"In the respirometer apparatus containing germinating seeds and potassium hydroxide, the coloured liquid droplet in the horizontal capillary tube moved {dist_mm} mm toward the tube over 30 minutes.\n\n"
        "1. State the direction in which the liquid droplet moves (towards the seeds or away from the seeds).\n"
        "2. Explain the physical mechanism causing this droplet to move in this direction.\n"
        "3. Name the environmental factor that must remain strictly constant throughout this experiment to prevent erroneous fluid movement."
    )
    ans = (
        "1. Towards the seeds; "
        "2. The seeds consume oxygen gas from the closed chamber while released CO2 is absorbed by the KOH; this net loss of gas molecules causes internal chamber pressure to drop below atmospheric pressure, causing external atmospheric pressure to push the fluid bead inwards; "
        "3. Temperature (and atmospheric barometric pressure)."
    )
    memo = (
        "1. Direction [1]: Towards the seeds / inwards towards the chamber [1].\n"
        "2. Physical mechanism [3]:\n"
        "   - Germinating seeds absorb oxygen ($O_2$) from the air inside the closed boiling tube [1].\n"
        "   - Carbon dioxide ($CO_2$) produced is absorbed by KOH, so it does not replace the lost gas volume [1].\n"
        "   - The total number of gas molecules decreases, reducing internal gas pressure; higher atmospheric pressure pushes the manometer liquid toward the chamber [1].\n"
        "3. Environmental factor to control [1]: Temperature [1] (or surrounding barometric pressure), because gas expands or contracts with temperature according to Charles's Law."
    )
    hints = {
        "tier_1": "Chamber loses gas molecules, so pressure inside falls.",
        "tier_2": "Seeds use O2 and CO2 is removed by KOH. Outside pressure pushes fluid towards the tube.",
        "tier_3": "1. Towards seeds. 2. O2 used up, CO2 absorbed, pressure drops, fluid pushed in. 3. Temperature.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "35_respirometer_manometer_fluid_movement_and_pressure_drop", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["fluid_moved_by_suction_force", "temperature_fluctuations_ignored"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Direction stated: towards seeds", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Mechanism: gas uptake, CO2 absorption, pressure drop", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Temperature identified as controlled variable", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_36_respirometer_experimental_controls_and_killed_seeds(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_36", seed, 36)
    svg_data = build_respirometer_germinating_seeds_svg(seed)

    prompt = (
        "In a valid scientific investigation on respiration using a respirometer, an experimental control apparatus is set up alongside the test apparatus.\n\n"
        "1. Describe the contents of the control tube in this investigation.\n"
        "2. Explain why the seeds in the control tube are boiled.\n"
        "3. Explain why the boiled seeds must also be soaked in a disinfectant solution (such as 1% formalin or dilute bleach) before being placed in the tube.\n"
        "4. Predict the movement of the manometer fluid droplet in this control apparatus."
    )
    ans = (
        "1. Equal mass of boiled seeds soaked in disinfectant, with the same volume of potassium hydroxide solution; "
        "2. Boiling kills the embryo cells and denatures respiratory enzymes, ensuring the seeds cannot respire; "
        "3. To kill any bacteria and fungal spores present on the seed coat, preventing microbial respiration from altering gas volumes; "
        "4. The fluid droplet will remain stationary (no movement)."
    )
    memo = (
        "1. Control setup [1]: Same mass/number of boiled seeds treated with disinfectant, with identical KOH volume and apparatus [1].\n"
        "2. Rationale for boiling [1]: High temperature denatures enzymes and kills the plant embryo, preventing living respiration [1].\n"
        "3. Rationale for disinfectant [2]: Seed coats harbor microscopic bacteria and fungal spores [1]; if alive, these microbes would respire aerobically, consuming oxygen and skewing results [1].\n"
        "4. Prediction [1]: The fluid droplet will remain stationary / show zero movement [1]."
    )
    hints = {
        "tier_1": "A control should be identical except the organism cannot respire.",
        "tier_2": "Boiling kills seeds. Disinfectant kills microbes on the seed coat. Fluid does not move.",
        "tier_3": "1. Boiled disinfected seeds + KOH. 2. Kills seeds/denatures enzymes. 3. Kills microbes. 4. Stays stationary.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "36_respirometer_experimental_controls_and_killed_seeds", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["boiling_alone_destroys_all_microbes", "glass_beads_better_than_boiled_seeds"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Control setup components described", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Boiling enzyme denaturation rationale", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Disinfectant microbial elimination rationale", "marks": 2, "editable": True},
                {"id": "mp4", "desc": "Prediction: zero movement", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_37_investigation_carbon_dioxide_release_germinating_seeds(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_37", seed, 37)
    svg_data = build_carbon_dioxide_limewater_apparatus_svg(seed, is_control=False)

    rng = random.Random(seed)
    seed_name = rng.choice(["germinating bean seeds", "germinating pea seedlings", "sprouted sunflower seeds"])

    prompt = (
        f"An experiment was set up using a sealed flask containing {seed_name} connected via a delivery tube to a test tube containing clear limewater.\n\n"
        "1. State the aim of this biological investigation.\n"
        "2. Describe the visual observation in the limewater test tube after several hours.\n"
        "3. Provide a biological conclusion based on this observation."
    )
    ans = (
        "1. To prove that carbon dioxide is released by germinating seeds during cellular respiration; "
        "2. The clear limewater turns milky or cloudy white; "
        "3. Living germinating seeds undergo cellular respiration and produce carbon dioxide as a metabolic waste product."
    )
    memo = (
        "1. Scientific Aim [2]: To investigate / prove that carbon dioxide ($CO_2$) is produced / released during cellular respiration by germinating seeds [2].\n"
        "2. Observation [1]: The clear limewater (calcium hydroxide solution) turns milky / cloudy / chalky white [1].\n"
        "3. Biological Conclusion [1]: Carbon dioxide is a byproduct of cellular respiration in living germinating seeds [1]."
    )
    hints = {
        "tier_1": "The aim starts with 'To investigate whether...'. Limewater tests for CO2.",
        "tier_2": "Clear limewater turns milky when CO2 bubbles into it.",
        "tier_3": "1. To prove germinating seeds release CO2. 2. Limewater turns milky. 3. Respiration releases CO2.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 4,
        "subskill": "37_investigation_carbon_dioxide_release_germinating_seeds", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints,
        "misconception_tags": ["aim_does_not_start_with_infinitive", "conclusion_merely_repeats_result"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Valid aim formulated", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Observation: clear limewater turns milky", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Scientific conclusion stated", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_38_limewater_precipitation_reaction_and_calcium_carbonate(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_38", seed, 38)
    svg_data = build_carbon_dioxide_limewater_apparatus_svg(seed, is_control=False)

    prompt = (
        "In cellular respiration experiments, limewater is the standard chemical indicator used to test for carbon dioxide.\n\n"
        "1. Give the chemical name and chemical formula for limewater.\n"
        "2. Explain chemically why limewater turns milky when carbon dioxide is bubbled through it.\n"
        "3. State what happens to the milky suspension if carbon dioxide continues to bubble through it for an extended period."
    )
    ans = (
        "1. Calcium hydroxide, Ca(OH)2; "
        "2. Carbon dioxide reacts with calcium hydroxide to form insoluble white calcium carbonate (CaCO3) precipitate and water; "
        "3. The milky solution turns clear again because calcium carbonate reacts with excess CO2 and water to form soluble calcium hydrogen carbonate (bicarbonate)."
    )
    memo = (
        "1. Chemical name and formula [2]: Calcium hydroxide [1]; $\\text{Ca(OH)}_2$ [1].\n"
        "2. Chemical reaction mechanism [2]: Carbon dioxide reacts with aqueous calcium hydroxide to form insoluble calcium carbonate precipitate [1]:\n"
        "   $$\\text{Ca(OH)}_2\\text{ (aq)} + \\text{CO}_2\\text{ (g)} \\longrightarrow \\text{CaCO}_3\\text{ (s)} \\downarrow + \\text{H}_2\\text{O}\\text{ (l)}$$ [1]\n"
        "3. Excess bubbling effect [2]: The milky solution becomes clear / transparent again [1] because excess $CO_2$ converts insoluble $CaCO_3$ into soluble calcium bicarbonate (calcium hydrogen carbonate): $\\text{CaCO}_3 + \\text{H}_2\\text{O} + \\text{CO}_2 \\longrightarrow \\text{Ca(HCO}_3)_2\\text{ (aq)}$ [1]."
    )
    hints = {
        "tier_1": "Limewater is calcium hydroxide. It makes an insoluble white precipitate.",
        "tier_2": "The white solid is calcium carbonate (CaCO3). Excess CO2 dissolves it into bicarbonate.",
        "tier_3": "1. Calcium hydroxide, Ca(OH)2. 2. Forms insoluble CaCO3 precipitate. 3. Turns clear again as soluble bicarbonate forms.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "38_limewater_precipitation_reaction_and_calcium_carbonate", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints,
        "misconception_tags": ["limewater_confused_with_lime_juice", "milky_colour_caused_by_gas_bubbles_alone"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Chemical name and formula of limewater", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Insoluble calcium carbonate precipitation explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Excess CO2 clearing into soluble bicarbonate explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_39_investigation_carbon_dioxide_dead_seeds_and_disinfection(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_39", seed, 39)
    svg_data = build_carbon_dioxide_limewater_apparatus_svg(seed, is_control=True)

    prompt = (
        "In an investigation testing carbon dioxide production, Flask B contains boiled seeds rinsed in formalin, connected to a test tube of clear limewater.\n\n"
        "1. State the purpose of including Flask B in this investigation.\n"
        "2. Predict the observation in the limewater test tube connected to Flask B after 24 hours.\n"
        "3. Explain why this specific result in Flask B is essential for validating the conclusion drawn from the experimental flask with live seeds."
    )
    ans = (
        "1. To act as an experimental control; "
        "2. The limewater remains clear and transparent; "
        "3. It proves that the production of carbon dioxide is caused specifically by the metabolic respiration of living seeds, and not by microbial contamination or abiotic decomposition."
    )
    memo = (
        "1. Purpose [1]: Serves as an experimental control / control setup [1].\n"
        "2. Prediction [1]: The limewater remains clear / transparent / unchanged [1].\n"
        "3. Scientific validation rationale [2]:\n"
        "   - It proves that carbon dioxide is produced solely by the cellular respiration of living seeds [1].\n"
        "   - It confirms that background microorganisms or spontaneous chemical reactions did not cause the limewater to turn milky in the experimental flask [1]."
    )
    hints = {
        "tier_1": "A control confirms the change is only due to the independent variable.",
        "tier_2": "Limewater stays clear. This proves only living seeds produced the CO2.",
        "tier_3": "1. Experimental control. 2. Stays clear. 3. Proves CO2 was produced by living seeds, not microbes.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 4,
        "subskill": "39_investigation_carbon_dioxide_dead_seeds_and_disinfection", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints,
        "misconception_tags": ["control_tube_unnecessary_if_seeds_germinate", "limewater_turns_milky_in_dead_seeds"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Control purpose identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Prediction: stays clear", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Validation rationale against confounding variables", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_40_investigation_heat_energy_release_vacuum_flasks(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_40", seed, 40)
    rng = random.Random(seed)
    t_init = 20.0
    t_live = round(t_init + rng.uniform(6.5, 9.5), 1)
    t_dead = round(t_init + rng.uniform(0.0, 0.4), 1)

    svg_data = build_vacuum_thermos_heat_release_svg(seed, temp_c=int(round(t_live)))

    prompt = (
        f"An investigation was set up to investigate heat energy release during cellular respiration.\n"
        f"- Flask A contained 100 g of germinating wheat seeds (initial temperature: {_fmt_sa(t_init)}°C).\n"
        f"- Flask B contained 100 g of boiled, sterilized wheat seeds (initial temperature: {_fmt_sa(t_init)}°C).\n"
        f"After 48 hours, Flask A recorded {_fmt_sa(t_live)}°C while Flask B recorded {_fmt_sa(t_dead)}°C.\n\n"
        "1. Calculate the temperature difference in Flask A over the 48-hour period.\n"
        "2. Explain why the temperature rose significantly in Flask A.\n"
        "3. Explain why the seeds in Flask B were sterilized in disinfectant before being placed into the flask."
    )
    diff = round(t_live - t_init, 1)
    ans = (
        f"1. {_fmt_sa(diff)}°C; "
        "2. Cellular respiration is an exothermic catabolic reaction; chemical energy released from glucose that is not captured as ATP is dissipated into the surroundings as heat energy; "
        "3. Disinfectant destroys bacteria and fungal spores on the seeds, ensuring any heat generated cannot be attributed to microbial respiration."
    )
    memo = (
        f"1. Temperature change calculation [1]:\n"
        f"   $$\\Delta T = {_fmt_sa(t_live)}^\\circ\\text{{C}} - {_fmt_sa(t_init)}^\\circ\\text{{C}} = {_fmt_sa(diff)}^\\circ\\text{{C}}$$ [1]\n"
        "2. Biological explanation for temperature rise [2]:\n"
        "   - Living germinating seeds respire aerobically at a rapid rate [1].\n"
        "   - Respiration is an exothermic process where approximately 60% of the energy liberated during glucose oxidation is dissipated as heat [1].\n"
        "3. Rationale for disinfectant [2]:\n"
        "   - Seed coats naturally carry fungal spores and bacterial cells [1].\n"
        "   - Disinfecting eliminates these microbes so that microbial respiration does not produce heat, ensuring a valid test of seed respiration [1]."
    )
    hints = {
        "tier_1": "Subtract the initial temperature from final. Respiration releases heat.",
        "tier_2": "Respiration is exothermic. Microbes on dead seeds would respire if not disinfected.",
        "tier_3": f"1. {_fmt_sa(diff)}°C. 2. Exothermic respiration releases heat. 3. Kills microbes that would respire.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "40_investigation_heat_energy_release_vacuum_flasks", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["all_respiration_energy_trapped_in_atp", "heat_produced_by_friction_of_growing_roots"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Temperature difference accurately calculated", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Exothermic nature and heat dissipation explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Sterilization against microbial respiration explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_41_vacuum_flask_heat_loss_prevention_physics(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_41", seed, 41)
    svg_data = build_vacuum_thermos_heat_release_svg(seed)

    prompt = (
        "In the heat release investigation, vacuum flasks (Thermos flasks) are utilized rather than standard glass beakers or conical flasks.\n\n"
        "1. Describe the structural design of a vacuum flask that prevents heat loss by conduction and convection.\n"
        "2. Explain why the inner walls of the vacuum flask are silvered.\n"
        "3. Explain why the flask is closed with a loose cotton wool plug instead of a solid rubber stopper."
    )
    ans = (
        "1. A vacuum flask has double glass walls separated by a vacuum; because there are no air or matter particles in a vacuum, heat cannot transfer by conduction or convection; "
        "2. Silvered walls reflect radiant heat waves back into the flask, minimizing heat loss by radiation; "
        "3. Cotton wool allows respiratory gas exchange (oxygen enters, CO2 escapes) while trapping warm air to minimize heat loss by air currents, whereas a solid stopper would cause seeds to suffocate once oxygen is depleted."
    )
    memo = (
        "1. Vacuum mechanism [2]: Double walls separated by an evacuated space (vacuum) [1]; without particles of matter, heat cannot be conducted or convected away from the seeds [1].\n"
        "2. Silvered walls function [1]: Highly reflective silver surfaces reflect infrared radiation back into the flask, preventing radiant heat loss [1].\n"
        "3. Cotton wool plug rationale [2]:\n"
        "   - Cotton wool is porous and permits oxygen diffusion into the flask so seeds can continue aerobic respiration [1].\n"
        "   - A solid rubber stopper would starve the seeds of oxygen, stopping respiration; cotton wool also insulates the neck to reduce convection currents [1]."
    )
    hints = {
        "tier_1": "A vacuum has no particles. Silver reflects radiant heat. Seeds need oxygen to respire.",
        "tier_2": "Conduction/convection need matter (no matter in vacuum). Cotton wool allows gas diffusion.",
        "tier_3": "1. Double walls with vacuum prevent conduction/convection. 2. Reflects radiant heat. 3. Allows O2 exchange without suffocation.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "41_vacuum_flask_heat_loss_prevention_physics", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["vacuum_generates_heat", "cotton_wool_used_to_absorb_water"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Vacuum preventing conduction and convection explained", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Silvered walls reflecting radiant heat explained", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Cotton wool allowing gas exchange without suffocation explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_42_investigation_heat_release_temperature_curve_interpretation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_42", seed, 42)
    svg_data = build_respiration_temperature_curve_svg(seed)

    rng = random.Random(seed)
    t_start = 20
    t_peak = rng.choice([28, 30, 32])
    hrs_peak = rng.choice([36, 48, 60])

    prompt = (
        f"A temperature curve recorded in a vacuum flask containing germinating bean seeds shows a rise from {t_start}°C to a peak of {t_peak}°C over {hrs_peak} hours, followed by a gradual plateau and decline.\n\n"
        f"1. Calculate the average rate of temperature increase in °C per hour during the initial {hrs_peak}-hour period.\n"
        "2. Explain why the rate of temperature increase is steep during the first 24 to 36 hours.\n"
        f"3. Provide TWO biological explanations for why the temperature curve eventually plateaus and declines after {hrs_peak} hours."
    )
    rate = round((t_peak - t_start) / hrs_peak, 2)
    ans = (
        f"1. {_fmt_sa(rate, 2)} °C/hour; "
        "2. High metabolic activity as seeds break dormancy, hydrate, and respire aerobically at maximum velocity; "
        "3. 1. Stored carbohydrate (starch/glucose) reserves in cotyledons become depleted; 2. Moisture levels drop or accumulating metabolic heat/waste products inhibit respiratory enzymes."
    )
    memo = (
        f"1. Rate calculation [2]:\n"
        f"   $$\\text{{Rate}} = \\frac{{{t_peak} - {t_start}}}{{{hrs_peak}}} = \\frac{{{t_peak - t_start}}}{{{hrs_peak}}} = {_fmt_sa(rate, 2)}^\\circ\\text{{C/hour}}$$ [2]\n"
        "2. Initial steep increase explanation [1]: Rapid mobilization of endosperm/cotyledon nutrient reserves, rapid cell division, and maximum respiratory enzyme activity [1].\n"
        "3. Plateau and decline explanations [2]:\n"
        "   - Depletion of organic food reserves (starch/glucose) in the cotyledons [1].\n"
        "   - Dehydration / exhaustion of moisture or enzyme denaturation from high temperatures / build-up of toxic waste [1]."
    )
    hints = {
        "tier_1": "Rate = (change in temperature) / (time). Food stores run out eventually.",
        "tier_2": "Seeds use up stored glucose in cotyledons. Dehydration or enzyme slowing occurs.",
        "tier_3": f"1. {_fmt_sa(rate, 2)} °C/h. 2. Maximum respiration during early growth. 3. Food depleted; moisture lost.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "42_investigation_heat_release_temperature_curve_interpretation", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["rate_units_omitted", "plateau_attributed_to_flask_leakage_only"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Rate of temperature increase calculated with units", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Initial steep rise explained", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Two reasons for plateau/decline stated", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_43_investigation_anaerobic_respiration_in_yeast_apparatus(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_43", seed, 43)
    svg_data = build_anaerobic_yeast_paraffin_apparatus_svg(seed)

    prompt = (
        "An investigation is conducted to observe anaerobic cellular respiration in yeast using a test tube containing glucose and yeast suspension connected to limewater.\n\n"
        "1. Explain why the glucose solution was boiled and then cooled before adding the active dry yeast.\n"
        "2. State why adding the yeast while the glucose solution was still boiling hot would ruin the experiment.\n"
        "3. Name the optimal temperature range provided by the surrounding water bath for yeast cellular respiration."
    )
    ans = (
        "1. Boiling drives out all dissolved oxygen gas to ensure anaerobic conditions; cooling ensures the liquid does not kill the live yeast cells; "
        "2. High boiling temperatures (100°C) denature yeast enzymes and destroy cell membranes, killing the yeast so no respiration can occur; "
        "3. 30°C to 35°C (or 25°C to 38°C)."
    )
    memo = (
        "1. Boiling and cooling rationale [2]:\n"
        "   - Boiling expels all dissolved oxygen gas from the glucose solution to create an anaerobic environment [1].\n"
        "   - Cooling ensures the temperature drops to a safe level so heat does not harm the yeast [1].\n"
        "2. Consequence of boiling heat on yeast [2]: Temperatures above 50-60°C cause irreversible denaturation of respiratory enzymes and rupture of yeast membranes, killing the yeast [2].\n"
        "3. Optimal water bath temperature [1]: 30°C to 35°C [1] (accept 25°C - 38°C)."
    )
    hints = {
        "tier_1": "Boiling removes dissolved oxygen. Living yeast dies in boiling water.",
        "tier_2": "Enzymes denature at 100°C. Yeast thrives around 30-35°C.",
        "tier_3": "1. Removes dissolved O2; safe temperature for yeast. 2. Denatures enzymes and kills yeast. 3. 30°C - 35°C.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "43_investigation_anaerobic_respiration_in_yeast_apparatus", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["boiling_dissolves_more_oxygen", "yeast_can_survive_100_degrees_celsius"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Boiling expelling O2 and cooling protecting yeast explained", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Thermal denaturation of enzymes explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Optimal temperature range stated (30-35°C)", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_44_liquid_paraffin_oil_seal_barrier_function(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_44", seed, 44)
    svg_data = build_anaerobic_yeast_paraffin_apparatus_svg(seed)

    prompt = (
        "In the anaerobic yeast investigation, a layer of liquid paraffin (mineral oil) is carefully pipetted over the surface of the yeast-glucose mixture.\n\n"
        "1. State the exact physical function of this liquid paraffin layer.\n"
        "2. Explain why liquid paraffin floats on top of the glucose solution.\n"
        "3. Predict how the metabolic pathway and products would change if this oil layer were omitted and the test tube left unstoppered."
    )
    ans = (
        "1. Acts as an impermeable physical barrier to atmospheric oxygen, preventing oxygen from dissolving into the glucose solution; "
        "2. Liquid paraffin is less dense than water/aqueous glucose solution and is non-polar (immiscible with water); "
        "3. Oxygen would dissolve into the solution; yeast would switch from anaerobic to aerobic respiration, producing CO2 and water with 36-38 ATP, and ethanol would not be produced."
    )
    memo = (
        "1. Function of paraffin layer [2]: Acts as an airtight / oxygen-impermeable barrier [1] that prevents atmospheric oxygen from dissolving into the yeast-glucose solution, maintaining strictly anaerobic conditions [1].\n"
        "2. Density and polarity rationale [1]: Liquid paraffin is a non-polar hydrocarbon with a lower density than aqueous solutions, causing it to form an immiscible floating layer [1].\n"
        "3. Consequence of omission [2]: Atmospheric oxygen would dissolve into the culture [1]; yeast would switch to aerobic cellular respiration, completely oxidizing glucose to $CO_2$ and $H_2O$, producing no ethanol [1]."
    )
    hints = {
        "tier_1": "Oil floats on water and keeps air out.",
        "tier_2": "Paraffin stops O2 entering. Without it, yeast respires aerobically.",
        "tier_3": "1. Blocks oxygen entry. 2. Less dense and immiscible with water. 3. Switches to aerobic respiration; no alcohol made.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "44_liquid_paraffin_oil_seal_barrier_function", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["paraffin_acts_as_a_nutrient_source", "oil_layer_stops_carbon_dioxide_escaping"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Oxygen barrier function explained", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Density and immiscibility explained", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Switch to aerobic pathway without ethanol explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_45_anaerobic_yeast_carbon_dioxide_evolution_and_limewater(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_45", seed, 45)
    svg_data = build_anaerobic_yeast_paraffin_apparatus_svg(seed)

    rng = random.Random(seed)
    bubble_rate = rng.choice([14, 18, 22, 26])

    prompt = (
        f"In an anaerobic yeast setup, bubbles of gas evolve through the delivery tube at a rate of {bubble_rate} bubbles per minute into a tube of clear limewater.\n\n"
        "1. Name the gas emerging as bubbles from the yeast suspension.\n"
        "2. State the visual observation in the limewater test tube after 15 minutes.\n"
        "3. Describe a control setup that must be run alongside this experiment to confirm that living yeast cells are required to evolve this gas."
    )
    ans = (
        "1. Carbon dioxide (CO2); "
        "2. Clear limewater turns milky (cloudy white); "
        "3. Use the exact same apparatus and boiled glucose solution, but with boiled (dead) yeast suspension or no yeast added; limewater in the control will remain clear."
    )
    memo = (
        "1. Identity of gas [1]: Carbon dioxide ($CO_2$) [1].\n"
        "2. Observation [1]: Clear limewater becomes milky / cloudy / chalky white [1].\n"
        "3. Control setup [2]: Set up an identical apparatus with the same glucose concentration and paraffin layer, but use boiled (killed) yeast suspension or distilled water instead of live yeast [1]; the limewater will remain clear, proving live yeast is required [1]."
    )
    hints = {
        "tier_1": "Anaerobic fermentation releases gas that bubbles through limewater.",
        "tier_2": "CO2 turns limewater cloudy. The control uses boiled dead yeast.",
        "tier_3": "1. Carbon dioxide. 2. Turns milky. 3. Boiled yeast control; limewater stays clear.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 4,
        "subskill": "45_anaerobic_yeast_carbon_dioxide_evolution_and_limewater", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints,
        "misconception_tags": ["bubbles_are_boiled_steam", "fermentation_control_omits_sugar"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Carbon dioxide identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Milky observation stated", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Boiled yeast control apparatus described", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_46_anaerobic_yeast_ethanol_detection_and_smell(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_46", seed, 46)
    svg_data = build_anaerobic_yeast_paraffin_apparatus_svg(seed)

    prompt = (
        "After allowing an anaerobic yeast culture to ferment for 24 hours, the paraffin layer is pierced and the flask is unstoppered.\n\n"
        "1. Describe the characteristic sensory odor detected from the fermented liquid.\n"
        "2. Name the organic chemical compound responsible for this distinct odor.\n"
        "3. Describe a laboratory chemical test (such as the iodoform test or dichromate test) used to confirm the presence of this compound in the solution."
    )
    ans = (
        "1. Sweet, fruity, characteristic alcoholic/wine-like/beer-like smell; "
        "2. Ethanol (ethyl alcohol); "
        "3. Add acidified potassium dichromate solution and warm gently; the orange solution turns green as ethanol is oxidized, or add iodine solution and sodium hydroxide to form a yellow precipitate of triiodomethane (iodoform)."
    )
    memo = (
        "1. Sensory odor [1]: Distinct alcoholic / wine-like / beer-like / fruity fermented aroma [1].\n"
        "2. Responsible chemical [1]: Ethanol / ethyl alcohol ($C_2H_5OH$) [1].\n"
        "3. Chemical confirmation test [2]:\n"
        "   - **Dichromate test**: Add acidified potassium dichromate ($K_2Cr_2O_7$) and heat gently; colour changes from orange to green as $Cr^{6+}$ is reduced to $Cr^{3+}$ by ethanol [2].\n"
        "   - *OR* **Iodoform test**: Add iodine solution followed by sodium hydroxide ($NaOH$) and warm; a pale yellow precipitate of triiodomethane ($CHI_3$) with an antiseptic smell forms [2]."
    )
    hints = {
        "tier_1": "Fermenting yeast smells like beer or wine.",
        "tier_2": "The chemical is ethanol. Acidified potassium dichromate turns from orange to green.",
        "tier_3": "1. Alcoholic/wine-like smell. 2. Ethanol. 3. Acidified potassium dichromate turns orange to green.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "46_anaerobic_yeast_ethanol_detection_and_smell", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 4,
        "hints": hints,
        "misconception_tags": ["smell_attributed_to_carbon_dioxide", "confused_ethanol_test_with_benedicts"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Characteristic alcoholic odor described", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Ethanol named", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Chemical test procedure and colour change described", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_47_respirometer_rate_calculation_mm3_per_minute(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_47", seed, 47)
    rng = random.Random(seed)

    bore_radius_mm = rng.choice([0.5, 1.0])
    distance_mm = rng.choice([30, 45, 60, 75])
    time_mins = rng.choice([15, 20, 30])
    seed_mass_g = rng.choice([10, 20, 25])

    volume_mm3 = round(math.pi * (bore_radius_mm ** 2) * distance_mm, 2)
    rate_mm3_min = round(volume_mm3 / time_mins, 2)
    specific_rate = round(rate_mm3_min / seed_mass_g, 3)

    svg_data = build_respirometer_germinating_seeds_svg(seed, manometer_mm=distance_mm)

    prompt = (
        f"A respirometer containing {_fmt_sa(seed_mass_g)} g of germinating seeds and potassium hydroxide has a capillary tube with an internal radius of {_fmt_sa(bore_radius_mm)} mm.\n"
        f"Over a period of {time_mins} minutes, the coloured fluid droplet moved a distance of {distance_mm} mm.\n\n"
        f"1. Calculate the total volume of oxygen gas consumed in mm³ over the {time_mins} minutes. (Use $V = \\pi r^2 h$, with $\\pi \\approx 3,1416$).\n"
        f"2. Calculate the rate of oxygen consumption in mm³/min.\n"
        f"3. Calculate the specific rate of respiration per gram of seed tissue in mm³/min/g."
    )
    ans = (
        f"1. {_fmt_sa(volume_mm3, 2)} mm³; "
        f"2. {_fmt_sa(rate_mm3_min, 2)} mm³/min; "
        f"3. {_fmt_sa(specific_rate, 3)} mm³/min/g."
    )
    memo = (
        f"1. Volume calculation [2]:\n"
        f"   $$V = \\pi r^2 h = 3,1416 \\times ({_fmt_sa(bore_radius_mm)})^2 \\times {distance_mm} = {_fmt_sa(volume_mm3, 2)}\\text{{ mm}}^3$$ [2]\n"
        f"2. Respiration rate calculation [2]:\n"
        f"   $$\\text{{Rate}} = \\frac{{{_fmt_sa(volume_mm3, 2)}\\text{{ mm}}^3}}{{{time_mins}\\text{{ min}}}} = {_fmt_sa(rate_mm3_min, 2)}\\text{{ mm}}^3\\text{{/min}}$$ [2]\n"
        f"3. Specific rate per gram [2]:\n"
        f"   $$\\text{{Specific Rate}} = \\frac{{{_fmt_sa(rate_mm3_min, 2)}}}{{{seed_mass_g}\\text{{ g}}}} = {_fmt_sa(specific_rate, 3)}\\text{{ mm}}^3\\text{{/min/g}}$$ [2]"
    )
    hints = {
        "tier_1": "Use the volume of a cylinder formula V = pi * r^2 * h.",
        "tier_2": "Divide volume by minutes to get rate. Then divide by seed mass in grams.",
        "tier_3": f"1. {_fmt_sa(volume_mm3, 2)} mm³. 2. {_fmt_sa(rate_mm3_min, 2)} mm³/min. 3. {_fmt_sa(specific_rate, 3)} mm³/min/g.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 6,
        "subskill": "47_respirometer_rate_calculation_mm3_per_minute", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints,
        "misconception_tags": ["diameter_used_instead_of_radius", "units_omitted_in_rate_calculation"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Volume of oxygen accurately calculated with units", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Overall rate per minute calculated with units", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Specific rate per gram normalized with units", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_48_temperature_effect_on_cellular_respiration_rate(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_48", seed, 48)
    rng = random.Random(seed)
    opt_temp = rng.choice([35, 37, 40])
    curr_temp = rng.choice([10, 55])
    svg_data = build_respiration_temperature_curve_svg(seed, optimum_temp=opt_temp)

    prompt = (
        f"The effect of temperature on the rate of cellular respiration was measured across temperatures ranging from 5°C to 65°C.\n"
        f"The data showed an optimum temperature of {opt_temp}°C.\n\n"
        "1. Describe the rate of cellular respiration between 5°C and 20°C and explain this rate in terms of enzyme-substrate kinetics.\n"
        f"2. Explain why the rate of cellular respiration increases steeply between 20°C and {opt_temp}°C.\n"
        f"3. Explain why the rate of cellular respiration drops precipitously to near zero at temperatures above 50°C."
    )
    ans = (
        "1. Rate is very low; at low temperatures, molecules have low kinetic energy, resulting in few collisions between respiratory enzymes and substrates; "
        "2. Increasing thermal energy increases molecular kinetic energy, causing more frequent and energetic collisions between enzyme active sites and substrates; "
        "3. High thermal energy disrupts hydrogen and ionic bonds stabilizing tertiary enzyme structure, irreversibly denaturing respiratory enzymes so substrates can no longer bind."
    )
    memo = (
        "1. Low temperature kinetics [2]: Rate is very low / sluggish [1]; molecules possess low kinetic energy, moving slowly with minimal collision frequency between enzymes and substrate molecules [1].\n"
        f"2. Steep rise towards optimum [2]: Added thermal energy increases kinetic energy of enzymes and substrate molecules [1]; the frequency of effective collisions forming enzyme-substrate complexes increases markedly [1].\n"
        "3. High temperature denaturation [2]: Temperatures above 50°C cause extreme thermal vibration that breaks hydrogen and ionic bonds maintaining tertiary protein structure [1]; active sites become irreversibly denatured/distorted and can no longer fit glucose/pyruvate substrates, halting respiration [1]."
    )
    hints = {
        "tier_1": "Enzymes need kinetic energy to collide with substrates. Heat can denature enzymes.",
        "tier_2": "Low heat = low kinetic energy. Optimum = max collisions. High heat = denaturation.",
        "tier_3": "1. Low kinetic energy/few collisions. 2. Increased kinetic energy and collision frequency. 3. Irreversible enzyme denaturation.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "48_temperature_effect_on_cellular_respiration_rate", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 6,
        "hints": hints,
        "misconception_tags": ["enzymes_killed_by_temperature", "denaturation_confused_with_inactivation"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Low temperature kinetic energy explanation", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Rising phase collision frequency explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "High temperature tertiary protein denaturation explanation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_49_experimental_design_controlling_microbial_contamination(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_49", seed, 49)
    svg_data = build_vacuum_thermos_heat_release_svg(seed)

    prompt = (
        "In a student respiration experiment measuring temperature changes in seeds, a student set up Flask A with live germinating beans and Flask B with boiled beans.\n"
        "However, the student forgot to treat the boiled beans with disinfectant.\n"
        "After 4 days, Flask B recorded a higher temperature than Flask A and emitted a foul smell.\n\n"
        "1. Identify the biological error in the student's experimental procedure.\n"
        "2. Explain why Flask B produced heat and developed a foul odor after 4 days.\n"
        "3. Explain how this procedural failure directly compromised the scientific validity of the investigation."
    )
    ans = (
        "1. Failure to surface sterilize / disinfect the boiled seeds in disinfectant (e.g. 1% formalin or bleach); "
        "2. Decomposer microorganisms (bacteria and fungal spores) contaminated the moist dead organic matter, multiplying rapidly and carrying out cellular respiration (and decomposition), which released heat energy and foul-smelling putrefactive gases; "
        "3. Validity was compromised because the control flask tested microbial decay rather than serving as a zero-respiration baseline, introducing an uncontrolled confounding variable."
    )
    memo = (
        "1. Procedural error [1]: Failure to sterilize / soak the boiled seeds in a chemical disinfectant (bleach, ethanol, or formalin) [1].\n"
        "2. Explanation for heat and odor [2]:\n"
        "   - Moist boiled seeds provide an ideal nutrient-rich substrate for saprophytic bacteria and fungal spores [1].\n"
        "   - Rapid microbial proliferation and decomposition involving microbial cellular respiration liberated exothermic heat and foul putrefaction gases [1].\n"
        "3. Impact on validity [2]:\n"
        "   - Internal validity was destroyed because temperature change was influenced by uncontrolled microbial respiration rather than seed metabolism alone [1].\n"
        "   - Flask B could no longer serve as an authentic baseline control for comparison [1]."
    )
    hints = {
        "tier_1": "Dead organic matter rots if microbes are present. Decomposers respire too.",
        "tier_2": "Bacteria and fungi grew on the boiled seeds, releasing heat. The control was invalid.",
        "tier_3": "1. Omitted disinfectant. 2. Bacteria/fungi decomposed seeds, releasing heat/gases. 3. Destroyed validity by adding confounding variable.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 5,
        "subskill": "49_experimental_design_controlling_microbial_contamination", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 5,
        "hints": hints,
        "misconception_tags": ["dead_seeds_respire_spontaneously", "validity_confused_with_reliability"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Omission of disinfectant identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Microbial saprophytic respiration and heat release explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Destruction of internal validity explained", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_50_investigation_validity_reliability_and_seed_mass_normalization(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_50", seed, 50)
    svg_data = build_respirometer_germinating_seeds_svg(seed)

    prompt = (
        "A scientific investigation was designed to compare the respiration rates of pea seeds and sunflower seeds using respirometers.\n\n"
        "1. Identify the independent variable and dependent variable in this investigation.\n"
        "2. State THREE controlled (fixed) variables that must be maintained constant between the two respirometer setups to ensure scientific validity.\n"
        "3. Describe TWO specific measures the researchers must implement to ensure the reliability of their experimental findings."
    )
    ans = (
        "1. Independent variable: Type / species of seed (pea vs sunflower); Dependent variable: Rate of cellular respiration (volume of oxygen consumed per minute); "
        "2. 1. Total starting mass of seeds, 2. Environmental ambient temperature, 3. Volume and concentration of potassium hydroxide solution; "
        "3. 1. Repeat the investigation at least three times (or run multiple simultaneous replicates) and calculate an average, 2. Use a large sample size of seeds rather than just one or two seeds."
    )
    memo = (
        "1. Variables [2]:\n"
        "   - Independent variable: Type / species of seed (pea vs sunflower) [1].\n"
        "   - Dependent variable: Rate of cellular respiration / volume of oxygen absorbed per unit time [1].\n"
        "2. Controlled variables (any 3) [3]:\n"
        "   - Starting biomass / dry mass of seeds [1]\n"
        "   - Ambient temperature of the surrounding room / water bath [1]\n"
        "   - Volume and concentration of potassium hydroxide (absorbent) [1]\n"
        "   - Internal volume of respirometer tube and diameter of capillary tube [1]\n"
        "   - Duration of time the seeds are allowed to respire [1]\n"
        "3. Measures to ensure reliability (any 2) [2]:\n"
        "   - Repeat the investigation three or more times under identical conditions [1]\n"
        "   - Calculate the average / mean rate of respiration across replicates [1]\n"
        "   - Increase sample size by using large cohorts of seeds in each run [1]"
    )
    hints = {
        "tier_1": "Independent variable is what you change; dependent is what you measure. Reliability is about repeats.",
        "tier_2": "Fixed variables include temperature, seed mass, and KOH volume. Repeat 3 times for reliability.",
        "tier_3": "1. IV: seed species; DV: respiration rate. 2. Fixed: mass, temp, KOH volume. 3. Repeat 3 times and calculate average.",
    }
    return {
        "id": qid, "question_id": qid, "term": 2, "caps_weight_percent": 18, "suggested_duration_mins": 6,
        "subskill": "50_investigation_validity_reliability_and_seed_mass_normalization", "mode": mode, "question_type": "short_answer",
        "question": prompt, "question_text": prompt, "correct_answer": ans, "sample_answer": ans,
        "worked_solution": memo, "explanation": memo, "marks": 7,
        "hints": hints,
        "misconception_tags": ["confused_validity_with_reliability", "number_of_seeds_used_instead_of_biomass"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Independent and dependent variables correctly identified", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Three controlled variables stated", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Two reliability measures explained (repeats and average)", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }