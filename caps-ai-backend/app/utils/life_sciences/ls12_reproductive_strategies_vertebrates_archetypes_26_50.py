"""
Grade 12 Life Sciences: Reproductive Strategies in Vertebrates Archetypes 26 to 50
Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Reproductive strategies in vertebrates.md

Covers:
- The Amniotic Egg anatomy, extra-embryonic membranes & physiology (26–33)
- Altricial vs Precocial developmental patterns & ecological trade-offs (34–41)
- Parental care investments, energy allocation & life history investigations (42–50)
"""

import random
from typing import Dict, Any
from app.utils.life_sciences.ls12_reproductive_strategies_vertebrates_common import (
    build_amniotic_egg_cross_section_svg,
    build_reproduction_modes_comparison_svg,
    build_altricial_vs_precocial_comparison_svg,
    build_parental_care_vs_fecundity_graph_svg,
    build_fertilisation_environment_comparison_svg,
)


def archetype_26_amniotic_egg_evolutionary_breakthrough(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"In vertebrate evolutionary history, the appearance of the amniotic egg in ancestral reptiles during the "
        f"Carboniferous period is hailed as a monumental macroevolutionary breakthrough.\n\n"
        f"Why did the evolution of the amniotic egg enable vertebrates to colonize arid, terrestrial inland habitats "
        f"that amphibians could never permanently conquer?"
    )
    correct = "It enclosed the developing embryo in its own self-contained, fluid-filled aquatic micro-environment protected by a desiccative-resistant shell, severing the ancestral dependency on external water bodies for reproduction."
    distractors = [
        "It allowed the adult parents to breathe underwater using external gills like tadpoles.",
        "It enabled the egg to photosynthesize glucose using atmospheric carbon dioxide.",
        "It converted vertebrate skeletons from bone into lightweight chitin like arthropods."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "26_amniotic_egg_evolutionary_breakthrough",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies self-contained aquatic micro-environment (amnion)", "marks": 1},
            {"criterion": "Explains severance of dependency on open water bodies for breeding", "marks": 1}
        ],
        "hints": [
            "Why must amphibians always return to ponds or rivers to lay eggs?",
            "How does an amniotic egg simulate a pond inside its own shell?",
            "The amniotic egg brings the pond inside the egg, allowing reproduction on dry land."
        ],
        "misconception_tags": ["amphibian_amniote_confusion", "underwater_egg_myth"]
    }


def archetype_27_amnion_and_amniotic_fluid_biomechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    shock_source = rng.choice(["accidental physical impacts and maternal movement", "sudden ambient temperature drops and vibrations"])
    
    question_text = (
        f"Within the vertebrate amniotic egg, the AMNION secretes and encloses amniotic fluid, directly surrounding the embryo.\n\n"
        f"What dual biomechanical and physiological functions does the amniotic fluid perform during incubation when exposed to {shock_source}?"
    )
    correct = "It acts as a hydraulic shock absorber cushioning the embryo against mechanical injury, while providing a buoyant aqueous medium that prevents tissue dehydration and adhesion."
    distractors = [
        "It digests the shell from the inside to generate calcium carbonate for heart contractions.",
        "It acts as a high-voltage electrical conductor powering the embryo's nerve impulses.",
        "It freezes into solid ice to trap the embryo in cryogenic hibernation until birth."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "27_amnion_and_amniotic_fluid_biomechanics",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies hydraulic shock absorption / cushioning", "marks": 1},
            {"criterion": "Identifies prevention of dehydration and adhesion", "marks": 1}
        ],
        "hints": [
            "Liquids cannot be easily compressed, making them excellent shock absorbers.",
            "The fluid also keeps the delicate embryonic tissues moist and buoyant.",
            "Amniotic fluid cushions against impacts and prevents tissue adhesion and drying out."
        ],
        "misconception_tags": ["amniotic_fluid_digestion_myth", "embryo_crush_vulnerability_misconception"]
    }


def archetype_28_chorion_gaseous_exchange_architecture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"The CHORION is the outermost extra-embryonic membrane located directly beneath the shell in reptilian and avian eggs.\n\n"
        f"What is the primary physiological responsibility of the chorion during embryonic development?"
    )
    correct = "It lines the inner shell surface to mediate gaseous exchange, allowing atmospheric oxygen to diffuse into the egg while carbon dioxide diffuses outward."
    distractors = [
        "It acts as a digestive stomach that breaks down the yolk granules into bile salts.",
        "It is an endocrine gland that secretes human growth hormone into ambient air.",
        "It generates muscular contractions that physically crack the eggshell open at dawn."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "28_chorion_gaseous_exchange_architecture",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies role in respiratory gaseous exchange", "marks": 1},
            {"criterion": "Explains diffusion of O2 inward and CO2 outward across shell pores", "marks": 1}
        ],
        "hints": [
            "Which membrane is in closest contact with the porous outer shell?",
            "The developing embryo needs oxygen to burn yolk nutrients for energy.",
            "The chorion mediates O2 uptake and CO2 release."
        ],
        "misconception_tags": ["chorion_digestive_error", "chorion_muscular_myth"]
    }


