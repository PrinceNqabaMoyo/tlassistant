"""Grade 10 Life Sciences: Introduction to Life Sciences (Subskills 01-25)

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. Introduction to life sciences.md
- South African National Curriculum Statement Standards for Life Sciences Grade 10

Covers:
01_branches_and_biological_organisation
02_scientific_hypothesis_formulation
03_independent_dependent_variables
04_controlled_fixed_variables
05_control_group_vs_experimental_group
06_investigation_validity_criteria
07_investigation_reliability_criteria
08_qualitative_vs_quantitative_data
09_scientific_aim_and_investigative_question
10_sa_to_volume_ratio_cube_scaling
11_cell_size_scaling_diffusion_limits
12_cell_shape_adaptations_maximizing_sa
13_light_microscope_components_functions
14_total_magnification_calculation
15_actual_size_magnification_formula
16_microscopy_unit_conversions
17_scale_bar_magnification_and_size
18_biological_drawing_rules
19_light_vs_electron_microscopy
20_wet_mount_slide_preparation
21_resolving_power_vs_magnification
22_2d_laboratory_apparatus_diagrams
23_apparatus_precision_and_selection
24_microscopic_field_of_view_cell_count
25_diagnostic_misconception_experimental_design
"""

import random
from typing import Dict, Any, List

def _make_q(seed: int, num: str, archetype: str, prompt: str, correct: str, options: List[str],
            diagram_spec: Any = None, tags: List[str] = None, hints: List[str] = None,
            marks: int = 2, worked_solution: str = "", steps: List[str] = None, difficulty: str = "medium") -> Dict[str, Any]:
    return {
        "id": f"ls10_intro_{seed}_{num}",
        "archetype": archetype,
        "subskill": archetype,
        "topic": "Introduction to life sciences",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 5,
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


def _build_01_branches_and_biological_organisation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "branch": "Ecology",
            "focus": "interactions between organisms and their abiotic and biotic environment",
            "level": "ecosystem",
            "level_desc": "a biological community of interacting organisms and their physical environment",
            "hierarchy": ["Organism", "Population", "Community", "Ecosystem", "Biosphere"],
            "distractors": ["Physiology", "Microbiology", "Anatomy"],
        },
        {
            "branch": "Physiology",
            "focus": "the physical and chemical biological processes and mechanisms within an organism",
            "level": "organ system",
            "level_desc": "a group of organs working together to perform complex coordinated functions",
            "hierarchy": ["Cell", "Tissue", "Organ", "Organ System", "Organism"],
            "distractors": ["Taxonomy", "Histology", "Genetics"],
        },
        {
            "branch": "Cytology",
            "focus": "the structure, composition, and functional mechanics of individual cells and organelles",
            "level": "cellular",
            "level_desc": "the fundamental microscopic structural and functional unit of all living organisms",
            "hierarchy": ["Macromolecule", "Organelle", "Cell", "Tissue", "Organ"],
            "distractors": ["Entomology", "Ecology", "Morphology"],
        },
        {
            "branch": "Histology",
            "focus": "the microscopic study of groups of specialized cells cooperating to form distinct tissues",
            "level": "tissue",
            "level_desc": "a group of similar cells organized together to execute a specialized collective task",
            "hierarchy": ["Organelle", "Cell", "Tissue", "Organ", "Organ System"],
            "distractors": ["Biochemistry", "Botany", "Zoology"],
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"A biological researcher is investigating {sc['focus']}. "
        f"Which specialized branch of Life Sciences does this study represent, and which level "
        f"of biological organization is primarily scrutinized?"
    )
    correct = f"{sc['branch']}; {sc['level']} level ({sc['level_desc']})"
    options = [
        correct,
        f"{sc['distractors'][0]}; biosphere level (the global planetary ecosystem)",
        f"{sc['distractors'][1]}; molecular level (individual chemical compounds only)",
        f"{sc['distractors'][2]}; population level (groups of single-species individuals only)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="01", archetype="01_branches_and_biological_organisation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_ecology_with_physiology", "hierarchical_level_confusion"], hints=[
            "Review the primary sub-disciplines of biological inquiry.",
            "Recall the hierarchical progression: Molecule -> Organelle -> Cell -> Tissue -> Organ -> Organ System -> Organism -> Population -> Community -> Ecosystem -> Biosphere.",
            f"The field analyzing {sc['focus']} is specifically designated as {sc['branch']}.",
        ],
        marks=2, worked_solution=(
            f"1. Biological branches: {sc['branch']} studies {sc['focus']}.\n"
            f"2. Biological hierarchy progresses from fundamental sub-cellular components up to the global biosphere.\n"
            f"3. Thus, {correct} correctly matches the discipline and organizational echelon."
        ), steps=[
            f"Identify study focus: {sc['focus']}",
            f"Match with specialized branch: {sc['branch']}",
            f"Correlate with correct organizational tier: {sc['level']}",
        ], difficulty="easy"
    )

def _build_02_scientific_hypothesis_formulation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    investigations = [
        {
            "context": "measuring the rate of oxygen bubble production by Elodea pondweed at varying distances from a light source",
            "iv": "light intensity (distance from the lamp)",
            "dv": "rate of photosynthesis (oxygen bubbles per minute)",
            "valid_hyp": "Increasing light intensity will increase the rate of photosynthesis in Elodea pondweed.",
            "invalid_hyp_1": "Why does pondweed produce more bubbles when moved closer to the lamp?",
            "invalid_hyp_2": "Elodea is an attractive aquatic plant that likes sunny conditions.",
            "invalid_hyp_3": "Light distance was measured in centimetres using a standard meter ruler.",
        },
        {
            "context": "measuring the volume of carbon dioxide released by baker's yeast in glucose solutions of different concentrations",
            "iv": "glucose concentration (percentage)",
            "dv": "rate of cellular respiration (volume of CO2 produced in 10 minutes)",
            "valid_hyp": "An increase in glucose concentration causes an increase in the rate of carbon dioxide production by yeast up to a plateau.",
            "invalid_hyp_1": "Does yeast prefer sugar or starch when fermenting in warm water?",
            "invalid_hyp_2": "Yeast enzymes are living proteins that require food to stay active.",
            "invalid_hyp_3": "A syringe was used to collect gas every 2 minutes for 10 minutes.",
        },
        {
            "context": "measuring the percentage seed germination of Acacia karroo seeds treated with different concentrations of smoke water",
            "iv": "concentration of smoke water solution",
            "dv": "percentage of seeds that germinate within 7 days",
            "valid_hyp": "Higher concentrations of smoke water will increase the germination percentage of Acacia karroo seeds.",
            "invalid_hyp_1": "Can indigenous seeds germinate faster after bushfires occur in South Africa?",
            "invalid_hyp_2": "Smoke water is a traditional botanical treatment used in conservation ecology.",
            "invalid_hyp_3": "Ten seeds were placed in each petri dish on moist filter paper.",
        },
    ]
    inv = rng.choice(investigations)

    prompt = (
        f"A group of Grade 10 learners designs an investigation {inv['context']}. "
        f"Which statement represents a scientifically valid, testable hypothesis for this investigation?"
    )
    correct = inv["valid_hyp"]
    options = [
        correct,
        inv["invalid_hyp_1"],
        inv["invalid_hyp_2"],
        inv["invalid_hyp_3"],
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="02", archetype="02_scientific_hypothesis_formulation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["hypothesis_phrased_as_question", "hypothesis_confused_with_method"], hints=[
            "A scientific hypothesis must be a testable statement, never an interrogative question.",
            "It must express a clear directional or relational prediction between the independent variable and dependent variable.",
            "A methodology description or general value judgment is not a hypothesis.",
        ],
        marks=2, worked_solution=(
            f"1. A hypothesis is a testable proposed relationship between two variables: the independent variable ({inv['iv']}) and the dependent variable ({inv['dv']}).\n"
            f"2. Statements ending in question marks are investigative questions, not hypotheses.\n"
            f"3. Methodological descriptions describe procedures, not proposed causal relationships.\n"
            f"4. Therefore, '{correct}' is the only scientifically valid hypothesis."
        ), steps=[
            f"Identify independent variable: {inv['iv']}",
            f"Identify dependent variable: {inv['dv']}",
            "Select testable, directional declarative statement linking both variables",
        ], difficulty="medium"
    )

def _build_03_independent_dependent_variables(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "investigation": "Learners investigate how varying temperatures (10 °C, 20 °C, 30 °C, 40 °C, 50 °C) affect the time taken for amylase to completely digest a 1% starch solution.",
            "iv": "Temperature of the reaction mixture (°C)",
            "dv": "Time taken for starch to be completely digested (seconds)",
            "fixed": "Volume of starch, volume of amylase, pH of buffer solution",
        },
        {
            "investigation": "Learners expose potted bean seedlings to different colours of light (red, blue, green, white) while measuring the increase in stem height over 14 days.",
            "iv": "Colour (wavelength) of light",
            "dv": "Increase in stem height (cm)",
            "fixed": "Light intensity, ambient temperature, water volume, soil type",
        },
        {
            "investigation": "Learners place red blood cells into sodium chloride solutions of varying concentrations (0.1%, 0.5%, 0.9%, 1.5%, 3.0%) and record the percentage of haemolysed cells.",
            "iv": "Sodium chloride concentration (%)",
            "dv": "Percentage of haemolysed red blood cells (%)",
            "fixed": "Volume of blood cell suspension, temperature, incubation time",
        },
        {
            "investigation": "Learners test the transpiration rate of leafy shoots under different wind speeds created by a multi-speed electric fan, measuring water uptake using a potometer.",
            "iv": "Wind speed (m/s)",
            "dv": "Rate of water uptake by shoot (mm/min in capillary tube)",
            "fixed": "Plant shoot species, leaf surface area, ambient temperature, light intensity",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"Consider the following scientific inquiry:\n\n"
        f"\"{sc['investigation']}\"\n\n"
        f"Correctly identify the independent variable and the dependent variable in this investigation."
    )
    correct = f"Independent variable: {sc['iv']}; Dependent variable: {sc['dv']}"
    options = [
        correct,
        f"Independent variable: {sc['dv']}; Dependent variable: {sc['iv']}",
        f"Independent variable: {sc['fixed']}; Dependent variable: {sc['iv']}",
        f"Independent variable: {sc['iv']}; Dependent variable: {sc['fixed']}",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="03", archetype="03_independent_dependent_variables",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["inverting_independent_and_dependent_variables", "confusing_fixed_with_independent"], hints=[
            "The independent variable is the factor deliberately altered or manipulated by the experimenter (plotted on the x-axis).",
            "The dependent variable is the responding biological outcome measured by the experimenter (plotted on the y-axis).",
            "Fixed variables are kept identical across all setups to prevent interference.",
        ],
        marks=2, worked_solution=(
            f"1. Independent variable: {sc['iv']} is changed systematically by the investigator.\n"
            f"2. Dependent variable: {sc['dv']} is the response measured to gauge the effect.\n"
            f"3. Swapping these variables or substituting controlled parameters is a fatal experimental design error."
        ), steps=[
            f"Find manipulated parameter: {sc['iv']} (Independent)",
            f"Find measured response: {sc['dv']} (Dependent)",
            "Formulate correct paired identification",
        ], difficulty="easy"
    )

