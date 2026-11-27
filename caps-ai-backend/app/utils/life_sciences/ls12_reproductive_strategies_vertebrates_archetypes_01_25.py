"""
Grade 12 Life Sciences: Reproductive Strategies in Vertebrates Archetypes 01 to 25
Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Reproductive strategies in vertebrates.md

Covers:
- Reproductive success & energy allocation (01–06)
- Ovipary in aquatic and terrestrial vertebrates (07–13)
- Ovovivipary mechanisms, live birth & yolk dependency (14–19)
- Vivipary, placental exchange & maternal investment (20–25)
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


def archetype_01_reproductive_strategy_survival_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    contexts = [
        ("teleost fish and amphibians", "aquatic current dispersal and high egg predation", "producing massive numbers of eggs (high fecundity) to offset early juvenile mortality"),
        ("terrestrial reptiles and birds", "desiccation of gametes on dry land", "evolving internal fertilisation and protective egg shells or membranes"),
        ("placental mammals", "harsh terrestrial predation and thermal fluctuations", "internal uterine gestation and high parental investment through lactation"),
    ]
    grp, challenge, adaptation = rng.choice(contexts)
    
    question_text = (
        f"In evolutionary biology, reproductive strategies encompass behavioural, structural, and physiological adaptations "
        f"that ensure the survival of a species across successive generations.\n\n"
        f"Consider vertebrate populations such as {grp} facing {challenge}. "
        f"Which statement best explains how their primary reproductive strategy ensures reproductive success and the continuity of the species?"
    )
    correct = f"It maximizes the probability of at least some offspring surviving to reproductive maturity through {adaptation}."
    distractors = [
        "It guarantees that 100% of all fertilized zygotes reach adulthood without any mortality.",
        "It eliminates all metabolic energy costs required by the parents during reproduction.",
        "It permanently prevents any genetic mutations from arising during gametogenesis."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "01_reproductive_strategy_survival_value",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fertilisation_environment_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identification of reproductive success mechanism", "marks": 1},
            {"criterion": "Linking adaptation to overcoming environmental pressure", "marks": 1}
        ],
        "hints": [
            "Reproductive strategies do not make every offspring survive; they balance energy to ensure population replacement.",
            "Consider the trade-off between the environmental threat and how the organism counters it.",
            f"Species facing {challenge} evolved {adaptation} to ensure that enough individuals survive to reproduce."
        ],
        "misconception_tags": ["teleological_perfection_misconception", "zero_mortality_myth"]
    }


def archetype_02_gamete_energy_investment_tradeoffs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    female_gamete_cost = rng.choice(["nutrient-dense yolk and large cytoplasmic volume", "metabolically demanding vitellogenin synthesis"])
    
    question_text = (
        f"Anisogamy in vertebrates is characterized by a fundamental asymmetry in gamete investment: females produce "
        f"relatively few, large ova requiring {female_gamete_cost}, whereas males produce millions of microscopic, "
        f"motile spermatozoa.\n\n"
        f"From an energetic perspective, what evolutionary consequence does this fundamental asymmetry impose on vertebrate reproductive strategies?"
    )
    correct = "Females invest far greater biological energy per individual gamete, making the loss of an unfertilized ovum or zygote far more energetically costly than the loss of sperm."
    distractors = [
        "Males allocate 99% of their total annual metabolic budget solely to synthesizing sperm flagella.",
        "Because sperm cells are smaller, each individual sperm cell possesses more stored food energy than a mature ovum.",
        "Anisogamy forces all vertebrate species to abandon internal fertilisation in favour of external broadcast spawning."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "02_gamete_energy_investment_tradeoffs",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fertilisation_environment_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Understanding energetic asymmetry between ova and spermatozoa", "marks": 1},
            {"criterion": "Deducing selective pressure on female investment", "marks": 1}
        ],
        "hints": [
            "Compare the size and nutrient content of a single human or bird egg to that of a single sperm cell.",
            "Energy is finite: high energy per cell means fewer cells can be made.",
            "Because each ovum represents a substantial energetic investment, females have strong selective pressure to protect them."
        ],
        "misconception_tags": ["equal_gamete_cost_fallacy", "sperm_energy_misconception"]
    }


def archetype_03_external_fertilisation_aquatic_adaptations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    species_name = rng.choice(["river salmon (Oncorhynchus)", "African clawed frogs (Xenopus laevis)", "spotted tilapia (Pelmatolapia mariae)"])
    
    question_text = (
        f"External fertilisation is the predominant mode of reproduction among aquatic vertebrates such as {species_name}.\n\n"
        f"Which physical characteristic of an aquatic medium is strictly necessary for external fertilisation to succeed, "
        f"and why cannot this mechanism function effectively in an open terrestrial atmosphere?"
    )
    correct = "Water provides a fluid medium that prevents gamete desiccation and enables flagellated sperm to swim to unfertilized eggs; on dry land, exposed gametes rapidly dehydrate and perish."
    distractors = [
        "Water provides dissolved carbon dioxide that directly nourishes unfertilized spermatozoa through photosynthesis.",
        "The hydrostatic pressure of deep water mechanically forces sperm nuclei into the ovum without enzymatic action.",
        "External fertilisation fails on land solely because terrestrial air currents travel too fast for sperm to orient."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "03_external_fertilisation_aquatic_adaptations",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fertilisation_environment_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies water prevents desiccation", "marks": 1},
            {"criterion": "Explains water acts as swimming medium for sperm", "marks": 1}
        ],
        "hints": [
            "What happens to a living cell without a waterproof skin when exposed to dry air?",
            "How do sperm cells travel from the male to the egg during spawning?",
            "Aquatic environments prevent desiccation and allow flagellated sperm motility."
        ],
        "misconception_tags": ["land_external_fertilisation_myth", "gamete_air_resilience"]
    }


def archetype_04_external_fertilisation_fecundity_compensation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    egg_count = rng.choice(["200 000 to 500 000 eggs", "1 000 000 to 3 000 000 eggs", "several hundred thousand eggs"])
    
    question_text = (
        f"A female marine cod or carp can release {egg_count} in a single spawning event, yet the population size remains "
        f"relatively stable over multi-year ecological surveys.\n\n"
        f"What biological principle accounts for the release of such enormous numbers of gametes in external spawners?"
    )
    correct = "Extremely high gamete wastage occurs due to predation, water current dispersal, and unfertilized decay; releasing vast numbers compensates to ensure a viable fraction survives."
    distractors = [
        "Every single egg will hatch into an adult fish, causing seasonal population blooms that displace other marine phyla.",
        "Fish produce excess eggs as a metabolic excretion mechanism to eliminate surplus calcium from their blood.",
        "Cod release millions of eggs solely to feed juvenile predator species in a mutualistic symbiosis."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "04_external_fertilisation_fecundity_compensation",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies high environmental mortality/predation", "marks": 1},
            {"criterion": "Explains fecundity compensates for low individual survival probability", "marks": 1}
        ],
        "hints": [
            "If every one of the millions of eggs survived, the ocean would be full of one fish species within years.",
            "Without parental protection, what happens to eggs floating freely in open water?",
            "High fecundity offsets low individual survival rates in hazardous aquatic environments."
        ],
        "misconception_tags": ["super_abundance_misconception", "egg_excretion_fallacy"]
    }


def archetype_05_internal_fertilisation_terrestrial_transition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    vertebrate_class = rng.choice(["amniotic reptiles", "birds", "mammals"])
    
    question_text = (
        f"The evolutionary transition of vertebrates from water to land required structural and functional innovations "
        f"to overcome the hazard of open-air dehydration. In {vertebrate_class}, internal fertilisation evolved as a milestone adaptation.\n\n"
        f"How does internal fertilisation resolve the primary obstacle of terrestrial reproduction?"
    )
    correct = "The male deposits sperm directly into the moist internal reproductive tract of the female, providing an enclosed aqueous medium that prevents gamete desiccation."
    distractors = [
        "Internal fertilisation alters sperm physiology so they can fly through arid air like airborne fungal spores.",
        "It allows female vertebrates to reproduce without needing any male genetic contribution through obligate parthenogenesis.",
        "Internal fertilisation forces the embryo to absorb atmospheric nitrogen gas directly through the mother's skin."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "05_internal_fertilisation_terrestrial_transition",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fertilisation_environment_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies female tract as protected fluid medium", "marks": 1},
            {"criterion": "Explains liberation from dependency on external standing water", "marks": 1}
        ],
        "hints": [
            "Recall that sperm require fluid to swim and survive.",
            "Where is that fluid provided in terrestrial vertebrates?",
            "Internal fertilisation creates a micro-aquatic environment inside the female's reproductive tract."
        ],
        "misconception_tags": ["airborne_sperm_misconception", "internal_fertilisation_dry_myth"]
    }


def archetype_06_internal_fertilisation_efficiency_gamete_numbers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ratio_comp = rng.choice([
        ("a female trout releasing 10 000 eggs", "a female hawk laying 2 to 4 eggs"),
        ("a female toad laying 5 000 eggs in a pond", "a female antelope producing 1 ovum per estrus cycle")
    ])
    aquatic_ex, terr_ex = ratio_comp
    
    question_text = (
        f"Comparative analysis shows that while {aquatic_ex} via external fertilisation, {terr_ex} via internal fertilisation.\n\n"
        f"Why are internally fertilizing vertebrate females able to achieve high reproductive success while producing "
        f"several orders of magnitude fewer ova than external spawners?"
    )
    correct = "Because sperm are placed in direct proximity to the ovum within a confined, protected tract, the probability of fertilisation per ovum is vastly higher, eliminating the need for wasteful egg production."
    distractors = [
        "Internal fertilisation causes ova to divide into hundreds of identical twin clones automatically before fertilisation.",
        "Terrestrial animals have less metabolic energy than fish and are biochemically unable to synthesize more than 4 cells per year.",
        "Internally fertilized ova possess a thick titanium shell that repels all bacteria and viruses."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "06_internal_fertilisation_efficiency_gamete_numbers",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies high fertilisation probability due to confined space", "marks": 1},
            {"criterion": "Explains reduction in egg wastage enables lower egg numbers", "marks": 1}
        ],
        "hints": [
            "Think of finding a target in a vast ocean versus finding a target inside a narrow corridor.",
            "High fertilisation certainty means energy is not wasted producing millions of unfertilized eggs.",
            "Internal fertilisation provides high efficiency, so few eggs are required."
        ],
        "misconception_tags": ["energy_limitation_fallacy", "gamete_efficiency_misunderstanding"]
    }


def archetype_07_ovipary_aquatic_eggs_jelly_coat(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    amphibian_type = rng.choice(["bullfrog (Pyxicephalus adspersus)", "common river toad (Sclerophrys gutturalis)", "clawed frog (Xenopus)"])
    
    question_text = (
        f"The eggs of aquatic oviparous vertebrates, such as the {amphibian_type}, are enveloped in transparent, gelatinous jelly coats "
        f"rather than hard calcareous shells.\n\n"
        f"What is the functional adaptive significance of this gelatinous membrane in an aquatic environment?"
    )
    correct = "It allows rapid diffusion of oxygen and metabolic wastes directly between water and embryo, while swelling with water to provide buoyant cushioning and physical protection against minor abrasion."
    distractors = [
        "It acts as an impermeable waterproof barrier that completely stops all molecules from entering or leaving the egg.",
        "It is toxic and immediately paralyzes the adult frog as soon as it lays the egg mass.",
        "It converts into a rigid limestone rock within seconds of touching river water."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "07_ovipary_aquatic_eggs_jelly_coat",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies role in gas/waste diffusion in water", "marks": 1},
            {"criterion": "Identifies buoyant cushioning/protection", "marks": 1}
        ],
        "hints": [
            "Why doesn't an egg in water need a waterproof hard shell?",
            "The embryo needs oxygen and needs to expel waste across the jelly layer.",
            "The jelly coat permits direct gas exchange while cushioning the embryo in water."
        ],
        "misconception_tags": ["impermeable_egg_myth", "shell_necessity_misconception"]
    }


def archetype_08_ovipary_terrestrial_shelled_eggs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    organism = rng.choice(["a leopard tortoise (Stigmochelys pardalis)", "an African rock python (Python sebae)", "an ostrich (Struthio camelus)"])
    
    question_text = (
        f"Terrestrial oviparous vertebrates, such as {organism}, deposit their eggs on dry land. These eggs feature either a "
        f"leathery or rigid calcareous shell.\n\n"
        f"What dual survival challenge does this terrestrial egg shell resolve?"
    )
    correct = "It prevents lethal desiccation of embryonic tissues by retaining internal water, while containing microscopic pores that permit respiratory gas exchange (O2 in, CO2 out)."
    distractors = [
        "It absorbs pure water directly from dry ambient air while completely preventing any oxygen from entering.",
        "It eliminates the need for any yolk by performing continuous photosynthesis through the shell.",
        "It allows the embryo to crawl out of the egg immediately upon fertilisation to forage for meat."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "08_ovipary_terrestrial_shelled_eggs",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies prevention of desiccation", "marks": 1},
            {"criterion": "Identifies microscopic pores allowing gaseous exchange", "marks": 1}
        ],
        "hints": [
            "On land, the greatest threat to a delicate embryo is drying out.",
            "Yet a living organism must still breathe.",
            "Porous shells retain water while enabling vital respiratory gas exchange."
        ],
        "misconception_tags": ["airtight_egg_shell_myth", "photosynthetic_egg_fallacy"]
    }


def archetype_09_ovipary_yolk_nutrition_mechanism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nutrient_type = rng.choice(["lipids, phospholipids, and vitellogenin proteins", "fat droplets and mineral-rich yolk proteins"])
    
    question_text = (
        f"In oviparous reproduction, once the egg is laid, there is zero physiological or vascular connection between the "
        f"mother and the developing embryo.\n\n"
        f"How does the embryo sustain its cellular metabolism, tissue differentiation, and organogenesis throughout incubation?"
    )
    correct = f"It relies exclusively on stored yolk within the yolk sac, which supplies all required {nutrient_type} until hatching."
    distractors = [
        "It absorbs nutrients directly from atmospheric dust particles diffusing through the shell pores.",
        "The mother transmits wireless metabolic energy to the egg using acoustic vibrations during incubation.",
        "The embryo consumes the shell from the outside inward to obtain carbohydrates and dietary fiber."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "09_ovipary_yolk_nutrition_mechanism",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_amniotic_egg_cross_section_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies yolk sac as sole nutrient repository", "marks": 1},
            {"criterion": "Recognizes zero maternal nutrient transfer post-deposition", "marks": 1}
        ],
        "hints": [
            "Once an egg is in a nest, the mother's bloodstream cannot reach it.",
            "Look inside the egg: what yellow nutrient-rich body is connected to the embryo?",
            "The yolk sac provides 100% of the proteins, fats, and vitamins needed for growth."
        ],
        "misconception_tags": ["post_laying_maternal_feeding", "atmospheric_nutrient_myth"]
    }


def archetype_10_ovipary_temperature_regulation_incubation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    incubation_method = rng.choice([
        ("brooding by adult birds sitting on the clutch", "transfer of metabolic body heat via an unfeathered, highly vascularized brood patch"),
        ("crocodiles burying eggs in decomposing vegetation mounds", "harnessing heat released by microbial decomposition of organic matter"),
        ("lizards burying clutches in sun-warmed sandy substrate", "relying on ambient solar thermal energy and thermal inertia of the soil")
    ])
    behavior, mechanism = incubation_method
    
    question_text = (
        f"Because oviparous embryos develop outside the maternal body, they are vulnerable to ambient thermal fluctuations. "
        f"Many oviparous species display specialized behaviours such as {behavior}.\n\n"
        f"How does this behaviour support embryonic development?"
    )
    correct = f"It maintains the clutch within the optimal physiological temperature range required for enzymatic activity and organogenesis through {mechanism}."
    distractors = [
        "It alters the genetic DNA sequence of the zygote to convert it into a different taxonomic genus.",
        "It completely prevents any oxygen from reaching the egg so that anaerobic metabolism can take over.",
        "It freezes the embryo into cryogenic suspended animation until adulthood."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "10_ovipary_temperature_regulation_incubation",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies maintenance of optimal temperature range", "marks": 1},
            {"criterion": "Connects thermal stability to enzyme function/development", "marks": 1}
        ],
        "hints": [
            "Enzymes responsible for embryonic development have narrow optimal temperature ranges.",
            "How do parents protect eggs from becoming too cold or overheating?",
            "Incubation stabilizes temperatures to support metabolic enzyme reactions."
        ],
        "misconception_tags": ["temperature_dna_alteration_myth", "passive_egg_resilience_fallacy"]
    }


def archetype_11_ovipary_predation_vulnerability_and_clutch_size(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nest_site = rng.choice(["ground nests in open grassland savanna", "shallow burrows in coastal sand dunes"])
    
    question_text = (
        f"A major ecological vulnerability of ovipary is that stationary eggs in {nest_site} are prime targets for egg-eating predators "
        f"such as snakes, mongooses, and monitor lizards.\n\n"
        f"Which evolutionary trade-off is most commonly observed in oviparous species that provide zero parental defence for their clutches?"
    )
    correct = "They lay larger clutch sizes with more eggs to ensure that even after heavy predator losses, some offspring survive to hatch."
    distractors = [
        "They stop laying eggs entirely and instead reproduce by vegetative budding like hydra.",
        "They make their eggshells out of iron so predators' teeth break on impact.",
        "They produce eggs that emit loud ultrasonic sirens when touched by any predator."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "11_ovipary_predation_vulnerability_and_clutch_size",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies increased clutch size as compensatory trade-off", "marks": 1},
            {"criterion": "Recognizes ecological pressure of predation on unguarded clutches", "marks": 1}
        ],
        "hints": [
            "If predators eat 80% of eggs in unguarded nests, what happens to a species that only lays 1 egg?",
            "Laying many eggs increases the mathematical probability that some escape predation.",
            "Higher fecundity compensates for high egg predation in undefended nests."
        ],
        "misconception_tags": ["predator_invulnerability_myth", "clutch_size_insensitivity"]
    }


def archetype_12_ovipary_external_vs_internal_fertilisation_cases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"A common misconception among learners is that 'all oviparous animals use external fertilisation'.\n\n"
        f"Which of the following pairings correctly disproves this misconception by demonstrating an oviparous vertebrate "
        f"that strictly utilizes internal fertilisation?"
    )
    correct = "Birds and reptiles: fertilisation is strictly internal inside the female tract prior to the deposition of the hard or leathery shell."
    distractors = [
        "Bony fish and sea urchins: eggs are always fertilised internally before being laid in river gravel.",
        "Placental mammals: eggs are laid in river mud and then fertilised externally by swimming sperm.",
        "Amphibians: male toads carry eggs inside their lungs where internal fertilisation occurs."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "12_ovipary_external_vs_internal_fertilisation_cases",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies birds/reptiles as oviparous with internal fertilisation", "marks": 1},
            {"criterion": "Explains shell is secreted around egg after internal fertilisation", "marks": 1}
        ],
        "hints": [
            "Think about a chicken or turtle egg: it has a solid shell.",
            "Could a microscopic sperm penetrate that hard shell after it is laid on the ground?",
            "Fertilisation must happen inside the oviduct before the shell glands secrete the shell."
        ],
        "misconception_tags": ["ovipary_equals_external_fertilisation_error", "post_shell_fertilisation_myth"]
    }


def archetype_13_monotremes_oviparous_mammalian_bridge(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    monotreme = rng.choice(["the duck-billed platypus (Ornithorhynchus anatinus)", "the short-beaked echidna (Tachyglossus aculeatus)"])
    
    question_text = (
        f"Monotremes, such as {monotreme}, represent a unique phylogenetic lineage of primitive mammals that lay leathery eggs.\n\n"
        f"How does the reproductive strategy of monotremes bridge the biological transition between reptilian ovipary and mammalian vivipary?"
    )
    correct = "They are oviparous because they lay shelled eggs nourished by yolk, yet are mammalian because once hatched, the young are nourished with milk secreted by the mother."
    distractors = [
        "They possess a true invasive placenta during early development but lay eggs only when threatened by predators.",
        "They are cold-blooded invertebrates that undergo complete metamorphosis from caterpillars into furry mammals.",
        "They give birth to live young that then build a hard limestone egg shell around themselves outside the body."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "13_monotremes_oviparous_mammalian_bridge",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies ovipary via shelled eggs with yolk", "marks": 1},
            {"criterion": "Identifies mammalian feature of post-hatching milk lactation", "marks": 1}
        ],
        "hints": [
            "What makes a platypus egg-laying, yet still classified as a mammal?",
            "Consider how the mother feeds the hatched puggles.",
            "Monotremes lay eggs (ovipary) but nurse their hatchlings with milk (mammalian)."
        ],
        "misconception_tags": ["monotreme_reptile_myth", "placental_monotreme_confusion"]
    }


def archetype_14_ovovivipary_definition_and_yolk_dependence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Which concise scientific definition accurately describes the reproductive strategy of OVOVIVIPARY in vertebrates?"
    )
    correct = "Fertilisation is internal; fertilized eggs are retained within the female's body until they hatch, and the developing embryos are nourished entirely by the egg yolk with no placental nutrient connection."
    distractors = [
        "Fertilisation is external; eggs are laid immediately into warm water and nourished by maternal milk secreted into the pond.",
        "Fertilisation is internal; the embryo embeds into the uterine endometrium and receives all nutrition directly through a placenta.",
        "Fertilisation is internal; the mother consumes the eggs to provide herself with energy while the embryos dissolve."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "14_ovovivipary_definition_and_yolk_dependence",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Internal fertilisation and retention of eggs in maternal tract", "marks": 1},
            {"criterion": "Embryo nourished exclusively by yolk without placenta", "marks": 1}
        ],
        "hints": [
            "Deconstruct the word: 'ovo' (egg) + 'vivipary' (live young).",
            "The eggs hatch inside or right at birth, but where does the food come from?",
            "In ovovivipary, food comes strictly from the egg yolk, not from a placenta."
        ],
        "misconception_tags": ["ovovivipary_placenta_confusion", "external_ovovivipary_myth"]
    }


def archetype_15_ovovivipary_internal_incubation_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    predator_hazard = rng.choice(["egg-foraging predators and seasonal fires", "freezing nighttime temperatures and dry winds"])
    
    question_text = (
        f"From an evolutionary perspective, retaining shelled or thin-membraned eggs inside the female's reproductive tract "
        f"in ovovivipary provides a distinct survival advantage over ovipary in environments with {predator_hazard}.\n\n"
        f"What is this primary evolutionary advantage?"
    )
    correct = "The female's body provides continuous mobile protection, shielding the vulnerable embryos from terrestrial predators, physical damage, and environmental extremes."
    distractors = [
        "The mother's blood supplies infinite calories so the embryos grow 100 times larger than their normal adult size.",
        "Internal retention allows the embryos to develop wings and fly immediately out of the female's mouth.",
        "It eliminates all metabolic energetic demands on the female because eggs generate their own food."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "15_ovovivipary_internal_incubation_protection",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies maternal protection from predators and environmental extremes", "marks": 1},
            {"criterion": "Recognizes mobile defence compared to stationary nest", "marks": 1}
        ],
        "hints": [
            "A nest on the ground cannot run or hide from a predator or fire.",
            "A pregnant or gravid female can flee or defend herself and her brood.",
            "Internal egg retention provides mobile shielding from predators and weather."
        ],
        "misconception_tags": ["zero_maternal_cost_myth", "instant_adult_development_error"]
    }


def archetype_16_ovovivipary_birth_of_live_young(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"During parturition in ovoviviparous species, observers witness the female giving birth to active, live offspring.\n\n"
        f"If live neonates emerge from the mother, why is this reproductive strategy classified scientifically as OVOVIVIPARY "
        f"rather than VIVIPARY?"
    )
    correct = "Because the embryos developed inside individual eggs and derived 100% of their nutrients from the egg yolk, hatching internally or at the moment of birth without a functional placenta."
    distractors = [
        "Because the mother lays dry calcareous eggs that hatch after 6 months of being buried in sand.",
        "Because ovoviviparous young are clones of the father that contain no maternal chromosomes.",
        "Because ovoviviparous animals only give birth inside saltwater estuaries."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "16_ovovivipary_birth_of_live_young",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies reliance on yolk nutrients rather than placenta", "marks": 1},
            {"criterion": "Explains internal hatching immediately prior to or during birth", "marks": 1}
        ],
        "hints": [
            "Do not be misled solely by the appearance of live birth.",
            "Ask: how did the embryo receive its food while developing inside the mother?",
            "Yolk nourishment without a placenta defines ovovivipary, even though live young emerge."
        ],
        "misconception_tags": ["live_birth_equals_vivipary_error", "placenta_assumption_myth"]
    }


def archetype_17_ovovivipary_taxonomic_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    correct_example = rng.choice([
        "Puff adder (Bitis arietans) and certain vipers",
        "Coelacanth (Latimeria chalumnae) and certain dogfish sharks",
        "Rinkhals (Hemachatus haemachatus) and spiny dogfish (Squalus acanthias)"
    ])
    
    question_text = (
        f"Which of the following vertebrate groups or species is a recognized South African South African National Curriculum Standards example "
        f"of OVOVIVIPAROUS reproduction?"
    )
    correct = correct_example
    distractors = [
        "African penguins (Spheniscus demersus) and ostriches",
        "Chacma baboons (Papio ursinus) and African elephants",
        "Nile crocodiles (Crocodylus niloticus) and sea turtles"
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "17_ovovivipary_taxonomic_examples",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies correct ovoviviparous taxon", "marks": 1},
            {"criterion": "Distinguishes from strictly oviparous and viviparous groups", "marks": 1}
        ],
        "hints": [
            "Penguins, crocodiles, and ostriches lay eggs in nests (ovipary).",
            "Baboons and elephants nourish young via a placenta (vivipary).",
            "Puff adders and certain sharks retain eggs internally and give birth to live young (ovovivipary)."
        ],
        "misconception_tags": ["taxonomic_misclassification", "reptile_uniform_ovipary_myth"]
    }


def archetype_18_ovovivipary_matrotrophy_absence_verification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"A developmental physiologist measures the initial dry organic mass of a freshly ovulated egg in an ovoviviparous "
        f"viper, and later measures the dry organic mass of the fully developed neonate at the moment of birth.\n\n"
        f"What empirical finding confirms that this species relies strictly on lecithotrophy (yolk nourishment) rather than "
        f"matrotrophy (placental nutrient transfer)?"
    )
    correct = "The dry organic mass of the neonate at birth is slightly less than the initial dry mass of the egg yolk, because some energy was dissipated as metabolic heat and CO2 during cellular respiration."
    distractors = [
        "The dry mass of the neonate increases by 500% due to continuous glucose pumped across an umbilical cord.",
        "The neonate has exactly zero mass because developing inside the mother turns the embryo weightless.",
        "The dry mass of the neonate equals the combined body mass of both adult parents."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "18_ovovivipary_matrotrophy_absence_verification",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies neonate dry mass is less than initial yolk mass", "marks": 1},
            {"criterion": "Explains difference due to metabolic respiration losses in a closed system", "marks": 1}
        ],
        "hints": [
            "In a closed egg system with no placenta, can new organic carbon enter from the mother?",
            "As the embryo grows, it burns some yolk fats and sugars for respiration, releasing CO2.",
            "Therefore, without maternal feeding, final dry mass is less than initial yolk dry mass."
        ],
        "misconception_tags": ["mass_increase_in_closed_egg_error", "matrotrophy_misunderstanding"]
    }


def archetype_19_ovovivipary_vs_ovipary_fecundity_and_energy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"While ovovivipary provides higher embryonic survival than ovipary, it imposes substantial physiological constraints "
        f"on the female.\n\n"
        f"Which ecological constraint limits the maximum clutch size of ovoviviparous vertebrates compared to oviparous species of similar body size?"
    )
    correct = "Physical volume and mass limitations of the maternal body cavity restrict the number of large, yolk-rich eggs that can be carried without severely impairing female locomotion and foraging."
    distractors = [
        "Ovoviviparous females lack mitochondria and cannot produce ATP once pregnant.",
        "Internal eggs absorb atmospheric helium which causes the female to float away into the clouds.",
        "Ovoviviparous species are biologically incapable of having more than 1 chromosome per cell."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "19_ovovivipary_vs_ovipary_fecundity_and_energy",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies maternal abdominal volume/mass constraint", "marks": 1},
            {"criterion": "Recognizes impact on maternal mobility and predation risk", "marks": 1}
        ],
        "hints": [
            "A mother carrying 30 large yolky eggs inside her body moves much slower than an unburdened female.",
            "Internal space is limited inside an abdominal cavity.",
            "Physical carrying capacity limits clutch size in live-bearing females."
        ],
        "misconception_tags": ["unlimited_internal_space_myth", "clutch_size_equivalence_error"]
    }


def archetype_20_vivipary_definition_placental_connection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Which statement provides the definitive scientific characterization of VIVIPARY in vertebrate biology?"
    )
    correct = "Fertilisation is internal; embryos develop inside the maternal uterus and receive continuous nutritional and respiratory support directly from maternal blood via a placenta, culminating in live birth."
    distractors = [
        "Fertilisation is external; embryos develop inside a calcareous egg laid in a nest and incubated by maternal body heat.",
        "Fertilisation is internal; embryos develop inside eggs retained in the oviduct and are nourished solely by egg yolk.",
        "Fertilisation is external; male vertebrates carry developing zygotes inside their stomach until vomiting them as adults."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "20_vivipary_definition_placental_connection",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Internal fertilisation and uterine development", "marks": 1},
            {"criterion": "Continuous nourishment via maternal placenta with live birth", "marks": 1}
        ],
        "hints": [
            "What organ connects the fetus to the maternal uterine wall?",
            "Nutrition in vivipary comes continuously from the mother's blood via the placenta.",
            "Vivipary features internal development, placental nourishment, and live birth."
        ],
        "misconception_tags": ["vivipary_yolk_only_myth", "external_vivipary_confusion"]
    }


def archetype_21_placental_microcirculation_and_exchange(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    substance_pair = rng.choice([
        ("oxygen, glucose, and amino acids", "carbon dioxide and urea"),
        ("nutrients, maternal antibodies, and oxygen", "metabolic nitrogenous wastes and CO2")
    ])
    nutrients, wastes = substance_pair
    
    question_text = (
        f"In placental viviparity, the placenta acts as a selective physiological interface between maternal and foetal circulations.\n\n"
        f"How does substance transfer occur across the placental barrier, and why is direct mixing of maternal and foetal blood prevented?"
    )
    correct = f"Transfer of {nutrients} to the fetus and {wastes} to the mother occurs via diffusion across thin capillary membranes without blood mixing, preventing lethal immune rejection and pressure damage."
    distractors = [
        "Maternal arteries fuse directly into foetal veins with wide open holes that allow total blood volume pooling.",
        "The placenta converts all foetal wastes into pure gold crystals deposited harmlessly in the uterine muscle.",
        "Foetal blood circulates directly through the mother's brain to control her food cravings."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "21_placental_microcirculation_and_exchange",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies diffusional exchange of gases, nutrients, and wastes", "marks": 1},
            {"criterion": "Explains separation prevents immune attack / agglutination", "marks": 1}
        ],
        "hints": [
            "Maternal and fetal blood types may be different (e.g. Rh incompatibility or ABO mismatch).",
            "If their blood mixed directly, immune antibodies would agglutinate fetal red blood cells.",
            "Diffusion across placental capillary membranes permits exchange without mixing."
        ],
        "misconception_tags": ["blood_mixing_in_placenta_error", "active_pumping_artery_fusion_myth"]
    }


def archetype_22_vivipary_maximum_maternal_energetic_investment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    mammal_species = rng.choice(["African elephant (Loxodonta africana)", "Southern right whale (Eubalaena australis)", "Chacma baboon (Papio ursinus)"])
    
    question_text = (
        f"Viviparous placental reproduction in large mammals such as the {mammal_species} involves the highest pre-natal and "
        f"post-natal maternal energetic investment in the animal kingdom.\n\n"
        f"Which combination of physiological processes accounts for this massive maternal energy demand?"
    )
    correct = "Prolonged gestation supplying all fetal nutrients and oxygen through the placenta, followed by lactation (milk synthesis) and extended protective care."
    distractors = [
        "Laying thousands of thick-shelled eggs in high trees and defending them from eagles for 10 years.",
        "Building floating limestone nests across open ocean currents using coral reef fragments.",
        "Undergoing complete cellular autolysis where the mother disintegrates to feed the blastocyst."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "22_vivipary_maximum_maternal_energetic_investment",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies prolonged gestation and placental metabolic supply", "marks": 1},
            {"criterion": "Identifies lactation and extended parental care post-partum", "marks": 1}
        ],
        "hints": [
            "Think about how a mammalian mother supports her offspring before birth and after birth.",
            "Gestation demands continuous calories; lactation is even more energetically demanding.",
            "Extended gestation plus lactation equals massive maternal energy investment."
        ],
        "misconception_tags": ["vivipary_low_cost_myth", "egg_laying_mammal_confusion"]
    }


def archetype_23_vivipary_survival_rate_and_litter_size(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    litter_size = rng.choice(["1 offspring per gestation", "1 or 2 calves every 3 to 4 years"])
    
    question_text = (
        f"Large viviparous mammals typically produce only {litter_size}.\n\n"
        f"How does vivipary successfully maintain viable population numbers despite such remarkably low litter sizes?"
    )
    correct = "The high degree of pre-natal protection inside the uterus combined with intensive post-natal parental care results in an exceptionally high juvenile survival rate."
    distractors = [
        "Offspring produced by vivipary are biologically immortal and never die of predation, disease, or old age.",
        "Every single mammalian offspring undergoes rapid mitosis into 20 mature adults within its first week.",
        "Low litter size is an evolutionary defect that will drive all viviparous mammals to extinction within a decade."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "23_vivipary_survival_rate_and_litter_size",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_parental_care_vs_fecundity_graph_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies high juvenile survival rate", "marks": 1},
            {"criterion": "Connects uterine protection and parental care to low mortality", "marks": 1}
        ],
        "hints": [
            "Remember the trade-off: quality versus quantity.",
            "Producing few offspring allows parents to invest maximum energy into the survival of each one.",
            "High juvenile survival rate compensates for low fecundity."
        ],
        "misconception_tags": ["low_fecundity_extinction_fallacy", "immortal_offspring_myth"]
    }


def archetype_24_comparative_reproduction_modes_matrix(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    focus_feature = rng.choice([
        ("Nutrition Source", "Ovipary: Yolk only | Ovovivipary: Yolk only | Vivipary: Mother via placenta"),
        ("Site of Embryonic Development", "Ovipary: External to mother | Ovovivipary: Internal within mother | Vivipary: Internal within uterus"),
        ("Presence of Placenta", "Ovipary: None | Ovovivipary: None | Vivipary: Present and functional")
    ])
    feature_name, correct_row = focus_feature
    
    question_text = (
        f"Consider the systematic comparative matrix evaluating the three modes of vertebrate reproduction: "
        f"Ovipary, Ovovivipary, and Vivipary.\n\n"
        f"Which entry correctly tabulates the distinction for '{feature_name}'?"
    )
    correct = correct_row
    distractors = [
        f"Ovipary: Mother via placenta | Ovovivipary: Mother via placenta | Vivipary: Yolk only",
        f"Ovipary: Atmospheric nitrogen | Ovovivipary: Synthetic formula | Vivipary: River water",
        f"Ovipary: Yolk only | Ovovivipary: Mother via placenta | Vivipary: Yolk only"
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "24_comparative_reproduction_modes_matrix",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Accurate comparative tabulation across all 3 modes", "marks": 1},
            {"criterion": "Distinguishes nutrient and anatomical sites correctly", "marks": 1}
        ],
        "hints": [
            "In both ovipary and ovovivipary, the embryo eats egg yolk.",
            "Only vivipary features a maternal placenta delivering nutrients.",
            f"Review the distinction for {feature_name} across the 3 modes."
        ],
        "misconception_tags": ["matrix_confusion_error", "placenta_in_ovovivipary_myth"]
    }


def archetype_25_evolutionary_radiation_vertebrate_modes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    
    question_text = (
        f"Vertebrate evolution from ancestral aquatic agnathans to terrestrial amniotes demonstrates a macroevolutionary "
        f"trajectory in reproductive strategies.\n\n"
        f"Which evolutionary sequence correctly illustrates the progressive transition towards reproductive independence from water bodies?"
    )
    correct = "External fertilisation with jelly-coated eggs (fish/frogs) -> Internal fertilisation with cleidoic shelled eggs (reptiles/birds) -> Internal fertilisation with placental intrauterine gestation (eutherian mammals)."
    distractors = [
        "Placental vivipary (mammals) -> Shelled eggs on land (birds) -> External water spawning (fish).",
        "Internal gestation (whales) -> Underground pollination (flowering plants) -> Spore dispersal (mosses).",
        "Ovovivipary in sharks -> Complete absence of reproduction -> Budding in adult reptiles."
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    
    return {
        "subskill_id": "25_evolutionary_radiation_vertebrate_modes",
        "term": 2,
        "caps_weight_percent": 8,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_reproduction_modes_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies evolutionary sequence from aquatic spawning to terrestrial amniotes to placental mammals", "marks": 1},
            {"criterion": "Links progression to increasing independence from environmental water", "marks": 1}
        ],
        "hints": [
            "Vertebrate life began in water and later colonized dry land.",
            "External water-bound fertilisation came first; shelled eggs came next; placental gestation evolved in mammals.",
            "From aquatic spawning to terrestrial shelled eggs to placental intrauterine gestation."
        ],
        "misconception_tags": ["reversed_evolution_myth", "teleological_ladder_misconception"]
    }