def archetype_29_allantois_nitrogenous_waste_and_respiration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    waste_form = rng.choice(["insoluble, non-toxic uric acid crystals", "precipitated uric acid paste"])
    
    question_text = (
        f"Embryonic cellular respiration and protein catabolism generate metabolic wastes, including nitrogenous by-products. "
        f"In the amniotic egg, the ALLANTOIS serves as a specialized extra-embryonic sac.\n\n"
        f"Why is storing nitrogenous waste inside the allantois as {waste_form} critically adaptive for an embryo enclosed in a sealed egg?"
    )
    correct = "Because soluble ammonia or urea would dissolve in the egg fluids and poison the embryo; insoluble uric acid precipitates out safely without exerting toxic or osmotic stress."
    distractors = [
        "Uric acid reacts with albumen to generate electricity that keeps the embryo warm without parental brooding.",
        "The allantois ejects the waste through rocket nozzles on the outside of the shell into the nest.",
        "Nitrogenous waste is converted directly into gold atoms that strengthen the chick's beak."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "29_allantois_nitrogenous_waste_and_respiration",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies storage of insoluble non-toxic uric acid", "marks": 1},
            {"criterion": "Explains prevention of nitrogen toxicity in a closed system", "marks": 1}
        ],
        "hints": [
            "An egg is a closed container: waste cannot simply be flushed out with water.",
            "If toxic urea or ammonia accumulated in solution, what would happen to embryonic cells?",
            "Insoluble uric acid prevents toxic buildup in the closed amniotic egg."
        ],
        "misconception_tags": ["urea_in_egg_error", "waste_ejection_myth"]
    }


def archetype_30_yolk_sac_nutrient_transport_kinetics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"The YOLK SAC in an amniotic egg is heavily enveloped by a dense network of vitelline blood vessels connected directly "
        f"to the embryonic circulatory system.\n\n"
        f"What happens to the yolk sac as embryonic development progresses towards hatching?"
    )
    correct = "The yolk sac progressively decreases in size and mass as stored lipids and proteins are digested and absorbed into the growing embryo's blood, eventually being drawn into the abdominal cavity prior to hatching."
    distractors = [
        "The yolk sac expands tenfold until it completely replaces the shell as the outer boundary of the egg.",
        "The yolk sac turns into the adult lungs and trachea as soon as the chick takes its first breath.",
        "The yolk sac remains completely untouched because the chick feeds entirely on ambient air."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "30_yolk_sac_nutrient_transport_kinetics",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies shrinkage as nutrients are absorbed by vitelline circulation", "marks": 1},
            {"criterion": "Recognizes incorporation into body cavity before hatching", "marks": 1}
        ],
        "hints": [
            "As the embryo grows larger, where do the building blocks and energy come from?",
            "The yolk is consumed over time, so its volume shrinks.",
            "The yolk sac diminishes in size as its stored nutrients are metabolized."
        ],
        "misconception_tags": ["constant_yolk_size_myth", "yolk_lung_conversion_fallacy"]
    }


def archetype_31_albumen_water_reservoir_and_protein_buffer(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Surrounding the extra-embryonic membranes within the egg is the ALBUMEN (commonly known as the egg white).\n\n"
        f"Beyond providing physical cushioning, what is the vital physiological contribution of the albumen to the terrestrial embryo?"
    )
    correct = "It acts as a primary aqueous reservoir supplying essential water to prevent embryonic desiccation, while providing supplementary proteins and antibacterial lysozymes."
    distractors = [
        "It acts as a thermal insulator that freezes into permafrost to prevent egg overheating.",
        "It provides carbon dioxide so that the embryo can photosynthesize its own feathers.",
        "It is a poisonous glue designed to trap and digest any adult bird that attempts to sit on the nest."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "31_albumen_water_reservoir_and_protein_buffer",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies water reservoir preventing dehydration", "marks": 1},
            {"criterion": "Identifies protein buffer / antimicrobial defense", "marks": 1}
        ],
        "hints": [
            "Egg white is nearly 90% water.",
            "Why does a developing chick on dry land need a massive reservoir of water?",
            "Albumen supplies water to sustain metabolism and prevent drying out."
        ],
        "misconception_tags": ["albumen_waste_myth", "poisonous_egg_white_fallacy"]
    }