def _build_04_controlled_fixed_variables(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "title": "Enzyme Catalase Activity",
            "description": "An experiment tests the effect of substrate concentration (hydrogen peroxide: 1%, 2%, 3%, 4%) on the volume of oxygen gas produced by potato catalase.",
            "manipulated": "Concentration of hydrogen peroxide",
            "critical_fixed": [
                "Mass and surface area of potato tissue disks",
                "Temperature of the water bath (maintained at 25 °C)",
                "pH of the reaction mixture using a neutral buffer",
            ],
            "reason": "If temperature or potato surface area fluctuated between test tubes, any variation in oxygen volume could be caused by enzyme kinetic energy or active site availability rather than substrate concentration alone, invalidating the test.",
        },
        {
            "title": "Plant Phototropism",
            "description": "An experiment tests the effect of unilateral light direction on the curvature angle of coleoptile shoots over 48 hours.",
            "manipulated": "Direction of incident light",
            "critical_fixed": [
                "Species, age, and initial height of coleoptiles",
                "Soil moisture volume and nutrient concentration",
                "Ambient room temperature and humidity",
            ],
            "reason": "If moisture or temperature differed across sides, differential cell elongation could be driven by hydrotropism or heat gradients rather than auxin redistribution from light.",
        },
        {
            "title": "Osmosis in Potato Strips",
            "description": "An experiment tests the effect of sucrose solution concentration (0.0 M to 1.0 M) on the percentage change in mass of potato tissue cylinders.",
            "manipulated": "Sucrose solution concentration (molarity)",
            "critical_fixed": [
                "Initial length, diameter, and surface area of cylinders (using same cork borer)",
                "Duration of immersion in solutions (exactly 60 minutes)",
                "Blotting technique with paper towel prior to weighing",
            ],
            "reason": "If cylinders had unequal initial surface areas or remained in solution for unequal times, water diffusion rates would differ independently of solute gradient concentration.",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"In an investigation examining **{sc['title']}**:\n\n"
        f"{sc['description']}\n\n"
        f"Which group of variables must be strictly controlled (fixed) across all experimental setups, "
        f"and what is the primary scientific rationale for keeping them constant?"
    )
    correct = (
        f"Fixed: {', '.join(sc['critical_fixed'])}. "
        f"Rationale: {sc['reason']}"
    )
    options = [
        correct,
        f"Fixed: Only {sc['manipulated']}. Rationale: Altering multiple environmental factors simultaneously accelerates comparative data collection.",
        f"Fixed: None, provided the experimenter repeats the test 5 times and calculates a median value.",
        f"Fixed: The dependent variable readings. Rationale: Keeping measured results constant demonstrates high precision.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="04", archetype="04_controlled_fixed_variables",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_controlled_variables_with_control_group", "fixing_dependent_variable"], hints=[
            "Controlled (fixed) variables are extraneous factors that could influence the dependent variable if left unmonitored.",
            "Keeping fixed variables identical ensures internal validity (a 'fair test').",
            "Only one independent variable may be deliberately altered across experimental setups.",
        ],
        marks=2, worked_solution=(
            f"1. To ensure fair testing and scientific validity, all extraneous variables must remain identical.\n"
            f"2. Controlled variables: {', '.join(sc['critical_fixed'])}.\n"
            f"3. Scientific rationale: {sc['reason']}"
        ), steps=[
            "Identify extraneous factors influencing the outcome",
            "Select parameters that must be held identical",
            "State clear scientific rationale linking fixed variables to internal validity",
        ], difficulty="medium"
    )

def _build_05_control_group_vs_experimental_group(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "topic": "Effect of gibberellin hormone on dwarf pea plant height",
            "exp_setup": "Dwarf pea seedlings sprayed daily with 10 ppm gibberellin hormone solution.",
            "control_setup": "Identical dwarf pea seedlings grown under the same conditions sprayed daily with distilled water.",
            "purpose": "To serve as a baseline comparison confirming that shoot elongation is directly caused by the gibberellin hormone and not by the water spray or handling.",
            "distractor_purpose": "To ensure that dwarf pea plants mutate into tall pea plants permanently.",
        },
        {
            "topic": "Action of salivary amylase on starch digestion",
            "exp_setup": "Test tube containing 5 ml starch solution + 2 ml active fresh human saliva, incubated at 37 °C.",
            "control_setup": "Test tube containing 5 ml starch solution + 2 ml boiled (denatured) saliva, incubated at 37 °C.",
            "purpose": "To confirm that starch breakdown is specifically catalyzed by the active biological enzyme rather than spontaneous chemical hydrolysis at 37 °C.",
            "distractor_purpose": "To provide extra glucose for bacteria living inside the test tube.",
        },
        {
            "topic": "Necessity of chlorophyll for starch synthesis in leaves",
            "exp_setup": "Green pigmented areas of a destarched variegated Pelargonium leaf exposed to sunlight for 6 hours.",
            "control_setup": "White non-pigmented areas of the exact same destarched variegated Pelargonium leaf exposed to identical sunlight for 6 hours.",
            "purpose": "To provide an internal negative control proving that starch synthesis cannot occur without chlorophyll when all other environmental factors are equal.",
            "distractor_purpose": "To measure the rate of transpiration through white stomata.",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"In an investigation testing the **{sc['topic']}**:\n\n"
        f"**Experimental setup:** {sc['exp_setup']}\n"
        f"**Control setup:** {sc['control_setup']}\n\n"
        f"What is the indispensable scientific function of including this control setup in the investigation?"
    )
    correct = sc["purpose"]
    options = [
        correct,
        sc["distractor_purpose"],
        "To increase the total sample size so that statistical reliability is doubled.",
        "To replace the need for measuring the dependent variable in the experimental setup.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="05", archetype="05_control_group_vs_experimental_group",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_control_with_sample_size", "omitting_baseline_comparison"], hints=[
            "A control setup is kept identical to the experimental setup in every way except it lacks the active independent variable.",
            "It establishes a definitive baseline to prove that the observed effect is solely due to the tested treatment.",
            "A control setup does not simply 'increase sample size'.",
        ],
        marks=2, worked_solution=(
            f"1. Experimental group receives the active treatment: {sc['exp_setup']}.\n"
            f"2. Control group lacks the active treatment: {sc['control_setup']}.\n"
            f"3. Crucial scientific purpose: {sc['purpose']}"
        ), steps=[
            "Distinguish experimental treatment from baseline control",
            "Recognize baseline comparison role",
            "Select rationale establishing causality",
        ], difficulty="medium"
    )

def _build_06_investigation_validity_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "flaw": "A learner tested the effect of fertilizer brand on tomato yield. Brand A was applied to plants in direct sunlight with daily watering; Brand B was applied to plants in shade with twice-weekly watering.",
            "issue": "Internal validity was severely compromised because multiple extraneous variables (sunlight exposure and water volume) were not kept constant.",
            "remedy": "Grow both sets of plants under identical sunlight, temperature, soil composition, and watering regimes so only fertilizer brand varies.",
        },
        {
            "flaw": "To measure the effect of exercise on heart rate, a researcher measured pulse using a finger touch method on some subjects and a calibrated digital ECG monitor on other subjects.",
            "issue": "Internal validity was compromised because the instrument of measurement was not standardized across test subjects.",
            "remedy": "Use the exact same calibrated digital heart rate monitor for every participant at identical resting and post-exercise intervals.",
        },
        {
            "flaw": "To test the effect of temperature on catalase activity, test tubes were placed in water baths at 20 °C, 30 °C, and 40 °C, but each tube used a different type of plant tissue (potato in tube 1, liver in tube 2, apple in tube 3).",
            "issue": "Internal validity was compromised because the tissue source and initial enzyme concentration were varied alongside temperature.",
            "remedy": "Use identical cylinders extracted from the exact same potato tuber for all temperature water baths.",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"A scientific investigation was conducted as follows:\n\n"
        f"\"{sc['flaw']}\"\n\n"
        f"Why is the **validity** of this investigation invalid, and what corrective measure must be taken?"
    )
    correct = f"Reason: {sc['issue']}; Remedy: {sc['remedy']}"
    options = [
        correct,
        f"Reason: The researcher only tested one trial instead of 100 trials; Remedy: Repeat the identical flawed procedure 100 times to achieve validity.",
        f"Reason: Scientific hypotheses cannot be tested on living biological specimens; Remedy: Use synthetic mathematical simulations only.",
        f"Reason: Tomato plants and catalase enzymes cannot produce measurable quantitative data; Remedy: Replace quantitative data with qualitative sketches.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="06", archetype="06_investigation_validity_criteria",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_validity_with_reliability", "ignoring_confounding_variables"], hints=[
            "Validity refers to whether an experiment actually tests what it set out to test (absence of confounding variables).",
            "Reliability refers to whether repeated measurements yield consistent results.",
            "Repeating an un-controlled, invalid experiment 100 times does not make it valid.",
        ],
        marks=2, worked_solution=(
            f"1. Validity addresses experimental design soundness: did the investigator isolate the independent variable?\n"
            f"2. Flaw analysis: {sc['issue']}\n"
            f"3. Corrective measure: {sc['remedy']}"
        ), steps=[
            "Identify uncontrolled confounding variables",
            "Distinguish validity (fair test design) from reliability (sample repetition)",
            "Formulate necessary methodological correction",
        ], difficulty="medium"
    )

