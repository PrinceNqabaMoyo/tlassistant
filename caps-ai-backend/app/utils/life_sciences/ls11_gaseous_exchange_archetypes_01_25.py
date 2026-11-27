"""Grade 11 Life Sciences: Gaseous Exchange Subskills 01-25.

Discrete semantic subskill builders 01 to 25 covering respiratory surface requirements,
comparative animal adaptations, respiratory anatomy, alveolar ultrastructure,
ventilation mechanics (inhalation/exhalation), and bell jar / limewater models.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_gaseous_exchange_common import (
    ALVEOLUS_DATA,
    T,
    bell_jar_model_svg,
    build_curated_plate_question,
    countercurrent_flow_svg,
    finish,
    limewater_test_svg,
    num_wrong,
    pick,
    pick_letters,
    ventilation_mechanics_svg,
)

S01 = "distinction_between_breathing_gaseous_exchange_cellular_respiration"
S02 = "requirements_efficient_gas_exchange_surface_ficks_law"
S03 = "surface_area_to_volume_ratio_scaling_in_respiratory_surfaces"
S04 = "thin_permeable_diffusion_barrier_squamous_epithelium"
S05 = "moist_respiratory_lining_gas_dissolution_in_surfactant_fluid"
S06 = "vascular_capillary_network_and_steep_diffusion_gradient"
S07 = "comparative_gas_exchange_amoeba_and_planaria_body_plan"
S08 = "comparative_gas_exchange_earthworm_vascularised_moist_skin"
S09 = "comparative_gas_exchange_insects_spiracles_and_tracheal_system"
S10 = "comparative_gas_exchange_fish_gills_countercurrent_flow_mechanism"
S11 = "countercurrent_versus_concurrent_blood_flow_efficiency_graph"
S12 = "nasal_cavities_turbinate_bones_cilia_mucus_air_conditioning"
S13 = "pharynx_larynx_epiglottis_vocal_cords_air_passage"
S14 = "trachea_c_shaped_cartilage_rings_and_mucociliary_escalator"
S15 = "bronchial_tree_bronchi_bronchioles_and_smooth_muscle_regulation"
S16 = "alveolus_microscopic_anatomy_curated_plate_identification"
S17 = "alveolar_type_1_pneumocyte_diffusion_membrane_thickness"
S18 = "alveolar_type_2_pneumocyte_pulmonary_surfactant_surface_tension"
S19 = "inhalation_mechanics_diaphragm_flattening_intercostal_contraction"
S20 = "exhalation_mechanics_diaphragm_doming_elastic_recoil_passive"
S21 = "thoracic_volume_and_intrapulmonary_pressure_boyles_law_cycle"
S22 = "bell_jar_breathing_model_mechanics_and_structural_analogues"
S23 = "bell_jar_model_limitations_rigid_ribs_and_intercostal_absence"
S24 = "composition_comparison_inhaled_versus_exhaled_air_percentages"
S25 = "investigation_carbon_dioxide_limewater_precipitation_test"


# --------------------------------------------------------------------------- Builders 01-05
def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    terms = [
        ("Breathing (ventilation)", "the mechanical process of moving air into and out of the lungs via muscular contractions"),
        ("Gaseous exchange", "the physical diffusion of oxygen into the blood and carbon dioxide out of the blood across a moist respiratory membrane"),
        ("Cellular respiration", "the biochemical catabolic breakdown of glucose inside cells to release energy in the form of ATP"),
    ]
    idx = seed % len(terms)
    t_name, t_defn = terms[idx]
    wrong_t = [t[0] for t in terms if t[0] != t_name] + ["Excretion of urea"]
    v = [
        T(f"Which biological process is precisely defined as: **{t_defn}**?",
          t_name, wrong_t,
          f"{t_name} is defined as {t_defn}.",
          "Distinguish mechanical ventilation, physical gas diffusion, and intracellular ATP synthesis."),
        T("Why is it biologically INCORRECT to use the terms 'breathing' and 'respiration' as identical synonyms?",
          "Breathing is purely a physical mechanical ventilation movement, whereas cellular respiration is a biochemical metabolic reaction in mitochondria producing ATP",
          [
              "Breathing occurs inside cells, whereas respiration occurs in the windpipe",
              "Breathing only happens at night, whereas respiration occurs by day",
              "Breathing breaks down glucose molecules directly",
          ],
          "Breathing ventilates the lungs; cellular respiration chemically oxidizes substrates to synthesize ATP.",
          "Mechanical movement vs intracellular energy production."),
        T("What is the direct functional relationship between gaseous exchange in the lungs and cellular respiration in body tissues?",
          "Gaseous exchange supplies the oxygen required as final electron acceptor in aerobic respiration and eliminates the carbon dioxide waste produced",
          ["Gaseous exchange synthesizes glucose for cellular respiration", "Gaseous exchange destroys cellular ATP molecules", "There is no physiological relationship between them"],
          "Gaseous exchange provides the substrates and removes the gaseous byproducts of cellular respiration.",
          "Oxygen supply and CO2 waste removal."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["breathing_respiration_confusion", "gas_exchange_vs_cellular_respiration"])


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("According to Fick's Law of Diffusion ($Rate \\propto \\frac{\\text{Surface Area} \\times \\Delta P}{\\text{Diffusion Distance}}$), which combination of structural requirements must all efficient gas exchange surfaces satisfy?",
          "Large surface area, extremely thin diffusion barrier, moist surface, well-ventilated mechanism, and rich blood capillary supply",
          [
              "Thick multi-layered keratinized skin, dry surface, and no blood vessels",
              "Small surface area, heavy bone plates, and high internal air pressure",
              "Ciliated columnar epithelium, dry air sacs, and zero vascularization",
          ],
          "Maximal diffusion rate requires large area, minimal distance (thinness), moisture for gas dissolution, and steep gradients maintained by ventilation and perfusion.",
          "Surface area, thinness, moisture, and capillary perfusion."),
        T("Why must an efficient gaseous exchange surface always be kept **moist**?",
          "Oxygen and carbon dioxide gas molecules must dissolve in aqueous fluid before they can diffuse across cell plasma membranes",
          ["To freeze the gases into liquids", "To prevent blood from leaving the body", "To allow teeth to chew the air"],
          "Gases cannot traverse lipid bilayers in dry gaseous form; they must dissolve in moisture first.",
          "Gases dissolve in moisture before diffusing."),
        T("Why do terrestrial animals have **internalized lungs or tracheal systems** rather than external respiratory surfaces like fish gills?",
          "To protect the delicate, thin, moist respiratory membranes from desiccation (drying out) and mechanical damage in dry air",
          ["Because internal organs have no blood vessels at all", "To prevent oxygen from entering the body", "Because terrestrial animals have no muscles"],
          "Exposing moist membranes to ambient terrestrial air causes rapid fatal desiccation; internalization conserves respiratory moisture.",
          "Preventing drying out in terrestrial air."),
    ]
    return finish(seed, 2, S02, pick(seed, v), "concept_explanation", ["ficks_law_requirements_error", "moist_surface_necessity_missed"])


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("As an animal increases in physical body size, what happens to its **surface area-to-volume ratio (SA:V)**?",
          "Its surface area-to-volume ratio decreases significantly, meaning external body surface alone can no longer supply sufficient oxygen for its internal mass",
          [
              "Its surface area-to-volume ratio increases dramatically",
              "Its surface area-to-volume ratio remains completely constant",
              "Its volume decreases while its surface area multiplies by 100",
          ],
          "Volume increases with the cube ($r^3$) while surface area increases with the square ($r^2$), requiring specialized folded internal respiratory organs in large animals.",
          "Scaling: volume grows faster than surface area."),
        T("Why can a microscopic unicellular organism like an *Amoeba* survive without specialized lungs or gills, while a human cannot?",
          "The *Amoeba* has a very large SA:V ratio and microscopic diffusion distance, allowing simple diffusion across its cell membrane to supply all its oxygen needs",
          ["An Amoeba does not require any oxygen at all", "An Amoeba has millions of microscopic lungs", "Humans have a larger SA:V ratio than an Amoeba"],
          "Small body size provides high SA:V and short diffusion paths, making specialized respiratory systems unnecessary.",
          "High SA:V in microscopic organisms."),
        T("How do human lungs overcome the geometric constraint of a low external whole-body SA:V ratio?",
          "By packing approximately 300 to 500 million microscopic alveoli internally, creating an immense internal respiratory surface area of ~70 to 100 m²",
          ["By absorbing oxygen through skin hair and fingernails directly", "By holding their breath voluntarily for several hours", "By dramatically reducing total human body volume"],
          "Intensive alveolar branching expands internal surface area to the size of a tennis court (~80 m²).",
          "Millions of alveoli expand internal area."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_explanation", ["sa_to_volume_scaling_error", "amoeba_vs_human_gas_exchange"])


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "alveolar_epithelium"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Which pulmonary structure designated by **Pin {target_pin}** forms an ultra-thin simple squamous diffusion barrier across which respiratory gases diffuse?",
    )
    return finish(seed, 4, S04, plate_q, "plate_identification", ["squamous_epithelium_thinness_error", "diffusion_distance_impairment"])


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "alveolar_lumen"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="In the pulmonary alveolus, which space is designated by **Pin {target_pin}**, receiving inhaled atmospheric air and lined by a surfactant fluid film?",
    )
    return finish(seed, 5, S05, plate_q, "plate_identification", ["surfactant_surface_tension_role", "infant_respiratory_distress_etiology"])


# --------------------------------------------------------------------------- Builders 06-10
def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "capillary_endothelium"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Identify the capillary endothelial layer designated by **Pin {target_pin}** that maintains a steep concentration gradient by continuous blood perfusion.",
    )
    return finish(seed, 6, S06, plate_q, "plate_identification", ["capillary_gradient_maintenance", "erythrocyte_single_file_purpose"])


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does a flatworm (*Planaria*, Phylum Platyhelminthes) achieve efficient gaseous exchange without any specialized circulatory or respiratory systems?",
          "Its dorsoventrally flattened body shape ensures that no body cell is located more than a few cell layers from the moist external aquatic environment",
          ["It breathes air through a dorsal blowhole", "It has a large four-chambered heart with lungs", "It relies on mutualistic bacteria to make oxygen"],
          "The flat body morphology minimizes internal diffusion distance, allowing direct cutaneous diffusion across the whole body surface.",
          "Flattened body minimizes diffusion distance."),
        T("What is the primary constraint imposed on an animal's body thickness if it relies solely on direct surface diffusion for gas exchange?",
          "The body thickness cannot exceed approximately 0.5 to 1.0 mm, otherwise central cells would suffer fatal anoxia due to diffusion limits",
          ["The body must be over 10 meters long", "The body must have an exoskeleton of bone", "The animal can only live in volcanic lava"],
          "Diffusion is rapid only over sub-millimeter distances; thicker animals require internal circulatory convection.",
          "Diffusion distance limits body thickness."),
        T("Why must animals like *Planaria* and *Amoeba* live in aquatic or permanently damp environments to breathe?",
          "Their respiratory surface is the exposed body surface, which would desiccate (dry out) instantly in dry air, terminating gas diffusion",
          ["They cannot swim upward through dry atmospheric air easily", "Freshwater contains much more oxygen than air", "Their somatic cells lack cellulose cell walls"],
          "Cutaneous gas exchange requires a constantly hydrated surface film for gas dissolution.",
          "Aquatic environment prevents surface desiccation."),
    ]
    return finish(seed, 7, S07, pick(seed, v), "concept_explanation", ["planaria_flat_morphology_purpose", "diffusion_distance_constraint"])


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does an **earthworm (Phylum Annelida)** perform gaseous exchange across its body surface?",
          "Gases dissolve in mucus on its moist, thin outer cuticular skin and diffuse directly into an underlying dense network of blood capillaries",
          ["Through specialized internal lungs with alveoli", "Through spiracles and chitinous tracheal tubes", "Through external bony gills"],
          "Earthworms use cutaneous respiration: epidermal mucous glands and coelomic fluid keep the vascular skin moist for gas transfer.",
          "Cutaneous respiration through moist vascular skin."),
        T("Why does an earthworm suffocate and die if its skin becomes dry in bright sunlight?",
          "Gases cannot dissolve on a dry surface; without moisture, oxygen cannot diffuse across the cuticle into blood capillaries",
          ["Its blood vessels explode in sunlight", "Its nervous system turns into bone", "It freezes into ice"],
          "A dry cuticle stops oxygen dissolution, suffocating the worm even when surrounded by abundant atmospheric oxygen.",
          "Dry skin prevents oxygen dissolution."),
        T("Why do earthworms emerge onto the soil surface during heavy rainstorms?",
          "Waterlogged soil fills underground air pores, depleting dissolved oxygen and forcing worms to the surface to access oxygen before suffocating",
          ["They emerge onto grass to drink fresh rainwater", "They come out onto pavements to sunbathe in rain", "Rainwater destroys their internal digestive enzymes rapidly"],
          "Water-saturated soil lacks gaseous oxygen pores; worms surface to escape hypoxic subterranean asphyxiation.",
          "Rain waterlogs soil air pores."),
    ]
    return finish(seed, 8, S08, pick(seed, v), "concept_explanation", ["earthworm_cutaneous_respiration", "soil_waterlogging_emergence_reason"])


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the specialized gaseous exchange system found in **terrestrial insects (Phylum Arthropoda)**?",
          "A network of branching internal chitinous **tracheal tubes** opening to the exterior via lateral **spiracles** and terminating in fluid-filled **tracheoles** in direct contact with cells",
          ["Internal lungs with alveoli surrounded by blood capillaries", "Moist skin connected to closed blood vessels", "External gills covered by an operculum"],
          "The insect tracheal system delivers oxygen directly in gaseous form to body tissues without involving the circulatory system.",
          "Tracheal tubes and spiracles."),
        T("What is a remarkable feature of insect blood (haemolymph) regarding **oxygen transport**?",
          "Haemolymph does NOT transport oxygen and contains no respiratory pigments (like haemoglobin); oxygen is delivered directly to cells via air-filled tracheoles",
          ["Haemolymph carries 10 times more oxygen than human blood", "Haemolymph is blue because it is made of pure copper", "Haemolymph only circulates inside the lungs"],
          "Insects decouple respiration from circulation: the tracheal network delivers gases directly to mitochondria.",
          "Insect blood does not carry oxygen."),
        T("How do **spiracles** on the lateral abdomen of an insect adapt to prevent excessive water loss in dry terrestrial environments?",
          "They are equipped with muscular valves that close the spiracles when oxygen demand is low, minimizing respiratory evaporation",
          ["They secrete thick waterproof salt crystals", "They calcify into solid immovable bone", "They absorb water vapour from passing birds in flight"],
          "Spiracular valves open intermittently for ventilation and close to conserve internal body moisture.",
          "Muscular valves close spiracles to conserve water."),
    ]
    return finish(seed, 9, S09, pick(seed, v), "concept_explanation", ["insect_tracheal_system_structure", "insect_haemolymph_no_oxygen_role"])


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["counter", "water", "blood", "concurrent"])
    svg = countercurrent_flow_svg(letters, r)
    v = [
        T(f"In the fish gill diagram, pointer **{letters['counter']}** illustrates **countercurrent flow**. What does this arrangement mean?",
          "Water flows over the gill lamellae in the OPPOSITE direction to blood flow through the lamellar capillaries",
          ["Water and blood flow in exactly the same direction", "Blood flows backwards out of the mouth", "Water remains stationary while blood circulates"],
          "Countercurrent flow opposes water and blood vectors across the secondary lamellae.",
          "Opposite direction of water and blood flow.", svg, "Fish gill countercurrent exchange diagram"),
        T(f"Why is the countercurrent arrangement at pointer **{letters['counter']}** far more efficient than concurrent flow (pointer **{letters['concurrent']}**)?",
          "It maintains a continuous diffusion gradient for oxygen along the entire length of the capillary, extracting >80% of dissolved oxygen from water",
          ["It stops blood from flowing to the heart", "It allows the fish to breathe air on land", "It heats the water to body temperature"],
          "Opposing gradients ensure blood always encounters water with higher pO2, enabling up to 80-85% oxygen extraction.",
          "Maintains gradient along entire length for >80% extraction.", svg, "Fish gill countercurrent exchange diagram"),
        T(f"If water and blood flowed in the SAME direction (concurrent flow at pointer **{letters['concurrent']}**), what would happen to oxygen extraction?",
          "Net diffusion would stop midway when blood and water reached equal oxygen saturation (~50%), wasting half the available oxygen",
          ["Oxygen extraction efficiency would reach 100%", "Blood would lose all its oxygen back into the water", "The delicate gill filaments would dissolve"],
          "Concurrent flow reaches an equilibrium plateau at 50%, halting further net diffusion.",
          "Equilibrium at 50% halts net diffusion.", svg, "Fish gill countercurrent exchange diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 10, S10, it, "diagram_interpretation", ["countercurrent_mechanism_explanation", "concurrent_flow_50_percent_limit"])


# --------------------------------------------------------------------------- Builders 11-15
def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["counter", "water", "blood", "concurrent"])
    svg = countercurrent_flow_svg(letters, r)
    v = [
        T(f"At the exit end of the countercurrent capillary (pointer **{letters['blood']}**), blood leaves with an oxygen saturation of ~85%. Why can it achieve a higher saturation than the exiting water (~15%)?",
          "Because as blood flows along the lamella, it continually meets fresher water with an even higher oxygen concentration",
          ["Because blood creates oxygen by photosynthesis", "Because water contains zero oxygen", "Because gills have active oxygen pumps"],
          "Blood encountering water of progressively higher pO2 continues to absorb oxygen up to 85%.",
          "Continuously encountering fresher water.", svg, "Countercurrent exchange efficiency graph"),
        T("Why do fish gills collapse and adhere together when a fish is removed from water into air, causing the fish to suffocate?",
          "Without water buoyancy to support delicate gill filaments, surface tension causes filaments to stick together, drastically reducing effective surface area",
          ["Air contains zero oxygen compared to water", "Air freezes the fish gills immediately", "Gills can only function in the dark"],
          "Lack of hydrostatic buoyancy collapses secondary lamellae into a clumped mass with severely compromised surface area.",
          "Surface tension clumps unsupported filaments.", svg, "Countercurrent exchange efficiency graph"),
        T("What is the protective bony flap that covers and encloses the gills in bony fish (Osteichthyes)?",
          "The **operculum**", ["The spiracle", "The epiglottis", "The trachea"],
          "The operculum protects gills and coordinates with the mouth to pump water across the gill filaments.",
          "Operculum protects gills.", svg, "Countercurrent exchange efficiency graph"),
    ]
    it = pick(seed, v)
    return finish(seed, 11, S11, it, "diagram_interpretation", ["gill_collapse_in_air_reason", "operculum_identification_error"])


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are the three essential 'air-conditioning' functions performed by the **nasal cavities** when air is inhaled through the nose?",
          "Warming incoming air to body temperature, moistening/humidifying air to 100% relative humidity, and filtering dust and pathogens",
          [
              "Cooling air to freezing point, drying all moisture, and adding carbon dioxide",
              "Compressing air into high-pressure liquid, digesting starch, and producing bile",
              "Removing all oxygen from air before it reaches the lungs",
          ],
          "Nasal turbinates and mucous membranes warm, humidify, and filter air to protect delicate alveolar membranes.",
          "Warming, humidifying, and filtering air."),
        T("What role do the curved **turbinate bones (conchae)** in the nasal cavities play in respiratory air preparation?",
          "They cause turbulent airflow, forcing air into extended contact with warm, moist, ciliated mucous membranes",
          ["They chew incoming food particles", "They produce vocal sounds like vocal cords", "They pump blood to the brain"],
          "Turbinate folds increase surface area and induce turbulence, ensuring maximal heat and moisture exchange.",
          "Turbulence increases contact with mucous membrane."),
        T("Why is mouth breathing less healthy and more hazardous to lung tissue than nose breathing, especially in cold or dusty environments?",
          "Mouth breathing bypasses nasal filtration, warming, and humidification, delivering cold, dry, particle-laden air that irritates and dries lower respiratory passages",
          ["Mouth breathing delivers zero oxygen to the blood", "Mouth breathing causes the cardiac muscle to stop", "Mouth breathing dissolves tooth enamel immediately upon oral contact"],
          "The oral cavity lacks turbinates and efficient ciliary filtration, allowing cold dry air and irritants to enter bronchi directly.",
          "Mouth breathing bypasses nasal filtration and warming."),
    ]
    return finish(seed, 12, S12, pick(seed, v), "concept_explanation", ["nasal_air_conditioning_functions", "turbinate_bones_purpose_confusion"])


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the anatomical function of the **larynx (voice box)** in the human respiratory system?",
          "It maintains an open airway, houses the vocal cords for phonation (sound production), and routes air and food into proper channels via the epiglottis",
          [
              "It absorbs glucose into the pulmonary capillaries",
              "It produces red blood cells during exercise",
              "It stores bile for digestion",
          ],
          "The larynx is a cartilaginous chamber connecting the pharynx to the trachea, acting as an airway valve and vocal organ.",
          "Airway valve and sound production."),
        T("How do the **vocal cords** inside the larynx generate speech and musical pitch?",
          "Exhaled air vibrating the elastic vocal folds produces sound waves; tension adjusted by intrinsic laryngeal muscles alters pitch",
          ["Vocal cords chew food into small vibrations", "Vocal cords filter dust particles like hair", "Vocal cords secrete mucus into the mouth"],
          "Air expelled from lungs vibrates adducted vocal cords; muscle tension and glottic width determine frequency (pitch).",
          "Exhaled air vibrates vocal folds."),
        T("What is the prominent anterior cartilage ridge of the larynx commonly called the 'Adam's apple'?",
          "The **thyroid cartilage**", ["The cricoid cartilage", "The arytenoid cartilage", "The epiglottic cartilage"],
          "The thyroid cartilage forms the anterior shield of the larynx, enlarging under testosterone influence at puberty in males.",
          "Thyroid cartilage shield."),
    ]
    return finish(seed, 13, S13, pick(seed, v), "concept_explanation", ["larynx_functions_overview", "vocal_cord_sound_production"])


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why are the hyaline cartilage rings supporting the human **trachea C-shaped** (open posteriorly) rather than completely closed O-shaped rings?",
          "The open posterior gap allows the adjacent oesophagus to expand forward when swallowing food boluses, while the rigid cartilage keeps the airway open against suction",
          [
              "To allow the trachea to bend completely in half like an elbow",
              "Because cartilage cannot grow into complete circles",
              "To allow oxygen to escape into the spinal cord",
          ],
          "C-shaped rings prevent tracheal collapse during inspiration while the trachealis muscle and open gap permit oesophageal expansion during swallowing.",
          "Oesophageal expansion and airway patency."),
        T("What is the **mucociliary escalator** in the trachea and bronchi, and what is its physiological purpose?",
          "Ciliated columnar cells beat in coordinated waves to propel a mucus blanket containing trapped dust and microbes upward toward the pharynx to be swallowed",
          ["Muscles that chew food boluses downward to the stomach", "Blood vessels that transport oxygen directly to the brain", "Enzymes that digest starch in the windpipe"],
          "Coordinated ciliary metachronal rhythm sweeps foreign particles trapped in mucus out of the lower respiratory tract.",
          "Cilia beat mucus upward to pharynx."),
        T("How does toxic cigarette smoke paralyze and destroy the mucociliary escalator?",
          "Chemicals in cigarette smoke paralyze ciliary beating and destroy ciliated cells, causing mucus accumulation and leading to 'smoker's cough'",
          ["Smoke turns hyaline cartilage into rigid bone", "Smoke causes the cardiac pacemaker to stop beating", "Smoke converts airway mucus into concentrated hydrochloric acid"],
          "Ciliotoxins in tobacco smoke induce ciliostasis and squamous metaplasia, requiring violent coughing to expel pooled mucus.",
          "Smoke paralyzes cilia causing mucus pooling."),
    ]
    return finish(seed, 14, S14, pick(seed, v), "concept_explanation", ["c_shaped_cartilage_purpose", "mucociliary_escalator_mechanism"])


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the structural wall of **bronchioles** fundamentally differ from the larger **bronchi**?",
          "Bronchioles lack supporting cartilage rings and possess a thick circular smooth muscle layer capable of constricting and dilating airway diameter",
          [
              "Bronchioles have thick bone rings while bronchi have none",
              "Bronchioles are filled with blood while bronchi are filled with bile",
              "Bronchioles have no lumen",
          ],
          "Bronchi have cartilage plates; bronchioles lack cartilage, allowing smooth muscle to modulate airway resistance.",
          "Bronchioles have smooth muscle and no cartilage."),
        T("During an acute **asthma attack**, what physiological changes occur in the bronchioles?",
          "Spasmodic contraction of bronchial smooth muscle (bronchospasm), mucosal swelling/oedema, and excessive secretion of thick mucus severely narrow airway lumens",
          ["The lungs convert into bone", "Cartilage rings break into pieces", "The vocal cords stop vibrating"],
          "Hyperreactive airway inflammation causes bronchoconstriction and lumen obstruction, producing expiratory wheezing.",
          "Bronchospasm, swelling, and mucus obstruction."),
        T("How do emergency bronchodilator inhalers (such as **salbutamol / albuterol**) relieve an asthma attack?",
          "They stimulate beta-2 adrenergic receptors on bronchiole smooth muscle, causing rapid muscle relaxation and bronchodilation to widen airways",
          ["They kill pathogenic bacteria in the stomach", "They freeze the hyaline rings of the trachea", "They chemically convert airway mucus into pure oxygen gas"],
          "Beta-2 agonists relax bronchiole smooth muscle, reducing airway resistance and restoring ventilation.",
          "Relaxes smooth muscle to widen airways."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "concept_explanation", ["bronchiole_vs_bronchus_structure", "asthma_bronchospasm_mechanism"])


# --------------------------------------------------------------------------- Builders 16-20
def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = pick(seed, ["alveolar_epithelium", "capillary_endothelium", "red_blood_cell", "o2_diffusion", "co2_diffusion"])
    plate_q = build_curated_plate_question(seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r)
    return finish(seed, 16, S16, plate_q, "plate_identification", ["alveolus_identification_error", "external_gas_exchange_site"])


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "alveolar_epithelium"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Which epithelial layer designated by **Pin {target_pin}** consists of flattened Type I pneumocytes providing a sub-micrometer diffusion membrane?",
    )
    return finish(seed, 17, S17, plate_q, "plate_identification", ["type_1_pneumocyte_function", "alveolar_epithelial_type_error"])


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "alveolar_lumen"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="The inner lining of the cavity designated by **Pin {target_pin}** is coated with pulmonary surfactant. What space is indicated?",
    )
    return finish(seed, 18, S18, plate_q, "plate_identification", ["type_2_pneumocyte_function", "surfactant_secretion_cell"])


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["flatten", "dome", "in_rib", "ex_rib"])
    svg = ventilation_mechanics_svg(letters, r)
    v = [
        T(f"During **inhalation (inspiration)** at pointer **{letters['flatten']}**, what happens to the diaphragm muscle?",
          "The diaphragm contracts and flattens downwards, increasing the vertical volume of the thoracic cavity",
          ["The diaphragm relaxes and arches upwards like a dome", "The diaphragm turns into bone", "The diaphragm stops moving"],
          "Contraction flattens the diaphragm, expanding vertical thoracic dimensions.",
          "Diaphragm contracts and flattens.", svg, "Ventilation mechanics inhalation diagram"),
        T(f"During inhalation at pointer **{letters['in_rib']}**, what muscular action causes the ribcage to move upwards and outwards?",
          "Contraction of the **external intercostal muscles** (while internal intercostals relax)",
          ["Contraction of the abdominal rectus muscles", "Relaxation of all thoracic muscles", "Contraction of internal intercostals only"],
          "External intercostals pull ribs upward and outward like a bucket handle, enlarging anterior-posterior and lateral thoracic diameters.",
          "External intercostals pull ribs up and out.", svg, "Ventilation mechanics inhalation diagram"),
        T("Why is resting inhalation described as an **active process**?",
          "Because it requires active metabolic ATP expenditure and nerve stimulation to contract the diaphragm and external intercostal muscles",
          ["Because air is pushed into lungs by atmospheric gravity", "Because it does not require any muscles", "Because it only happens during strenuous running"],
          "Inhalation requires active somatic motor neuronal firing and muscular contraction work.",
          "Muscular contraction requires ATP energy.", svg, "Ventilation mechanics inhalation diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 19, S19, it, "diagram_interpretation", ["inhalation_muscle_actions_error", "diaphragm_movement_inversion"])


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["flatten", "dome", "in_rib", "ex_rib"])
    svg = ventilation_mechanics_svg(letters, r)
    v = [
        T(f"During normal resting **exhalation (expiration)** at pointer **{letters['dome']}**, what happens to the diaphragm?",
          "The diaphragm relaxes and arches upwards into its natural dome shape, decreasing thoracic cavity volume",
          ["The diaphragm contracts and pulls downwards", "The diaphragm expands outwards into the abdomen", "The diaphragm remains flat"],
          "Passive relaxation allows abdominal organs to push the diaphragm back into its convex dome configuration.",
          "Diaphragm relaxes into dome shape.", svg, "Ventilation mechanics exhalation diagram"),
        T(f"Why is normal quiet exhalation at pointer **{letters['ex_rib']}** described as a **passive process**?",
          "It does not require muscular contraction; it relies on the natural elastic recoil of stretched lung tissue and relaxation of inspiratory muscles",
          ["Because it takes 2 hours to complete", "Because the brain is asleep during exhalation", "Because no air leaves the body"],
          "Quiet exhalation is driven by elastic potential energy stored in stretched alveolar elastin fibers during inhalation.",
          "Elastic recoil without active contraction.", svg, "Ventilation mechanics exhalation diagram"),
        T("During **forced active exhalation** (such as blowing out birthday candles or coughing), which additional muscles actively contract?",
          "**Internal intercostal muscles** (pulling ribs downward) and **abdominal wall muscles** (compressing abdominal viscera to push diaphragm up)",
          ["External intercostals and neck scalene muscles only", "Skeletal leg quadriceps and hamstring muscles during running", "Involuntary eyelid blinking muscles"],
          "Forced expiration recruits internal intercostals and abdominal muscles to rapidly depress ribs and force the diaphragm upward.",
          "Internal intercostals and abdominal muscles.", svg, "Ventilation mechanics exhalation diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 20, S20, it, "diagram_interpretation", ["passive_exhalation_mechanism", "forced_expiration_muscles_error"])


# --------------------------------------------------------------------------- Builders 21-25
def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("According to **Boyle's Law ($P \\propto 1/V$)**, what causes air to rush into the lungs during inhalation?",
          "Thoracic volume increases, causing intra-alveolar pressure to fall below atmospheric pressure ($P_{alv} < P_{atm}$), drawing air down the pressure gradient",
          [
              "Lungs actively suck air in using vacuum pumps in the mouth",
              "Air pressure inside the lungs increases, forcing air inside",
              "Atmospheric air becomes hotter than body temperature",
          ],
          "Boyle's law dictates that volume expansion lowers gas pressure below atmospheric level (to ~ -1 mmHg), creating an inward pressure gradient.",
          "Volume increase lowers pressure below atmospheric."),
        T("What causes air to be expelled from the lungs during exhalation according to gas pressure gradients?",
          "Thoracic volume decreases, compressing intrapulmonary air and raising alveolar pressure above atmospheric pressure ($P_{alv} > P_{atm}$)",
          ["Atmospheric pressure drops to absolute zero", "The trachea contracts and seals completely", "Lungs absorb all atmospheric air"],
          "Volume reduction compresses trapped air above atmospheric pressure (+1 mmHg), forcing air out down the pressure gradient.",
          "Volume decrease raises pressure above atmospheric."),
        T("What is the **pleural cavity**, and why is the thin film of intrapleural fluid critical for lung expansion?",
          "It is the fluid-filled space between visceral and parietal pleurae that provides surface tension adhesion, forcing lungs to expand whenever the chest wall expands",
          ["A long-term storage sac for inhaled oxygen gas", "An organ that enzymatically digests dietary proteins in the chest", "A synovial gliding bone joint between the ribs"],
          "Surface tension of pleural fluid couples the visceral pleura (lungs) to the parietal pleura (chest wall) while eliminating friction.",
          "Pleural fluid couples lungs to chest wall."),
    ]
    return finish(seed, 21, S21, pick(seed, v), "concept_explanation", ["boyles_law_ventilation_error", "intrapleural_pressure_role"])


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["tube", "balloon", "jar", "sheet"])
    svg = bell_jar_model_svg(letters, r)
    v = [
        T(f"In the bell jar breathing model, which real human anatomical structure is represented by the **rubber sheet** at pointer **{letters['sheet']}**?",
          "The **diaphragm**", ["The ribcage", "The trachea", "The pleural membrane"],
          "Pulling down the rubber sheet mimics diaphragm contraction and downward flattening.",
          "Rubber sheet represents diaphragm.", svg, "Bell jar breathing model diagram"),
        T(f"In the bell jar model, which anatomical structures are represented by the **glass Y-tube** at pointer **{letters['tube']}** and the **balloons** at pointer **{letters['balloon']}**?",
          "Glass Y-tube = Trachea and primary bronchi; Balloons = Lungs",
          ["Glass Y-tube = Oesophagus; Balloons = Stomach", "Glass Y-tube = Blood vessels; Balloons = Heart", "Glass Y-tube = Ribs; Balloons = Vocal cords"],
          "The glass stem represents the trachea, the Y-fork represents bronchi, and elastic balloons represent lungs.",
          "Y-tube is trachea/bronchi; balloons are lungs.", svg, "Bell jar breathing model diagram"),
        T(f"When the rubber sheet at pointer **{letters['sheet']}** is pulled downwards, why do the rubber balloons at pointer **{letters['balloon']}** inflate?",
          "The internal volume of the bell jar increases, decreasing internal air pressure below atmospheric pressure; air rushes in through the tube to inflate balloons",
          ["Air is pumped into balloons by an electric air pump inside the jar", "The glass bell jar expands outward", "The balloons produce oxygen gas"],
          "Volume increase lowers air pressure inside the sealed jar; external atmospheric air rushes down the pressure gradient to expand the elastic balloons.",
          "Volume increase lowers jar pressure, inflating balloons.", svg, "Bell jar breathing model diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 22, S22, it, "diagram_interpretation", ["bell_jar_analogues_mapping_error", "balloon_inflation_mechanism"])


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["tube", "balloon", "jar", "sheet"])
    svg = bell_jar_model_svg(letters, r)
    v = [
        T(f"What is a major limitation of the bell jar breathing model (pointer **{letters['jar']}**) compared to the living human thorax?",
          "The glass bell jar is completely rigid and cannot move upwards and outwards like real flexible ribs operated by intercostal muscles",
          ["The balloons are made of pure bone", "The rubber sheet is made of living muscle", "The glass jar has real blood vessels"],
          "The rigid glass jar cannot mimic lateral and anterior-posterior thoracic expansion produced by intercostal muscle contraction.",
          "Rigid jar cannot mimic rib movement.", svg, "Bell jar breathing model limitations"),
        T("Which crucial anatomical components of human ventilation are completely ABSENT from the bell jar breathing model?",
          "Intercostal muscles, flexible articulating ribs, pleural membranes, and a dense pulmonary blood capillary network",
          ["The trachea and bronchi", "A diaphragm analogue", "Elastic lung tissues"],
          "The model lacks intercostal musculature, dynamic rib cage kinetics, pleural fluid mechanics, and vascular perfusion.",
          "No ribs, intercostals, or blood supply.", svg, "Bell jar breathing model limitations"),
        T("Does the bell jar model illustrate exhalation accurately?",
          "Yes, when the rubber sheet is released upward, jar volume decreases, pressure rises, and the elastic balloons deflate via recoil",
          ["No, the rubber balloons explode when the sheet is released", "No, air remains trapped forever inside the glass jar", "No, the glass jar melts during forced exhalation"],
          "Releasing the rubber sheet demonstrates passive elastic deflation driven by volume reduction.",
          "Deflation via elastic recoil when volume decreases.", svg, "Bell jar breathing model limitations"),
    ]
    it = pick(seed, v)
    return finish(seed, 23, S23, it, "diagram_interpretation", ["bell_jar_model_limitations_error", "intercostal_absence_in_model"])


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the approximate percentage composition of **Oxygen ($O_2$)** and **Carbon Dioxide ($CO_2$)** in normal inhaled atmospheric air versus exhaled air?",
          "Inhaled: ~21% $O_2$ and ~0.04% $CO_2$; Exhaled: ~16% $O_2$ and ~4.0% $CO_2$",
          [
              "Inhaled: 100% $O_2$ and 0% $CO_2$; Exhaled: 0% $O_2$ and 100% $CO_2$",
              "Inhaled: 50% $O_2$ and 50% $CO_2$; Exhaled: 10% $O_2$ and 90% $CO_2$",
              "Inhaled: 0.04% $O_2$ and 21% $CO_2$; Exhaled: 4% $O_2$ and 16% $CO_2$",
          ],
          "Inhaled air has 21% O2 and 0.04% CO2; exhaled air retains ~16% O2 while CO2 increases ~100-fold to ~4% due to cellular respiration.",
          "Inhaled 21% O2, 0.04% CO2 vs Exhaled 16% O2, 4% CO2."),
        T("Why does exhaled air contain significant residual oxygen (~16%) rather than 0% oxygen?",
          "Humans only extract about a quarter (~4-5%) of the inhaled oxygen during a single normal resting tidal breath, providing sufficient oxygen for CPR rescue breathing",
          ["Because human lungs cannot absorb any oxygen", "Because oxygen turns into nitrogen in the blood", "Because red blood cells repel oxygen"],
          "Only a fraction of inhaled oxygen diffuses into blood per breath, leaving ~16% O2 in exhaled air—enabling life-saving expired-air resuscitation (CPR).",
          "Only 4-5% O2 extracted per breath."),
        T("What happens to the **Nitrogen ($N_2$)** percentage in inhaled air (~78%) when it is exhaled?",
          "It remains essentially unchanged at ~78% because nitrogen is not metabolised or utilized by human cells",
          ["It drops to 0% because the body converts it into protein", "It increases to 99%", "It turns into carbon dioxide"],
          "Nitrogen is physiologically inert in mammalian gas exchange; inhaled and exhaled nitrogen fractions are virtually identical.",
          "Nitrogen is unchanged at ~78%."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "concept_explanation", ["gas_composition_percentages_error", "exhaled_air_oxygen_residual_cpr"])


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["mouth", "flask_a", "flask_b", "milky"])
    svg = limewater_test_svg(letters, r)
    v = [
        T(f"In the two-flask apparatus at pointer **{letters['mouth']}**, breathing in and out through the mouthpiece causes inhaled air to bubble through Flask A and exhaled air through Flask B. What chemical change occurs in Flask B at pointer **{letters['milky']}**?",
          "The clear limewater ($Ca(OH)_2$) rapidly turns cloudy / milky due to precipitation of insoluble calcium carbonate ($CaCO_3$)",
          ["The limewater turns bright purple", "The liquid evaporates instantly into oxygen", "The liquid turns into pure alcohol"],
          "Exhaled air containing ~4% CO2 reacts with calcium hydroxide limewater: $CO_2 + Ca(OH)_2 \\rightarrow CaCO_3\\downarrow + H_2O$.",
          "Limewater turns milky with CO2.", svg, "Limewater CO2 investigation diagram"),
        T(f"Why does the limewater in Flask A (pointer **{letters['flask_a']}**) remain virtually clear during the same experiment?",
          "Inhaled atmospheric air contains only ~0.04% carbon dioxide, which is insufficient to form an immediate visible precipitate of calcium carbonate",
          ["Flask A does not contain real limewater", "Inhaled air contains zero carbon dioxide", "Atmospheric air destroys calcium"],
          "Low atmospheric CO2 (0.04%) produces negligible calcium carbonate precipitate over typical test durations.",
          "Low CO2 in inhaled air keeps limewater clear.", svg, "Limewater CO2 investigation diagram"),
        T("What is the scientific conclusion established by this two-flask investigation?",
          "Exhaled air contains a substantially higher concentration of carbon dioxide than inhaled atmospheric air, proving that CO2 is produced by cellular respiration",
          ["Inhaled atmospheric air contains much higher CO2 than exhaled air", "Human lungs synthesize and exhale pure oxygen gas", "Clear limewater spontaneously produces carbon dioxide"],
          "The rapid clouding of Flask B proves that human metabolic respiration enriches exhaled air with carbon dioxide byproduct.",
          "Exhaled air has higher CO2 concentration.", svg, "Limewater CO2 investigation diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 25, S25, it, "diagram_interpretation", ["limewater_test_chemical_reaction", "inhaled_vs_exhaled_co2_difference"])


BUILDERS_01_25 = {
    f"{i:02d}_{slug}": fn
    for i, (slug, fn) in enumerate(
        [
            (S01, builder_01), (S02, builder_02), (S03, builder_03), (S04, builder_04), (S05, builder_05),
            (S06, builder_06), (S07, builder_07), (S08, builder_08), (S09, builder_09), (S10, builder_10),
            (S11, builder_11), (S12, builder_12), (S13, builder_13), (S14, builder_14), (S15, builder_15),
            (S16, builder_16), (S17, builder_17), (S18, builder_18), (S19, builder_19), (S20, builder_20),
            (S21, builder_21), (S22, builder_22), (S23, builder_23), (S24, builder_24), (S25, builder_25),
        ],
        1,
    )
}
