"""Grade 12 Life Sciences: Human Responses to the Environment Archetypes 01 to 25.

Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Human responses to the environment.md

Covers:
- Nervous vs Endocrine coordination & CNS Brain/Spinal Cord anatomy (01–09)
- Neurons, synaptic transmission, reflex arc & neurological disorders (10–17)
- Campbell Curated Plate 'human_eye' anatomy & functions (18–25)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_human_responses_environment_common import (
    build_brain_sagittal_cross_section_svg,
    build_curated_eye_plate_spec,
    build_reflex_arc_spinal_cord_svg,
)


def archetype_01_nervous_vs_endocrine_coordination_comparison(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        ("withdrawing a hand from a hot stove plate within milliseconds", "sustained regulation of blood glucose concentration over several hours"),
        ("swerving a bicycle away from an obstacle in a split second", "gradual maturation of secondary sexual characteristics during puberty"),
        ("blinking when a dust particle approaches the cornea", "maintaining basal metabolic rate across seasonal temperature shifts"),
    ]
    fast_act, slow_act = rng.choice(scenarios)

    question_text = (
        f"Humans rely on two integrated coordinating systems—the nervous system and the endocrine system—to respond to internal "
        f"and external stimuli, such as {fast_act} versus {slow_act}.\n\n"
        f"Which option accurately contrasts the mechanism of transmission, speed of response, and target specificity of these two systems?"
    )
    correct = (
        "Nervous system: Electrochemical impulses transmitted rapidly along neurons to specific localized effectors with brief duration | "
        "Endocrine system: Chemical hormones transported more slowly via the bloodstream to target organs with widespread, long-lasting effects."
    )
    distractors = [
        "Nervous system: Hormones transported slowly in blood to all body cells | Endocrine system: Electrical impulses moving along axons at 100 m/s.",
        "Nervous system: Relies on red blood cells to carry neurotransmitters from brain to muscles | Endocrine system: Uses myelinated ducts to reach glands.",
        "Both systems transmit signals at identical velocities through cerebrospinal fluid channels."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_nervous_vs_endocrine_coordination_comparison",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Contrasts electrochemical nerve impulses along neurons vs chemical hormones in bloodstream", "marks": 1},
            {"criterion": "Contrasts rapid, localized, short-lived nervous response vs slower, widespread, prolonged endocrine response", "marks": 1}
        ],
        "hints": [
            "Think about how nerve signals travel (wires/axons) versus how hormones travel (bloodstream).",
            "Nerve impulses act in milliseconds on specific muscles; hormones act over minutes to hours.",
            "Nervous = fast electrochemical impulses via neurons; Endocrine = slower blood-borne chemical hormones."
        ],
        "misconception_tags": ["nervous_endocrine_transport_confusion", "hormone_axon_myth"]
    }


def archetype_02_cns_protection_cranium_meninges_csf(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cns_part = rng.choice([
        ("brain", "bony cranium (skull)"),
        ("spinal cord", "vertebral column of 33 vertebrae with intervertebral cartilage discs"),
    ])
    organ, bone_shield = cns_part

    question_text = (
        f"Because central nervous system neurons have extremely limited capacity for mitotic regeneration after trauma, "
        f"the human {organ} is safeguarded by a three-tier anatomical protection system including the {bone_shield}.\n\n"
        f"What are the other two protective layers surrounding the {organ}, and what physiological functions does the fluid layer perform?"
    )
    correct = (
        "Three meninges membranes and cerebrospinal fluid (CSF); CSF acts as a hydraulic shock absorber, prevents desiccation, "
        "supplies nutrients and oxygen to neurons, and removes metabolic wastes."
    )
    distractors = [
        "Pleural membranes and synovial fluid; synovial fluid lubricates bone joints inside the cerebral cortex.",
        "Pericardium and amniotic fluid; amniotic fluid cushions the adult brain against gravity.",
        "Chitinous exoskeleton and lymph fluid; lymph generates action potentials across the skull."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_cns_protection_cranium_meninges_csf",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies meninges membranes and cerebrospinal fluid (CSF)", "marks": 1},
            {"criterion": "Explains CSF roles in shock absorption, nutrient/O2 supply, and waste removal", "marks": 1}
        ],
        "hints": [
            "What are the three protective membranes beneath the skull/vertebrae called (think of meningitis)?",
            "What clear fluid fills the subarachnoid space and central canal?",
            "Meninges and cerebrospinal fluid (CSF) cushion the CNS and exchange nutrients and wastes."
        ],
        "misconception_tags": ["meninges_pleura_confusion", "csf_synovial_fluid_error"]
    }


def archetype_03_cerebrum_hemispheres_and_voluntary_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    activity = rng.choice([
        "solving a mathematical equation and writing the solution on paper",
        "recognizing a melody and playing a musical instrument intentionally",
        "memorizing a telephone number and dialling it on a keypad",
    ])

    question_text = (
        f"A learner engages in {activity}.\n\n"
        f"Which region of the human brain is primarily responsible for coordinating these actions, and what are its three core functional domains?"
    )
    correct = (
        "The Cerebrum: it controls all voluntary skeletal muscle actions, receives and interprets sensory impulses from sense organs "
        "(sight, hearing, smell, taste, touch), and executes higher cognitive processes (memory, intelligence, reasoning, judgement)."
    )
    distractors = [
        "The Medulla oblongata: it governs conscious mathematical reasoning, voluntary finger movements, and visual memory.",
        "The Cerebellum: it serves as the primary seat of conscious memory storage, auditory perception, and speech comprehension.",
        "The Corpus callosum: it directly contracts skeletal muscles and secretes hormones for voluntary movement."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_cerebrum_hemispheres_and_voluntary_functions",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies the Cerebrum as the largest brain division", "marks": 1},
            {"criterion": "States voluntary actions, sensory perception/interpretation, and higher cognitive thought", "marks": 1}
        ],
        "hints": [
            "Which part of the brain is the largest, occupying the upper cranium?",
            "It has specialized lobes for vision (occipital), hearing (temporal), motor control (frontal), and touch (parietal).",
            "The cerebrum controls voluntary movements, sensory interpretation, and higher cognitive faculties."
        ],
        "misconception_tags": ["cerebrum_cerebellum_function_swap", "medulla_voluntary_error"]
    }


def archetype_04_corpus_callosum_interhemispheric_integration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    clinical_case = rng.choice([
        "coordinating both the left and right hands simultaneously while typing or tying shoelaces",
        "verbally naming an object held out of sight in the left hand (processed by the right hemisphere)",
    ])

    question_text = (
        f"The C-shaped band of white matter located deep beneath the cerebral cortex is the CORPUS CALLOSUM.\n\n"
        f"What is the structural composition of the corpus callosum, and why is it essential for tasks such as {clinical_case}?"
    )
    correct = (
        "It consists of a dense bundle of myelinated axons that connects the left and right cerebral hemispheres, enabling rapid "
        "communication and integration of sensory and motor information between both halves of the brain."
    )
    distractors = [
        "It is an endocrine gland that secretes adrenaline into the third ventricle to accelerate heart rate.",
        "It is a cartilaginous bone plate that physically separates the cerebrum from the cerebellum to prevent friction.",
        "It is a hollow fluid duct that drains excess cerebrospinal fluid from the brain into the jugular vein."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_corpus_callosum_interhemispheric_integration",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies composition as myelinated white matter nerve tract connecting left and right hemispheres", "marks": 1},
            {"criterion": "Explains interhemispheric communication and bilateral integration", "marks": 1}
        ],
        "hints": [
            "The left hemisphere controls the right side of the body, and the right hemisphere controls the left side.",
            "How do the two hemispheres share information so both sides of the body work together?",
            "The corpus callosum bridges the left and right cerebral hemispheres for interhemispheric communication."
        ],
        "misconception_tags": ["corpus_callosum_structural_support_myth", "corpus_callosum_gland_error"]
    }


def archetype_05_cerebellum_motor_coordination_and_muscle_tone(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    symptom = rng.choice([
        "staggering, uncoordinated gait (ataxia), jerky limb movements, and inability to maintain upright balance",
        "loss of fine muscular coordination during gymnastics and inability to maintain normal postural muscle tone",
    ])

    question_text = (
        f"Following a traumatic blow to the lower posterior region of the skull, a patient retains full consciousness and "
        f"can voluntarily initiate movement, but exhibits {symptom}.\n\n"
        f"Which brain structure has been damaged, and what are its normal physiological functions?"
    )
    correct = (
        "The Cerebellum: it coordinates and smooths voluntary skeletal muscle movements initiated by the cerebrum, "
        "maintains equilibrium (balance) and posture, and regulates resting muscle tone."
    )
    distractors = [
        "The Hypothalamus: it initiates all voluntary muscle contractions and stores motor memories.",
        "The Corpus callosum: it regulates inner ear fluid pressure and directly contracts leg muscles.",
        "The Medulla oblongata: it coordinates conscious handwriting and fine finger dexterity."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_cerebellum_motor_coordination_and_muscle_tone",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies the Cerebellum", "marks": 1},
            {"criterion": "States coordination of voluntary muscle movement, maintenance of balance/posture, and muscle tone", "marks": 1}
        ],
        "hints": [
            "Note that the cerebrum initiates voluntary movement, but another structure coordinates it smoothly.",
            "Which structure sits behind and below the cerebrum and receives balance input from the inner ear?",
            "The cerebellum coordinates voluntary movements, maintains balance and posture, and controls muscle tone."
        ],
        "misconception_tags": ["cerebellum_initiates_movement_error", "cerebrum_balance_confusion"]
    }


def archetype_06_medulla_oblongata_vital_autonomic_centres(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    reflex_set = rng.choice([
        "breathing rate, heart rate, blood vessel constriction, and gastrointestinal peristalsis",
        "pulmonary ventilation rhythm, cardiac output, swallowing, coughing, and sneezing",
    ])

    question_text = (
        f"Clinical damage to the lowest brainstem region—the MEDULLA OBLONGATA—frequently proves rapidly fatal, even if the "
        f"cerebral hemispheres remain intact.\n\n"
        f"Why is the medulla oblongata indispensable for immediate survival, and what anatomical crossover occurs within it?"
    )
    correct = (
        f"It houses the vital autonomic reflex centres controlling {reflex_set}, and serves as the site where motor nerve tracts "
        f"cross over (decussate) so the left cerebral hemisphere controls the right side of the body and vice versa."
    )
    distractors = [
        "It is the sole site of red blood cell production and oxygen binding in the human head.",
        "It controls voluntary conscious decision-making, spoken language translation, and long-term autobiographical memory recall.",
        "It secretes insulin and glucagon directly into the spinal cord to fuel brain metabolism."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_medulla_oblongata_vital_autonomic_centres",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies vital involuntary autonomic reflexes (breathing, heartbeat, vasomotor, peristalsis)", "marks": 1},
            {"criterion": "Identifies decussation (crossing over) of nerve pathways between brain and spinal cord", "marks": 1}
        ],
        "hints": [
            "What involuntary actions keep you alive while you are in deep sleep or under anaesthesia?",
            "Breathing and heartbeat are controlled by the medulla oblongata.",
            "The medulla oblongata regulates vital autonomic functions and crosses nerve tracts between left and right sides."
        ],
        "misconception_tags": ["medulla_conscious_control_myth", "ipsilateral_brain_control_error"]
    }


def archetype_07_hypothalamus_homeostatic_regulatory_hub(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    homeostatic_var = rng.choice([
        "core body temperature (37 °C) and blood water potential (osmoregulation via ADH)",
        "thermoregulation, thirst, hunger/satiety, and neuroendocrine control of the pituitary gland",
    ])

    question_text = (
        f"Located immediately superior to the pituitary gland in the diencephalon is the HYPOTHALAMUS.\n\n"
        f"What vital integrative role does the hypothalamus play in human physiology regarding {homeostatic_var}?"
    )
    correct = (
        f"It acts as the master homeostatic control centre regulating {homeostatic_var}, bridging the nervous and endocrine "
        f"systems by synthesizing ADH and releasing factors that govern the pituitary gland."
    )
    distractors = [
        "It coordinates skeletal muscle balance during sprinting and processes high-pitched auditory sound frequencies.",
        "It acts as a mechanical pump that circulates cerebrospinal fluid through the spinal nerves.",
        "It forms the outer protective fibrous coat of the brain underneath the cranium."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_hypothalamus_homeostatic_regulatory_hub",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies homeostatic regulation of body temperature, osmoregulation, hunger, thirst, sleep, and emotions", "marks": 1},
            {"criterion": "Identifies neuroendocrine link controlling the pituitary gland", "marks": 1}
        ],
        "hints": [
            "Which small brain region monitors blood temperature and blood water concentration?",
            "It sits directly above the pituitary gland and links the nervous and endocrine systems.",
            "The hypothalamus is the homeostatic control centre for temperature, water balance, hunger, thirst, and emotions."
        ],
        "misconception_tags": ["hypothalamus_motor_balance_confusion", "pituitary_superior_error"]
    }


def archetype_08_spinal_cord_cytoarchitecture_grey_vs_white_matter(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"In a transverse cross-section of the human spinal cord, the distribution of grey matter and white matter is the "
        f"exact inverse of their arrangement in the cerebral hemispheres.\n\n"
        f"Which option accurately describes the spatial arrangement and histological composition of grey and white matter in the spinal cord?"
    )
    correct = (
        "Spinal cord has an inner H-shaped core of grey matter (composed of neuron cell bodies, dendrites, and synapses) "
        "surrounded by an outer layer of white matter (composed of myelinated axons running in ascending and descending tracts)."
    )
    distractors = [
        "Spinal cord has an outer cortex of grey matter surrounding an inner core of white matter, identical to the cerebrum.",
        "Grey matter consists exclusively of dead calcified bone cells, while white matter consists of pure adipose fat tissue.",
        "White matter contains only unmyelinated cell bodies, while grey matter contains only myelinated Schwann cell axons."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_spinal_cord_cytoarchitecture_grey_vs_white_matter",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies inner H-shaped grey matter and outer white matter in spinal cord", "marks": 1},
            {"criterion": "States grey matter contains cell bodies/dendrites while white matter contains myelinated axons", "marks": 1}
        ],
        "hints": [
            "Look at the butterfly / H-shape in the centre of the spinal cord cross-section.",
            "Why is white matter white? Because fatty myelin sheaths insulate the axons.",
            "Inner H-shaped grey matter = cell bodies/dendrites; Outer white matter = myelinated axons."
        ],
        "misconception_tags": ["spinal_cord_brain_matter_inversion", "myelin_in_grey_matter_error"]
    }


def archetype_09_autonomic_nervous_system_sympathetic_vs_parasympathetic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    visceral_pairs = [
        ("Heart rate and Bronchioles", "Sympathetic: Increases heart rate & dilates bronchioles | Parasympathetic: Decreases heart rate & constricts bronchioles"),
        ("Pupil aperture and Peristalsis", "Sympathetic: Dilates pupil & inhibits digestive peristalsis | Parasympathetic: Constricts pupil & stimulates digestive peristalsis"),
        ("Glycogenolysis and Salivation", "Sympathetic: Stimulates liver glycogen conversion to glucose & inhibits watery saliva | Parasympathetic: Stimulates digestive secretions & bile release"),
    ]
    organs, correct_effects = rng.choice(visceral_pairs)

    question_text = (
        f"The autonomic nervous system (ANS) regulates involuntary visceral effectors through dual innervation by the "
        f"sympathetic and parasympathetic divisions, which function antagonistically.\n\n"
        f"How do these two divisions act on '{organs}' to maintain physiological balance between emergency ('fight-or-flight') and resting ('rest-and-digest') states?"
    )
    correct = correct_effects
    distractors = [
        f"Sympathetic: Decreases heart rate, constricts pupils, and stimulates digestion | Parasympathetic: Accelerates heart rate and dilates bronchioles.",
        f"Both sympathetic and parasympathetic divisions produce identical excitatory stimulation on {organs} simultaneously.",
        f"The autonomic nervous system is under conscious voluntary control from the motor cortex of the frontal lobe."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_autonomic_nervous_system_sympathetic_vs_parasympathetic",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Explains antagonistic double innervation of internal organs", "marks": 1},
            {"criterion": f"Accurately contrasts sympathetic vs parasympathetic action on {organs}", "marks": 1}
        ],
        "hints": [
            "Sympathetic prepares the body for emergency ('fight or flight'): more O2, faster heart, wider pupils, paused digestion.",
            "Parasympathetic restores baseline ('rest and digest'): slower heart, active digestion.",
            f"Match the antagonistic actions for {organs}."
        ],
        "misconception_tags": ["sympathetic_parasympathetic_reversal", "voluntary_autonomic_confusion"]
    }


def archetype_10_neuron_structural_types_motor_sensory_interneuron(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    focus_neuron = rng.choice([
        ("Sensory (afferent) neuron", "Unipolar/pseudounipolar cell body located in the dorsal root ganglion; carries impulses from receptors to the CNS"),
        ("Motor (efferent) neuron", "Multipolar cell body located in spinal grey matter; carries impulses from the CNS via the ventral root to effectors (muscles/glands)"),
        ("Interneuron (connector neuron)", "Multipolar unmyelinated neuron located entirely within CNS grey matter; relays impulses from sensory neurons to motor neurons"),
    ])
    n_type, n_desc = focus_neuron

    question_text = (
        f"In electrochemical conduction across the neural axis, individual conducting cells are specialized "
        f"for afferent reception, central processing, or efferent delivery.\n\n"
        f"Which option correctly characterizes the cytoarchitecture, soma position, and transmission polarity of a '{n_type}'?"
    )
    correct = f"{n_type}: {n_desc}; within every conducting cell, dendrites carry action potentials TOWARDS the perikaryon while the axon carries them AWAY."
    distractors = [
        f"{n_type}: Axon conducts action potentials towards the perikaryon while dendrites direct them away toward peripheral effectors.",
        f"{n_type}: Embedded directly inside myofibrils where it contracts mechanically without initiating action potentials.",
        f"{n_type}: Devoid of a nucleus or soma and circulates chemical hormones through lymphatic channels."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_neuron_structural_types_motor_sensory_interneuron",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies structure, cell body location, and pathway of {n_type}", "marks": 1},
            {"criterion": "States universal intracellular direction: Dendrites -> Cell Body -> Axon", "marks": 1}
        ],
        "hints": [
            "Remember the rule inside any neuron: Dendrites bring impulses TO the cell body; Axons take impulses AWAY.",
            "Sensory goes Receptor -> CNS; Interneuron bridges inside CNS; Motor goes CNS -> Effector.",
            f"Verify the exact description for {n_type}."
        ],
        "misconception_tags": ["dendrite_axon_direction_inversion", "sensory_motor_role_swap"]
    }


def archetype_11_myelin_sheath_schwann_cells_saltatory_conduction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    velocity_comp = rng.choice(["100 m/s in myelinated fibres versus 1–2 m/s in unmyelinated fibres", "up to 120 m/s in large myelinated axons compared to <2 m/s in unmyelinated axons"])

    question_text = (
        f"Peripheral motor and sensory axons are enveloped by a segmented lipid-protein layer called the MYELIN SHEATH, "
        f"formed by concentric wrappings of Schwann cells, resulting in conduction velocities of {velocity_comp}.\n\n"
        f"What are the two primary physiological functions of the myelin sheath?"
    )
    correct = (
        "It provides electrical insulation that prevents impulse short-circuiting between adjacent axons, and accelerates "
        "impulse transmission by forcing action potentials to jump rapidly from one Node of Ranvier to the next (saltatory conduction)."
    )
    distractors = [
        "It slows down nerve impulses so the brain does not become overwhelmed by sensory data.",
        "It synthesizes neurotransmitters and pumps them directly through the central canal of the spinal cord.",
        "It acts as a contractile muscle sheath that physically squeezes the axon to push blood toward the brain."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_myelin_sheath_schwann_cells_saltatory_conduction",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies electrical insulation of the axon", "marks": 1},
            {"criterion": "Identifies acceleration of nerve impulse transmission (saltatory conduction across Nodes of Ranvier)", "marks": 1}
        ],
        "hints": [
            "Like plastic insulation around a copper electrical wire, myelin insulates the axon.",
            "Because ions only cross at the uninsulated gaps (Nodes of Ranvier), the impulse jumps rapidly.",
            "Myelin insulates the axon and speeds up impulse conduction."
        ],
        "misconception_tags": ["myelin_slows_impulse_myth", "myelin_contractile_fallacy"]
    }


def archetype_12_synapse_neurotransmitter_physiology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    transmitter = rng.choice(["acetylcholine", "dopamine or acetylcholine", "excitatory neurotransmitters"])

    question_text = (
        f"A SYNAPSE is the microscopic functional junction between the terminal axon knob of a pre-synaptic neuron and the "
        f"dendrite of a post-synaptic neuron.\n\n"
        f"How is a nerve impulse transmitted across the synaptic cleft using {transmitter}, and why can impulses cross a synapse in ONE direction only?"
    )
    correct = (
        f"Arrival of an electrical impulse triggers synaptic vesicles in the pre-synaptic axon terminal to release {transmitter} "
        f"by exocytosis; the chemicals diffuse across the cleft and bind specific receptors present ONLY on the post-synaptic dendrite membrane."
    )
    distractors = [
        "Electrical sparks jump directly across the synaptic gap like lightning, allowing bidirectional flow in either direction.",
        "The pre-synaptic axon physically fuses its cytoplasm with the post-synaptic dendrite so action potentials never convert to chemicals.",
        "Neurotransmitters are released by dendrites and absorbed by synaptic vesicles in the pre-synaptic axon."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_synapse_neurotransmitter_physiology",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Explains electrical-to-chemical-to-electrical conversion via neurotransmitter diffusion across synaptic cleft", "marks": 1},
            {"criterion": "Explains unidirectionality: vesicles only in pre-synaptic knob, receptors only on post-synaptic dendrite", "marks": 1}
        ],
        "hints": [
            "Can an electrical action potential jump across an empty fluid gap without a chemical bridge?",
            "Why can't the signal travel backwards? Look at where the vesicles and receptors are located.",
            "Pre-synaptic terminals release neurotransmitters; post-synaptic membranes carry the receptors, enforcing one-way flow."
        ],
        "misconception_tags": ["electrical_spark_synapse_myth", "bidirectional_synapse_error"]
    }


def archetype_13_reflex_arc_five_component_pathway(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    incident = rng.choice([
        ("accidentally touching a scorching iron with a fingertip", "pain/heat receptors in the skin of the finger", "biceps muscle of the arm"),
        ("stepping barefoot onto a sharp Acacia thorn", "nociceptors (pain receptors) in the sole of the foot", "flexor muscles of the leg"),
        ("tapping the patellar tendon just below the kneecap", "stretch receptors in the quadriceps muscle", "quadriceps femoris effector muscle"),
    ])
    event, rec, eff = incident

    question_text = (
        f"Consider the physiological reflex response triggered when {event}.\n\n"
        f"Which sequence accurately traces the anatomical pathway of the nerve impulse along the reflex arc from reception to response?"
    )
    correct = (
        f"{rec} → Sensory neuron (via dorsal root & dorsal root ganglion) → Interneuron in grey matter of spinal cord "
        f"(across synapses) → Motor neuron (via ventral root) → {eff} contracts."
    )
    distractors = [
        f"{rec} → Motor neuron (via ventral root) → Cerebrum → Interneuron → Sensory neuron (via dorsal root) → {eff}.",
        f"{eff} → Sensory neuron → Medulla oblongata → Corpus callosum → Motor neuron → {rec}.",
        f"{rec} → Sensory neuron → Ventral root → White matter of cerebrum → Dorsal root → {eff}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_reflex_arc_five_component_pathway",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Traces 5 components in exact order: Receptor -> Sensory neuron -> Interneuron -> Motor neuron -> Effector", "marks": 1},
            {"criterion": "Correctly assigns dorsal root entry for sensory neuron and ventral root exit for motor neuron", "marks": 1}
        ],
        "hints": [
            "Remember: Sensory neurons enter the back (Dorsal root); Motor neurons exit the front (Ventral root).",
            "The 5 stations are: Receptor -> Sensory -> Interneuron -> Motor -> Effector.",
            f"Follow the pathway from {rec} through the spinal cord to {eff}."
        ],
        "misconception_tags": ["dorsal_ventral_root_reversal", "reflex_arc_brain_first_error"]
    }


def archetype_14_reflex_action_vs_voluntary_action_protective_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"When a person touches a hot object, they pull their hand away BEFORE they consciously feel the sensation of pain.\n\n"
        f"What is the biological and evolutionary significance of coordinating a spinal reflex action directly through the "
        f"spinal cord while sending a secondary ascending impulse to the cerebrum?"
    )
    correct = (
        "The short spinal reflex arc bypasses time-consuming conscious deliberation in the cerebrum, producing an immediate, "
        "rapid withdrawal that minimizes severe tissue burn/damage, while the ascending tract informs the brain of the pain moments later."
    )
    distractors = [
        "The spinal cord blocks the brain from ever learning that an injury occurred so the person remains calm.",
        "Reflex actions take longer than voluntary actions because the impulse must travel up to the cerebellum first.",
        "Conscious pain is felt first in the fingers because pain receptors think independently of the central nervous system."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_reflex_action_vs_voluntary_action_protective_value",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Explains shortened distance/synapse count in spinal cord yields rapid response", "marks": 1},
            {"criterion": "Identifies protective value of preventing or minimizing tissue damage before cerebral pain perception", "marks": 1}
        ],
        "hints": [
            "Why doesn't the impulse travel all the way up to the brain and back down before moving your hand?",
            "Every extra centimetre and synapse adds delay during which your skin would burn further.",
            "Spinal reflex coordination provides rapid, automatic protection from tissue damage."
        ],
        "misconception_tags": ["pain_causes_reflex_withdrawal_myth", "cerebral_reflex_delay_confusion"]
    }


def archetype_15_dorsal_vs_ventral_root_lesion_diagnostics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    lesion_case = rng.choice([
        (
            "the DORSAL ROOT of a spinal nerve innervating the right arm is surgically severed",
            "The person CANNOT feel pain or touch stimuli applied to the right arm (sensory anaesthesia), but CAN still move the right arm voluntarily when instructed (motor pathways intact)."
        ),
        (
            "the VENTRAL ROOT of a spinal nerve innervating the left leg is crushed in an accident",
            "The person FEELS full pain and touch stimuli on the left leg (sensory pathway intact), but CANNOT move the left leg either reflexively or voluntarily (flaccid motor paralysis)."
        ),
    ])
    injury_desc, clinical_outcome = lesion_case

    question_text = (
        f"In a clinical neurology case, {injury_desc}, while all other spinal structures remain unharmed.\n\n"
        f"What specific combination of sensory perception and motor capability will be observed in the affected limb?"
    )
    correct = clinical_outcome
    distractors = [
        "The person loses both all sensory feeling and all voluntary movement in all four limbs simultaneously.",
        "The person experiences heightened sensitivity to pain and continuous involuntary muscle spasms in the limb.",
        "No effect is observed because dorsal and ventral roots carry identical mixed sensory and motor axons."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_dorsal_vs_ventral_root_lesion_diagnostics",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Applies Bell-Magendie law: Dorsal root = purely sensory afferent; Ventral root = purely motor efferent", "marks": 1},
            {"criterion": "Accurately predicts dissociation between sensation and motor contraction", "marks": 1}
        ],
        "hints": [
            "Dorsal root carries ONLY sensory neurons into the spinal cord.",
            "Ventral root carries ONLY motor neurons out to the effectors.",
            "If Dorsal is cut -> no feeling, can still move dynamically from brain; if Ventral is cut -> can feel, cannot move."
        ],
        "misconception_tags": ["dorsal_ventral_mixed_root_myth", "lesion_outcome_inversion"]
    }


def archetype_16_alzheimers_disease_etiology_and_pathology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"ALZHEIMER'S DISEASE is a progressive, irreversible neurodegenerative disorder affecting primarily elderly individuals.\n\n"
        f"What are the underlying cellular pathologies in the brain and the resulting clinical symptoms of Alzheimer's disease?"
    )
    correct = (
        "Progressive degeneration and death of cerebral cortex neurons accompanied by abnormal protein plaques and tangles "
        "and acetylcholine deficiency, causing severe memory loss, confusion, disorientation, and cognitive decline."
    )
    distractors = [
        "Bacterial infection of the middle ear ossicles causing temporary conductive hearing loss and dizziness.",
        "Excessive growth of myelin sheaths around peripheral motor neurons causing superhuman muscular strength.",
        "Acute viral inflammation of the sciatic nerve in teenagers that resolves completely within 48 hours."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_alzheimers_disease_etiology_and_pathology",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_brain_sagittal_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies degeneration/atrophy of cerebral neurons (hippocampus/cortex) and plaque accumulation", "marks": 1},
            {"criterion": "Identifies clinical symptoms of progressive memory loss, confusion, and dementia", "marks": 1}
        ],
        "hints": [
            "Which part of the brain controls memory, reasoning, and personality?",
            "In Alzheimer's disease, cortical and hippocampal neurons degenerate.",
            "Cortical neurodegeneration and plaque accumulation cause progressive memory loss and confusion."
        ],
        "misconception_tags": ["alzheimers_myelin_confusion", "reversible_infectious_dementia_myth"]
    }


def archetype_17_multiple_sclerosis_autoimmune_demyelination(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"MULTIPLE SCLEROSIS (MS) is a chronic progressive neurological disorder involving the immune system.\n\n"
        f"How does the pathology of Multiple Sclerosis impair nerve impulse transmission and affect a patient's bodily functions?"
    )
    correct = (
        "The body's own immune system attacks and destroys the insulating myelin sheaths of CNS neurons, leaving scar tissue "
        "that slows, distorts, or blocks nerve impulses, leading to progressive loss of muscle coordination, weakness, and visual impairment."
    )
    distractors = [
        "The immune system destroys the crystalline lens of the eye, causing immediate far-sightedness without affecting nerves.",
        "Schwann cells multiply uncontrollably to form bone spurs inside the vertebral column.",
        "Synaptic clefts fuse together permanently, causing nerve impulses to travel ten times faster than normal."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_multiple_sclerosis_autoimmune_demyelination",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reflex_arc_spinal_cord_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies autoimmune destruction of the myelin sheath (demyelination)", "marks": 1},
            {"criterion": "Explains that loss of insulation slows/blocks nerve impulses, causing motor and sensory disabilities", "marks": 1}
        ],
        "hints": [
            "What happens to an electrical wire if its insulating coat is stripped away and damaged?",
            "In Multiple Sclerosis, the immune system attacks the myelin sheath.",
            "Autoimmune demyelination disrupts impulse conduction, causing motor weakness and coordination loss."
        ],
        "misconception_tags": ["ms_alzheimers_pathology_swap", "myelin_hypertrophy_error"]
    }


# ---------------------------------------------------------------------------
# Campbell Curated Plate Subskills 18–25 ('human_eye')
# ---------------------------------------------------------------------------

def archetype_18_curated_plate_eye_cornea(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_eye_plate_spec(seed, "cornea")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the anterior ocular structure indicated by pin {target_pin} on the longitudinal cross-section of the human eye, "
        f"and explain two structural adaptations that enable it to perform its primary optical role."
    )
    correct = (
        f"Pin {target_pin} is the Cornea: it is transparent and lacks blood vessels (avascular) to permit unobstructed light entry, "
        f"and has a steeply curved convex outer surface that provides the majority (~70%) of light refraction into the eye."
    )
    distractors = [
        f"Pin {target_pin} is the Sclera: it is opaque white and reflects all incoming light rays away from the pupil.",
        f"Pin {target_pin} is the Retina: it contains dense rods and cones at the very front surface of the eyeball.",
        f"Pin {target_pin} is the Iris: it contracts to change the focal length of the optic nerve."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_curated_plate_eye_cornea",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Cornea", "marks": 1},
            {"criterion": "Explains transparency/avascularity for light transmission and convex curvature for primary refraction", "marks": 1}
        ],
        "hints": [
            f"Locate pin {target_pin} at the transparent front dome of the eyeball.",
            "Because air-to-cornea has the largest change in refractive index, most light bending occurs here.",
            f"Pin {target_pin} is the cornea, which admits and refracts incoming light rays."
        ],
        "misconception_tags": ["lens_only_refraction_myth", "cornea_sclera_confusion"]
    }


def archetype_19_curated_plate_eye_iris_and_pupil(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    target_key = rng.choice(["iris", "pupil"])
    spec = build_curated_eye_plate_spec(seed, target_key)
    target_pin = spec["target_pin"]
    structure_label = "Iris" if target_key == "iris" else "Pupil"

    question_text = (
        f"Examine the anterior chamber of the eye indicated by pin {target_pin}.\n\n"
        f"Which option correctly identifies pin {target_pin} and explains how the iris and pupil interact to regulate retinal illumination?"
    )
    correct = (
        f"Pin {target_pin} indicates the {structure_label}; the pigmented muscular iris contains antagonistic circular and radial smooth "
        f"muscles that adjust the diameter of the central pupil aperture to control the amount of light entering the eye."
    )
    distractors = [
        f"Pin {target_pin} indicates the Ciliary Body; it alters the curvature of the cornea during distant vision.",
        f"Pin {target_pin} indicates the Fovea Centralis; it absorbs excess light and converts it directly into aqueous humour.",
        f"Pin {target_pin} indicates the Suspensory Ligament; it pulls the pupil shut during sleep."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_curated_plate_eye_iris_and_pupil",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the {structure_label}", "marks": 1},
            {"criterion": "Explains muscular iris regulation of pupil aperture during the pupillary reflex", "marks": 1}
        ],
        "hints": [
            f"Look at pin {target_pin} positioned between the cornea and the biconvex lens.",
            "The coloured muscular ring is the iris, and the central hole is the pupil.",
            f"Pin {target_pin} is the {structure_label}, regulating light entry into the posterior chamber."
        ],
        "misconception_tags": ["pupil_solid_structure_myth", "iris_accommodation_confusion"]
    }


def archetype_20_curated_plate_eye_biconvex_lens(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_eye_plate_spec(seed, "biconvex_lens")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the refractive structure indicated by pin {target_pin} in the human eye, and explain why its "
        f"elasticity is essential for clear vision across varying object distances."
    )
    correct = (
        f"Pin {target_pin} is the Biconvex Crystalline Lens; its transparent, elastic protein structure allows its curvature "
        f"(convexity) to be changed by the ciliary body and suspensory ligaments to fine-focus light onto the retina (accommodation)."
    )
    distractors = [
        f"Pin {target_pin} is the Cornea; it is rigid bone that slides backward and forward inside the vitreous humour.",
        f"Pin {target_pin} is the Blind Spot; it blocks ultraviolet rays by turning opaque black in sunlight.",
        f"Pin {target_pin} is the Choroid; it contains red blood cells that refract light onto the sclera."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_curated_plate_eye_biconvex_lens",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Biconvex Lens", "marks": 1},
            {"criterion": "Explains elastic curvature adjustment for fine-focusing light onto the retina (accommodation)", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the oval disc suspended directly behind the pupil.",
            "Unlike a rigid glass camera lens that moves back and forth, the eye's lens changes shape.",
            f"Pin {target_pin} is the elastic biconvex lens responsible for accommodation."
        ],
        "misconception_tags": ["rigid_lens_translation_myth", "lens_cornea_identity_swap"]
    }


def archetype_21_curated_plate_eye_ciliary_body_and_ligaments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    target_key = rng.choice(["ciliary_body", "suspensory_ligaments"])
    spec = build_curated_eye_plate_spec(seed, target_key)
    target_pin = spec["target_pin"]
    label_name = "Ciliary Body & Muscle" if target_key == "ciliary_body" else "Suspensory Ligaments"

    question_text = (
        f"Identify the ocular accommodation component indicated by pin {target_pin}, and describe its mechanical action "
        f"when a person shifts their gaze from a distant mountain to a book held 25 cm away."
    )
    correct = (
        f"Pin {target_pin} indicates the {label_name}; during near vision (<6 m), the ciliary muscles contract inward, "
        f"causing the inelastic suspensory ligaments to slacken so the elastic lens recoils into a more convex shape."
    )
    distractors = [
        f"Pin {target_pin} indicates the {label_name}; during near vision, the ciliary muscles relax and pull the suspensory ligaments tight to flatten the lens.",
        f"Pin {target_pin} indicates the Optic Nerve; it contracts to pull the retina closer to the cornea.",
        f"Pin {target_pin} indicates the Radial Iris Muscle; it secretes vitreous humour to inflate the eyeball."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_curated_plate_eye_ciliary_body_and_ligaments",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as {label_name}", "marks": 1},
            {"criterion": "Correctly describes ciliary contraction -> ligament slackening -> more convex lens for near vision", "marks": 1}
        ],
        "hints": [
            f"Locate pin {target_pin} anchoring the margin of the biconvex lens.",
            "Remember: Ciliary muscle is a circular sphincter; when it contracts, its ring diameter gets smaller, loosening the ligaments.",
            f"Pin {target_pin} is the {label_name}, which slackens tension during near accommodation."
        ],
        "misconception_tags": ["ciliary_contraction_pulls_ligaments_tight_error", "ligament_active_muscle_myth"]
    }


def archetype_22_curated_plate_eye_sclera_and_choroid(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    target_key = rng.choice(["sclera", "choroid"])
    spec = build_curated_eye_plate_spec(seed, target_key)
    target_pin = spec["target_pin"]

    if target_key == "sclera":
        correct = (
            f"Pin {target_pin} is the Sclera: a tough, non-elastic, opaque white fibrous outer coat that protects the delicate "
            f"inner eye layers, maintains eyeball shape, and provides attachment surfaces for extrinsic eye muscles."
        )
    else:
        correct = (
            f"Pin {target_pin} is the Choroid: a vascular, darkly melanin-pigmented middle layer that supplies oxygen and "
            f"nutrients to the retina while absorbing stray light rays to prevent confusing internal reflection."
        )

    question_text = (
        f"The wall of the human eyeball consists of three concentric tunics (layers). "
        f"Identify the tunic indicated by pin {target_pin} and explain how its histological structure suits its function."
    )
    distractors = [
        f"Pin {target_pin} is the Retina: a hollow air-filled layer that amplifies sound vibrations inside the orbit.",
        f"Pin {target_pin} is the Cornea: a layer of striated voluntary muscle that blinks the eyelid.",
        f"Pin {target_pin} is the Conjunctiva: a layer of yellow fat that converts light into electrical action potentials."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_curated_plate_eye_sclera_and_choroid",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as {'Sclera' if target_key == 'sclera' else 'Choroid'}", "marks": 1},
            {"criterion": "Matches fibrous protection (sclera) or vascular nutrition + pigment reflection absorption (choroid)", "marks": 1}
        ],
        "hints": [
            "From outside to inside, the 3 eye layers are: Sclera (outer), Choroid (middle), Retina (inner).",
            f"Check which tunic pin {target_pin} points to on the posterior wall.",
            "Sclera = tough protective white outer tunic; Choroid = pigmented vascular middle tunic preventing internal reflection."
        ],
        "misconception_tags": ["eye_tunic_order_confusion", "choroid_photoreceptor_error"]
    }


def archetype_23_curated_plate_eye_retina_photoreceptors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_eye_plate_spec(seed, "retina")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the innermost sensory tunic indicated by pin {target_pin}, and contrast the two classes of "
        f"photoreceptor cells embedded within it."
    )
    correct = (
        f"Pin {target_pin} is the Retina; it contains RODS (stimulated by dim light for black-and-white peripheral vision) "
        f"and CONES (stimulated by bright light for high-acuity trichromatic colour vision)."
    )
    distractors = [
        f"Pin {target_pin} is the Choroid; it contains rods for bright colour vision and cones for dim night vision.",
        f"Pin {target_pin} is the Sclera; it contains mechanoreceptor hair cells that transduce light pressure into sound.",
        f"Pin {target_pin} is the Vitreous Membrane; it reflects light back out through the pupil like a mirror."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_curated_plate_eye_retina_photoreceptors",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Retina", "marks": 1},
            {"criterion": "Contrasts Rods (dim light, monochrome) vs Cones (bright light, colour acuity)", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} indicates the innermost layer where inverted optical images are focused.",
            "Mnemonic: 'C' for Cones = 'C'olour (bright light); Rods = dim light / night vision.",
            f"Pin {target_pin} is the retina housing rods and cones."
        ],
        "misconception_tags": ["rods_cones_function_swap", "retina_middle_layer_error"]
    }


def archetype_24_curated_plate_eye_fovea_centralis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_eye_plate_spec(seed, "fovea_centralis")
    target_pin = spec["target_pin"]

    question_text = (
        f"When you look directly at fine print in bright daylight, the optical image is focused onto the specialized retinal "
        f"depression indicated by pin {target_pin}.\n\n"
        f"Identify pin {target_pin} and explain why it produces the sharpest, clearest visual acuity in the human eye."
    )
    correct = (
        f"Pin {target_pin} is the Fovea Centralis (Yellow Spot); it contains the highest density of tightly packed CONES "
        f"with zero rods and thinned overlying neural layers, providing maximum daytime colour resolution and visual acuity."
    )
    distractors = [
        f"Pin {target_pin} is the Blind Spot (Optic Disc); it contains 100% rods and zero cones for night vision.",
        f"Pin {target_pin} is the Macula of the Utricle; it contains calcium carbonate otoliths that focus gravity.",
        f"Pin {target_pin} is the Ciliary Fovea; it secretes tears to wash dust off the retina."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_curated_plate_eye_fovea_centralis",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Fovea Centralis (Yellow Spot)", "marks": 1},
            {"criterion": "Explains dense concentration of cones (and absence of rods) yields sharpest visual acuity", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} lies on the posterior retina directly opposite the centre of the lens.",
            "This region is called the yellow spot or fovea centralis.",
            "Because it is packed exclusively with cones, it forms the clearest image in bright light."
        ],
        "misconception_tags": ["fovea_blind_spot_confusion", "fovea_packed_with_rods_error"]
    }


def archetype_25_curated_plate_eye_blind_spot_and_optic_nerve(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    target_key = rng.choice(["blind_spot", "optic_nerve"])
    spec = build_curated_eye_plate_spec(seed, target_key)
    target_pin = spec["target_pin"]

    if target_key == "blind_spot":
        correct = (
            f"Pin {target_pin} is the Blind Spot (Optic Disc); no image can be detected here because it is completely devoid "
            f"of photoreceptor cells (no rods or cones) where ganglion axons converge to exit the eyeball."
        )
    else:
        correct = (
            f"Pin {target_pin} is the Optic Nerve; it consists of sensory neuron axons that conduct nerve impulses generated "
            f"by the retina to the visual cortex of the occipital lobe of the cerebrum for image interpretation."
        )

    question_text = (
        f"Examine the posterior exit point of the eyeball indicated by pin {target_pin}.\n\n"
        f"Which statement accurately identifies pin {target_pin} and explains its neuro-anatomical properties?"
    )
    distractors = [
        f"Pin {target_pin} is the Yellow Spot (Fovea); it contains the highest concentration of cones in the eye.",
        f"Pin {target_pin} is the Eustachian Tube; it drains excess aqueous humour from the retina to the pharynx.",
        f"Pin {target_pin} is a motor nerve that transmits impulses from the cerebellum to contract the retina."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_curated_plate_eye_blind_spot_and_optic_nerve",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as {'Blind Spot' if target_key == 'blind_spot' else 'Optic Nerve'}", "marks": 1},
            {"criterion": "Explains absence of rods/cones at blind spot or sensory impulse conduction to cerebral occipital cortex", "marks": 1}
        ],
        "hints": [
            f"Locate pin {target_pin} where the nerve bundle exits the back of the eyeball.",
            "At the exit point (blind spot), there is no room for rods or cones; the nerve bundle itself is the optic nerve.",
            f"Verify the exact function of pin {target_pin}."
        ],
        "misconception_tags": ["blind_spot_has_rods_myth", "optic_nerve_motor_error"]
    }