def archetype_32_porous_shell_calcium_and_gas_permeability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    shell_type = rng.choice(["calcareous shell of birds", "leathery mineralized shell of squamate reptiles"])
    
    question_text = (
        f"The {shell_type} possesses thousands of microscopic pores traversing its thickness.\n\n"
        f"Why must the shell pores be microscopic in diameter rather than large perforations?"
    )
    correct = "Microscopic pore dimensions permit the passage of respiratory gas molecules (O2 and CO2) while minimizing excessive evaporative water vapour loss that would cause fatal desiccation."
    distractors = [
        "Microscopic pores prevent adult birds from seeing inside the egg and becoming jealous of the embryo.",
        "Pores are microscopic so that cosmic rays can enter to mutate the embryo into an adult reptile.",
        "Large holes would cause the embryo to fall out of the shell whenever the wind blows."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "32_porous_shell_calcium_and_gas_permeability",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies diffusion of respiratory gas molecules", "marks": 1},
            {"criterion": "Identifies limitation of evaporative water loss", "marks": 1}
        ],
        "hints": [
            "If holes were large, water would rapidly evaporate and the egg would dry out in hours.",
            "Yet gases (O2 and CO2) are small molecules that can diffuse through microscopic pores.",
            "Microscopic pores balance gas diffusion against water vapor retention."
        ],
        "misconception_tags": ["waterproof_gasproof_myth", "large_pore_fallacy"]
    }


def archetype_33_amniotic_membranes_fate_in_human_gestation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"In human embryology, extra-embryonic membranes homologous to those in the reptilian amniotic egg are formed during gestation.\n\n"
        f"What is the developmental fate and function of the CHORION and AMNION in human reproduction?"
    )
    correct = "The chorion develops chorionic villi that interlock with maternal uterine tissue to form the placenta, while the amnion forms the fluid-filled amniotic sac that encloses and cushions the fetus."
    distractors = [
        "The chorion turns into the baby's skull bones, while the amnion dissolves and turns into fetal bile.",
        "The chorion forms a hard limestone egg shell around the pregnant mother's abdomen.",
        "Both membranes fuse to form the fetal stomach and intestines during the third trimester."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "33_amniotic_membranes_fate_in_human_gestation",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies chorion forms fetal portion of placenta", "marks": 1},
            {"criterion": "Identifies amnion forms amniotic sac enclosing fetus", "marks": 1}
        ],
        "hints": [
            "Recall human pregnancy: 'the waters breaking' refers to the rupture of which membrane?",
            "What organ connects the fetus to the uterine wall?",
            "Chorion forms the placenta; amnion forms the amniotic sac."
        ],
        "misconception_tags": ["human_shell_myth", "membrane_organ_confusion"]
    }


def archetype_34_altricial_development_neonatal_morphology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    altricial_example = rng.choice(["newborn doves (Streptopelia)", "barn owl nestlings (Tyto alba)", "rat pups ('pinkies')"])
    
    question_text = (
        f"Vertebrates displaying ALTRICIAL development, such as {altricial_example}, produce offspring that are markedly underdeveloped at birth or hatching.\n\n"
        f"Which combination of anatomical traits is characteristic of a typical altricial neonate?"
    )
    correct = "Eyes closed (blind), body naked or sparsely feathered (unable to thermoregulate), and weak limbs (incapable of independent locomotion)."
    distractors = [
        "Eyes wide open, dense insulating down feathers or fur, and capable of running immediately.",
        "Possessing fully developed flight wings and capable of catching live insects within 10 minutes.",
        "Possessing adult teeth, fully formed horns, and capable of independent territorial defence."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "34_altricial_development_neonatal_morphology",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies eyes closed / blind", "marks": 1},
            {"criterion": "Identifies naked skin and immobility", "marks": 1}
        ],
        "hints": [
            "Think of a baby pigeon or baby mouse right out of the egg/womb.",
            "Can they walk or see? Do they have a warm coat?",
            "Altricial young are naked, blind, and helpless."
        ],
        "misconception_tags": ["altricial_precocial_reversal_error", "instant_independence_fallacy"]
    }