def _build_07_investigation_reliability_criteria(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "investigation": "A learner tests the effect of pH on pepsin enzyme digestion by setting up a single test tube at pH 2, a single test tube at pH 7, and a single test tube at pH 9, recording digestion time once.",
            "reliability_deficiency": "Sample size is n=1 per treatment with zero repeated trials, making results highly susceptible to random experimental error and anomalous readings.",
            "remedy": "Repeat the investigation at least 3 to 5 times under identical conditions for each pH level, or use 10 replicate test tubes per pH level and calculate the average (mean) digestion time.",
        },
        {
            "investigation": "A botanist investigates seed germination in Protea repens by placing exactly one seed in a petri dish treated with smoke extract and one seed in untreated water.",
            "reliability_deficiency": "Testing a single biological individual (sample size n=1) cannot account for natural genetic variation or individual seed viability defects.",
            "remedy": "Increase sample size to at least 50 seeds per treatment group, replicate the trial across multiple batches, and calculate percentage germination.",
        },
        {
            "investigation": "A researcher measures the resting pulse rate of 1 athlete before and after drinking an energy drink, concluding that the energy drink raises heart rate by 18 bpm in South African teenagers.",
            "reliability_deficiency": "Extrapolating a population conclusion from a single individual trial lacks statistical reliability and fails to replicate across a representative sample.",
            "remedy": "Test a representative cohort of at least 30 to 50 athletes, perform repeated baseline measurements over consecutive days, and calculate statistical averages.",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"Consider the following experimental setup:\n\n"
        f"\"{sc['investigation']}\"\n\n"
        f"How can the **reliability** of the results obtained in this biological investigation be significantly improved?"
    )
    correct = sc["remedy"]
    options = [
        correct,
        "Change the independent variable and dependent variable midway through the test to see if trends persist.",
        "Add multiple new uncontrolled variables like varying room temperature and lighting to broaden the test scope.",
        "Round all measured values up to the nearest whole integer to eliminate decimal variations.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="07", archetype="07_investigation_reliability_criteria",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_reliability_with_accuracy", "single_sample_overgeneralization"], hints=[
            "Reliability is achieved through repetition, replication, large sample sizes, and averaging results.",
            "A test with a sample size of one can never yield scientifically reliable conclusions.",
            "Examine which option specifies repeating trials or increasing sample size.",
        ],
        marks=2, worked_solution=(
            f"1. Flaw: {sc['reliability_deficiency']}\n"
            f"2. Principle: Reliability in Life Sciences requires repeated trials, multiple replicates, or large sample sizes to minimize random error and anomaly bias.\n"
            f"3. Correct improvement: {sc['remedy']}"
        ), steps=[
            "Diagnose sample size deficiency",
            "Recall standard reliability protocols: repetition, sample size expansion, averaging",
            "Select protocol delivering statistical reliability",
        ], difficulty="easy"
    )

def _build_08_qualitative_vs_quantitative_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    pairs = [
        {
            "qualitative": "The Benedict's solution changed from clear blue to cloudy green, then yellow, and finally to an orange-red precipitate.",
            "quantitative": "The mass of glucose dissolved was 2.5 g, producing an absorbance reading of 0.84 at 540 nm on a spectrophotometer.",
            "context": "testing reducing sugars in ripe fruit juice",
        },
        {
            "qualitative": "The aquatic pondweed Elodea produced vigorous bubbling and the leaves appeared dark green and turgid.",
            "quantitative": "The rate of gas release was exactly 42 bubbles per minute at a measured distance of 15 cm from the lamp.",
            "context": "investigating photosynthesis in aquatic plants",
        },
        {
            "qualitative": "The potato cylinder immersed in 1.0 M sucrose became soft, flexible, flaccid, and shrivelled.",
            "quantitative": "The potato cylinder decreased in mass from 4.80 g to 3.65 g, representing a -23.96% mass loss.",
            "context": "investigating osmosis across plant cell membranes",
        },
    ]
    p = rng.choice(pairs)

    prompt = (
        f"A biology class collected observations while {p['context']}.\n\n"
        f"Observation 1: \"{p['qualitative']}\"\n"
        f"Observation 2: \"{p['quantitative']}\"\n\n"
        f"Which statement correctly classifies these two forms of scientific data and explains their difference?"
    )
    correct = (
        "Observation 1 is qualitative data (descriptive sensory observations without numerical measurement); "
        "Observation 2 is quantitative data (numerical measurements expressed with standardized units)."
    )
    options = [
        correct,
        "Observation 1 is quantitative data (numbers); Observation 2 is qualitative data (descriptions).",
        "Both Observation 1 and 2 are qualitative data because they describe biological specimens.",
        "Both Observation 1 and 2 are quantitative data because both were recorded in a laboratory notebook.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="08", archetype="08_qualitative_vs_quantitative_data",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_qualitative_and_quantitative_data"], hints=[
            "Quantitative data involves quantities, numbers, and measured units (e.g., 42 bubbles/min, 2.5 g).",
            "Qualitative data involves qualities, verbal descriptions, colours, and physical appearances.",
            "Look for numerical quantities and standardized units in Observation 2.",
        ],
        marks=2, worked_solution=(
            "1. Qualitative data captures descriptive attributes (e.g. colour shift, texture, flaccidity) without numerical quantification.\n"
            "2. Quantitative data measures physical quantities with calibrated instruments (e.g. 2.5 g, 42 bubbles/min, 0.84 absorbance).\n"
            f"3. Thus, {correct}"
        ), steps=[
            "Analyze Observation 1 for descriptive versus numerical nature",
            "Analyze Observation 2 for numerical measurement with units",
            "Classify correctly as qualitative versus quantitative",
        ], difficulty="easy"
    )

