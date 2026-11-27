"""
Subskill Archetypes 26 to 50 for Grade 12 Life Sciences:
Topic: 'Human evolution' (Term 3).

Covers:
  - 26–36: Chronospecies in the hominin fossil record:
           Ardipithecus ramidus, Australopithecus afarensis (Lucy/Laetoli),
           Au. africanus (Taung Child, Mrs Ples, Little Foot), Au. sediba (Karabo),
           Homo habilis, Homo erectus, Homo neanderthalensis, Homo naledi, Homo sapiens
  - 37–42: Significant fossil sites: Cradle of Humankind (Sterkfontein, Swartkrans, Kromdraai, Malapa, Rising Star),
           Florisbad, Klasies River Mouth, Blombos Cave, East African Rift Valley
  - 43–50: Evolutionary models & genetic evidence:
           'Out of Africa' hypothesis vs Multiregional model, mitochondrial DNA (mtDNA) molecular clock,
           Y-chromosome DNA, African genetic diversity & founder bottlenecks,
           stone tool cultures (Oldowan to Microlith), phylogenetic cladograms, radiometric dating
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls12_human_evolution_common import (
    build_out_of_africa_migration_svg,
    build_pelvic_girdle_comparison_svg,
    build_phylogenetic_tree_svg,
    build_skull_comparison_svg,
    build_tool_culture_progression_svg,
)


def archetype_26_genus_ardipithecus_ramidus_traits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fossil_fact = rng.choice([
        ("geological age and provenance", "~4.4 million years old, recovered from the Middle Awash river valley in the Afar Depression of Ethiopia by Tim White and colleagues"),
        ("locomotor mosaic", "facultative biped on the ground (anterior foramen magnum and rigid lateral foot) while retaining an opposable grasping hallux and flexible wrists for arboreal quadrupedalism"),
        ("cranial and dental traits", "small cranial capacity (~300–350 cm³) comparable to female chimpanzees, with blunt, reduced canines indicating diminished male-male physical aggression"),
    ])
    focus, detail = fossil_fact

    question_text = (
        f"Fossils of *Ardipithecus ramidus* ('Ardi') provide fundamental insights into early hominin morphology shortly "
        f"after divergence from the common ancestor shared with chimpanzees.\n\n"
        f"Which statement correctly details the '{focus}' of *Ardipithecus ramidus*?"
    )
    correct = f"*Ardipithecus ramidus* ({focus}): {detail}."
    distractors = [
        f"*Ardipithecus ramidus* ({focus}): Excavated from glacial permafrost in northern Siberia dating to 20 000 years ago.",
        f"*Ardipithecus ramidus* ({focus}): Possessed an immense brain of 1500 cm³ and manufactured bronze agricultural tools.",
        f"*Ardipithecus ramidus* ({focus}): Exhibited obligate quadrupedalism with hooves and complete absence of upper limb mobility."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_genus_ardipithecus_ramidus_traits",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies characteristics of Ardipithecus ramidus: {focus}", "marks": 2}
        ],
        "hints": [
            "Ardipithecus ramidus lived ~4.4 million years ago in Ethiopia.",
            "It was a facultative biped with a small brain (~300–350 cm³) and grasping big toe.",
            f"Review the facts for {focus}."
        ],
        "misconception_tags": ["ardipithecus_tool_use_myth", "ardipithecus_obligate_biped_confusion"]
    }


def archetype_27_australopithecus_afarensis_lucy_and_laetoli(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fossil_discovery = rng.choice([
        ("Fossil specimen AL 288-1 ('Lucy')", "Discovered in Hadar, Ethiopia by Donald Johanson in 1974; ~3.2 million years old, ~40% complete adult female skeleton exhibiting bipedal pelvis and femur valgus angle"),
        ("Laetoli fossil footprints", "Discovered in Laetoli, Tanzania by Mary Leakey in 1978; ~3.6 million years old volcanic ash trackways preserving clear bipedal stride with non-opposable hallux and longitudinal arch"),
        ("Morphological anatomy of Au. afarensis", "Cranial capacity ~380–500 cm³, pronounced facial prognathism and brow ridges, combined with human-like pelvic basin and curved fingers indicating residual arboreal capability"),
    ])
    discovery_name, discovery_details = fossil_discovery

    question_text = (
        f"The chronospecies *Australopithecus afarensis* (3.9–2.9 Ma) provides conclusive evidence of habitual bipedalism "
        f"predating significant brain enlargement.\n\n"
        f"Which option accurately characterizes '{discovery_name}'?"
    )
    correct = f"{discovery_name}: {discovery_details}."
    distractors = [
        f"{discovery_name}: Proved that early hominins communicated exclusively in written hieroglyphics.",
        f"{discovery_name}: Represented an extinct aquatic reptile discovered in marine limestone deposits.",
        f"{discovery_name}: Showed that bipedalism did not evolve until after the human brain expanded beyond 1200 cm³."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_australopithecus_afarensis_lucy_and_laetoli",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies significance of {discovery_name}", "marks": 2}
        ],
        "hints": [
            "Lucy (AL 288-1) was discovered at Hadar by Johanson; Laetoli footprints by Mary Leakey in Tanzania.",
            "They prove that walking upright evolved MILLIONS of years before large brains developed.",
            f"Review the discovery details for {discovery_name}."
        ],
        "misconception_tags": ["brain_first_evolutionary_myth", "lucy_species_misidentification"]
    }


def archetype_28_australopithecus_africanus_taung_child(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    taung_aspect = rng.choice([
        ("Discovery and historical significance", "Discovered in 1924 by Raymond Dart at the Buxton Limeworks near Taung in the North West province of South Africa; first early hominin fossil found in Africa"),
        ("Anatomical evidence for bipedalism", "The foramen magnum was situated forward beneath the base of the cranium (anterior position), demonstrating upright bipedal posture despite an ape-sized juvenile brain (~405 cm³)"),
        ("Dentition characteristics", "Small non-projecting canines without diastema and rounded dental arcade, distinct from juvenile chimpanzees of equivalent developmental age (~3–4 years old)"),
    ])
    aspect, description = taung_aspect

    question_text = (
        f"The discovery of the Taung Child cranium challenged prevailing Eurocentric scientific paradigms regarding human origins.\n\n"
        f"Which statement correctly details the '{aspect}' of *Australopithecus africanus* (Taung Child)?"
    )
    correct = f"Taung Child ({aspect}): {description}."
    distractors = [
        f"Taung Child ({aspect}): Discovered by Charles Darwin on the Galapagos Islands inside a volcanic caldera.",
        f"Taung Child ({aspect}): Contained iron surgical implants indicating advanced metallurgy 3 million years ago.",
        f"Taung Child ({aspect}): Had a posterior foramen magnum proving it walked on four knuckles like a baboon."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_australopithecus_africanus_taung_child",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Raymond Dart, 1924 discovery in South Africa", "marks": 1},
            {"criterion": "Explains anterior foramen magnum proving bipedalism with ape-sized brain", "marks": 1}
        ],
        "hints": [
            "Taung Child was discovered in 1924 by Raymond Dart in South Africa.",
            "The key feature was its forward foramen magnum, proving upright bipedalism before brain expansion.",
            f"Review {aspect}."
        ],
        "misconception_tags": ["taung_child_adult_myth", "taung_quadrupedal_misconception"]
    }


def archetype_29_australopithecus_africanus_mrs_ples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    mrs_ples_trait = rng.choice([
        ("Cranium classification and age", "Specimen Sts 5, discovered at Sterkfontein Caves by Robert Broom and John Robinson in 1947; dated to approximately 2.5–2.1 million years ago"),
        ("Skeletal features of adult cranium", "Intact cranium lacking teeth; cranial capacity ~485 cm³, pronounced facial prognathism, absence of a sagittal crest (confirming gracile rather than robust australopithecine)"),
        ("Taxonomic confirmation", "Provided incontrovertible adult cranial evidence supporting Raymond Dart's assertion that *Australopithecus africanus* was a true hominin upright ancestor, not an aberrant ape"),
    ])
    focus, explanation = mrs_ples_trait

    question_text = (
        f"The iconic fossil cranium known as 'Mrs Ples' (Sts 5) is one of South Africa's most renowned palaeontological treasures.\n\n"
        f"Which option accurately explains the '{focus}'?"
    )
    correct = f"Mrs Ples ({focus}): {explanation}."
    distractors = [
        f"Mrs Ples ({focus}): Discovered in a coal mine in England and determined to be an intentional hoax.",
        f"Mrs Ples ({focus}): Proved to be a modern human child who lived in the 19th century.",
        f"Mrs Ples ({focus}): Possessed a 1600 cm³ braincase and was found with iron spears."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_australopithecus_africanus_mrs_ples",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Robert Broom, 1947 Sterkfontein Caves discovery of Sts 5", "marks": 1},
            {"criterion": "Describes adult Au. africanus cranial features (~485 cm³, gracile, bipedal)", "marks": 1}
        ],
        "hints": [
            "Mrs Ples (Sts 5) was found at Sterkfontein by Robert Broom in 1947.",
            "It is an adult Australopithecus africanus cranium (~485 cm³, gracile).",
            f"Review the facts for {focus}."
        ],
        "misconception_tags": ["mrs_ples_homo_sapiens_myth", "broom_dart_attribution_confusion"]
    }


def archetype_30_australopithecus_africanus_little_foot(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    little_foot_info = rng.choice([
        ("Excavation and completeness", "Specimen StW 573, discovered in Member 2 of Sterkfontein Caves by Ron Clarke; ~3.67 million years old, >90% complete articulated skeleton excavated over two decades"),
        ("Biomechanical significance of skeleton", "Demonstrates fully upright bipedal stride on the ground while retaining divergent first toe mobility and robust arms for climbing trees"),
        ("Stratigraphic antiquity", "Dating to ~3.67 Ma establishes that early hominins inhabited South Africa simultaneously with *Au. afarensis* in East Africa"),
    ])
    topic, detail = little_foot_info

    question_text = (
        f"The excavation of 'Little Foot' (StW 573) at Sterkfontein represents one of the most complete early hominin "
        f"skeletons ever discovered.\n\n"
        f"Which statement correctly details the '{topic}' of Little Foot?"
    )
    correct = f"Little Foot ({topic}): {detail}."
    distractors = [
        f"Little Foot ({topic}): Represents an isolated fossilized footprint with zero preserved skeletal bones.",
        f"Little Foot ({topic}): Was discovered floating in a modern dam near Durban in 2020.",
        f"Little Foot ({topic}): Showed that early hominins possessed four legs and a long prehensile tail."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_australopithecus_africanus_little_foot",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pelvic_girdle_comparison_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Ron Clarke discovery of StW 573 (>90% complete skeleton) at Sterkfontein", "marks": 1},
            {"criterion": "Explains bipedalism with climbing adaptations and ~3.67 Ma age", "marks": 1}
        ],
        "hints": [
            "Little Foot (StW 573) was found by Ron Clarke at Sterkfontein.",
            "It is a virtually complete skeleton dated to ~3.67 Ma.",
            f"Review {topic}."
        ],
        "misconception_tags": ["little_foot_footprint_confusion", "sterkfontein_stratigraphy_error"]
    }


def archetype_31_australopithecus_sediba_malapa_fossil(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sediba_trait = rng.choice([
        ("Discovery and age", "Discovered in 2008 by Lee Berger and his son Matthew at Malapa Cave in the Cradle of Humankind; precisely dated by uranium-lead (U-Pb) to 1.98 million years ago"),
        ("Anatomical mosaic transitional nature", "Combines primitive australopith traits (small cranial capacity ~420–440 cm³, long arms) with derived Homo-like traits (broad pelvic basin, reduced teeth, precision grip hand with long thumb)"),
        ("Evolutionary candidacy", "Proposed as a transitional fossil demonstrating how the genus *Homo* may have evolved from an australopithecine ancestor in Southern Africa"),
    ])
    focus, narrative = sediba_trait

    question_text = (
        f"*Australopithecus sediba* specimens (MH1 'Karabo' and MH2) exhibit a striking mosaic of ancestral and derived characters.\n\n"
        f"Which option accurately explains the '{focus}' of *Australopithecus sediba*?"
    )
    correct = f"*Australopithecus sediba* ({focus}): {narrative}."
    distractors = [
        f"*Australopithecus sediba* ({focus}): Discovered in Australia inside a Cretaceous amber deposit.",
        f"*Australopithecus sediba* ({focus}): Proved that hominins evolved directly from marine whales in the Pacific Ocean.",
        f"*Australopithecus sediba* ({focus}): Possessed an immense brain of 1800 cm³ and lived exclusively in cold subterranean glaciers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_australopithecus_sediba_malapa_fossil",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Lee Berger 2008 Malapa discovery (1.98 Ma)", "marks": 1},
            {"criterion": "Describes mosaic anatomy: australopith brain with Homo-like hand and pelvis", "marks": 1}
        ],
        "hints": [
            "Au. sediba (Karabo) was discovered at Malapa Cave in 2008 by Lee Berger.",
            "It has a mosaic of australopithecine (small brain) and Homo (modern pelvis, hand) features.",
            "Contrast the australopith cranial traits with the derived Homo hand and pelvic features."
        ],
        "misconception_tags": ["sediba_homo_sapiens_synonym_myth", "mosaic_evolution_misconception"]
    }


def archetype_32_homo_habilis_handy_man_and_oldowan_tools(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    habilis_aspect = rng.choice([
        ("Morphological transition", "Cranial capacity ~600–750 cm³ (representing a ~50% expansion over Australopithecus), reduced facial prognathism, smaller molars, and prominent Broca's area impression on endocasts"),
        ("Technological innovation (Oldowan culture)", "First hominin recognized for systematic manufacture of stone tools (Mode 1: pebble choppers with sharp flake edges used for marrow extraction and butchery)"),
        ("Geological timeframe and provenance", "Lived ~2.3 to 1.4 million years ago in East and Southern Africa, first discovered by Louis and Mary Leakey at Olduvai Gorge, Tanzania"),
    ])
    topic, detail = habilis_aspect

    question_text = (
        f"The emergence of *Homo habilis* ('Handy Man') marks a defining morphological and behavioral threshold in human evolution.\n\n"
        f"Which statement accurately characterizes the '{topic}' of *Homo habilis*?"
    )
    correct = f"*Homo habilis* ({topic}): {detail}."
    distractors = [
        f"*Homo habilis* ({topic}): Manufactured iron cannons and sailed wooden galleons across the Atlantic.",
        f"*Homo habilis* ({topic}): Possessed zero tool culture and survived purely on photosynthetic skin pigments.",
        f"*Homo habilis* ({topic}): Had a brain smaller than a squirrel and lacked opposable thumbs."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_homo_habilis_handy_man_and_oldowan_tools",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_tool_culture_progression_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Homo habilis as 'Handy Man', maker of Oldowan stone tools", "marks": 1},
            {"criterion": "Notes brain expansion to ~600–750 cm³ and reduced prognathism", "marks": 1}
        ],
        "hints": [
            "Homo habilis = 'Handy Man' discovered at Olduvai Gorge.",
            "Associated with Oldowan pebble choppers (Mode 1) and brain size ~650 cm³.",
            f"Review {topic}."
        ],
        "misconception_tags": ["acheulean_tools_by_habilis_myth", "habilis_fire_control_error"]
    }


def archetype_33_homo_erectus_migration_and_fire_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    erectus_milestone = rng.choice([
        ("Dispersal out of Africa", "First hominin species to expand out of Africa into Eurasia (Georgia/Dmanisi, China/Peking Man, Indonesia/Java Man) ~1.8 million years ago"),
        ("Mastery of fire & cooking", "First hominin to harness and control fire for warmth, predator deterrence, and cooking food (which detoxified tubers, softened meat, and increased caloric yield)"),
        ("Acheulean tool technology (Mode 2)", "Manufactured bifacial teardrop handaxes, cleavers, and picks through symmetrical flaking, requiring foresight, planning, and mental templates"),
        ("Anatomy & Turkana Boy (KNM-WT 15000)", "Cranial capacity ~900–1100 cm³, tall linear body proportions (adapted for thermoregulation in hot open plains), obligate striding biped"),
    ])
    milestone, explanation = erectus_milestone

    question_text = (
        f"*Homo erectus* was a highly successful, widely dispersed hominin that lived from ~1.8 million to ~140 000 years ago.\n\n"
        f"Which option accurately details the evolutionary milestone of '{milestone}' in *Homo erectus*?"
    )
    correct = f"*Homo erectus* ({milestone}): {explanation}."
    distractors = [
        f"*Homo erectus* ({milestone}): Lived exclusively in deep underground caves and lost vision entirely.",
        f"*Homo erectus* ({milestone}): Constructed nuclear power stations across ancient Australia.",
        f"*Homo erectus* ({milestone}): Was incapable of walking upright and crawled using knuckle pads."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_homo_erectus_migration_and_fire_control",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_tool_culture_progression_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies {milestone} in Homo erectus", "marks": 1},
            {"criterion": "Relates Acheulean tools, fire control, and migration out of Africa", "marks": 1}
        ],
        "hints": [
            "Homo erectus: Acheulean handaxes, first to control fire, first to leave Africa.",
            "Brain capacity ~900–1100 cm³; Turkana Boy skeleton showed modern body proportions.",
            f"Review {milestone}."
        ],
        "misconception_tags": ["erectus_oldowan_confusion", "sapiens_first_out_of_africa_myth"]
    }


def archetype_34_homo_neanderthalensis_cold_adaptations_and_culture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    neanderthal_trait = rng.choice([
        ("Morphological cold adaptations", "Robust, stocky, barrel-chested build with shortened distal limbs (conforming to Bergmann's and Allen's rules to conserve heat), large projecting midface, and broad nasal aperture to warm glacial air"),
        ("Cranial morphology & brain capacity", "Large braincase (~1400–1500 cm³, on average larger than modern humans), low elongated vault, prominent supraorbital torus, projecting occipital bun, and absent chin"),
        ("Culture & Mousterian technology (Mode 3)", "Produced complex Levallois prepared-core flake tools, hafted stone points onto thrusting spears, wore animal hides, buried their dead, and interbred with migrating modern humans"),
    ])
    topic, context = neanderthal_trait

    question_text = (
        f"*Homo neanderthalensis* inhabited Europe and western Asia throughout the Ice Age until becoming extinct ~40 000 years ago.\n\n"
        f"Which statement correctly details the '{topic}' of Neanderthals?"
    )
    correct = f"*Homo neanderthalensis* ({topic}): {context}."
    distractors = [
        f"*Homo neanderthalensis* ({topic}): Possessed a microscopic brain of 200 cm³ and crawled on all fours.",
        f"*Homo neanderthalensis* ({topic}): Migrated across the Pacific Ocean in bronze steamships.",
        f"*Homo neanderthalensis* ({topic}): Had zero genetic interaction with modern humans and lacked any tool culture."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_homo_neanderthalensis_cold_adaptations_and_culture",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_tool_culture_progression_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies features of Homo neanderthalensis: {topic}", "marks": 2}
        ],
        "hints": [
            "Neanderthals lived in cold Ice Age Europe (~400–40 ka).",
            "Big brain (~1450 cm³), stocky body, occipital bun, no chin, Mousterian tools, buried their dead.",
            f"Review {topic}."
        ],
        "misconception_tags": ["neanderthal_inferior_brain_size_myth", "neanderthal_ancestor_of_all_humans_myth"]
    }


def archetype_35_homo_naledi_rising_star_cave(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    naledi_feature = rng.choice([
        ("Discovery and excavation in Cradle of Humankind", "Discovered in 2013 by Lee Berger's team in the Dinaledi and Lesedi Chambers of the Rising Star cave system, yielding >1500 fossil hominin elements"),
        ("Anatomical paradox of primitive and modern traits", "Small braincase (~465–560 cm³) and curved climbing phalanges combined with modern human-like wrists, hands for tool manipulation, and obligate bipedal feet"),
        ("Late Middle Pleistocene chronological age", "Dated to ~236 000–335 000 years ago, demonstrating that a small-brained hominin species coexisted in Africa alongside emerging anatomically modern *Homo sapiens*"),
        ("Debate over deliberate body deposition", "Fossils were found deep within nearly inaccessible subterranean chambers with no carnivore gnawing or sediment washing, sparking ongoing debate regarding intentional mortuary disposal"),
    ])
    aspect, detail = naledi_feature

    question_text = (
        f"*Homo naledi* discoveries in the Cradle of Humankind revolutionized perspectives on hominin diversity.\n\n"
        f"Which statement correctly describes the '{aspect}'?"
    )
    correct = f"*Homo naledi* ({aspect}): {detail}."
    distractors = [
        f"*Homo naledi* ({aspect}): Discovered inside an offshore volcanic trench 5000 meters below sea level.",
        f"*Homo naledi* ({aspect}): Dated to 50 million years ago, proving hominins lived alongside dinosaurs.",
        f"*Homo naledi* ({aspect}): Possessed wings and compound eyes like giant insects."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_homo_naledi_rising_star_cave",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Lee Berger discovery in Rising Star Cave (~236–335 ka)", "marks": 1},
            {"criterion": "Describes small brain with modern hands/feet and debate on body disposal", "marks": 1}
        ],
        "hints": [
            "Homo naledi was found in Rising Star Cave by Lee Berger.",
            "It has a small brain (~500 cm³) but lived surprisingly recently (~236–335 ka) alongside early humans.",
            f"Review {aspect}."
        ],
        "misconception_tags": ["naledi_australopithecus_synonym_myth", "naledi_antiquity_error"]
    }


def archetype_36_homo_sapiens_anatomical_modernity_and_symbolism(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sapiens_attribute = rng.choice([
        ("Anatomical autapomorphies", "High vertical forehead, globular cranial vault (~1350–1450 cm³), smooth brow ridges, prominent chin (mental protuberance), and gracile skeleton with reduced dentition"),
        ("Symbolic material culture and art", "Production of abstract engraved ochre plaques (Blombos Cave), pierced shell necklaces, bone awls, microlithic bladelets, and representational cave paintings"),
        ("Chronological emergence in Africa", "Earliest transitional fossils emerge in Africa ~300 000 years ago (Jebel Irhoud, Morocco) and ~200 000 years ago (Omo Kibish and Herto, Ethiopia; Florisbad and Klasies River, South Africa)"),
    ])
    focus, description = sapiens_attribute

    question_text = (
        f"Anatomically modern humans (*Homo sapiens*) are characterized by a unique combination of skeletal and cognitive milestones.\n\n"
        f"Which option accurately explains the '{focus}' of *Homo sapiens*?"
    )
    correct = f"*Homo sapiens* ({focus}): {description}."
    distractors = [
        f"*Homo sapiens* ({focus}): Possessed four pairs of mammary glands and external claws instead of flat nails.",
        f"*Homo sapiens* ({focus}): First appeared in Antarctica 10 million years ago before migrating to the tropics.",
        f"*Homo sapiens* ({focus}): Completely lacked any form of symbolic thought or stone tool technologies."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_homo_sapiens_anatomical_modernity_and_symbolism",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_skull_comparison_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies characteristics of modern Homo sapiens: {focus}", "marks": 2}
        ],
        "hints": [
            "Modern humans evolved in Africa ~200–300 ka.",
            "Key features: high vertical forehead, chin, globular braincase (~1400 cm³), symbolic art.",
            f"Review {focus}."
        ],
        "misconception_tags": ["multiregional_sapiens_origin_myth", "ochre_engraving_age_error"]
    }


def archetype_37_cradle_of_humankind_geological_formation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    geo_feature = rng.choice([
        ("UNESCO World Heritage status", "Declared in 1999 due to possessing the world's richest concentration of early hominin fossils, spanning Gauteng and North West provinces"),
        ("Karst cavern formation process", "Precambrian dolomitic limestone dissolved by acidic groundwater forming subterranean cavern systems, sinkholes, and shafts"),
        ("Fossil preservation in breccia", "Hominin bones and sediment accumulated in deep shafts, where dripping water deposited calcium carbonate cement, turning the mixture into hardened fossil-bearing breccia rock"),
    ])
    topic, explanation = geo_feature

    question_text = (
        f"The Cradle of Humankind in South Africa preserves a peerless geological record of Plio-Pleistocene hominin evolution.\n\n"
        f"Which statement correctly explains the '{topic}'?"
    )
    correct = f"Cradle of Humankind ({topic}): {explanation}."
    distractors = [
        f"Cradle of Humankind ({topic}): Formed by recent volcanic basalt lava flows that melted all organic matter.",
        f"Cradle of Humankind ({topic}): Located under modern ice glaciers at the South Pole.",
        f"Cradle of Humankind ({topic}): An artificial museum quarry created in 1980 with plastic replicas."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_cradle_of_humankind_geological_formation",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains {topic} in the Cradle of Humankind", "marks": 2}
        ],
        "hints": [
            "Cradle of Humankind: dolomitic limestone caves, calcium carbonate cement forming breccia rock.",
            "UNESCO World Heritage Site located in Gauteng and North West.",
            f"Review {topic}."
        ],
        "misconception_tags": ["volcanic_breccia_myth", "cradle_geology_error"]
    }


def archetype_38_sterkfontein_caves_discoveries_and_scientists(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    discovery_duo = rng.choice([
        ("Robert Broom & John Robinson (1947)", "Excavated 'Mrs Ples' (Sts 5) from Member 4 breccia, confirming Australopithecus was an upright hominin"),
        ("Ron Clarke & Stephen Motsumi (1994–1997)", "Discovered 'Little Foot' (StW 573) in Member 2 breccia, uncovering the most complete early hominin skeleton known"),
        ("Phillip Tobias & Alun Hughes", "Conducted systematic scientific excavations over three decades, recovering thousands of hominin, faunal, and lithic specimens"),
    ])
    scientists, work = discovery_duo

    question_text = (
        f"Sterkfontein Caves is arguably the most productive single early hominin fossil site on Earth.\n\n"
        f"Which entry correctly pairs the research team '{scientists}' with their historic breakthrough at Sterkfontein?"
    )
    correct = f"{scientists}: {work}."
    distractors = [
        f"{scientists}: Discovered live Neanderthals hibernating inside an underground gold vault.",
        f"{scientists}: Discovered the first fossilized dinosaur egg laid by a mammal.",
        f"{scientists}: Built the first modern computer inside a subterranean cave."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_sterkfontein_caves_discoveries_and_scientists",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies discovery made by {scientists} at Sterkfontein", "marks": 2}
        ],
        "hints": [
            "Broom discovered Mrs Ples (1947); Clarke discovered Little Foot; Tobias led decades of research.",
            "Sterkfontein has yielded hundreds of Australopithecus africanus specimens.",
            f"Match {scientists} to their discovery."
        ],
        "misconception_tags": ["sterkfontein_scientist_confusion", "little_foot_broom_attribution_myth"]
    }


def archetype_39_swartkrans_and_kromdraai_robust_paranthropus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    robust_info = rng.choice([
        ("Swartkrans Cave discoveries", "Yielded hundreds of *Paranthropus robustus* specimens alongside early *Homo erectus*, plus some of the earliest evidence of controlled bone tool use and fire in the world"),
        ("Kromdraai discovery by Robert Broom", "The type site of *Paranthropus robustus* (TM 1517), identified in 1938 based on a palate and jaw found by schoolboy Gert Terblanche"),
        ("Masticatory adaptations of Paranthropus", "Massive molar and premolar teeth ('megadontia') with thick enamel, sagittal crest in males, flaring zygomatic arches, and heavy jaw adapted for grinding hard seeds, nuts, and fibrous vegetation"),
    ])
    topic, facts = robust_info

    question_text = (
        f"The nearby sites of Swartkrans and Kromdraai shed crucial light on robust australopithecines (*Paranthropus robustus*).\n\n"
        f"Which statement accurately details '{topic}'?"
    )
    correct = f"{topic}: {facts}."
    distractors = [
        f"{topic}: Proved *Paranthropus* was a giant carnivorous carnivore that hunted mammoths with bows and arrows.",
        f"{topic}: Demonstrated that *Paranthropus* was the direct ancestor of modern chimpanzees.",
        f"{topic}: Showed that *Paranthropus* lacked any teeth and swallowed stones like birds."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_swartkrans_and_kromdraai_robust_paranthropus",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies significance of {topic}", "marks": 2}
        ],
        "hints": [
            "Paranthropus robustus: huge grinding molars (megadontia), sagittal crest, thick enamel.",
            "Kromdraai was found by Broom/Terblanche (1938); Swartkrans showed Paranthropus coexisting with early Homo.",
            f"Review {topic}."
        ],
        "misconception_tags": ["paranthropus_direct_ancestor_myth", "swartkrans_carnivore_myth"]
    }


def archetype_40_florisbad_and_klasies_river_mouth_sites(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    site_info = rng.choice([
        ("Florisbad cranial fossil (Free State)", "Archaic *Homo sapiens* cranium dated to ~260 000 years ago, representing an early transitional stage showing facial flatness and expanding braincase in Southern Africa"),
        ("Klasies River Mouth caves (Eastern Cape)", "Preserves fossilized human jawbones and skeletal fragments dated to ~120 000–80 000 years ago with clear chins, coastal shell middens, and Middle Stone Age hunting blades"),
        ("Southern African Middle Stone Age context", "Establishes that modern human physical anatomy and coastal foraging economies were established in South Africa >100 000 years ago"),
    ])
    site_name, narrative = site_info

    question_text = (
        f"Beyond the Cradle of Humankind, coastal and interior South African sites chronicle the emergence of *Homo sapiens*.\n\n"
        f"Which option accurately explains the archaeological significance of '{site_name}'?"
    )
    correct = f"{site_name}: {narrative}."
    distractors = [
        f"{site_name}: Yielded fossilized dinosaur footprints from the Jurassic period.",
        f"{site_name}: Contained modern plastic bottles proving pollution occurred 1 million years ago.",
        f"{site_name}: Proved early humans lived underwater inside sunken coral reefs."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_florisbad_and_klasies_river_mouth_sites",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies archaeological context of {site_name}", "marks": 2}
        ],
        "hints": [
            "Florisbad cranium (~260 ka) in the Free State shows early transitional Homo sapiens.",
            "Klasies River Mouth (~120–80 ka) has modern human jaws with chins and shell middens.",
            f"Review {site_name}."
        ],
        "misconception_tags": ["klasies_river_neanderthal_myth", "florisbad_age_error"]
    }


def archetype_41_blombos_cave_and_pinnacle_point_symbolic_culture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    artifact_discovery = rng.choice([
        ("Engraved ochre plaques (~75 000–100 000 ya)", "Red ochre blocks etched with intentional geometric cross-hatch patterns, representing the earliest known evidence of abstract, symbolic human cognition"),
        ("Pierced Nassarius kraussianus shell beads", "Marine tick shells perforated deliberately and worn on strung cords, reflecting personal adornment, group identity, and social signaling"),
        ("Heat treatment of silcrete and bone tools", "Systematic heating of stone raw materials to improve flaking quality, alongside finely shaped and polished bone awls and projectile points"),
    ])
    artifact, cognitive_role = artifact_discovery

    question_text = (
        f"Excavations at Blombos Cave and Pinnacle Point on the southern Cape coast provide paramount evidence of behavioural modernity.\n\n"
        f"Which statement correctly details '{artifact}' and its implications for the evolution of human mind and culture?"
    )
    correct = f"{artifact}: {cognitive_role}."
    distractors = [
        f"{artifact}: Indicates that early humans possessed digital electronic navigation devices.",
        f"{artifact}: Demonstrates that hominins were herbivorous quadrupeds who lived in tree nests.",
        f"{artifact}: Shows that stone tools were made by natural river erosion rather than deliberate intention."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_blombos_cave_and_pinnacle_point_symbolic_culture",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_tool_culture_progression_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies {artifact} at Blombos Cave / Pinnacle Point", "marks": 1},
            {"criterion": "Explains abstract symbolic thought, personal ornamentation, and technological complexity", "marks": 1}
        ],
        "hints": [
            "Blombos Cave (Southern Cape): engraved ochre (~75 ka), shell beads, bone tools.",
            "This proves symbolic, abstract thought and behavioural modernity originated in Africa.",
            f"Review the discovery of {artifact}."
        ],
        "misconception_tags": ["eurocentric_art_origin_myth", "blombos_dating_error"]
    }


def archetype_42_east_african_rift_valley_fossil_sites(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rift_feature = rng.choice([
        ("Crustal divergence and sedimentation", "Tectonic spreading formed deep grabens flanked by volcanoes, sandwiching fossiliferous deposits between stratified tephra beds"),
        ("Radiometric geochronology", "Pristine feldspars within volcanic tuffs permit precise radio-isotopic age determination via potassium-argon and argon-argon isotopes"),
        ("Principal tectonic excavation zones", "Olduvai Gorge in Tanzania, Turkana Basin in northern Kenya, and the Afar depression"),
    ])
    aspect, detail = rift_feature

    question_text = (
        f"The continental tectonic depression in eastern Africa preserves an incomparable Plio-Pleistocene fossil record.\n\n"
        f"Which statement correctly characterizes '{aspect}'?"
    )
    correct = f"Continental rifting ({aspect}): {detail}."
    distractors = [
        f"Continental rifting ({aspect}): Created by an extraterrestrial bolide impact that annihilated local fauna 500 years ago.",
        f"Continental rifting ({aspect}): Completely devoid of organic remains because basaltic lava incinerated all stratigraphy.",
        f"Continental rifting ({aspect}): Sealed permanently beneath Antarctic ice sheets preventing archaeological recovery."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_east_african_rift_valley_fossil_sites",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains {aspect} in the East African Rift Valley", "marks": 2}
        ],
        "hints": [
            "Rift Valley: tectonic rifting + volcanic ash layers (tuffs).",
            "Volcanic tuffs allow radiometric Potassium-Argon (K-Ar) absolute dating.",
            f"Review {aspect}."
        ],
        "misconception_tags": ["carbon_dating_for_millions_of_years_error", "rift_valley_geology_myth"]
    }


def archetype_43_out_of_africa_hypothesis_fossil_evidence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fossil_pillar = rng.choice([
        ("Chronological antiquity of African fossils", "Transitional specimens from Jebel Irhoud (~300 ka), Omo Kibish (~200 ka), and Florisbad (~260 ka) exhibit cranial autapomorphies predating extra-continental modern remains by millennia"),
        ("Complete unbroken transitional morphocline", "The African continent alone preserves a continuous phylogenetic succession from Miocene apes through Ardipithecus and Australopithecus to early Homo"),
        ("Late Pleistocene territorial range expansion", "Bands of anatomically modern humans expanded into Eurasia ~60–70 ka, assimilating or replacing archaic hominins with modest admixture"),
    ])
    pillar, argument = fossil_pillar

    question_text = (
        f"The Recent African Origin model is grounded on comprehensive paleoanthropological specimen chronologies.\n\n"
        f"Which option correctly presents the morphological and stratigraphic data supporting the '{pillar}'?"
    )
    correct = f"Fossil chronometry ({pillar}): {argument}."
    distractors = [
        f"Fossil chronometry ({pillar}): The earliest modern specimens were uncovered in South American strata dating to 5 million years ago.",
        f"Fossil chronometry ({pillar}): Proves modern humanity emerged from interplanetary spore dispersion.",
        f"Fossil chronometry ({pillar}): Shows modern humanity originated in Antarctic permafrost before traveling northward."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_out_of_africa_hypothesis_fossil_evidence",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": "Explains oldest transitional Homo sapiens fossils found in Africa (~200–300 ka)", "marks": 1},
            {"criterion": "Notes unbroken evolutionary sequence in Africa vs late appearance elsewhere", "marks": 1}
        ],
        "hints": [
            "The oldest Homo sapiens fossils are found ONLY in Africa (200 000–300 000 years ago).",
            "Humans then migrated to Eurasia ~60 000–70 000 years ago.",
            f"Review {pillar}."
        ],
        "misconception_tags": ["multiregional_fossil_timeline_confusion", "out_of_africa_disbelief"]
    }


def archetype_44_multiregional_hypothesis_and_scientific_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    multi_point = rng.choice([
        ("Core premise of multiregional hypothesis", "Proposes that *Homo erectus* migrated out of Africa ~1.8 million years ago and that regional populations in Africa, Asia, and Europe evolved simultaneously into modern *Homo sapiens* connected by continuous gene flow"),
        ("Scientific rejection based on genetic data", "Overwhelmingly refuted by molecular genetics: if multiregionalism were true, modern human genetic diversity would be millions of years old and evenly distributed across continents, whereas modern diversity is shallow (~150–200 ka) and highest in Africa"),
        ("Reconciliation with archaic admixture", "While the classic multiregional model is refuted, paleogenomics shows limited archaic introgression (1–3% Neanderthal DNA in non-Africans; Denisovan DNA in Melanesians) as *Homo sapiens* replaced archaic populations"),
    ])
    topic, explanation = multi_point

    question_text = (
        f"The Multiregional hypothesis was long debated as an alternative model to the Out of Africa hypothesis.\n\n"
        f"Which statement accurately evaluates the '{topic}'?"
    )
    correct = f"Multiregional evaluation ({topic}): {explanation}."
    distractors = [
        f"Multiregional evaluation ({topic}): Proved that all modern humans evolved separately from chimpanzees on each continent.",
        f"Multiregional evaluation ({topic}): Showed that humans, birds, and fish share an identical genome.",
        f"Multiregional evaluation ({topic}): Was confirmed as 100% correct by NASA satellite imaging of ancient footprints."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_multiregional_hypothesis_and_scientific_evaluation",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": "Defines Multiregional model (parallel regional evolution of H. erectus)", "marks": 1},
            {"criterion": "Explains why genetic and fossil data predominantly support Out of Africa", "marks": 1}
        ],
        "hints": [
            "Multiregional model = H. erectus evolved into modern humans independently on multiple continents with gene flow.",
            "Genetic data (mtDNA and diversity) disproved this, supporting recent African origin.",
            f"Review {topic}."
        ],
        "misconception_tags": ["multiregional_vs_out_of_africa_confusion", "admixture_vs_multiregionalism"]
    }


def archetype_45_mitochondrial_dna_mtdna_molecular_clock(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    mtdna_fact = rng.choice([
        ("Maternal inheritance without recombination", "Mitochondrial DNA is inherited exclusively from the mother via the ovum's cytoplasm; sperm mitochondria in the tail are degraded after fertilization, so mtDNA does not undergo crossing over or meiotic recombination"),
        ("Molecular clock mutation accumulation", "Because mtDNA mutates at a steady, measurable rate without meiotic reshuffling, sequence differences reflect the time elapsed since divergence from a shared maternal ancestor"),
        ("'Mitochondrial Eve' and African coalescence", "Tracing all living human mtDNA lineages back to a single coalescent point reveals that 'Mitochondrial Eve' lived in Africa approximately 150 000 to 200 000 years ago"),
    ])
    concept, details = mtdna_fact

    question_text = (
        f"Mitochondrial DNA (mtDNA) provides an indispensable molecular tool for reconstructing modern human ancestry.\n\n"
        f"Which statement correctly details the scientific basis of '{concept}'?"
    )
    correct = f"Mitochondrial DNA ({concept}): {details}."
    distractors = [
        f"Mitochondrial DNA ({concept}): Inherited exclusively from the paternal grandfather and recombines at every mitosis.",
        f"Mitochondrial DNA ({concept}): Contains zero nucleotides and is composed entirely of atmospheric nitrogen.",
        f"Mitochondrial DNA ({concept}): Mutates randomly every two minutes, making historical dating impossible."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_mitochondrial_dna_mtdna_molecular_clock",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": "Explains maternal inheritance and lack of meiotic recombination of mtDNA", "marks": 1},
            {"criterion": "Relates molecular clock to 'Mitochondrial Eve' residing in Africa ~150–200 ka", "marks": 1}
        ],
        "hints": [
            "mtDNA is passed ONLY from mother to child (maternal inheritance).",
            "It does not cross over; mutations accumulate steadily, tracing back to Africa ~150–200 ka.",
            f"Review {concept}."
        ],
        "misconception_tags": ["mtdna_paternal_myth", "mitochondrial_eve_sole_woman_fallacy"]
    }


def archetype_46_y_chromosome_dna_and_patrilineal_ancestry(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    y_info = rng.choice([
        ("Non-recombining portion of the Y chromosome (NRY)", "The male-specific non-pseudoautosomal region of the Y chromosome passes intact from father to son without crossing over with the X chromosome"),
        ("Patrilineal molecular coalescence ('Y-chromosomal Adam')", "Tracing Y-chromosome mutations back through paternal genealogies roots the most recent common patrilineal ancestor firmly in Africa ~150 000–300 000 years ago"),
        ("Congruence with mitochondrial data", "Independent tracking of Y-chromosome and mitochondrial lineages yields harmonious conclusions: both patrilineal and matrilineal lines converge in Africa in the late Middle Pleistocene"),
    ])
    focus, context = y_info

    question_text = (
        f"Alongside mitochondrial DNA, studies of Y-chromosome DNA provide complementary genetic evidence of human origins.\n\n"
        f"Which option accurately explains '{focus}'?"
    )
    correct = f"Y-chromosome DNA ({focus}): {context}."
    distractors = [
        f"Y-chromosome DNA ({focus}): Inherited exclusively by daughters from their maternal grandmothers.",
        f"Y-chromosome DNA ({focus}): Changes completely into bacterial RNA every time an individual exercises.",
        f"Y-chromosome DNA ({focus}): Traces back to an origin in Antarctica only 500 years ago."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_y_chromosome_dna_and_patrilineal_ancestry",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": "Explains paternal inheritance of non-recombining Y chromosome (NRY)", "marks": 1},
            {"criterion": "Notes patrilineal convergence in Africa corroborating mtDNA evidence", "marks": 1}
        ],
        "hints": [
            "Y chromosome passes from father to son (paternal inheritance).",
            "Its mutations converge back to an African ancestor, agreeing with mtDNA studies.",
            f"Review {focus}."
        ],
        "misconception_tags": ["y_chromosome_crossing_over_myth", "adam_eve_living_together_myth"]
    }


def archetype_47_african_genetic_diversity_and_founder_effects(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diversity_point = rng.choice([
        ("Maximal genetic diversity in African populations", "Indigenous African populations exhibit far greater genetic variation, heterozygosity, and number of unique alleles than all non-African populations combined"),
        ("Serial founder effect during dispersal", "As small migrant bands budded off and moved away from Africa, each migratory wave carried only a random subset of the parent population's alleles (population bottlenecks)"),
        ("Declining diversity with geographic distance from Africa", "A global gradient exists where human genetic diversity steadily decreases the further a population is located along migratory pathways away from Africa"),
    ])
    topic, finding = diversity_point

    question_text = (
        f"Population genetics analyses of global human genomes reveal striking patterns of genetic diversity.\n\n"
        f"Which option correctly characterizes '{topic}' and explains why it confirms an African origin?"
    )
    correct = f"Population genetics ({topic}): {finding}."
    distractors = [
        f"Population genetics ({topic}): Non-African populations have 1000 times more genetic diversity than Africans.",
        f"Population genetics ({topic}): All human populations are genetically identical with zero allelic variance.",
        f"Population genetics ({topic}): Genetic diversity increases the further one travels from Africa towards the poles."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_african_genetic_diversity_and_founder_effects",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_out_of_africa_migration_svg(seed),
        "marking_schema": [
            {"criterion": "States modern African populations possess highest genetic diversity", "marks": 1},
            {"criterion": "Explains founder effect and bottlenecks during migration out of Africa", "marks": 1}
        ],
        "hints": [
            "The oldest population has had the longest time to accumulate genetic mutations (highest diversity).",
            "African populations have the greatest genetic diversity; other groups carry only subsets (founder effect).",
            f"Review {topic}."
        ],
        "misconception_tags": ["founder_effect_inversion", "diversity_equals_racial_purity_myth"]
    }


def archetype_48_stone_tool_cultures_technological_evolution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    culture_duo = rng.choice([
        ("Oldowan Mode 1 (Homo habilis)", "Simple river pebbles flaked on one or both sides to create sharp cutting edges and choppers for breaking open bones to extract marrow (~2.6–1.7 Ma)"),
        ("Acheulean Mode 2 (Homo erectus)", "Bifacially worked symmetrical teardrop handaxes, cleavers, and picks shaped according to a predetermined cognitive mental template (~1.7–0.3 Ma)"),
        ("Mousterian Mode 3 (H. neanderthalensis & early H. sapiens)", "Prepared Levallois core technique striking multiple standardized sharp flakes for specialized scrapers, points, and knives (~300–40 ka)"),
        ("Microlithic / Upper Paleolithic (Homo sapiens)", "Specialized slender bladelets, projectile spear tips, hafted bone awls, harpoons, and composite tools (~70 ka to present)"),
    ])
    culture_name, features = culture_duo

    question_text = (
        f"The technological progression of stone tool cultures reflects expanding cognitive foresight and manual dexterity.\n\n"
        f"Which statement correctly details the tool culture '{culture_name}'?"
    )
    correct = f"{culture_name}: {features}."
    distractors = [
        f"{culture_name}: Composed of molten glass circuit boards for electronic microprocessors.",
        f"{culture_name}: Consisted of unworked naturally fallen tree leaves used to absorb rain.",
        f"{culture_name}: Tools were made exclusively by domestic sheep during the Bronze Age."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_stone_tool_cultures_technological_evolution",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_tool_culture_progression_svg(seed),
        "marking_schema": [
            {"criterion": f"Identifies features and hominin maker of {culture_name}", "marks": 2}
        ],
        "hints": [
            "Oldowan = H. habilis (pebble choppers); Acheulean = H. erectus (handaxes).",
            "Mousterian = Neanderthals (Levallois flakes); Microlithic = H. sapiens (bladelets/composite).",
            f"Review {culture_name}."
        ],
        "misconception_tags": ["tool_culture_maker_inversion", "acheulean_habilis_myth"]
    }


def archetype_49_hominin_phylogenetic_tree_interpretation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cladogram_point = rng.choice([
        ("Branching nodes and common ancestry", "Each branch point (node) represents a common ancestral population that gave rise to two or more descendant lineages through speciation"),
        ("Extinct side branches (dead-ends)", "Robust paranthropines (*Paranthropus robustus*, *P. boisei*) represent specialized side-branches that coexisted with the genus *Homo* before going extinct without modern descendants"),
        ("Vertical axis representing geological time", "Moving upwards along the phylogenetic tree represents moving forward in time from deep evolutionary antiquity toward the present day"),
    ])
    concept, explanation = cladogram_point

    question_text = (
        f"Phylogenetic trees (cladograms) illustrate hypothesized evolutionary relationships among hominin chronospecies.\n\n"
        f"Which statement accurately interprets the phylogenetic principle of '{concept}'?"
    )
    correct = f"Phylogenetic tree interpretation ({concept}): {explanation}."
    distractors = [
        f"Phylogenetic tree interpretation ({concept}): Proves that human evolution occurred in a single straight unbranched ladder without any extinct lineages.",
        f"Phylogenetic tree interpretation ({concept}): Indicates that all species on the tree are still alive today in modern zoos.",
        f"Phylogenetic tree interpretation ({concept}): Means moving upwards represents moving backwards into deeper geological time."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_hominin_phylogenetic_tree_interpretation",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Interprets cladogram principle: {concept}", "marks": 2}
        ],
        "hints": [
            "Evolution is a bush, not a straight ladder.",
            "Nodes are common ancestors; Paranthropus was an extinct side-branch.",
            f"Review {concept}."
        ],
        "misconception_tags": ["ladder_of_progress_fallacy", "paranthropus_direct_ancestor_error"]
    }


def archetype_50_fossil_dating_techniques_radiometric_and_relative(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    dating_method = rng.choice([
        ("Potassium-Argon (K-Ar) and Argon-Argon (Ar-Ar) dating", "Radiometric dating of radioactive Potassium-40 decay into Argon-40 in volcanic ash layers (tuffs) bracketing hominin fossils, ideal for ages >100 000 years to billions of years"),
        ("Radiocarbon dating (Carbon-14)", "Measures radioactive C-14 decay in organic materials (bone, charcoal), limited to specimens younger than ~50 000 years due to C-14's short half-life (~5730 years)"),
        ("Relative dating via Stratigraphy and Index Fossils", "Law of Superposition (deeper undisturbed strata are older) combined with biochronology (using known mammalian fauna like pigs or baboons to estimate relative age)"),
    ])
    method_name, method_desc = dating_method

    question_text = (
        f"Establishing the chronological age of hominin fossil specimens requires rigorous geochronological dating techniques.\n\n"
        f"Which option correctly characterizes the scientific methodology and scope of '{method_name}'?"
    )
    correct = f"{method_name}: {method_desc}."
    distractors = [
        f"{method_name}: Involves licking rocks to determine their mineral taste and age in minutes.",
        f"{method_name}: Measures how many words of ancient English are carved into the limestone.",
        f"{method_name}: Uses Carbon-14 to date 4-million-year-old volcanic rocks with 100% precision."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_fossil_dating_techniques_radiometric_and_relative",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_phylogenetic_tree_svg(seed),
        "marking_schema": [
            {"criterion": f"Explains scientific principles of {method_name}", "marks": 2}
        ],
        "hints": [
            "Carbon-14 is only for organic materials younger than 50 000 years.",
            "Potassium-Argon (K-Ar) dates volcanic rock for millions of years.",
            f"Review {method_name}."
        ],
        "misconception_tags": ["carbon_dating_dinosaur_myth", "radiometric_vs_relative_confusion"]
    }