def archetype_35_precocial_development_neonatal_morphology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    precocial_example = rng.choice(["domestic chickens (Gallus gallus)", "mallard ducklings (Anas platyrhynchos)", "springbok lambs (Antidorcas marsupialis)"])
    
    question_text = (
        f"In contrast to altricial species, vertebrates exhibiting PRECOCIAL development, such as {precocial_example}, "
        f"produce neonates that are remarkably advanced at birth or hatching.\n\n"
        f"Which physical features characterize a newly hatched or newborn precocial vertebrate?"
    )
    correct = "Eyes open and alert, body covered in dense down feathers or fur, and strong limbs enabling locomotion and foraging within hours of birth."
    distractors = [
        "Eyes sealed shut with skin, pink naked skin with zero fur, and paralyzed limbs.",
        "Possessing external gills and swimming like a tadpole for the first 3 months.",
        "Completely lacking a digestive system and relying on photosynthesis through their ears."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "35_precocial_development_neonatal_morphology",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies eyes open and alert", "marks": 1},
            {"criterion": "Identifies down feathers/fur and early mobility", "marks": 1}
        ],
        "hints": [
            "Think of a baby chick or duckling right after hatching.",
            "It runs around pecking at food almost immediately.",
            "Precocial hatchlings have open eyes, downy insulation, and active mobility."
        ],
        "misconception_tags": ["blind_chick_myth", "precocial_helplessness_error"]
    }


def archetype_36_egg_yolk_quantity_correlation_with_development(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Biologists compare the energetic and nutritional composition of eggs laid by two avian species of similar adult body mass: "
        f"Species A (an altricial songbird) and Species B (a precocial duck).\n\n"
        f"What significant difference in egg yolk content and incubation duration is observed between these two reproductive strategies?"
    )
    correct = "Species B (precocial) produces eggs with a significantly higher proportion of yolk (~35–45%) supporting a longer incubation, whereas Species A (altricial) lays eggs with smaller yolk stores (~15–25%) that hatch sooner."
    distractors = [
        "Species A (altricial) eggs contain 99% yolk while Species B (precocial) eggs contain zero yolk.",
        "Both species lay eggs with identical yolk percentages and hatch on exactly the same day.",
        "Precocial eggs lack yolk entirely because duck embryos drink river water through the shell."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "36_egg_yolk_quantity_correlation_with_development",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies precocial eggs have higher yolk proportion", "marks": 1},
            {"criterion": "Links yolk volume to longer incubation and advanced organogenesis", "marks": 1}
        ],
        "hints": [
            "To hatch fully feathered with functional muscles and eyes, the embryo needs more pre-natal fuel.",
            "More fuel means a larger yolk and longer time developing inside the egg.",
            "Precocial eggs have more yolk and longer incubation times than altricial eggs."
        ],
        "misconception_tags": ["yolk_equivalence_fallacy", "reversed_yolk_proportion_myth"]
    }


def archetype_37_altricial_species_ecological_nest_security(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nest_location = rng.choice(["high tree crowns and cliff ledges", "deep subterranean burrows and hollow tree cavities"])
    
    question_text = (
        f"Because altricial nestlings are completely immobile, blind, and vocal when begging for food, they are exceptionally "
        f"vulnerable to terrestrial predators.\n\n"
        f"How does the ecological nesting strategy of altricial birds mitigate this extreme vulnerability?"
    )
    correct = f"They construct secure nests in inaccessible locations such as {nest_location}, shielding the helpless young from ground predators during their extended development."
    distractors = [
        "They drop the eggs on open walkways so that large predators step on them and leave.",
        "They coat the chicks in toxic radioactive slime that glows bright neon green at night.",
        "They abandon the chicks immediately so predators cannot track parental scent."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "37_altricial_species_ecological_nest_security",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies inaccessible nest placement (cliffs, high canopy, cavities)", "marks": 1},
            {"criterion": "Connects nest security to protecting helpless, vocal young", "marks": 1}
        ],
        "hints": [
            "If an immobile, blind chick were on the ground, any passing predator would eat it.",
            "Where do eagles, doves, and owls place their nests?",
            "High or hidden nests protect helpless altricial young from ground predators."
        ],
        "misconception_tags": ["open_ground_altricial_myth", "predator_blindness_fallacy"]
    }