def _build_09_scientific_aim_and_investigative_question(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    investigations = [
        {
            "scenario": "investigating how changing the concentration of sodium chloride (0%, 1%, 3%, 5%) affects the percentage of water absorbed by dried kidney beans over 24 hours",
            "aim": "To determine the effect of sodium chloride concentration on the percentage of water absorbed by kidney beans over 24 hours.",
            "investigative_q": "What is the effect of sodium chloride concentration on the percentage of water absorbed by kidney beans over 24 hours?",
            "bad_aim": "To show that salt is bad for beans and kills plant cells.",
            "bad_q": "Why do beans taste salty when soaked in water?",
        },
        {
            "scenario": "investigating how differing soil moisture percentages (10%, 20%, 30%, 40%) influence the burrowing depth of earthworms (Lumbricus terrestris) in a terrarium",
            "aim": "To investigate the effect of soil moisture percentage on the burrowing depth of earthworms.",
            "investigative_q": "How does soil moisture percentage affect the burrowing depth of earthworms?",
            "bad_aim": "To prove that earthworms like muddy dirt better than dry sand.",
            "bad_q": "Are earthworms slimy when handled by learners?",
        },
    ]
    inv = rng.choice(investigations)

    prompt = (
        f"A group of learners conducts an investigation {inv['scenario']}.\n\n"
        f"Which pair accurately pairs the formal **Scientific Aim** and the **Investigative Question** for this inquiry?"
    )
    correct = f"Aim: {inv['aim']} | Investigative Question: {inv['investigative_q']}"
    options = [
        correct,
        f"Aim: {inv['bad_aim']} | Investigative Question: {inv['investigative_q']}",
        f"Aim: {inv['aim']} | Investigative Question: {inv['bad_q']}",
        f"Aim: {inv['bad_aim']} | Investigative Question: {inv['bad_q']}",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="09", archetype="09_scientific_aim_and_investigative_question",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["aim_confused_with_personal_opinion", "untestable_investigative_question"], hints=[
            "A scientific aim begins with 'To determine...', 'To investigate...', or 'To measure...', explicitly naming both independent and dependent variables.",
            "An investigative question is a grammatically precise question linking the independent variable to the dependent variable.",
            "Subjective emotional language ('bad for beans', 'like muddy dirt') has no place in scientific aims.",
        ],
        marks=2, worked_solution=(
            f"1. A scientific aim must state the specific relationship being investigated: {inv['aim']}\n"
            f"2. The investigative question poses this relationship as a focused inquiry: {inv['investigative_q']}\n"
            "3. Vague subjective statements are unscientific."
        ), steps=[
            "Formulate aim stating 'To investigate the effect of [IV] on [DV]'",
            "Formulate investigative question querying 'How does [IV] affect [DV]?'",
            "Eliminate subjective and informal options",
        ], difficulty="easy"
    )

def _build_10_sa_to_volume_ratio_cube_scaling(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Cubes of side lengths: e.g. 1 cm, 2 cm, 3 cm or 2, 4, 6
    s1 = rng.choice([1, 2])
    s2 = s1 * 2
    s3 = s1 * 3

    # Calculations for cube 1
    sa1 = 6 * (s1 ** 2)
    vol1 = s1 ** 3
    ratio1 = sa1 / vol1

    # Calculations for cube 2
    sa2 = 6 * (s2 ** 2)
    vol2 = s2 ** 3
    ratio2 = sa2 / vol2

    # Calculations for cube 3
    sa3 = 6 * (s3 ** 2)
    vol3 = s3 ** 3
    ratio3 = sa3 / vol3

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="220">
  <!-- seed:{seed} -->
  <rect width="540" height="220" fill="#f8fafc" rx="8"/>
  <text x="270" y="24" text-anchor="middle" font-family="sans-serif" font-size="14" font-weight="bold" fill="#0f172a">Cell Scaling Model: Surface Area to Volume Ratio</text>
  
  <!-- Cube 1 -->
  <rect x="50" y="100" width="30" height="30" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.5"/>
  <text x="65" y="145" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b">s = {s1} cm</text>
  <text x="65" y="162" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">SA = {sa1} cm²</text>
  <text x="65" y="177" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">V = {vol1} cm³</text>
  <text x="65" y="195" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1d4ed8">SA/V = {ratio1:g}</text>

  <!-- Cube 2 -->
  <rect x="180" y="70" width="60" height="60" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.5"/>
  <text x="210" y="145" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b">s = {s2} cm</text>
  <text x="210" y="162" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">SA = {sa2} cm²</text>
  <text x="210" y="177" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">V = {vol2} cm³</text>
  <text x="210" y="195" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1d4ed8">SA/V = {ratio2:g}</text>

  <!-- Cube 3 -->
  <rect x="340" y="40" width="90" height="90" fill="#3b82f6" stroke="#1d4ed8" stroke-width="1.5"/>
  <text x="385" y="145" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b">s = {s3} cm</text>
  <text x="385" y="162" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">SA = {sa3} cm²</text>
  <text x="385" y="177" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#475569">V = {vol3} cm³</text>
  <text x="385" y="195" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1d4ed8">SA/V = {ratio3:g}</text>
</svg>'''

    target_cube = rng.choice([2, 3])
    if target_cube == 2:
        t_side = s2
        t_sa = sa2
        t_vol = vol2
        t_ratio = ratio2
    else:
        t_side = s3
        t_sa = sa3
        t_vol = vol3
        t_ratio = ratio3

    prompt = (
        f"Agar jelly cubes soaked in sodium hydroxide and phenolphthalein are used to model diffusion in living cells. "
        f"Refer to the accompanying vector diagram showing three model cells of side lengths {s1} cm, {s2} cm, and {s3} cm.\n\n"
        f"Calculate the **surface area**, **volume**, and **surface area to volume ratio (SA/V)** for the cube with side length **s = {t_side} cm**, "
        f"and deduce what happens to the SA/V ratio as a cell grows larger in volume."
    )
    correct = (
        f"SA = {t_sa} cm²; Volume = {t_vol} cm³; SA/V = {t_ratio:g} cm⁻¹. "
        f"As cell size increases, volume expands much faster than surface area ($s^3$ vs $6s^2$), causing the SA/V ratio to drastically decrease."
    )
    distractor_ratio = round(t_vol / t_sa, 2)
    options = [
        correct,
        f"SA = {t_sa} cm²; Volume = {t_vol} cm³; SA/V = {distractor_ratio} cm⁻¹. As cell size increases, the SA/V ratio remains completely constant.",
        f"SA = {t_vol} cm²; Volume = {t_sa} cm³; SA/V = {t_ratio:g} cm⁻¹. As cell size increases, the SA/V ratio exponentially increases.",
        f"SA = {t_sa * 2} cm²; Volume = {t_vol * 2} cm³; SA/V = 1.0 cm⁻¹. Surface area and volume grow at perfectly identical linear rates.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="10", archetype="10_sa_to_volume_ratio_cube_scaling",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg}, tags=["inverting_sa_and_volume_ratio", "assuming_sa_v_ratio_remains_constant_with_growth"], hints=[
            f"Surface Area of a cube = 6 × s² = 6 × ({t_side})².",
            f"Volume of a cube = s³ = ({t_side})³.",
            "Divide Total Surface Area by Volume to find the SA/V ratio.",
        ],
        marks=3, worked_solution=(
            f"1. Surface Area = 6 × s² = 6 × ({t_side})² = 6 × {t_side**2} = {t_sa} cm².\n"
            f"2. Volume = s³ = ({t_side})³ = {t_vol} cm³.\n"
            f"3. SA/V ratio = {t_sa} / {t_vol} = {t_ratio:g} cm⁻¹.\n"
            f"4. Geometric consequence: Linear dimension scaling causes volume to grow cubically while surface area grows quadratically, leading to a steep decline in SA/V ratio."
        ), steps=[
            f"Calculate Surface Area: 6 × ({t_side})² = {t_sa} cm²",
            f"Calculate Volume: ({t_side})³ = {t_vol} cm³",
            f"Calculate SA/V ratio: {t_sa} / {t_vol} = {t_ratio:g}",
            "State biological scaling law: SA/V ratio decreases as cell volume increases",
        ], difficulty="medium"
    )

def _build_11_cell_size_scaling_diffusion_limits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nutrients = rng.choice([
        {"gas": "oxygen", "waste": "carbon dioxide", "organism": "unicellular amoeba"},
        {"gas": "dissolved oxygen", "waste": "metabolic urea", "organism": "paramecium"},
        {"gas": "carbon dioxide", "waste": "excess oxygen", "organism": "unicellular chlorella alga"},
    ])

    prompt = (
        f"A unicellular {nutrients['organism']} relies strictly on simple diffusion across its plasma membrane "
        f"to absorb {nutrients['gas']} and excrete {nutrients['waste']}. "
        f"Explain why physical diffusion limits the maximum volume a single cell can attain before it must divide."
    )
    correct = (
        f"As cell volume expands, metabolic demand for {nutrients['gas']} increases with volume ($s^3$), while the membrane surface area "
        f"available for diffusion increases only with area ($s^2$). Beyond a critical size, the diminished SA/V ratio makes diffusion across the cytoplasm "
        f"too slow to sustain cellular respiration and remove toxic wastes, forcing the cell to divide or die."
    )
    options = [
        correct,
        f"Larger cells have higher SA/V ratios, which causes {nutrients['gas']} to rush in too quickly, causing the cell membrane to rupture from internal gas pressure.",
        f"Diffusion speed increases exponentially with distance, so a giant cell would burn through all {nutrients['gas']} in less than a second.",
        f"Cell division is triggered strictly by sunlight exposure and has no relationship to diffusion distances or membrane surface area.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="11", archetype="11_cell_size_scaling_diffusion_limits",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["belief_that_large_cells_diffuse_faster", "unawareness_of_diffusion_distance_constraints"], hints=[
            "Diffusion is effective only over microscopic distances (< 100 micrometers).",
            "Metabolic consumption depends on cytoplasm volume, while exchange depends on membrane surface area.",
            "As a cell grows, the decrease in SA/V ratio creates a fatal bottleneck in transport.",
        ],
        marks=2, worked_solution=(
            "1. Volume increases proportionally to the cube of the radius ($r^3$), determining metabolic consumption rate.\n"
            "2. Surface area increases proportionally only to the square of the radius ($r^2$), determining exchange capacity.\n"
            "3. If a cell grows too large, diffusion distance to the centre becomes too long and SA/V too small to supply adequate nutrients or clear toxic wastes, imposing an absolute upper limit on cell size."
        ), steps=[
            "Identify volume-to-area scaling divergence",
            "Relate diffusion distance to metabolic supply constraints",
            "Conclude that small cell size preserves high SA/V essential for viable exchange",
        ], difficulty="medium"
    )

def _build_12_cell_shape_adaptations_maximizing_sa(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    adaptations = [
        {
            "cell": "Intestinal epithelial cells (enterocytes)",
            "adaptation": "microvilli (microscopic apical plasma membrane foldings)",
            "function": "dramatically increases the absorptive surface area for digested nutrients (glucose, amino acids) without increasing cell volume",
        },
        {
            "cell": "Human mature erythrocytes (red blood cells)",
            "adaptation": "biconcave disc shape and absence of a nucleus",
            "function": "maximizes surface area to volume ratio for rapid oxygen and carbon dioxide diffusion, while shortening the internal diffusion distance to haemoglobin",
        },
        {
            "cell": "Root hair cells in plant epidermis",
            "adaptation": "long, tubular lateral cytoplasmic extension of the cell wall and membrane",
            "function": "vastly increases the surface area in contact with soil moisture and dissolved mineral ions, optimizing rapid water absorption by osmosis",
        },
        {
            "cell": "Alveolar type I pneumocytes in mammalian lungs",
            "adaptation": "extremely flattened, thin squamous morphology (less than 0.5 micrometres thick)",
            "function": "maximizes surface area while providing a minimal diffusion distance for instantaneous gaseous exchange of O2 and CO2",
        },
    ]
    ad = rng.choice(adaptations)

    prompt = (
        f"Many specialized eukaryotic cells overcome the geometric limitation of cell size by modifying their shape. "
        f"Consider **{ad['cell']}**.\n\n"
        f"What structural adaptation does this cell possess to optimize its surface-area-to-volume ratio, and how does this adaptation enhance its biological function?"
    )
    correct = f"Adaptation: {ad['adaptation']}. Functional benefit: {ad['function']}."
    distractor_adap = rng.choice([x for x in adaptations if x != ad])
    options = [
        correct,
        f"Adaptation: Spherical balloon morphology. Functional benefit: Minimizes surface area so water cannot enter or leave the cell.",
        f"Adaptation: {distractor_adap['adaptation']}. Functional benefit: Eliminates the need for cell membranes entirely.",
        "Adaptation: Thick lignified secondary wall. Functional benefit: Prevents all diffusion to protect the cell from bursting.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="12", archetype="12_cell_shape_adaptations_maximizing_sa",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["assuming_all_cells_are_spherical", "misunderstanding_morphological_adaptations"], hints=[
            "Spherical shapes minimize surface area for a given volume.",
            "Flattening, elongating, or folding membranes (like microvilli, root hairs, biconcave discs) maximizes SA/V.",
            f"Think about the specific structural modification of {ad['cell']}.",
        ],
        marks=2, worked_solution=(
            f"1. Specialized cells alter geometry away from a sphere to maximize SA/V.\n"
            f"2. {ad['cell']} possesses {ad['adaptation']}.\n"
            f"3. Functional result: {ad['function']}."
        ), steps=[
            f"Recall specialized morphology of {ad['cell']}",
            f"Identify structural adaptation: {ad['adaptation']}",
            f"Connect adaptation to enhanced transport function: {ad['function']}",
        ], difficulty="medium"
    )

def _build_13_light_microscope_components_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    components = [
        {
            "part": "Diaphragm (iris diaphragm)",
            "function": "regulates the amount and intensity of light passing through the condenser onto the specimen stage",
            "distractor": "magnifies the specimen by 1000x using oil immersion",
        },
        {
            "part": "Coarse adjustment knob",
            "function": "moves the stage rapidly up or down over large distances to bring the specimen into approximate focus under low-power objectives only",
            "distractor": "adjusts the fine wavelength of light emitted by the light bulb",
        },
        {
            "part": "Fine adjustment knob",
            "function": "moves the stage by minute increments to sharpen and precisely resolve the focus of the biological specimen, especially under medium and high-power objectives",
            "distractor": "rotates the revolving nosepiece to swap objective lenses",
        },
        {
            "part": "Condenser",
            "function": "gathers, focuses, and concentrates light rays from the light source onto the exact plane of the specimen slide",
            "distractor": "holds the microscope slide securely onto the mechanical stage",
        },
        {
            "part": "Revolving nosepiece",
            "function": "holds the objective lenses and rotates smoothly to switch between low, medium, and high-power magnifications",
            "distractor": "magnifies the biological specimen directly into the viewer's retina",
        },
    ]
    comp = rng.choice(components)

    prompt = (
        f"A Grade 10 learner operates a standard compound light microscope in the laboratory. "
        f"What is the precise mechanical or optical function of the **{comp['part']}**?"
    )
    correct = comp["function"]
    options = [
        correct,
        comp["distractor"],
        "serves as the primary power switch that connects the electrical illuminator to mains voltage",
        "contains optical prism mirrors that split white light into red, green, and blue laser beams",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="13", archetype="13_light_microscope_components_functions",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_coarse_and_fine_adjustment", "confusing_condenser_with_diaphragm"], hints=[
            "Review the mechanical vs optical parts of the light microscope.",
            f"The {comp['part']} is specifically involved in {comp['function'][:35]}...",
            "Recall why coarse focus must never be used with high-power objectives.",
        ],
        marks=2, worked_solution=(
            f"1. Component: {comp['part']}.\n"
            f"2. Precise anatomical/optical role: {comp['function']}.\n"
            "3. Proper laboratory protocol requires mastering the specific function of each microscope part."
        ), steps=[
            f"Identify microscope component: {comp['part']}",
            f"Retrieve optical/mechanical function: {comp['function']}",
            "Eliminate distractor functions belonging to other components",
        ], difficulty="easy"
    )

def _build_14_total_magnification_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ocular_mag = rng.choice([10, 15])
    obj_mag = rng.choice([4, 10, 40, 100])
    total_mag = ocular_mag * obj_mag

    prompt = (
        f"A learner views an onion epidermal cell slide using a compound light microscope. "
        f"The eyepiece (ocular lens) has an inscribed magnification of **{ocular_mag}×**, and the selected "
        f"objective lens has an inscribed magnification of **{obj_mag}×**.\n\n"
        f"Calculate the **total magnification** of the specimen under this lens combination."
    )
    correct = f"{total_mag}× ($M_{{\\text{{total}}}} = M_{{\\text{{ocular}}}} \\times M_{{\\text{{objective}}}} = {ocular_mag} \\times {obj_mag} = {total_mag}\\times$)"
    distractor_add = ocular_mag + obj_mag
    distractor_sub = abs(obj_mag - ocular_mag)
    options = [
        correct,
        f"{distractor_add}× ($M_{{\\text{{total}}}} = M_{{\\text{{ocular}}}} + M_{{\\text{{objective}}}} = {ocular_mag} + {obj_mag} = {distractor_add}\\times$)",
        f"{obj_mag * 100}× ($M_{{\\text{{total}}}} = {obj_mag} \\times 100 = {obj_mag * 100}\\times$)",
        f"{distractor_sub}× ($M_{{\\text{{total}}}} = |{obj_mag} - {ocular_mag}| = {distractor_sub}\\times$)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="14", archetype="14_total_magnification_calculation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["adding_magnifications_instead_of_multiplying"], hints=[
            "Total magnification is the product of the eyepiece magnification and the objective lens magnification.",
            "Do NOT add the two values together.",
            f"Multiply: {ocular_mag} × {obj_mag}.",
        ],
        marks=2, worked_solution=(
            f"1. Formula: Total Magnification = Eyepiece Magnification × Objective Magnification\n"
            f"2. Calculation: {ocular_mag} × {obj_mag} = {total_mag}×\n"
            "3. Lenses multiply their magnifying powers in series; they are never added."
        ), steps=[
            "State formula: Total Magnification = Ocular × Objective",
            f"Substitute values: {ocular_mag} × {obj_mag}",
            f"Calculate result: {total_mag}×",
        ], difficulty="easy"
    )

def _build_15_actual_size_magnification_formula(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # A = I / M
    # Choose clean numbers: actual size in micrometers (e.g. 20, 40, 50, 80 um)
    # Magnification: 400x, 500x, 800x, 1000x
    actual_um = rng.choice([25, 40, 50, 80])
    mag = rng.choice([400, 500, 800, 1000])
    # Image size in mm: I = A * M
    # A in mm = actual_um / 1000
    image_mm = (actual_um / 1000.0) * mag

    prompt = (
        f"A learner measures an enlarged microscope slide projection of a plant cell, recording an observed length "
        f"of **{image_mm:g} mm**. The projection is enlarged by a factor of **{mag}×**.\n\n"
        f"Using the scientific formula $A = \\frac{{I}}{{M}}$ (where $A$ = Actual size, $I$ = Observed size, and $M$ = Magnification factor), "
        f"calculate the **actual length** of the plant cell in **micrometres (μm)**. (Note: $1\\text{{ mm}} = 1000\\text{{ }}\\mu\\text{{m}}$)."
    )
    correct = (
        f"{actual_um} μm "
        f"($I = {image_mm:g}\\text{{ mm}} = {image_mm * 1000:g}\\text{{ }}\\mu\\text{{m}}$; "
        f"$A = \\frac{{{image_mm * 1000:g}\\text{{ }}\\mu\\text{{m}}}}{{{mag}}} = {actual_um}\\text{{ }}\\mu\\text{{m}}$)"
    )
    distractor_unconverted = image_mm / mag
    distractor_mult = image_mm * mag
    options = [
        correct,
        f"{distractor_unconverted:g} μm (Forgot to convert millimeters to micrometers)",
        f"{distractor_mult:g} μm (Multiplied Observed size by Magnification instead of dividing)",
        f"{actual_um * 10} μm (Applied incorrect unit conversion factor of 100 instead of 1000)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="15", archetype="15_actual_size_magnification_formula",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["unit_conversion_error_in_microscopy", "multiplying_instead_of_dividing_in_aim_formula"], hints=[
            "Remember the AIM triangle: A = I / M.",
            "Convert the measured observed size from millimetres (mm) to micrometres (μm) first by multiplying by 1000.",
            f"Divide {image_mm * 1000:g} μm by {mag}.",
        ],
        marks=3, worked_solution=(
            f"1. Formula: Actual size (A) = Image size (I) / Magnification (M)\n"
            f"2. Convert Observed size: {image_mm:g} mm × 1000 = {image_mm * 1000:g} μm\n"
            f"3. Calculate: A = {image_mm * 1000:g} μm / {mag} = {actual_um} μm\n"
            f"4. The cell is {actual_um} μm long in vivo."
        ), steps=[
            f"Convert image length to micrometers: {image_mm:g} mm × 1000 = {image_mm * 1000:g} μm",
            f"Apply formula A = I / M: {image_mm * 1000:g} / {mag}",
            f"State final calculated actual size: {actual_um} μm",
        ], difficulty="medium"
    )

def _build_16_microscopy_unit_conversions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {"val_mm": 0.05, "val_um": 50, "val_nm": 50000, "object": "a mammalian white blood cell"},
        {"val_mm": 0.12, "val_um": 120, "val_nm": 120000, "object": "an onion epidermal cell"},
        {"val_mm": 0.02, "val_um": 20, "val_nm": 20000, "object": "a human liver cell (hepatocyte)"},
        {"val_mm": 0.008, "val_um": 8, "val_nm": 8000, "object": "a human red blood cell"},
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"A microscopic measurement reveals that {sc['object']} has a diameter of **{sc['val_mm']} mm**.\n\n"
        f"Convert this biological measurement accurately into:\n"
        f"1. **Micrometres (μm)**\n"
        f"2. **Nanometres (nm)**\n\n"
        f"(Conversion standards: $1\\text{{ mm}} = 1000\\text{{ }}\\mu\\text{{m}}$; $1\\text{{ }}\\mu\\text{{m}} = 1000\\text{{ nm}}$)."
    )
    correct = f"1. {sc['val_um']} μm; 2. {sc['val_nm']} nm"
    options = [
        correct,
        f"1. {sc['val_um'] / 10:g} μm; 2. {sc['val_nm'] / 100:g} nm (Used factor of 10 and 100)",
        f"1. {sc['val_um'] * 10:g} μm; 2. {sc['val_nm'] * 10:g} nm (Multiplied by 10 000)",
        f"1. {sc['val_mm'] / 1000:g} μm; 2. {sc['val_mm'] / 1000000:g} nm (Divided instead of multiplied)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="16", archetype="16_microscopy_unit_conversions",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["dividing_when_converting_to_smaller_metric_units", "confusing_micro_and_nano_prefixes"], hints=[
            "To convert from mm to μm, multiply by 1 000 (10³).",
            "To convert from μm to nm, multiply by another 1 000 (10³).",
            f"{sc['val_mm']} × 1000 = {sc['val_um']}.",
        ],
        marks=2, worked_solution=(
            f"1. mm to μm: {sc['val_mm']} mm × 1000 = {sc['val_um']} μm\n"
            f"2. μm to nm: {sc['val_um']} μm × 1000 = {sc['val_nm']} nm\n"
            f"3. Thus, {sc['val_mm']} mm = {sc['val_um']} μm = {sc['val_nm']} nm."
        ), steps=[
            f"Multiply mm by 1000 to obtain micrometres: {sc['val_um']} μm",
            f"Multiply micrometres by 1000 to obtain nanometres: {sc['val_nm']} nm",
            "Pair answers correctly",
        ], difficulty="easy"
    )

def _build_17_scale_bar_magnification_and_size(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Scale bar in SVG: length in pixels representing mm on ruler
    # Say scale line on diagram is 40 mm when measured with ruler
    # Stated scale value: 20 um or 50 um
    scale_um = rng.choice([10, 20, 50])
    ruler_mm = rng.choice([20, 30, 40])
    # Magnification = measured scale bar length (in um) / stated scale bar value (in um)
    ruler_um = ruler_mm * 1000
    mag = int(ruler_um / scale_um)

    # Let's say an organelle in the micrograph measures 15 mm on ruler
    organelle_mm = ruler_mm // 2
    organelle_um = (organelle_mm * 1000) / mag

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 180" width="100%" height="180">
  <!-- seed:{seed} -->
  <rect width="500" height="180" fill="#f1f5f9" rx="8"/>
  <text x="250" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Micrograph Specimen with Calibrated Scale Bar</text>
  
  <!-- Micrograph circle -->
  <circle cx="250" cy="85" r="50" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>
  <!-- Organelle shape -->
  <ellipse cx="250" cy="85" rx="30" ry="18" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>
  <line x1="220" y1="85" x2="280" y2="85" stroke="#dc2626" stroke-width="2" stroke-dasharray="3 2"/>
  <text x="250" y="115" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#dc2626">Organelle width = {organelle_mm} mm</text>

  <!-- Scale Bar -->
  <line x1="180" y1="150" x2="{180 + ruler_mm * 3}" y2="150" stroke="#0f172a" stroke-width="3"/>
  <line x1="180" y1="144" x2="180" y2="156" stroke="#0f172a" stroke-width="2"/>
  <line x1="{180 + ruler_mm * 3}" y1="144" x2="{180 + ruler_mm * 3}" y2="156" stroke="#0f172a" stroke-width="2"/>
  <text x="{180 + (ruler_mm * 3) // 2}" y="168" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#0f172a">Scale: {scale_um} μm (measures {ruler_mm} mm on paper)</text>
</svg>'''

    prompt = (
        f"Refer to the accompanying scientific micrograph diagram.\n\n"
        f"The printed scale bar represents an actual biological length of **{scale_um} μm**. "
        f"When measured with a plastic ruler on the examination paper, the scale bar line measures exactly **{ruler_mm} mm**.\n\n"
        f"1. Calculate the exact **magnification** of the micrograph image.\n"
        f"2. If an organelle indicated inside the cell measures **{organelle_mm} mm** with a ruler, calculate its **actual width** in micrometres (μm)."
    )
    correct = (
        f"1. Magnification = {mag}×; "
        f"2. Actual Width = {organelle_um:g} μm."
    )
    distractor_mag = ruler_mm * scale_um
    options = [
        correct,
        f"1. Magnification = {distractor_mag}×; 2. Actual Width = {organelle_mm * 2} μm.",
        f"1. Magnification = {mag // 10}×; 2. Actual Width = {organelle_um * 10:g} μm.",
        f"1. Magnification = {scale_um / ruler_mm:g}×; 2. Actual Width = 1.0 μm.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="17", archetype="17_scale_bar_magnification_and_size",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg}, tags=["inverting_scale_bar_ratio", "forgetting_to_convert_ruler_mm_to_micrometers"], hints=[
            "Magnification = Measured length of scale bar / Stated value of scale bar.",
            "Make sure both measurements are in the same units (convert mm to μm by multiplying by 1000).",
            f"{ruler_mm} mm = {ruler_um} μm; {ruler_um} / {scale_um} = {mag}×.",
        ],
        marks=3, worked_solution=(
            f"1. Scale bar length in μm = {ruler_mm} mm × 1000 = {ruler_um} μm.\n"
            f"2. Magnification = {ruler_um} μm / {scale_um} μm = {mag}×.\n"
            f"3. Actual size of organelle = Image size ({organelle_mm} mm × 1000 = {organelle_mm * 1000} μm) / {mag} = {organelle_um:g} μm."
        ), steps=[
            f"Convert measured scale bar to micrometers: {ruler_mm} mm × 1000 = {ruler_um} μm",
            f"Calculate magnification: {ruler_um} / {scale_um} = {mag}×",
            f"Calculate actual specimen width: ({organelle_mm} × 1000) / {mag} = {organelle_um:g} μm",
        ], difficulty="medium"
    )

def _build_18_biological_drawing_rules(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rules = [
        {
            "correct_rule": "Lines must be clean, solid, unbroken, and continuous, drawn with a sharp HB pencil without any artistic sketching, shading, or cross-hatching.",
            "bad_practice": "Shading organelles with dark cross-hatching to make cellular structures appear realistic and three-dimensional.",
            "penalty": "Marks are forfeited because scientific drawings represent cellular structures as clear anatomical diagrams, not artistic portraits.",
        },
        {
            "correct_rule": "Label lines must be perfectly straight, drawn with a ruler, parallel/horizontal, never intersect or cross one another, and end precisely on the targeted structure without arrowheads.",
            "bad_practice": "Drawing freehand curved label lines that cross over each other with arrows pointing in different directions.",
            "penalty": "Crossed and arrowed label lines create ambiguity regarding which specific organelle is being identified.",
        },
        {
            "correct_rule": "A descriptive title stating the organism, tissue/organ, and view or plane of section must be provided, accompanied by the calculated magnification or scale bar.",
            "bad_practice": "Omitting the title or writing only 'A cell' without indicating specimen identity, anatomical section, or magnification factor.",
            "penalty": "A biological drawing without scale and anatomical identity lacks scientific context and traceability.",
        },
    ]
    r = rng.choice(rules)

    prompt = (
        f"A Grade 10 learner produces a biological drawing of a plant epidermal cell under the microscope. "
        f"Which of the following describes a mandatory, non-negotiable scientific convention for biological drawings in Life Sciences?"
    )
    correct = r["correct_rule"]
    options = [
        correct,
        r["bad_practice"],
        "Coloured pencil crayons (red, green, blue) must be used to colour in cellular organelles.",
        "Drawings should occupy less than 10% of the page in the top-left corner to conserve blank examination paper.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="18", archetype="18_biological_drawing_rules",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["artistic_shading_in_biological_drawings", "crossed_label_lines"], hints=[
            "Biological diagrams require sharp pencil lines without shading.",
            "Label lines must be horizontal, straight, uncrossed, and without arrows.",
            "Drawings must be large, clean, fully titled, and scaled.",
        ],
        marks=2, worked_solution=(
            "1. Scientific drawing standards: No shading/sketching, unbroken clear lines, uncrossed horizontal label lines with ruler, descriptive title, and stated magnification.\n"
            f"2. Correct convention: {r['correct_rule']}\n"
            f"3. Artistic shading ({r['bad_practice']}) is explicitly penalised."
        ), steps=[
            "Recall strict CAPS biological drawing rubric",
            "Identify prohibition against shading, sketchy lines, and crossed label lines",
            "Select authoritative scientific convention",
        ], difficulty="easy"
    )

def _build_19_light_vs_electron_microscopy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    comparisons = [
        {
            "aspect": "Radiation source and resolving power",
            "light": "Uses visible light photons (wavelength ~400–700 nm); resolution limit is approximately 200 nm (0.2 μm)",
            "electron": "Uses focused beams of high-energy electrons (wavelength ~0.005 nm); resolution limit is approximately 0.1 to 0.2 nm",
            "rationale": "Electrons have a much shorter de Broglie wavelength than photons, enabling electron microscopes to resolve ultra-fine sub-cellular organelles (ribosomes, endoplasmic reticulum) that light microscopes cannot differentiate.",
        },
        {
            "aspect": "Specimen viability and colour",
            "light": "Can examine living or dead specimens in real-time, showing natural biological pigmentation or vital stains",
            "electron": "Specimens must be dead, dehydrated, stained with heavy metals, and mounted in a high vacuum; images are strictly greyscale (monochrome)",
            "rationale": "The electron beam requires a deep vacuum to avoid beam scattering by air molecules, meaning living biological processes like cytoplasmic streaming cannot be observed.",
        },
        {
            "aspect": "TEM vs SEM imaging",
            "light": "N/A",
            "electron": "Transmission Electron Microscope (TEM) reveals 2D ultra-thin internal ultrastructure; Scanning Electron Microscope (SEM) produces high-resolution 3D surface topography",
            "rationale": "TEM passes electrons through ultra-thin resin sections, while SEM detects secondary electrons scattered from gold-coated outer surfaces.",
        },
    ]
    c = rng.choice(comparisons)

    prompt = (
        f"Compare the compound **light microscope** and the **electron microscope** regarding **{c['aspect']}**.\n\n"
        f"Which statement correctly reflects their fundamental scientific differences?"
    )
    correct = (
        f"Light microscope: {c['light']}. "
        f"Electron microscope: {c['electron']}. "
        f"Scientific rationale: {c['rationale']}"
    )
    options = [
        correct,
        "Light microscopes have 1000x greater resolution than electron microscopes because light travels faster than electrons.",
        "Electron microscopes use sunlight to view living human white blood cells swimming in real time.",
        "Light microscopes require heavy metal gold-coating in a deep vacuum chamber, whereas electron microscopes use water drops on a glass slide at room pressure.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="19", archetype="19_light_vs_electron_microscopy",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["believing_electron_microscopes_can_view_living_cells", "confusing_magnification_with_resolution"], hints=[
            "Resolution depends on the wavelength of radiation used.",
            "Electrons have much shorter wavelengths than visible light, giving dramatically superior resolution (~0.2 nm vs ~200 nm).",
            "Electron microscopes require a vacuum, so specimens must be dead.",
        ],
        marks=2, worked_solution=(
            f"1. Light microscope: {c['light']}\n"
            f"2. Electron microscope: {c['electron']}\n"
            f"3. Scientific reason: {c['rationale']}"
        ), steps=[
            "Identify radiation source (photons vs electron beams)",
            "Compare resolution thresholds (~200 nm vs ~0.2 nm)",
            "Recognize requirement for dead specimens in electron vacuum systems",
        ], difficulty="medium"
    )

