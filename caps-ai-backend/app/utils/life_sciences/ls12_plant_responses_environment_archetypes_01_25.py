"""Subskills 01 to 25 for Grade 12 Life Sciences: Plant responses to the environment.

Covers:
- General phytohormone concepts (synthesis, vascular transport, action)
- Auxin synthesis (apical meristems, basipetal transport)
- Apical dominance (lateral bud inhibition, decapitation, agar block replacement)
- Differential sensitivity of roots vs shoots
- Phototropism mechanics (unilateral light, lateral auxin translocation, differential elongation)
- Classical coleoptile investigations: Darwin & Darwin (1880), Boysen-Jensen (1913), Went (1928)
- Geotropism mechanics: root vs shoot responses, statolith amyloplasts, horizontal seedling curvature
- Clinostat investigations (rotating vs stationary controls)
- Experimental design, variables, validity, reliability, and evolutionary significance
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_plant_responses_environment_common import (
    T,
    finish,
    pick,
    phototropism_bending_svg,
    geotropism_radicle_plumule_svg,
    clinostat_experiment_svg,
    classical_darwin_coleoptile_svg,
)


# ----------------------------------------------------------------------------
# 01. Phytohormone Concepts: Synthesis & Transport
# ----------------------------------------------------------------------------
S01 = "01_general_phytohormone_concepts_synthesis_and_target_transport"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the precise biological definition of a **plant hormone (phytohormone)**?",
          "An **organic chemical messenger** produced in minute concentrations in growing regions (meristems) and transported to target tissues to regulate growth and development",
          ["An inorganic mineral absorbed through root hairs by active transport",
           "An enzyme secreted into digestive vacuoles to hydrolyze starch",
           "A structural polysaccharide forming the secondary plant cell wall"],
          "Phytohormones are specialized chemical messengers synthesized in growing tissues (meristems) that elicit physiological responses at minute concentrations.",
          "Phytohormones are organic chemical regulators active in minute amounts."),
        T("Through which plant vascular tissues are phytohormones such as auxins and abscisic acid primarily transported to their target sites?",
          "**Phloem (for polar basipetal auxin transport)** and **Xylem (for root-to-leaf ABA transpiration stream)**",
          ["Sclerenchyma fibers and collenchyma ribs",
           "Cork cambium and lenticels exclusively",
           "Pith parenchyma cells via passive gas diffusion"],
          "Auxins move cell-to-cell and via phloem parenchyma, while root-derived ABA travels up the xylem in the transpiration stream.",
          "Phytohormones are transported via phloem and xylem vascular pathways."),
        T("Why are plant hormones required in only **extremely low (minute) concentrations** to produce significant physiological responses?",
          "They bind to **high-affinity membrane receptors** that trigger powerful intracellular **biochemical signal transduction cascades**",
          ["They are physically converted into cellulose fibers during cell elongation",
           "They function as the main source of calories for cellular respiration",
           "They replace DNA polymerases during mitotic spindle assembly"],
          "Hormone-receptor binding amplifies signals through enzyme cascades, eliciting profound cellular responses from microscopic hormone quantities.",
          "High-affinity receptors amplify the hormonal signal inside target cells."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["phytohormone_definition", "signal_transduction_sensitivity"])


# ----------------------------------------------------------------------------
# 02. Auxin Synthesis & Basipetal Polar Transport
# ----------------------------------------------------------------------------
S02 = "02_auxin_synthesis_apical_meristem_and_basipetal_transport"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In which primary anatomical region of a growing plant are **auxins (indole-3-acetic acid / IAA)** primarily synthesized?",
          "The **shoot apical meristem** and rapidly growing young terminal leaves",
          ["The mature non-photosynthetic woody heartwood",
           "The Casparian strip of root endodermal cells",
           "The protective outer suberized cork layer"],
          "Auxins are synthesized predominantly in actively dividing shoot apical meristems and developing young leaves.",
          "Auxins are synthesized in shoot apical meristems."),
        T("What term describes the directional transport of auxins from the apical tip downward towards the base and roots of the stem?",
          "**Basipetal (polar) transport**",
          ["Acropetal lateral sublimation", "Radial centrifugal expulsion", "Guttation pressure flow"],
          "Polar basipetal transport refers to the unidirectional movement of auxin from shoot apex toward the morphological base.",
          "Basipetal transport is the downward polar movement of auxin."),
        T("Which essential cellular process is directly stimulated by auxin in the elongation zone situated just beneath the shoot apical meristem?",
          "**Cell elongation** (via proton pumping that acidifies cell walls, activating expansins)",
          ["Meiotic reduction division of pollen mother cells",
           "Lignification and immediate cell death of tracheids",
           "Stomatal closure during bright sunny mornings"],
          "Auxin activates plasma membrane proton pumps ($H^+$-ATPases), acidifying the wall to loosen cellulose microfibrils via expansins (Acid Growth Hypothesis).",
          "Auxin stimulates cell elongation in the sub-apical zone."),
    ]
    return finish(seed, 2, S02, pick(seed, v), "concept_explanation", ["auxin_synthesis_site", "polar_basipetal_transport"])


# ----------------------------------------------------------------------------
# 03. Apical Dominance Mechanics
# ----------------------------------------------------------------------------
S03 = "03_apical_dominance_auxin_inhibition_of_lateral_buds"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In plant physiology, what is the phenomenon known as **apical dominance**?",
          "The **suppression of lateral (axillary) bud growth** by high concentrations of auxin diffusing down from the apical terminal bud",
          ["The dominance of root growth over shoot growth during winter droughts",
           "The exclusive production of male flowers at the apex of the canopy",
           "The inhibition of photosynthesis by excessive sunlight at midday"],
          "Apical dominance occurs when high auxin levels produced at the shoot tip diffuse basipetally, keeping axillary buds dormant.",
          "Apical dominance is the inhibition of lateral buds by the apical bud."),
        T("What evolutionary advantage does apical dominance confer upon growing terrestrial plants?",
          "It promotes **rapid upward vertical growth toward light**, allowing the plant to outcompete neighboring vegetation in dense canopies",
          ["It prevents the plant from absorbing excessive water during downpours",
           "It allows roots to grow horizontally along the soil surface",
           "It eliminates the need for nitrogen-fixing bacteria in the rhizosphere"],
          "Vertical extension enables plants to reach sunlight above competitors before allocating resources to broad lateral branching.",
          "Vertical growth toward light helps outcompete neighboring plants for sunlight."),
        T("Which plant hormone acts antagonistically to auxins in apical dominance by promoting the outgrowth of lateral axillary buds?",
          "**Cytokinins**", ["Abscisic acid", "Ethylene gas", "Gibberellic acid"],
          "Cytokinins transported up from roots stimulate lateral bud cell division, opposing auxin-mediated apical dominance.",
          "Cytokinins stimulate lateral bud growth, opposing auxin inhibition."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_explanation", ["apical_dominance_definition", "auxin_cytokinin_antagonism"])


# ----------------------------------------------------------------------------
# 04. Apical Dominance: Decapitation & Pruning
# ----------------------------------------------------------------------------
S04 = "04_apical_dominance_decapitation_and_lateral_branching"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What physiological change occurs when a gardener prunes (decapitates) the terminal apical bud of a hedge plant?",
          "The **source of auxin is removed**, releasing lateral (axillary) buds from inhibition and causing them to develop into **bushy lateral branches**",
          ["The plant ceases all photosynthesis and undergoes total defoliation",
           "The roots immediately die due to toxic sap buildup",
           "The stem immediately forms thorns along its entire length"],
          "Excision of the apical bud eliminates the main auxin source, releasing dormant axillary buds to produce lateral shoots.",
          "Removing the apical bud removes the auxin source, allowing lateral buds to grow."),
        T("Why do commercial fruit growers routinely pinch off the growing tips of young fruit trees?",
          "To promote **lateral branching**, resulting in a broader canopy with more flowering sites and higher fruit yield",
          ["To prevent the tree from absorbing soil fertilizer",
           "To force the leaves to synthesize abscisic acid",
           "To convert all diploid cells into haploid gametophytes"],
          "Encouraging lateral branches creates an open, spreading tree structure that maximizes light interception and fruiting wood.",
          "Pruning tips induces bushy lateral branching for greater flowering and fruit yields."),
        T("If the terminal bud of a bean plant is excised, which hormone's concentration in the lateral axillary buds drops sharply?",
          "**Auxin (IAA)**", ["Gibberellin", "Ethylene", "Abscisic acid"],
          "Decapitation removes the primary site of auxin synthesis, causing auxin levels in neighboring nodes to plunge.",
          "Auxin concentration drops in the stem nodes following apical decapitation."),
    ]
    return finish(seed, 4, S04, pick(seed, v), "concept_explanation", ["apical_decapitation_bushiness", "pruning_horticultural_application"])


# ----------------------------------------------------------------------------
# 05. Apical Dominance: Agar Block Replacement Experiment
# ----------------------------------------------------------------------------
S05 = "05_apical_dominance_agar_replacement_experiment"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In an investigation, the terminal bud of a dicot plant is excised and an **agar block infused with synthetic auxin** is placed on the decapitated stump. What is the expected biological outcome?",
          "The **lateral buds remain dormant and inhibited**, proving that auxin alone mediates apical dominance",
          ["The lateral buds grow three times faster than normal",
           "The plant immediately forms adventitious roots at the cut tip",
           "The leaves turn yellow and drop off within two hours"],
          "Supplying exogenous auxin to the cut stump replicates the intact apical bud, sustaining lateral bud dormancy.",
          "Auxin-infused agar maintains lateral bud inhibition on a decapitated stump."),
        T("In the apical dominance experiment, what is the crucial purpose of placing a plain, **untreated agar block (without auxin)** on a second decapitated plant?",
          "It acts as a **negative control**, proving that the physical presence or weight of agar does not inhibit lateral bud outgrowth",
          ["To fertilize the cut wound with essential soil minerals",
           "To absorb toxic waste gases released by the stem",
           "To stimulate rapid flowering within 24 hours"],
          "A plain agar block ensures any observed inhibition in the test plant is caused specifically by auxin, not by the agar medium.",
          "The untreated agar block serves as an experimental negative control."),
        T("What conclusion can be drawn if lateral buds grow out when plain agar is applied, but stay dormant when auxin agar is applied to a decapitated shoot?",
          "**Auxin produced at the shoot apex is the specific chemical agent responsible for maintaining apical dominance**",
          ["Auxin is a toxic waste product that stunts all plant growth permanently",
           "Agar blocks contain poisonous heavy metals that kill lateral buds",
           "Apical dominance is controlled exclusively by soil moisture levels"],
          "The differential response directly confirms that auxin is necessary and sufficient to enforce lateral bud dormancy.",
          "Auxin from the apex is the chemical regulator enforcing apical dominance."),
    ]
    return finish(seed, 5, S05, pick(seed, v), "experiment_analysis", ["agar_block_auxin_control", "apical_dominance_proof"])


# ----------------------------------------------------------------------------
# 06. Auxin Sensitivity Curves: Roots vs Shoots
# ----------------------------------------------------------------------------
S06 = "06_auxin_differential_sensitivity_shoots_vs_roots"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the sensitivity of **root cells** to auxin concentration compare to that of **stem (shoot) cells**?",
          "Roots are **far more sensitive** to auxin: an auxin concentration that maximally stimulates shoot elongation **strongly inhibits root elongation**",
          ["Roots and shoots require the exact same auxin concentration for optimal elongation",
           "Roots require 1 000 times higher auxin concentrations than shoots to grow",
           "Roots are completely insensitive to auxin and respond only to gibberellins"],
          "Roots have an optimal auxin concentration orders of magnitude lower than shoots; concentrations optimal for stems are toxic/inhibitory to roots.",
          "Roots are far more sensitive to auxin than shoots; high auxin inhibits root growth."),
        T("On an auxin dose-response curve, what effect does a **high concentration of auxin** have on cell elongation in the root versus the shoot?",
          "It **stimulates cell elongation in shoots**, but **inhibits cell elongation in roots**",
          ["It inhibits elongation in both shoots and roots equally",
           "It stimulates elongation in roots while inhibiting shoots",
           "It triggers immediate cell lysis in all plant organs"],
          "The classical auxin response curve demonstrates root inhibition and shoot stimulation at equivalent elevated concentrations.",
          "High auxin stimulates shoot elongation but inhibits root elongation."),
        T("Why do root cells become inhibited by auxin concentrations that are optimal for shoot elongation?",
          "High auxin levels in roots stimulate the synthesis of **ethylene**, which suppresses cellular elongation",
          ["Root cells lack cell walls and burst under osmotic pressure",
           "Root cells digest all their mitochondria in the presence of auxin",
           "Root cells cannot absorb water when auxin is present"],
          "Elevated auxin in root tissues induces 1-aminocyclopropane-1-carboxylate (ACC) synthase, producing ethylene which arrests cell elongation.",
          "Excess auxin in roots triggers ethylene production, arresting cell elongation."),
    ]
    return finish(seed, 6, S06, pick(seed, v), "concept_explanation", ["auxin_dose_response_curve", "differential_sensitivity_roots_shoots"])


# ----------------------------------------------------------------------------
# 07. Phototropism Definition: Positive vs Negative
# ----------------------------------------------------------------------------
S07 = "07_phototropism_definition_positive_vs_negative_tropism"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = phototropism_bending_svg(r)
    v = [
        T("What is the precise biological definition of **phototropism** in plants?",
          "The **directional growth response** of a plant organ with respect to the direction of a **unilateral light stimulus**",
          ["The biochemical synthesis of carbohydrates using solar photon energy",
           "The opening and closing of stomata in response to morning sunlight",
           "The movement of chloroplasts toward the upper epidermis of leaves"],
          "Phototropism is an auxin-mediated directional growth curvature toward or away from an asymmetric light source.",
          "Phototropism is a directional growth movement in response to unilateral light.", spec),
        T("How are plant shoots and roots classified regarding their phototropic growth movements?",
          "Shoots are **positively phototropic** (grow toward light); roots are generally **negatively phototropic** (grow away from light)",
          ["Shoots are negatively phototropic; roots are positively phototropic",
           "Both shoots and roots are strictly positively phototropic",
           "Both shoots and roots are non-responsive to light stimuli"],
          "Shoots orient toward illumination (positive phototropism) to optimize light capture; roots orient away from light (negative phototropism) into soil.",
          "Shoots show positive phototropism; roots show negative phototropism.", spec),
        T("Which term designates a growth response toward a stimulus versus a growth response away from a stimulus?",
          "**Positive tropism** (toward stimulus) and **Negative tropism** (away from stimulus)",
          ["Endotropic response and Ectotropic response",
           "Anabolic curvature and Catabolic curvature",
           "Mitotic tropism and Meiotic tropism"],
          "A tropism is positive when curvature is oriented toward the stimulus source, and negative when oriented away.",
          "Growth toward a stimulus is positive; growth away is negative.", spec),
    ]
    return finish(seed, 7, S07, pick(seed, v), "concept_explanation", ["phototropism_definition", "positive_negative_tropisms"])


# ----------------------------------------------------------------------------
# 08. Unilateral Light & Auxin Lateral Translocation
# ----------------------------------------------------------------------------
S08 = "08_unilateral_light_auxin_lateral_translocation_to_shaded_side"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = phototropism_bending_svg(r)
    v = [
        T("When a seedling shoot is exposed to **unilateral light** from one side, how is auxin redistributed across the tip?",
          "Auxins are **laterally translocated away from the illuminated side to the shaded side** of the shoot tip",
          ["Auxins are concentrated entirely on the illuminated side",
           "Auxins are destroyed completely throughout the entire shoot",
           "Auxins move down into the root system within two seconds"],
          "Photoreceptors (phototropins) on the illuminated side activate asymmetric PIN transporter proteins, pumping auxin laterally to the shaded flank.",
          "Auxin moves laterally to the shaded side of the shoot tip.", spec),
        T("Which blue-light photoreceptor protein located in the shoot tip perceives unilateral light direction in phototropism?",
          "**Phototropin**", ["Hemoglobin", "Chlorophyll a", "Phytochrome red"],
          "Phototropins (phot1 and phot2) are flavoprotein photoreceptors that auto-phosphorylate under blue light to establish the auxin gradient.",
          "Phototropin is the blue-light receptor initiating phototropic curvature.", spec),
        T("If a shoot seedling receives **uniform overhead illumination** from directly above, how will auxin distribute and how will the shoot grow?",
          "Auxins distribute **symmetrically (equally) on all sides**, resulting in **straight vertical upward growth**",
          ["Auxins accumulate on the north side, causing horizontal bending",
           "Auxin synthesis halts, causing the seedling to wither",
           "Auxins move only to the epidermis, causing epidermal peeling"],
          "Uniform light yields equal bilateral auxin concentrations, stimulating identical cell elongation on all sides and vertical growth.",
          "Uniform light produces symmetrical auxin distribution and straight vertical growth.", spec),
    ]
    return finish(seed, 8, S08, pick(seed, v), "mechanism_analysis", ["auxin_lateral_translocation", "phototropin_blue_light_receptor"])


# ----------------------------------------------------------------------------
# 09. Differential Cell Elongation & Stem Curvature
# ----------------------------------------------------------------------------
S09 = "09_differential_cell_elongation_shaded_vs_illuminated_side"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = phototropism_bending_svg(r)
    v = [
        T("Why does a higher concentration of auxin on the shaded side of a shoot cause the stem to **curve towards the light**?",
          "Cells on the shaded side **elongate faster and to a greater extent** than cells on the illuminated side, causing differential growth that bends the stem",
          ["Cells on the shaded side divide ten times faster by meiosis",
           "Cells on the illuminated side absorb excess calcium and solidify",
           "Cells on the shaded side contract like muscle fibers to pull the stem"],
          "Differential cell elongation across the stem axis forces the stem to curve toward the side with slower elongation (the illuminated side).",
          "Cells on the shaded side elongate faster, bending the shoot toward light.", spec),
        T("According to the **Acid Growth Hypothesis**, how does auxin stimulate rapid cell elongation in shoot cells?",
          "Auxin activates **proton ($H^+$) pumps**, acidifying the cell wall space and activating **expansin enzymes** that loosen cellulose microfibrils",
          ["Auxin removes all water from the vacuole to shrink the protoplast",
           "Auxin digests the nuclear envelope to speed up translation",
           "Auxin deposits thick layers of suberin along the primary wall"],
          "Proton extrusion lowers apoplastic pH to ~4.5, activating expansins that disrupt hydrogen bonds between cellulose and hemicellulose.",
          "Auxin activates proton pumps, acidifying walls to activate expansins for elongation.", spec),
        T("What provides the physical driving force that expands loosened plant cell walls during auxin-mediated elongation?",
          "**Turgor pressure** exerted by water inside the expanding central vacuole against the loosened wall",
          ["Capillary suction from atmospheric air currents",
           "Electrostatic repulsion between adjacent nuclei",
           "Gravitational pull pulling the cell downwards"],
          "Once cell wall rigidity is loosened by expansins, internal vacuolar turgor pressure stretches the wall outward.",
          "Turgor pressure drives the expansion of loosened cell walls.", spec),
    ]
    return finish(seed, 9, S09, pick(seed, v), "mechanism_analysis", ["acid_growth_hypothesis", "differential_elongation_bending"])


# ----------------------------------------------------------------------------
# 10. Classical Investigation: Darwin & Darwin (Opaque Cap)
# ----------------------------------------------------------------------------
S10 = "10_classical_investigation_darwin_coleoptile_opaque_cap"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = classical_darwin_coleoptile_svg(r)
    v = [
        T("In their 1880 experiments on oat coleoptiles, Charles Darwin and his son Francis placed an **opaque aluminium foil cap** over the coleoptile tip under unilateral light. What did they observe?",
          "The coleoptile **grew straight upwards without bending**, proving that the **tip is the site of light perception**",
          ["The coleoptile bent 90 degrees away from the light source",
           "The coleoptile immediately died and decomposed",
           "The coleoptile developed five flowering buds overnight"],
          "Shielding the tip from light abolished the phototropic response, demonstrating that light perception occurs exclusively in the apical tip.",
          "The opaque cap prevents light perception at the tip, so no bending occurs.", spec),
        T("What critical biological conclusion was drawn by the Darwins when an intact coleoptile bent towards light, but a tip-capped coleoptile did not?",
          "The **apical tip perceives the light stimulus**, and an 'influence' (signal) is transmitted downward to the elongation zone below",
          ["Light is perceived entirely by the mature root hairs underground",
           "Coleoptiles only grow when covered with metallic foil",
           "The elongation zone itself is the sole photoreceptor in plants"],
          "The Darwins concluded that light perception in the apex produces a mobile influence that travels down to stimulate unequal growth below.",
          "The tip senses light and transmits an influence downward to the growth zone.", spec),
        T("If an intact coleoptile exposed to unilateral light from the right bends to the right, what is the role of the intact tip in this response?",
          "It acts as the **receptor of the unilateral light stimulus** and synthesizes the mobile growth substance (auxin)",
          ["It acts as an anchor holding the plant firmly in the soil",
           "It stores starch granules for winter hibernation",
           "It serves as a reflective mirror focusing light onto roots"],
          "The tip detects the direction of incoming photons and establishes the lateral hormone gradient.",
          "The tip detects light direction and generates the chemical growth signal.", spec),
    ]
    return finish(seed, 10, S10, pick(seed, v), "experiment_analysis", ["darwin_opaque_cap_experiment", "site_of_light_perception"])


# ----------------------------------------------------------------------------
# 11. Classical Investigation: Darwin Transparent Cap Control
# ----------------------------------------------------------------------------
S11 = "11_classical_investigation_darwin_transparent_cap_control"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = classical_darwin_coleoptile_svg(r)
    v = [
        T("In Darwin's phototropism investigations, why was a coleoptile fitted with a **transparent glass/plastic cap** included alongside the opaque foil cap?",
          "As an **experimental control** to prove that the physical weight and mechanical touch of a cap does not impede bending",
          ["To keep the tip warm by generating a greenhouse effect",
           "To magnify the light rays entering the coleoptile tip",
           "To prevent carbon dioxide from escaping from the apical cells"],
          "The transparent cap controls for contact and weight variables, ensuring failure to bend under opaque foil is due strictly to lack of light.",
          "The transparent cap serves as a control for mechanical contact and weight.", spec),
        T("Under unilateral light from the right, what was the observed growth response of the coleoptile fitted with the **transparent cap**?",
          "It **bent normally towards the light**, confirming that light transmission through the cap allows perception and response",
          ["It stopped growing entirely due to plastic poisoning",
           "It grew straight down into the soil in reverse",
           "It curled into a tight coil at the soil surface"],
          "Because light penetrates the clear cap, phototropins in the tip are activated, producing normal phototropic bending.",
          "The clear cap allows light through, so normal phototropic curvature occurs.", spec),
        T("In scientific methodology, what is the function of an **experimental control** such as the transparent cap in Darwin's investigation?",
          "To isolate the **single independent variable being tested (light perception)** by holding all physical and mechanical factors constant",
          ["To generate extra data points to reach a statistical quota",
           "To alter the plant's genome through radiation exposure",
           "To replace the need for repeating the investigation"],
          "A valid control isolates the causal variable (photons reaching the tip) from extraneous confounding factors (cap weight/touch).",
          "Controls isolate the independent variable by ruling out confounding factors.", spec),
    ]
    return finish(seed, 11, S11, pick(seed, v), "experiment_analysis", ["darwin_transparent_cap_control", "experimental_control_validity"])


# ----------------------------------------------------------------------------
# 12. Classical Investigation: Darwin Base Shielding
# ----------------------------------------------------------------------------
S12 = "12_classical_investigation_darwin_base_shielding"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = classical_darwin_coleoptile_svg(r)
    v = [
        T("In a variation of Darwin's investigation, an **opaque collar** was placed around the **elongation base** of a coleoptile while leaving the apical tip uncovered under unilateral light. What happened?",
          "The coleoptile **bent normally towards the light**, proving that light perception does NOT occur in the elongation zone",
          ["The coleoptile severed itself at the position of the collar",
           "The coleoptile grew straight upwards without any bending",
           "The coleoptile bent away from the light source into the dark"],
          "Shielding the lower elongation zone does not prevent curvature because light perception occurs solely in the exposed apical tip.",
          "Shielding the base does not prevent bending because the tip senses the light.", spec),
        T("Comparing the opaque-capped tip coleoptile with the base-shielded coleoptile proves that:",
          "The **site of perception (the tip)** is anatomically separated from the **site of response (the sub-apical elongation zone)**",
          ["Plants lack internal chemical communication mechanisms",
           "Root cells migrate to the stem during phototropic bending",
           "Cell elongation requires direct photon absorption by every cell"],
          "The contrasting results demonstrate spatial separation between stimulus perception at the apex and growth response below.",
          "Stimulus perception at the tip is spatially separate from response in the stem.", spec),
        T("What term designates the anatomical region of the coleoptile where differential cell elongation physically causes curvature?",
          "The **sub-apical elongation zone**", ["The root cap", "The stomatal pore", "The Casparian strip"],
          "The elongation zone situated several millimeters behind the apical meristem is where cells lengthen in response to downward-moving auxin.",
          "The sub-apical elongation zone is where differential growth occurs.", spec),
    ]
    return finish(seed, 12, S12, pick(seed, v), "experiment_analysis", ["darwin_base_shielding", "perception_vs_response_separation"])


# ----------------------------------------------------------------------------
# 13. Classical Investigation: Boysen-Jensen (Gelatin Block)
# ----------------------------------------------------------------------------
S13 = "13_classical_investigation_boysen_jensen_gelatin_block"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In 1913, Peter Boysen-Jensen excised a coleoptile tip and reattached it with a thin permeable **gelatin block** inserted between the tip and stump under unilateral light. What was the result?",
          "The coleoptile **bent normally towards the light**, demonstrating that the growth signal is a **diffusible chemical substance**",
          ["The coleoptile ceased all growth because gelatin is completely poisonous",
           "The coleoptile bent 180 degrees away from the light into the soil",
           "The gelatin block turned into a green photosynthetic leaf"],
          "Water-soluble molecules like auxin readily diffuse through porous gelatin, restoring signal transmission and phototropic bending.",
          "Diffusible chemical signals pass through permeable gelatin, enabling phototropic bending."),
        T("What fundamental property of the phototropic signal was revealed by Boysen-Jensen's gelatin block experiment?",
          "The signal is a **mobile, water-soluble chemical messenger** rather than an electrical nerve impulse or mechanical wave",
          ["The signal is an electromagnetic radio wave generated by the tip",
           "The signal is a high-pressure jet of gaseous nitrogen",
           "The signal consists of living microscopic amoebae migrating down the stem"],
          "Diffusion through aqueous gelatin confirmed that the transmitted influence is a soluble chemical molecule (later identified as auxin).",
          "Transmission through gelatin confirms the signal is a diffusible chemical."),
        T("Why did Boysen-Jensen select **gelatin** rather than glass or metal as the permeable spacer in this investigation?",
          "Gelatin contains a **porous aqueous matrix** through which dissolved hydrophilic molecules can easily diffuse",
          ["Gelatin provides high tensile strength to physically support the heavy tip",
           "Gelatin reflects all ultraviolet radiation away from the coleoptile",
           "Gelatin supplies glucose to fuel immediate cellular respiration"],
          "The hydrated protein network of gelatin allows water-soluble solutes to migrate across the surgical gap.",
          "Gelatin is a porous aqueous medium that allows water-soluble diffusion."),
    ]
    return finish(seed, 13, S13, pick(seed, v), "experiment_analysis", ["boysen_jensen_gelatin_block", "diffusible_chemical_messenger"])


# ----------------------------------------------------------------------------
# 14. Classical Investigation: Boysen-Jensen (Mica Barrier)
# ----------------------------------------------------------------------------
S14 = "14_classical_investigation_boysen_jensen_mica_barrier"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In a subsequent test, Boysen-Jensen inserted an impermeable **mica sheet** halfway across the coleoptile on the **shaded side** under unilateral light. What occurred?",
          "The coleoptile **did NOT bend towards the light**, because the mica blocked downward diffusion of auxin on the shaded side",
          ["The coleoptile bent violently toward the light within two minutes",
           "The coleoptile grew three times taller than the control plant",
           "The coleoptile formed adventitious roots along the mica edge"],
          "Because auxin moves down the shaded side to drive differential elongation, an impermeable barrier on the shaded side prevents bending.",
          "An impermeable barrier on the shaded side blocks auxin flow, preventing bending."),
        T("When Boysen-Jensen inserted the impermeable mica sheet on the **illuminated (lit) side**, what was the observed growth response?",
          "The coleoptile **bent normally towards the light**, because auxin moves down the **shaded side**, which remained unblocked",
          ["The coleoptile ceased all vertical growth immediately",
           "The coleoptile bent away from the light source",
           "The coleoptile tip detached and fell off"],
          "The illuminated flank carries minimal auxin during unilateral lighting; blocking it does not hinder shaded-side elongation.",
          "Inserting mica on the lit side allows normal bending because auxin travels down the shaded side."),
        T("What critical concept regarding auxin transport in phototropism was confirmed by Boysen-Jensen's two mica experiments?",
          "The chemical signal promoting differential growth travels **specifically down the shaded side** of the coleoptile",
          ["Auxin travels exclusively down the illuminated side to shrink cells",
           "Auxin is transported symmetrically through the central xylem tracheids",
           "Auxin vaporizes into the atmosphere and condenses on outer leaves"],
          "Comparing shaded-side blockage (no bend) with lit-side blockage (normal bend) pinpointed the shaded side as the functional transport path.",
          "Auxin must diffuse down the shaded side to drive phototropic curvature."),
    ]
    return finish(seed, 14, S14, pick(seed, v), "experiment_analysis", ["boysen_jensen_mica_experiment", "shaded_side_transport_pathway"])


# ----------------------------------------------------------------------------
# 15. Classical Investigation: Went (Agar Curvature in Darkness)
# ----------------------------------------------------------------------------
S15 = "15_classical_investigation_went_agar_block_curvature_in_darkness"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In 1928, Frits Went placed excised coleoptile tips on agar blocks to collect the diffusing substance, then placed an **auxin-infused agar block off-center (eccentrically)** on a decapitated stump in **complete darkness**. What happened?",
          "The coleoptile **curved away from the side containing the agar block**, proving that auxin directly stimulates cell elongation",
          ["The coleoptile remained completely straight in the dark",
           "The coleoptile curved towards the side with the agar block",
           "The coleoptile died within five minutes due to absence of light"],
          "Auxin diffusing from the eccentric block stimulated elongation on that flank alone, causing bending in the total absence of light.",
          "The shoot curves away from the auxin block in darkness due to unilateral elongation."),
        T("How did Frits Went's experiment demonstrate that phototropic curvature does NOT directly require light at the moment of bending?",
          "The curvature occurred in **complete darkness**, demonstrating that an **asymmetrical distribution of auxin alone** is sufficient to cause bending",
          ["Went conducted the experiment inside a high-temperature incubator",
           "Went used ultraviolet laser beams to view the seedlings",
           "Went added green food coloring to the agar blocks"],
          "By achieving curvature in total darkness via asymmetric auxin application, Went separated the hormonal elongation mechanism from light perception.",
          "Asymmetric auxin distribution alone drives bending, even in total darkness."),
        T("What mathematical relationship did Frits Went discover between the number of coleoptile tips placed on the agar block and the resulting angle of curvature?",
          "The angle of curvature was **directly proportional to the concentration of auxin** absorbed in the agar block",
          ["The angle of curvature was inversely proportional to the block's square root",
           "The angle of curvature was completely random regardless of tip number",
           "The angle of curvature reached zero whenever tips exceeded three"],
          "Went developed the Avena curvature test: within limits, the degree of curvature is directly proportional to auxin concentration.",
          "The angle of bending is directly proportional to the auxin concentration."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "experiment_analysis", ["went_avena_curvature_test", "auxin_concentration_proportionality"])


# ----------------------------------------------------------------------------
# 16. Geotropism Definition: Roots vs Shoots
# ----------------------------------------------------------------------------
S16 = "16_geotropism_definition_positive_in_roots_negative_in_shoots"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = geotropism_radicle_plumule_svg(r)
    v = [
        T("What is the biological definition of **geotropism (gravitropism)**?",
          "The **directional growth response** of a plant organ with respect to the **downward pull of gravity**",
          ["The absorption of minerals from geological rock strata",
           "The movement of water through xylem vessels under root pressure",
           "The seasonal shedding of leaves during autumn months"],
          "Geotropism is directional growth in response to gravity, orienting roots downward and shoots upward.",
          "Geotropism is a directional growth response to gravity.", spec),
        T("How are the primary radicle (root) and primary plumule (shoot) of a germinating seedling classified regarding geotropism?",
          "The radicle is **positively geotropic** (curves downward); the plumule is **negatively geotropic** (curves upward)",
          ["The radicle is negatively geotropic; the plumule is positively geotropic",
           "Both radicle and plumule are positively geotropic",
           "Both radicle and plumule are non-responsive to gravitational forces"],
          "Roots grow in the direction of gravity (+ geotropism), while stems grow opposite to gravity (- geotropism).",
          "Radicles show positive geotropism; plumules show negative geotropism.", spec),
        T("Why is the opposite geotropic response between roots and shoots essential for seedling survival following germination?",
          "It ensures that **roots penetrate the soil** to anchor the plant and absorb water/minerals, while **shoots emerge into the air** to access light for photosynthesis",
          ["It prevents insects from eating the developing cotyledons",
           "It allows the germinating seedling to respire anaerobically underwater",
           "It guarantees that all seeds produce twin embryos"],
          "Coordinated positive root and negative shoot gravitropism ensures organs orient into their respective functional environments.",
          "Roots anchor and absorb water in soil; shoots reach sunlight for photosynthesis.", spec),
    ]
    return finish(seed, 16, S16, pick(seed, v), "concept_explanation", ["geotropism_definition", "positive_negative_geotropism"])


# ----------------------------------------------------------------------------
# 17. Gravity Perception: Statolith Amyloplasts in Root Cap
# ----------------------------------------------------------------------------
S17 = "17_gravity_perception_statolith_amyloplasts_in_root_cap"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In which specific anatomical structure of a growing plant root is the gravitational stimulus primarily perceived?",
          "The **root cap (calyptra)**, specifically within the central columella cells",
          ["The root hair maturation zone situated 10 mm behind the apex",
           "The Casparian strip of the endodermis",
           "The dead xylem vessels of the central stele"],
          "Specialized columella cells in the root cap contain sedimentation machinery that senses gravitational orientation.",
          "Gravity perception in roots occurs in the columella cells of the root cap."),
        T("Which dense, starch-filled cellular organelles act as **statoliths** by settling to the lower side of root cap columella cells under gravity?",
          "**Amyloplasts**", ["Chloroplasts", "Lysosomes", "Ribosomes"],
          "Amyloplasts are heavy, starch-rich leucoplasts that sediment under gravity to signal the physical bottom of the cell.",
          "Amyloplasts act as gravity-sensing statoliths in root cap cells."),
        T("How does the sedimentation of amyloplast statoliths translate into an asymmetrical auxin distribution in a horizontal root?",
          "Physical pressure on the lower endoplasmic reticulum activates **PIN efflux carrier proteins**, pumping auxin toward the lower side of the root",
          ["Sedimented amyloplasts digest all the cell's nuclear DNA",
           "Amyloplasts convert into gas bubbles that float to the upper side",
           "Amyloplasts block the uptake of soil nitrate ions completely"],
          "Statolith contact with the cytoskeleton/ER triggers re-localization of PIN auxin transporters to the lower plasma membrane.",
          "Sedimented amyloplasts reorient PIN proteins to pump auxin to the lower flank."),
    ]
    return finish(seed, 17, S17, pick(seed, v), "mechanism_analysis", ["statolith_amyloplast_hypothesis", "root_cap_columella_perception"])


# ----------------------------------------------------------------------------
# 18. Horizontal Radicle: Auxin Accumulation on Lower Side
# ----------------------------------------------------------------------------
S18 = "18_horizontal_radicle_auxin_accumulation_on_lower_side"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = geotropism_radicle_plumule_svg(r)
    v = [
        T("When a germinating seed is positioned **horizontally**, how does gravity affect the distribution of auxin in the growing **radicle**?",
          "Auxins accumulate at a **significantly higher concentration along the lower side** of the radicle",
          ["Auxins accumulate exclusively along the upper surface",
           "Auxins are completely degraded and disappear from the radicle",
           "Auxins distribute with perfect uniform symmetry on all sides"],
          "Gravity directs auxin efflux carriers to redistribute auxin toward the lower surface of the horizontal root.",
          "Auxin accumulates in higher concentrations along the lower side of a horizontal root.", spec),
        T("What is the primary transport mechanism moving auxin downward to the lower side of a horizontally placed root?",
          "**Lateral polar transport via membrane-bound PIN auxin transport proteins**",
          ["Passive boiling and condensation of xylem sap",
           "Active pumping by chloroplast thylakoid membranes",
           "Bulk fluid flow through stomatal aperture pores"],
          "Asymmetric localization of PIN2 and PIN3 efflux carriers directs auxin downward along the lower cortical cell layers.",
          "Polar transport by PIN proteins concentrates auxin on the lower flank.", spec),
        T("What is the relative auxin concentration between the upper and lower surfaces of a horizontal root placed in moist soil?",
          "The **lower surface has a high auxin concentration**, while the **upper surface has a low auxin concentration**",
          ["The upper surface has 100 times more auxin than the lower surface",
           "Both surfaces have zero auxin due to soil bacteria",
           "The auxin concentration is highest in the dead root cap cells"],
          "Downward gravitropic relocation generates a steep gradient with high auxin on the bottom and low auxin on top.",
          "Lower root side has high auxin; upper root side has low auxin.", spec),
    ]
    return finish(seed, 18, S18, pick(seed, v), "mechanism_analysis", ["horizontal_radicle_auxin_distribution", "pin_efflux_carrier_redistribution"])


# ----------------------------------------------------------------------------
# 19. Horizontal Radicle: Downward Curvature Mechanism
# ----------------------------------------------------------------------------
S19 = "19_horizontal_radicle_auxin_inhibition_of_lower_cells"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = geotropism_radicle_plumule_svg(r)
    v = [
        T("Why does the accumulation of auxin on the lower side of a horizontal **radicle** cause it to **bend downwards** into the soil?",
          "Root cells are highly sensitive: the high auxin concentration on the lower side **inhibits cell elongation**, while cells on the upper side **elongate faster**, curving the root downward",
          ["High auxin stimulates lower cells to elongate three times faster than upper cells",
           "High auxin causes lower cells to divide by meiosis and shrink",
           "High auxin dissolves the lower half of the root so it falls by gravity"],
          "Because high auxin inhibits root elongation, upper cells outgrow lower cells, bending the radicle down (positive geotropism).",
          "High auxin inhibits lower root cells; faster upper cell elongation curves the root downward.", spec),
        T("In a horizontal root, which side exhibits the **fastest rate of cellular elongation**?",
          "The **upper side** (where the lower auxin concentration is optimal for root cell elongation)",
          ["The lower side (where the excessive auxin concentration is inhibitory)",
           "Both upper and lower sides elongate at identical rates",
           "Neither side elongates; the root moves by muscular contractions"],
          "Low auxin on the upper side permits optimal elongation, while high auxin below suppresses elongation.",
          "The upper side elongates faster because lower auxin is optimal for root cells.", spec),
        T("What would occur if a horizontal root was treated with an auxin-inhibition chemical that prevented auxin accumulation on the lower side?",
          "The root would **continue growing straight horizontally**, failing to bend downwards",
          ["The root would immediately curve upwards into the dry air",
           "The root would split into twelve separate rootlets",
           "The root would undergo spontaneous self-combustion"],
          "Abolishing the differential auxin gradient eliminates the unequal growth rate required for downward curvature.",
          "Without a differential auxin gradient, the root continues growing straight horizontally.", spec),
    ]
    return finish(seed, 19, S19, pick(seed, v), "mechanism_analysis", ["root_auxin_inhibition_mechanism", "positive_geotropism_curvature"])


# ----------------------------------------------------------------------------
# 20. Horizontal Plumule: Upward Curvature Mechanism
# ----------------------------------------------------------------------------
S20 = "20_horizontal_plumule_auxin_stimulation_of_lower_cells"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = geotropism_radicle_plumule_svg(r)
    v = [
        T("When a seedling shoot (plumule) is positioned horizontally, why does it **bend upwards** into the air (negative geotropism)?",
          "Auxin accumulates on the lower side, and because shoot cells require high auxin for elongation, cells on the lower side **elongate faster than cells on the upper side**",
          ["Auxin evaporates from the lower side, causing it to shrink",
           "Cells on the upper side are weighed down by atmospheric nitrogen",
           "Root hormones travel upward to kill the upper surface cells"],
          "In shoots, high auxin stimulates cell elongation; lower cells elongate faster than upper cells, bending the shoot upward.",
          "In shoots, high auxin stimulates lower cell elongation, curving the stem upward.", spec),
        T("How does the physiological response to high auxin on the lower side of a horizontal **shoot** differ fundamentally from that of a horizontal **root**?",
          "In the shoot, high auxin **stimulates** elongation (upward bend); in the root, high auxin **inhibits** elongation (downward bend)",
          ["In both organs, high auxin produces identical downward bending",
           "In both organs, high auxin produces identical upward bending",
           "Shoots respond to gravity without auxins, whereas roots use auxins"],
          "The differential sensitivity between tissue types explains why the identical stimulus (gravity) yields opposing curvatures.",
          "High auxin stimulates shoot elongation but inhibits root elongation.", spec),
        T("What is the biological advantage of negative geotropism in emerging plant seedlings?",
          "It ensures the photosynthetic leaves emerge above the dark soil into the atmosphere **regardless of how the seed is oriented when planted**",
          ["It ensures all flower petals face directly toward magnetic north",
           "It prevents the seedling from transpiring any water vapor",
           "It causes the plant to flower before producing any roots"],
          "Negative geotropism guarantees shoot emergence upward into sunlight even if seeds are buried upside down or sideways.",
          "Negative geotropism guarantees upward shoot emergence into sunlight regardless of planting angle.", spec),
    ]
    return finish(seed, 20, S20, pick(seed, v), "mechanism_analysis", ["negative_geotropism_shoot_stimulation", "shoot_vs_root_gravitropic_response"])


# ----------------------------------------------------------------------------
# 21. Clinostat: Rotating Setup Cancels Unidirectional Gravity
# ----------------------------------------------------------------------------
S21 = "21_clinostat_investigation_rotating_clinostat_cancels_gravity"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = clinostat_experiment_svg(r)
    v = [
        T("In a plant physiology laboratory, a germinating seedling is pinned horizontally to a **slowly rotating clinostat**. What growth pattern is observed in the radicle and plumule?",
          "Both radicle and plumule **continue growing straight horizontally without curving**",
          ["The radicle curls into a corkscrew spiral while the shoot dies",
           "The radicle bends downwards and the plumule bends upwards normally",
           "Both organs stop all cellular respiration and turn brown"],
          "Continuous rotation exposes all sides equally to the gravitational vector over time, preventing any unilateral auxin buildup.",
          "Rotation exposes all sides equally to gravity, resulting in straight horizontal growth.", spec),
        T("Why does continuous slow rotation on a clinostat prevent geotropic curvature in seedling roots and shoots?",
          "Gravity pulls equally on all sides sequentially, so **auxins remain uniformly distributed** around the circumference of the stem and root",
          ["Rotation generates a centrifugal force that destroys all plant enzymes",
           "The motor generates electric shocks that paralyze statoliths",
           "Rotation forces all water out of the plant via centrifugal drainage"],
          "By rotating the organ continuously, amyloplast statoliths never remain on any one wall long enough to trigger asymmetric auxin transport.",
          "Sequential exposure prevents asymmetric auxin accumulation, keeping distribution uniform.", spec),
        T("What does the straight horizontal growth of seedlings on a rotating clinostat prove regarding plant tropisms?",
          "Directional geotropic bending requires a **sustained, unilateral (unidirectional) gravitational stimulus**",
          ["Plants can grow without requiring any carbon dioxide or water",
           "Roots only grow downward if they are illuminated by red light",
           "Clinostats generate synthetic plant growth hormones"],
          "Neutralizing the unidirectional gravity vector abolishes curvature, confirming gravity as the directional cue.",
          "Curvature requires a sustained unidirectional gravitational stimulus.", spec),
    ]
    return finish(seed, 21, S21, pick(seed, v), "experiment_analysis", ["rotating_clinostat_gravity_cancellation", "uniform_auxin_distribution"])


# ----------------------------------------------------------------------------
# 22. Clinostat: Stationary Control Setup
# ----------------------------------------------------------------------------
S22 = "22_clinostat_investigation_stationary_control_curvature"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = clinostat_experiment_svg(r)
    v = [
        T("In the clinostat investigation, why is a second identical seedling pinned horizontally to a **stationary (non-rotating) clinostat**?",
          "To serve as an **experimental control**, confirming that gravity causes downward root and upward shoot bending when orientation is fixed",
          ["To keep the laboratory workbench balanced mechanically",
           "To test if the clinostat motor emits magnetic interference",
           "To generate extra seeds for the next term's practical exam"],
          "The stationary setup confirms that under the identical environmental conditions (humidity, darkness, mounting), fixed gravity causes curvature.",
          "The stationary clinostat acts as a control to demonstrate normal geotropic bending.", spec),
        T("What is the observed result in the **stationary clinostat control** after 48 hours in moist darkness?",
          "The radicle **curves downwards (+ geotropism)** and the plumule **curves upwards (- geotropism)**",
          ["Both organs continue growing straight horizontally",
           "The radicle curves upwards and the plumule curves downwards",
           "Both organs sever themselves at the attachment pin"],
          "A fixed horizontal posture enables continuous downward auxin accumulation, driving characteristic geotropic curvatures.",
          "Radicle curves downward and plumule curves upward in the stationary control.", spec),
        T("Why must the clinostat investigation be carried out in a **light-tight dark cupboard or dark room**?",
          "To **eliminate light as a confounding variable**, ensuring any observed curvature is caused exclusively by gravity (geotropism) and not light (phototropism)",
          ["Because plant hormones only function in absolute darkness",
           "To prevent photosynthetic oxygen bubbles from exploding",
           "Because statolith amyloplasts are destroyed by visible room light"],
          "Conducting the test in darkness ensures that phototropism does not interact with or mask gravitropic responses.",
          "Darkness eliminates phototropism as a confounding variable.", spec),
    ]
    return finish(seed, 22, S22, pick(seed, v), "experiment_analysis", ["stationary_clinostat_control", "darkness_confounding_variable"])


# ----------------------------------------------------------------------------
# 23. Root Tip Decapping & Loss of Gravitropism
# ----------------------------------------------------------------------------
S23 = "23_root_tip_excision_loss_of_geotropic_response"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("If the outermost 1 mm of a root tip containing the **root cap** is surgically excised from a horizontal root, what happens to its gravitropic curvature?",
          "The root continues to elongate but **loses its ability to bend downwards**, growing straight horizontally",
          ["The root immediately curves upwards into the air",
           "The root ceases all cellular respiration and dies instantly",
           "The root develops photosynthetic green leaves"],
          "Removing the root cap eliminates statolith-containing columella cells, abolishing gravity perception without halting elongation.",
          "Removing the root cap abolishes downward curvature, confirming it perceives gravity."),
        T("If a surgically excised root cap is carefully glued back onto the horizontal root tip, what happens?",
          "The root **regains its ability to respond to gravity** and bends downwards into the soil",
          ["The root dissolves into a liquid callus",
           "The root begins photosynthesizing starch",
           "The root grows in a spiral loop"],
          "Reattaching the cap restores the sensory apparatus, re-establishing downward auxin redirection and curvature.",
          "Reattaching the root cap restores gravitropic sensing and downward curvature."),
        T("What scientific conclusion is established by root cap excision and re-attachment experiments?",
          "The **root cap is the exclusive site of gravity perception**, while the elongation zone behind it is the site of response",
          ["Roots perceive gravity through the phloem sieve tubes of the stem",
           "Gravity perception occurs in the seed cotyledons only",
           "Root caps act exclusively as friction shields without sensory roles"],
          "Decapping demonstrates that the root cap is the essential gravitropic sensor transmitting chemical instructions to the elongation zone.",
          "The root cap is the primary sensor of gravitational orientation in roots."),
    ]
    return finish(seed, 23, S23, pick(seed, v), "experiment_analysis", ["root_cap_excision_decapitation", "calyptra_graviperception_proof"])


# ----------------------------------------------------------------------------
# 24. Experimental Design: Variables, Validity & Reliability
# ----------------------------------------------------------------------------
S24 = "24_validity_and_reliability_in_tropism_investigations"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In a phototropism investigation testing whether coleoptile tips perceive unilateral light, what is the **independent variable**?",
          "The **presence, absence, or type of covering (e.g. opaque vs transparent cap) on the coleoptile tip**",
          ["The angle of curvature measured in degrees",
           "The room temperature inside the laboratory",
           "The species of plant used in the Petri dish"],
          "The independent variable is the factor deliberately manipulated by the experimenter (tip treatment / cap type).",
          "The independent variable is the manipulated treatment of the tip."),
        T("In the same phototropism investigation, what constitutes the **dependent variable**?",
          "The **growth response / degree (angle) of bending of the coleoptile** towards the light source",
          ["The wattage of the light bulb used",
           "The brand of aluminium foil selected for caps",
           "The duration of the school term"],
          "The dependent variable is the measured biological response that changes as a consequence of the independent variable.",
          "The dependent variable is the measured growth curvature / angle of bending."),
        T("State TWO essential precautions an investigator must implement to ensure the **validity** of a clinostat gravitropism investigation:",
          "**Keep moisture, temperature, and seedling species identical in both setups**, and conduct the entire experiment in **total darkness**",
          ["Rotate both clinostats at 5 000 rpm and expose them to direct sunlight",
           "Use boiled dead seeds in the stationary setup and live seeds in the rotating setup",
           "Measure root length using different non-standardized rulers"],
          "Validity requires controlling all potential extraneous variables so that the independent variable alone accounts for differences.",
          "Control all environmental factors (temperature, moisture, darkness) across setups."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "scientific_investigation", ["independent_dependent_variables", "experimental_validity_criteria"])


# ----------------------------------------------------------------------------
# 25. Evolutionary Significance of Plant Tropisms
# ----------------------------------------------------------------------------
S25 = "25_evolutionary_significance_of_phototropism_and_geotropism"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("From an evolutionary perspective, what is the major survival advantage of **positive phototropism in stems and leaves**?",
          "It **maximizes light absorption by chlorophyll pigments**, optimizing the rate of photosynthesis to produce carbohydrates for growth and reproduction",
          ["It prevents nocturnal insects from landing on flowers",
           "It keeps the plant stem completely dehydrated",
           "It eliminates the need for roots to absorb water"],
          "Orienting leaves perpendicularly to light maximizes photon capture, boosting photosynthetic productivity and fitness.",
          "Positive phototropism optimizes light capture for photosynthetic energy production."),
        T("What is the primary evolutionary survival value of **positive geotropism in primary plant roots**?",
          "It directs roots **deep into soil horizons**, securing mechanical anchorage against wind and accessing subterranean water and dissolved mineral reserves",
          ["It exposes root tips to solar ultraviolet radiation for sterilization",
           "It allows root cells to perform photosynthesis underground",
           "It forces roots to grow away from all soil moisture"],
          "Downward root growth ensures firm physical anchorage and steady water/nutrient uptake, especially during dry seasons.",
          "Positive geotropism provides structural anchorage and deep soil water/mineral access."),
        T("How does the combination of apical dominance, phototropism, and geotropism optimize whole-plant architectural fitness?",
          "It balances **upward canopy competition for sunlight** with **firm downward root establishment**, adjusting growth dynamically to environmental cues",
          ["It causes all leaves to fall off as soon as the plant germinates",
           "It converts all stem parenchyma into reproductive stamens",
           "It eliminates all genetic variation within the population"],
          "These coordinated hormonal growth responses dynamically shape plant architecture to maximize resource capture in changing environments.",
          "Tropisms and apical dominance dynamically optimize plant architecture for resource capture."),
    ]
    return finish(seed, 25, S25, pick(seed, v), "evolutionary_adaptation", ["adaptive_significance_tropisms", "plant_architectural_fitness"])


# ----------------------------------------------------------------------------
# BUILDERS DICTIONARY & SUBSKILLS REGISTRATION (01 - 25)
# ----------------------------------------------------------------------------
BUILDERS_01_25 = {
    S01: builder_01,
    S02: builder_02,
    S03: builder_03,
    S04: builder_04,
    S05: builder_05,
    S06: builder_06,
    S07: builder_07,
    S08: builder_08,
    S09: builder_09,
    S10: builder_10,
    S11: builder_11,
    S12: builder_12,
    S13: builder_13,
    S14: builder_14,
    S15: builder_15,
    S16: builder_16,
    S17: builder_17,
    S18: builder_18,
    S19: builder_19,
    S20: builder_20,
    S21: builder_21,
    S22: builder_22,
    S23: builder_23,
    S24: builder_24,
    S25: builder_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())