def archetype_38_precocial_species_ground_predation_avoidance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    species_pair = rng.choice([("ostriches and francolins", "savanna carnivores"), ("ducks and guinea fowl", "ground predators")])
    prey, predators = species_pair
    
    question_text = (
        f"Many precocial species such as {prey} lay their eggs in open ground scrapes or low grass nests readily accessible to {predators}.\n\n"
        f"How does the precocial developmental state of the hatchlings represent an essential evolutionary adaptation to ground nesting?"
    )
    correct = "Because hatchlings can run, swim, and camouflage within minutes of hatching, they can immediately follow the parent away from the conspicuous nest site to evade predators."
    distractors = [
        "The hatchlings immediately burrow 20 metres underground and remain there for 5 years.",
        "The hatchlings grow razor-sharp venomous spines that kill lions on contact.",
        "Ground nesting causes the chicks to turn into adult birds before the eggshell even cracks."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "38_precocial_species_ground_predation_avoidance",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies rapid mobility and nest departure (nidifugous behavior)", "marks": 1},
            {"criterion": "Explains evasion of ground predators that discover the nest", "marks": 1}
        ],
        "hints": [
            "A ground nest smells of broken eggshells and fluids after hatching, attracting predators.",
            "How does being able to run immediately help a baby chick or antelope calf survive?",
            "Leaving the nest immediately (nidifugous habit) prevents being trapped by predators."
        ],
        "misconception_tags": ["stationary_precocial_myth", "nest_defense_inability_fallacy"]
    }


def archetype_39_altricial_energetic_allocation_pre_vs_postnatal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Consider the temporal allocation of parental metabolic energy across the reproductive cycle in ALTRICIAL species.\n\n"
        f"How is parental energy investment distributed between the pre-natal (egg formation / incubation) and post-natal (after hatching) phases?"
    )
    correct = "Lower pre-natal investment (smaller eggs, low yolk, short incubation) followed by massive post-natal investment (continuous foraging, feeding, brooding, and defending helpless nestlings)."
    distractors = [
        "100% pre-natal investment in massive eggs followed by zero post-natal feeding or parental care.",
        "Zero energy invested pre-natally and zero energy invested post-natally because altricial chicks feed on soil.",
        "Equal daily metabolic energy output from conception until the offspring reaches 50 years of age."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "39_altricial_energetic_allocation_pre_vs_postnatal",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies low pre-natal energy investment", "marks": 1},
            {"criterion": "Identifies heavy post-natal foraging and feeding demand", "marks": 1}
        ],
        "hints": [
            "The mother doesn't put as much yolk in the egg, so the chick hatches early and small.",
            "Then the parents must fly hundreds of trips a day catching worms and insects to feed it.",
            "Altricial: low pre-natal investment, very high post-natal investment."
        ],
        "misconception_tags": ["energy_symmetry_myth", "altricial_low_parental_work_error"]
    }


def archetype_40_precocial_energetic_allocation_pre_vs_postnatal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"In contrast to altricial species, how is parental metabolic energy allocated between pre-natal and post-natal "
        f"stages in PRECOCIAL vertebrates?"
    )
    correct = "High pre-natal investment (large, nutrient-dense yolk stores and prolonged incubation/gestation) followed by lower post-natal feeding effort, where parents primarily provide vigilance, guidance, and protection."
    distractors = [
        "Zero pre-natal investment followed by force-feeding the chicks adult meat for 10 hours a day.",
        "Enormous post-natal feeding requiring both parents to regurgitate food directly into the chicks' throats for months.",
        "The mother absorbs the chicks back into her bloodstream if food becomes scarce."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "40_precocial_energetic_allocation_pre_vs_postnatal",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies high pre-natal investment in yolk and incubation", "marks": 1},
            {"criterion": "Identifies lower post-natal feeding (protection/guidance only)", "marks": 1}
        ],
        "hints": [
            "Mother hens or ducks don't carry food into the mouths of their ducklings.",
            "The ducklings peck food for themselves from day one.",
            "Precocial: high pre-natal investment, lower post-natal feeding effort."
        ],
        "misconception_tags": ["precocial_intensive_feeding_myth", "zero_prenatal_investment_fallacy"]
    }


def archetype_41_altricial_vs_precocial_contrast_table(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    contrast_feature = rng.choice([
        ("Eyes at Birth / Hatching", "Altricial: Closed (blind) | Precocial: Open (alert)"),
        ("Down / Feathers / Fur", "Altricial: Naked or sparse | Precocial: Dense, well developed"),
        ("Degree of Parental Care Required", "Altricial: High degree of care | Precocial: Low degree of care"),
        ("Mobility at Hatching", "Altricial: Immobile / helpless | Precocial: Mobile soon after birth")
    ])
    feature_name, correct_row = contrast_feature
    
    question_text = (
        f"Study the South African National Curriculum Standards comparative framework distinguishing altricial from precocial development in vertebrates.\n\n"
        f"Which entry accurately tabulates the distinction for '{feature_name}'?"
    )
    correct = correct_row
    distractors = [
        f"Altricial: Open (alert) | Precocial: Closed (blind)",
        f"Altricial: Mobile soon after birth | Precocial: Immobile / helpless",
        f"Altricial: 100% independent | Precocial: Totally dependent on milk"
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "41_altricial_vs_precocial_contrast_table",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Accurate comparative tabulation for named feature", "marks": 1},
            {"criterion": "Correct alignment with altricial vs precocial definitions", "marks": 1}
        ],
        "hints": [
            "Altricial = helpless, blind, naked (like a human baby or songbird nestling).",
            "Precocial = alert, mobile, downy (like a duckling or chicken chick).",
            f"Review the exact contrast for {feature_name}."
        ],
        "misconception_tags": ["contrast_inversion_error", "altricial_mobility_fallacy"]
    }