def _build_20_wet_mount_slide_preparation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stains = [
        {
            "specimen": "onion epidermal cells",
            "stain": "dilute iodine solution (Lugol's iodine)",
            "stain_role": "stains cell nuclei dark brown/amber and slightly stains starch granules in the cytoplasm",
            "precaution": "lower the coverslip gently at a 45° angle using a mounted needle to prevent trapping air bubbles over the tissue",
        },
        {
            "specimen": "human cheek epithelial cells",
            "stain": "methylene blue solution",
            "stain_role": "binds negatively charged acidic molecules to stain the cell nucleus a deep distinct blue",
            "precaution": "lower the coverslip gently at a 45° angle using a mounted needle to prevent trapping air bubbles over the tissue",
        },
        {
            "specimen": "Elodea leaf cells",
            "stain": "distilled water (or dilute saline mount)",
            "stain_role": "maintains cell turgidity and allows natural green chloroplasts and cytoplasmic streaming to be observed clearly",
            "precaution": "lower the coverslip gently at a 45° angle using a mounted needle to prevent trapping air bubbles over the tissue",
        },
    ]
    st = rng.choice(stains)

    prompt = (
        f"A learner prepares a temporary wet mount of **{st['specimen']}** for examination under a light microscope.\n\n"
        f"Which stain is appropriately used, and what critical laboratory technique must be executed when placing the coverslip?"
    )
    correct = (
        f"Stain: {st['stain']} ({st['stain_role']}). "
        f"Coverslip technique: {st['precaution']}."
    )
    options = [
        correct,
        f"Stain: Concentrated sulfuric acid. Coverslip technique: Drop coverslip flat from 10 cm height to crush cell walls.",
        f"Stain: Pure acetone. Coverslip technique: Leave slide uncovered in direct sunlight to evaporate all liquid.",
        f"Stain: {st['stain']}. Coverslip technique: Press down vigorously with an eraser to burst all nuclei for better staining.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="20", archetype="20_wet_mount_slide_preparation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["air_bubble_formation_under_coverslip", "improper_staining_protocols"], hints=[
            "Stains increase contrast by highlighting specific cell organelles like the nucleus.",
            "Iodine is used for plant cells; methylene blue for animal cells.",
            "Lowering the coverslip at a 45° angle prevents trapping air bubbles, which appear as dark rings under the microscope.",
        ],
        marks=2, worked_solution=(
            f"1. Staining protocol: {st['specimen']} stained with {st['stain']} to provide optical contrast for cell structures.\n"
            f"2. Coverslip protocol: {st['precaution']}.\n"
            "3. Trapped air bubbles create spherical artifacts that obscure microscopic vision."
        ), steps=[
            f"Identify suitable stain for {st['specimen']}",
            "Explain purpose of staining (contrast enhancement)",
            "State 45-degree angled coverslip technique to eliminate air bubbles",
        ], difficulty="easy"
    )

