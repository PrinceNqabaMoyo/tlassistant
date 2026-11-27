"""Grade 11 Life Sciences Term 1: Biodiversity of plants (Archetypes 26-50)

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/02. Biodiversity of plants.md
Diagram Policy: VECTOR_2D_OR_GRAPH (seed-varied static 2D inline SVG in `diagram_spec`).

  26 Decreasing water dependence across divisions         [text]
  27 Alternation of generations: ploidy and process terms [life-cycle SVG]
  28 Chromosome number through the life cycle             [life-cycle SVG, numeric]
  29 Dominant generation across divisions                 [life-cycle SVG]
  30 Asexual vs sexual reproduction trade-offs            [text]
  31 Flower whorls                                        [flower SVG]
  32 Stamen: anther, filament, pollen                     [flower SVG]
  33 Pistil: stigma, style, ovary, ovules                 [flower SVG]
  34 Receptacle, pedicel and perianth                     [flower SVG]
  35 Pollination: self vs cross                           [text]
  36 Preventing self-pollination                          [text]
  37 Insect-pollinated flower adaptations                 [flower SVG]
  38 Bird-pollinated flower adaptations                   [flower SVG]
  39 Wind-pollinated flower adaptations                   [flower SVG]
  40 Identify pollinator from floral structure            [flower SVG]
  41 Pollen grain surface and quantity                    [pollen SVG]
  42 Pollen tube and double fertilisation                 [fertilisation SVG]
  43 Seed and fruit origin                                [flower SVG]
  44 Dicot seed structure                                 [seed SVG]
  45 Monocot seed and monocot/dicot contrast              [seed SVG]
  46 Seed banks: purpose and storage                      [bar graph]
  47 Seeds as food: pulses, grains, endemic crops         [text]
  48 Phylogenetic tree reading                            [phylogeny SVG]
  49 Investigation: seed germination requirements         [tube SVG]
  50 Investigation: pollen tube germination, dissection   [bar graph / flower SVG]
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.life_sciences.ls11_biodiversity_plants_common import (
    T, bar_svg, fert_svg, finish, flower_svg, label_item, lifecycle_item, lifecycle_svg, num_wrong, phylo_svg,
    pick, pick_letters, pollen_svg, seed_svg, tubes_svg,
)

S26 = "water_dependence_gradient_bryophytes_to_angiosperms"
S27 = "alternation_of_generations_ploidy_and_process_terms"
S28 = "chromosome_number_through_the_life_cycle_calculation"
S29 = "dominant_generation_comparison_across_divisions"
S30 = "asexual_versus_sexual_reproduction_trade_offs_in_plants"
S31 = "flower_whorls_calyx_corolla_androecium_gynoecium"
S32 = "stamen_structure_anther_filament_and_pollen_production"
S33 = "pistil_structure_stigma_style_ovary_and_ovules"
S34 = "receptacle_pedicel_and_perianth_of_the_flower"
S35 = "pollination_definition_self_versus_cross_and_genetic_diversity"
S36 = "mechanisms_preventing_self_pollination"
S37 = "insect_pollinated_flower_adaptations"
S38 = "bird_pollinated_flower_adaptations"
S39 = "wind_pollinated_flower_adaptations"
S40 = "identify_pollination_agent_from_floral_structure"
S41 = "pollen_grain_surface_and_quantity_wind_versus_animal"
S42 = "fertilisation_pollen_tube_and_double_fertilisation"
S43 = "seed_and_fruit_origin_from_ovule_and_ovary"
S44 = "dicotyledon_seed_testa_cotyledons_plumule_radicle"
S45 = "monocotyledon_seed_endosperm_and_monocot_dicot_contrast"
S46 = "seed_banks_purpose_and_storage_conditions"
S47 = "seeds_as_food_pulses_grains_and_endemic_crops"
S48 = "phylogenetic_tree_common_ancestors_and_divergence_times"
S49 = "investigation_seed_germination_requirements_and_controls"
S50 = "investigation_pollen_tube_germination_and_flower_dissection"


def _fl(seed: int, kind: str, keys: List[str], salt: int = 0):
    r = random.Random(seed * 31 + salt)
    letters = pick_letters(r, list(keys))
    return letters, flower_svg(letters, r, kind)


def _flower_label(seed: int, kind: str, parts, noun: str, extra=()):
    r = random.Random(seed)
    return label_item(seed, r, parts, flower_svg, {"kind": kind}, "Flower sketch with lettered pointers", extra, noun)


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Arrange the divisions from the LEAST to the MOST adapted to life on dry land.",
          "Bryophytes, pteridophytes, then gymnosperms and angiosperms",
          ["Angiosperms, gymnosperms, pteridophytes, then bryophytes", "Pteridophytes, bryophytes, then angiosperms and gymnosperms",
           "Gymnosperms, bryophytes, angiosperms, then pteridophytes"],
          "Dependence on water decreased from bryophytes through ferns to the seed plants.", "Which group needs water most?"),
        T("Which two features are absent in bryophytes but present in pteridophytes and help them tolerate drier conditions?",
          "A waxy cuticle on the leaves and vascular tissue", ["Pollen grains and seeds", "Flowers and fruit", "Rhizoids and a thallus"],
          "Ferns have a cuticle and xylem and phloem.", "Think about water loss and transport."),
        T("Which division is the LEAST adapted to surviving dry conditions?", "Bryophytes", ["Pteridophytes", "Gymnosperms", "Angiosperms"],
          "Bryophytes have no cuticle, supporting tissue or vascular tissue and have motile sperm.", "They need water for fertilisation."),
        T("Which adaptation is shared by gymnosperms and angiosperms but is absent in ferns?",
          "An embryo enclosed in a seed and pollen grains that remove the need for water in fertilisation",
          ["A thallus without true organs", "Motile male gametes", "A dominant gametophyte"],
          "Seeds and pollen are found only in seed plants.", "What do seed plants have that ferns lack?"),
        T("Why is the sporophyte of a bryophyte limited in survival on dry land?", "It is totally dependent on the gametophyte for food and water",
          ["It is the dominant, tree-like generation", "It has xylem and phloem", "It is covered by a thick cuticle"],
          "The moss sporophyte cannot feed or water itself.", "Which generation does it rely on?"),
    ]
    return finish(seed, 26, S26, pick(seed, v), "concept_explanation", ["water_dependence_order_reversed", "fern_independent_of_water_error"])


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    facts = [
        ("the haploid generation, whose cells contain n chromosomes", "gam"),
        ("the diploid generation, whose cells contain 2n chromosomes", "spo"),
        ("the generation that produces gametes by mitosis", "gam"),
        ("the generation that produces spores by meiosis", "spo"),
        ("the fusion of two haploid gametes to form a diploid zygote", "fert"),
        ("the process that forms haploid spores from diploid cells", "meio"),
    ]
    return finish(seed, 27, S27, lifecycle_item(seed, r, facts, dom="equal"), "life_cycle_interpretation",
                  ["haploid_diploid_generation_swap", "meiosis_fertilisation_arrow_swap"])


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    n = r.choice([5, 6, 7, 8, 9, 10, 11, 12, 14, 16, 21])
    diploid = 2 * n
    fmt = lambda x: f"{int(x)} chromosomes"
    letters = pick_letters(r, ["gam", "spo", "fert", "meio"])
    svg_g = lifecycle_svg(letters, r, "equal", "gam", n)
    svg_s = lifecycle_svg(letters, r, "equal", "spo", diploid)
    v = [
        T(f"The cells of a gametophyte have {n} chromosomes (shown in the sketch). How many chromosomes are in a cell of the sporophyte that grows from the zygote?",
          fmt(diploid), num_wrong(diploid, [n, diploid + n, diploid * 2, n // 2 + 1, diploid - 2], fmt),
          f"Fertilisation joins two haploid gametes: {n} + {n} = {diploid}.", "Zygote is diploid.", svg_g),
        T(f"Sporophyte cells have {diploid} chromosomes (shown in the sketch). How many chromosomes are in each gamete produced by the gametophyte?",
          fmt(n), num_wrong(n, [diploid, n * 3, n + 2, diploid * 2, n - 1], fmt),
          f"Gametes are haploid: {diploid} ÷ 2 = {n}.", "Halve the diploid number.", svg_s),
        T(f"Gametophyte cells have {n} chromosomes (shown in the sketch). Meiosis in the sporophyte forms spores. How many chromosomes does each spore contain?",
          fmt(n), num_wrong(n, [diploid, n * 3, n + 3, diploid + 2, max(n - 2, 1)], fmt),
          f"Spores are haploid, like the gametophyte they grow into: {n} chromosomes.", "Spores grow into the gametophyte.", svg_g),
        T(f"Sporophyte cells have {diploid} chromosomes (shown in the sketch). How many chromosomes are present in a spore mother cell just before meiosis?",
          fmt(diploid), num_wrong(diploid, [n, diploid * 2, diploid + 2, n * 3, diploid - 4], fmt),
          f"Spore mother cells are diploid sporophyte cells: {diploid} chromosomes.", "Meiosis starts from diploid.", svg_s),
    ]
    it = pick(seed, v)
    it["alt"] = "Life cycle with chromosome number"
    return finish(seed, 28, S28, it, "numeric_life_cycle", ["haploid_diploid_number_swap", "meiosis_halving_missed"])


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    s_gam = lifecycle_svg({}, r, "gam")
    s_spo = lifecycle_svg({}, r, "spo")
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: T("In this life cycle the gametophyte generation is drawn much larger than the sporophyte. Which division is it typical of?",
                  "Bryophytes", ["Pteridophytes", "Gymnosperms", "Angiosperms"],
                  "Only bryophytes have a dominant gametophyte.", "Mosses are leafy gametophytes.", s_gam, "Life cycle with large gametophyte"),
        lambda: T("In this life cycle the sporophyte is dominant. Which plant shows this pattern?", "A maize plant",
                  ["A moss", "A liverwort", "A hornwort"],
                  "Maize is an angiosperm with a dominant sporophyte; the others are bryophytes.", "Angiosperms have a dominant sporophyte.", s_spo,
                  "Life cycle with large sporophyte"),
        lambda: T("In this life cycle the sporophyte is dominant. Which statement is correct for a mature fern?",
                  "The sporophyte is independent of the gametophyte for water and food",
                  ["The sporophyte depends on the gametophyte for water", "The gametophyte is the large leafy plant", "No sporophyte is formed"],
                  "Ferns have a dominant, independent sporophyte.", "Dominant means conspicuous and independent.", s_spo,
                  "Life cycle with large sporophyte"),
        lambda: lifecycle_item(seed, r, [
            ("the dominant generation of a pine tree", "spo"), ("the dominant generation of a liverwort", "gam"),
            ("the dominant generation of a flowering plant", "spo"), ("the dominant generation of a moss", "gam")], dom="equal"),
    ]
    it = pool[seed % len(pool)]()
    return finish(seed, 29, S29, it, "life_cycle_interpretation", ["dominant_generation_by_division_confusion", "gametophyte_dominant_in_ferns_error"])


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which is an advantage of asexual reproduction in plants?", "Only one parent is needed and it is quicker because no mate or pollinator is required",
          ["The offspring are all genetically different", "Two parents provide variation", "It relies on dispersal agents"],
          "One parent, no mate and no pollinators are required.", "Think of speed and number of parents."),
        T("Which is a disadvantage of asexual reproduction?", "All offspring are genetically identical, so they can all die if conditions become unfavourable",
          ["It needs two parents", "It depends on pollinating agents", "It always produces seeds"],
          "No genetic variation means no resilience to change.", "Identical offspring share the same weakness."),
        T("Which is an advantage of sexual reproduction in plants?", "Offspring are genetically different and farmers can select and cross-breed desirable traits",
          ["Only one parent is needed", "It is quicker than asexual reproduction", "All offspring crowd out competitors"],
          "Variation helps survival under varied conditions and allows selective breeding.", "Variation is the key."),
        T("Which is a disadvantage of sexual reproduction in plants?", "Two parents are required and the plants rely on pollinating and dispersal agents",
          ["All offspring are identical", "Poor traits are always passed on unchanged", "It occurs by mitosis only"],
          "Sexual reproduction depends on partners and agents.", "Think what the plant needs."),
        T("Which process produces the new organism in asexual reproduction?", "Mitosis", ["Meiosis followed by fertilisation", "Pollination", "Fusion of a sperm and an egg"],
          "Asexual reproduction uses mitosis, so offspring are identical.", "No gametes fuse."),
        T("What is vegetative reproduction?", "Reproduction that uses non-reproductive parts such as stems or leaves to produce new plants",
          ["Reproduction that uses pollen and seeds", "Reproduction by spores in sori", "Reproduction between two flowers"],
          "Vegetative reproduction is a form of asexual reproduction from non-reproductive parts.", "Which parts are not reproductive?"),
    ]
    return finish(seed, 30, S30, pick(seed, v), "concept_explanation", ["asexual_variation_error", "sexual_asexual_parent_number_swap"])


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("sepal", "Calyx (sepals)", "protects the flower and its reproductive organs"),
        ("petal", "Corolla (petals)", "is coloured to attract pollinators"),
        ("anther", "Androecium (stamens)", "is the male reproductive whorl"),
        ("ovary", "Gynoecium (pistil)", "is the female reproductive whorl"),
    ]
    it = _flower_label(seed, "insect", parts, "whorl", ["Receptacle", "Perianth"])
    return finish(seed, 31, S31, it, "diagram_labelling", ["calyx_corolla_swap", "androecium_gynoecium_swap"])


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    la, sa = _fl(seed, "insect", ["anther", "filament"], 1)
    lb, sb = _fl(seed, "insect", ["anther"], 2)
    parts = [
        ("anther", "Anther", "produces the pollen"),
        ("filament", "Filament", "is the stalk that supports the anther"),
        ("stigma", "Stigma", "receives the pollen"),
        ("petal", "Petal", "is coloured to attract pollinators"),
    ]
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: _flower_label(seed, "insect", parts, "structure", ["Ovule"]),
        lambda: T(f"Pointers **{la['anther']}** and **{la['filament']}** together make up which part of the flower?", "Stamen",
                  ["Pistil", "Perianth", "Carpel"], "A filament and an anther together form the stamen, the male part.", "Male reproductive organ.", sa,
                  "Flower with two pointers"),
        lambda: T(f"The structure at pointer **{lb['anther']}** produces haploid pollen grains. By which process are they formed?", "Meiosis",
                  ["Mitosis", "Fertilisation", "Pollination"], "Pollen grains (microspores) are haploid and form by meiosis.", "Haploid cells arise by meiosis.", sb,
                  "Flower with anther pointer"),
        lambda: T(f"A typical bi-lobed anther (pointer **{lb['anther']}**) contains how many pollen sacs (microsporangia)?", "Four",
                  ["Two", "Six", "Eight"], "An anther has four pollen sacs.", "Two lobes, two sacs each.", sb, "Flower with anther pointer"),
    ]
    return finish(seed, 32, S32, pool[seed % len(pool)](), "diagram_labelling", ["anther_filament_swap", "pollen_haploid_process_error"])


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    la, sa = _fl(seed, "insect", ["stigma", "style", "ovary"], 3)
    lb, sb = _fl(seed, "insect", ["ovule"], 4)
    parts = [
        ("stigma", "Stigma", "receives the pollen"),
        ("style", "Style", "is the tube that connects the stigma to the ovary"),
        ("ovary", "Ovary", "contains the ovules"),
        ("ovule", "Ovule", "develops into the seed after fertilisation"),
    ]
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: _flower_label(seed, "insect", parts, "structure", ["Filament"]),
        lambda: T(f"Pointers **{la['stigma']}**, **{la['style']}** and **{la['ovary']}** together make up the", "Pistil",
                  ["Stamen", "Perianth", "Androecium"], "Stigma, style and ovary form the pistil, the female part.", "Female reproductive organ.", sa,
                  "Flower with three pointers"),
        lambda: T(f"The structures at pointer **{lb['ovule']}** form inside the ovary. By which process?", "Meiosis",
                  ["Mitosis", "Pollination", "Germination"], "Ovules are formed in the ovary by meiosis.", "Haploid cells form by meiosis.", sb,
                  "Flower with ovule pointer"),
        lambda: T(f"Carpels are usually fused to form the structure containing pointer **{lb['ovule']}**. What is this fused structure called?",
                  "A pistil", ["A stamen", "A calyx", "A corolla"], "Fused carpels form one or more pistils.", "Carpel versus pistil.", sb, "Flower with ovule pointer"),
    ]
    return finish(seed, 33, S33, pool[seed % len(pool)](), "diagram_labelling", ["stigma_style_swap", "pistil_stamen_swap"])


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    la, sa = _fl(seed, "insect", ["sepal", "petal"], 5)
    lb, sb = _fl(seed, "insect", ["receptacle"], 6)
    lc, sc = _fl(seed, "insect", ["sepal"], 7)
    parts = [
        ("receptacle", "Receptacle", "is the thickened stem tip from which the flower organs grow"),
        ("pedicel", "Pedicel", "is the stalk that supports the flower"),
        ("sepal", "Sepal", "is green and protects the flower"),
        ("petal", "Petal", "is coloured to attract pollinators"),
    ]
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: _flower_label(seed, "insect", parts, "structure", ["Filament"]),
        lambda: T(f"Pointers **{la['sepal']}** and **{la['petal']}** together form the non-reproductive envelope of the flower, called the", "Perianth",
                  ["Androecium", "Gynoecium", "Pistil"], "Calyx plus corolla make the perianth.", "Non-reproductive whorls.", sa, "Flower with two pointers"),
        lambda: T(f"The flower parts are modified leaves arranged in circles around the point indicated by pointer **{lb['receptacle']}**. What are the circles called?",
                  "Whorls", ["Nodes", "Sori", "Fronds"], "Flower parts are arranged in whorls.", "Circles of organs.", sb, "Flower with receptacle pointer"),
        lambda: T(f"The structures at pointer **{lc['sepal']}** together form the", "Calyx", ["Corolla", "Perianth", "Receptacle"],
                  "All the sepals together form the calyx.", "Green outermost whorl.", sc, "Flower with sepal pointer"),
    ]
    return finish(seed, 34, S34, pool[seed % len(pool)](), "diagram_labelling", ["perianth_vs_corolla_error", "receptacle_pedicel_swap"])


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is pollination?", "The transfer of pollen from an anther to a stigma of the same species",
          ["The fusion of a sperm and an egg", "The development of the ovary into a fruit", "The growth of a seed into a seedling"],
          "Pollination ends when pollen lands on a compatible stigma.", "Before fertilisation."),
        T("What is cross-pollination?", "Pollen is transferred from the anther of one flower to the stigma of a flower on a different plant of the same species",
          ["Pollen lands on the stigma of the same flower", "Pollen is transferred between two different species", "Pollen is replaced by spores"],
          "Cross-pollination involves two different plants of the same species.", "Different plants."),
        T("What is self-pollination?", "Pollen is transferred between the anther and stigma of the same flower or between flowers of the same plant",
          ["Pollen travels to another plant", "A sperm fuses with an egg", "Spores are carried to a frond"],
          "Self-pollination stays within one plant.", "Same plant."),
        T("Why is cross-pollination beneficial to a species?", "It creates genetic diversity, giving a better chance of surviving unfavourable conditions",
          ["It makes offspring identical to the parent", "It removes the need for flowers", "It guarantees fruit without fertilisation"],
          "Offspring genetically different from their parents cope better with change.", "Variation helps survival."),
        T("Which crops depend on pollination for fruit or seed production?", "Apples and pears (fruit crops) and maize, legumes and wheat (seed crops)",
          ["Only mosses and ferns", "Only cycads", "No crops depend on pollination"],
          "Pollination is vital for fruit and seed crops.", "Think of food from flowers."),
    ]
    return finish(seed, 35, S35, pick(seed, v), "concept_explanation", ["pollination_fertilisation_conflation", "self_cross_pollination_swap"])


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which is an adaptation that reduces self-pollination?", "The stigma matures before the anthers release their pollen",
          ["Anthers and stigma ripen together next to each other", "The flower produces no stigma", "Pollen is produced in very small amounts"],
          "Different ripening times prevent a flower pollinating itself.", "Think of timing."),
        T("Pollen that ripens and is dispersed before the stigma of the same flower is mature prevents", "self-pollination",
          ["cross-pollination", "fertilisation of any kind", "formation of anthers"],
          "The pollen has left before the stigma is receptive.", "Timing mismatch."),
        T("Genetic incompatibility with their own pollen means that", "pollen from the same plant cannot successfully fertilise its ovules",
          ["every pollen grain fertilises the ovule", "the plant never produces ovules", "the plant is pollinated only by wind"],
          "Incompatibility blocks self-fertilisation.", "The plant rejects its own pollen."),
        T("Why do most plants have adaptations against self-pollination?", "To promote cross-pollination and so greater genetic diversity",
          ["To produce identical offspring", "To avoid forming seeds", "To save energy on petals"],
          "Cross-pollination gives variation.", "Variation is advantageous."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["self_pollination_prevention_reversed", "ripening_order_error"])


def _pool_pick(seed: int, pool: List[Callable[[], Dict[str, Any]]]) -> Dict[str, Any]:
    return pool[seed % len(pool)]()


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    def mk(keys, stem, c, w, why, hint, salt):
        def f():
            lt, sv = _fl(seed, "insect", keys, salt)
            return T(stem.format(**{k: lt[k] for k in keys}), c, w, why, hint, sv, "Insect-pollinated flower sketch")
        return f
    pool = [
        mk(["petal"], "Why are the petals at pointer **{petal}** large and brightly coloured?", "To attract insect pollinators",
           ["To scatter pollen in the wind", "To protect the ovules from probing beaks", "To produce dilute nectar in large volumes"],
           "Conspicuous petals attract insects.", "Pollinator attraction.", 11),
        mk(["anther"], "Why are the anthers (pointer **{anther}**) positioned inside the flower?", "A visiting insect brushes past them on its way to the nectar and picks up pollen",
           ["They are protected from wind", "They are hidden so that no pollen is released", "They turn into the fruit"],
           "Insects must brush past the anthers.", "Pollen transfer by contact.", 12),
        mk(["stigma"], "Why is the stigma (pointer **{stigma}**) sticky and inside the flower?", "It collects pollen from the body of a visiting insect",
           ["It lets wind carry the pollen away", "It protects the ovary from birds", "It stores nectar"],
           "A sticky stigma holds pollen brushed off an insect.", "Think of pollen collection.", 13),
        mk(["anther"], "Insect-pollinated flowers produce large quantities of pollen from the anthers (pointer **{anther}**). Why?", "Some of the pollen is eaten by the visiting insect",
           ["Pollen is used to make nectar", "Wind carries away most pollen", "The pollen is needed for photosynthesis"],
           "A pollen reward is eaten.", "Pollen is a reward.", 14),
        mk(["petal"], "The petals (pointer **{petal}**) of insect-pollinated flowers are usually NOT red. Why?", "Some insects cannot tell the difference between red and black",
           ["Red petals are poisonous", "Red petals cannot make nectar", "Red petals are only for wind pollination"],
           "Insects often cannot distinguish red from black.", "Insect vision.", 15),
        mk(["petal"], "Besides pollen, which reward do insect-pollinated flowers (petals at pointer **{petal}**) offer?", "Nectar",
           ["Seeds", "Spores", "Cones"], "Nectar is a sugar-rich liquid produced in nectaries.", "Sugary liquid.", 16),
    ]
    return finish(seed, 37, S37, _pool_pick(seed, pool), "diagram_interpretation", ["insect_flower_anther_position_error", "red_petal_insect_error"])


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    def mk(keys, stem, c, w, why, hint, salt):
        def f():
            lt, sv = _fl(seed, "bird", keys, salt)
            return T(stem.format(**{k: lt[k] for k in keys}), c, w, why, hint, sv, "Bird-pollinated flower sketch")
        return f
    pool = [
        mk(["petal"], "Why are bird-pollinated flowers like the one with petals at pointer **{petal}** often red?", "Birds see red in contrast to the green leaves, whereas insects cannot easily tell red from black",
           ["Red petals are most visible to wind", "Red petals produce more scent", "Red petals are poisonous to insects only"],
           "Birds see red well.", "Bird vision.", 21),
        mk(["anther", "stigma"], "The anthers (pointer **{anther}**) and stigma (pointer **{stigma}**) protrude beyond the petals. What is the advantage?", "A feeding bird touches them and transfers pollen",
           ["They are protected from rain", "They stop the bird from reaching the nectar", "They prevent any pollen release"],
           "Protruding organs contact the bird's head.", "Think of contact with the bird.", 22),
        mk(["petal"], "Birds have a poor sense of smell. Which feature of flowers with petals at pointer **{petal}** is therefore reduced or absent?", "Scent",
           ["Colour", "Nectar", "Sturdiness"], "Bird flowers have little or no scent.", "Sense of smell.", 23),
        mk(["petal"], "Bird-pollinated flowers (petals at pointer **{petal}**) produce large quantities of dilute nectar. Why?", "Birds are large and need a lot of fluid and energy",
           ["Insects need more sugar", "Wind removes the nectar", "Dilute nectar attracts moths"],
           "Large pollinators need more food.", "Size of the pollinator.", 24),
        mk(["anther"], "Pollen grains of bird-pollinated flowers (anther at pointer **{anther}**) stick together in clumps. What is the advantage?", "One visit picks up enough pollen to fertilise many ovules",
           ["The pollen floats better in the wind", "The pollen is eaten by insects", "The pollen can swim to the ovule"],
           "Clumped pollen is efficiently carried by one bird.", "One visit is enough.", 25),
        mk(["petal"], "Bird-pollinated flowers (petals at pointer **{petal}**) are generally sturdy and borne above the leaves. Why?", "They support perching or hovering birds that must reach them",
           ["They avoid being seen by birds", "They keep wind away", "They stop nectar production"],
           "Sturdy flowers above the leaves are accessible.", "Think of the bird's weight.", 26),
    ]
    return finish(seed, 38, S38, _pool_pick(seed, pool), "diagram_interpretation", ["bird_flower_colour_error", "bird_smell_assumption_error"])


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    def mk(keys, stem, c, w, why, hint, salt):
        def f():
            lt, sv = _fl(seed, "wind", keys, salt)
            return T(stem.format(**{k: lt[k] for k in keys}), c, w, why, hint, sv, "Wind-pollinated flower sketch")
        return f
    pool = [
        mk(["stigma"], "Why is the stigma at pointer **{stigma}** long and feathery?", "It acts like a net that traps pollen floating in the air",
           ["It attracts insects with scent", "It stores nectar for birds", "It protects the ovules"],
           "A feathery stigma catches airborne pollen.", "Think of a net.", 31),
        mk(["anther", "filament"], "The anthers (pointer **{anther}**) are large and hang outside the flower on long filaments (pointer **{filament}**). What is the advantage?", "The wind easily carries the pollen away",
           ["The pollen sticks to insects", "The anthers are protected from wind", "The pollen is used to make nectar"],
           "Exposed anthers release pollen into the air.", "Wind dispersal.", 32),
        mk(["stigma"], "Why do wind-pollinated flowers (stigma at pointer **{stigma}**) lack scent, nectar and bright petals?", "They do not need to attract pollinators",
           ["They are pollinated by birds", "They are pollinated by moths", "They have no reproductive organs"],
           "No animals are involved.", "Who is being attracted?", 33),
        mk(["anther"], "Wind pollination is inefficient. How does the plant (anther at pointer **{anther}**) compensate?", "It produces enormous quantities of pollen",
           ["It produces very large petals", "It produces no pollen", "It produces large amounts of nectar"],
           "Large numbers make up for poor chance of reaching a stigma.", "Numbers game.", 34),
        mk(["stigma"], "Which crop has flowers like the one with the stigma at pointer **{stigma}**?", "Maize",
           ["Salvia", "Strelitzia reginae", "An apple tree"],
           "Maize, oats and rice are wind-pollinated; salvia is insect-pollinated and Strelitzia bird-pollinated.", "Grasses and cereals.", 35),
        mk(["filament"], "The flowers are borne on flexible stalks (the filaments at pointer **{filament}** also hang freely). Why is flexibility useful?", "Movement in the wind helps release and spread the pollen",
           ["It stops pollen reaching other flowers", "It attracts bees", "It protects the nectar"],
           "Stalks that move in the wind shake pollen free.", "Think of swaying.", 36),
    ]
    return finish(seed, 39, S39, _pool_pick(seed, pool), "diagram_interpretation", ["wind_flower_scent_assumption", "feathery_stigma_function_error"])


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    kinds = ["insect", "bird", "wind"]
    agents = {"insect": "Insects", "bird": "Birds", "wind": "Wind"}
    feats = {
        "insect": "Large, brightly coloured petals with the anthers and stigma held inside the flower",
        "bird": "A sturdy, narrow tubular flower with the stamens and stigma protruding beyond the petals",
        "wind": "No petals, with large anthers on long filaments and a long feathery stigma outside the flower",
    }
    idx = seed % 6
    kind = kinds[idx % 3]
    svg = flower_svg({}, r, kind)
    if idx < 3:
        it = T("Which pollination agent is the flower sketched most likely adapted to?", agents[kind],
               [agents[k] for k in kinds if k != kind] + ["Water"],
               f"The structure of this flower ({feats[kind].lower()}) indicates {agents[kind].lower()}.", "Look at petals, anthers and stigma.", svg, "Flower sketch")
    else:
        it = T("Which structural feature of the flower sketched is the best evidence for its pollination agent?", feats[kind],
               [feats[k] for k in kinds if k != kind] + ["Brown, green and scentless leaves with no anthers"],
               f"{feats[kind]} points to {agents[kind].lower()} as pollinator.", "Match features to pollinators.", svg, "Flower sketch")
    return finish(seed, 40, S40, it, "diagram_interpretation", ["pollinator_syndrome_mismatch", "bird_vs_insect_flower_confusion"])


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    order = ["smooth", "spiny"]
    r.shuffle(order)
    sizes = [r.randint(20, 35) if t == "smooth" else r.randint(45, 90) for t in order]
    letters = pick_letters(r, ["a", "b"])
    lt = [letters["a"], letters["b"]]
    svg = pollen_svg(order, sizes, lt, r)
    wind_l = lt[order.index("smooth")]
    ins_l = lt[order.index("spiny")]
    v = [
        T("Which pointer indicates pollen that is more likely to be carried by wind?", f"Pointer {wind_l}",
          [f"Pointer {ins_l}", "Both pointers equally", "Neither pointer"],
          "Wind-borne pollen is small, light and smooth.", "Light grains travel in air.", svg),
        T(f"Why is the pollen at pointer **{ins_l}** well suited to insect pollination?", "Its large, spiny or sticky surface clings to the insect's body",
          ["It is light enough to float", "It is produced without any anthers", "It has no outer wall"],
          "Spiny pollen attaches to insects.", "How does pollen stay on an insect?", svg),
        T(f"Why is the pollen at pointer **{wind_l}** small, light and smooth?", "It is easily carried by the wind",
          ["It sticks to insects", "It is eaten by birds", "It forms inside the fruit"],
          "Small smooth grains are easily airborne.", "Think of floating.", svg),
        T(f"The plant producing the pollen at pointer **{wind_l}** must make vast quantities of it. Why?", "Wind pollination is inefficient and most grains never reach a stigma of the right species",
          ["Each grain has several stigmas", "Insects eat all of it", "Nectar needs it"],
          "Large numbers compensate for wastage.", "Chance of landing on a stigma.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Two pollen grains with letters"
    return finish(seed, 41, S41, it, "diagram_interpretation", ["pollen_surface_agent_mismatch", "quantity_vs_efficiency_error"])


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    n = r.choice([5, 7, 8, 9, 10, 12, 14])
    fmt = lambda x: f"{int(x)} chromosomes"
    parts = [
        ("pollen_tube", "Pollen tube", "grows down the style carrying the male gametes to the ovule"),
        ("egg", "Egg cell", "fuses with a sperm nucleus to form the diploid zygote"),
        ("polar", "Polar nuclei", "fuse with the second sperm nucleus to form the endosperm"),
        ("style", "Style", "is the tube connecting the stigma to the ovary"),
    ]
    la, sa = _fl(seed, "insect", ["ovule"], 41)
    lp = pick_letters(r, ["pollen_tube"])
    lf = pick_letters(r, ["egg"])
    lg = pick_letters(r, ["polar"])
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: label_item(seed, r, parts, fert_svg, None, "Fertilisation sketch with pointers", ["Sepal"], "structure"),
        lambda: T(f"How many male gametes does the structure at pointer **{lp['pollen_tube']}** deliver to the ovule during double fertilisation?",
                  "Two", ["One", "Three", "Four"], "Two sperm nuclei are released: one fuses with the egg and one with the polar nuclei.", "Double fertilisation.",
                  fert_svg(lp, r), "Fertilisation sketch with pointer"),
        lambda: T(f"A flowering plant has n = {n} in its gametes. The cell at pointer **{lf['egg']}** fuses with a sperm nucleus. How many chromosomes are in the resulting zygote?",
                  fmt(2 * n), num_wrong(2 * n, [n, 3 * n, 4 * n, n + 2], fmt),
                  f"Zygote = n + n = {2 * n}.", "Add the two haploid sets.", fert_svg(lf, r), "Fertilisation sketch with pointer"),
        lambda: T(f"A flowering plant has n = {n}. The two nuclei at pointer **{lg['polar']}** each have {n} chromosomes and fuse with one sperm nucleus. How many chromosomes does each endosperm cell have?",
                  fmt(3 * n), num_wrong(3 * n, [n, 2 * n, 4 * n, 3 * n + 2], fmt),
                  f"Endosperm = n + n + n = {3 * n}.", "Three haploid sets.", fert_svg(lg, r), "Fertilisation sketch with pointer"),
    ]
    return finish(seed, 42, S42, pool[seed % len(pool)](), "diagram_interpretation", ["double_fertilisation_count_error", "endosperm_ploidy_error"])


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("ovary", "Ovary", "thickens to become the fruit after fertilisation"),
        ("ovule", "Ovule", "develops into the seed after fertilisation"),
        ("stigma", "Stigma", "receives the pollen before fertilisation"),
        ("anther", "Anther", "produces the pollen"),
    ]
    lo, so = _fl(seed, "insect", ["ovary"], 51)
    lv, sv = _fl(seed, "insect", ["ovule"], 52)
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: _flower_label(seed, "insect", parts, "structure", ["Receptacle"]),
        lambda: T(f"From which part of the flower, indicated by pointer **{lo['ovary']}**, is the fruit derived?", "The ovary",
                  ["The anther", "The stigma", "The sepal"], "The ovary wall thickens to become the fruit.", "It contains the ovules.", so, "Flower with ovary pointer"),
        lambda: T(f"What does the fertilised structure at pointer **{lv['ovule']}** become?", "The seed",
                  ["The fruit", "The pollen grain", "The petal"], "A fertilised ovule develops into a seed.", "Ovule to seed.", sv, "Flower with ovule pointer"),
        lambda: T(f"In general, what must happen before the ovary at pointer **{lo['ovary']}** develops into a fruit?", "The ovules must be fertilised",
                  ["The petals must fall off in the sun", "Spores must be released", "The seed must germinate"],
                  "Fruits do not develop without fertilisation.", "Fertilisation triggers fruit growth.", so, "Flower with ovary pointer"),
    ]
    return finish(seed, 43, S43, pool[seed % len(pool)](), "diagram_labelling", ["fruit_from_ovule_error", "seed_from_ovary_error"])


def _seed_label(seed: int, kind: str, parts, extra=()):
    r = random.Random(seed)
    return label_item(seed, r, parts, seed_svg, {"kind": kind}, f"{kind} seed section with pointers", extra)


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("testa", "Testa (seed coat)", "is the tough protective outer coat"),
        ("cotyledon", "Cotyledon", "stores food for the developing embryo"),
        ("plumule", "Plumule", "is the embryonic shoot"),
        ("radicle", "Radicle", "is the embryonic root"),
    ]
    lc = pick_letters(r, ["cotyledon"])
    lr = pick_letters(r, ["radicle"])
    lp = pick_letters(r, ["plumule"])
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: _seed_label(seed, "dicot", parts, ["Endosperm"]),
        lambda: T(f"How many cotyledons are present in the seed shown with pointer **{lc['cotyledon']}** (a dicotyledon)?", "Two",
                  ["One", "Three", "None"], "Dicotyledons have two embryonic leaves.", "Use the Greek prefix 'di-' to determine the count of seed leaves.", seed_svg("dicot", lc, r), "Dicot seed with pointer"),
        lambda: T(f"When the seed germinates, which part develops first into the root system? (Pointer **{lr['radicle']}**)", "The radicle",
                  ["The plumule", "The testa", "The cotyledon"], "The radicle is the embryonic root.", "Embryonic root.", seed_svg("dicot", lr, r), "Dicot seed with pointer"),
        lambda: T(f"The structure at pointer **{lp['plumule']}** will develop into which part of the mature plant?", "The shoot (stem and leaves)",
                  ["The root", "The fruit", "The seed coat"], "The plumule is the embryonic shoot.", "Plumule means little feather.", seed_svg("dicot", lp, r), "Dicot seed with pointer"),
    ]
    return finish(seed, 44, S44, pool[seed % len(pool)](), "diagram_labelling", ["plumule_radicle_swap", "cotyledon_function_error"])


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("testa", "Seed coat (testa)", "is the tough protective outer layer"),
        ("cotyledon", "Single cotyledon", "is the one seed leaf"),
        ("plumule", "Plumule", "is the embryonic shoot"),
        ("radicle", "Radicle", "is the embryonic root"),
        ("endosperm", "Endosperm", "is the food-storage tissue of the grain"),
    ]
    lc = pick_letters(r, ["cotyledon"])
    svg = seed_svg("monocot", lc, r)
    pool: List[Callable[[], Dict[str, Any]]] = [
        lambda: _seed_label(seed, "monocot", parts, ["Pedicel"]),
        lambda: T(f"The seed shown has a single cotyledon (pointer **{lc['cotyledon']}**). Which other feature is typical of such plants?", "Flower parts in multiples of three",
                  ["Flower parts in fours or fives", "A tap root system", "Two seed leaves"],
                  "Monocotyledons often have petals in threes, sixes or nines and fibrous roots.", "Monocot characteristics.", svg, "Monocot seed with pointer"),
        lambda: T(f"Plants whose seeds have one cotyledon (pointer **{lc['cotyledon']}**) are called", "Monocotyledons",
                  ["Dicotyledons", "Bryophytes", "Gymnosperms"], "Mono means one.", "One seed leaf.", svg, "Monocot seed with pointer"),
        lambda: T(f"Maize grains have the structure at pointer **{lc['cotyledon']}**. Maize is a staple grain and mainly a source of", "carbohydrates",
                  ["protein", "vitamins only", "lipids only"], "Grains such as maize, wheat and rice are good sources of carbohydrates.", "Grain versus pulse.", svg, "Monocot seed with pointer"),
    ]
    return finish(seed, 45, S45, pool[seed % len(pool)](), "diagram_labelling", ["monocot_cotyledon_count_error", "endosperm_cotyledon_confusion"])


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    base = sorted(r.sample(range(12, 33), 1) + r.sample(range(40, 60), 1) + r.sample(range(68, 82), 1) + r.sample(range(88, 99), 1))
    temps = ["20 °C", "4 °C", "0 °C", "-18 °C"]
    sv_a = bar_svg(temps, base, r, 100, "Seeds still viable after 10 years (%)", "Storage temperature")
    treat = ["Dried and frozen", "Frozen only", "Dried only", "Neither"]
    vals_b = [r.randint(90, 98), r.randint(40, 58), r.randint(30, 45), r.randint(5, 15)]
    sv_b = bar_svg(treat, vals_b, r, 100, "Seeds viable after storage (%)", "Treatment")
    n = r.choice([200, 400, 500, 800])
    years = ["0", "5", "10", "20"]
    pct_c = [100, r.randint(92, 98), r.randint(84, 91), r.randint(70, 82)]
    sv_c = bar_svg(years, pct_c, r, 100, "Seeds germinating (%)", "Years in storage")
    cats = ["Crop", "Wild", "Rare", "Medicinal"]
    vals_d = [r.randint(40, 90) * 10, r.randint(20, 60) * 10, r.randint(5, 15) * 10, r.randint(10, 30) * 10]
    sv_d = bar_svg(cats, vals_d, r, 1000, "Seed collections stored", "Type of plant")
    germ = n * pct_c[3] // 100
    fmt = lambda x: f"{int(x)} seeds"
    v = [
        T("Seeds of a rare plant were stored at four temperatures for 10 years. Which storage temperature best maintained viability?", "-18 °C",
          ["20 °C", "4 °C", "0 °C"], f"The highest viability ({base[3]}%) occurred at -18 °C; seed banks store seeds below freezing.", "Pick the tallest bar.", sv_a),
        T("Seeds in a seed bank are dried before they are frozen. Which statement best explains the results for 'dried and frozen'?",
          "Drying prevents rotting by bacteria and fungi and prevents ice crystals from damaging the seeds",
          ["Drying makes the seeds germinate during storage", "Drying removes the embryo", "Drying is needed to make seeds hybrid"],
          f"Dried and frozen seeds stayed {vals_b[0]}% viable; undried seeds are damaged by ice and rot.", "What happens to water when frozen?", sv_b),
        T(f"A seed bank stores {n} seeds of an endemic plant. Using the 20-year result, how many seeds are expected to germinate?", fmt(germ),
          num_wrong(germ, [n - germ, n * pct_c[2] // 100, n * pct_c[1] // 100, n, germ + 40], fmt),
          f"{pct_c[3]}% of {n} = {germ}.", "Percentage of the total.", sv_c),
        T("Seed banks store seeds of original plants used to hybridise. Why is this valuable?", "They can be crossed to produce new, hardier varieties",
          ["They never germinate", "They replace all farming", "They are used only as ornaments"],
          "Original (non-hybrid) stock provides genetic material for breeding.", "Genetic resource.", sv_d),
    ]
    it = pick(seed, v)
    alts = ["Bar graph of storage trials", "Bar graph of storage treatments", "Bar graph of germination over time", "Bar graph of seed collections"]
    it["alt"] = alts[seed % 4]
    return finish(seed, 46, S46, it, "graph_data_analysis", ["seed_bank_purpose_confusion", "freezing_without_drying_error"])


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Beans, peas and soya beans are pulses. They are an especially good source of", "protein", ["carbohydrates", "starch only", "fibre only"],
          "Pulses supply protein.", "Pulses versus grains."),
        T("Wheat, rice and maize are grains. They are an especially good source of", "carbohydrates", ["protein", "vitamin C only", "lipids only"],
          "Grains supply carbohydrates.", "Starch-rich seeds."),
        T("Sorghum, endemic to Africa, is traditionally used for", "porridge and traditional African beer", ["paper production", "making pesto", "timber"],
          "Sorghum is eaten as porridge or used to brew traditional beer.", "Indigenous grain."),
        T("Why is millet a useful food for people with gluten allergies?", "It is naturally gluten-free", ["It contains extra gluten", "It is a pulse high in protein", "It is a gymnosperm seed"],
          "Millet can substitute gluten-containing grains.", "Gluten-free."),
        T("What is samp?", "Dried and crushed maize kernels, often cooked with red beans", ["A pine seed", "A fern spore cluster", "A fruit of the protea"],
          "Samp is made from dried crushed maize kernels.", "Maize product."),
        T("Conserving endemic seeds in South Africa will enable which of the following?", "The restoration of over-exploited medicinal plants",
          ["Food crops to be grown in dry conditions only", "A lot of money to be made for the country", "The protection of plants against disease"],
          "Stored endemic seeds can be used to restore plants harvested too heavily for traditional medicine.", "Endemic and medicinal."),
        T("How does keeping a variety of crop seeds in storage support food security?", "It safeguards staple crops so food can still be grown if a variety fails",
          ["It makes all crops identical", "It removes the need for pollination", "It stops seeds from germinating"],
          "Diverse seed stocks protect staple food supplies.", "Many poorer countries depend on staples."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["pulse_grain_nutrient_swap", "endemic_seed_use_error"])


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    nums = ["1", "2", "3"]
    r.shuffle(nums)
    numbers = {"n1": nums[0], "n2": nums[1], "n3": nums[2]}
    times = {"n1": r.choice([260, 280, 300]), "n2": r.choice([140, 150, 160, 170]), "n3": r.choice([60, 80, 100, 120])}
    svg = phylo_svg(numbers, times, r)
    fmt = lambda x: f"{int(x)} million years ago"
    circ_opts = lambda k: [f"Circle {numbers[o]}" for o in ("n1", "n2", "n3") if o != k] + ["None of the circles"]
    diff = times["n1"] - times["n2"]
    v = [
        T("Which numbered circle represents the most recent common ancestor of the palm and the maize plant?", f"Circle {numbers['n3']}", circ_opts("n3"),
          "The node joining only palm and maize is their most recent common ancestor.", "Find where only those two lineages meet.", svg),
        T("Which numbered circle represents the common ancestor of the protea, palm and maize plant?", f"Circle {numbers['n2']}", circ_opts("n2"),
          "The node that joins protea with the palm-maize lineage is their common ancestor.", "Go one node deeper.", svg),
        T("How many millions of years ago did the ancestors of the palm and the maize plant diverge?", fmt(times["n3"]),
          num_wrong(times["n3"], [times["n2"], times["n1"], times["n3"] + 40, max(times["n3"] - 40, 20)], fmt),
          f"Read the time scale at the node joining palm and maize: {times['n3']}.", "Read the vertical scale.", svg),
        T("Which statement about the protea is correct?", "It is more closely related to the maize plant than to the pine because it shares a more recent common ancestor with maize",
          ["It is more closely related to the pine because the two tips are neighbours", "It evolved from the maize plant", "It evolved from the palm"],
          "Closeness is judged by recency of the shared ancestor, not tip position.", "Compare how recent the shared nodes are.", svg),
        T("How many millions of years separate the divergence of the pine lineage from that of the protea lineage?", f"{diff} million years",
          num_wrong(diff, [times["n1"], times["n2"], diff + 40, max(diff - 30, 10)], lambda x: f"{int(x)} million years"),
          f"{times['n1']} - {times['n2']} = {diff}.", "Subtract the two node times.", svg),
        T("Why is the statement 'palm trees evolved from pine trees' false?", "The palm and the pine share a common ancestor that is now extinct",
          ["Palms appeared before conifers", "Palms and pines are the same species", "Pine trees have flowers"],
          "Lineages diverge from a common ancestor; one living group does not give rise to another.", "Look at where the lines join.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Phylogenetic tree of four plants"
    return finish(seed, 48, S48, it, "phylogeny_interpretation", ["tip_neighbour_equals_relatedness_error", "descent_from_living_group_error"])


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    names = ["control", "dry", "noair", "cold"]
    conds = {"control": dict(water=True, air=True, temp=25), "dry": dict(water=False, air=True, temp=25),
             "noair": dict(water=True, air=False, temp=25), "cold": dict(water=True, air=True, temp=4)}
    order = names[:]
    r.shuffle(order)
    lets = r.sample("ABCDEFGHJKLMNPQRST", 4)
    lmap = dict(zip(order, lets))
    svg = tubes_svg([conds[k] for k in order], lets, r)
    P = lambda k: f"Tube {lmap[k]}"
    n = r.choice([20, 40, 60, 80, 100, 120])
    pct = r.choice([5, 10, 15, 20, 25, 30, 35, 40])
    germ = n - n * pct // 100
    fmt = lambda x: f"{int(x)}%"
    v = [
        T("Seeds were set up in four tubes. Which tube is the control, with all conditions favourable?", P("control"),
          [P(k) for k in names if k != "control"], "The control has water, air and warmth.", "All conditions present.", svg),
        T("Seeds in which tube are least likely to germinate because oxygen is excluded by a layer of oil?", P("noair"),
          [P(k) for k in names if k != "noair"], "Oil on boiled water excludes oxygen needed for respiration.", "Look for the oil layer.", svg),
        T("Compared with the control, which tube tests whether seeds need water to germinate?", P("dry"),
          [P(k) for k in names if k != "dry"], "Only the water factor is changed in this tube.", "Change one variable.", svg),
        T("Which tube, compared with the control, tests the effect of temperature on germination?", P("cold"),
          [P(k) for k in names if k != "cold"], "Only the temperature differs.", "Compare the °C values.", svg),
        T(f"Each tube holds {n} seeds. In the control tube {germ} seeds germinated. What percentage did NOT germinate?", fmt(pct),
          num_wrong(pct, [100 - pct, pct + 10, germ, pct * 2, max(pct - 5, 1)], fmt),
          f"{n} - {germ} = {n - germ}; ({n - germ} ÷ {n}) × 100 = {pct}%.", "Subtract, divide, multiply by 100.", svg),
        T("When testing only the need for oxygen, which factors must be kept the same in all tubes?", "Temperature, amount of water, and the number and type of seeds",
          ["Oxygen supply", "Whether the tube is sealed", "Nothing needs to be kept the same"],
          "A fair test changes one variable only.", "Control variables.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Four germination tubes"
    return finish(seed, 49, S49, it, "investigation_design", ["variable_control_confusion", "percentage_not_vs_germinated_swap"])


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    conc = ["0", "5", "10", "15", "20"]
    peak = r.choice([1, 2, 3])
    vals = [r.randint(5, 15)] + [r.randint(30, 50)] * 0
    vals = [r.randint(5, 15)]
    for i in range(1, 5):
        d = abs(i - peak)
        vals.append(max(r.randint(85, 95) - d * r.randint(26, 34), 8))
    svg_g = bar_svg(conc, vals, r, 100, "Pollen grains germinated (%)", "Sucrose concentration (%)")
    total = r.choice([100, 200, 300, 500])
    cpick = r.choice([1, 2, 3, 4])
    cnt = total * vals[cpick] // 100
    fmt = lambda x: f"{int(x)} grains"
    best = vals.index(max(vals))
    ls, ss = _fl(seed, "insect", ["sepal"], 61)
    la, sa = _fl(seed, "insect", ["anther"], 62)
    lo, so = _fl(seed, "insect", ["ovule"], 63)
    v = [
        T("Pollen was placed in sucrose solutions of different concentrations. Which concentration gave the highest germination?", f"{conc[best]}% sucrose",
          [f"{c}% sucrose" for c in conc if c != conc[best]], f"The tallest bar occurs at {conc[best]}% ({vals[best]}% germinated).", "Find the tallest bar.", svg_g),
        T(f"In the {conc[cpick]}% sucrose slide, {total} pollen grains were examined. How many germinated?", fmt(cnt),
          num_wrong(cnt, [total - cnt, total * vals[best] // 100, total * vals[0] // 100, cnt + 20, cnt * 2], fmt),
          f"{vals[cpick]}% of {total} = {cnt}.", "Percentage of the total examined.", svg_g),
        T("Why is a sucrose solution used when germinating pollen on a slide?", "It supplies energy and suitable osmotic conditions like the sugary stigma surface",
          ["It removes the pollen wall", "It kills bacteria only", "It turns the pollen into spores"],
          "Pollen tubes need sugar to grow.", "Think of what stigmas offer.", svg_g),
        T(f"In a flower dissection the outermost whorl is removed first (pointer **{ls['sepal']}**). What is it?", "Sepals (calyx)",
          ["Petals (corolla)", "Stamens", "Ovules"], "Dissect from the outside inwards: sepals, petals, stamens, pistil.", "Outermost whorl.", ss),
        T(f"During dissection the structure at pointer **{la['anther']}** is cut open to count pollen sacs. What is it?", "Anther",
          ["Stigma", "Ovary", "Filament"], "Pollen sacs are inside the anther.", "Pollen producer.", sa),
        T(f"A longitudinal section of the ovary shows small round bodies at pointer **{lo['ovule']}**. What are they?", "Ovules",
          ["Pollen grains", "Sori", "Spores"], "Ovules lie inside the ovary and become seeds.", "Future seeds.", so),
    ]
    it = pick(seed, v)
    it["alt"] = "Investigation sketch"
    return finish(seed, 50, S50, it, "investigation_design", ["sucrose_role_error", "dissection_order_error"])


BUILDERS_26_50: Dict[str, Any] = {
    f"{n}_{s}": fn for n, s, fn in [
        ("26", S26, builder_26), ("27", S27, builder_27), ("28", S28, builder_28), ("29", S29, builder_29),
        ("30", S30, builder_30), ("31", S31, builder_31), ("32", S32, builder_32), ("33", S33, builder_33),
        ("34", S34, builder_34), ("35", S35, builder_35), ("36", S36, builder_36), ("37", S37, builder_37),
        ("38", S38, builder_38), ("39", S39, builder_39), ("40", S40, builder_40), ("41", S41, builder_41),
        ("42", S42, builder_42), ("43", S43, builder_43), ("44", S44, builder_44), ("45", S45, builder_45),
        ("46", S46, builder_46), ("47", S47, builder_47), ("48", S48, builder_48), ("49", S49, builder_49),
        ("50", S50, builder_50),
    ]
}