def archetype_42_parental_care_definition_and_survival_curve(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Parental care encompasses behavioural patterns that increase the survival prospects of offspring.\n\n"
        f"How does the degree of parental care directly shape the demographic survivorship curve of a vertebrate population?"
    )
    correct = "Species with high parental care display a Type I (convex) survivorship curve with low juvenile mortality and high survival into adulthood; species with zero parental care display a Type III (concave) curve with massive early juvenile die-off."
    distractors = [
        "Parental care causes 100% of offspring to die within the first week of hatching.",
        "Parental care eliminates any correlation between survival and age.",
        "Species without parental care always have 100% survival into extreme old age."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "42_parental_care_definition_and_survival_curve",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Links high parental care to Type I low juvenile mortality", "marks": 1},
            {"criterion": "Links zero care to Type III high juvenile mortality", "marks": 1}
        ],
        "hints": [
            "Look at humans or elephants (high care): most offspring survive childhood.",
            "Look at fish or frogs (no care): millions die as eggs or larvae.",
            "High care yields low juvenile mortality (Type I curve)."
        ],
        "misconception_tags": ["survivorship_independence_myth", "type_curve_confusion"]
    }


def archetype_43_nest_building_and_microclimate_engineering(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    weaver_bird = rng.choice(["Cape weaver (Ploceus capensis)", "Sociable weaver (Philetairus socius)", "Southern masked weaver (Ploceus velatus)"])
    
    question_text = (
        f"Nest architecture in avian species such as the {weaver_bird} represents a sophisticated structural component of parental care.\n\n"
        f"What dual microclimate and survival benefits does an insulated, pendulous nest provide to developing eggs and nestlings?"
    )
    correct = "It moderates extreme ambient temperature swings and buffers against precipitation, while hanging from slender branch tips to prevent access by climbing snakes and rodents."
    distractors = [
        "It acts as a radio antenna that transmits electrical food into the nestlings' brains.",
        "It attracts predators from miles around to encourage competition between siblings.",
        "It cools the eggs to below freezing so the chicks hatch without any bones."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "43_nest_building_and_microclimate_engineering",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies thermal moderation and weather buffering", "marks": 1},
            {"criterion": "Identifies physical prevention of predator access", "marks": 1}
        ],
        "hints": [
            "Why do weaver birds build enclosed, woven nests hanging from thin branches over water?",
            "It protects against wind, rain, heat, and tree-climbing predators like boomslangs.",
            "Nest architecture buffers microclimate and impedes predator access."
        ],
        "misconception_tags": ["decorative_nest_fallacy", "predator_attraction_myth"]
    }


def archetype_44_incubation_brooding_and_thermoregulation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"During avian incubation and early brooding, adult birds develop an unfeathered, highly vascularized abdominal region known as a 'brood patch'.\n\n"
        f"How does the development of a brood patch optimize parental care and embryonic development?"
    )
    correct = "Feathers are excellent thermal insulators that would otherwise block heat transfer; shedding them allows direct skin-to-egg contact for efficient conduction of maternal metabolic heat."
    distractors = [
        "It allows the mother bird to breathe through her stomach directly into the eggshell.",
        "It releases toxic sweat that burns any predator attempting to touch the eggs.",
        "It enables the mother to absorb the eggs back into her bloodstream during storms."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "44_incubation_brooding_and_thermoregulation",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies feather loss eliminates thermal barrier", "marks": 1},
            {"criterion": "Explains vascular skin enables direct heat conduction to clutch", "marks": 1}
        ],
        "hints": [
            "Feathers keep heat inside the bird's body.",
            "To warm the eggs, that heat must pass outward from the bird's blood to the eggshell.",
            "A bare, vascular brood patch conducts body heat directly to the eggs."
        ],
        "misconception_tags": ["feather_heat_transfer_myth", "cutaneous_respiration_confusion"]
    }