def _build_21_resolving_power_vs_magnification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A student examines a blurred viewing field of bacteria at 1000× magnification under a low-cost optical microscope, "
        "and observes that zooming in to 2000× enlarges the bacteria but makes them even blurrier, revealing no additional internal detail.\n\n"
        "Which statement scientifically distinguishes **magnification** from **resolving power (resolution)** and explains this outcome?"
    )
    correct = (
        "Magnification is the factor by which a specimen is enlarged; resolving power is the ability to distinguish two separate points "
        "as distinct entities. Enlarging a specimen beyond the resolving power limit (empty magnification) produces a larger blur without revealing any new structural detail."
    )
    options = [
        correct,
        "Magnification and resolving power are completely identical terms in microscopy.",
        "Resolving power measures how many times a specimen is enlarged, while magnification measures the brightness of the light bulb.",
        "High magnification automatically improves resolving power by reducing the wavelength of incoming light rays.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="21", archetype="21_resolving_power_vs_magnification",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["confusing_magnification_with_resolution", "empty_magnification_misunderstanding"], hints=[
            "Magnification = making a specimen appear bigger.",
            "Resolution = clarity / distinguishing two close points as separate.",
            "Increasing magnification without adequate resolving power creates 'empty magnification'.",
        ],
        marks=2, worked_solution=(
            "1. Magnification = size enlargement ratio.\n"
            "2. Resolving power = minimum distance between two points that can still be distinguished as separate.\n"
            "3. Merely enlarging pixels/rays beyond the optical resolution limit produces empty magnification (a bigger blur)."
        ), steps=[
            "Define magnification as enlargement factor",
            "Define resolving power as minimum resolvable distance",
            "Explain empty magnification phenomenon",
        ], difficulty="medium"
    )

