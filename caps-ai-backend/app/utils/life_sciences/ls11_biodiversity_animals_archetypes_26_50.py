"""Grade 11 Life Sciences Term 1: Biodiversity of animals (Archetypes 26-50)

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/03. Biodiversity of animals.md
Diagram Policy: VECTOR_2D_OR_GRAPH (seed-varied static 2D inline SVG in `diagram_spec`).

  26 Porifera: sessile filter-feeding, spicules & ostia      [sponge SVG]
  27 Cnidaria: dimorphic life cycle (polyp vs medusa)        [cnidaria SVG]
  28 Cnidaria: cnidocytes, nematocysts & prey capture        [cnidaria SVG]
  29 Platyhelminthes: free-living Planaria anatomy           [planaria SVG]
  30 Platyhelminthes: parasitic tapeworm adaptations        [tapeworm SVG]
  31 Annelida: metameric segmentation & movement             [earthworm SVG]
  32 Annelida: closed circulatory system                     [earthworm SVG]
  33 Arthropoda: chitinous exoskeleton & terrestrial success [arthropod SVG]
  34 Arthropoda: ecdysis (moulting) & growth constraints     [bar graph]
  35 Arthropoda: jointed appendages & tagmata                [arthropod SVG]
  36 Arthropoda: haemocoel & open circulation                [arthropod SVG]
  37 Chordata: 4 hallmarks (notochord, nerve cord, slits)   [chordate SVG]
  38 Vertebrates: notochord replaced by vertebral column     [concept]
  39 Open vs closed circulatory systems comparison           [concept]
  40 Surface area to volume ratio: calculation & scaling     [cube SVG]
  41 Surface area to volume: diffusion in flatworms          [concept]
  42 Thermoregulation: ectothermy vs endothermy in Chordata  [concept]
  43 Invertebrate pollination: crop yield & food security    [concept]
  44 Invertebrate pollinator decline & consequences          [bar graph]
  45 Invertebrate decomposition: detritus to humus           [concept]
  46 Earthworm soil aeration, tunnels & drainage             [burrow SVG]
  47 Invertebrates: parasites, disease vectors & biocontrol  [concept]
  48 Phyla diagnostic comparison matrix                      [matrix]
  49 Phylogenetic tree interpretation & common ancestors     [cladogram SVG]
  50 Diagnostic autopsy: body plan misconception repair       [concept]
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls11_biodiversity_animals_common import (
    T, animal_cladogram_svg, arthropod_anatomy_svg, bar_svg, chordate_hallmarks_svg, cnidaria_anatomy_svg,
    cube_models_svg, earthworm_anatomy_svg, earthworm_burrow_svg, finish, label_item, num_wrong, pick,
    pick_letters, planaria_anatomy_svg, sponge_anatomy_svg, tapeworm_anatomy_svg, thermoregulation_curves_svg,
)

S26 = "phylum_porifera_sessile_filter_feeding_choanocytes_and_spicules"
S27 = "phylum_cnidaria_polyp_and_medusa_dimorphic_lifecycle"
S28 = "phylum_cnidaria_cnidocytes_nematocysts_prey_capture_and_defence"
S29 = "phylum_platyhelminthes_free_living_planaria_anatomy"
S30 = "phylum_platyhelminthes_parasitic_tapeworm_adaptations_scolex_proglottids"
S31 = "phylum_annelida_metameric_segmentation_and_hydrostatic_movement"
S32 = "phylum_annelida_closed_circulatory_system_dorsal_ventral_vessels_hearts"
S33 = "phylum_arthropoda_chitinous_waterproof_exoskeleton_and_terrestrial_success"
S34 = "phylum_arthropoda_ecdysis_moulting_and_growth_constraints"
S35 = "phylum_arthropoda_jointed_appendages_and_tagmata_specialisation"
S36 = "phylum_arthropoda_haemocoel_and_open_circulatory_system"
S37 = "phylum_chordata_four_hallmarks_notochord_nerve_cord_pharyngeal_slits_tail"
S38 = "vertebrate_axial_support_notochord_replaced_by_vertebral_column"
S39 = "open_versus_closed_circulatory_systems_comparative_table"
S40 = "surface_area_to_volume_ratio_calculation_and_scaling_effects"
S41 = "surface_area_to_volume_flatworms_and_annelids_diffusion_gas_exchange"
S42 = "thermoregulation_ectotherms_versus_endotherms_in_chordata"
S43 = "invertebrate_pollination_ecological_keystone_and_crop_food_security"
S44 = "invertebrate_pollinator_decline_and_threats_to_agricultural_yields"
S45 = "invertebrate_decomposition_detritus_to_humus_and_nutrient_recycling"
S46 = "earthworm_soil_aeration_burrowing_tunnels_drainage_and_root_penetration"
S47 = "invertebrate_parasites_and_vectors_agricultural_and_human_diseases"
S48 = "animal_phyla_diagnostic_comparison_matrix"
S49 = "phylogenetic_tree_interpretation_divergence_nodes_and_sister_taxa"
S50 = "diagnostic_misconception_autopsy_body_plans_and_phylum_identifications"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("osculum", "Osculum", "is the main upper exhalant opening where filtered water exits"),
        ("ostia", "Ostia (incurrent pores)", "are the microscopic lateral pores where water enters the sponge"),
        ("spongocoel", "Spongocoel", "is the central internal water cavity"),
        ("spicules", "Spicules", "are sharp microscopic mineral structures that support and protect the sponge body"),
    ]
    it = label_item(seed, r, parts, sponge_anatomy_svg, None, "Sponge anatomy diagram", ["Mouth", "Tentacle"], "structure")
    return finish(seed, 26, S26, it, "diagram_labelling", ["sponge_osculum_mouth_confusion", "spicule_function_error"])


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    idx = seed % 2
    kind = "polyp" if idx == 0 else "medusa"
    parts = (
        [
            ("tentacle", "Tentacles", "bear stinging cnidocytes to capture prey"),
            ("mouth", "Mouth / anus opening", "is the single aperture to the coelenteron"),
            ("body", "Column body wall", "is composed of ectoderm and endoderm separated by mesoglea"),
            ("base", "Basal disc (foot)", "anchors the sessile polyp to the substrate"),
        ]
        if kind == "polyp"
        else [
            ("bell", "Umbrella bell", "contracts rhythmically to propel the free-swimming medusa"),
            ("mouth", "Mouth / manubrium", "faces downward on the sub-umbrella surface"),
            ("tentacle", "Marginal tentacles", "trail in the water to catch food organisms"),
        ]
    )
    it = label_item(seed, r, parts, cnidaria_anatomy_svg, {"kind": kind}, f"Cnidarian {kind} sketch with pointers", ["Spicule", "Radicle"], "part")
    return finish(seed, 27, S27, it, "diagram_labelling", ["polyp_medusa_distinction_error", "sessile_vs_motile_cnidaria_confusion"])


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the function of the specialized stinging cells (**cnidocytes**) found on the tentacles of Cnidaria?",
          "To inject venom and entangle prey for food capture and provide defensive deterrence against predators",
          ["To filter plankton from water currents", "To carry out photosynthesis in deep water", "To produce haploid gametes by meiosis"],
          "Cnidocytes contain barbed stinging capsules (nematocysts) for prey capture and defense.",
          "Prey capture and protection."),
        T("Inside a cnidocyte is an explosive organelle containing a coiled, barbed venomous thread. What is this organelle called?",
          "A nematocyst", ["A spicule", "A proglottid", "A choanocyte"],
          "Nematocysts are the firing stinging capsules of cnidocytes.",
          "Stinging capsule."),
        T("Which environmental stimulus can trigger the rapid discharge of a cnidarian nematocyst?",
          "Physical contact with a passing prey organism or chemical cues in the water",
          ["Sunlight intensity only at noon", "Seasonal temperature drop in winter", "Soil pH variation"],
          "Mechanical touch of the cnidocil trigger discharges the stinging filament.",
          "Touch or chemical cue."),
    ]
    return finish(seed, 28, S28, pick(seed, v), "concept_explanation", ["nematocyst_organelle_error", "cnidaria_stinging_function_confusion"])


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("eyespots", "Eyespots (ocelli)", "detect the presence and intensity of light"),
        ("auricle", "Sensory auricles", "are lateral head projections sensitive to chemical touch cues"),
        ("pharynx", "Protrusible pharynx", "is a muscular feeding tube extended through the mid-ventral mouth"),
        ("gut", "Branched gastrovascular cavity", "distributes digested food directly throughout the body"),
    ]
    it = label_item(seed, r, parts, planaria_anatomy_svg, None, "Planaria flatworm anatomy diagram", ["Anus", "Clitellum"], "structure")
    return finish(seed, 29, S29, it, "diagram_labelling", ["planaria_pharynx_position_error", "eyespots_image_forming_error"])


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("hooks", "Rostellar hooks", "anchor the tapeworm firmly to the host intestinal mucosa"),
        ("suckers", "Muscular suckers", "adhere to the gut lining to resist peristaltic expulsion"),
        ("scolex", "Scolex (head knob)", "is the anterior attachment organ lacking a mouth"),
        ("proglottid", "Proglottids", "are repeating reproductive packets containing male and female organs"),
    ]
    it = label_item(seed, r, parts, tapeworm_anatomy_svg, None, "Tapeworm anatomy diagram with pointers", ["Mouth", "Eyespot"], "structure")
    return finish(seed, 30, S30, it, "diagram_labelling", ["tapeworm_has_mouth_error", "scolex_vs_proglottid_swap"])


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("mouth", "Mouth", "is the anterior opening where soil and organic detritus are ingested"),
        ("anus", "Anus", "is the posterior opening where soil casts are deposited"),
        ("clitellum", "Clitellum", "is the thickened glandular saddle that secretes a cocoon for eggs"),
        ("segment", "Metamere (body segment)", "is one of the repeating coelomic compartments separated by septa"),
        ("setae", "Setae (chaetae)", "are tiny chitinous bristles on the body wall providing traction during burrowing"),
    ]
    it = label_item(seed, r, parts, earthworm_anatomy_svg, None, "Earthworm external anatomy diagram", ["Scolex", "Antenna"], "part")
    return finish(seed, 31, S31, it, "diagram_labelling", ["clitellum_function_error", "setae_traction_misconception"])


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Earthworms (Phylum Annelida) possess a **closed circulatory system**. What does this mean?",
          "Blood is entirely confined within a continuous network of blood vessels throughout its circuit",
          ["Blood drains into large open tissue spaces called haemocoels", "The worm has no blood vessels and uses ocean water", "Blood mixes directly with digestive food in the coelom"],
          "In a closed circulatory system, blood remains inside vascular walls without leaking into large open sinuses.",
          "Blood stays inside vessels."),
        T("In an earthworm, what structures serve as 'pseudo-hearts' to propel blood through the closed vessels?",
          "Five pairs of muscular aortic arches encircling the oesophagus",
          ["A single four-chambered dorsal heart", "The clitellum gland", "A series of open body sinuses"],
          "Muscular aortic arches pump blood from the dorsal vessel to the ventral vessel.",
          "Five pairs of aortic arches."),
        T("What is the primary advantage of a closed circulatory system over an open system?",
          "Blood can be pumped at higher pressure and directed efficiently to metabolically active tissues",
          ["It eliminates the need for red blood pigment", "It allows blood to evaporate through the cuticle", "It replaces the digestive tract"],
          "Closed circulation maintains directional high hydrostatic pressure.",
          "Higher pressure and targeted flow."),
    ]
    return finish(seed, 32, S32, pick(seed, v), "concept_explanation", ["closed_vs_open_circulation_confusion", "earthworm_heart_misconception"])


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("The exoskeleton of Phylum Arthropoda is composed primarily of **chitin** impregnated with proteins. What is its main advantage on dry land?",
          "It forms an impermeable, waterproof barrier that prevents desiccation (excessive water loss through evaporation)",
          ["It allows oxygen to diffuse freely across the entire body without lungs", "It continuously expands as the animal grows without shedding", "It produces digestive juices directly into soil"],
          "A waxy, chitinous cuticle was key to the terrestrial success of arthropods.",
          "Waterproofing against drying out."),
        T("A consequence of having a rigid, waterproof chitinous exoskeleton is that",
          "gases cannot diffuse across the body surface, necessitating specialized internal respiratory organs (tracheae, book lungs, or gills)",
          ["the organism can never move its legs", "the organism cannot produce eggs", "the organism has no muscles"],
          "Impermeable armor requires specialized invaginated gas exchange surfaces.",
          "Need for specialized breathing organs."),
        T("Besides waterproofing, what is another crucial mechanical function of the arthropod exoskeleton?",
          "It provides rigid points of attachment for internal striated muscle groups and mechanical protection against predators",
          ["It stores metabolic urea wastes for months", "It secretes plant cellulose", "It replaces the central nervous system completely"],
          "The hard shell serves as an armor and an internal lever system for locomotion.",
          "Muscle attachment and protection."),
    ]
    return finish(seed, 33, S33, pick(seed, v), "concept_explanation", ["exoskeleton_gas_diffusion_error", "chitin_composition_confusion"])


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    instars = ["Instar 1", "Instar 2", "Instar 3", "Instar 4"]
    lengths = [r.randint(4, 7), r.randint(10, 14), r.randint(18, 23), r.randint(30, 36)]
    svg = bar_svg(instars, lengths, r, 40, "Body length (mm)", "Growth Stage (post-moult)")
    fmt = lambda x: f"{int(x)} mm"
    v = [
        T("Because a rigid chitinous exoskeleton cannot expand, how must an arthropod achieve growth?",
          "It must periodically shed its old exoskeleton and synthesize a larger one in a process called **ecdysis (moulting)**",
          ["It stretches the chitin continuously using body heat", "It divides by binary fission without changing length", "It absorbs minerals from sand to inflate the shell"],
          "Arthropods undergo discontinuous step-wise growth through periodic ecdysis.",
          "Moulting (ecdysis).", svg),
        T("Why is an arthropod particularly vulnerable immediately following ecdysis?",
          "The new exoskeleton is soft and pliable, leaving the animal defenseless against predators and unable to support vigorous locomotion",
          ["Its nervous system is shed with the cuticle", "It cannot consume food for several months", "It loses its coelom completely"],
          "Until the new cuticle hardens (tanning/sclerotisation), the animal is soft and vulnerable.",
          "Soft cuticle stage is vulnerable.", svg),
        T(f"An arthropod was measured across successive developmental moults. What is the increase in body length between Instar 1 ({lengths[0]} mm) and Instar 4 ({lengths[3]} mm)?",
          fmt(lengths[3] - lengths[0]),
          num_wrong(lengths[3] - lengths[0], [lengths[3], lengths[0], lengths[3] + lengths[0], lengths[3] - lengths[1]], fmt),
          f"{lengths[3]} mm - {lengths[0]} mm = {lengths[3] - lengths[0]} mm.",
          "Subtract the initial length from the final length.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Arthropod growth bar graph"
    return finish(seed, 34, S34, it, "graph_data_analysis", ["ecdysis_continuous_growth_error", "moulting_vulnerability_misunderstood"])


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("head", "Head (sensory tagma)", "bears antennae, compound eyes, and specialized mouthparts"),
        ("thorax", "Thorax (locomotor tagma)", "bears three pairs of jointed walking legs and wings"),
        ("abdomen", "Abdomen (visceral tagma)", "houses digestive, excretory, and reproductive organs"),
        ("jointed_leg", "Jointed appendages", "feature flexible articulated segments for walking, jumping, and climbing"),
    ]
    it = label_item(seed, r, parts, arthropod_anatomy_svg, None, "Arthropod insect anatomy diagram", ["Notochord", "Spicule"], "body region")
    return finish(seed, 35, S35, it, "diagram_labelling", ["arthropod_tagmata_swap", "jointed_appendage_identification_error"])


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In Phylum Arthropoda, the coelom is reduced during development and replaced by an open blood cavity termed the",
          "haemocoel", ["pseudocoel", "spongocoel", "coelenteron"],
          "The open blood spaces of arthropods form a haemocoel bathed in haemolymph.",
          "Blood cavity of arthropods."),
        T("How does an **open circulatory system** operate in an insect?",
          "A dorsal tubular heart pumps circulatory fluid (haemolymph) into the haemocoel to bathe internal organs directly before draining back into the heart",
          ["Blood is always pumped inside closed capillaries to every cell", "Blood never moves and remains stationary in the legs", "Digestive food is pumped out of the anus into water"],
          "Haemolymph flows out of vessel ends into large sinus spaces bathing tissues.",
          "Fluid bathes tissues directly in sinuses."),
        T("What is the primary circulating fluid in an open circulatory system?",
          "Haemolymph", ["Red blood with hemoglobin only", "Coelomic water without cells", "Pure mineral sap"],
          "Insects and crabs have haemolymph filling their open sinuses.",
          "Contrast blood in closed vessels with the open-sinus fluid that combines blood and interstitial fluid."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["haemocoel_vs_coelom_error", "open_circulation_definition_confusion"])


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("nerve_cord", "Hollow dorsal tubular nerve cord", "develops into the central spinal cord and anterior brain"),
        ("notochord", "Notochord", "is a flexible, longitudinal cartilaginous rod providing primary axial skeletal support"),
        ("pharyngeal_slits", "Pharyngeal gill slits", "are openings in the pharynx used in filter-feeding and gas exchange"),
        ("post_anal_tail", "Post-anal tail", "is a muscular tail extending posterior to the anus for propulsion"),
    ]
    it = label_item(seed, r, parts, chordate_hallmarks_svg, None, "Chordate body plan hallmarks diagram", ["Ventral nerve cord", "Chitin shell"], "hallmark")
    return finish(seed, 37, S37, it, "diagram_labelling", ["notochord_nerve_cord_swap", "pharyngeal_slit_identification_error"])


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In adult vertebrates, what structure typically replaces the embryonic **notochord**?",
          "The vertebral column (backbone made of cartilage or bone)",
          ["The hollow dorsal nerve cord", "The muscular post-anal tail", "The chitinous exoskeleton"],
          "The embryonic notochord is replaced by the vertebral column in vertebrates.",
          "Replaced by the backbone."),
        T("What is the evolutionary function of the notochord in primitive chordates like the lancelet?",
          "It provides a stiff yet flexible axial rod that prevents telescoping during swimming contractions",
          ["It secretes digestive acids into the stomach", "It carries oxygen gas to the limbs", "It acts as a reproductive organ"],
          "The notochord acts as an axial hydrostatic skeleton against which muscles flex.",
          "Axial skeletal support."),
        T("Which animal is an invertebrate chordate that retains its notochord throughout its entire life?",
          "The lancelet (Amphioxus / Branchiostoma)",
          ["A domestic sheep", "A freshwater trout", "A honeybee"],
          "Lancelets possess all 4 chordate hallmarks as adults without forming vertebrae.",
          "Lancelet has a notochord for life."),
    ]
    return finish(seed, 38, S38, pick(seed, v), "concept_explanation", ["notochord_fate_in_vertebrates_error", "lancelet_classification_mixup"])


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which table row correctly contrasts an open circulatory system with a closed circulatory system?",
          "Open: Fluid leaves vessels into haemocoel sinuses; Closed: Blood remains continuously inside vessels",
          ["Open: Blood is confined strictly to veins; Closed: Blood splashes onto the skin",
           "Open: Operates at very high hydrostatic pressure; Closed: Operates with zero pressure",
           "Open: Found in mammals; Closed: Found in insects"],
          "Open systems bathe tissues in haemocoels; closed systems pump blood through continuous vascular circuits.",
          "Vessels continuous vs open sinuses."),
        T("Which pair of organisms correctly pairs an open with a closed circulatory system?",
          "Locust (open) and earthworm (closed)",
          ["Earthworm (open) and human (closed)", "Grasshopper (closed) and fish (open)", "Jellyfish (closed) and sponge (open)"],
          "Arthropods (locusts) have open systems; annelids (earthworms) and vertebrates have closed systems.",
          "Insects are open, annelids are closed."),
        T("Why can insects maintain high metabolic activity despite having an open circulatory system?",
          "Because their tracheal respiratory system delivers oxygen directly to every cell, bypassing blood transport",
          ["Because their blood moves faster than human blood", "Because they do not consume any oxygen", "Because they have five closed hearts"],
          "Insects decouple oxygen transport from circulation via tracheae and spiracles.",
          "Tracheal tubes carry oxygen directly."),
    ]
    return finish(seed, 39, S39, pick(seed, v), "concept_explanation", ["open_closed_circulation_example_swap", "insect_oxygen_transport_misconception"])


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    s1, s2 = r.choice([(1, 2), (1, 3), (2, 4), (1, 4)])
    sa1 = 6 * (s1 ** 2)
    v1 = s1 ** 3
    ratio1 = round(sa1 / v1, 2)
    sa2 = 6 * (s2 ** 2)
    v2 = s2 ** 3
    ratio2 = round(sa2 / v2, 2)
    svg = cube_models_svg(s1, s2, r)
    v = [
        T(f"Model A has side length {s1} cm and Model B has side length {s2} cm. What is the Surface Area to Volume (SA:V) ratio of Model A?",
          f"{ratio1:g} : 1",
          num_wrong(ratio1, [ratio2, round(v1 / sa1, 2), ratio1 * 2, max(ratio1 - 1, 0.5)], lambda x: f"{x:g} : 1"),
          f"SA = 6 × ({s1}²) = {sa1} cm²; Vol = {s1}³ = {v1} cm³; SA:V = {sa1}/{v1} = {ratio1}:1.",
          "Surface area = 6s², Volume = s³.", svg),
        T(f"What is the Surface Area to Volume (SA:V) ratio of larger Model B (side = {s2} cm)?",
          f"{ratio2:g} : 1",
          num_wrong(ratio2, [ratio1, round(v2 / sa2, 2), ratio2 * 2, ratio2 + 1.5], lambda x: f"{x:g} : 1"),
          f"SA = 6 × ({s2}²) = {sa2} cm²; Vol = {s2}³ = {v2} cm³; SA:V = {sa2}/{v2} = {ratio2}:1.",
          "Divide surface area by volume.", svg),
        T("As an organism increases in size, what happens to its surface area to volume ratio?",
          "The surface area to volume ratio decreases",
          ["The surface area to volume ratio increases dramatically", "The surface area to volume ratio remains completely unchanged", "The volume becomes smaller than the surface area"],
          "Volume grows as the cube (r³), while surface area grows as the square (r²), so ratio decreases.",
          "Larger animals have smaller SA:V ratios.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Surface area to volume cube models diagram"
    return finish(seed, 40, S40, it, "numeric_and_concept", ["sa_v_ratio_calculation_error", "scaling_effect_direction_inverted"])


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why can flatworms (Phylum Platyhelminthes) survive without specialized respiratory organs like gills or lungs?",
          "Their dorsoventrally flattened body creates a very high surface area to volume ratio, allowing oxygen to diffuse directly to all cells",
          ["They carry out photosynthesis using chloroplasts", "They store oxygen in their true coelom", "They do not require oxygen for cellular respiration"],
          "Flat body shape keeps every cell within short diffusion distance of the ambient water.",
          "Flattened shape gives high SA:V for diffusion."),
        T("An earthworm is round in cross-section but long and thin. How does it exchange respiratory gases?",
          "Gases dissolve in mucus on its moist skin and diffuse across the body wall into superficial capillaries",
          ["Through large spiracles on its clitellum", "Using internal lungs located in its crop", "Through its hard calcified shell"],
          "Earthworms rely on cutaneous respiration across a moist body surface.",
          "Cutaneous gas exchange across moist skin."),
        T("Why do large, thick-bodied animals (like humans or fish) require specialized gas exchange organs (lungs or gills)?",
          "Their low surface area to volume ratio means body surface diffusion is too slow to supply interior cells with oxygen",
          ["Because their blood cannot absorb oxygen from water", "Because they do not have a coelom", "Because they are diploblastic"],
          "Diffusion distance is too great in bulky bodies without folded internal exchange surfaces.",
          "Low SA:V requires specialized surfaces."),
    ]
    return finish(seed, 41, S41, pick(seed, v), "concept_explanation", ["flatworm_respiratory_diffusion_error", "sa_v_diffusion_distance_missed"])


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    keys = ["endotherm_curve", "ectotherm_curve"]
    letters = pick_letters(r, keys)
    svg = thermoregulation_curves_svg(letters, r)
    let_endo = letters["endotherm_curve"]
    let_ecto = letters["ectotherm_curve"]
    v = [
        T(f"The graph shows body temperature responses across varying environmental temperatures. Which labeled curve represents an **endothermic** animal maintaining constant core temperature via cellular metabolism?",
          f"Curve {let_endo} (Endotherm: constant core temperature ~37 °C maintained via cellular metabolism)",
          [f"Curve {let_ecto} (Ectotherm: internal temperature mirrors external ambient conditions)",
           "Both curves represent identical ectothermic strategies",
           "Neither curve represents a living chordate organism"],
          f"Curve {let_endo} maintains a constant elevated body temperature across changing external temperatures via internal metabolic heat generation.",
          f"Look for the horizontal line at constant temperature: Curve {let_endo}.", svg),
        T(f"In the graph, which labeled curve represents an **ectothermic** animal whose internal temperature fluctuates with ambient temperature?",
          f"Curve {let_ecto} (Ectotherm: internal body temperature rises and falls with ambient external warmth)",
          [f"Curve {let_endo} (Endotherm: constant homeostatic internal core temperature)",
           "Both curves represent endothermic homeotherms",
           "Neither curve demonstrates environmental thermal equilibrium"],
          f"Curve {let_ecto} slopes upwards as ambient temperature increases, characteristic of ectotherms lacking internal metabolic temperature control.",
          f"Look for the sloping diagonal line: Curve {let_ecto}.", svg),
        T(f"How do endothermic chordates maintain an elevated, constant internal body temperature across cold external environments?",
          "High metabolic rate from mitochondrial respiration coupled with insulating feather down or subcutaneous adipose fur",
          ["Absorbing direct solar radiation through bare uninsulated scales",
           "Slowing cardiac ventricular output to ambient freezing points",
           "Pumping cold venous blood directly through open dermal pores"],
          "Endotherms generate calorigenic metabolic heat and minimize thermal dissipation via anatomical insulation.",
          "Mitochondrial metabolism and insulation.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Ambient vs body temperature thermoregulation graph"
    return finish(seed, 42, S42, it, "graph_data_analysis", ["ectotherm_endotherm_definition_swap", "chordate_thermal_class_mismatch"])


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why are honeybees and other insect pollinators considered keystone contributors to global agriculture?",
          "They pollinate approximately 75% of flowering crop species, ensuring successful fertilization and yield of fruits, nuts, and vegetables",
          ["They produce mineral nitrogen for plant roots", "They break down soil rocks into sand particles", "They consume weed seeds exclusively"],
          "Insect pollination is vital for global agricultural productivity and human food security.",
          "Crop pollination and food security."),
        T("Which agricultural crop group is MOST dependent on insect pollination?",
          "Fruit orchards (e.g. apples, pears, peaches) and seed oil crops (e.g. sunflower, canola)",
          ["Wind-pollinated cereal grains (wheat, maize, rice)", "Forestry pine plantations", "Mushroom fungal beds"],
          "Fruit trees and oilseeds require active insect pollination for commercial fruit set.",
          "Orchards and oilseeds."),
        T("Besides bees, which other invertebrate groups contribute to plant pollination in ecosystems?",
          "Moths, butterflies, beetles, and certain hoverflies",
          ["Earthworms and leeches", "Tapeworms and liver flukes", "Marine sponges and jellyfish"],
          "Various winged insects serve as effective pollinators.",
          "Lepidoptera, Diptera, Coleoptera."),
    ]
    return finish(seed, 43, S43, pick(seed, v), "concept_explanation", ["pollinator_importance_underestimated", "wind_pollinated_crop_confusion"])


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    years = ["Year 1", "Year 2", "Year 3", "Year 4"]
    counts = [100, r.randint(75, 85), r.randint(55, 68), r.randint(35, 48)]
    svg = bar_svg(years, counts, r, 120, "Bee Colony Population Index", "Monitoring Period")
    drop = 100 - counts[3]
    fmt = lambda x: f"{int(x)}%"
    v = [
        T(f"Long-term ecological monitoring tracked a bee colony population index over 4 years. By what percentage did the colony population drop from Year 1 (index 100) to Year 4 ({counts[3]})?",
          fmt(drop),
          num_wrong(drop, [counts[3], 100 - counts[1], drop + 10, max(drop - 15, 10)], fmt),
          f"100 - {counts[3]} = {drop}%.",
          "Subtract final index from 100.", svg),
        T("What is a primary anthropogenic (human-caused) driver contributing to global pollinator decline?",
          "Widespread use of chemical pesticides (e.g. neonicotinoids) and habitat fragmentation",
          ["Planting excessive wildflower corridors", "Organic compost manufacturing", "Crop rotation with legumes"],
          "Chemical agrochemicals and habitat destruction decimate pollinator populations.",
          "Pesticides and habitat loss.", svg),
        T("If pollinator populations collapse in an ecosystem, what is the most severe ecological consequence?",
          "Failure of seed and fruit set leading to decline of wild plant diversity and shortage of human food crops",
          ["Immediate extinction of all marine fish", "Sudden overproduction of apples and peaches", "Complete cessation of rainfall"],
          "Lack of pollination disrupts plant reproduction and the food web.",
          "Food web and crop collapse.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Pollinator colony population decline bar graph"
    return finish(seed, 44, S44, it, "graph_data_analysis", ["percentage_drop_calculation_error", "pollinator_decline_driver_confusion"])


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How do soil invertebrates (e.g. earthworms, woodlice, beetles) contribute to the decomposition process?",
          "They physically shred coarse dead plant matter (detritus), greatly increasing the surface area for microbial bacteria and fungi",
          ["They produce synthetic chemical fertilizers from rocks", "They convert atmospheric carbon dioxide into cellulose", "They prevent fungi from growing in soil"],
          "Soil fauna fragment detritus into finer particles for microbial humification.",
          "Shredding detritus increases surface area."),
        T("What is **humus** in agricultural soil science?",
          "The dark organic component of soil formed by the biological decomposition of leaves and plant matter",
          ["Crushed sandstone rock without any organic content", "A synthetic chemical pesticide spray", "A layer of volcanic ash"],
          "Humus is decomposed organic material that enriches soil structure and nutrient holding.",
          "Decomposed organic soil matter."),
        T("Why is the conversion of detritus to humus by decomposers vital for ecosystem sustainability?",
          "It recycles essential mineral nutrients (nitrogen, phosphorus, potassium) back to the soil for plant root uptake",
          ["It permanently removes all nutrients from the food web", "It turns soil into sterile water", "It causes plant leaves to stop photosynthesising"],
          "Decomposers close the nutrient loop in biogeochemical cycles.",
          "Recycling nutrients for plant growth."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["invertebrate_decomposition_role_error", "humus_definition_confusion"])


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    parts = [
        ("burrow", "Underground tunnel", "loosens compacted soil and allows air and water to penetrate deep into the root zone"),
        ("earthworm", "Burrowing earthworm", "acts as a natural piston pumping air through underground galleries"),
        ("casts", "Earthworm casts", "are nutrient-rich excretions containing concentrated plant-available minerals"),
        ("surface", "Soil surface", "receives cast deposits and water infiltration"),
    ]
    it = label_item(seed, r, parts, earthworm_burrow_svg, None, "Earthworm soil aeration diagram", ["Spicule", "Radicle"], "feature")
    return finish(seed, 46, S46, it, "diagram_labelling", ["earthworm_tunnel_benefit_error", "soil_aeration_mechanism_missed"])


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which invertebrate organism is an agricultural livestock parasite causing liver rot in grazing sheep and cattle?",
          "The liver fluke (*Fasciola hepatica*, Phylum Platyhelminthes)",
          ["The earthworm (*Lumbricus terrestris*, Phylum Annelida)", "The sea anemone (Phylum Cnidaria)", "The honeybee (Phylum Arthropoda)"],
          "Liver flukes are parasitic flatworms infesting livestock bile ducts.",
          "Parasitic flatworm of livestock."),
        T("In human public health, mosquitoes and ticks are significant invertebrates because they act as",
          "disease vectors that transmit pathogenic parasites (e.g. *Plasmodium* causing malaria) between hosts",
          ["primary decomposers of humus", "pollinators of wheat and rice", "soil aeration agents in wetlands"],
          "Vectors transfer pathogens from infected to uninfected organisms.",
          "Disease transmission vectors."),
        T("What is **biological control** (biocontrol) utilizing beneficial invertebrates?",
          "The deliberate introduction or conservation of natural predatory or parasitic invertebrates to suppress agricultural pests",
          ["The spraying of broad-spectrum synthetic neurotoxic insecticides", "The total sterilization of all soil fauna using heat", "The genetic cloning of locust swarms"],
          "Biocontrol uses natural predators (e.g. ladybird beetles eating aphids) to manage pests.",
          "Natural pest suppression."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["vector_definition_confusion", "biocontrol_mechanism_error"])


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    phyla_criteria = [
        ("Asymmetrical, no true germ layers, no gut openings, acoelomate, cellular level", "Porifera"),
        ("Radial symmetry, diploblastic with mesoglea, one gut opening, acoelomate, cnidocytes", "Cnidaria"),
        ("Bilateral symmetry, triploblastic, one gut opening, acoelomate, dorsoventrally flattened", "Platyhelminthes"),
        ("Bilateral symmetry, triploblastic, two gut openings, coelomate, segmented metameres", "Annelida"),
        ("Bilateral symmetry, triploblastic, two gut openings, coelomate, chitin exoskeleton, jointed legs", "Arthropoda"),
        ("Bilateral symmetry, triploblastic, two gut openings, coelomate, notochord and dorsal nerve cord", "Chordata"),
    ]
    idx = seed % len(phyla_criteria)
    desc, phylum = phyla_criteria[idx]
    wrong_p = [p for _, p in phyla_criteria if p != phylum]
    it = T(f"An unidentified animal specimen exhibits these morphological characteristics: **{desc}**. To which phylum does it belong?",
           phylum, wrong_p,
           f"The combination of {desc.lower()} uniquely diagnoses Phylum {phylum}.",
           "Match all criteria systematically to the diagnostic table.")
    return finish(seed, 48, S48, it, "matrix_identification", ["phylum_matrix_diagnostic_error", "body_plan_combination_mismatch"])


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["porifera", "cnidaria", "platy", "annelida", "arthropoda", "chordata"])
    svg = animal_cladogram_svg(letters, r)
    ann_l = letters["annelida"]
    art_l = letters["arthropoda"]
    v = [
        T(f"On this phylogenetic tree, the lineage marked **{ann_l}** (Annelida) and **{art_l}** (Arthropoda) share a common branch point. What derived trait did their common ancestor evolve?",
          "True coelom, through-gut, and metameric segmentation",
          ["An acellular mesoglea without tissues", "Radial body symmetry", "Loss of all germ layers"],
          "Annelids and arthropods are segmented coelomates with a through-gut.",
          "Segmented coelomates.", svg),
        T(f"Which animal phylum on the cladogram represents the outgroup branching earliest from the ancestral protist?",
          f"Pointer {letters['porifera']} (Porifera)",
          [f"Pointer {letters['cnidaria']}", f"Pointer {letters['platy']}", f"Pointer {letters['chordata']}"],
          "Porifera is the most basal animal branch lacking true tissues.",
          "Earliest diverging animal phylum.", svg),
        T("Why are Chordata and Arthropoda both considered more advanced than Platyhelminthes?",
          "They possess a true coelom, two gut openings, and body segmentation, whereas Platyhelminthes is acoelomate with a blind gut",
          ["They are diploblastic while flatworms are triploblastic", "They are radially symmetrical", "They lack a nervous system"],
          "Coelom and through-gut represent major evolutionary advancements over the acoelomate blind-gut condition.",
          "Coelom and through-gut.", svg),
    ]
    it = pick(seed, v)
    it["alt"] = "Phylogenetic tree with lettered tips"
    return finish(seed, 49, S49, it, "cladogram_interpretation", ["sister_taxa_identification_error", "outgroup_identification_error"])


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("A learner writes in an exam: 'Because Cnidaria has a body cavity, it must be a coelomate.' What biological error did the learner make?",
          "The cavity in Cnidaria is a digestive coelenteron (gut), not a true coelom; Cnidaria is diploblastic and cannot form a coelom which requires mesoderm",
          ["Cnidaria is actually a vertebrate with a backbone", "Cnidaria has four tissue layers", "Coeloms only occur in plants"],
          "A coelom is an internal cavity lined with mesoderm; Cnidaria only has a digestive cavity.",
          "Gut cavity vs coelomic cavity."),
        T("Another learner asserts: 'Sponges are plants because they are sessile and aquatic.' How should this misconception be refuted?",
          "Sponges belong to Kingdom Animalia because they are multicellular, eukaryotic, lack cell walls, and feed as ingestive heterotrophs",
          ["Sponges produce flowers and seeds underwater", "Sponges have green chlorophyll in their plant chloroplasts", "Sponges are single-celled bacteria"],
          "Sessility does not make an organism a plant; sponges are ingestive heterotrophic animals.",
          "Animals can be sessile."),
        T("A student claims that an earthworm has an open circulatory system because it has no red blood cells. Why is this incorrect?",
          "Earthworms have a closed circulatory system with blood entirely contained in continuous vessels, regardless of respiratory pigment packaging",
          ["Earthworms have no blood at all", "Earthworms are insects with a haemocoel", "Earthworms do not have an anus"],
          "Annelids possess a closed circulatory circuit of vessels and aortic arches.",
          "Annelids are closed circulatory organisms."),
        T("A learner confuses a tapeworm's proglottids with true metameric segmentation. What is the fundamental difference?",
          "Proglottids are independent reproductive bud packets that break off, whereas true metameres (as in annelids) share integrated coeloms and nerve cords",
          ["Tapeworms are vertebrates", "Proglottids are roots", "Annelids have no segments"],
          "Tapeworm strobilation is budding of reproductive units, unlike true integrated metamerism.",
          "Proglottid vs true segment."),
    ]
    return finish(seed, 50, S50, pick(seed, v), "diagnostic_autopsy", ["coelom_gut_cavity_conflation", "sessile_means_plant_misconception"])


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