def archetype_45_predator_defence_and_territorial_vigilance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    defence_behavior = rng.choice([
        ("distraction displays (such as the 'broken-wing' feign in plovers)", "feigning physical vulnerability to lure a terrestrial predator away from the hidden ground nest"),
        ("predator mobbing in groups of fork-tailed drongos", "harassing and dive-bombing predatory raptors to drive them away from nesting trees"),
        ("aggressive defensive charges by African buffalo mothers", "forming a physical horned barrier to protect vulnerable calves from lion prides")
    ])
    behavior, mechanism = defence_behavior
    
    question_text = (
        f"Parental care extends beyond feeding to active anti-predator defence mechanisms, such as {behavior}.\n\n"
        f"How does this behaviour enhance reproductive success despite posing a life-threatening risk to the parent?"
    )
    correct = f"It successfully neutralizes or misdirects predator attention through {mechanism}, ensuring the genetic survival of the offspring in which substantial energy has already been invested."
    distractors = [
        "It attracts predators to eat the parents so that offspring inherit all the territory without competition.",
        "It allows parents to change their biological species when threatened.",
        "It is an involuntary nervous spasm with zero evolutionary survival value."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "45_predator_defence_and_territorial_vigilance",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies behavioral anti-predator defense mechanism", "marks": 1},
            {"criterion": "Explains protection of heavy parental investment in offspring", "marks": 1}
        ],
        "hints": [
            "Parents have already invested massive energy into producing and incubating their brood.",
            "Defending or misdirecting predators prevents that investment from being wiped out.",
            "Active defence protects offspring survival and preserves the parent's genetic lineage."
        ],
        "misconception_tags": ["suicidal_altruism_fallacy", "involuntary_spasm_myth"]
    }


def archetype_46_offspring_provisioning_and_lactation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Lactation via specialized mammary glands is the hallmark post-natal parental care investment in mammals.\n\n"
        f"What dual survival advantages does maternal milk provide to a mammalian neonate compared to foraging for raw external food?"
    )
    correct = "It delivers an easily digestible, energy-dense emulsion of fats, lactose, and proteins tailored to rapid growth, while transferring maternal antibodies (immunoglobulins) that confer passive immunity."
    distractors = [
        "It completely freezes the neonate's growth so it remains a baby for 20 years.",
        "It replaces the neonate's red blood cells with pure liquid chlorophyll.",
        "It forces the neonate to develop adult antlers within its first week of life."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "46_offspring_provisioning_and_lactation",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies easily digestible energy-dense nutrients (fats, proteins, sugars)", "marks": 1},
            {"criterion": "Identifies passive immune protection via maternal antibodies", "marks": 1}
        ],
        "hints": [
            "A newborn cannot chew or digest tough grass or meat.",
            "Milk also contains colostrum, rich in maternal antibodies.",
            "Lactation provides tailored nutrition and passive immunity."
        ],
        "misconception_tags": ["milk_inert_fluid_fallacy", "raw_diet_neonate_myth"]
    }


def archetype_47_teaching_and_survival_skill_transmission(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    social_mammal = rng.choice(["African wild dog (Lycaon pictus) packs", "spotted hyena (Crocuta crocuta) clans", "chimpanzee (Pan troglodytes) troops"])
    
    question_text = (
        f"In higher-order vertebrates with extended parental care, such as {social_mammal}, parents do not merely feed their young "
        f"but engage in behavioral instruction.\n\n"
        f"What is the evolutionary significance of behavioural transmission (teaching) during prolonged parental care?"
    )
    correct = "It equips offspring with complex learned foraging techniques, predator evasion tactics, and social hierarchies that cannot be hard-coded into innate instincts alone."
    distractors = [
        "It enables parents to rewrite the chromosomal karyotype of their offspring by talking to them.",
        "It forces offspring to lose their teeth so they can only eat soft cooked soup.",
        "It ensures that offspring forget how to breathe unless a parent is watching them."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "47_teaching_and_survival_skill_transmission",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies transmission of complex learned behaviors (foraging, hunting, navigation)", "marks": 1},
            {"criterion": "Explains advantage over solely innate behavioral repertoires", "marks": 1}
        ],
        "hints": [
            "Hunting in packs or finding water in a drought requires experience and learning.",
            "Prolonged parental care provides the developmental window for learning.",
            "Parental teaching passes on complex survival behaviors."
        ],
        "misconception_tags": ["instinct_only_fallacy", "genetic_telepathy_myth"]
    }