def _build_22_2d_laboratory_apparatus_diagrams(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    apparatus_list = [
        {
            "name": "Test tube and delivery tube setup",
            "drawing_rule": "Test tubes must be drawn in 2D with straight parallel side walls, rounded base, open rim, and single line glassware representation; delivery tubes must be drawn with double parallel lines showing an open lumen.",
            "svg_app": '<rect x="60" y="40" width="30" height="90" rx="15" fill="none" stroke="#0f172a" stroke-width="2"/>',
        },
        {
            "name": "Conical flask (Erlenmeyer flask)",
            "drawing_rule": "Drawn in 2D section with a vertical cylindrical neck, sloping triangular sides, flat horizontal base, and no perspective depth lines.",
            "svg_app": '<polygon points="50,40 70,40 90,130 30,130" fill="none" stroke="#0f172a" stroke-width="2"/>',
        },
        {
            "name": "Measuring cylinder",
            "drawing_rule": "Drawn as a tall narrow vertical rectangle with a stable flat horizontal foot, open pouring spout, and horizontal calibration marks along one wall.",
            "svg_app": '<rect x="55" y="30" width="25" height="110" fill="none" stroke="#0f172a" stroke-width="2"/><line x1="40" y1="140" x2="95" y2="140" stroke="#0f172a" stroke-width="3"/>',
        },
    ]
    app = rng.choice(apparatus_list)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 180" width="100%" height="180">
  <!-- seed:{seed} -->
  <rect width="460" height="180" fill="#f8fafc" rx="8"/>
  <text x="230" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Scientific 2D Section Line Drawing Standards</text>
  
  <g transform="translate(160, 10)">
    {app["svg_app"]}
    <line x1="60" y1="90" x2="160" y2="90" stroke="#2563eb" stroke-width="1.5" stroke-dasharray="3 3"/>
    <text x="170" y="94" font-family="sans-serif" font-size="11" fill="#2563eb">{app['name']}</text>
  </g>
</svg>'''

    prompt = (
        f"In biological practical examinations, experimental apparatus must be drawn following strict scientific 2D section drawing conventions.\n\n"
        f"What is the required standard for drawing a **{app['name']}** in a scientific report?"
    )
    correct = app["drawing_rule"]
    options = [
        correct,
        "Apparatus must be shaded with charcoal and drawn in 3D isometric perspective to show glass curvature and reflections.",
        "Apparatus must always be drawn in full colour using metallic paints to indicate glass quality.",
        "Drawings should omit the base of beakers and flasks so liquid can flow freely on paper.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="22", archetype="22_2d_laboratory_apparatus_diagrams",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg}, tags=["drawing_3d_perspective_in_laboratory_diagrams", "closed_ends_on_delivery_tubes"], hints=[
            "Scientific apparatus drawings must be simplified 2D sectional line diagrams.",
            "No 3D artistic perspective or shading is allowed.",
            "Delivery tubes must have open ends to show continuous fluid passage.",
        ],
        marks=2, worked_solution=(
            f"1. 2D technical section drawings simplify glassware into clean planar lines.\n"
            f"2. Rule: {app['drawing_rule']}\n"
            "3. 3D perspective sketches and shading are non-compliant with CAPS technical drawing rubrics."
        ), steps=[
            f"Identify apparatus: {app['name']}",
            "Recall 2D section line drawing standard",
            "Eliminate 3D perspective and shading distractors",
        ], difficulty="easy"
    )

def _build_23_apparatus_precision_and_selection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "task": "dispensing exactly 2.4 ml of an enzyme solution into test tubes with high precision",
            "best_tool": "a calibrated 5 ml graduated pipette (or micropipette)",
            "poor_tool": "a 100 ml beaker",
            "reason": "Graduated pipettes have narrow lumens and fine calibrations yielding high precision (±0.05 ml), whereas beakers have wide diameters and approximate graduations (±10 ml) meant only for holding liquids.",
        },
        {
            "task": "measuring exactly 45 ml of distilled water to prepare an osmotic sucrose solution",
            "best_tool": "a 50 ml measuring cylinder",
            "poor_tool": "a 250 ml glass beaker",
            "reason": "A 50 ml measuring cylinder has a narrow vertical column with 1 ml graduations providing accurate volume control, unlike a wide beaker whose scale is merely approximate.",
        },
        {
            "task": "measuring the temperature change of an enzymatic reaction over 5 minutes with 0.1 °C sensitivity",
            "best_tool": "a digital thermometer probe (or 0.1 °C calibrated laboratory thermometer)",
            "poor_tool": "a wall-mounted alcohol room thermometer calibrated in 2 °C increments",
            "reason": "Fine biochemical kinetics require sensitive precision instruments capable of resolving fractions of a degree, which coarse room thermometers cannot provide.",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"A learner needs to execute the following laboratory task:\n\n"
        f"**Task:** {sc['task']}.\n\n"
        f"Which apparatus should be chosen to ensure scientific accuracy and precision, and why?"
    )
    correct = f"Apparatus: {sc['best_tool']}. Rationale: {sc['reason']}"
    options = [
        correct,
        f"Apparatus: {sc['poor_tool']}. Rationale: Larger glassware is always more scientifically accurate because it holds more liquid.",
        f"Apparatus: An uncalibrated plastic dropper. Rationale: Counting arbitrary drops eliminates the need for standardized units.",
        f"Apparatus: {sc['poor_tool']}. Rationale: Precision is irrelevant in Life Sciences investigations.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="23", archetype="23_apparatus_precision_and_selection",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["using_beakers_for_precise_measurement", "confusing_capacity_with_precision"], hints=[
            "Beakers and conical flasks are designed for mixing, storing, and heating, NOT for precise volume measurement.",
            "Measuring cylinders, pipettes, and burettes are calibrated for accurate volume measurement.",
            f"For {sc['task']}, select the instrument with the highest measurement resolution.",
        ],
        marks=2, worked_solution=(
            f"1. Scientific task requirement: {sc['task']}.\n"
            f"2. Best calibrated tool: {sc['best_tool']}.\n"
            f"3. Scientific reason: {sc['reason']}"
        ), steps=[
            "Assess volume/parameter precision requirement",
            "Compare tool resolutions (beaker vs pipette/measuring cylinder)",
            "Select tool minimizing measurement uncertainty",
        ], difficulty="easy"
    )

def _build_24_microscopic_field_of_view_cell_count(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fov_mm = rng.choice([1.2, 1.5, 2.0])
    cell_count = rng.choice([6, 8, 10, 12])
    fov_um = int(fov_mm * 1000)
    avg_cell_size_um = round(fov_um / cell_count, 1)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 240" width="100%" height="240">
  <!-- seed:{seed} -->
  <rect width="400" height="240" fill="#f8fafc" rx="8"/>
  <text x="200" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Microscopic Field of View (FOV) Cell Count</text>
  
  <!-- Circular FOV -->
  <circle cx="200" cy="125" r="85" fill="#f0fdf4" stroke="#16a34a" stroke-width="2.5"/>
  <line x1="115" y1="125" x2="285" y2="125" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="3 3"/>
  
  <!-- Cells in a row across diameter -->
  <g>
'''
    cell_w = 170.0 / cell_count
    for i in range(cell_count):
        cx = 115 + (i * cell_w)
        svg += f'    <rect x="{cx:.1f}" y="115" width="{cell_w:.1f}" height="20" fill="#bbf7d0" stroke="#15803d" stroke-width="1"/>\n'
        svg += f'    <circle cx="{cx + cell_w/2:.1f}" cy="125" r="2.5" fill="#166534"/>\n'

    svg += f'''  </g>
  <text x="200" y="222" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1e293b">FOV Diameter = {fov_mm:g} mm ({fov_um} μm) | {cell_count} cells end-to-end</text>
</svg>'''

    prompt = (
        f"A learner views onion epidermal cells lined up end-to-end across the diameter of the field of view (FOV) "
        f"of a light microscope, as illustrated in the accompanying vector diagram.\n\n"
        f"The measured diameter of the field of view is **{fov_mm:g} mm** ({fov_um} μm). Exactly **{cell_count} cells** fit end-to-end "
        f"across this diameter.\n\n"
        f"Calculate the **average length of one onion epidermal cell** in **micrometres (μm)**."
    )
    correct = f"{avg_cell_size_um:g} μm (Average Cell Length)"
    distractor_mult = f"{fov_um * cell_count} μm (Multiplied FOV diameter by cell count)"
    distractor_mm = f"{round(fov_mm / cell_count, 3)} μm (Forgot to convert mm to μm)"
    options = [
        correct,
        distractor_mult,
        distractor_mm,
        f"{avg_cell_size_um * 2:g} μm (Divided radius instead of diameter)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="24", archetype="24_microscopic_field_of_view_cell_count",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg}, tags=["multiplying_fov_by_cells", "unit_conversion_error_in_fov"], hints=[
            "Formula: Average Cell Size = Field of View Diameter / Number of Cells.",
            f"Convert {fov_mm:g} mm to μm first: {fov_mm:g} × 1000 = {fov_um} μm.",
            f"Divide {fov_um} μm by {cell_count} cells.",
        ],
        marks=2, worked_solution=(
            f"1. Convert FOV diameter to μm: {fov_mm:g} mm × 1000 = {fov_um} μm.\n"
            f"2. Apply formula: Average Cell Length = FOV Diameter / Number of Cells.\n"
            f"3. Calculation: {fov_um} μm / {cell_count} = {avg_cell_size_um:g} μm."
        ), steps=[
            f"Convert diameter: {fov_mm:g} mm = {fov_um} μm",
            f"Divide by cell count: {fov_um} / {cell_count}",
            f"Report average length: {avg_cell_size_um:g} μm",
        ], difficulty="medium"
    )

