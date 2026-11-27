"""Grade 11 Life Sciences Term 1: Biodiversity of plants (Archetypes 01-25)

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/02. Biodiversity of plants.md
Diagram Policy: VECTOR_2D_OR_GRAPH (seed-varied static 2D inline SVG in `diagram_spec`).

  01 Kingdom Plantae shared characteristics                 [text]
  02 Four divisions from whole-plant forms                  [panel SVG]
  03 Classification criteria for the divisions              [text]
  04 Cladogram: sequence of divisions                       [cladogram SVG]
  05 Cladogram: vascular tissue node                        [cladogram SVG]
  06 Cladogram: seeds and pollen node                       [cladogram SVG]
  07 Cladogram: flowers and fruit node                      [cladogram SVG]
  08 Aquatic-to-terrestrial transition                      [text]
  09 Bryophyte body: thallus, rhizoids, no true organs      [plant SVG]
  10 Bryophyte size limit without vascular tissue           [bar graph]
  11 Bryophyte gametophyte dominance                        [life-cycle SVG]
  12 Bryophyte motile sperm and water                       [text]
  13 Pteridophyte true organs                               [plant SVG]
  14 Pteridophyte sori, sporangia, spores                   [plant SVG]
  15 Pteridophyte vascular tissue, height and range         [text]
  16 Pteridophyte sporophyte dominance                      [life-cycle SVG]
  17 Gymnosperm true organs, needle leaves                  [plant SVG]
  18 Gymnosperm cones, naked seeds, wind pollination        [pine SVG]
  19 Gymnosperm tracheids, softwood                         [text]
  20 Gymnosperm representatives and commercial use          [text]
  21 Pine cold-habitat and winged-seed adaptations          [pine SVG]
  22 Pine as alien species                                  [text]
  23 Angiosperm defining features                           [plant SVG]
  24 Tap vs fibrous root systems                            [roots SVG]
  25 Angiosperm nodes, internodes, leaves                   [plant SVG]
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls11_biodiversity_plants_common import (
    T, bar_svg, cladogram_svg, finish, label_item, lifecycle_item, num_wrong, panel_svg, pick, pick_letters,
    pine_repro_svg, plant_svg, roots_svg,
)

S01 = "plantae_shared_characteristics_and_kingdom_membership"
S02 = "four_divisions_identified_from_whole_plant_forms"
S03 = "division_classification_criteria_vascular_organs_reproduction_water"
S04 = "cladogram_sequence_of_divisions_from_algal_ancestor"
S05 = "cladogram_vascular_tissue_innovation"
S06 = "cladogram_seed_and_pollen_innovation"
S07 = "cladogram_flower_and_fruit_innovation"
S08 = "aquatic_to_terrestrial_transition_adaptations"
S09 = "bryophyte_thallus_rhizoids_no_true_organs"
S10 = "bryophyte_lack_of_vascular_tissue_limits_size"
S11 = "bryophyte_gametophyte_dominance_dependent_sporophyte"
S12 = "bryophyte_motile_sperm_need_water_for_fertilisation"
S13 = "pteridophyte_true_organs_frond_rhizome_adventitious_roots"
S14 = "pteridophyte_sori_sporangia_and_spores"
S15 = "pteridophyte_vascular_tissue_height_and_range"
S16 = "pteridophyte_sporophyte_dominance_and_prothallus_limits"
S17 = "gymnosperm_true_organs_needle_leaves_cuticle"
S18 = "gymnosperm_cones_naked_seeds_wind_pollination"
S19 = "gymnosperm_tracheids_without_vessels_softwood"
S20 = "gymnosperm_representatives_and_pine_commercial_use"
S21 = "pine_cold_habitat_and_winged_seed_dispersal_adaptations"
S22 = "pine_alien_status_and_water_competition_with_indigenous_vegetation"
S23 = "angiosperm_defining_features_dominant_sporophyte_and_fruit"
S24 = "angiosperm_tap_versus_fibrous_root_systems"
S25 = "angiosperm_nodes_internodes_and_leaf_cuticle"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which set of features is shared by **all four divisions** of Kingdom Plantae?",
          "Multicellular, eukaryotic, cellulose cell walls and a life cycle with alternation of generations",
          ["Unicellular, prokaryotic, chitin cell walls and no chloroplasts",
           "Multicellular, eukaryotic, cellulose cell walls and production of flowers and fruit",
           "Multicellular, heterotrophic by ingestion, no cell walls and a nervous system"],
          "Mosses, ferns, conifers and flowering plants are all multicellular eukaryotes with cellulose walls and alternate between a sporophyte and a gametophyte.",
          "Think of features that mosses and flowering plants both have."),
        T("A learner claims that every plant produces seeds. Which fact shows the claim is wrong?",
          "Mosses and ferns are plants that reproduce by spores and never form seeds",
          ["Pine trees form male and female cones", "Flowering plants produce seeds inside fruit",
           "All plants have cellulose in their cell walls"],
          "Seeds occur only in gymnosperms and angiosperms; bryophytes and pteridophytes reproduce by spores.",
          "Which divisions are seedless?"),
        T("Of what substance are the cell walls of plants made?",
          "Cellulose", ["Chitin", "Peptidoglycan", "Glycogen"],
          "Plant cell walls are built from cellulose; chitin is found in fungi and peptidoglycan in bacteria.",
          "Fungi use chitin and bacteria use peptidoglycan."),
        T("Which statement about nutrition in Kingdom Plantae is correct?",
          "Most plants are autotrophs with chloroplasts, although a few angiosperms are parasitic or saprophytic",
          ["All plants are heterotrophs that digest food in a gut",
           "No plant can photosynthesise without a flower",
           "All plants feed by absorbing dead organic matter through hyphae"],
          "Chlorophyll-containing plants synthesise their own food; only a few angiosperms are parasites or saprophytes.",
          "Autotrophic means able to make its own food."),
        T("Plants are said to show 'alternation of generations'. What does this mean?",
          "A diploid spore-producing sporophyte alternates with a haploid gamete-producing gametophyte",
          ["Plants alternate between living in water and living on land each year",
           "A haploid sporophyte alternates with a diploid gametophyte",
           "Two parents alternate in producing the same offspring"],
          "The sporophyte (2n) makes spores by meiosis and the gametophyte (n) makes gametes, so the life cycle alternates.",
          "One generation is haploid, the other diploid."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["plant_kingdom_features_confusion", "seeds_present_in_all_plants_error"])


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["moss", "fern", "pine", "angio"])
    svg = panel_svg(letters, r)
    facts = [
        ("has no vascular tissue and no true roots, stems or leaves", "moss", "A moss is a non-vascular thallus-type plant."),
        ("has vascular tissue and true organs but reproduces by spores and forms no seeds", "fern", "A fern is a seedless vascular plant with fronds."),
        ("bears naked seeds on cones and does not produce flowers", "pine", "Pine is a gymnosperm with seeds exposed on cone scales."),
        ("produces flowers and has its seeds enclosed inside fruit", "angio", "A flowering plant is an angiosperm."),
        ("is a vascular plant whose male gametes still need water to reach the egg", "fern", "Ferns have vascular tissue but their motile sperm need water."),
        ("has a dominant, leafy gametophyte with a dependent sporophyte", "moss", "In mosses the gametophyte is dominant."),
    ]
    text, key, why = facts[seed % len(facts)]
    it = T(f"Four plants are drawn and each is given a letter. Which letter indicates the plant that {text}?",
           f"Plant {letters[key]}", [f"Plant {letters[k]}" for k in letters if k != key], why,
           "Match the feature to the division: moss, fern, pine or flowering plant.", svg, "Four whole plants with letters")
    return finish(seed, 2, S02, it, "diagram_identification", ["division_identification_error", "fern_vs_moss_confusion"])


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    divs = ["Bryophyta", "Pteridophyta", "Gymnospermae", "Angiospermae"]
    v = [
        T("Which set of characteristics is used to place a plant into one of the four divisions?",
          "Presence of xylem and phloem, true roots, stems and leaves, type of reproductive structures, and dependence on water for reproduction",
          ["Flower colour, leaf size, height and habitat only", "Number of chromosomes and DNA base sequence only",
           "Whether the plant is edible, medicinal or ornamental"],
          "Division placement relies on conducting tissue, true organs, reproductive structures and water dependence.",
          "Think of structural and reproductive features, not use or colour."),
        T("A plant has no xylem or phloem. To which division could it belong?", "Bryophyta", [d for d in divs if d != "Bryophyta"],
          "Only bryophytes lack vascular tissue.", "Which division has no conducting tissue?"),
        T("A plant has vascular tissue and true roots, stems and leaves, reproduces by spores in sori and forms no seeds. Which division is it?",
          "Pteridophyta", [d for d in divs if d != "Pteridophyta"],
          "Spores in sori with vascular tissue and no seeds describe ferns.", "Sori are found on fern fronds."),
        T("A plant has vascular tissue and its seeds sit exposed on the scales of cones. There are no flowers. Which division is it?",
          "Gymnospermae", [d for d in divs if d != "Gymnospermae"],
          "Naked seeds on cones are characteristic of gymnosperms.", "Naked seeds, no fruit."),
        T("A plant has vascular tissue, produces flowers and its seeds are enclosed in an ovary that becomes a fruit. Which division is it?",
          "Angiospermae", [d for d in divs if d != "Angiospermae"],
          "Flowers with seeds in fruit define angiosperms.", "Think of flowering plants."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_explanation", ["classification_criteria_confusion", "division_feature_mismatch"])


def _clad(seed: int, num: int, slug: str, key: str, variants, tags) -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["vascular", "seeds", "flowers"])
    svg = cladogram_svg(letters, r)
    stem, c, w, why, hint = pick(seed, variants)
    it = T(stem.format(L=letters[key]), c, w, why, hint, svg, "Cladogram of plant divisions")
    return finish(seed, num, slug, it, "cladogram_interpretation", tags)


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["bryo", "fern", "gymno", "angio"])
    svg = cladogram_svg(letters, r)
    facts = [
        ("the non-vascular land plants that branched off first", "bryo", "Bryophytes diverged first, before vascular tissue evolved."),
        ("the seedless vascular plants", "fern", "Pteridophytes (ferns) have xylem and phloem but no seeds."),
        ("the plants with pollen and naked seeds", "gymno", "Gymnosperms (conifers) have seeds not enclosed in fruit."),
        ("the plants with flowers and fruit that appeared most recently", "angio", "Angiosperms evolved last, gaining flowers and fruit."),
        ("the division that is most primitive among the four", "bryo", "Bryophytes are the most primitive land plants."),
        ("the division that is the sister group to all other vascular seedless plants plus seed plants, leading on to seed plants", "fern", "Ferns branch off after bryophytes and before the seed plants."),
    ]
    text, key, why = facts[seed % len(facts)]
    it = T(f"Each division in the cladogram is given a letter. Which letter indicates {text}?",
           f"Pointer {letters[key]}", [f"Pointer {letters[k]}" for k in letters if k != key], why,
           "Read the cladogram from the algal ancestor towards the tips in order of divergence.", svg, "Cladogram of plant divisions")
    return finish(seed, 4, S04, it, "cladogram_interpretation", ["cladogram_order_reversal", "division_sequence_confusion"])


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** marks the point where an important adaptation first appeared. Which adaptation is it?",
         "Vascular tissue (xylem and phloem)", ["Seeds", "Flowers and fruit", "Cellulose cell walls"],
         "The first marker after bryophytes branch off is vascular tissue.", "Bryophytes lack it; ferns have it."),
        ("Which groups possess the adaptation that appeared at pointer **{L}**?",
         "Pteridophytes, gymnosperms and angiosperms", ["Bryophytes only", "Bryophytes and pteridophytes only", "Angiosperms only"],
         "Vascular tissue is present in all divisions that branch after the bryophytes.", "Which groups come after the marker?"),
        ("What advantage resulted from the adaptation at pointer **{L}**?",
         "Plants could grow taller because conducting tissue transports water and food and gives support",
         ["Fertilisation no longer needed any water", "Flowers attracted pollinators", "The embryo became enclosed in a seed coat"],
         "Xylem and phloem transport water and sugars and support taller growth.", "Think about why ferns outgrow mosses."),
        ("Which pair of tissues evolved at pointer **{L}**?", "Xylem and phloem", ["Cuticle and stomata", "Rhizoids and thallus", "Sporangia and sori"],
         "Xylem carries water and phloem carries photosynthetic products.", "These are the two conducting tissues."),
    ]
    return _clad(seed, 5, S05, "vascular", v, ["vascular_tissue_node_misplaced", "bryophyte_has_xylem_error"])


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** marks the evolution of which key adaptation?", "Pollen and seeds", ["Vascular tissue", "Flowers and fruit", "Rhizoids"],
         "Between ferns and conifers the cladogram shows pollen and seeds appearing.", "Ferns have none; conifers have both."),
        ("Which groups possess the adaptation that appeared at pointer **{L}**?", "Gymnosperms and angiosperms",
         ["Pteridophytes and gymnosperms", "Bryophytes and gymnosperms", "Angiosperms only"],
         "Only seed plants (spermatophytes) came after this point.", "Which groups form seeds?"),
        ("What is the main advantage of the adaptation at pointer **{L}** for life on land?",
         "The embryo is protected from drying out and pollen carries sperm so water is not needed for fertilisation",
         ["Motile sperm can swim to the egg more easily", "The plant body becomes a thallus", "The plant can reproduce only asexually"],
         "A seed coat protects the embryo and pollen delivers the male gametes without liquid water.", "Think of desiccation and fertilisation."),
        ("What is the collective name for all plants that evolved the adaptation at pointer **{L}**?", "Spermatophytes",
         ["Bryophytes", "Pteridophytes", "Thallophytes"],
         "All seed-bearing plants are called spermatophytes.", "Sperma means seed."),
    ]
    return _clad(seed, 6, S06, "seeds", v, ["seed_node_misplaced", "gymnosperm_seed_enclosed_error"])


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        ("Pointer **{L}** marks the evolution of which key adaptation?", "Flowers and fruit", ["Vascular tissue", "Pollen and seeds", "Cellulose walls"],
         "The most recent marker leads to the angiosperms: flowers and fruit.", "Which group is last on the cladogram?"),
        ("Which division is the only one to possess the adaptation at pointer **{L}**?", "Angiosperms", ["Gymnosperms", "Pteridophytes", "Bryophytes"],
         "Only flowering plants form flowers and fruit.", "Conifers have cones, not flowers."),
        ("What is an advantage of the adaptation at pointer **{L}**?",
         "Flowers attract pollinators and the fruit protects the seeds and helps dispersal",
         ["Flowers make water unnecessary for photosynthesis", "Fruit replaces roots", "Flowers give bryophytes vascular tissue"],
         "Showy flowers draw pollinators; fruit encloses seeds and aids dispersal.", "Think pollination and dispersal."),
        ("How do the seeds of the group at pointer **{L}** differ from those of gymnosperms?",
         "They are enclosed in an ovary (fruit), whereas gymnosperm seeds are naked",
         ["They have no embryo", "They are formed without fertilisation", "They are produced on the underside of fronds"],
         "Angiosperm seeds are enclosed; gymnosperm seeds sit exposed on cone scales.", "Naked versus enclosed."),
    ]
    return _clad(seed, 7, S07, "flowers", v, ["flower_node_misplaced", "flowers_in_gymnosperms_error"])


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which adaptation helped early land plants reduce water loss from aerial parts?", "A waxy cuticle covering leaves and stems",
          ["Flagellated sperm swimming in soil water", "A thin body one cell layer thick", "Absence of any supporting tissue"],
          "A cuticle is waterproof and prevents desiccation.", "What coats the surface of land plants?"),
        T("On land, supporting tissue is more important than in water because", "water no longer holds the plant up, so tissues must provide support",
          ["light intensity is lower on land", "there is no gravity in air", "air contains no carbon dioxide"],
          "Aquatic algae are buoyed by water; land plants need rigid support.", "Think of buoyancy."),
        T("From which organisms are all plants thought to have evolved?", "Simple unicellular algae", ["Fungi", "Mosses", "Ferns"],
          "Plants evolved from simple unicellular algae.", "The ancestor lived in water."),
        T("Why is a seed an advantage on dry land?", "The embryo is enclosed in a protective coat that prevents it drying out",
          ["It lets sperm swim to the egg", "It removes the need for photosynthesis", "It makes the plant a thallus"],
          "A seed coat protects the embryo from desiccation.", "Consider the embryo's survival."),
        T("Which feature allowed plants to complete fertilisation without liquid water?", "Pollen grains carrying the male gametes",
          ["Rhizoids", "Sori", "A thallus"],
          "Pollen protects and transfers sperm cells, so water is not needed.", "Which structure carries sperm through air?"),
    ]
    return finish(seed, 8, S08, pick(seed, v), "concept_explanation", ["aquatic_land_adaptation_confusion", "cuticle_function_error"])


def _plant_item(seed: int, num: int, slug: str, group: str, parts, tags, modality="diagram_labelling", extra=()):
    r = random.Random(seed)
    it = label_item(seed, r, parts, plant_svg, {"group": group}, f"Sketch of a {group} plant with pointers", extra)
    return finish(seed, num, slug, it, modality, tags)


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("leaflets", "Leaflets (leaf-like structures of the gametophyte)", "absorb water directly because there is no waxy cuticle"),
        ("rhizoid", "Rhizoids", "anchor the plant to the substrate"),
        ("seta", "Stalk of the sporophyte", "holds the spore capsule upright and depends on the gametophyte"),
        ("capsule", "Spore capsule (sporangium)", "produces the spores"),
    ]
    return _plant_item(seed, 9, S09, "moss", parts, ["rhizoids_are_roots_error", "moss_leaves_true_leaves_error"],
                       extra=["True root", "Vascular bundle"])


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    moss = r.randint(6, 18)
    fern = r.randint(5, 9) * 10
    maize = r.randint(18, 26) * 10
    sap = r.randint(10, 16) * 10
    vals = [moss, fern, maize, sap]
    tallest = max(vals)
    svg = bar_svg(["P", "Q", "R", "S"], vals, r, 300, "Height (cm)", "Plant")
    lead = "Plant P is a moss, Q a fern, R a maize plant and S a pine sapling. "
    fac = round(tallest / moss, 1)
    items = [
        T(lead + "Which statement best explains why P reaches only a small height?",
          "It has no xylem or phloem, so water, food and support cannot be moved efficiently to a great height",
          ["It has no chlorophyll", "It produces seeds that use up its energy", "It has a thick waxy cuticle that blocks growth"],
          "Mosses lack conducting and supporting tissue, which limits their size (< 20 cm).", "Which tissue do ferns and maize have that mosses lack?",
          svg),
        T(lead + "How many times taller is the tallest plant than moss P (one decimal place)?", f"{fac} times",
          num_wrong(fac, [round(moss / tallest, 2), round(tallest - moss, 1), round(tallest / fern, 1), fac + 1.5, fac - 1.2], lambda x: f"{x} times"),
          f"Tallest = {tallest} cm; {tallest} ÷ {moss} = {fac}.", "Divide the tallest height by the moss height.", svg),
        T(lead + "What is the difference in height (in cm) between fern Q and moss P?", f"{fern - moss} cm",
          num_wrong(fern - moss, [fern + moss, moss, fern, fern - moss + 10, fern - moss - 10], lambda x: f"{int(x)} cm"),
          f"{fern} - {moss} = {fern - moss} cm.", "Subtract the smaller height from the larger.", svg),
        T(lead + "Express the height of moss P as a percentage of fern Q (nearest whole number).", f"{round(moss / fern * 100)}%",
          num_wrong(round(moss / fern * 100), [round(fern / moss * 100), round(moss / tallest * 100), 100 - round(moss / fern * 100), round(moss / fern * 100) + 7, round(moss / fern * 100) + 12], lambda x: f"{int(x)}%"),
          f"({moss} ÷ {fern}) × 100 = {round(moss / fern * 100)}%.", "Part ÷ whole × 100.", svg),
    ]
    it = pick(seed, items)
    it["svg"] = svg
    it["alt"] = "Bar graph of plant heights"
    return finish(seed, 10, S10, it, "graph_data_analysis", ["bryophyte_size_cause_error", "ratio_inversion_error"])


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    facts = [
        ("the dominant generation of a moss, a green leafy plant that photosynthesises", "gam"),
        ("the generation of a moss that is totally dependent on the other for food and water", "spo"),
        ("the generation of a moss that produces the motile male gametes", "gam"),
        ("the generation of a moss that produces spores in a capsule", "spo"),
        ("the process in which a swimming sperm reaches the egg through a film of water", "fert"),
    ]
    return finish(seed, 11, S11, lifecycle_item(seed, r, facts, dom="gam"), "life_cycle_interpretation",
                  ["bryophyte_dominant_generation_error", "sporophyte_independent_in_moss_error"])


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why do mosses need water for fertilisation?", "Their male gametes are motile and must swim to the female gamete",
          ["Their eggs float away without water", "Water is needed to form pollen", "Water is needed to dry the seeds"],
          "Moss sperm swim through a film of water to the egg.", "What kind of gamete swims?"),
        T("Which divisions are still dependent on water for fertilisation?", "Bryophytes and pteridophytes",
          ["Gymnosperms and angiosperms", "Bryophytes and gymnosperms", "Pteridophytes and angiosperms"],
          "Ferns and mosses both have motile sperm.", "Seed plants are no longer dependent."),
        T("Which divisions fertilise without needing liquid water?", "Gymnosperms and angiosperms",
          ["Bryophytes and pteridophytes", "Bryophytes only", "Pteridophytes only"],
          "Pollen grains carry the sperm so water is not needed.", "Think of pollen."),
        T("In a pine, which structure protects the male gametes on their way to the ovule?", "The pollen grain",
          ["The sorus", "The rhizoid", "The spore capsule"],
          "Pollen protects and transfers sperm cells through the air.", "Which structure does the wind carry?"),
    ]
    return finish(seed, 12, S12, pick(seed, v), "concept_explanation", ["motile_gamete_water_link_missed", "seed_plants_need_water_error"])


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("frond", "Frond (compound leaf)", "is a leaf divided into leaflets and covered by a waxy cuticle"),
        ("rhizome", "Rhizome (horizontal stem)", "is the horizontal stem protected by brown scale-like leaves"),
        ("root", "Adventitious root", "arises from the stem and absorbs water for the plant"),
        ("sorus", "Sorus (cluster of sporangia)", "is a cluster of sporangia on the underside of a leaflet"),
    ]
    return _plant_item(seed, 13, S13, "fern", parts, ["fern_stem_vs_root_confusion", "frond_function_error"], extra=["Rhizoid"])


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["sorus"])
    svg = plant_svg("fern", letters, r)
    L = letters["sorus"]
    v = [
        T(f"Pointer **{L}** indicates structures on the underside of a fern frond. What are they called?", "Sori (clusters of sporangia)",
          ["Cones", "Rhizoids", "Anthers"], "Sori are clusters of sporangia under the fern leaf.", "Spore-producing clusters.", svg),
        T(f"Each structure at pointer **{L}** contains many sporangia. What do the sporangia produce?", "Haploid spores",
          ["Seeds", "Pollen grains", "Diploid zygotes"], "Sporangia produce spores by meiosis.", "Sporangium means spore case.", svg),
        T(f"A spore released from the structure at pointer **{L}** lands on damp soil. What does it grow into?",
          "A small haploid prothallus (gametophyte)", ["A seed", "A new frond directly", "A diploid zygote"],
          "Fern spores germinate into the gametophyte called a prothallus.", "Spores are haploid and start the gametophyte.", svg),
        T(f"Ferns have sori (pointer **{L}**) yet form no seeds or fruit. Why?",
          "Their reproductive units are spores in sporangia; seeds occur only in gymnosperms and angiosperms",
          ["Sori are used only for photosynthesis", "Ferns have no sporophyte generation", "Ferns are flowering plants that lost their fruit"],
          "Seeds are restricted to gymnosperms and angiosperms.", "Ferns are spore-bearing.", svg),
        T(f"On which part of the fern are the structures at pointer **{L}** found?", "On the under-surface of the leaves (fronds)",
          ["On the rhizome", "On the adventitious roots", "At the tip of the rhizoids"],
          "Sori sit under the fronds.", "Look at which organ bears them.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Fern with one pointer"
    return finish(seed, 14, S14, it, "diagram_interpretation", ["sori_are_seeds_error", "spore_vs_gamete_confusion"])


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    lo, hi = r.choice([1, 2, 4, 5]), r.choice([15, 18, 20, 25])
    ratio = hi * 100 // lo
    items = [
        T(f"Ferns range from tiny plants of only {lo} cm to tree ferns {hi} m tall. How many times taller is the largest fern than the smallest?",
          f"{ratio:,} times".replace(",", " "),
          num_wrong(ratio, [hi // lo, hi * lo, ratio * 10, ratio // 10, ratio + 500], lambda x: f"{int(x):,} times".replace(",", " ")),
          f"{hi} m = {hi * 100} cm; {hi * 100} ÷ {lo} = {ratio}.", "Convert metres to centimetres first."),
        T("Why can ferns grow taller than mosses?", "They have xylem and phloem that transport water and food and support the plant",
          ["They produce seeds inside fruit", "They absorb water over the whole thallus", "They have a dominant gametophyte"],
          "Vascular tissue allows height; mosses lack it.", "Which tissue do ferns have that mosses lack?"),
        T("Which tissue in ferns transports photosynthetic products?", "Phloem", ["Xylem", "Rhizoid", "Cuticle"],
          "Phloem moves sugars; xylem moves water.", "Water is xylem; food is phloem."),
        T("Which of these is a true root-like structure that has xylem and phloem?", "An adventitious root of a fern",
          ["A rhizoid of a moss", "The thallus of a moss", "The prothallus of a fern"],
          "Fern adventitious roots contain vascular tissue; rhizoids do not.", "True roots have vascular tissue."),
    ]
    return finish(seed, 15, S15, pick(seed, items), "numeric_and_concept", ["unit_conversion_slip_in_height_ratio", "xylem_phloem_swap_error"])


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    facts = [
        ("the dominant generation of a fern, with true roots, stems and fronds", "spo"),
        ("the generation of a fern that bears sori with sporangia", "spo"),
        ("the small prothallus generation that lacks vascular tissue and a cuticle", "gam"),
        ("the generation of a fern that, once mature, no longer depends on the other for food and water", "spo"),
        ("the step in which meiosis in sporangia produces haploid spores", "meio"),
    ]
    return finish(seed, 16, S16, lifecycle_item(seed, r, facts, dom="spo"), "life_cycle_interpretation",
                  ["fern_dominant_generation_error", "prothallus_vs_frond_confusion"])


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("needle", "Needle-like leaves", "have a cuticle and a small surface area, which reduces water loss"),
        ("trunk", "Woody stem (trunk)", "contains xylem made only of tracheids"),
        ("root", "Root system", "is extensive and takes up large volumes of water"),
        ("cone", "Cone", "bears the seeds on exposed scales"),
    ]
    return _plant_item(seed, 17, S17, "pine", parts, ["pine_leaves_not_true_leaves_error", "pine_has_flowers_error"], extra=["Frond"])


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("male_cone", "Male cone", "produces pollen that the wind carries to the female cone"),
        ("female_cone", "Female cone", "carries the ovules and develops into the large woody cone"),
        ("seed", "Winged seed", "has a wing and is dispersed by the wind"),
        ("scale", "Cone scale", "bears the exposed 'naked' seeds"),
    ]
    it = label_item(seed, r, parts, pine_repro_svg, None, "Pine reproductive structures with pointers", ["Sorus", "Anther"])
    return finish(seed, 18, S18, it, "diagram_labelling", ["male_female_cone_swap", "pollen_by_water_in_pine_error"])


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Pine wood is softer than the wood of flowering trees because its xylem has", "only tracheids and no vessel elements",
          ["only vessel elements and no tracheids", "no xylem at all", "phloem fibres instead of tracheids"],
          "Gymnosperm xylem consists of tracheids only, producing softer wood.", "Softwood versus hardwood."),
        T("Which tissue transports water in a pine tree?", "Xylem tracheids", ["Phloem tracheids", "Rhizoids", "Sori"],
          "Water moves through xylem tracheids.", "Which tissue carries water?"),
        T("Which statement is true of the xylem of angiosperms but not of gymnosperms?", "It contains vessel elements in addition to tracheids",
          ["It transports sugars", "It is absent in the roots", "It is made of dead cells only in mosses"],
          "Angiosperm xylem has vessel elements as well as tracheids.", "What do pines lack?"),
        T("Phloem in a pine tree transports", "photosynthetic products (sugars)", ["water from the roots", "pollen to the cone", "spores to the soil"],
          "Phloem carries food made in the leaves.", "Xylem water, phloem food."),
    ]
    return finish(seed, 19, S19, pick(seed, v), "concept_explanation", ["tracheid_vessel_confusion", "xylem_phloem_swap_error"])


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which group of organisms contains strictly gymnosperm representatives?",
          "Cycads, Ginkgo biloba, Welwitschia and conifers (pines)",
          ["Mosses, liverworts, hornworts and green algae",
           "Tree ferns, bracken ferns and horsetails",
           "Proteas, maize, grasses and acacia trees"],
          "Cycads, ginkgo, Welwitschia and conifers are all seed plants lacking flowers and fruits.",
          "Look for non-flowering seed plants."),
        T("In South African commercial forestry, Pinus species are planted across vast timber estates. What is the primary industrial output harvested from these gymnosperm plantations?",
          "Timber for construction, furniture and cellulose pulp for paper manufacturing",
          ["Fresh edible orchard fruit crops",
           "Nitrogen-fixing organic fertilisers",
           "Biofuel extracted from nectar-producing floral glands"],
          "Pine plantations yield softwood lumber and pulp for paper production.",
          "Consider the commercial uses of softwood forestry."),
        T("Culinary pine nuts used in cooking represent which botanical structure of gymnosperms?",
          "Seeds developed on the scales of female cones",
          ["Fleshy pericarp fruits formed from a ripened floral ovary",
           "Spore capsules derived from a diploid seta",
           "Vegetative runner stems produced by mitosis"],
          "Pine nuts are true seeds produced on the ovuliferous scales of female cones; gymnosperms never produce fruit.",
          "Conifers make seeds, not fruit."),
        T("Gymnosperms do not form floral ovaries or pericarp fruits. In which structures do they bear their exposed ovules and seeds?",
          "Woody or fleshy cones (strobili)",
          ["Microscopic sori on the underside of fronds",
           "Terminal capsules supported by a bryophyte stalk",
           "Swollen hypanthium floral receptacles"],
          "Gymnosperm reproductive structures are male and female cones.",
          "Think of pine strobili."),
    ]
    return finish(seed, 20, S20, pick(seed, v), "concept_explanation", ["gymnosperm_example_mixup", "pine_nut_fruit_error"])


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    L1 = pick_letters(r, ["seed"])
    L2 = pick_letters(r, ["scale"])
    L3 = pick_letters(r, ["needle"])
    s_seed, s_scale = pine_repro_svg(L1, r), pine_repro_svg(L2, r)
    s_pine = plant_svg("pine", L3, r)
    v = [
        T(f"Why is the wing on the structure at pointer **{L1['seed']}** an advantage?",
          "Wind carries the seed away from the parent, reducing competition for light, water and nutrients",
          ["It lets the seed swim to the egg", "It protects the seed in a fruit", "It stores food for the embryo"],
          "A winged seed is wind-dispersed away from the shade and competition of the mother tree.", "Think about seed germinating under the parent.", s_seed),
        T(f"The seeds of the pine are called 'naked' (pointer **{L2['scale']}** marks the part that bears them). Why?",
          "They are not enclosed in a fruit but sit exposed on cone scales",
          ["They have no seed coat", "They have no embryo", "They are shed without any cone"],
          "Gymnosperm means naked seed.", "Compare with seeds inside fruit.", s_scale),
        T(f"The leaves at pointer **{L3['needle']}** are needle-like. How does this help the pine in its cold winter habitat?",
          "The reduced volume prevents ice crystals forming inside the leaves, which would damage them",
          ["It increases water loss through the leaves", "It lets snow collect on the branches", "It allows the leaves to absorb more water"],
          "Small leaves reduce the volume of water that can freeze inside tissue.", "Ice crystals damage cells.", s_pine),
        T(f"The crown of the tree at pointer **{L3['needle']}** is conical. What is the advantage of this shape?",
          "Snow slides off instead of collecting on the branches", ["It increases the number of flowers", "It lets the roots grow wider",
                                                                    "It produces seeds inside fruit"],
          "The shape of the tree stops snow collecting on the branches.", "Think of heavy snow.", s_pine),
        T(f"Pollen from a male cone reaches the female cone, which bears the structures at pointer **{L2['scale']}**. How is pollen transferred?",
          "By wind, so fertilisation is independent of water", ["By swimming sperm in a film of water", "By birds only", "By the sori"],
          "Pine pollen is wind-carried.", "No flowers, no insects needed.", s_scale),
    ]
    it = pick(seed, v)
    it["alt"] = "Pine structure sketch with pointer"
    return finish(seed, 21, S21, it, "diagram_interpretation", ["winged_seed_function_error", "needle_leaf_adaptation_error"])


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why are pine plantations a threat to indigenous vegetation in South Africa?",
          "Pines are not indigenous and their extensive root systems take up more water, out-competing local plants",
          ["Pines release spores that kill other plants", "Pines have no roots and rely on rain", "Pines add large amounts of nitrogen to the soil"],
          "Alien pines compete strongly for water.", "Think water use."),
        T("If a pine seed germinates directly under its parent, what is the most likely outcome?",
          "It grows in shade and competes with the parent for water and nutrients",
          ["It receives more light than any other seedling", "It fertilises itself immediately", "It forms a fruit"],
          "Dispersal away from the parent reduces shade and competition.", "Why are seeds dispersed?"),
        T("Which term describes a species that does not occur naturally in South Africa, such as the pine?", "Alien (non-indigenous)",
          ["Endemic", "Indigenous", "Extinct"],
          "Pines come from other regions; they are alien species here.", "Endemic means found only in one place."),
        T("Which management step best protects streams and indigenous plants from invasive alien pines?",
          "Removing the invasive alien trees", ["Planting more alien pines", "Burning all indigenous plants", "Draining the streams"],
          "Clearing aliens restores water for indigenous vegetation.", "Remove the competitor."),
    ]
    return finish(seed, 22, S22, pick(seed, v), "application_reasoning", ["alien_vs_endemic_confusion", "pine_water_use_underestimated"])


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("flower", "Flower", "contains the reproductive organs and later produces the fruit that encloses the seeds"),
        ("leaf", "Leaf", "is covered by a waxy cuticle to prevent excessive loss of water"),
        ("root", "Root", "absorbs water and dissolved mineral salts and anchors the plant"),
        ("node", "Node", "is the part of the stem where leaves form"),
    ]
    return _plant_item(seed, 23, S23, "angio", parts, ["flower_vs_cone_error", "angiosperm_seed_naked_error"], extra=["Cone"])


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    order = ["tap", "fibrous"]
    r.shuffle(order)
    letters = pick_letters(r, ["tap", "fibrous"])
    svg = roots_svg(order, letters, r)
    kind = ["tap", "fibrous"][(seed // 2) % 2]
    L = letters[kind]
    nm = "Tap root system" if kind == "tap" else "Fibrous (adventitious) root system"
    other = "Fibrous (adventitious) root system" if kind == "tap" else "Tap root system"
    grp = "Dicotyledons" if kind == "tap" else "Monocotyledons"
    v = [
        T(f"Name the root system indicated by pointer **{L}**.", nm, [other, "Rhizoid system", "Rhizome system"],
          "A single vertical primary root is a tap root; many thin branching roots from the stem form a fibrous system.", "Count the main roots.", svg),
        T(f"Which plants typically have the root system indicated by pointer **{L}**?", grp,
          [g for g in ("Dicotyledons", "Monocotyledons") if g != grp] + ["Bryophytes", "Gymnosperms only"],
          "Tap roots are common in dicots; fibrous roots are common in monocots.", "Maize and grasses are monocots.", svg),
        T(f"The root system at pointer **{L}** is described as", ("having a main root growing vertically downward" if kind == "tap" else "formed by many thin, moderately branching roots from the stem"),
          [("formed by many thin, moderately branching roots from the stem" if kind == "tap" else "having a main root growing vertically downward"),
           "made of rhizoids without vascular tissue", "found only in bryophytes"],
          "Match the description to the drawn pattern.", "Primary root present or not?", svg),
        T(f"Which crop most likely has the root system at pointer **{L}**?", ("A bean plant (dicotyledon)" if kind == "tap" else "A maize plant (monocotyledon)"),
          [("A maize plant (monocotyledon)" if kind == "tap" else "A bean plant (dicotyledon)"), "A moss", "A fern gametophyte"],
          "Beans are dicots with tap roots; maize is a monocot with fibrous roots.", "Pulses versus grains.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Two root systems with letters"
    return finish(seed, 24, S24, it, "diagram_interpretation", ["tap_fibrous_swap_error", "monocot_dicot_root_mismatch"])


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    la = {k: pick_letters(r, [k])[k] for k in ("node", "internode", "leaf", "flower", "root")}
    sv = {k: plant_svg("angio", {k: la[k]}, r) for k in la}
    v = [
        T(f"Leaves form at the part of the stem indicated by pointer **{la['node']}**. What is it called?", "Node",
          ["Internode", "Rhizome", "Rhizoid"], "Leaves arise at nodes.", "Region of attachment.", sv["node"]),
        T(f"What is the stem region indicated by pointer **{la['internode']}** called?", "Internode",
          ["Node", "Adventitious root", "Frond"], "The stem between two successive nodes is an internode.", "Between nodes.", sv["internode"]),
        T(f"What is the function of the waxy cuticle that covers the organ at pointer **{la['leaf']}**?", "It prevents excessive loss of water by evaporation",
          ["It absorbs mineral salts", "It attracts pollinators", "It anchors the plant"],
          "A waxy cuticle reduces evaporation.", "Cuticle means waterproof layer.", sv["leaf"]),
        T(f"The reproductive structure at pointer **{la['flower']}** replaces which structure of gymnosperms?", "The cone",
          ["The sorus", "The rhizoid", "The frond"], "Angiosperms produce flowers instead of cones.", "Cones versus flowers.", sv["flower"]),
        T(f"What is the function of the structure at pointer **{la['root']}**?", "To absorb water and dissolved mineral salts",
          ["To produce spores", "To make pollen", "To store seeds in a fruit"], "Roots absorb water and mineral salts.", "Think underground.", sv["root"]),
    ]
    it = pick(seed, v)
    it["alt"] = "Flowering plant with one pointer"
    return finish(seed, 25, S25, it, "diagram_interpretation", ["node_internode_swap_error", "cuticle_function_error"])


BUILDERS_01_25: Dict[str, Any] = {
    f"01_{S01}": builder_01, f"02_{S02}": builder_02, f"03_{S03}": builder_03, f"04_{S04}": builder_04,
    f"05_{S05}": builder_05, f"06_{S06}": builder_06, f"07_{S07}": builder_07, f"08_{S08}": builder_08,
    f"09_{S09}": builder_09, f"10_{S10}": builder_10, f"11_{S11}": builder_11, f"12_{S12}": builder_12,
    f"13_{S13}": builder_13, f"14_{S14}": builder_14, f"15_{S15}": builder_15, f"16_{S16}": builder_16,
    f"17_{S17}": builder_17, f"18_{S18}": builder_18, f"19_{S19}": builder_19, f"20_{S20}": builder_20,
    f"21_{S21}": builder_21, f"22_{S22}": builder_22, f"23_{S23}": builder_23, f"24_{S24}": builder_24,
    f"25_{S25}": builder_25,
}
