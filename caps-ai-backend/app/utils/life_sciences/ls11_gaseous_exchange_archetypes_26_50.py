"""Grade 11 Life Sciences: Gaseous Exchange Subskills 26-50.

Discrete semantic subskill builders 26 to 50 covering internal vs external gas exchange,
oxygen and carbon dioxide blood transport, breathing negative feedback homeostasis,
exercise physiology, altitude acclimatisation, spirometry volumes, respiratory diseases,
tobacco smoke toxicology, CPR resuscitation, and diagnostic autopsies.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_gaseous_exchange_common import (
    ALVEOLUS_DATA,
    T,
    breathing_homeostasis_loop_svg,
    build_curated_plate_question,
    finish,
    num_wrong,
    pick,
    pick_letters,
    spirometer_trace_svg,
)

S26 = "internal_versus_external_gaseous_exchange_diffusion_gradients"
S27 = "oxygen_transport_in_blood_oxyhaemoglobin_reversible_binding"
S28 = "oxygen_dissociation_curve_saturation_and_tissue_unloading"
S29 = "carbon_dioxide_transport_bicarbonate_ions_carbonic_anhydrase"
S30 = "carbon_dioxide_transport_carbaminohaemoglobin_and_dissolved_gas"
S31 = "carbonic_acid_dissociation_and_chloride_shift_hamburger_phenomenon"
S32 = "homeostatic_control_of_breathing_chemoreceptors_medulla_oblongata"
S33 = "carotid_and_aortic_bodies_phrenic_nerve_hyperventilation_loop"
S34 = "negative_feedback_loop_elevated_pco2_respiratory_acidosis"
S35 = "effect_of_vigorous_physical_exercise_on_breathing_and_pulse_rate"
S36 = "altitude_gaseous_exchange_hypoxia_and_atmospheric_pressure_drop"
S37 = "altitude_acclimatisation_erythropoietin_epo_and_haematocrit"
S38 = "spirometer_trace_analysis_tidal_volume_vital_capacity"
S39 = "inspiratory_reserve_volume_expiratory_reserve_volume_calculation"
S40 = "residual_volume_prevention_of_alveolar_atelectasis_collapse"
S41 = "emphysema_pathology_alveolar_septa_destruction_surface_area_loss"
S42 = "chronic_bronchitis_pathology_cilia_destruction_mucus_hypersecretion"
S43 = "asthma_pathophysiology_bronchospasm_wheezing_bronchodilators"
S44 = "lung_cancer_etiology_carcinogenic_tar_bronchial_epithelial_mitosis"
S45 = "tuberculosis_mycobacterium_pathogenesis_tubercles_haemoptysis"
S46 = "effects_of_tobacco_smoke_nicotine_tar_carbon_monoxide"
S47 = "carbon_monoxide_poisoning_carboxyhaemoglobin_affinity"
S48 = "cardiopulmonary_resuscitation_cpr_and_artificial_ventilation"
S49 = "first_aid_choking_heimlich_manoeuvre_diaphragmatic_thrust"
S50 = "diagnostic_misconception_autopsy_breathing_vs_respiration_co2_control"


# --------------------------------------------------------------------------- Builders 26-30
def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "o2_diffusion"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Which pathway designated by **Pin {target_pin}** illustrates the downhill diffusion of oxygen from alveolar gas into capillary blood during external gaseous exchange?",
    )
    return finish(seed, 26, S26, plate_q, "plate_identification", ["internal_external_gas_exchange_swap", "tissue_diffusion_gradient_direction"])


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "red_blood_cell"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Identify the cellular element designated by **Pin {target_pin}** that transports >98% of oxygen reversibly bound as oxyhaemoglobin.",
    )
    return finish(seed, 27, S27, plate_q, "plate_identification", ["oxygen_transport_percentages_error", "haemoglobin_capacity_enhancement"])


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "red_blood_cell"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Which blood component designated by **Pin {target_pin}** exhibits a sigmoidal dissociation curve enabling rapid oxygen unloading in working tissues?",
    )
    return finish(seed, 28, S28, plate_q, "plate_identification", ["bohr_effect_direction_error", "venous_oxygen_reserve_misconception"])


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "red_blood_cell"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="In which cellular element designated by **Pin {target_pin}** does the enzyme carbonic anhydrase convert dissolved CO2 into carbonic acid and bicarbonate ions?",
    )
    return finish(seed, 29, S29, plate_q, "plate_identification", ["co2_transport_percentages_error", "carbonic_anhydrase_catalysis_role"])


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "co2_diffusion"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Which vector designated by **Pin {target_pin}** represents the elimination of carbon dioxide gas diffusing out of pulmonary blood into the alveolar air space?",
    )
    return finish(seed, 30, S30, plate_q, "plate_identification", ["carbaminohaemoglobin_binding_site_error", "co2_release_in_lungs_mechanism"])


# --------------------------------------------------------------------------- Builders 31-35
def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "red_blood_cell"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Across the membrane of the cell indicated by **Pin {target_pin}**, chloride ions enter as bicarbonate ions exit to preserve electrical neutrality (the Chloride Shift).",
    )
    return finish(seed, 31, S31, plate_q, "plate_identification", ["chloride_shift_mechanism_error", "haemoglobin_buffering_role_confusion"])


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["stimulus", "receptor", "nerve", "response", "normal"])
    svg = breathing_homeostasis_loop_svg(letters, r)
    v = [
        T(f"In the breathing control loop, what is the primary physiological stimulus detected by central chemoreceptors in the **medulla oblongata** at pointer **{letters['stimulus']}**?",
          "An increase in carbon dioxide concentration (elevated $pCO_2$) and the resulting decrease in cerebrospinal fluid pH (elevated $H^+$ / acidosis)",
          ["A severe drop in blood glucose levels", "A decrease in nitrogen gas pressure", "An increase in blood body temperature"],
          "Central respiratory chemoreceptors respond primarily to hypercapnia ($CO_2$) and acidosis ($H^+$), not low oxygen.",
          "Elevated CO2 and acidosis.", svg, "Breathing homeostatic control loop"),
        T(f"Which brainstem structure houses the central respiratory rhythm center and chemoreceptors indicated at pointer **{letters['receptor']}**?",
          "The **medulla oblongata** (working in coordination with the pons)",
          ["The cerebellum", "The cerebrum", "The hypothalamus"],
          "The dorsal and ventral respiratory groups in the medulla oblongata generate basal respiratory rhythmicity and detect hypercapnia.",
          "Medulla oblongata respiratory center.", svg, "Breathing homeostatic control loop"),
        T("Why is the human respiratory center far more sensitive to changes in arterial **carbon dioxide ($pCO_2$)** than to changes in arterial oxygen ($pO_2$)?",
          "Small increases in $CO_2$ rapidly cross the blood-brain barrier and lower pH, whereas arterial $pO_2$ must drop dangerously below 60 mmHg before peripheral chemoreceptors trigger ventilation",
          ["Because human cells do not need oxygen", "Because carbon dioxide is stored as a dissolved gas inside the brain ventricles", "Because the medulla contains pure oxygen"],
          "Carbon dioxide is the primary chemical driver of human ventilation under normal physiological conditions.",
          "CO2 is the primary respiratory driver.", svg, "Breathing homeostatic control loop"),
    ]
    it = pick(seed, v)
    return finish(seed, 32, S32, it, "diagram_interpretation", ["central_chemoreceptor_stimulus_error", "co2_vs_o2_sensitivity_misconception"])


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["stimulus", "receptor", "nerve", "response", "normal"])
    svg = breathing_homeostasis_loop_svg(letters, r)
    v = [
        T(f"Where are the **peripheral chemoreceptors** located that detect arterial blood chemistry at pointer **{letters['receptor']}**?",
          "In the **carotid bodies** (at the bifurcation of the common carotid arteries) and **aortic bodies** (in the aortic arch)",
          ["Inside the nasal turbinates", "Inside the alveolar epithelial cells", "In the skeletal muscles of the legs"],
          "Carotid and aortic glomus cell clusters monitor arterial $pCO_2$, $pH$, and severe hypoxaemia ($pO_2 < 60$ mmHg).",
          "Carotid and aortic bodies.", svg, "Breathing homeostatic control loop"),
        T(f"Which cranial and autonomic nerves (pointer **{letters['nerve']}**) transmit sensory signals from peripheral chemoreceptors to the medulla, and motor signals to the diaphragm?",
          "Sensory: Glossopharyngeal (IX) and Vagus (X) nerves; Motor: **Phrenic nerves** (to diaphragm) and **intercostal nerves**",
          ["Optic and auditory nerves", "Sciatic and femoral nerves", "Facial and olfactory nerves"],
          "Glossopharyngeal/vagus nerves carry afferent input; phrenic nerves (C3-C5) and thoracic intercostal nerves deliver efferent drive.",
          "Phrenic and intercostal motor nerves.", svg, "Breathing homeostatic control loop"),
        T(f"What homeostatic effector response occurs at pointer **{letters['response']}** to restore elevated blood $CO_2$ back to normal?",
          "Hyperventilation: an increase in both the rate (frequency) and depth (tidal volume) of breathing to expel excess carbon dioxide",
          ["Hypoventilation: holding the breath until unconscious", "Decreasing cardiac heart rate down to zero beats", "Halting all alveolar and tissue gas exchange"],
          "Increased minute ventilation accelerates pulmonary $CO_2$ clearance, blowing off excess carbonic acid.",
          "Hyperventilation expels excess CO2.", svg, "Breathing homeostatic control loop"),
    ]
    it = pick(seed, v)
    return finish(seed, 33, S33, it, "diagram_interpretation", ["peripheral_chemoreceptor_location_error", "phrenic_nerve_target_muscle"])


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["stimulus", "receptor", "nerve", "response", "normal"])
    svg = breathing_homeostasis_loop_svg(letters, r)
    v = [
        T(f"Why is the homeostatic regulation of breathing at pointer **{letters['normal']}** classified as a **negative feedback mechanism**?",
          "Because the physiological response (hyperventilation expelling $CO_2$) reverses and counteracts the initial stimulus (elevated $pCO_2$), restoring blood pH to 7.40",
          ["Because hyperventilation harms the human body", "Because it causes blood carbon dioxide to increase indefinitely", "Because it operates only when breathing stops"],
          "Negative feedback opposes the original perturbing stimulus to maintain internal stability.",
          "Response reverses stimulus to restore set-point.", svg, "Breathing homeostatic control loop"),
        T("What acute clinical hazard can occur if a swimmer deliberately **hyperventilates** (takes multiple rapid deep breaths) before swimming underwater?",
          "Hyperventilation blows off $CO_2$ without adding extra oxygen; during the dive, oxygen drops to fatal blackout levels before rising $CO_2$ can trigger the urge to breathe (shallow water blackout)",
          ["The swimmer's lungs inflate with water instantly", "The swimmer converts into a fish", "The swimmer's red blood cells explode"],
          "Depleting carbon dioxide suppresses the medullary respiratory drive, causing hypoxic loss of consciousness underwater before hypercapnia triggers breathing.",
          "Shallow water blackout from hypocapnia.", svg, "Breathing homeostatic control loop"),
        T("What is **respiratory acidosis**, and how does healthy lungs correct it?",
          "A drop in blood pH below 7.35 caused by $CO_2$ retention (hypoventilation); corrected by hyperventilation to blow off excess $CO_2$",
          ["A sharp rise in blood pH caused by drinking citrus juice", "A bacterial infection of the renal tubules in the kidneys", "A complete loss of hydrochloric acid in the stomach"],
          "Carbon dioxide retention generates carbonic acid ($H_2CO_3$); rapid pulmonary exhalation shifts equilibrium to eliminate acid.",
          "CO2 retention causes acidosis, corrected by hyperventilation.", svg, "Breathing homeostatic control loop"),
    ]
    it = pick(seed, v)
    return finish(seed, 34, S34, it, "diagram_interpretation", ["shallow_water_blackout_mechanism", "respiratory_acidosis_definition"])


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("During vigorous physical exercise (e.g. running an 800m sprint), why do both **breathing rate** and **pulse rate (heart rate)** increase dramatically?",
          "Accelerated cellular respiration in active skeletal muscles consumes oxygen rapidly and produces large amounts of $CO_2$ and lactic acid, demanding rapid gas exchange and cardiac output",
          ["Exercise causes lungs to shrink in size", "Muscles produce pure nitrogen gas that must be pumped", "Body temperature drops to freezing point"],
          "Exercising muscle fibers require elevated oxygen delivery and rapid clearance of metabolic $CO_2$ and heat.",
          "Increased metabolic demand for oxygen and CO2 clearance."),
        T("How does the sympathetic nervous system coordinate the cardiorespiratory response during strenuous exercise?",
          "It stimulates the cardiac sinoatrial (SA) node to increase heart rate and stroke volume, dilates bronchiole smooth muscle, and increases ventilation frequency",
          ["It slows heart rate to resting levels", "It constricts the trachea completely", "It halts blood flow to skeletal muscles"],
          "Sympathetic catecholamines (adrenaline/noradrenaline) maximize cardiac output and ventilatory conductance.",
          "Sympathetic stimulation elevates heart and breathing rates."),
        T("Why does breathing rate remain elevated for several minutes AFTER strenuous exercise has stopped (**oxygen debt / EPOC**)?",
          "Excess post-exercise oxygen is required to metabolise accumulated lactic acid in the liver, replenish ATP/creatine phosphate stores, and re-saturate myoglobin",
          ["Because the respiratory brain centre forgets how to slow down after", "Because the alveoli have no atmospheric oxygen left inside", "Because the heart has stopped beating during exercise"],
          "Oxygen debt (EPOC) reflects the metabolic cost of hepatic gluconeogenesis from lactate and phosphagen re-synthesis.",
          "Oxygen debt to clear lactic acid and restore ATP."),
    ]
    return finish(seed, 35, S35, pick(seed, v), "concept_explanation", ["exercise_respiratory_response_cause", "oxygen_debt_epoc_explanation"])


# --------------------------------------------------------------------------- Builders 36-40
def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is gaseous exchange significantly more difficult at **high altitudes** (e.g. in the Drakensberg mountains or Mount Everest) than at sea level?",
          "Although the percentage of oxygen in air remains constant at ~21%, atmospheric pressure drops dramatically, resulting in a much lower partial pressure of oxygen ($pO_2$) and a shallow diffusion gradient",
          [
              "Air at high altitude contains 0% oxygen gas",
              "Air at high altitude contains 99% carbon dioxide",
              "Gravity is too strong for red blood cells to move",
          ],
          "Dalton's law dictates that lower barometric pressure reduces ambient $pO_2$ from 160 mmHg at sea level to < 50 mmHg at extreme altitude, flattening the alveolar diffusion gradient.",
          "Lower atmospheric pressure lowers oxygen partial pressure."),
        T("What acute physiological symptoms characterize **acute mountain sickness (altitude sickness)** upon rapid ascent to high elevation?",
          "Headache, nausea, dizziness, fatigue, shortness of breath, and peripheral oedema due to cerebral and arterial hypoxia",
          ["Instant paralysis of all muscles", "Immediate blindness and deafness", "Permanent conversion of hair to white"],
          "Hypobaric hypoxia induces cerebral vasodilation, hyperventilation-induced respiratory alkalosis, and impaired sleep.",
          "Hypoxia causes headache, nausea, and breathlessness."),
        T("Why does rapid ascent to altitudes above 4,000 meters carry a risk of life-threatening High Altitude Pulmonary Oedema (HAPO / HAPE)?",
          "Severe alveolar hypoxia induces intense uneven pulmonary vasoconstriction, raising pulmonary capillary pressure and leaking fluid into alveolar lumens",
          ["The spongy lungs freeze into solid crystalline ice", "Low atmospheric air pressure crushes the ribcage inward", "Circulating red blood cells dissolve completely in blood plasma"],
          "Hypoxic pulmonary vasoconstriction elevates pulmonary arterial pressure, causing capillary stress failure and alveolar flooding.",
          "Hypoxic vasoconstriction causes fluid leakage into alveoli."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["altitude_hypoxia_cause_error", "high_altitude_pulmonary_oedema"])


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary endocrine hormone released during long-term **altitude acclimatisation**, and which organ synthesizes it?",
          "**Erythropoietin (EPO)**, synthesized and secreted by peritubular capillary cells in the **kidneys** in response to sustained hypoxia",
          ["Insulin, secreted by the pancreas", "Pepsin, secreted by the stomach", "Glucagon, secreted by the liver"],
          "Renal hypoxia triggers hypoxia-inducible factor (HIF-1alpha), stimulating transcription and secretion of erythropoietin.",
          "Erythropoietin (EPO) secreted by kidneys."),
        T("What physiological change in the blood is stimulated by **erythropoietin (EPO)** during several weeks of high-altitude training?",
          "It stimulates haematopoietic stem cells in red bone marrow to increase **red blood cell production (erythropoiesis)**, raising haematocrit and blood oxygen-carrying capacity",
          ["It destroys all red blood cells to thin the blood", "It converts white blood cells into platelets", "It stops the bone marrow from functioning"],
          "Increased erythrocyte mass elevates blood haemoglobin concentration, compensating for low ambient oxygen tension.",
          "Increased red blood cell count and haematocrit."),
        T("Why do elite endurance athletes often undergo 'altitude training' or live in altitude simulation chambers before competing in endurance marathons?",
          "To naturally stimulate endogenous EPO secretion and expand total red blood cell volume, enhancing aerobic endurance and $VO_2$ max at sea level",
          ["To make their skeletal long bones much heavier and far denser", "To shrink their total pulmonary lung volume", "To eliminate all eccrine sweat glands from skin"],
          "Elevated haematocrit enhances muscular oxygen delivery during prolonged aerobic competition.",
          "Elevated RBC count enhances endurance performance."),
    ]
    return finish(seed, 37, S37, pick(seed, v), "concept_explanation", ["erythropoietin_organ_and_role", "altitude_training_endurance_benefit"])


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["tv", "irv", "erv", "rv"])
    svg = spirometer_trace_svg(letters, r)
    v = [
        T(f"In the spirometer volume trace, pointer **{letters['tv']}** indicates the volume of air moved into and out of the lungs during a single normal, quiet resting breath. What is this volume called, and what is its typical adult value?",
          "**Tidal Volume (TV)**; approximately 500 mL",
          ["Vital Capacity (VC); approximately 5000 mL", "Residual Volume (RV); approximately 1200 mL", "Inspiratory Reserve Volume; approximately 3000 mL"],
          "Tidal volume is the resting ventilatory excursion, typically ~500 mL in a healthy 70 kg adult.",
          "Normal quiet resting breath volume (~500 mL).", svg, "Spirometer lung volume trace"),
        T(f"What lung capacity represents the maximum total volume of air that can be forcefully exhaled following a maximal, deepest inhalation?",
          "**Vital Capacity (VC)**, calculated as $\\text{VC} = \\text{TV} + \\text{IRV} + \\text{ERV}$ (~4500 to 5000 mL)",
          ["Total Lung Capacity", "Residual Volume", "Tidal Volume"],
          "Vital capacity measures maximum usable ventilatory reserve: tidal plus inspiratory and expiratory reserves.",
          "Vital Capacity = TV + IRV + ERV.", svg, "Spirometer lung volume trace"),
        T(f"Why can **Residual Volume (RV)** at pointer **{letters['rv']}** NEVER be measured directly using a simple spirometer?",
          "Residual volume is the air that remains trapped in the lungs even after a maximal, forced exhalation; it cannot be exhaled into the spirometer bell",
          ["Because residual volume contains zero gas molecules inside alveoli", "Because spirometers only measure water", "Because residual volume is liquid blood"],
          "A spirometer only records moved air volumes; measuring static residual volume requires helium dilution or body plethysmography.",
          "Cannot exhale residual volume into spirometer.", svg, "Spirometer lung volume trace"),
    ]
    it = pick(seed, v)
    return finish(seed, 38, S38, it, "diagram_interpretation", ["tidal_volume_definition_error", "vital_capacity_formula_confusion"])


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["tv", "irv", "erv", "rv"])
    svg = spirometer_trace_svg(letters, r)
    tv = 500
    irv = r.randint(2800, 3200)
    erv = r.randint(1000, 1200)
    rv = 1200
    vc = tv + irv + erv
    tlc = vc + rv
    fmt = lambda x: f"{int(x)} mL"

    v = [
        T(f"A spirometry assessment recorded Tidal Volume = {tv} mL, Inspiratory Reserve Volume = {irv} mL, and Expiratory Reserve Volume = {erv} mL. What is the patient's calculated **Vital Capacity (VC)**?",
          fmt(vc),
          num_wrong(vc, [irv + erv, tv + irv, tlc, vc - tv], fmt),
          f"Vital Capacity = TV + IRV + ERV = {tv} + {irv} + {erv} = {vc} mL.",
          "Add Tidal Volume, Inspiratory Reserve Volume, and Expiratory Reserve Volume.", svg, "Spirometer trace with volume calculations"),
        T(f"If the patient's measured Residual Volume is {rv} mL and Vital Capacity is {vc} mL, what is their calculated **Total Lung Capacity (TLC)**?",
          fmt(tlc),
          num_wrong(tlc, [vc, tlc - tv, vc - rv, irv + erv], fmt),
          f"Total Lung Capacity = Vital Capacity + Residual Volume = {vc} + {rv} = {tlc} mL.",
          "Add Vital Capacity and Residual Volume.", svg, "Spirometer trace with volume calculations"),
        T(f"Pointer **{letters['irv']}** represents the extra volume of air that can be inspired over and above normal tidal breathing. What is this volume called?",
          "**Inspiratory Reserve Volume (IRV)** (~3000 mL)",
          ["Expiratory Reserve Volume", "Residual Volume", "Tidal Volume"],
          "IRV represents the deep inspiratory capacity mobilized during aerobic exertion.",
          "Extra air inhaled beyond tidal volume.", svg, "Spirometer trace with volume calculations"),
    ]
    it = pick(seed, v)
    return finish(seed, 39, S39, it, "graph_data_analysis", ["spirometry_volume_calculation_error", "irv_erv_distinction_error"])


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["tv", "irv", "erv", "rv"])
    svg = spirometer_trace_svg(letters, r)
    v = [
        T(f"Why is the presence of **Residual Volume (RV)** at pointer **{letters['rv']}** (~1200 mL) indispensable for human survival?",
          "It keeps the alveoli continuously inflated and prevents alveolar walls from adhering together (atelectasis / collapse), while providing continuous gas exchange between breaths",
          ["It stores food for the heart", "It stops the ribs from breaking", "It produces saliva for the mouth"],
          "Without residual volume, alveoli would collapse completely at end-expiration, requiring enormous muscular pressures to re-inflate collapsed surfaces.",
          "Prevents alveolar collapse and maintains continuous gas exchange.", svg, "Spirometer lung volumes diagram"),
        T("What would happen to pulmonary blood oxygen levels between successive breaths if the lungs emptied completely (Residual Volume = 0 mL)?",
          "Blood oxygen saturation would fluctuate wildly between 100% during inhalation and near 0% during exhalation, disrupting organ perfusion",
          ["Blood oxygen would remain perfectly constant", "The heart would beat 10 times faster", "Oxygen would turn into water"],
          "Residual volume provides an alveolar gas reservoir that buffers arterial blood against cyclic ventilatory swings in oxygen and carbon dioxide.",
          "Buffers arterial blood from wild gas swings.", svg, "Spirometer lung volumes diagram"),
        T("What physiological change occurs to Residual Volume in elderly patients or patients with advanced **emphysema**?",
          "Residual volume increases substantially due to loss of alveolar elastic recoil, causing air trapping and a barrel-shaped chest",
          ["Residual volume drops to absolute zero on exhalation", "Residual volume turns into solid bone tissue", "Residual volume is exhaled as liquid water"],
          "Loss of elastic recoil allows airways to collapse prematurely during expiration, trapping stale air and expanding residual volume.",
          "Air trapping increases residual volume in emphysema.", svg, "Spirometer lung volumes diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 40, S40, it, "diagram_interpretation", ["residual_volume_purpose_error", "air_trapping_in_emphysema"])


# --------------------------------------------------------------------------- Builders 41-45
def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "alveolar_lumen"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="In a patient suffering from emphysema, breakdown of the delicate septal walls around **Pin {target_pin}** causes alveolar coalescence and loss of respiratory surface area.",
    )
    return finish(seed, 41, S41, plate_q, "plate_identification", ["emphysema_pathology_confusion", "elastic_recoil_loss_in_emphysema"])


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary pathological feature of **chronic bronchitis**?",
          "Chronic inflammation of the bronchial lining, hypertrophy of mucus-secreting goblet cells, destruction of ciliated epithelium, and persistent productive cough for at least 3 months per year",
          [
              "Destruction of alveolar septa without any mucus production",
              "A malignant cancerous tumor in the pleura",
              "A genetic absence of the epiglottis",
          ],
          "Chronic irritation triggers goblet cell hyperplasia and submucosal gland hypertrophy, obstructing airways with thick tenacious mucus.",
          "Inflammation, excess mucus, and damaged cilia."),
        T("Why are individuals with chronic bronchitis highly susceptible to recurrent, severe bacterial chest infections?",
          "Loss of functional cilia impairs the mucociliary escalator, allowing stagnant, bacteria-rich mucus to pool in the lower bronchi",
          ["Their red blood cells cannot bind oxygen", "Their stomach acid enters their blood", "Their bone marrow stops producing antibodies"],
          "Impaired clearance creates a warm, nutrient-rich incubator for opportunistic respiratory pathogens like *Streptococcus pneumoniae*.",
          "Stagnant mucus pools without ciliary clearance."),
        T("How does chronic bronchitis clinically differ from asthma?",
          "Chronic bronchitis involves permanent structural mucosal damage and continuous productive phlegm cough, whereas asthma involves reversible episodic bronchospasm triggered by allergens or cold air",
          ["Chronic bronchitis is cured permanently by daily insulin injections", "Asthma occurs exclusively in elderly long-term cigarette smokers", "There is zero clinical or pathological difference between these two lung conditions"],
          "Asthma is characterized by reversible airway hyperresponsiveness; chronic bronchitis features irreversible mucus gland hyperplasia.",
          "Permanent structural mucus damage vs reversible bronchospasm."),
    ]
    return finish(seed, 42, S42, pick(seed, v), "concept_explanation", ["bronchitis_vs_asthma_distinction", "mucociliary_escalator_damage_infection"])


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **asthma** as a chronic non-communicable respiratory condition?",
          "A chronic inflammatory disease of the airways characterized by hyperreactive bronchiole smooth muscle spasm, mucosal oedema, and thick mucus hypersecretion in response to triggers",
          [
              "An airborne bacterial infection of the alveoli causing cavities",
              "A breakdown of alveolar walls due to cigarette tar",
              "An inherited mutation preventing red blood cells from carrying oxygen",
          ],
          "Asthma features chronic eosinophilic airway inflammation and episodic, reversible bronchoconstriction.",
          "Hyperreactive airway inflammation and bronchospasm."),
        T("Which environmental factors commonly act as acute **triggers** for an asthma attack in sensitive individuals?",
          "Airborne allergens (pollen, house dust mite faeces, animal dander), cold dry air, tobacco smoke, respiratory viral infections, and vigorous exercise",
          ["Eating cooked rice", "Drinking pure water", "Sleeping 8 hours at night"],
          "Inhaled aeroallergens trigger mast cell degranulation, releasing histamine and leukotrienes that provoke acute bronchospasm.",
          "Pollen, dust mites, cold air, smoke."),
        T("Why do asthma patients experience a high-pitched **wheezing sound** primarily during exhalation?",
          "Air is forced at high velocity through severely narrowed, spastic bronchiolar lumens, creating turbulent acoustic vibration",
          ["Laryngeal vocal cords are vibrating inside the lungs", "Molar teeth are grinding rapidly against the tongue", "Inhaled air is leaking through the pleural cavity"],
          "Expiratory intrathoracic pressure narrows compromised airways further, generating classical expiratory musical wheezes.",
          "Turbulent air through narrowed bronchioles."),
    ]
    return finish(seed, 43, S43, pick(seed, v), "concept_explanation", ["asthma_triggers_and_pathology", "wheezing_mechanism_explanation"])


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary pathological mechanism of **lung cancer**?",
          "Uncontrolled, abnormal mitotic cell division originating in the bronchial epithelial lining, forming malignant tumors that invade lung tissue and metastasise",
          [
              "A bacterial infection that dissolves the ribcage",
              "A loss of elastic recoil in alveolar walls",
              "A lack of surfactant leading to lung collapse",
          ],
          "Bronchogenic carcinoma arises from carcinogen-induced somatic DNA mutations causing autonomous clonal epithelial proliferation.",
          "Malignant epithelial mitosis forming tumors."),
        T("Which chemical constituent of cigarette smoke is the direct chemical mutagen and carcinogen responsible for triggering lung cancer?",
          "**Tar** (a complex mixture containing polycyclic aromatic hydrocarbons and nitrosamines that mutate DNA tumor-suppressor genes like p53)",
          ["Pure water vapour", "Carbon dioxide gas", "Vitamin C"],
          "Tobacco tar contains potent chemical carcinogens that form DNA adducts and inactivate critical tumor-suppressor pathways.",
          "Tar containing chemical mutagens and carcinogens."),
        T("Why is lung cancer often diagnosed at an advanced, incurable stage in many patients?",
          "Early stages are largely asymptomatic because lung parenchyma lacks pain receptors; symptoms like haemoptysis (coughing blood) appear only after large tumor invasion",
          ["Because malignant lung cancer takes over 200 years to develop slowly", "Because clinical doctors have no chest x-ray imaging machines", "Because malignant tumors only grow inside enamel of teeth"],
          "Insidious silent progression without early sensory warnings leads to late diagnosis after lymph node or distant metastasis.",
          "Lack of pain receptors delays early diagnosis."),
    ]
    return finish(seed, 44, S44, pick(seed, v), "concept_explanation", ["lung_cancer_carcinogen_tar", "asymptomatic_early_progression_reason"])


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the causative microbiological agent of **tuberculosis (TB)**?",
          "The bacterium ***Mycobacterium tuberculosis*** (an acid-fast aerobic bacillus)",
          ["Influenza A virus", "Human Immunodeficiency Virus (HIV)", "The protozoan *Plasmodium falciparum*"],
          "Tuberculosis is a bacterial infectious disease caused by *Mycobacterium tuberculosis*, transmitted via infectious aerosol droplets.",
          "Bacterium Mycobacterium tuberculosis."),
        T("What are the classic clinical signs and symptoms of pulmonary tuberculosis?",
          "Persistent productive cough lasting >2 weeks, coughing up blood (**haemoptysis**), drenching night sweats, fever, chest pain, and unexplained progressive weight loss",
          ["Extreme obesity and rapid weight gain", "Loss of all teeth within 2 days", "Sudden increase in body height"],
          "Chronic mycobacterial granulomas (tubercles) caseate and cavitate, eroding bronchial vessels to cause haemoptysis and systemic wasting.",
          "Persistent cough, haemoptysis, night sweats, weight loss."),
        T("Why is the completion of the full 6-month antibiotic regimen (Directly Observed Treatment, Short-course / DOTS) essential in tuberculosis management?",
          "Prematurely stopping antibiotics allows partially resistant bacteria to survive, mutate, and evolve into lethal Multi-Drug Resistant TB (MDR-TB)",
          ["Because the antibiotic medicine turns into food after 6 months", "Because the patient would become severely allergic to clean water", "Because Mycobacterium tuberculosis bacteria sleep for 5 months"],
          "Incomplete adherence selects for drug-resistant mycobacterial strains, driving the emergence of MDR-TB and XDR-TB strains.",
          "Full course prevents multi-drug resistant TB."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["tuberculosis_causative_agent", "tb_treatment_adherence_mdr_prevention"])


# --------------------------------------------------------------------------- Builders 46-50
def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are the three most harmful primary toxic components present in **tobacco smoke**, and what are their specific physiological effects?",
          "1. **Nicotine** (addictive stimulant raising heart rate and blood pressure); 2. **Tar** (carcinogenic residue that paralyzes cilia and triggers cancer); 3. **Carbon monoxide** (binds haemoglobin, reducing oxygen transport)",
          [
              "1. Glucose; 2. Vitamin C; 3. Pure oxygen",
              "1. Water vapour; 2. Nitrogen gas; 3. Carbonic acid",
              "1. Saliva; 2. Bile salts; 3. Insulin",
          ],
          "Nicotine induces cardiovascular strain and dependence; tar paralyses cilia and causes malignancy; carbon monoxide induces systemic hypoxia.",
          "Nicotine, tar, and carbon monoxide."),
        T("How does the **nicotine** in cigarette smoke promote cardiovascular disease and hypertension?",
          "It stimulates the release of adrenaline, causing peripheral vasoconstriction, elevated heart rate, and increased risk of arterial thrombosis",
          ["It dissolves coronary blood vessels", "It converts blood into bone", "It lowers blood pressure to zero"],
          "Nicotine activates sympathetic nicotinic acetylcholine receptors, driving vasoconstriction and accelerating atherosclerosis.",
          "Vasoconstriction and elevated blood pressure."),
        T("What is the harmful respiratory impact of the sticky black **tar** in tobacco smoke on the bronchi?",
          "It condenses in bronchioles and paralyzes cilia, destroying the mucociliary escalator and delivering concentrated chemical carcinogens to epithelial cell nuclei",
          ["It cools inhaled atmospheric air down to 0 °C before alveoli", "It chemically converts inhaled nitrogen air into pure oxygen", "It strengthens and thickens the C-shaped tracheal cartilage rings"],
          "Tar accumulation causes ciliary necrosis, chronic mucus hypersecretion, and malignant transformation of bronchial basal cells.",
          "Paralyzes cilia and delivers carcinogens."),
    ]
    return finish(seed, 46, S46, pick(seed, v), "concept_explanation", ["tobacco_smoke_three_toxins", "nicotine_cardiovascular_pathology"])


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "red_blood_cell"
    plate_q = build_curated_plate_question(
        seed, "alveolus_gas_exchange", ALVEOLUS_DATA, target_key, r,
        stem_template="Carbon monoxide (CO) binds irreversibly with 200-fold higher affinity to the iron atoms of the cells indicated by **Pin {target_pin}**, blocking oxygen delivery.",
    )
    return finish(seed, 47, S47, plate_q, "plate_identification", ["carbon_monoxide_affinity_error", "carboxyhaemoglobin_hypoxia_mechanism"])


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary objective of performing **Cardiopulmonary Resuscitation (CPR)** on an unresponsive, non-breathing casualty?",
          "To maintain a continuous artificial circulation of oxygenated blood to the brain and vital organs until normal cardiac rhythm can be restored",
          [
              "To make the patient regain consciousness and walk immediately",
              "To diagnose what food the patient ate",
              "To test whether the patient has asthma",
          ],
          "Chest compressions generate artificial cardiac stroke volume, preserving cerebral and coronary perfusion to prevent brain death.",
          "Maintaining artificial blood flow to brain and heart."),
        T("Why does expired-air rescue breathing ('mouth-to-mouth') work effectively to sustain life in a non-breathing casualty?",
          "Exhaled air still contains approximately **16% oxygen**, which is more than sufficient to oxygenate blood across alveolar membranes when ventilated into the patient's lungs",
          [
              "Exhaled air contains 100% pure oxygen",
              "Human exhaled air contains zero carbon dioxide",
              "The rescuer pumps carbon monoxide into the victim",
          ],
          "Casualties require external ventilation; the rescuer's 16% exhaled O2 provides an effective oxygen gradient in the patient's alveoli.",
          "Exhaled air contains 16% oxygen."),
        T("What is the recommended universal ratio of **chest compressions to rescue breaths** in standard adult bystander CPR?",
          "**30 chest compressions followed by 2 rescue breaths** (at a compression rate of 100-120 per minute and depth of 5-6 cm)",
          ["5 chest compressions to 5 rescue breaths", "100 chest compressions to 50 deep slow rescue breaths", "1 chest compression to 10 rescue breaths"],
          "International resuscitation guidelines standardize 30:2 compression-to-ventilation ratio for adult basic life support.",
          "30 compressions to 2 breaths."),
    ]
    return finish(seed, 48, S48, pick(seed, v), "concept_explanation", ["cpr_purpose_and_ratio", "mouth_to_mouth_oxygen_percentage"])


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the **Heimlich manoeuvre (abdominal thrusts)**, and what is its physiological mechanism of action?",
          "Upward and inward subdiaphragmatic thrusts compress the abdomen, forcing the diaphragm upward to create an artificial cough of residual lung air that expels the foreign airway obstruction",
          [
              "Compressing the ribcage until ribs break",
              "Pumping water into the casualty's mouth",
              "Making the casualty lie down and sleep",
          ],
          "Sudden elevation of intra-abdominal pressure pushes the diaphragm cephalad, raising intrathoracic pressure to forcefully eject the foreign body from the larynx or trachea.",
          "Upward abdominal thrusts force diaphragm up to expel object."),
        T("Where should the rescuer's fist be positioned when administering the Heimlich manoeuvre on a conscious choking adult?",
          "Just above the navel (umbilicus) and well below the xiphoid process of the sternum",
          ["Directly on the throat and larynx", "On the lower back over the kidneys", "Over the center of the breastbone"],
          "Proper positioning between the navel and xiphisternum ensures forceful diaphragmatic elevation while avoiding liver or sternal fracture.",
          "Between navel and sternum."),
        T("If a choking victim is coughing forcefully and loudly, what is the correct first-aid action?",
          "Encourage the person to keep coughing forcefully; do NOT perform back blows or abdominal thrusts while the casualty can still cough and breathe",
          ["Immediately begin chest compressions on the sternum", "Give the choking person a cold glass of whole milk to drink", "Strike the choking person firmly on top of the head"],
          "A spontaneous strong cough produces higher airway expulsive velocities than external thrusts; intervention is indicated only if the airway becomes completely obstructed.",
          "Encourage spontaneous coughing if airway is partially open."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "concept_explanation", ["heimlich_manoeuvre_mechanism", "choking_first_aid_protocols"])


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    pairs = [
        ("Breathing vs Respiration",
         "Breathing is purely a mechanical ventilation process moving air in/out of lungs; cellular respiration is an intracellular biochemical reaction breaking down glucose in mitochondria to produce ATP",
         ["Breathing occurs in cells, while respiration occurs in the mouth",
          "Breathing produces ATP, while respiration is just inhaling air",
          "Both terms mean exactly the same thing"]),
        ("External vs Internal Gas Exchange",
         "External gas exchange occurs across alveolar membranes in lungs (oxygen into blood, CO2 into alveoli); internal gas exchange occurs across systemic capillaries in body tissues (oxygen into cells, CO2 into blood)",
         ["External gas exchange occurs in the mouth; internal gas exchange occurs in the stomach",
          "External gas exchange produces urea; internal gas exchange produces bile",
          "External gas exchange only happens at night"]),
        ("CO2 vs O2 Breathing Control",
         "Under normal conditions, breathing rate is regulated primarily by blood carbon dioxide levels (pCO2 / pH detected by the medulla), NOT by oxygen levels",
         ["Breathing is regulated exclusively by blood oxygen levels",
          "Breathing is controlled by nitrogen levels in the blood",
          "Breathing rate is controlled by the liver"]),
    ]
    idx = seed % len(pairs)
    title, correct, wrong = pairs[idx]
    v = [
        T(f"In an examination diagnostic autopsy, a learner confused **{title}**. What is the accurate, rigorous biological distinction?",
          correct, wrong,
          f"Accurate understanding: {correct}.",
          "Identify the precise biological distinction between these commonly confused respiratory concepts."),
        T("A learner states: 'When we breathe in, our lungs act like pumps that pull their own walls open to suck in air.' Why is this statement biologically INCORRECT?",
          "Lungs contain no contractile muscle tissue; they are passive elastic organs that expand only because the surrounding thoracic cavity expands due to diaphragm and intercostal muscle contractions",
          ["Lungs are made of solid bone that cannot bend", "Air is pumped in by the heart", "Lungs expand because air pushes them from behind"],
          "Lungs are passive containers; thoracic skeletal muscles create the negative sub-atmospheric pressure that allows lungs to stretch.",
          "Lungs have no muscles; thoracic expansion inflates them passively."),
        T("A learner states: 'Holding your breath will cause your blood oxygen to drop to zero before you feel any urge to breathe.' What is the fundamental physiological error in this statement?",
          "Rising carbon dioxide ($pCO_2$) stimulates the medulla oblongata to trigger an irresistible urge to breathe long before oxygen levels drop dangerously low",
          ["Oxygen never leaves haemoglobin when you hold your breath", "Holding your breath generates pure cellular glucose", "The cerebral cortex shuts down completely whenever breath is held"],
          "The chemical drive to breathe is governed by hypercapnia (rising CO2 and falling pH), not hypoxaemia.",
          "Rising CO2 forces breathing long before oxygen runs out."),
    ]
    it = pick(seed, v)
    return finish(seed, 50, S50, it, "diagnostic_autopsy", ["breathing_vs_respiration_confusion", "co2_primary_respiratory_stimulus"])


BUILDERS_26_50 = {
    f"{i:02d}_{slug}": fn
    for i, (slug, fn) in enumerate(
        [
            (S26, builder_26), (S27, builder_27), (S28, builder_28), (S29, builder_29), (S30, builder_30),
            (S31, builder_31), (S32, builder_32), (S33, builder_33), (S34, builder_34), (S35, builder_35),
            (S36, builder_36), (S37, builder_37), (S38, builder_38), (S39, builder_39), (S40, builder_40),
            (S41, builder_41), (S42, builder_42), (S43, builder_43), (S44, builder_44), (S45, builder_45),
            (S46, builder_46), (S47, builder_47), (S48, builder_48), (S49, builder_49), (S50, builder_50),
        ],
        26,
    )
}