def _build_25_diagnostic_misconception_experimental_design(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    misconceptions = [
        {
            "claim": "A learner claims: 'Because our single trial confirmed our hypothesis, our hypothesis is now proven to be an absolute scientific law.'",
            "autopsy": "Hypotheses can never be 'proven' with 100% finality by a single experiment; they are supported or rejected. Furthermore, a scientific theory or law requires exhaustive replication and validation across thousands of peer-reviewed investigations.",
            "error_type": "Confusing hypothesis support with absolute proof and confusing hypotheses with scientific laws.",
        },
        {
            "claim": "A learner claims: 'To make our investigation as reliable and valid as possible, we should change the temperature, the pH, and the substrate concentration all at once in every test tube.'",
            "autopsy": "Altering multiple independent variables simultaneously completely destroys internal validity (fair test), making it impossible to determine which variable caused the observed change in the dependent variable.",
            "error_type": "Failing to isolate a single independent variable while controlling all other factors.",
        },
        {
            "claim": "A learner claims: 'Our experiment is highly reliable because we repeated it on exactly one plant ten times in the exact same afternoon.'",
            "autopsy": "Testing only a single biological specimen (sample size n=1) fails to account for genetic and individual biological variation, regardless of how many times that single specimen is measured.",
            "error_type": "Confusing repeated measurement on a single specimen with adequate sample size across a representative biological population.",
        },
    ]
    m = rng.choice(misconceptions)

    prompt = (
        f"During a post-investigation debrief in a Grade 10 Life Sciences laboratory, the following claim was made:\n\n"
        f"\"{m['claim']}\"\n\n"
        f"Conduct a diagnostic scientific autopsy of this statement. What is the fundamental conceptual error, "
        f"and what is the correct scientific remediation?"
    )
    correct = f"Error: {m['error_type']} Remediation: {m['autopsy']}"
    options = [
        correct,
        "Error: The learner used English instead of Latin; Remediation: All scientific claims and hypotheses must be written in classical Latin.",
        "Error: Hypotheses must always be rejected in school experiments; Remediation: Learners must fabricate negative results.",
        "Error: Science does not use mathematics; Remediation: Eliminate all graphs and tables from practical reports.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="25", archetype="25_diagnostic_misconception_experimental_design",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None, tags=["hypothesis_proven_fallacy", "multi_variable_testing_fallacy"], hints=[
            "Science uses tentative empirical evidence to support or refute hypotheses.",
            "Hypotheses cannot be 'proven' by one test.",
            "Examine which option correctly diagnoses the fatal flaw in the learner's reasoning.",
        ],
        marks=2, worked_solution=(
            f"1. Diagnosed misconception: {m['error_type']}\n"
            f"2. Scientific reality: {m['autopsy']}\n"
            "3. Scientific claims must conform to rigorous epistemology and controlled experimental methodology."
        ), steps=[
            f"Identify flawed statement: {m['claim']}",
            f"Pinpoint misconception: {m['error_type']}",
            f"Provide authoritative scientific remediation: {m['autopsy']}",
        ], difficulty="medium"
    )

BUILDERS_01_25 = {
    "01_branches_and_biological_organisation": _build_01_branches_and_biological_organisation,
    "02_scientific_hypothesis_formulation": _build_02_scientific_hypothesis_formulation,
    "03_independent_dependent_variables": _build_03_independent_dependent_variables,
    "04_controlled_fixed_variables": _build_04_controlled_fixed_variables,
    "05_control_group_vs_experimental_group": _build_05_control_group_vs_experimental_group,
    "06_investigation_validity_criteria": _build_06_investigation_validity_criteria,
    "07_investigation_reliability_criteria": _build_07_investigation_reliability_criteria,
    "08_qualitative_vs_quantitative_data": _build_08_qualitative_vs_quantitative_data,
    "09_scientific_aim_and_investigative_question": _build_09_scientific_aim_and_investigative_question,
    "10_sa_to_volume_ratio_cube_scaling": _build_10_sa_to_volume_ratio_cube_scaling,
    "11_cell_size_scaling_diffusion_limits": _build_11_cell_size_scaling_diffusion_limits,
    "12_cell_shape_adaptations_maximizing_sa": _build_12_cell_shape_adaptations_maximizing_sa,
    "13_light_microscope_components_functions": _build_13_light_microscope_components_functions,
    "14_total_magnification_calculation": _build_14_total_magnification_calculation,
    "15_actual_size_magnification_formula": _build_15_actual_size_magnification_formula,
    "16_microscopy_unit_conversions": _build_16_microscopy_unit_conversions,
    "17_scale_bar_magnification_and_size": _build_17_scale_bar_magnification_and_size,
    "18_biological_drawing_rules": _build_18_biological_drawing_rules,
    "19_light_vs_electron_microscopy": _build_19_light_vs_electron_microscopy,
    "20_wet_mount_slide_preparation": _build_20_wet_mount_slide_preparation,
    "21_resolving_power_vs_magnification": _build_21_resolving_power_vs_magnification,
    "22_2d_laboratory_apparatus_diagrams": _build_22_2d_laboratory_apparatus_diagrams,
    "23_apparatus_precision_and_selection": _build_23_apparatus_precision_and_selection,
    "24_microscopic_field_of_view_cell_count": _build_24_microscopic_field_of_view_cell_count,
    "25_diagnostic_misconception_experimental_design": _build_25_diagnostic_misconception_experimental_design,
}
