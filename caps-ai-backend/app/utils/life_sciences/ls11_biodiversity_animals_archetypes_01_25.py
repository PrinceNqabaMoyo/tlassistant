"""Grade 11 Life Sciences Term 1: Biodiversity of animals (Archetypes 01-25)

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/03. Biodiversity of animals.md
Diagram Policy: VECTOR_2D_OR_GRAPH (seed-varied static 2D inline SVG in `diagram_spec`).

  01 Animalia defining characteristics                       [concept]
  02 Animal cladogram: evolutionary sequence of 6 phyla      [cladogram SVG]
  03 Cladogram: origin of true tissue layers                 [cladogram SVG]
  04 Cladogram: bilateral symmetry & cephalisation           [cladogram SVG]
  05 Cladogram: coelom & through-gut innovation              [cladogram SVG]
  06 Cladogram: metameric segmentation innovation            [cladogram SVG]
  07 Asymmetry in Porifera: definition & consequences        [concept]
  08 Radial symmetry in Cnidaria: sessile lifestyle          [symmetry SVG]
  09 Bilateral symmetry: directional locomotion              [symmetry SVG]
  10 Cephalisation: anterior sensory concentration           [concept]
  11 Cephalisation advantages: active foraging & defence     [concept]
  12 Primary germ layers: ectoderm and endoderm fates        [germ layers SVG]
  13 Diploblastic body plan & acellular mesoglea             [germ layers SVG]
  14 Triploblastic body plan: mesoderm derivatives           [germ layers SVG]
  15 Diploblastic vs triploblastic complexity                [germ layers SVG]
  16 Porifera cellular grade of organisation                 [concept]
  17 Acoelomate body plan: solid mesenchyme                  [coelom SVG]
  18 Pseudocoelomate body plan: unlined cavity               [coelom SVG]
  19 True coelomate body plan: mesodermal peritoneum         [coelom SVG]
  20 Coelom advantage: hydrostatic skeleton & peristalsis    [concept]
  21 Coelom advantage: organ cushioning & circulation        [concept]
  22 Blind-ending gut: single ingestion/egestion opening     [gut SVG]
  23 Blind gut limitations on feeding efficiency             [concept]
  24 Through-gut: two openings & continuous flow             [gut SVG]
  25 Through-gut: regional specialisation (crop, gizzard)    [gut SVG]
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls11_biodiversity_animals_common import (
    T, animal_cladogram_svg, coelom_types_svg, finish, germ_layers_svg, gut_openings_svg,
    label_item, pick, pick_letters, symmetry_planes_svg,
)

S01 = "animalia_defining_characteristics_multicellular_heterotrophic_motile"
S02 = "animal_cladogram_evolutionary_milestones_and_nodes"
S03 = "cladogram_tissue_layer_milestone_and_phyla"
S04 = "cladogram_symmetry_and_cephalisation_milestone"
S05 = "cladogram_coelom_and_through_gut_milestone"
S06 = "cladogram_segmentation_milestone_annelida_arthropoda_chordata"
S07 = "body_symmetry_asymmetry_porifera_definition_and_examples"
S08 = "body_symmetry_radial_cnidaria_sessile_lifestyle"
S09 = "body_symmetry_bilateral_active_directional_locomotion"
S10 = "cephalisation_anterior_sensory_concentration_and_brain"
S11 = "cephalisation_evolutionary_advantage_in_active_foraging_and_defence"
S12 = "germ_layers_primary_ectoderm_and_endoderm_differentiation"
S13 = "diploblastic_body_plan_cnidaria_mesoglea"
S14 = "triploblastic_body_plan_mesoderm_innovation_and_derivatives"
S15 = "diploblastic_versus_triploblastic_structural_complexity_comparison"
S16 = "cellular_grade_of_porifera_without_true_germ_layers"
S17 = "acoelomate_body_plan_platyhelminthes_solid_mesenchyme"
S18 = "pseudocoelomate_body_plan_unlined_cavity_nematoda"
S19 = "true_coelomate_body_plan_mesodermal_peritoneal_lining"
S20 = "coelom_advantages_hydrostatic_skeleton_and_independent_gut_peristalsis"
S21 = "coelom_advantages_organ_cushioning_and_circulatory_transport"
S22 = "blind_ending_gut_single_opening_intake_and_egestion"
S23 = "blind_gut_limitations_on_feeding_rate_and_specialisation"
S24 = "through_gut_two_openings_mouth_and_anus_efficiency"
S25 = "through_gut_regional_specialisation_stomach_intestines_crop_gizzard"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which combination of diagnostic traits defines organisms classified under Kingdom Animalia?",
          "Multicellular, eukaryotic, heterotrophic by ingestion, and lacking rigid cell walls",
          ["Multicellular, autotrophic with chloroplasts, and cellulose cell walls",
           "Unicellular prokaryotes possessing peptidoglycan envelopes",
           "Saprotrophic eukaryotes possessing chitinous cell walls"],
          "Animals are ingestive heterotrophs made of eukaryotic cells without cell walls.",
          "Consider how animals obtain nutrients compared to plants and fungi."),
        T("Unlike plant cells, animal cells do not possess",
          "a rigid cell wall made of cellulose",
          ["a plasma membrane", "mitochondria for cellular respiration", "a membrane-bound nucleus"],
          "Animal cells have flexible cell membranes and lack cellulose cell walls.",
          "Think about cellular envelopes in plants vs animals."),
        T("Most animals ingest organic matter and digest it internally. This nutritional mode is termed",
          "holozoic / ingestive heterotrophic",
          ["photoautotrophic", "chemoautotrophic", "extracellular saprotrophic"],
          "Animals take food into an internal gut, unlike fungi which digest food externally.",
          "Ingestion vs external absorption."),
        T("Which cellular feature is common to both animals and plants?",
          "Membrane-bound nucleus and organelles (eukaryotic organisation)",
          ["Rigid outer cellulose wall", "Large central photosynthetic plastids", "Absence of mitochondria"],
          "Both plants and animals belong to the Domain Eukaryota.",
          "Both groups possess true nuclei."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["animalia_nutrition_confusion", "cell_wall_presence_error"])


def _clad_audit(seed: int, num: int, slug: str, key: str, variants, tags) -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["tissues", "symmetry", "coelom", "segmentation", "porifera", "cnidaria", "platy", "annelida", "arthropoda", "chordata"])
    svg = animal_cladogram_svg(letters, r)
    stem, c, w, why, hint = pick(seed, variants)
    it = T(stem.format(L=letters[key]), c, w, why, hint, svg, "Animal cladogram milestone sketch")
    return finish(seed, num, slug, it, "cladogram_interpretation", tags)


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["porifera", "cnidaria", "platy", "annelida", "arthropoda", "chordata"])
    svg = animal_cladogram_svg(letters, r)
    facts = [
        ("the most primitive animal phylum lacking true tissues", "porifera", "Porifera branched off first before true tissue differentiation."),
        ("the radially symmetrical phylum with a diploblastic body plan", "cnidaria", "Cnidarians are diploblastic with radial symmetry."),
        ("the acoelomate, dorsoventrally flattened flatworms with bilateral symmetry", "platy", "Platyhelminthes represents the first triploblastic, bilaterally symmetrical phylum."),
        ("the segmented worms possessing a true coelom and closed blood system", "annelida", "Annelids are coelomate, segmented worms."),
        ("the phylum characterized by jointed appendages and a chitinous exoskeleton", "arthropoda", "Arthropoda exhibits hardened chitinous exoskeletons and jointed legs."),
        ("the phylum possessing an internal notochord and dorsal nerve cord", "chordata", "Chordata includes vertebrates and lancelets with a notochord."),
    ]
    text, key, why = facts[seed % len(facts)]
    it = T(f"In this animal cladogram, which pointer indicates {text}?",
           f"Pointer {letters[key]}",
           [f"Pointer {letters[k]}" for k in letters if k != key],
           why,
           "Trace from the ancestral root to the terminal taxa in evolutionary order.",
           svg, "Animal cladogram with pointer letters")
    return finish(seed, 2, S02, it, "cladogram_interpretation", ["phylum_cladogram_order_error", "porifera_vs_cnidaria_placement_swap"])


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** marks the evolutionary transition where true embryonic tissue layers first evolved. Which phylum branches BEFORE this point and lacks tissues?",
         "Porifera", ["Cnidaria", "Platyhelminthes", "Chordata"],
         "Sponges (Porifera) function at a cellular level and lack true germ layers.",
         "Which group is the most basal and cellular?"),
        ("Which phyla possess the tissue layers that evolved at pointer **{L}**?",
         "Cnidaria, Platyhelminthes, Annelida, Arthropoda, and Chordata",
         ["Porifera only", "Cnidaria only", "Chordata only"],
         "All animal phyla except Porifera develop true embryonic germ layers.",
         "All higher animal phyla have germ layers."),
        ("What major developmental advantage appeared with the milestone at pointer **{L}**?",
         "Cells could differentiate into specialized germ layers to form organs and distinct tissues",
         ["The immediate formation of an internal bony skeleton", "The loss of sexual reproduction", "The ability to photosynthesise"],
         "Germ layers allow cellular division of labour and tissue differentiation.",
         "Think of tissue specialization."),
    ]
    return _clad_audit(seed, 3, S03, "tissues", v, ["tissue_layer_milestone_misplaced", "porifera_has_tissues_error"])


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** marks the evolutionary acquisition of bilateral symmetry and cephalisation. Which phylum is the earliest to possess this milestone?",
         "Platyhelminthes", ["Cnidaria", "Porifera", "Arthropoda"],
         "Platyhelminthes (flatworms) is the first bilateral phylum with a definite head region.",
         "Flatworms first evolved bilateral symmetry."),
        ("Which condition is found in Cnidaria, which branched before the milestone at pointer **{L}**?",
         "Radial symmetry with no cephalisation",
         ["Bilateral symmetry with a large brain", "Asymmetry with mineral spicules", "Segmentation with jointed legs"],
         "Cnidarians exhibit radial symmetry and lack cephalisation.",
         "Cnidarians have circular, radial body plans."),
        ("What behavioural capability is directly coupled with the milestone at pointer **{L}**?",
         "Forward, active directional movement with sense organs encountering the environment first",
         ["A sessile filter-feeding mode attached to rocks", "Drifting passively with ocean currents in all directions", "Extracellular digestion without a mouth"],
         "Cephalisation and bilateral symmetry facilitate active locomotion.",
         "Moving head-first."),
    ]
    return _clad_audit(seed, 4, S04, "symmetry", v, ["bilateral_symmetry_milestone_misplaced", "cnidaria_bilateral_error"])


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** marks the evolutionary origin of a true coelom and a through-gut. Which animal phyla lie downstream of this milestone?",
         "Annelida, Arthropoda, and Chordata",
         ["Porifera and Cnidaria", "Platyhelminthes only", "Cnidaria and Platyhelminthes"],
         "Annelids, arthropods, and chordates all possess true coeloms and one-way through-guts.",
         "Which higher phyla have coeloms and through-guts?"),
        ("How does the digestive organisation of Platyhelminthes differ from the phyla that evolved after pointer **{L}**?",
         "Platyhelminthes has a blind-ending gut with only one opening, whereas later phyla have a through-gut with two openings",
         ["Platyhelminthes has no digestive cavity at all", "Platyhelminthes has three anus openings", "Platyhelminthes has a stomach and colon"],
         "Flatworms have a single gastrovascular opening for ingestion and egestion.",
         "Blind gut vs through gut."),
        ("What fluid-filled anatomical feature first evolved at pointer **{L}**?",
         "A true coelom completely lined with mesoderm tissue",
         ["An acellular mesoglea", "A haemocoel in place of any tissues", "A cellular capsule without a cavity"],
         "The coelom is an internal body cavity enclosed by mesoderm.",
         "Body cavity lining."),
    ]
    return _clad_audit(seed, 5, S05, "coelom", v, ["coelom_milestone_misplaced", "platyhelminthes_coelomate_error"])


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** represents the evolutionary appearance of body segmentation (metamerism). Which group of phyla exhibits metameric segmentation?",
         "Annelida, Arthropoda, and Chordata",
         ["Porifera and Cnidaria", "Cnidaria and Platyhelminthes", "Platyhelminthes and Porifera"],
         "Segmentation independently arose and is prominent in annelids, arthropods, and chordates.",
         "Segmented worms, insects, and vertebrates."),
        ("What functional advantage does the milestone at pointer **{L}** (segmentation) provide to an animal?",
         "Independent control of body segments allowing specialised regional locomotion and organ development",
         ["It causes the organism to lose its nervous system", "It prevents the organism from forming muscles", "It forces the animal to remain sessile"],
         "Segmentation allows modular specialization and flexible movement.",
         "Modular body parts."),
        ("In Annelida, body segmentation is visible externally and internally as repeating units called",
          "metameres", ["spicules", "cnidocytes", "proglottids"],
          "Annelids are divided into repeating segments termed metameres.",
          "Repeating body units."),
    ]
    return _clad_audit(seed, 6, S06, "segmentation", v, ["segmentation_milestone_misplaced", "platyhelminthes_segmented_error"])


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("A biological specimen cannot be divided into two equal, identical halves along any plane. What type of body symmetry does it exhibit?",
          "Asymmetry", ["Radial symmetry", "Bilateral symmetry", "Spherical symmetry"],
          "An organism with no plane of symmetry is asymmetrical (e.g. sponges).",
          "No plane gives mirror halves."),
        T("Which animal phylum is typically characterized by an asymmetrical body form?",
          "Porifera (sponges)", ["Cnidaria (jellyfish)", "Annelida (earthworms)", "Arthropoda (insects)"],
          "Sponges grow irregularly around water currents and lack body symmetry.",
          "Sponges have no symmetrical axes."),
        T("What mode of life is typically associated with asymmetrical animals like sponges?",
          "Sessile, filter-feeding aquatic existence attached to a substrate",
          ["High-speed predatory hunting on land", "Active burrowing through underground tunnels", "Aerial flight using wings"],
          "Lacking symmetry and cephalisation, sponges remain attached and filter water.",
          "Attached filter feeders."),
        T("Why does an asymmetrical animal not exhibit cephalisation?",
          "Because without a consistent direction of movement, there is no adaptive need for an anterior head with concentrated sense organs",
          ["Because its brain is located in its appendages", "Because it moves backwards faster than forwards", "Because it is triploblastic"],
          "Cephalisation evolves in response to directional, forward locomotion.",
          "Movement direction drives head formation."),
    ]
    return finish(seed, 7, S07, pick(seed, v), "concept_explanation", ["asymmetry_definition_error", "sponge_radial_symmetry_confusion"])


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["plane", "mouth"])
    svg = symmetry_planes_svg("radial", letters, r)
    L = letters["plane"]
    v = [
        T(f"Pointer **{L}** marks one of several planes cutting through the central axis of this organism. What type of symmetry is illustrated?",
          "Radial symmetry", ["Bilateral symmetry", "Asymmetry", "Metameric symmetry"],
          "Radial symmetry permits dividing the body into mirror halves along multiple planes passing through a central axis.",
          "Multiple planes through the centre.", svg),
        T(f"Which animal phylum typically exhibits the type of symmetry shown with plane **{L}**?",
          "Cnidaria (e.g. sea anemones and jellyfish)",
          ["Platyhelminthes (flatworms)", "Annelida (earthworms)", "Arthropoda (insects)"],
          "Cnidarians possess radial body symmetry adapted for sessile or drifting aquatic life.",
          "Cnidarians have circular symmetry.", svg),
        T(f"What adaptive advantage does the symmetry shown at pointer **{L}** provide to a sessile or floating animal?",
          "It allows the organism to detect food and predators equally well from all 360-degree directions",
          ["It enables rapid forward flight away from danger", "It allows directional vision through forward-facing eyes", "It forces food to move in a single direction through a through-gut"],
          "Radial animals encounter their environment equally from any side.",
          "Equal detection in all directions.", svg),
        T(f"Why do radially symmetrical animals (represented by the radial plane at pointer **{L}**) typically lack cephalisation?",
          "They do not lead with an anterior head when moving, so sensory receptors are arranged in a circular nerve net",
          ["They possess a large vertebral column", "They have a rigid exoskeleton of chitin", "They only reproduce asexually"],
          "Radial organisms interact with stimuli coming from all radial directions.",
          "No forward head.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Radial symmetry diagram with planes"
    return finish(seed, 8, S08, it, "diagram_interpretation", ["radial_symmetry_identification_error", "cnidaria_cephalisation_assumption"])


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["plane", "anterior", "posterior"])
    svg = symmetry_planes_svg("bilateral", letters, r)
    L = letters["plane"]
    A = letters["anterior"]
    v = [
        T(f"Pointer **{L}** indicates the single longitudinal plane that divides this organism into identical left and right halves. What type of symmetry is this?",
          "Bilateral symmetry", ["Radial symmetry", "Asymmetry", "Transverse symmetry"],
          "Bilateral symmetry has only one plane (sagittal) that produces identical mirror-image halves.",
          "Single plane, left and right halves.", svg),
        T(f"The region marked by pointer **{A}** encounters the environment first during locomotion. This end of a bilaterally symmetrical animal is called the",
          "anterior end", ["posterior end", "dorsal side", "ventral side"],
          "The front end of a bilateral animal is anterior; the tail end is posterior.",
          "Front end of the animal.", svg),
        T(f"Which evolutionary milestone is almost universally coupled with bilateral symmetry divided along plane **{L}**?",
          "Cephalisation (development of a head with concentrated sensory organs)",
          ["Loss of germ layers", "Transition to a sessile filter-feeding mode", "Radial dispersion of tentacles"],
          "Bilateral animals move forward, promoting cephalisation at the leading anterior pole.",
          "Head development.", svg),
        T(f"Which group of animal phyla all possess the bilateral body symmetry indicated by plane **{L}** in their adult or larval stages?",
          "Platyhelminthes, Annelida, Arthropoda, and Chordata",
          ["Porifera and Cnidaria only", "Porifera, Cnidaria, and Platyhelminthes", "Cnidaria only"],
          "All triploblastic phyla from flatworms to chordates are bilaterally symmetrical.",
          "Higher animal phyla.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Bilateral symmetry diagram with plane"
    return finish(seed, 9, S09, it, "diagram_interpretation", ["bilateral_symmetry_plane_count_error", "anterior_posterior_inversion"])


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the biological definition of **cephalisation** in animals?",
          "The concentration of sense organs, feeding structures, and nervous control at the anterior end to form a head",
          ["The formation of repeating segments along the body axis", "The development of a fluid-filled cavity inside the mesoderm", "The presence of two separate openings to the alimentary canal"],
          "Cephalisation refers to head formation with concentrated sensory receptors and brain.",
          "Sensory concentration at the head."),
        T("In which animal phylum is true cephalisation first observed in evolutionary history?",
          "Platyhelminthes (flatworms)", ["Porifera (sponges)", "Cnidaria (coelenterates)", "Chordata (vertebrates)"],
          "Flatworms are the earliest phylum to possess eyespots, sensory auricles, and cerebral ganglia at the anterior end.",
          "Flatworms evolved heads first."),
        T("Which structures are typically concentrated at the anterior pole during cephalisation?",
          "Photoreceptors (eyes/eyespots), chemoreceptors, feeding appendages, and cerebral ganglia",
          ["Anus, excretory pores, and gonads", "Mineral spicules and water filtration pores", "Flagellated collar cells"],
          "Sense organs and brain cluster at the leading head end.",
          "Sense organs and mouth."),
        T("Which phylum lacks cephalisation completely?",
          "Cnidaria", ["Annelida", "Arthropoda", "Chordata"],
          "Cnidarians have diffuse nerve nets and lack an anterior head.",
          "Cnidarians have no head."),
    ]
    return finish(seed, 10, S10, pick(seed, v), "concept_explanation", ["cephalisation_first_phylum_error", "cephalisation_definition_confusion"])


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is cephalisation a major evolutionary advantage for mobile, bilaterally symmetrical animals?",
          "The anterior sensory structures detect food, obstacles, and predators ahead before the rest of the body enters an area",
          ["It allows the animal to absorb water over its entire body surface without a gut", "It eliminates the need for a muscular system", "It allows the animal to divide into identical halves along multiple planes"],
          "Leading with a sensory head allows rapid detection and response to incoming stimuli.",
          "Detecting stimuli ahead."),
        T("A predator hunting active prey benefits from cephalisation because",
          "its forward-facing sense organs and feeding apparatus rapidly locate and capture prey in the line of travel",
          ["it can absorb prey nutrients through an acellular mesoglea", "it has no need for a through-gut", "it can shed its skin continuously"],
          "Directional hunting requires rapid sensory processing at the leading end.",
          "Sensory apparatus faces direction of movement."),
        T("How does cephalisation correlate with the development of the central nervous system?",
          "It led to the enlargement of anterior ganglia into a centralized brain coordinating complex body movements",
          ["It caused the nervous system to disperse into a loose nerve net", "It eliminated all reflex arcs", "It prevented the development of nerve cords"],
          "Cephalisation drove brain evolution and coordinated sensory integration.",
          "Brain formation."),
    ]
    return finish(seed, 11, S11, pick(seed, v), "concept_explanation", ["cephalisation_advantage_misunderstood", "nerve_net_cephalisation_mixup"])


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("ectoderm", "Ectoderm (outer layer)", "gives rise to the skin (epidermis) and the nervous system"),
        ("endoderm", "Endoderm (inner layer)", "gives rise to the lining of the gut (digestive system)"),
        ("gut", "Gut lumen", "is the internal digestive cavity"),
    ]
    it = label_item(seed, random.Random(seed), parts, germ_layers_svg, {"kind": "diploblast"}, "Primary germ layers diagram", ["Mesoderm", "Coelom"], "germ layer")
    return finish(seed, 12, S12, it, "diagram_labelling", ["ectoderm_endoderm_derivative_swap", "germ_layer_identification_error"])


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("ectoderm", "Ectoderm", "is the outer cellular layer of a diploblastic animal"),
        ("mesoglea", "Mesoglea", "is the acellular, jelly-like non-cellular layer between ectoderm and endoderm"),
        ("endoderm", "Endoderm", "is the inner cellular layer lining the digestive cavity"),
        ("gut", "Digestive cavity (coelenteron)", "is the central cavity with a single opening"),
    ]
    it = label_item(seed, r, parts, germ_layers_svg, {"kind": "diploblast"}, "Diploblastic cross-section diagram", ["Mesoderm", "Coelom"], "tissue layer")
    return finish(seed, 13, S13, it, "diagram_labelling", ["mesoglea_is_mesoderm_error", "diploblastic_three_layers_error"])


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("ectoderm", "Ectoderm", "gives rise to the outer body covering and nervous system"),
        ("mesoderm", "Mesoderm", "gives rise to muscle tissue, bone, blood, cartilage, and reproductive organs"),
        ("endoderm", "Endoderm", "forms the epithelial lining of the digestive tract"),
        ("gut", "Gut lumen", "is the interior cavity of the alimentary canal"),
    ]
    it = label_item(seed, r, parts, germ_layers_svg, {"kind": "triploblast"}, "Triploblastic cross-section diagram", ["Mesoglea"], "germ layer")
    return finish(seed, 14, S14, it, "diagram_labelling", ["mesoderm_derivatives_confusion", "triploblastic_layer_swap"])


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why are triploblastic animals capable of greater anatomical complexity than diploblastic animals?",
          "The mesoderm differentiates into complex organ systems including muscles, blood vessels, excretory, and reproductive organs",
          ["The mesoderm allows the animal to photosynthesise", "Diploblastic animals have three cell layers while triploblastic have two", "Triploblastic animals do not require food or oxygen"],
          "The mesoderm gives rise to connective tissues, musculature, circulatory systems, and organs.",
          "Mesoderm enables organ systems."),
        T("Which structure in Cnidaria occupies the position between the ectoderm and endoderm, yet is NOT a true germ layer?",
          "The acellular, non-living gelatinous mesoglea",
          ["The cellular mesoderm", "The true coelom", "The vertebral column"],
          "Mesoglea is a secreted jelly containing no organized cellular tissue layers.",
          "Mesoglea is non-cellular."),
        T("Which animal phylum is diploblastic?",
          "Cnidaria", ["Porifera", "Platyhelminthes", "Annelida"],
          "Cnidarians possess two germ layers (ectoderm and endoderm).",
          "Diploblasts have 2 layers."),
        T("Which of the following organs or tissues is derived from embryonic **mesoderm**?",
          "Skeletal muscle and circulatory blood vessels",
          ["Epidermal skin layer", "Brain and spinal cord", "Lining of the intestine"],
          "Mesoderm forms muscles, blood, bones, and kidneys; ectoderm forms nervous system and skin.",
          "Muscles and blood come from mesoderm."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "concept_explanation", ["mesoglea_cellular_misconception", "mesoderm_derivative_mismatch"])


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Sponges (Phylum Porifera) are described as functioning at a **cellular grade of organisation**. What does this mean?",
          "Their cells are specialized for different functions but are not organized into true tissues or embryonic germ layers",
          ["They consist of only a single cell", "Their cells form complex organs such as hearts and kidneys", "They possess three distinct embryonic germ layers"],
          "Sponges have division of labour among cells (e.g. choanocytes, amoebocytes) but lack true tissues.",
          "Cells without true tissues."),
        T("Which feature is absent in Porifera?",
          "Embryonic germ layers (ectoderm, mesoderm, endoderm)",
          ["Cellular specialization", "Mineral spicules for skeletal support", "Pores for water intake"],
          "Sponges do not form embryonic germ layers during development.",
          "No germ layers."),
        T("Water enters a sponge through small pores called ostia and exits through a large opening called the",
          "osculum", ["mouth", "anus", "coelom"],
          "Water flows into the spongocoel via ostia and leaves through the osculum.",
          "Water exit opening."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "concept_explanation", ["porifera_has_organs_error", "cellular_grade_definition_confusion"])


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("ectoderm", "Ectoderm", "forms the outer protective body wall"),
        ("mesoderm", "Solid mesoderm (mesenchyme)", "fills the space between body wall and gut with tissue, leaving no cavity"),
        ("endoderm", "Endoderm", "lines the branched digestive tract"),
        ("gut", "Gut lumen", "is the single-opening digestive cavity"),
    ]
    it = label_item(seed, r, parts, coelom_types_svg, {"kind": "acoelomate"}, "Acoelomate cross-section diagram", ["Coelom", "Pseudocoel"], "structure")
    return finish(seed, 17, S17, it, "diagram_labelling", ["acoelomate_has_cavity_error", "mesenchyme_identification_error"])


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("ectoderm", "Ectoderm", "forms the outer body covering"),
        ("mesoderm", "Mesoderm layer", "lines only the outer body wall and does not cover the gut"),
        ("pseudocoel", "Pseudocoel (false body cavity)", "is a fluid-filled cavity not completely surrounded by mesoderm"),
        ("endoderm", "Endoderm", "is the inner lining directly contacting the pseudocoelomic fluid"),
    ]
    it = label_item(seed, r, parts, coelom_types_svg, {"kind": "pseudocoelomate"}, "Pseudocoelomate cross-section diagram", ["True coelom", "Mesenchyme"], "structure")
    return finish(seed, 18, S18, it, "diagram_labelling", ["pseudocoelomate_lining_error", "true_vs_false_coelom_confusion"])


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("ectoderm", "Ectoderm", "is the outer epithelial body wall"),
        ("mesoderm", "Mesoderm (peritoneum)", "completely surrounds and lines the body cavity on all sides"),
        ("coelom", "True coelom", "is the fluid-filled body cavity enclosed entirely within mesoderm"),
        ("endoderm", "Endoderm", "lines the digestive gut tract"),
        ("mesentery", "Mesentery", "is the mesodermal membrane suspending the gut within the coelom"),
    ]
    it = label_item(seed, r, parts, coelom_types_svg, {"kind": "coelomate"}, "True coelomate cross-section diagram", ["Pseudocoel", "Mesoglea"], "structure")
    return finish(seed, 19, S19, it, "diagram_labelling", ["coelomate_mesodermal_lining_missed", "peritoneum_identification_error"])


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does a fluid-filled coelom enable **peristalsis** in the digestive tract of an animal like an earthworm?",
          "The coelomic cavity separates the gut muscles from the body wall, allowing the gut to contract independently of body movements",
          ["It replaces all muscle tissue with water", "It causes the gut to dissolve food using acid in the coelom", "It forces food backwards into the mouth"],
          "A coelom decouples gut motility (peristalsis) from body wall locomotion.",
          "Gut moves independently of outer wall."),
        T("In soft-bodied coelomate animals like earthworms, coelomic fluid under pressure acts as",
          "a hydrostatic skeleton against which body wall muscles push for locomotion",
          ["an internal bony skeleton", "an external chitinous shell", "a respiratory lung organ"],
          "Incompressible coelomic fluid forms a hydrostatic skeleton.",
          "Fluid skeleton."),
        T("Why cannot an acoelomate animal (e.g. flatworm) perform independent peristaltic gut waves?",
          "Because its gut wall is fused directly to solid mesodermal tissue without an intervening cavity",
          ["Because it lacks any digestive enzymes in the gut", "Because it is diploblastic", "Because it has no mouth"],
          "Without a separating cavity, gut movements distort the entire body.",
          "Solid tissue fuses gut to outer wall."),
    ]
    return finish(seed, 20, S20, pick(seed, v), "concept_explanation", ["coelom_peristalsis_link_missed", "hydrostatic_skeleton_error"])


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which of the following is an advantage provided by a true coelom to an organism?",
          "It provides space and fluid cushioning for internal organs to grow, shift, and operate without damage",
          ["It removes the need for oxygen intake", "It causes the animal to lose its bilateral symmetry", "It prevents all muscular contractions"],
          "The coelomic cavity cushions organs and provides room for enlargement and beating (e.g. heart).",
          "Organ protection and expansion."),
        T("In many coelomates, the coelomic fluid assists in internal transport by",
          "diffusing nutrients, dissolved gases, and metabolic wastes between the gut, organs, and body wall",
          ["producing digestive enzymes directly into the environment", "carrying out photosynthesis", "hardening into an exoskeleton"],
          "Coelomic fluid acts as a medium for nutrient and waste exchange.",
          "Transport medium."),
        T("An organism must be triploblastic before it can develop a true coelom. Why?",
          "Because a true coelom develops as a cavity completely enclosed within the mesoderm germ layer",
          ["Because diploblastic animals have no ectoderm", "Because coeloms only form in unicellular organisms", "Because mesoderm is absent in vertebrates"],
          "A true coelom is by definition surrounded by mesodermal epithelium.",
          "Coelom arises within mesoderm."),
    ]
    return finish(seed, 21, S21, pick(seed, v), "concept_explanation", ["coelom_cushioning_advantage_error", "triploblastic_requirement_missed"])


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("opening", "Single mouth/anus opening", "serves for both food ingestion and waste egestion"),
        ("cavity", "Gastrovascular cavity (blind gut)", "is the internal chamber where digestion occurs"),
        ("wall", "Body wall", "surrounds the blind sac"),
    ]
    it = label_item(seed, r, parts, gut_openings_svg, {"kind": "blind"}, "Blind gut cross-section diagram", ["Through-gut", "Anus"], "structure")
    return finish(seed, 22, S22, it, "diagram_labelling", ["blind_gut_single_opening_confusion", "mouth_anus_coincidence_error"])


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary physiological limitation of a **blind-ending gut** (one opening)?",
          "Food intake cannot occur continuously because indigestible waste must be expelled through the same opening before new food is taken in",
          ["Food moves too quickly through the digestive system to be absorbed", "Digestion cannot occur using enzymes", "The animal can only consume liquid water"],
          "A single opening requires batched, discontinuous feeding.",
          "Feeding must pause to void waste."),
        T("Why does a blind gut prevent regional specialisation of the digestive tract?",
          "Because food and waste mix in the same chamber, preventing specialized sequential compartments (e.g. stomach vs intestine)",
          ["Because the animal lacks cells", "Because enzymes cannot function in a blind gut", "Because blind guts only occur in plants"],
          "A single sac cannot maintain separate sequential chemical environments.",
          "One chamber mixes food and waste."),
        T("Which of the following phyla possesses a blind-ending gut with only one opening?",
          "Cnidaria and Platyhelminthes",
          ["Annelida and Chordata", "Arthropoda and Annelida", "Porifera and Chordata"],
          "Jellyfish and flatworms both digest food in a blind sac with one opening.",
          "Cnidarians and flatworms."),
    ]
    return finish(seed, 23, S23, pick(seed, v), "concept_explanation", ["blind_gut_efficiency_error", "phyla_with_blind_gut_mixup"])


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("mouth", "Mouth opening", "is the anterior entrance for continuous food ingestion"),
        ("anus", "Anus opening", "is the posterior exit for egesting indigestible waste"),
        ("stomach", "Specialised digestive region (stomach)", "carries out dedicated chemical and mechanical digestion"),
        ("wall", "Body wall", "is separated from the through-gut by a coelom"),
    ]
    it = label_item(seed, r, parts, gut_openings_svg, {"kind": "through"}, "Through-gut diagram with two openings", ["Blind gut", "Mesoglea"], "structure")
    return finish(seed, 24, S24, it, "diagram_labelling", ["through_gut_openings_swap", "one_way_flow_identification_error"])


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is a **through-gut** (two openings) a major evolutionary advancement over a blind gut?",
          "It allows continuous one-way processing of food and regional specialisation into organs like the crop, gizzard, stomach, and intestine",
          ["It allows food to be consumed and excreted through the mouth simultaneously", "It eliminates the need for circulatory blood vessels", "It forces all digestion to become extracellular in ocean water"],
          "A one-way tube allows sequential processing: mechanical breakdown, enzyme digestion, absorption, and egestion.",
          "Continuous one-way digestion and specialization."),
        T("In an earthworm (Phylum Annelida), which pair of specialized through-gut organs functions in temporary food storage and mechanical grinding respectively?",
          "Crop (storage) and gizzard (grinding)",
          ["Mouth (grinding) and anus (storage)", "Intestine (storage) and pharynx (grinding)", "Stomach (egestion) and oesophagus (absorption)"],
          "The crop stores food and the muscular gizzard grinds soil and detritus.",
          "Crop stores, gizzard grinds."),
        T("Which animal phyla possess a through-gut with separate mouth and anus openings?",
          "Annelida, Arthropoda, and Chordata",
          ["Porifera and Cnidaria", "Cnidaria and Platyhelminthes", "Porifera only"],
          "Higher bilaterians have a one-way alimentary canal.",
          "Segmented worms, arthropods, chordates."),
    ]
    return finish(seed, 25, S25, pick(seed, v), "concept_explanation", ["through_gut_advantage_error", "crop_gizzard_function_swap"])


BUILDERS_01_25: Dict[str, Any] = {
    f"01_{S01}": builder_01, f"02_{S02}": builder_02, f"03_{S03}": builder_03, f"04_{S04}": builder_04,
    f"05_{S05}": builder_05, f"06_{S06}": builder_06, f"07_{S07}": builder_07, f"08_{S08}": builder_08,
    f"09_{S09}": builder_09, f"10_{S10}": builder_10, f"11_{S11}": builder_11, f"12_{S12}": builder_12,
    f"13_{S13}": builder_13, f"14_{S14}": builder_14, f"15_{S15}": builder_15, f"16_{S16}": builder_16,
    f"17_{S17}": builder_17, f"18_{S18}": builder_18, f"19_{S19}": builder_19, f"20_{S20}": builder_20,
    f"21_{S21}": builder_21, f"22_{S22}": builder_22, f"23_{S23}": builder_23, f"24_{S24}": builder_24,
    f"25_{S25}": builder_25,
}
