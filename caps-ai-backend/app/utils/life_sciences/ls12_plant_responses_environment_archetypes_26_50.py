"""Subskills 26 to 50 for Grade 12 Life Sciences: Plant responses to the environment.

Covers:
- Commercial applications of plant hormones:
  * Synthetic auxins (2,4-D) as selective weedkillers
  * Rooting powders (IBA/NAA) for adventitious root induction
  * Parthenocarpy (seedless fruit production)
  * Commercial fruit thinning and drop prevention
  * Plant tissue culture / micropropagation (auxin:cytokinin ratio)
  * Environmental and ecological impacts of synthetic herbicides
- Gibberellins:
  * Synthesis sites and primary roles
  * Seed germination cascade: imbibition, aleurone layer, alpha-amylase activation, starch mobilization
  * Internode elongation and bolting in rosette plants
  * Reversal of genetic dwarfism in dwarf pea mutants
  * Viticulture: Thompson seedless table grape cluster loosening and berry enlargement
- Abscisic acid (ABA):
  * Synthesis and stress hormone status
  * Drought stress signaling: root ABA translocation to leaves
  * Guard cell ion efflux ($K^+$ and $Cl^-$ release)
  * Osmotic water exit, turgor loss, and stomatal closure mechanism
  * Maintenance of seed and bud dormancy
  * Hormonal antagonism: ABA vs Gibberellin balance
- Plant defence mechanisms:
  * Chemical: tannins (protein binding/precipitation), alkaloids (neurotoxic deterrents), terpenes/resins, phytoalexins
  * Mechanical: thorns (modified woody stems), spines (modified leaves/stipules), prickles (epidermal outgrowths)
  * Microscopic and barrier defences: glandular trichomes, raphide crystals, thick waxy cuticles, suberized bark
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_plant_responses_environment_common import (
    T,
    finish,
    pick,
    stomatal_closure_aba_svg,
    plant_defences_thorns_spines_prickles_svg,
)


# ----------------------------------------------------------------------------
# 26. Synthetic Auxins: Selective Weedkillers (2,4-D)
# ----------------------------------------------------------------------------
S26 = "26_synthetic_auxins_selective_herbicides_24d_mode_of_action"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How do synthetic auxins such as **2,4-dichlorophenoxyacetic acid (2,4-D)** function as **selective weedkillers (herbicides)** on cereal crops and lawns?",
          "They are selectively absorbed by **broad-leaved dicotyledonous weeds**, stimulating **rapid, uncontrolled, chaotic cell elongation** that exhausts food reserves and collapses vascular tissue while sparing narrow-leaved monocot grasses",
          ["They coat the leaves with a waterproof varnish that suffocates grass roots",
           "They freeze the soil water around weeds to zero degrees Celsius",
           "They attract herbivorous caterpillars that eat only monocot grasses"],
          "2,4-D induces runaway proton pumping and epinastic growth in dicots, causing vascular crushing and metabolic exhaustion, while monocot grasses rapidly metabolize/exclude it.",
          "Synthetic auxins cause lethal runaway growth in broad-leaved dicot weeds.", None),
        T("Why are monocotyledonous crop plants like wheat, maize, and lawn grasses largely unharmed by commercial sprays of 2,4-D?",
          "Monocots possess **upright, narrow leaves with thick cuticles** that shed spray droplets and rapidly **metabolically inactivate or compartmentalize** the synthetic auxin",
          ["Monocots lack DNA and cannot respond to any chemical signals",
           "Monocots do not require any plant hormones for cellular growth",
           "Monocots synthesize pure motor oil that breaks down herbicides"],
          "Monocot leaf morphology sheds the aqueous spray, and monocots rapidly conjugate 2,4-D to inactive forms before vascular damage occurs.",
          "Monocot leaf shape and rapid metabolic degradation protect them from 2,4-D.", None),
        T("What structural deformity (known as **epinasty**) is typically observed in broad-leaved weeds within 48 hours of synthetic auxin herbicide application?",
          "**Severe curling, twisting, and contortion of stems and petioles** caused by massive, asymmetrical cellular elongation",
          ["The leaves turn entirely transparent like glass",
           "The flowers turn into woody pine cones",
           "The root system reverses direction and grows out into the air"],
          "Excessive auxin triggers uncontrolled ethylene synthesis and chaotic wall expansion, twisting petioles and stems into gnarled tangles.",
          "Epinasty is the twisting and curling of stems due to chaotic cell elongation.", None),
    ]
    return finish(seed, 26, S26, pick(seed, v), "concept_explanation", ["selective_herbicide_mode_of_action", "synthetic_auxin_24d_selectivity"])


# ----------------------------------------------------------------------------
# 27. Commercial Rooting Powders: Adventitious Root Induction
# ----------------------------------------------------------------------------
S27 = "27_commercial_rooting_powders_adventitious_root_induction"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the active chemical ingredient in commercial **rooting powders** used by horticultural nurseries to propagate stem cuttings?",
          "Synthetic auxins, specifically **indole-3-butyric acid (IBA)** or **naphthaleneacetic acid (NAA)**",
          ["Concentrated hydrochloric acid", "Abscisic acid crystals", "Ethylene gas dissolved in ethanol"],
          "Commercial rooting powders contain synthetic auxins (IBA or NAA) that stimulate pericycle and cambial cells to differentiate into root primordia.",
          "Rooting powders contain synthetic auxins (IBA or NAA) to stimulate root formation.", None),
        T("How does dipping the cut basal end of a stem cutting in rooting powder accelerate **vegetative propagation**?",
          "It stimulates vascular cambium and parenchyma cells near the cut wound to divide and differentiate into **adventitious root systems**",
          ["It prevents the cutting from transpiring water through its leaves",
           "It forces the stem cutting to produce fruit without flowering",
           "It turns the cutting into a genetically modified organism"],
          "Auxin application reprograms stem parenchyma and perivascular cells to form adventitious roots, establishing an independent root network.",
          "Auxin induces adventitious root formation at the base of stem cuttings.", None),
        T("Why do commercial nursery growers mix a **fungicide** into the rooting powder alongside the synthetic auxin?",
          "To protect the vulnerable, freshly cut stem tissue from **soil-borne fungal pathogens (damping-off disease)** while new roots establish",
          ["To accelerate the rate of photosynthetic carbon fixation",
           "To induce polyploidy in the emerging root tip cells",
           "To prevent the cutting from freezing during hot summer afternoons"],
          "The open cut surface is prone to rotting; combining a broad-spectrum fungicide with auxin ensures rooting success without pathogen invasion.",
          "Fungicides protect the cut stem wound from fungal rot during rooting.", None),
    ]
    return finish(seed, 27, S27, pick(seed, v), "application_analysis", ["commercial_rooting_powder_auxin", "adventitious_root_induction"])


# ----------------------------------------------------------------------------
# 28. Parthenocarpy: Seedless Fruit Production
# ----------------------------------------------------------------------------
S28 = "28_parthenocarpy_seedless_fruit_production"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In commercial horticulture, what is **parthenocarpy**?",
          "The development of **fruit from an unfertilized ovary without seed formation**, often induced by applying synthetic auxins or gibberellins",
          ["The simultaneous germination of twin embryos inside a single seed",
           "The conversion of stamen anthers into photosynthetic sepals",
           "The rotting of fallen fruit beneath commercial orchard trees"],
          "Parthenocarpy is fruit set without fertilisation, yielding seedless fruits highly favored by consumers (e.g. seedless tomatoes, cucumbers).",
          "Parthenocarpy is seedless fruit development without fertilisation.", None),
        T("Under natural pollination, which developing structures inside the fertilized ovary normally synthesize the auxins that stimulate fruit flesh expansion?",
          "The **developing seeds (fertilized ovules)**",
          ["The withered flower petals", "The root hairs deep underground", "The bark lenticels"],
          "Developing seeds produce abundant auxins and gibberellins that trigger ovary wall (pericarp) enlargement into fleshy fruit tissue.",
          "Developing seeds normally produce the auxin that drives fruit expansion.", None),
        T("How does spraying unpollinated tomato or cucumber blossoms with synthetic auxins produce commercial **seedless fruit**?",
          "The exogenous auxin **mimics the hormonal signal normally supplied by developing seeds**, triggering ovary wall expansion without ovule fertilisation",
          ["The auxin kills all male pollen grains to sterilize the flower",
           "The auxin converts the ovules into solid sugar crystals",
           "The auxin dissolves the flower petals to reveal bare branches"],
          "Exogenous auxin bypasses the need for fertilisation, triggering the downstream genetic programs of pericarp growth directly.",
          "Exogenous auxin mimics seed signals, driving fruit development without fertilisation.", None),
    ]
    return finish(seed, 28, S28, pick(seed, v), "application_analysis", ["parthenocarpy_seedless_fruits", "hormonal_induction_pericarp"])


# ----------------------------------------------------------------------------
# 29. Fruit Thinning & Drop Prevention
# ----------------------------------------------------------------------------
S29 = "29_commercial_fruit_thinning_and_drop_prevention"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why do commercial citrus and apple orchardists spray trees with **low concentrations of synthetic auxins** shortly before harvest?",
          "To **prevent premature fruit drop (abscission)**, maintaining the fruit on branches until harvest crews arrive",
          ["To turn all fruit green so they cannot be seen by birds",
           "To dry out the fruit pulp so it stores indefinitely without rotting",
           "To cause the tree leaves to fall off completely before winter"],
          "Auxin inhibits the development of the abscission zone at the fruit pedicel base, preventing pre-harvest fruit drop.",
          "Low auxin prevents premature fruit drop by inhibiting abscission zone formation.", None),
        T("Conversely, why do orchard managers apply **higher concentrations of auxins** shortly after blossom petal fall (fruit set)?",
          "To cause **fruit thinning**: shedding excess small fruitlets so the tree concentrates nutrients into fewer, **much larger commercial fruits**",
          ["To sterilize the soil beneath the orchard trees",
           "To make all remaining fruit turn into sour lemons",
           "To prevent honeybees from visiting other nearby farms"],
          "Early high auxin induces targeted fruitlet abscission, avoiding biennial bearing and yielding larger, premium-grade fruit.",
          "High auxin induces fruit thinning so remaining fruits grow significantly larger.", None),
        T("What cellular layer at the base of the fruit stalk or leaf petiole is inhibited by active auxin flow from the organ blade?",
          "The **abscission layer (abscission zone)**",
          ["The apical meristem", "The Casparian strip", "The stomatal pore"],
          "As long as young fruit or leaves supply auxin through the petiole, the abscission zone remains quiescent; falling auxin triggers enzyme activation and drop.",
          "The abscission layer at the pedicel base is inhibited by auxin flow.", None),
    ]
    return finish(seed, 29, S29, pick(seed, v), "application_analysis", ["fruit_thinning_abscission", "pre_harvest_drop_prevention"])


# ----------------------------------------------------------------------------
# 30. Micropropagation: Auxin to Cytokinin Ratio
# ----------------------------------------------------------------------------
S30 = "30_micropropagation_tissue_culture_auxin_cytokinin_ratio"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In commercial plant tissue culture (micropropagation), what tissue development is stimulated when the **ratio of auxin to cytokinin is high**?",
          "**Root differentiation and growth** from the undifferentiated callus",
          ["Shoot bud formation exclusively", "Total cell dormancy and necrosis", "Immediate flower petal pigmentation"],
          "In Skoog and Miller's classic model, a high auxin:cytokinin ratio promotes rhizogenesis (root formation) from cultured explants.",
          "A high auxin:cytokinin ratio stimulates root development.", None),
        T("What occurs in plant tissue culture when the **cytokinin concentration is high relative to auxin**?",
          "**Shoot and bud development** is stimulated from the explant callus",
          ["Root hairs grow twenty times longer than normal",
           "The callus turns into woody heartwood",
           "The culture vessel loses all moisture immediately"],
          "A low auxin:cytokinin ratio (high cytokinin) stimulates caulogenesis (shoot and leaf bud initiation).",
          "A high cytokinin:auxin ratio stimulates shoot and bud initiation.", None),
        T("What biological structure forms in tissue culture when auxin and cytokinin are supplied in **approximately equal (balanced) concentrations**?",
          "An undifferentiated mass of actively dividing parenchyma cells called a **callus**",
          ["A mature flowering tree with woody bark",
           "A single diploid seed with a hard testa",
           "A dormant underground potato tuber"],
          "Equimolar or balanced concentrations of both hormones promote rapid mitosis without differentiation, forming an amorphous callus mass.",
          "Balanced auxin and cytokinin concentrations maintain an undifferentiated callus.", None),
    ]
    return finish(seed, 30, S30, pick(seed, v), "application_analysis", ["tissue_culture_auxin_cytokinin_ratio", "callus_root_shoot_differentiation"])


# ----------------------------------------------------------------------------
# 31. Environmental & Ecological Impacts of Synthetic Herbicides
# ----------------------------------------------------------------------------
S31 = "31_environmental_and_health_impacts_of_synthetic_herbicides"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is a major environmental concern associated with the widespread agricultural spraying of synthetic auxin herbicides like 2,4-D?",
          "**Agricultural runoff into freshwater streams**, which can disrupt aquatic food webs and damage non-target riparian broadleaf plants",
          ["Depletion of the stratospheric ozone layer by heavy gases",
           "Permanent cooling of the global planetary climate",
           "Acidification of deep underground magma chambers"],
          "Herbicide runoff contaminates aquatic ecosystems, harming non-target wetland flora and bioaccumulating in sensitive trophic webs.",
          "Herbicide runoff can contaminate freshwater ecosystems and damage non-target plants.", None),
        T("What evolutionary consequence frequently emerges when commercial farmers rely exclusively on a single chemical herbicide across many consecutive seasons?",
          "The natural selection and rapid emergence of **herbicide-resistant weed populations ('superweeds')**",
          ["All weeds undergo spontaneous extinction worldwide",
           "Cereal crops stop requiring sunlight for photosynthesis",
           "Weeds transform into edible vegetables overnight"],
          "Continuous selection pressure favors rare mutant weeds with resistant enzymes or enhanced catabolism, spreading resistance through the population.",
          "Repeated use drives natural selection of herbicide-resistant superweeds.", None),
        T("State ONE sustainable agricultural practice that reduces commercial reliance on synthetic chemical weedkillers:",
          "**Integrated Pest Management (IPM)**, including crop rotation, mechanical inter-row weeding, and organic mulching",
          ["Spraying the soil with concentrated motor oil",
           "Flooding all agricultural fields with boiling saltwater",
           "Burning entire farm fields with open flame torches every week"],
          "IPM combines biological controls, mechanical weeding, cover cropping, and crop rotations to suppress weeds sustainably without chemical dependency.",
          "Integrated Pest Management (IPM) and crop rotation reduce reliance on synthetic herbicides.", None),
    ]
    return finish(seed, 31, S31, pick(seed, v), "environmental_impact", ["herbicide_ecological_risks", "herbicide_resistance_selection"])


# ----------------------------------------------------------------------------
# 32. Gibberellins: Synthesis & General Roles
# ----------------------------------------------------------------------------
S32 = "32_gibberellin_synthesis_sites_and_general_functions"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Where in the plant body are **gibberellins** primarily synthesized?",
          "In **developing seeds, young expanding leaves, apical shoot buds**, and root tips",
          ["In mature dead bark cork cells", "In heartwood xylem vessels", "In dried leaf margins during autumn"],
          "Gibberellins are synthesized in metabolically active, growing tissues, particularly developing embryos, apical meristems, and young foliage.",
          "Gibberellins are produced in developing seeds, young leaves, and shoot tips.", None),
        T("State TWO core physiological functions regulated by **gibberellins** in terrestrial plants:",
          "**Stimulating internode stem elongation** and **breaking seed dormancy to initiate germination**",
          ["Causing stomata to close during midday droughts",
           "Inhibiting all cell division in lateral buds permanently",
           "Digesting chlorophyll to induce leaf yellowing"],
          "Gibberellins promote cell division and hyper-elongation in stem internodes and activate the hydrolytic enzymes necessary to break seed dormancy.",
          "Gibberellins stimulate stem internode elongation and break seed dormancy.", None),
        T("Which Japanese scientist originally discovered gibberellins in 1926 while studying the 'foolish seedling' (*bakanae*) disease of rice caused by the fungus *Gibberella fujikuroi*?",
          "**Eiichi Kurosawa**", ["Charles Darwin", "Gregor Mendel", "Louis Pasteur"],
          "Kurosawa discovered that fungal secretions containing gibberellic acid caused rice seedlings to grow abnormally tall and spindly before collapsing.",
          "Kurosawa identified gibberellin from the fungal bakanae disease of rice.", None),
    ]
    return finish(seed, 32, S32, pick(seed, v), "concept_explanation", ["gibberellin_synthesis_sites", "gibberellin_core_functions"])


# ----------------------------------------------------------------------------
# 33. Seed Germination: Imbibition & Aleurone Alpha-Amylase
# ----------------------------------------------------------------------------
S33 = "33_seed_germination_imbibition_and_aleurone_alpha_amylase_activation"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In the germination of a cereal seed (e.g. maize or barley), what is the first physical event that triggers gibberellin synthesis in the embryo?",
          "**Water imbibition**: the rapid uptake of water through the micropyle and seed coat by dry colloidal tissues",
          ["Absorption of carbon monoxide gas from the atmosphere",
           "Exposure to freezing temperatures of minus ten degrees Celsius",
           "Physical ingestion by an earthworm digestive tract"],
          "Imbibition rehydrates dry cellular macromolecules, activating metabolism in the embryo to synthesize and secrete gibberellins.",
          "Water imbibition rehydrates the seed and triggers gibberellin secretion.", None),
        T("To which specific anatomical layer of the cereal seed does gibberellin diffuse to activate digestive enzymes?",
          "The **aleurone layer** (the protein-rich outer cell layer surrounding the endosperm)",
          ["The dead outer pericarp shell", "The Casparian strip of the radicle", "The vascular phloem sieve plate"],
          "Gibberellin diffuses from the scutellum/embryo across into the aleurone layer, where it switches on genes for hydrolytic enzymes.",
          "Gibberellin diffuses to the aleurone layer surrounding the endosperm.", None),
        T("Which digestive hydrolytic enzyme is synthesized and secreted by the aleurone layer in response to gibberellin stimulation?",
          "**Alpha-amylase ($\alpha$-amylase)**", ["Pepsin", "DNA ligase", "Trypsin"],
          "Gibberellin binds to GID1 receptors in aleurone cells, degrading DELLA repressor proteins to express genes encoding $\alpha$-amylase.",
          "The aleurone layer synthesizes alpha-amylase in response to gibberellin.", None),
    ]
    return finish(seed, 33, S33, pick(seed, v), "mechanism_analysis", ["aleurone_layer_gibberellin_activation", "alpha_amylase_synthesis"])


# ----------------------------------------------------------------------------
# 34. Starch Hydrolysis & Endosperm Mobilization
# ----------------------------------------------------------------------------
S34 = "34_starch_hydrolysis_endosperm_mobilization_to_glucose"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What essential biochemical reaction is catalyzed by **$\alpha$-amylase** inside the cereal seed endosperm during germination?",
          "The hydrolysis of insoluble stored **starch into soluble maltose and glucose sugars**",
          ["The synthesis of cellulose microfibrils from carbon dioxide",
           "The breakdown of proteins into toxic ammonia gas",
           "The conversion of glucose into lipid droplets"],
          "Alpha-amylase breaks internal $\alpha$-1,4-glucosidic bonds in amylose and amylopectin, releasing maltose and glucose.",
          "Alpha-amylase hydrolyzes endosperm starch into soluble glucose and maltose.", None),
        T("Why must insoluble starch stored in the seed endosperm be converted into soluble sugars before germination can proceed?",
          "Insoluble starch cannot diffuse across cell membranes; soluble sugars are easily transported to the growing **radicle and plumule to fuel cellular respiration**",
          ["Starch is toxic to plant cell walls in moist soil",
           "Insoluble starch attracts parasitic soil nematodes",
           "Starch molecules physically block sunlight from reaching the embryo"],
          "Glucose is transported through the scutellum to meristematic growth zones, fueling ATP production through aerobic respiration.",
          "Soluble sugars are translocated to meristems to provide energy for growth.", None),
        T("What commercial malting industry relies heavily on gibberellin-induced starch hydrolysis in barley seeds?",
          "The **brewing and fermentation industry** (producing malted barley for beer production)",
          ["The automotive synthetic rubber industry",
           "The nuclear power generation sector",
           "The marine desalination industry"],
          "Brewers allow barley to germinate so gibberellins release $\alpha$-amylase to convert starches into fermentable wort sugars.",
          "The brewing industry uses barley germination and amylase for fermentation.", None),
    ]
    return finish(seed, 34, S34, pick(seed, v), "mechanism_analysis", ["starch_hydrolysis_germination", "respiratory_fuel_mobilization"])


# ----------------------------------------------------------------------------
# 35. Internode Elongation & Bolting in Rosettes
# ----------------------------------------------------------------------------
S35 = "35_internode_stem_elongation_and_bolting_in_rosettes"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In biennial rosette plants such as cabbages, wild celery, and carrots, what is the phenomenon called **bolting**?",
          "The rapid, dramatic **hyper-elongation of stem internodes** followed by flowering, triggered by a natural surge in gibberellins",
          ["The sudden shedding of all fibrous root hairs",
           "The spontaneous splitting of the main taproot",
           "The closing of stomata during nocturnal frost"],
          "Bolting is the rapid elongation of flowering stems from a basal rosette, mediated by high endogenous gibberellin synthesis.",
          "Bolting is the rapid elongation of stem internodes prior to flowering.", None),
        T("What environmental cue naturally triggers gibberellin synthesis and subsequent bolting in biennial plants during spring?",
          "Exposure to **prolonged winter cold (vernalization)** followed by **increasing day length (photoperiod)**",
          ["Continuous total darkness for three consecutive years",
           "Excessive drought causing leaf desiccation",
           "Physical trampling by large grazing herbivores"],
          "Vernalization and long days activate gibberellin biosynthesis pathways, stimulating cell division and elongation in the compressed shoot axis.",
          "Vernalization and longer days trigger gibberellin synthesis and bolting.", None),
        T("What happens if a cabbage plant growing in a vegetative rosette is artificially sprayed with a dilute solution of **gibberellic acid ($GA_3$)**?",
          "It **bolts prematurely**, growing into a tall, elongated flowering stalk several feet high without requiring cold winter exposure",
          ["It immediately rots into an amorphous slime",
           "It forms underground starch potato tubers at its root tips",
           "It turns into a carnivorous pitcher plant"],
          "Exogenous gibberellin bypasses the environmental cold requirement, inducing massive internode extension directly.",
          "Gibberellin application induces premature bolting without cold treatment.", None),
    ]
    return finish(seed, 35, S35, pick(seed, v), "concept_explanation", ["bolting_rosette_plants", "gibberellin_internode_elongation"])


# ----------------------------------------------------------------------------
# 36. Reversal of Genetic Dwarfism in Pea Plants
# ----------------------------------------------------------------------------
S36 = "36_reversal_of_genetic_dwarfism_in_pea_plants"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("When Gregor Mendel's classic single-gene **dwarf pea mutant plants ($le/le$)** are sprayed with gibberellic acid ($GA_3$), what dramatic phenotype change occurs?",
          "They **grow to the exact same tall height as wild-type tall pea plants**, completely reversing their dwarf phenotype",
          ["They stop all growth and die within 24 hours",
           "They produce purple flowers instead of white flowers",
           "They develop thorn-like prickles along their stems"],
          "The dwarf mutation affects the enzyme gibberellin 3-beta-hydroxylase; applying exogenous gibberellin restores normal elongation.",
          "Gibberellin treatment reverses genetic dwarfism in dwarf pea plants.", None),
        T("Why do dwarf pea plants remain short under natural conditions without exogenous hormone application?",
          "They carry a mutant gene that encodes a **defective enzyme in the gibberellin biosynthesis pathway**, resulting in severe gibberellin deficiency",
          ["Their cell walls are made of solid calcium carbonate",
           "Their roots cannot absorb water from moist garden soil",
           "Their chloroplasts lack chlorophyll a and b"],
          "The single recessive allele ($le$) impairs conversion of $GA_{20}$ to active $GA_1$, stunting internode cell elongation.",
          "Dwarf peas lack the functional enzyme to synthesize active gibberellin.", None),
        T("Does the application of gibberellin to a dwarf pea plant alter its underlying **genotype ($le/le$)**?",
          "**No**: the plant's genotype remains homozygous recessive ($le/le$), and its self-pollinated offspring will still be genetically dwarf",
          ["Yes: the chemical mutates the DNA permanently into homozygous dominant (LE/LE)",
           "Yes: the offspring will all be polyploid giant plants",
           "No: but its pollen grains will become haploid human sperm cells"],
          "Exogenous hormone treatment alters only the observable phenotype, leaving the nuclear genome completely unmodified.",
          "Gibberellin modifies the phenotype but does not alter the underlying genotype.", None),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["genetic_dwarfism_reversal", "gibberellin_phenotype_rescue"])


# ----------------------------------------------------------------------------
# 37. Commercial Viticulture: Table Grape Production
# ----------------------------------------------------------------------------
S37 = "37_commercial_use_in_table_grape_production"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why do commercial table grape farmers routinely spray **Thompson seedless grape clusters** with gibberellins shortly after flowering?",
          "To **elongate fruit pedicels** (loosening tightly packed bunches to prevent fungal rot) and **dramatically increase individual berry size**",
          ["To convert the sweet grapes into bitter sour lemons",
           "To cause all berries to fall off before harvest",
           "To turn the grape skins into thick woody bark"],
          "Seedless grapes lack seeds to supply natural gibberellin; exogenous spray loosens bunches for ventilation and enlarges berry volume.",
          "Gibberellins loosen tightly packed grape clusters and enlarge individual berry size.", None),
        T("Why do seedless grape cultivars naturally produce smaller, tightly packed fruit bunches compared to seeded grape varieties if untreated?",
          "Seedless grapes lack seeds, which are the **natural site of gibberellin and auxin synthesis** that drive fruit flesh expansion",
          ["Seedless grapes lack roots and cannot absorb soil nitrogen",
           "Seedless grapes do not possess any chlorophyll in their leaves",
           "Seedless grapes are infected with parasitic fungal spores"],
          "Seeds secrete the hormones necessary for cell enlargement in the ovary pericarp; without seeds, exogenous hormone spray is required.",
          "Seedless varieties lack seeds to synthesize the hormones that expand berries.", None),
        T("How does loosening tightly packed grape bunches via gibberellin-induced stem elongation reduce crop loss in South African vineyards?",
          "It improves air circulation and sunlight penetration through the cluster, significantly reducing devastating **fungal rot infections (e.g. *Botrytis cinerea*)**",
          ["It prevents baboons from eating the ripe grapes",
           "It stops heavy raindrops from touching the vineyard leaves directly",
           "It cools the soil temperature down to freezing"],
          "Tight bunches trap moisture, creating microclimates where grey mold (*Botrytis*) flourishes; looser clusters dry rapidly.",
          "Looser bunches improve ventilation, preventing grey mold and fungal rot.", None),
    ]
    return finish(seed, 37, S37, pick(seed, v), "application_analysis", ["commercial_viticulture_gibberellin", "grape_berry_enlargement"])


# ----------------------------------------------------------------------------
# 38. Abscisic Acid (ABA): Stress Hormone Status & Synthesis
# ----------------------------------------------------------------------------
S38 = "38_abscisic_acid_synthesis_and_stress_hormone_status"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is **abscisic acid (ABA)** widely designated by botanists as the primary **plant stress hormone**?",
          "Its synthesis is **rapidly up-regulated under adverse environmental stresses** (drought, extreme cold, high soil salinity) to induce protective survival mechanisms",
          ["It causes plants to feel physical pain when browsed by herbivores",
           "It triggers aggressive predatory growth towards nearby plants",
           "It dissolves plant roots when rainfall is plentiful"],
          "ABA coordinates physiological responses to abiotic stress, conserving water, closing stomata, and arresting non-essential growth.",
          "ABA coordinates vital protective responses to drought, cold, and salinity.", None),
        T("In which plant organs is abscisic acid (ABA) primarily synthesized during periods of environmental stress?",
          "In **mature leaves, stems, roots experiencing drying soil**, and unripe fruit",
          ["In the hollow lumen of dead heartwood tracheids",
           "Exclusively in pollen grains after fertilization",
           "In root cap mucilage droplets only"],
          "ABA is synthesized by plastids in vascular tissues of leaves and water-stressed roots, responding directly to moisture deficits.",
          "ABA is produced in drying roots, mature leaves, and stems.", None),
        T("What is the general physiological effect of abscisic acid on overall vegetative plant growth?",
          "It acts predominantly as a **growth inhibitor**, slowing down cell division and elongation to conserve energy and water during stress",
          ["It stimulates exponential shoot lengthening like gibberellin",
           "It causes the plant to triple its photosynthetic rate",
           "It forces the immediate opening of all stomatal pores"],
          "ABA arrests vegetative growth, redirecting resources toward cellular osmotic protection, protective proteins, and dormancy.",
          "ABA functions as a growth inhibitor to conserve resources during stress.", None),
    ]
    return finish(seed, 38, S38, pick(seed, v), "concept_explanation", ["abscisic_acid_stress_hormone", "aba_synthesis_sites"])


# ----------------------------------------------------------------------------
# 39. Drought Signaling: Root ABA Translocation to Leaves
# ----------------------------------------------------------------------------
S39 = "39_drought_stress_root_aba_transport_to_guard_cells"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("When soil moisture declines during a drought, how do drying roots communicate this deficit to the above-ground foliage?",
          "Roots synthesize **abscisic acid (ABA)**, which is transported upward to the leaves via the **xylem transpiration stream**",
          ["Roots send electrical nerve action potentials through the pith",
           "Roots release methane gas bubbles that burst in the canopy",
           "Roots shed all their cortex cells into the soil water"],
          "Root-derived ABA acts as an early warning hormone, carried up xylem vessels to foliar target guard cells before leaves experience wilting.",
          "ABA synthesized in drying roots travels up the xylem to leaf guard cells.", None),
        T("Through which vascular tissue is root-synthesized ABA translocated to leaf guard cells during the onset of water stress?",
          "The **xylem vessels and tracheids** in the ascending transpiration stream",
          ["The phloem sieve tube elements via pressure-flow",
           "The intercellular air spaces of the spongy mesophyll",
           "The dead suberized phellem of the outer bark"],
          "Because water moves continuously from roots to transpiring leaves via xylem, root ABA hitchhikes in the xylem sap directly to stomata.",
          "Root-derived ABA travels up to leaves via xylem vessels.", None),
        T("Why is rapid long-distance chemical signaling from roots to guard cells critical for plant survival during drought?",
          "It allows guard cells to **close stomata early**, conserving internal water before severe leaf tissue dehydration and cellular damage occur",
          ["It stimulates immediate flower and fruit production",
           "It allows the leaves to absorb nitrogen gas from the soil",
           "It forces the stem to grow five meters taller"],
          "Early stomatal closure reduces transpirational water loss, maintaining cellular turgor and preventing xylem cavitation.",
          "Early stomatal closure conserves water before severe dehydration occurs.", None),
    ]
    return finish(seed, 39, S39, pick(seed, v), "mechanism_analysis", ["drought_signaling_root_to_leaf", "xylem_translocation_aba"])


# ----------------------------------------------------------------------------
# 40. Guard Cell Ion Efflux: Potassium & Chloride Release
# ----------------------------------------------------------------------------
S40 = "40_guard_cell_ion_efflux_potassium_and_chloride_release"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = stomatal_closure_aba_svg(r)
    v = [
        T("When abscisic acid (ABA) binds to plasma membrane receptors on leaf guard cells, what immediate ion transport event is triggered?",
          "A massive **efflux (exit) of potassium ($K^+$) and chloride ($Cl^-$) ions** out of the guard cells into surrounding epidermal cells",
          ["An active influx of sodium ions and heavy metals into the vacuole",
           "The total destruction of all cellular ribosomes and nucleus",
           "The active pumping of calcium ions out into the atmosphere"],
          "ABA binding elevates cytosolic $Ca^{2+}$, depolarizing the membrane and opening outward-rectifying $K^+$ and anion channels.",
          "ABA triggers the rapid efflux of potassium and chloride ions from guard cells.", spec),
        T("Which cellular signaling ion rises rapidly in the guard cell cytoplasm immediately following ABA binding to activate anion channels?",
          "**Calcium ions ($Ca^{2+}$)**", ["Lead ions", "Iron ions", "Mercury ions"],
          "Cytosolic free $Ca^{2+}$ acts as the secondary messenger, activating SLAC1 anion channels and blocking inward $K^+$ channels.",
          "Cytosolic calcium ($Ca^{2+}$) acts as the key second messenger in guard cells.", spec),
        T("What is the consequence of the loss of potassium ($K^+$) and malate/chloride anions on the **osmotic solute concentration** inside guard cells?",
          "The internal solute concentration **decreases significantly**, raising the water potential ($\\Psi_w$) of the guard cell sap",
          ["The solute concentration triples, making the sap hypertonic",
           "The guard cell sap turns into concentrated sulfuric acid",
           "The solute concentration becomes completely fixed at zero forever"],
          "Depleting osmotically active inorganic ions lowers intracellular osmolarity, increasing guard cell water potential relative to neighbors.",
          "Ion efflux lowers internal osmolarity, raising guard cell water potential.", spec),
    ]
    return finish(seed, 40, S40, pick(seed, v), "mechanism_analysis", ["guard_cell_ion_efflux", "aba_calcium_signaling_cascade"])


# ----------------------------------------------------------------------------
# 41. Osmotic Water Exit & Stomatal Closure
# ----------------------------------------------------------------------------
S41 = "41_osmotic_water_exit_and_stomatal_closure_mechanism"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = stomatal_closure_aba_svg(r)
    v = [
        T("Following the efflux of potassium ions from guard cells during water stress, how does water move and what happens to the stomatal pore?",
          "Water **exits the guard cells by osmosis** down a water potential gradient, causing guard cells to **lose turgidity and become flaccid, closing the stoma**",
          ["Water rushes into guard cells, causing them to burst open",
           "Water evaporates into pure oxygen gas inside the chloroplasts",
           "Water forms an impenetrable ice crystal over the pore"],
          "Higher internal water potential causes osmotic water efflux; guard cell walls relax and straighten, sealing the stomatal aperture.",
          "Osmotic water exit causes guard cells to become flaccid, closing the stomatal pore.", spec),
        T("Why do turgid guard cells bend outward to open a stomatal pore, whereas flaccid guard cells straighten to close it?",
          "Guard cells have **radially oriented cellulose microfibrils and thicker, less elastic inner walls** bordering the pore that bow outward when turgid",
          ["Guard cells contain tiny mechanical hinges made of bone",
           "The pore is pulled open by contracting muscular fibers",
           "Guard cells lack cell walls and expand like round spheres"],
          "Differential wall thickness and radial micellation force turgid guard cells to bow outward; when turgor falls, inner walls collapse together.",
          "Thick inner walls and radial micellation cause guard cells to close when turgor drops.", spec),
        T("What vital trade-off does a plant face when ABA closes stomata during a prolonged heatwave and drought?",
          "Stomatal closure **conserves water by halting transpiration**, but **sharply reduces $CO_2$ uptake**, which suppresses photosynthesis and crop yield",
          ["Stomatal closure prevents nitrogen gas from leaking into leaves",
           "Stomatal closure causes roots to dissolve immediately",
           "Stomatal closure forces the plant to undergo meiosis"],
          "The fundamental trade-off: preventing fatal desiccation vs starving the plant of carbon dioxide needed for photosynthetic assimilation.",
          "Closing stomata saves water but suppresses carbon dioxide uptake and photosynthesis.", spec),
    ]
    return finish(seed, 41, S41, pick(seed, v), "mechanism_analysis", ["stomatal_closure_turgor_loss", "transpiration_photosynthesis_tradeoff"])


# ----------------------------------------------------------------------------
# 42. Seed Dormancy Maintenance by High ABA
# ----------------------------------------------------------------------------
S42 = "42_seed_dormancy_maintenance_by_high_aba_levels"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the physiological role of high concentrations of **abscisic acid (ABA)** in developing seeds on the parent plant?",
          "Maintaining **seed dormancy** and preventing premature, precocious germination (**vivipary**) while seeds are still on the mother plant",
          ["Stimulating immediate seedling emergence inside the dry pod",
           "Converting seed starch into toxic cyanide crystals",
           "Causing the seed coat to dissolve in the summer heat"],
          "Elevated ABA prevents vivipary (germinating on the parent plant) and establishes desiccation tolerance during seed maturation.",
          "High ABA maintains seed dormancy and prevents precocious germination (vivipary).", None),
        T("In many desert and Mediterranean plants, how is seed dormancy enforced by ABA naturally broken in the wild?",
          "Heavy rainfall **leaches water-soluble ABA out of the seed coat**, lowering ABA concentration and allowing germination to commence",
          ["Excessive cold destroys the plant's chloroplast DNA",
           "Direct sunlight oxidizes all carbohydrates into ash",
           "Soil bacteria digest the entire embryonic radicle"],
          "Rainfall leaching ensures seeds germinate only when sufficient soil moisture is present to support seedling establishment.",
          "Heavy rain leaches water-soluble ABA from seeds, allowing germination.", None),
        T("What is the evolutionary benefit of seed dormancy in wild plant species living in unpredictable environments?",
          "It spreads germination **temporally over multiple seasons (seed banking)**, preventing an entire cohort from dying in a single unseasonal drought",
          ["It ensures all seeds germinate on the exact same morning",
           "It prevents seeds from ever growing into adult plants",
           "It guarantees that all seeds are eaten by granivorous birds"],
          "Seed dormancy buffers populations against catastrophic environmental failure by distributing germination risks over time.",
          "Dormancy distributes germination over time, buffering against drought failure.", None),
    ]
    return finish(seed, 42, S42, pick(seed, v), "concept_explanation", ["seed_dormancy_aba_maintenance", "vivipary_prevention_seed_bank"])


# ----------------------------------------------------------------------------
# 43. Hormonal Antagonism: ABA vs Gibberellins
# ----------------------------------------------------------------------------
S43 = "43_antagonistic_hormonal_balance_aba_versus_gibberellin"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How do **abscisic acid (ABA)** and **gibberellins (GA)** interact in determining whether a mature seed remains dormant or germinates?",
          "They act **antagonistically**: high ABA promotes dormancy, while high gibberellin promotes germination; the **ABA:GA ratio** determines seed fate",
          ["They work cooperatively: high levels of both hormones are required for flowering",
           "They chemically fuse together to create synthetic auxin",
           "They have identical effects and can be used interchangeably"],
          "Seed fate is a tug-of-war: ABA represses germination genes and sustains dormancy; gibberellin breaks dormancy and activates digestive enzymes.",
          "ABA and GA are antagonistic: the ABA:GA ratio controls seed dormancy versus germination.", None),
        T("During prolonged cold stratification (winter cold treatment), what change occurs in the relative levels of ABA and gibberellins inside dormant seeds?",
          "**ABA levels decline** through metabolic degradation, while **gibberellin levels gradually increase**, preparing the seed for spring germination",
          ["Both ABA and gibberellin levels triple simultaneously",
           "ABA rises to 100% while gibberellin drops to zero",
           "Both hormones are converted into inorganic mineral ash"],
          "Winter chilling breaks dormancy by catabolizing inhibitory ABA and up-regulating gibberellin biosynthetic enzymes before spring.",
          "Chilling lowers ABA and raises gibberellins, breaking dormancy for spring.", None),
        T("What term in plant physiology describes two hormones that exert opposing regulatory effects on the same biological process (e.g. ABA vs GA)?",
          "**Hormonal antagonism**", ["Hormonal synergy", "Hormonal symbiosis", "Enzyme denaturation"],
          "Antagonistic interactions enable fine-tuned biological switches by balancing opposing inhibitory and stimulatory signals.",
          "Hormonal antagonism refers to opposing effects exerted by two hormones.", None),
    ]
    return finish(seed, 43, S43, pick(seed, v), "concept_explanation", ["aba_ga_hormonal_antagonism", "ratio_governing_germination"])


# ----------------------------------------------------------------------------
# 44. Chemical Defences: Tannins & Protein Precipitation
# ----------------------------------------------------------------------------
S44 = "44_chemical_defences_tannins_protein_precipitation"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In plant defence, how do **tannins** protect plants such as *Acacia* (thorn trees) and rooibos against mammalian herbivores?",
          "They are bitter, astringent polyphenols that **bind to and precipitate salivary and digestive enzymes**, drastically reducing protein digestibility and nutrient absorption",
          ["They act as sweet attractants that entice herbivores to eat only weeds",
           "They emit loud ultrasonic sounds that frighten approaching grazers",
           "They instantly paralyze the heart muscle of all insects within five meters"],
          "Tannins complex with dietary proteins and digestive proteases, causing mouth astringency and rendering plant tissues nutritionally unpalatable.",
          "Tannins bind digestive proteins, reducing digestibility and discouraging herbivores.", None),
        T("When an *Acacia* tree is browsed by a kudu or giraffe in the African savanna, what systemic biochemical response occurs within minutes?",
          "The tree rapidly **increases tannin synthesis in neighboring leaves** and releases airborne **ethylene gas** to warn adjacent trees to elevate their tannin levels",
          ["The tree immediately drops all its leaves and branches",
           "The tree converts all its sap into pure honey",
           "The tree withdraws all water down into its deepest roots"],
          "Browsing induces rapid de novo tannin synthesis; volatile ethylene alerts neighboring trees to prime chemical defences against approaching herbivores.",
          "Browsing induces tannin synthesis and releases ethylene to warn neighboring trees.", None),
        T("What noticeable sensation do tannins produce in the mouth of a herbivore or human drinking over-steeped black tea?",
          "An **astringent, drying, puckering sensation** caused by the precipitation of lubricating salivary proline-rich proteins",
          ["An intense burning sensation identical to chili pepper capsaicin",
           "A freezing sensation that numbs all taste buds permanently",
           "A sugary sweet coating that stimulates excessive eating"],
          "Tannin cross-linking with salivary mucins strips the oral cavity of lubrication, signaling potential toxicity and deterring further feeding.",
          "Tannins precipitate salivary proteins, creating a dry, astringent sensation.", None),
    ]
    return finish(seed, 44, S44, pick(seed, v), "concept_explanation", ["tannins_protein_precipitation", "acacia_herbivore_deterrence"])


# ----------------------------------------------------------------------------
# 45. Chemical Defences: Toxic Alkaloids as Neurotoxins
# ----------------------------------------------------------------------------
S45 = "45_chemical_defences_toxic_alkaloids_neurotoxins"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What chemical class of plant defensive compounds includes **nicotine, caffeine, morphine, and solanine**?",
          "**Alkaloids**: bitter-tasting, nitrogen-containing secondary metabolites that disrupt nervous and metabolic systems in herbivores",
          ["Polysaccharides", "Triglycerides", "Inorganic nitrates"],
          "Alkaloids are basic nitrogenous compounds that interfere with neurotransmission, enzyme function, and DNA replication in herbivores.",
          "Alkaloids are nitrogen-containing secondary metabolites that deter herbivores.", None),
        T("How does the alkaloid **nicotine** synthesized in tobacco roots and translocated to leaves defend against insect herbivores?",
          "It acts as a potent **neurotoxin** that binds to acetylcholine receptors in insect nerve synapses, causing convulsions, paralysis, and death",
          ["It freezes the insect's digestive tract into solid ice",
           "It dissolves the insect's chitinous exoskeleton on contact",
           "It emits an unpleasant odor that repels plant-pollinating bees"],
          "Nicotine hyperstimulates nicotinic acetylcholine receptors, disrupting synaptic transmission and lethal to feeding insect larvae.",
          "Nicotine acts as a synaptic neurotoxin against insect herbivores.", None),
        T("Why do agricultural crops like green potatoes and potato sprouts present a poisoning hazard to humans and livestock?",
          "They accumulate high levels of **solanine**, a toxic glycoalkaloid that inhibits acetylcholinesterase and disrupts cell membranes",
          ["They contain excessive amounts of digestible vitamin C",
           "They absorb radioactive carbon from garden soil",
           "They synthesize pure hydrochloric acid in sunlight"],
          "Solanine and chaconine accumulate in green, light-exposed potato tissues, causing gastrointestinal cramps, vomiting, and neurological toxicity.",
          "Green potatoes contain toxic solanine, a protective glycoalkaloid.", None),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["alkaloid_defences_neurotoxins", "nicotine_solanine_toxicity"])


# ----------------------------------------------------------------------------
# 46. Chemical Defences: Terpenes, Resins & Phytoalexins
# ----------------------------------------------------------------------------
S46 = "46_chemical_defences_terpenes_resins_and_phytoalexins"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What class of defensive plant chemicals includes **essential oils, pine resins, and pyrethrins** that repel or poison herbivorous insects?",
          "**Terpenes (terpenoids)**", ["Carbohydrates", "Phospholipids", "Nucleic acids"],
          "Terpenes are lipid-soluble hydrocarbon secondary metabolites with pungent odors that deter feeding, gum up insect mouthparts, and disrupt insect physiology.",
          "Terpenes are aromatic compounds that repel or poison herbivores.", None),
        T("What are **phytoalexins** in plant pathology and defence?",
          "**Antimicrobial compounds** synthesized rapidly by plant cells around a localized site of bacterial or fungal infection to halt pathogen spread",
          ["Structural proteins forming the primary cell wall",
           "Digestive enzymes that dissolve nitrogen-fixing bacteria",
           "Hormones that stimulate root hair elongation in dry soil"],
          "Phytoalexins (e.g. phaseollin, pisatin) are low-molecular-weight antibiotics produced de novo upon pathogen recognition to arrest infection.",
          "Phytoalexins are antimicrobial compounds produced in response to pathogen infection.", None),
        T("How does sticky **conifer resin (pitch)** physically and chemically defend pine trees against bark beetle infestations?",
          "It flows under hydrostatic pressure to **physically flush out and trap beetles** in sticky resin while toxic monoterpenes poison the beetles and their fungal symbionts",
          ["It provides a high-protein feast that makes beetles too heavy to fly",
           "It dissolves the tree bark so beetles have nowhere to live",
           "It cools the trunk to absolute zero during winter storms"],
          "Resin provides mechanical entrapment ('pitching out') combined with potent terpene insecticides that prevent gallery excavation.",
          "Conifer resin traps beetles physically and poisons them with toxic terpenes.", None),
    ]
    return finish(seed, 46, S46, pick(seed, v), "concept_explanation", ["terpenes_resins_defence", "phytoalexin_antimicrobial_response"])


# ----------------------------------------------------------------------------
# 47. Mechanical Defences: Thorns (Modified Stems)
# ----------------------------------------------------------------------------
S47 = "47_mechanical_defences_thorns_modified_woody_branches"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = plant_defences_thorns_spines_prickles_svg(r)
    v = [
        T("In plant morphology, what is the anatomical definition and origin of a true **thorn** (e.g. in *Bougainvillea*, *Dovyalis*, or citrus)?",
          "A **modified, sharp woody stem or branch** that originates from an **axillary bud** and contains internal **vascular tissue (xylem and phloem)**",
          ["A modified flower petal that dried out in the sun",
           "A superficial outgrowth of the epidermal cell layer containing no vascular bundles",
           "A modified root that emerged above ground to capture prey"],
          "Thorns are modified shoot branches arising from axillary buds, characterized by deep structural integration with the stem vascular cylinder.",
          "Thorns are modified woody stems containing vascular tissue.", spec),
        T("How does the presence of sharp woody thorns protect savanna shrubs and trees against large mammalian herbivores like goats and antelopes?",
          "They **inflict painful lacerations to herbivore mouths, lips, and tongues**, sharply limiting bite size and slowing down browsing consumption rates",
          ["They inject concentrated hydrochloric acid directly into herbivore blood",
           "They emit high-voltage electric shocks whenever touched",
           "They trap herbivores like spider webs until they starve"],
          "Thorns act as mechanical feeding deterrents, reducing bite volume and increasing handling time to discourage sustained browsing.",
          "Thorns cause painful oral lacerations, deterring browsing herbivores.", spec),
        T("Which structural feature conclusively distinguishes a true **thorn** from a surface prickle when examined under a light microscope?",
          "A true thorn contains a central core of **vascular tissue (vascular bundles)** continuous with the stem stele",
          ["A true thorn has chloroplasts in its epidermis",
           "A true thorn dissolves completely in water",
           "A true thorn is made entirely of dead keratin protein"],
          "Because thorns are modified branches, they possess internal vascular bundles and woody xylem, unlike superficial prickles.",
          "True thorns contain vascular tissue continuous with the main stem.", spec),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["thorns_modified_woody_stems", "vascular_bundle_distinction"])


# ----------------------------------------------------------------------------
# 48. Mechanical Defences: Spines (Modified Leaves)
# ----------------------------------------------------------------------------
S48 = "48_mechanical_defences_spines_modified_leaves"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = plant_defences_thorns_spines_prickles_svg(r)
    v = [
        T("What is the anatomical origin and definition of a plant **spine** (e.g. in cacti or *Aloe ferox*)?",
          "A **modified, hardened sharp leaf, leaflet, stipule, or leaf margin** that contains vascular tissue",
          ["A sharp outgrowth of the outer bark epidermis lacking all veins",
           "A dried fibrous root hair emerging from the leaf blade",
           "A calcified pollen grain anchored to the stem cuticle"],
          "Spines are modified foliar organs (leaves or stipules) heavily lignified for mechanical defence and reducing transpirational surface area.",
          "Spines are modified, sharp leaves or stipules with vascular tissue.", spec),
        T("In arid desert succulents such as cacti, what DUAL evolutionary functions are served by foliar **spines**?",
          "They **deter thirsty herbivores from grazing** on succulent tissues, and their reduced surface area **minimizes transpirational water loss** while casting protective shade",
          ["They absorb oxygen from clouds and synthesize glucose at night",
           "They collect nitrogen gas directly from desert sand dunes",
           "They attract insect pollinators with sweet sugar nectar"],
          "Spines protect moisture-rich succulent stems from desiccated herbivores while eliminating broad leaf blades that would transpire excessively.",
          "Spines deter herbivores and reduce water loss in arid environments.", spec),
        T("In which South African indigenous plant are sharp marginal **spines** prominent along the fleshy leaf edges to deter browsing herbivores?",
          "**The bitter aloe (*Aloe ferox*)**", ["The yellowwood tree (*Podocarpus*)", "Rooibos (*Aspalathus linearis*)", "The water lily (*Nymphaea*)"],
          "*Aloe ferox* displays prominent, rigid, sharp reddish-brown spines along leaf margins and keel to discourage large browsing animals.",
          "Aloe ferox possesses sharp marginal leaf spines for defence.", spec),
    ]
    return finish(seed, 48, S48, pick(seed, v), "concept_explanation", ["spines_modified_foliar_organs", "aloe_ferox_desert_adaptation"])


# ----------------------------------------------------------------------------
# 49. Mechanical Defences: Prickles (Epidermal Outgrowths)
# ----------------------------------------------------------------------------
S49 = "49_mechanical_defences_prickles_epidermal_outgrowths"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = plant_defences_thorns_spines_prickles_svg(r)
    v = [
        T("What is the precise morphological definition of a plant **prickle** (e.g. on rose bushes *Rosa* or brambles)?",
          "A **superficial, pointed outgrowth of the epidermis and cortex** that contains **NO vascular tissue** and can be easily snapped off laterally",
          ["A modified woody branch originating from an axillary bud",
           "A modified taproot emerging from the stem nodes",
           "A specialized stamen that failed to produce pollen"],
          "Prickles are superficial cortical/epidermal emergences without internal vascular strands, readily detached sideways from the stem.",
          "Prickles are superficial epidermal outgrowths lacking vascular tissue.", spec),
        T("Why can a gardener easily snap a rose 'thorn' (prickle) off a stem sideways with their thumb without tearing the underlying wood?",
          "Because prickles are **strictly superficial epidermal structures** that are **not connected to the internal woody vascular cylinder**",
          ["Because rose stems are hollow tubes filled with air",
           "Because prickles are made of soft unlignified jelly",
           "Because the plant deliberately loosens prickles during daylight"],
          "Lacking vascular connections to the stele, prickles fracture cleanly at the cortex-epidermis interface without damaging xylem vessels.",
          "Prickles lack vascular connections and snap off cleanly from the bark.", spec),
        T("Complete the three-way morphological comparison: Thorns are modified stems with vascular tissue; Spines are modified leaves with vascular tissue; Prickles are:",
          "**Epidermal/cortical outgrowths containing NO vascular tissue**",
          ["Modified roots containing dead xylem vessels only",
           "Modified seeds containing living twin embryos",
           "Modified stomatal guard cells that enlarged ten times"],
          "The tripartite CAPS botanical classification distinguishes thorns (stem), spines (leaf), and prickles (epidermal emergences).",
          "Prickles are epidermal outgrowths lacking vascular tissue.", spec),
    ]
    return finish(seed, 49, S49, pick(seed, v), "concept_explanation", ["prickles_epidermal_outgrowths", "thorns_spines_prickles_comparison"])


# ----------------------------------------------------------------------------
# 50. Microscopic & Barrier Defences: Trichomes, Raphides & Cuticle
# ----------------------------------------------------------------------------
S50 = "50_microscopic_and_barrier_defences_trichomes_raphides_cuticle"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How do stinging glandular **trichomes** (e.g. in stinging nettles *Urtica*) physically and chemically deter mammalian and insect herbivores?",
          "They are brittle silica-tipped hairs that **snap upon contact like hypodermic needles, injecting painful irritant chemicals (histamine, acetylcholine, formic acid)** into skin",
          ["They coat the herbivore with sweet honey to attract harmless ants",
           "They freeze the herbivore's tongue to sub-zero temperatures",
           "They wrap around herbivore legs to physically trip them over"],
          "Silica glass-like tips break off to form sharp cannula that inject inflammatory histamine and formic acid into dermis tissues.",
          "Glandular trichomes inject painful chemical irritants like hypodermic needles.", None),
        T("What are **raphides** and how do they defend plants such as *Dieffenbachia* (dumb cane) and wild arums against herbivory?",
          "Microscopic, needle-shaped crystals of **calcium oxalate** that physically lacerate mouth tissues and facilitate toxin entry",
          ["Microscopic air bubbles that pop loudly to scare herbivores",
           "Tiny pearls of calcium carbonate that sweeten the leaves",
           "Microscopic wood splinters that dissolve inside saliva"],
          "Sharp raphide needle idioblasts puncture oral mucous membranes when chewed, causing intense burning, swelling, and temporary vocal paralysis.",
          "Raphides are sharp calcium oxalate crystals that lacerate herbivore mouths.", None),
        T("How does a **thick waxy cuticle** and suberized **bark (cork)** provide an essential baseline physical barrier against pathogens and herbivores?",
          "It forms an **impermeable structural barrier** preventing fungal hyphae and bacteria from penetrating, while reducing water loss and resisting small insect jaws",
          ["It absorbs all ultraviolet radiation to prevent cellular respiration",
           "It emits toxic radioactive rays that destroy all microbes",
           "It allows the plant to swim across flooded wetlands"],
          "Cuticular wax and suberin polymers form hydrophobic mechanical shields that block fungal appressorium penetration and insect abrasions.",
          "Waxy cuticles and suberized bark form impermeable physical barriers against pathogens.", None),
    ]
    return finish(seed, 50, S50, pick(seed, v), "concept_explanation", ["trichomes_stinging_nettles", "raphides_calcium_oxalate_defence"])


# ----------------------------------------------------------------------------
# BUILDERS DICTIONARY & SUBSKILLS REGISTRATION (26 - 50)
# ----------------------------------------------------------------------------
BUILDERS_26_50 = {
    S26: builder_26,
    S27: builder_27,
    S28: builder_28,
    S29: builder_29,
    S30: builder_30,
    S31: builder_31,
    S32: builder_32,
    S33: builder_33,
    S34: builder_34,
    S35: builder_35,
    S36: builder_36,
    S37: builder_37,
    S38: builder_38,
    S39: builder_39,
    S40: builder_40,
    S41: builder_41,
    S42: builder_42,
    S43: builder_43,
    S44: builder_44,
    S45: builder_45,
    S46: builder_46,
    S47: builder_47,
    S48: builder_48,
    S49: builder_49,
    S50: builder_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())
