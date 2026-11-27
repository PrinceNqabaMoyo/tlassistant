"""
Subskill Archetypes 01 to 25 for Grade 12 Life Sciences:
Topic: 'Human evolution' (Term 3).

Covers:
  - 01–06: Primate classification, anatomical & reproductive traits, shared features with African apes, genetic homology
  - 07–15: Bipedalism vs Quadrupedalism: advantages, foramen magnum, S-curve vs C-curve spine, bowl pelvis, valgus knee, arched foot, intermembral index, center of gravity
  - 16–25: Craniofacial, dentition & braincase evolution: prognathism, cranial capacity trends, dental arcades, canines/diastema, palate, brow ridge, sagittal crest, chin, post-orbital constriction, Broca/Wernicke areas
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls12_human_evolution_common import (
    build_pelvic_girdle_comparison_svg,
    build_phylogenetic_tree_svg,
    build_skull_comparison_svg,
)


def archetype_01_taxonomic_classification_order_primates_family_hominidae(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rank = rng.choice([
        ("Order", "Primates", "characterized by grasping hands with opposable thumbs, stereoscopic vision, and flat nails"),
        ("Family", "Hominidae", "encompassing modern humans, chimpanzees, gorillas, and orangutans sharing a common ancestor"),
        ("Genus", "Homo", "designating hominins with expanded braincases, obligate bipedalism, and systematic tool manufacture"),
    ])
    rank_level, rank_name, rank_desc = rank

    question_text = (
        f"In biological classification according to the Linnaean taxonomic hierarchy, modern humans (*Homo sapiens*) "
        f"are classified within the animal kingdom.\n\n"
        f"Which statement accurately pairs the taxonomic rank of '{rank_level}' with its valid taxon and distinguishing characteristic?"
    )
    correct = f"{rank_level} {rank_name}: {rank_desc}."
    distractors = [
        f"{rank_level} Carnivora: characterized by retractile claws, specialized carnassial teeth, and solitary nocturnal hunting.",
        f"{rank_level} Rodentia: characterized by continuously growing chisel-like incisors and reproduction via seasonal litters.",
        f"{rank_level} Cetacea: characterized by fusiform marine bodies and flippers derived from forelimbs."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_taxonomic_classification_order_primates_family_hominidae",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies {rank_level} as {rank_name}", "marks": 1},
            {"criterion": "States diagnostic biological features of the taxon", "marks": 1}
        ],
        "hints": [
            "Kingdom = Animalia; Phylum = Chordata; Class = Mammalia; Order = Primates; Family = Hominidae.",
            "Humans belong to the Order Primates and Family Hominidae.",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["taxonomic_rank_inversion", "hominid_vs_primate_confusion"]
    }


def archetype_02_primate_morphological_adaptations_hands_and_vision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    adaptation_focus = rng.choice([
        ("opposable pollex (thumb)", "enables a precision grip and power grip for manipulating objects and tools with dexterous motor control"),
        ("stereoscopic binocular vision", "forward-facing eyes with overlapping visual fields that provide precise depth perception (3D judgment)"),
        ("flattened nails instead of claws", "exposes tactile friction ridges (dermatoglyphs) on sensitive fingertips for enhanced sensory feedback and tactile discrimination"),
    ])
    trait, function = adaptation_focus

    question_text = (
        f"Living members of the order Primates exhibit distinct anatomical adaptations suited for arboreal exploration "
        f"and fine sensory coordination.\n\n"
        f"How does the development of '{trait}' functionally enhance primate survival?"
    )
    correct = f"The {trait} {function}."
    distractors = [
        f"The {trait} secretes chemical pheromones to deter predatory snakes from climbing trees.",
        f"The {trait} functions primarily to absorb calcium directly from rainwater.",
        f"The {trait} stores glycogen reserves to fuel long bouts of metabolic torpor during winter."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_primate_morphological_adaptations_hands_and_vision",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains functional significance of {trait}", "marks": 2}
        ],
        "hints": [
            "Consider how forward eyes or grasping fingers allow primates to interact with their environment.",
            "Forward eyes give depth perception; thumbs give grasping dexterity; nails protect sensitive pads.",
            "Contrast binocular depth perception, opposable-thumb grasping, and protective flat nails against non-primate traits."
        ],
        "misconception_tags": ["primate_claws_vs_nails_confusion", "monocular_vision_misconception"]
    }


def archetype_03_primate_brain_and_reproductive_traits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rep_trait = rng.choice([
        ("large brain relative to body mass", "expanded cerebral cortex supporting complex social hierarchies, learned behaviours, and communication"),
        ("single offspring per reproductive event", "concentrates parental metabolic resources on one infant, maximizing juvenile survival through extended lactation and care"),
        ("prolonged gestation and infant dependency", "provides an extended developmental window for juvenile neural maturation and cultural learning"),
    ])
    trait, significance = rep_trait

    question_text = (
        f"Compared to other mammalian orders, primates allocate significant energetic investment toward neural "
        f"development and parental nurturing.\n\n"
        f"Which option correctly links the primate trait '{trait}' with its evolutionary survival benefit?"
    )
    correct = f"{trait.capitalize()}: {significance}."
    distractors = [
        f"{trait.capitalize()}: Accelerates embryonic development so offspring hatch within 48 hours of fertilization.",
        f"{trait.capitalize()}: Minimizes parental energy expenditure by producing hundreds of independent precocial young.",
        f"{trait.capitalize()}: Protects the mother by transferring maternal antibodies across an external gelatinous capsule."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_primate_brain_and_reproductive_traits",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies evolutionary role of {trait}", "marks": 2}
        ],
        "hints": [
            "Primates are K-selected: fewer offspring with high parental investment and big brains.",
            "A large brain requires time to develop and allows complex social learning.",
            f"Review the options for {trait}."
        ],
        "misconception_tags": ["r_strategy_in_primates_myth", "primate_neural_allometry_error"]
    }


def archetype_04_shared_anatomical_traits_humans_and_african_apes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    shared_feature = rng.choice([
        ("absence of an external tail", "distinguishes the hominoid superfamily (apes and humans) from cercopithecoid monkeys"),
        ("freely rotating shoulder joints", "allows 360-degree circumduction of the arms, adapted from ancestral brachiating and arboreal suspensory locomotion"),
        ("dermatoglyphs (fingerprints)", "unique epidermic friction ridges providing tactile grip and fine vibrotactile sensing on hairless palms and soles"),
    ])
    feature, context = shared_feature

    question_text = (
        f"Comparative anatomy demonstrates close evolutionary homology between modern humans and African apes "
        f"(chimpanzees and gorillas).\n\n"
        f"Which statement correctly identifies the anatomical feature '{feature}' and explains why it is shared across hominoids?"
    )
    correct = f"{feature.capitalize()}: {context}."
    distractors = [
        f"{feature.capitalize()}: Developed independently through convergent evolution in response to arctic desert habitats.",
        f"{feature.capitalize()}: Functions exclusively to anchor flight membranes during gliding locomotion.",
        f"{feature.capitalize()}: Represents a vestigial organ derived from the lateral line system of bony fish."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_shared_anatomical_traits_humans_and_african_apes",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains shared hominoid trait: {feature}", "marks": 2}
        ],
        "hints": [
            "What features do humans, chimpanzees, and gorillas share that monkeys do not have?",
            "No tail and mobile shoulder joints are key ape/human shared characteristics.",
            f"Look for the explanation of {feature}."
        ],
        "misconception_tags": ["monkey_ape_confusion", "tail_in_apes_myth"]
    }


def archetype_05_genetic_homology_and_molecular_phylogeny(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    evidence_type = rng.choice([
        ("nuclear DNA sequence alignment", "~98.6% nucleotide sequence identity with chimpanzees, reflecting a recent common ancestor ~6–7 million years ago"),
        ("cytochrome c amino acid sequencing", "identical amino acid sequences in humans and chimpanzees across all 104 polypeptide residues"),
        ("chromosome banding and fusion", "human chromosome 2 formed by the end-to-end fusion of two ancestral ape chromosomes (demonstrated by telomeric sequences and an inactivated centromere)"),
    ])
    evidence, finding = evidence_type

    question_text = (
        f"Biochemical and molecular genetic analyses provide rigorous empirical evidence regarding primate phylogeny.\n\n"
        f"Which option accurately describes the molecular finding for '{evidence}' and its evolutionary interpretation?"
    )
    correct = f"{evidence.capitalize()}: Reveals {finding}."
    distractors = [
        f"{evidence.capitalize()}: Proves humans evolved directly from living chimpanzees within the last 10 000 years.",
        f"{evidence.capitalize()}: Shows 0% genetic similarity between humans and non-human primates.",
        f"{evidence.capitalize()}: Indicates humans are more closely related to birds than to mammals."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_genetic_homology_and_molecular_phylogeny",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies high molecular homology between humans and chimpanzees", "marks": 1},
            {"criterion": "Interprets common ancestry divergence timeframe correctly", "marks": 1}
        ],
        "hints": [
            "Humans and chimpanzees share approximately 98–99% of their DNA.",
            "This high homology indicates a recent common ancestor, not that one evolved from the other.",
            f"Review the finding for {evidence}."
        ],
        "misconception_tags": ["direct_descent_from_chimps_fallacy", "dna_percentage_misinterpretation"]
    }


def archetype_06_primate_locomotion_modes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    locomotion = rng.choice([
        ("Quadrupedal knuckle-walking", "Chimpanzees and gorillas", "weight supported on dorsal surfaces of middle phalanges of hands and flat soles of feet"),
        ("Brachiation (arm-swinging)", "Gibbons and siamangs", "suspensory locomotion below branches using elongated arms and hook-like hands"),
        ("Obligate bipedalism", "Modern humans (Homo sapiens)", "habitual upright locomotion on two hindlimbs, freeing the forelimbs for manipulation"),
    ])
    mode, taxa, bio_desc = locomotion

    question_text = (
        f"Locomotor diversity within the order Primates reflects skeletal adaptations to distinct environmental niches.\n\n"
        f"Which entry correctly pairs the locomotor mode '{mode}' with representative primates and biomechanical characteristics?"
    )
    correct = f"{mode} ({taxa}): {bio_desc}."
    distractors = [
        f"{mode} (Lemurs): Propulsion generated by a prehensile tail used like a fifth leg.",
        f"{mode} (Baboons): Lateral undulating locomotion propelled by rhythmic contractions of pelvic fins.",
        f"{mode} (Spider monkeys): Quadrupedal sprinting with rigid digitigrade hooves."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_primate_locomotion_modes",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies {mode} and its characteristic skeletal mechanics", "marks": 2}
        ],
        "hints": [
            "Apes knuckle-walk or brachiate; humans are obligate bipeds.",
            "Bipedalism means walking exclusively on two legs.",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["facultative_vs_obligate_bipedalism_confusion", "locomotor_classification_error"]
    }


def archetype_07_bipedalism_adaptive_advantages_savannah_hypothesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    advantage = rng.choice([
        ("Thermoregulation & heat dissipation", "Upright stance reduces surface area exposed to intense midday solar radiation while elevating the body into cooler, faster convective breezes"),
        ("Freeing of the hands", "Permits continuous carrying of infants, harvested food items, and defensive implements while traveling across open savannah terrain"),
        ("Predator vigilance & surveillance", "Elevated eye line allows early detection of stalking carnivores across tall grassland savannahs"),
        ("Energetic transport efficiency", "Bipedal striding biomechanics consume significantly less metabolic energy per kilometer than quadrupedal knuckle-walking over long distances"),
    ])
    adv_name, adv_mechanism = advantage

    question_text = (
        f"The transition from arboreal quadrupeds to habitual bipedal hominins was a pivotal evolutionary milestone.\n\n"
        f"Which option accurately explains the selective advantage of '{adv_name}' in an expanding savannah habitat?"
    )
    correct = f"{adv_name}: {adv_mechanism}."
    distractors = [
        f"{adv_name}: Enables hominins to hibernate underground during severe tropical droughts.",
        f"{adv_name}: Allows hominins to breathe underwater when crossing flooded rivers.",
        f"{adv_name}: Triples running speed beyond that of quadrupedal cheetahs and leopards."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_bipedalism_adaptive_advantages_savannah_hypothesis",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains adaptive selective advantage: {adv_name}", "marks": 2}
        ],
        "hints": [
            "Why is walking on two legs advantageous in an open grassland?",
            "Consider: carrying food/infants, seeing over grass, cooling down, saving energy.",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["speed_advantage_myth", "teleological_evolution_error"]
    }


def archetype_08_foramen_magnum_position_and_spinal_articulation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    condition = rng.choice([
        ("Modern human (bipedal)", "Anterior / central position at the base of the skull", "Balances skull vertically atop the cervical vertebral column with minimal muscular effort; nuchal crests are reduced"),
        ("African ape (quadrupedal)", "Posterior position toward the rear of the skull base", "Requires massive nuchal neck muscles and pronounced cranial crests to suspend the heavy head forward"),
    ])
    organism, position, biomechanics = condition

    question_text = (
        f"The foramen magnum is the large aperture in the occipital bone through which the spinal cord emerges.\n\n"
        f"Which statement correctly details the anatomical position and functional biomechanics of the foramen magnum in a '{organism}'?"
    )
    correct = f"In {organism}: {position}; {biomechanics}."
    distractors = [
        f"In {organism}: Located on the superior parietal bone; connects the brain directly to atmospheric oxygen.",
        f"In {organism}: Located within the frontal orbital cavity; anchors optic nerves to the nasal septum.",
        f"In {organism}: Absent completely; the spinal cord exits through lateral auditory canals."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_foramen_magnum_position_and_spinal_articulation",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies foramen magnum position in {organism}", "marks": 1},
            {"criterion": "Explains mechanical relationship to upright balance vs quadrupedal head suspension", "marks": 1}
        ],
        "hints": [
            "In humans, the head sits right on top of the spine: anterior foramen magnum.",
            "In apes, the head hangs forward: posterior foramen magnum requiring strong neck muscles.",
            f"Look for the {organism} description."
        ],
        "misconception_tags": ["foramen_magnum_inversion", "nuchal_crest_function_myth"]
    }


def archetype_09_vertebral_column_curvature_s_curve_vs_c_curve(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    comparison = rng.choice([
        ("Human S-shaped vertebral column", "Cervical lordosis, thoracic kyphosis, lumbar lordosis, and sacral kyphosis", "Acts as an elastic shock absorber during heel strike and brings the center of mass over the hips"),
        ("Ape C-shaped vertebral column", "Single continuous concave curve from neck to pelvis", "Suspends abdominal viscera like a suspension bridge while quadrupedal, transferring weight to forelimbs"),
    ])
    morphology, curves, role = comparison

    question_text = (
        f"Skeletal adaptations in the vertebral column distinguish bipedal hominins from quadrupedal hominids.\n\n"
        f"Which option accurately explains the anatomical curvature and biomechanical function of the '{morphology}'?"
    )
    correct = f"{morphology}: Possesses {curves}; {role}."
    distractors = [
        f"{morphology}: Consists of a rigid, unsegmented bone tube with zero flexibility to prevent spinal cord damage.",
        f"{morphology}: Curves horizontally in a zigzag transverse plane to power swimming propulsion.",
        f"{morphology}: Forms a completely straight vertical pillar without curves, transmitting impact shocks directly into the brain."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_vertebral_column_curvature_s_curve_vs_c_curve",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies spinal architecture for {morphology}", "marks": 1},
            {"criterion": "Explains shock absorption and weight distribution function", "marks": 1}
        ],
        "hints": [
            "Humans have an S-shaped spine with cervical and lumbar curves for shock absorption.",
            "Apes have a single C-shaped curve suited for four-legged knuckle walking.",
            f"Review the description for {morphology}."
        ],
        "misconception_tags": ["straight_spine_myth", "lumbar_lordosis_misinterpretation"]
    }


def archetype_10_pelvic_girdle_morphology_bowl_shaped_vs_elongated(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    pelvis_focus = rng.choice([
        ("Human pelvic girdle", "Short, broad, and bowl-shaped with laterally flared ilium blades", "Supports abdominal viscera against gravity and provides broad attachment for gluteal abductors that stabilize the pelvis during single-leg support"),
        ("Ape pelvic girdle", "Elongated, narrow, and vertically flat ilium blades", "Provides attachment for powerful hip extensors during quadrupedal knuckle-walking, with center of gravity positioned forward of the hips"),
    ])
    name, anatomy, mechanics = pelvis_focus

    question_text = (
        f"The architecture of the pelvic girdle underwent substantial remodeling during the evolution of bipedal locomotion.\n\n"
        f"Which description accurately characterizes the morphology and biomechanics of the '{name}'?"
    )
    correct = f"{name}: {anatomy}; {mechanics}."
    distractors = [
        f"{name}: Composed entirely of flexible hyaline cartilage with no ossified bone.",
        f"{name}: Fused into an inflexible cylindrical ring to prevent any pelvic motion during childbirth.",
        f"{name}: Extends anteriorly into an external bony keel for anchoring pectoral flight muscles."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_pelvic_girdle_morphology_bowl_shaped_vs_elongated",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies structural features of {name}", "marks": 1},
            {"criterion": "Explains biomechanical role in bipedal balance or quadrupedal gait", "marks": 1}
        ],
        "hints": [
            "Human pelvis = short, wide, bowl-shaped basin holding organs upright.",
            "Ape pelvis = long, narrow, flat blade.",
            f"Identify the true characteristics of {name}."
        ],
        "misconception_tags": ["pelvic_shape_inversion", "obstetric_dilemma_ignorance"]
    }


def archetype_11_femur_carrying_angle_and_valgus_knee(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    femur_type = rng.choice([
        ("Human valgus angle (carrying angle)", "Femur angles medially inward from hip to knee joint", "Positions feet directly beneath the body's midline center of gravity, minimizing lateral swaying and energy expenditure during bipedal striding"),
        ("Ape straight femoral alignment", "Femur extends vertically downward parallel to the sagittal plane", "Places feet widely apart beneath hips, necessitating pronounced side-to-side waddling to keep balance when walking bipedally"),
    ])
    angle_name, struct, biomech = femur_type

    question_text = (
        f"The orientation of the femoral shaft relative to the knee joint differs markedly between humans and African apes.\n\n"
        f"Which option correctly characterizes the '{angle_name}' and its consequence for locomotor efficiency?"
    )
    correct = f"{angle_name}: {struct}; {biomech}."
    distractors = [
        f"{angle_name}: Femur angles laterally outward by 45 degrees, forcing knees to bend backwards during locomotion.",
        f"{angle_name}: Femur is fused immovably to the tibia, eliminating knee flexion entirely.",
        f"{angle_name}: Femur is shorter than the patella, restricting locomotion to arboreal swinging."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_femur_carrying_angle_and_valgus_knee",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains anatomical structure of {angle_name}", "marks": 1},
            {"criterion": "Relates angle to midline center of mass and energy efficiency", "marks": 1}
        ],
        "hints": [
            "Humans have 'knock-knees' (valgus angle): thighs slant inward to put feet under the center of mass.",
            "Apes have straight, parallel femurs, causing them to waddle side-to-side.",
            f"Review {angle_name}."
        ],
        "misconception_tags": ["valgus_angle_pathology_confusion", "parallel_femur_efficiency_myth"]
    }


def archetype_12_foot_morphology_longitudinal_arches_and_hallux(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    foot_trait = rng.choice([
        ("Longitudinal and transverse foot arches", "Double-arched plantar structure acting as an elastic spring mechanism that absorbs ground impact forces and releases elastic energy at toe-off"),
        ("Non-opposable, forward-aligned hallux (big toe)", "Robust first metatarsal aligned parallel with lateral digits, acting as the rigid terminal lever for forward propulsive thrust"),
        ("Opposable hallux in African apes", "Divergent, grasping big toe with flexible first tarsometatarsal joint suited for grasping branches in arboreal habitats"),
    ])
    trait_name, trait_desc = foot_trait

    question_text = (
        f"Pedal anatomy exhibits profound structural modifications reflecting the evolutionary transition to bipedalism.\n\n"
        f"Which statement correctly describes the morphology and function of '{trait_name}'?"
    )
    correct = f"{trait_name}: {trait_desc}."
    distractors = [
        f"{trait_name}: Provides an adhesive suction pad for scaling sheer vertical rock faces without traction.",
        f"{trait_name}: Contains venomous calcaneal spurs used exclusively in intraspecific male courtship combat.",
        f"{trait_name}: Completely lacks metatarsals, functioning as an unjointed fleshy paddle."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_foot_morphology_longitudinal_arches_and_hallux",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies functional role of {trait_name}", "marks": 2}
        ],
        "hints": [
            "Human feet have arches (shock absorption) and an aligned big toe (propulsion).",
            "Ape feet have an opposable big toe for grasping tree branches.",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["flat_foot_in_humans_myth", "opposable_toe_in_bipeds_myth"]
    }


def archetype_13_limb_proportions_intermembral_index(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prop_type = rng.choice([
        ("Modern humans (intermembral index ~70)", "Arms are significantly shorter than legs", "Optimized for terrestrial striding bipedalism; elongated lower limbs lengthen stride length while lighter arms reduce rotational inertia"),
        ("African apes (intermembral index >100)", "Arms are significantly longer than legs", "Adapted for suspensory climbing, brachiation, and quadrupedal knuckle-walking with trunk held angled upward"),
    ])
    taxon, limb_ratio, function = prop_type

    question_text = (
        f"The intermembral index ((humerus + radius) / (femur + tibia) × 100) quantifies relative limb proportions.\n\n"
        f"Which statement accurately links limb proportions in '{taxon}' with their locomotor adaptation?"
    )
    correct = f"In {taxon}: {limb_ratio}; {function}."
    distractors = [
        f"In {taxon}: Forelimbs and hindlimbs are completely identical in millimeter length across all life stages.",
        f"In {taxon}: Forelimbs are reduced to microscopic internal splints with no external bones.",
        f"In {taxon}: Hindlimbs are three times longer than the torso, adapted exclusively for ricochetal saltation (hopping)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_limb_proportions_intermembral_index",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies limb proportions in {taxon}", "marks": 1},
            {"criterion": "Explains correlation with striding bipedalism vs arboreal/knuckle-walking", "marks": 1}
        ],
        "hints": [
            "Humans have longer legs and shorter arms (index ~70).",
            "Apes have longer arms and shorter legs (index > 100) for swinging and knuckle-walking.",
            f"Review the limb ratio in {taxon}."
        ],
        "misconception_tags": ["intermembral_index_inversion", "limb_proportion_reversal"]
    }


def archetype_14_centre_of_gravity_alignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    alignment = rng.choice([
        ("Modern human bipedal equilibrium", "Center of gravity lies along a vertical line passing through the skull base, lumbar curve, hip joints, and base of support between the feet", "Requires minimal muscular metabolic effort to maintain upright posture during quiet standing"),
        ("African ape quadrupedal balance", "Center of gravity lies anterior to the hips and knees, positioned beneath the abdominal cavity", "Trunk must be supported by the forelimbs; bipedal standing requires constant strenuous knee and hip flexion"),
    ])
    condition, path, bio_effect = alignment

    question_text = (
        f"Postural stability depends on the spatial relationship between an organism's center of gravity and its support base.\n\n"
        f"Which option correctly characterizes the biomechanics of '{condition}'?"
    )
    correct = f"{condition}: {path}; {bio_effect}."
    distractors = [
        f"{condition}: Center of gravity is located outside the body 2 meters above the head.",
        f"{condition}: Center of gravity shifts exclusively into the tail tip to generate counterweight.",
        f"{condition}: Center of gravity oscillates randomly between organs, preventing stable standing."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_centre_of_gravity_alignment",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies line of gravity in {condition}", "marks": 1},
            {"criterion": "Relates alignment to muscular energy expenditure", "marks": 1}
        ],
        "hints": [
            "In humans, the center of gravity falls straight through the body between the feet.",
            "In apes, gravity falls in front of the hips, so they must use front legs to stay up.",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["gravity_center_static_myth", "muscular_energy_in_upright_posture"]
    }


def archetype_15_skull_comparative_overview_ape_vs_human(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    suite = rng.choice([
        ("Modern human cranial suite", "High domed vault, orthognathic vertical face, small canines without diastema, anterior foramen magnum, and prominent chin"),
        ("African ape cranial suite", "Low sloping vault with brow ridge, marked facial prognathism, large interlocking canines with diastema, posterior foramen magnum, and no chin"),
    ])
    suite_name, traits = suite

    question_text = (
        f"Physical anthropologists examine cranial morphology to distinguish fossil hominins from ancestral apes.\n\n"
        f"Which option provides the complete diagnostic suite of traits for the '{suite_name}'?"
    )
    correct = f"{suite_name}: {traits}."
    distractors = [
        f"{suite_name}: Massive sagittal crest, enormous horns, four sets of incisors, and external gills.",
        f"{suite_name}: Flexible cartilaginous beak, absence of braincase, and compound insect-like eye orbits.",
        f"{suite_name}: Two foramen magnums, rectangular chin, and backward-facing eye orbits."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_skull_comparative_overview_ape_vs_human",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies diagnostic cranial traits of {suite_name}", "marks": 2}
        ],
        "hints": [
            "Human skull = round braincase, flat face, chin, central hole beneath.",
            "Ape skull = brow ridge, snout, big canines, gap, rear hole.",
            f"Review the full set of traits for {suite_name}."
        ],
        "misconception_tags": ["chin_presence_in_apes_myth", "cranial_suite_confusion"]
    }


def archetype_16_facial_prognathism_and_orthognathism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    profile = rng.choice([
        ("Facial prognathism (apes & early hominins)", "Pronounced forward projection of the maxilla and mandible beyond the forehead plane", "Accommodates large masticatory dentition and powerful chewing muscles"),
        ("Facial orthognathism (modern humans)", "Flatter, vertical facial profile positioned almost entirely beneath the anterior cranial vault", "Correlated with reduction in dentition size and expansion of the frontal cerebral lobes"),
    ])
    name, definition, significance = profile

    question_text = (
        f"Facial profiling provides insight into the dietary and encephalic evolutionary changes in hominins.\n\n"
        f"Which option correctly defines '{name}' and explains its evolutionary significance?"
    )
    correct = f"{name}: {definition}; {significance}."
    distractors = [
        f"{name}: Complete absence of nasal cavities resulting in cutaneous respiration.",
        f"{name}: Inversion of upper and lower jaw bones during adolescent metamorphosis.",
        f"{name}: Forward projection of the occipital bone over the cervical spine."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_facial_prognathism_and_orthognathism",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Defines {name}", "marks": 1},
            {"criterion": "Relates facial profile to dentition reduction or braincase expansion", "marks": 1}
        ],
        "hints": [
            "Prognathic = protruding snout (ape-like).",
            "Orthognathic = flat, vertical face under the forehead (human-like).",
            f"Match definition and significance for {name}."
        ],
        "misconception_tags": ["prognathism_orthognathism_inversion", "orthognathism_dietary_myth"]
    }


def archetype_17_cranial_capacity_evolutionary_trend(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    species_order = rng.choice([
        ("Chronological encephalisation trajectory", "Chimpanzee (~400 cm³) → Australopithecus (~450–500 cm³) → Homo habilis (~650 cm³) → Homo erectus (~1000 cm³) → Homo sapiens (~1350–1450 cm³)"),
        ("Early genus Homo transition", "Homo habilis exhibited a ~50% brain expansion over Australopithecus, coinciding with the earliest systematic stone tool manufacture"),
        ("Mid-Pleistocene brain expansion", "Homo erectus achieved a cranial capacity of 900–1100 cm³, associated with controlled fire use and complex cooperative foraging"),
    ])
    topic, pattern = species_order

    question_text = (
        f"Comparative endocranial measurements document progressive encephalisation across hominin taxa.\n\n"
        f"Which statement correctly details the '{topic}'?"
    )
    correct = f"{topic}: {pattern}."
    distractors = [
        f"{topic}: Cranial capacity contracted steadily from 2000 cm³ in ancestral hominoids to 300 cm³ in modern populations.",
        f"{topic}: All hominin lineages maintained an unchanging endocranial volume of 800 cm³ across the entire fossil record.",
        f"{topic}: Australopithecus possessed a larger brain than Homo sapiens, but suffered cerebral shrinkage due to metabolic stress."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_cranial_capacity_evolutionary_trend",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": "Traces progressive increase in endocranial volume through hominin taxa", "marks": 2}
        ],
        "hints": [
            "Brain sizes: Chimps/Australopiths (~400–500 cm³) -> H. habilis (~650 cm³) -> H. erectus (~1000 cm³) -> Modern humans (~1400 cm³).",
            "There is a continuous upward trend in cranial capacity.",
            f"Review the trajectory: {topic}."
        ],
        "misconception_tags": ["brain_size_decrease_fallacy", "neanderthal_vs_sapiens_capacity_error"]
    }


def archetype_18_dental_arcade_shape_parabolic_vs_rectangular(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    arcade = rng.choice([
        ("Modern human dental arcade", "Rounded parabolic / curved U-shape", "Tooth rows diverge smoothly outward posteriorly with no gaps or corners"),
        ("African ape dental arcade", "Rectangular / parallel U-shape", "Straight parallel cheek tooth rows (premolars and molars) with squared anterior canine margins"),
    ])
    name, shape, detail = arcade

    question_text = (
        f"The arrangement of teeth along the maxilla and mandible forms the dental arcade.\n\n"
        f"Which statement accurately contrasts the geometric shape and tooth alignment of the '{name}'?"
    )
    correct = f"{name}: Possesses a {shape}; {detail}."
    distractors = [
        f"{name}: Forms a continuous triangular point with teeth aligned in a single straight line.",
        f"{name}: Arranged in two separate concentric circular rings like a shark.",
        f"{name}: Forms an irregular zig-zag pattern with canines situated behind molars."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_dental_arcade_shape_parabolic_vs_rectangular",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies arcade shape of {name}", "marks": 1},
            {"criterion": "Describes parabolic curvature vs parallel tooth rows", "marks": 1}
        ],
        "hints": [
            "Humans have a gently curved parabolic dental arch.",
            "Apes have parallel, boxy rectangular cheek teeth rows.",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["dental_arcade_inversion", "parabolic_vs_rectangular_confusion"]
    }


def archetype_19_dentition_canines_and_diastema(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    canine_comp = rng.choice([
        ("Modern human dentition", "Small, spatulate canines of equal height to incisors; absence of diastema (space)", "Teeth form an uninterrupted continuous row allowing lateral grinding mastication"),
        ("African ape dentition", "Large, pointed, interlocking canines; presence of a diastema gap in the opposing jaw", "Accommodates projecting canine crowns when the jaw closes; functions in male threat displays and defense"),
    ])
    label, anatomy, role = canine_comp

    question_text = (
        f"Canine morphology and dental spacing exhibit distinct specializations across hominids.\n\n"
        f"Which statement accurately details the anatomy and functional consequence of '{label}'?"
    )
    correct = f"{label}: Features {anatomy}; {role}."
    distractors = [
        f"{label}: Features venom-injecting grooved fangs that fold back into the palate when closed.",
        f"{label}: Completely lacks any canines, incisors, or premolars across all life stages.",
        f"{label}: Possesses canines that continuously erupt like rodent incisors."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_dentition_canines_and_diastema",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Describes canine size and presence/absence of diastema in {label}", "marks": 2}
        ],
        "hints": [
            "Diastema is the gap in the upper jaw that receives the large lower canine in apes.",
            "Humans have NO diastema and small, level canines.",
            f"Review the dental features for {label}."
        ],
        "misconception_tags": ["diastema_in_humans_myth", "canine_dimorphism_confusion"]
    }


def archetype_20_palate_depth_and_masticatory_musculature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    palate_focus = rng.choice([
        ("Deep arched palate in modern humans", "High domed roof of the oral cavity", "Provides volumetric resonance space for complex tongue articulation during phonetic speech"),
        ("Flat shallow palate in African apes", "Relatively flat, low roof of the mouth", "Reflects broad rectangular tooth rows and large tongue mass geared toward processing fibrous plant material"),
    ])
    feature, desc, biomech = palate_focus

    question_text = (
        f"The architecture of the hard palate changed in concert with dentition and communication capabilities.\n\n"
        f"Which option correctly links '{feature}' with its anatomical structure and functional implication?"
    )
    correct = f"{feature}: Characterized by {desc}; {biomech}."
    distractors = [
        f"{feature}: Lacks any bony support, consisting purely of membranous muscle.",
        f"{feature}: Contains secondary choanae that open directly into the external atmosphere.",
        f"{feature}: Functions exclusively to grind unchewed seeds using calcified mucosal hooks."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_palate_depth_and_masticatory_musculature",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies palate structure for {feature}", "marks": 1},
            {"criterion": "Relates palate depth to speech articulation or mastication", "marks": 1}
        ],
        "hints": [
            "Humans have a deep, high arched palate, which gives space for the tongue to move during speech.",
            "Apes have a flat, shallow palate.",
            f"Review {feature}."
        ],
        "misconception_tags": ["palate_shape_inversion", "speech_anatomy_misconception"]
    }


def archetype_21_brow_ridge_and_cranial_vault(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    vault_feature = rng.choice([
        ("Supraorbital torus (brow ridge)", "Massive continuous bony bar above the eye orbits in African apes and early archaic hominins that dissipates heavy chewing mechanical stress"),
        ("Cranial vault dome in Homo sapiens", "High, steeply rising vertical forehead without prominent brow ridges, reflecting dramatic expansion of frontal cognitive brain lobes"),
        ("Post-orbital constriction", "Severe narrowing of the skull behind the eye sockets in apes and australopiths to allow passage of massive temporalis chewing muscles"),
    ])
    name, functional_desc = vault_feature

    question_text = (
        f"Variations in the upper cranial vault and orbital region illustrate key evolutionary modifications.\n\n"
        f"Which option accurately explains the anatomical nature and evolutionary significance of the '{name}'?"
    )
    correct = f"{name}: {functional_desc}."
    distractors = [
        f"{name}: Functions as an acoustic antenna for receiving high-frequency echolocation clicks.",
        f"{name}: Consists of pneumatic air sacs used to regulate body buoyancy in water.",
        f"{name}: Secretes digestive enzymes through cranial pores to break down food before swallowing."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_brow_ridge_and_cranial_vault",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains anatomical structure and role of {name}", "marks": 2}
        ],
        "hints": [
            "Apes have heavy brow ridges (chewing stress) and pinched post-orbital constrictions.",
            "Humans have smooth brow ridges and a round, vertical forehead (expanded frontal brain).",
            f"Review the description of {name}."
        ],
        "misconception_tags": ["brow_ridge_vision_myth", "post_orbital_constriction_confusion"]
    }


def archetype_22_sagittal_crest_and_chewing_forces(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    crest_info = rng.choice([
        ("Sagittal crest presence (robust hominins & apes)", "Prominent longitudinal bony ridge running along the midline crest of the cranium", "Serves as an expansive anchor for immense temporalis muscles required for grinding tough, fibrous vegetation (e.g. Paranthropus robustus and male gorillas)"),
        ("Sagittal crest absence (gracile hominins & Homo)", "Smooth, rounded midline cranial vault lacking any bony crest", "Corresponds to reduced chewing musculature, smaller jaws, and transition to higher-quality, cooked, or processed diets"),
    ])
    state, struct, significance = crest_info

    question_text = (
        f"The presence or absence of a sagittal crest provides direct skeletal evidence of an organism's masticatory biomechanics.\n\n"
        f"Which statement correctly details the anatomical morphology and dietary implication of '{state}'?"
    )
    correct = f"{state}: {struct}; {significance}."
    distractors = [
        f"{state}: Directs solar heat away from the skull through internal micro-radiators.",
        f"{state}: Functions as an attachment site for large external ears that flap to fly.",
        f"{state}: Anchors pectoral muscles directly to the top of the skull for swimming."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_sagittal_crest_and_chewing_forces",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies presence/absence of sagittal crest in {state}", "marks": 1},
            {"criterion": "Relates crest to temporalis muscle attachment and diet", "marks": 1}
        ],
        "hints": [
            "A sagittal crest is a mohawk-like bone ridge on top of the skull.",
            "It anchors massive chewing muscles in animals eating coarse plants (like Paranthropus or gorillas).",
            "Compare cranial capacity, foramen magnum position, prognathism, and bipedal pelvic/foot traits to eliminate invalid hominid comparisons."
        ],
        "misconception_tags": ["sagittal_crest_brain_size_myth", "gracile_crest_error"]
    }


def archetype_23_mandible_size_and_chin_development(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    mandible_feature = rng.choice([
        ("Prominent chin (mental protuberance)", "Modern Homo sapiens", "Unique forward-projecting triangular bony prominence on the anterior inferior margin of the mandible, absent in all other hominins and apes"),
        ("Receding jaw without chin", "Archaic hominins and African apes", "Mandibular symphysis slopes backward with no projecting mental triangle; robust jaw bone with thick cortical bone"),
    ])
    feature_name, taxon, description = mandible_feature

    question_text = (
        f"Mandibular morphology, particularly the presence of a chin, is a defining anatomical marker in hominin taxonomy.\n\n"
        f"Which option accurately identifies the occurrence of '{feature_name}' and its diagnostic significance?"
    )
    correct = f"{feature_name} is found exclusively in {taxon}: {description}."
    distractors = [
        f"{feature_name} is found exclusively in {taxon}: It houses venom glands for paralyzing prey.",
        f"{feature_name} is found exclusively in {taxon}: It articulates directly with the clavicle to prevent neck rotation.",
        f"{feature_name} is found exclusively in {taxon}: It contains secondary auditory ossicles for detecting seismic ground vibrations."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_mandible_size_and_chin_development",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies {feature_name} in {taxon}", "marks": 1},
            {"criterion": "Notes mental protuberance as unique autapomorphy of modern humans", "marks": 1}
        ],
        "hints": [
            "Humans are the ONLY living or fossil hominids with a real, pointed chin (mental protuberance).",
            "Apes and earlier hominins (including Neanderthals) had receding jaws with NO chin.",
            f"Review {feature_name}."
        ],
        "misconception_tags": ["chin_in_neanderthals_myth", "mandibular_chin_confusion"]
    }


def archetype_24_cranial_index_and_post_orbital_constriction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cr_metric = rng.choice([
        ("Severe post-orbital constriction", "Apes and Australopithecus", "Narrow pinching behind eye orbits, reflecting small frontal lobes and large temporal fossae for temporalis muscle mass"),
        ("Absence of post-orbital constriction", "Modern Homo sapiens", "Broad cranial vault behind orbits with no waist-like pinching, accommodating ballooned frontal and temporal lobes"),
    ])
    metric_name, group, anatomy = cr_metric

    question_text = (
        f"Post-orbital constriction reflects the proportional balance between braincase volume and chewing musculature.\n\n"
        f"Which statement correctly details the anatomical presentation of '{metric_name}' in '{group}'?"
    )
    correct = f"{metric_name} in {group}: Characterized by {anatomy}."
    distractors = [
        f"{metric_name} in {group}: Results from premature fusion of all thoracic rib cartilages.",
        f"{metric_name} in {group}: Indicates an open cranial fontanelle that never ossifies throughout life.",
        f"{metric_name} in {group}: Completely severs the optic tracts from the occipital lobe."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_cranial_index_and_post_orbital_constriction",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies {metric_name} in {group}", "marks": 1},
            {"criterion": "Relates post-orbital narrowing to frontal lobe expansion vs temporalis muscle mass", "marks": 1}
        ],
        "hints": [
            "When viewed from above, ape skulls are severely pinched behind the brow (post-orbital constriction).",
            "Human skulls are wide and full behind the eyes because of our large frontal lobes.",
            f"Identify the description for {metric_name} in {group}."
        ],
        "misconception_tags": ["post_orbital_pinching_in_humans_myth", "cranial_metrics_error"]
    }


def archetype_25_brain_reorganisation_brocas_and_wernickes_areas(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    speech_area = rng.choice([
        ("Broca's area (inferior frontal gyrus)", "speech motor production and grammatical syntax", "first distinct endocranial petalia impressions observed in fossil crania of Homo habilis"),
        ("Wernicke's area (posterior superior temporal gyrus)", "auditory speech comprehension and linguistic semantic processing", "neural substrate for decoding symbolic verbal communication"),
    ])
    area_name, function, fossil_context = speech_area

    question_text = (
        f"Beyond simple increase in endocranial volume, hominin brain evolution involved significant cortical reorganisation.\n\n"
        f"Which option accurately identifies the location, neurological function, and evolutionary milestone of '{area_name}'?"
    )
    correct = f"{area_name}: Specializes in {function}; represents {fossil_context}."
    distractors = [
        f"{area_name}: Controls involuntary shivering and heart rate via the spinal cord.",
        f"{area_name}: Secretes insulin and glucagon into the cerebrospinal fluid.",
        f"{area_name}: Detects magnetic north to guide annual bird migrations."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_brain_reorganisation_brocas_and_wernickes_areas",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies function of {area_name}", "marks": 1},
            {"criterion": "Relates cortical reorganisation to linguistic capacity and fossil endocasts", "marks": 1}
        ],
        "hints": [
            "Broca's area = making speech (motor).",
            "Wernicke's area = understanding speech (comprehension).",
            f"Review the function and context of {area_name}."
        ],
        "misconception_tags": ["broca_wernicke_swap", "language_areas_in_chimps_myth"]
    }