def archetype_48_fecundity_vs_parental_care_inverse_relationship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Ecological field data reveals a strict inverse mathematical relationship between parental care investment and "
        f"fecundity (number of offspring produced per reproductive event) across vertebrate taxa.\n\n"
        f"Which fundamental biological law explains why no vertebrate species produces millions of offspring while simultaneously "
        f"providing intensive post-natal parental care to each one?"
    )
    correct = "The Principle of Energy Allocation: total metabolic energy available to an organism is strictly finite, meaning high energy allocated to creating sheer numbers leaves zero energy for individual parental care."
    distractors = [
        "Newton's third law of motion dictates that offspring push against their parents with equal and opposite force.",
        "Vertebrate brains cannot count higher than four, so parents forget about additional offspring.",
        "Producing millions of offspring makes the parents weigh 500 tonnes, crushing the Earth's crust."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "48_fecundity_vs_parental_care_inverse_relationship",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Principle of Energy Allocation (finite metabolic resources)", "marks": 1},
            {"criterion": "Explains trade-off between quantity of offspring and investment per offspring", "marks": 1}
        ],
        "hints": [
            "An organism has a finite energy budget derived from food.",
            "If that budget is split into a million tiny portions, how much energy remains to feed and protect each one?",
            "Finite energy creates an unavoidable trade-off between offspring quantity and care."
        ],
        "misconception_tags": ["infinite_energy_myth", "brain_counting_fallacy"]
    }


def archetype_49_r_selected_vs_k_selected_reproductive_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"In life-history theory, vertebrate reproductive strategies are framed along an r/K selection spectrum.\n\n"
        f"Which pairing correctly associates the strategy type with its evolutionary characteristics?"
    )
    correct = "r-selected: High fecundity, small body size, early maturity, zero parental care, high juvenile mortality (e.g. marine bony fish) | K-selected: Low fecundity, large body size, delayed maturity, intensive parental care, high juvenile survival (e.g. primates, elephants)."
    distractors = [
        "r-selected: 1 calf per decade, intense nursing for 5 years, large body size | K-selected: 10 000 eggs laid in water, zero parental care.",
        "r-selected: Reproduce only when struck by lightning | K-selected: Reproduce by binary fission in boiling mud.",
        "r-selected and K-selected strategies are identical in all aspects and share the exact same clutch size."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "49_r_selected_vs_k_selected_reproductive_strategies",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Correctly defines r-selection (high fecundity, low care, high mortality)", "marks": 1},
            {"criterion": "Correctly defines K-selection (low fecundity, high care, high survival)", "marks": 1}
        ],
        "hints": [
            "r-selected species focus on rapid population growth (high rate r).",
            "K-selected species focus on living near carrying capacity (K) with high competitive ability and care.",
            "r = many eggs, no care; K = few young, intensive care."
        ],
        "misconception_tags": ["rk_selection_inversion_error", "uniform_strategy_fallacy"]
    }


def archetype_50_investigation_bird_nestling_growth_rates_and_care(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    brood_size = rng.randint(3, 6)
    food_rate = rng.randint(12, 18)
    
    question_text = (
        f"Life Sciences learners conducted an investigation to determine the relationship between the frequency of parental "
        f"feeding visits and daily nestling mass gain in an altricial songbird with a brood size of {brood_size}.\n"
        f"Over 10 days, learners recorded parental provisioning visits per hour (ranging from 4 to {food_rate} visits/hr) and measured nestling body mass daily at 18:00.\n\n"
        f"Which option correctly identifies the DEPENDENT variable, a crucial CONTROLLED variable, and the expected SCIENTIFIC CONCLUSION?"
    )
    correct = f"Dependent variable: Daily nestling mass gain (g) | Controlled variable: Brood size ({brood_size} chicks) and time of daily weighing | Conclusion: Higher parental feeding frequency directly increases nestling daily growth rate up to a metabolic plateau."
    distractors = [
        f"Dependent variable: Parental feeding visits per hour | Controlled variable: Ambient rainfall | Conclusion: Feeding chicks causes them to lose weight.",
        f"Dependent variable: Type of tree | Controlled variable: Chick feather colour | Conclusion: Chicks grow faster when not fed at all.",
        f"Dependent variable: Number of eggs laid | Controlled variable: Sun spot activity | Conclusion: Parental visits have no effect on living organisms."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "50_investigation_bird_nestling_growth_rates_and_care",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_altricial_vs_precocial_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies dependent variable as nestling mass gain", "marks": 1},
            {"criterion": "Identifies controlled variables (brood size, weighing time)", "marks": 1},
            {"criterion": "Formulates valid scientific conclusion based on parental care data", "marks": 1}
        ],
        "hints": [
            "What did the learners measure to see the effect? That's the dependent variable (growth/mass gain).",
            "What factors had to be kept constant (brood size, time of measurement)?",
            "More food visits per hour provides more calories, leading to greater daily mass gain."
        ],
        "misconception_tags": ["variable_confusion_error", "negative_growth_fallacy"]
    }
