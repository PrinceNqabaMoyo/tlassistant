"""Grade 11 Life Sciences: Animal Nutrition Subskills 26-50.

Discrete semantic subskill builders 26 to 50 covering villus absorption pathways,
hepatic portal system, liver metabolism, large intestine, blood glucose negative feedback,
diabetes mellitus, balanced diets, and nutritional disorders.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_animal_nutrition_common import (
    DIGESTIVE_DATA,
    VILLUS_DATA,
    T,
    blood_glucose_loop_svg,
    build_curated_plate_question,
    finish,
    glucose_tolerance_svg,
    malnutrition_bar_svg,
    num_wrong,
    pick,
    pick_letters,
)

S26 = "villus_lacteal_lymphatic_absorption_of_fatty_acids_and_glycerol"
S27 = "villus_blood_capillary_absorption_of_glucose_and_amino_acids"
S28 = "hepatic_portal_system_venous_transport_to_liver_sinusoids"
S29 = "liver_metabolic_functions_deamination_of_amino_acids_and_urea"
S30 = "liver_glycogenesis_and_glycogen_storage_capacity"
S31 = "liver_detoxification_of_metabolic_wastes_alcohol_and_drugs"
S32 = "large_intestine_colon_water_and_mineral_salt_reabsorption"
S33 = "intestinal_microbiome_mutualistic_synthesis_of_vitamins_k_and_b12"
S34 = "egestion_faeces_formation_rectum_storage_and_defecation"
S35 = "dietary_roughage_and_fiber_peristalsis_and_constipation_prevention"
S36 = "blood_glucose_homeostatic_set_point_and_physiological_importance"
S37 = "islets_of_langerhans_endocrine_alpha_and_beta_cells_hormones"
S38 = "insulin_secretion_cellular_glucose_uptake_and_glycogenesis_loop"
S39 = "glucagon_secretion_glycogenolysis_and_glucose_elevation_loop"
S40 = "glucose_tolerance_test_interpretation_and_blood_glucose_curves"
S41 = "type_1_diabetes_mellitus_etiology_beta_cell_destruction_insulin"
S42 = "why_insulin_must_be_injected_rather_than_administered_orally"
S43 = "type_2_diabetes_mellitus_etiology_insulin_resistance_and_diet"
S44 = "symptoms_of_diabetes_mellitus_glycosuria_polyuria_polydipsia"
S45 = "balanced_diet_nutritional_requirements_and_energy_balance"
S46 = "kwashiorkor_protein_malnutrition_etiology_signs_and_oedema"
S47 = "marasmus_total_caloric_starvation_etiology_and_wasting"
S48 = "anorexia_and_bulimia_nervosa_eating_disorders_and_complications"
S49 = "obesity_health_risks_cardiovascular_disease_and_type_2_diabetes"
S50 = "diagnostic_misconception_autopsy_digestion_absorption_and_hormones"


# --------------------------------------------------------------------------- Builders 26-30
def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    # Campbell curated plate for intestinal villus (lacteal target)
    target_key = "lacteal"
    plate_q = build_curated_plate_question(seed, "intestinal_villus", VILLUS_DATA, target_key, r)
    v = [
        plate_q,
        T("What is the **central lacteal** in an intestinal villus, and which specific dietary nutrients does it absorb?",
          "A blind-ending central lymphatic capillary that absorbs digested fatty acids, glycerol, and fat-soluble vitamins packaged into chylomicrons",
          [
              "A blood vessel that absorbs glucose and amino acids directly to the brain",
              "A gland that secretes hydrochloric acid into the small intestine",
              "A nerve fiber that coordinates peristaltic waves",
          ],
          "Lacteals absorb lipid droplets (chylomicrons) into lymph, bypassing the liver initially to drain into the thoracic duct.",
          "Lymphatic capillary absorbing fats."),
        T("Through which major lymphatic vessel does lipid-rich lymph (chyle) from intestinal lacteals eventually enter the blood circulation?",
          "The thoracic duct, emptying into the left subclavian vein",
          ["The hepatic portal vein directly into liver sinusoids", "The pulmonary artery into the lungs", "The renal vein into the kidneys"],
          "Lymph drains via mesenteric lymphatics into the cisterna chyli and thoracic duct, joining blood at the left subclavian vein.",
          "Thoracic duct into subclavian vein."),
    ]
    it = pick(seed, v)
    return finish(seed, 26, S26, it, "plate_identification", ["lacteal_absorbs_glucose_misconception", "thoracic_duct_drainage_error"])


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = "capillary_network"
    plate_q = build_curated_plate_question(seed, "intestinal_villus", VILLUS_DATA, target_key, r)
    v = [
        plate_q,
        T("Which dietary nutrients are directly absorbed across the villus epithelium into the **dense blood capillary network**?",
          "Water-soluble nutrients: monosaccharides (glucose, galactose, fructose), amino acids, mineral ions, and water-soluble vitamins (B and C)",
          [
              "Large insoluble starch molecules and intact protein chains",
              "Insoluble lipid globules and cholesterol droplets only",
              "Dietary cellulose fibers and roughage",
          ],
          "Water-soluble monomers pass across enterocytes into the extensive villus blood capillary bed.",
          "Water-soluble glucose and amino acids enter blood."),
        T("Why is the blood capillary network in each villus arranged in close proximity to the single-cell epithelial layer?",
          "To maintain a steep concentration gradient and minimize diffusion distance for rapid uptake of digested nutrients",
          ["To allow red blood cells to enter the intestinal lumen", "To prevent blood from clotting", "To cool the chyme down"],
          "Close proximity ensures minimal diffusion distance and rapid clearance of absorbed solutes into the mesenteric circulation.",
          "Minimal diffusion distance and steep gradient."),
    ]
    it = pick(seed, v)
    return finish(seed, 27, S27, it, "plate_identification", ["capillary_absorbed_solutes_error", "diffusion_gradient_maintenance"])


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = pick(seed, ["liver", "small_intestine", "stomach", "pancreas"])
    plate_q = build_curated_plate_question(seed, "digestive_system", DIGESTIVE_DATA, target_key, r)
    v = [
        plate_q,
        T("What is the **hepatic portal vein**, and why is its physiological route unique?",
          "A major vein that transports nutrient-rich deoxygenated blood directly from the capillary beds of the intestines to the capillary sinusoids of the liver before returning to the heart",
          [
              "An artery carrying oxygenated blood from the lungs directly to the kidneys",
              "A lymphatic duct carrying fats from the stomach to the bladder",
              "A vein that connects the liver directly to the brain",
          ],
          "A portal system begins and ends in capillary beds; the hepatic portal vein routes all intestinal blood through the liver for processing.",
          "Vein carrying nutrients from gut to liver."),
        T("Why must blood from the digestive tract pass through the liver via the hepatic portal vein before entering general systemic circulation?",
          "To allow the liver to process, store, and regulate blood nutrient levels (e.g. glucose, amino acids) and detoxify ingested foreign chemicals",
          ["To allow the stomach lining to produce more hydrochloric acid", "Because the heart cannot pump nutrient-rich blood through arteries", "To convert all absorbed organic nutrients directly into carbon dioxide"],
          "The liver acts as a central metabolic clearance and regulatory checkpoint for absorbed dietary substances.",
          "Liver regulates nutrients and detoxifies toxins first."),
    ]
    it = pick(seed, v)
    return finish(seed, 28, S28, it, "concept_explanation", ["hepatic_portal_route_misconception", "liver_first_pass_purpose"])


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the physiological process of **deamination** performed by hepatocytes in the liver?",
          "The removal of the toxic nitrogenous amino group ($-NH_2$) from excess dietary amino acids, converting it into urea for renal excretion while the remaining keto-acid is used for energy or glycogen storage",
          [
              "The synthesis of proteins from individual amino acids",
              "The conversion of glucose into glycogen under insulin control",
              "The breakdown of lipids into bile salts",
          ],
          "Excess amino acids cannot be stored; hepatocytes deaminate them, producing ammonia which is converted via the ornithine cycle into urea.",
          "Removing amino group to make urea."),
        T("Why can excess amino acids not be stored in the human body in the way excess glucose or lipids are stored?",
          "The human body possesses no specialized storage tissue for amino acids, and the amino group produces highly toxic ammonia if allowed to accumulate",
          ["Because amino acids evaporate at body temperature", "Because amino acids are poisonous to liver cells", "Because kidneys absorb all amino acids immediately"],
          "Proteins and amino acids lack a dedicated storage depot; surplus amounts must be deaminated and excreted as urea.",
          "No storage tissue for surplus amino acids."),
        T("What is the chemical equation concept summarizing hepatic deamination?",
          "Excess amino acid -> Ammonia ($-NH_3$) -> Urea ($CO(NH_2)_2$) + Carbohydrate residue / energy",
          [
              "Glucose + Oxygen -> Carbon dioxide + Water",
              "Triglyceride -> Fatty acids + Glycerol",
              "Starch -> Maltose -> Glucose",
          ],
          "Toxic ammonia released during deamination is immediately converted by the liver into less toxic, water-soluble urea.",
          "Amino acid to ammonia to urea."),
    ]
    return finish(seed, 29, S29, pick(seed, v), "concept_explanation", ["deamination_definition_error", "ammonia_to_urea_conversion"])


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **glycogenesis** in hepatic metabolism, and which pancreatic hormone stimulates it following a meal?",
          "The enzymatic conversion of excess blood glucose into insoluble storage glycogen in the liver and skeletal muscles, stimulated by **insulin**",
          [
              "The breakdown of glycogen into glucose stimulated by glucagon",
              "The conversion of fatty acids into glucose stimulated by adrenaline",
              "The digestion of dietary starch in the stomach by pepsin",
          ],
          "High postprandial glucose triggers insulin release, promoting glycogen synthase activity to store glucose as hepatic glycogen.",
          "Glucose to glycogen storage via insulin."),
        T("What is the physiological advantage of storing carbohydrates in hepatocytes as **insoluble glycogen** rather than soluble glucose?",
          "Glycogen has virtually no osmotic effect and does not draw water into liver cells, preventing cellular lysis and maintaining intracellular osmotic balance",
          ["Glycogen dissolves faster in blood than glucose", "Glycogen can be breathed out through the lungs", "Glycogen prevents teeth from decaying"],
          "High concentrations of free glucose would create a hypertonic intracellular environment, causing excessive water influx and cell swelling.",
          "Insoluble storage prevents osmotic water swelling."),
        T("Approximately what percentage of liver mass can be stored as glycogen in a well-nourished human adult?",
          "Approximately 5% to 8% of liver mass (~100 g of glycogen, sufficient for 12-24 hours of fasting)",
          ["Approximately 50% to 75% of total adult liver mass", "Less than 0.01% of total liver mass", "Exactly 100% of total liver mass"],
          "The adult liver stores roughly 100 grams of glycogen to maintain fasting euglycaemia between meals.",
          "Hepatic glycogen storage capacity."),
    ]
    return finish(seed, 30, S30, pick(seed, v), "concept_explanation", ["glycogenesis_definition_confusion", "glycogen_osmotic_neutrality"])


# --------------------------------------------------------------------------- Builders 31-35
def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the liver protect the body through **detoxification (biotransformation)**?",
          "Hepatocytes chemically convert toxic substances (e.g. alcohol, drugs, metabolic toxins) into harmless, water-soluble compounds for excretion in bile or urine",
          [
              "The liver destroys toxins by heating them to 100 °C",
              "The liver pumps toxins directly into the brain for storage",
              "The liver converts toxins into dietary proteins",
          ],
          "Enzymes like alcohol dehydrogenase and cytochrome P450 oxidize and conjugate xenobiotics to facilitate renal or biliary elimination.",
          "Converting toxins to harmless excretable compounds."),
        T("What chronic pathological liver condition is caused by prolonged, excessive alcohol abuse and toxic overload?",
          "Cirrhosis (progressive destruction of hepatocytes replaced by non-functional fibrous scar tissue)",
          ["Type 1 diabetes mellitus", "Kwashiorkor", "Peptic ulcer of the duodenum"],
          "Chronic alcohol toxicity leads to fatty liver, hepatitis, and irreversible fibrotic cirrhosis with loss of metabolic function.",
          "Fibrous scarring from chronic alcohol abuse."),
        T("Which hepatic enzyme family is responsible for metabolising alcohol into acetaldehyde and then into harmless acetate?",
          "Alcohol dehydrogenase (ADH) and aldehyde dehydrogenase (ALDH)",
          ["Pancreatic lipase and trypsin", "Salivary amylase and maltase", "Pepsin and hydrochloric acid"],
          "ADH oxidizes ethanol to acetaldehyde, which is rapidly converted by ALDH to acetate for cellular respiration.",
          "Enzymes breaking down ethanol."),
    ]
    return finish(seed, 31, S31, pick(seed, v), "concept_explanation", ["liver_detoxification_mechanism", "cirrhosis_pathology_confusion"])


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = pick(seed, ["large_intestine", "rectum", "small_intestine", "stomach"])
    plate_q = build_curated_plate_question(seed, "digestive_system", DIGESTIVE_DATA, target_key, r)
    v = [
        plate_q,
        T("What are the two primary physiological functions of the **colon (large intestine)**?",
          "The reabsorption of water and mineral salts from indigestible food residue, and the compaction of remaining waste into semi-solid faeces",
          [
              "The chemical digestion of proteins by pepsin and trypsin",
              "The production and secretion of bile salts",
              "The mechanical chewing of fibrous food boluses",
          ],
          "The colon reabsorbs approximately 1.5 to 2 liters of water daily, preventing dehydration and forming formed stools.",
          "Reabsorbing water and compacting faeces."),
        T("What occurs if irritated colon walls contract excessively and move contents too rapidly through the large intestine, preventing adequate water reabsorption?",
          "Diarrhoea (watery, uncompacted faeces), which can cause life-threatening dehydration and electrolyte loss if prolonged",
          ["Severe constipation with hard, dry impacted faeces", "Cholesterol gallstones forming in the gall bladder", "Peptic ulceration of the oral cavity and oesophagus"],
          "Rapid colonic transit impairs osmotic water reabsorption, producing profuse watery diarrhoea.",
          "Rapid transit causes watery diarrhoea."),
    ]
    it = pick(seed, v)
    return finish(seed, 32, S32, it, "plate_identification", ["colon_water_reabsorption_error", "diarrhoea_pathophysiology_confusion"])


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the mutualistic biological relationship between humans and the millions of **gut bacteria (microbiome)** in the large intestine?",
          "Bacteria receive warm shelter and food residues (prebiotics), while synthesizing essential vitamins (Vitamin K and B-complex vitamins) and fermenting soluble fiber into beneficial short-chain fatty acids for the host",
          [
              "Bacteria cause immediate disease and fatal sepsis in healthy humans",
              "Bacteria produce hydrochloric acid to digest tooth enamel",
              "Bacteria consume all red blood cells entering the intestine",
          ],
          "The gut microbiota engages in nutritional mutualism, producing vitamin K required for blood clotting and metabolic vitamins.",
          "Mutualistic bacteria synthesizing vitamins."),
        T("Why can prolonged or indiscriminate treatment with broad-spectrum oral antibiotics lead to vitamin K deficiency or digestive upset?",
          "Antibiotics kill beneficial mutualistic gut bacteria alongside pathogens, depleting the bacterial synthesis of vitamin K and disrupting normal colonic fermentation",
          ["Antibiotics neutralize stomach hydrochloric acid", "Antibiotics dissolve the villus lacteals", "Antibiotics prevent saliva secretion"],
          "Broad-spectrum antibiotics decimate the commensal microflora, leading to reduced vitamin K production and opportunistic infections.",
          "Antibiotics destroy mutualistic vitamin-producing bacteria."),
        T("Which essential physiological process in the human body is critically dependent on **Vitamin K** synthesized by colonic bacteria?",
          "Normal hepatic synthesis of blood clotting factors (prothrombin) for blood coagulation",
          ["The formation of rod photopigments in the retina", "The absorption of calcium into tooth enamel", "The production of insulin by the pancreas"],
          "Vitamin K is a mandatory cofactor for gamma-carboxylation of hepatic clotting factors II, VII, IX, and X.",
          "Vitamin K is required for blood clotting."),
    ]
    return finish(seed, 33, S33, pick(seed, v), "concept_explanation", ["gut_microbiome_mutualism_error", "vitamin_k_blood_clotting_link"])


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are the primary components of normal human **faeces** egested through the anus?",
          "Undigested dietary plant cellulose (fiber), dead gut epithelial cells, dead and living intestinal bacteria, bile pigments (stercobilin), and unabsorbed water",
          [
              "Urea, uric acid, and excess mineral salts dissolved in water",
              "Pure glucose and amino acids that were not needed by cells",
              "Carbon dioxide gas and oxygen molecules",
          ],
          "Faeces consists largely of non-absorbed roughage, microbial biomass (~30-50% dry weight), shedded enterocytes, and bile residues.",
          "Faecal composition: cellulose, bacteria, bile pigments."),
        T("What gives human faeces its characteristic brown colouration?",
          "Stercobilin (a brown breakdown pigment derived from the hepatic degradation of bilirubin in bile)",
          ["Dietary iron in red meat", "Chlorophyll pigments from green leaves", "Hydrochloric acid from the stomach"],
          "Bile bilirubin is converted by colonic bacteria into urobilinogen and oxidized to brown stercobilin.",
          "Bile pigment breakdown products."),
        T("Where is faeces temporarily stored prior to the voluntary initiation of the defecation reflex?",
          "In the **rectum**", ["In the gall bladder", "In the stomach", "In the spleen"],
          "The rectum acts as a temporary reservoir; stretch receptors in its wall trigger the urge to defecate.",
          "Rectum stores faeces before egestion."),
    ]
    return finish(seed, 34, S34, pick(seed, v), "concept_explanation", ["faeces_composition_misconception", "stercobilin_pigment_origin"])


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is indigestible **dietary fiber (roughage / cellulose)** an indispensable component of a healthy human diet, even though humans possess no cellulase enzymes to digest it?",
          "It adds bulk to the intestinal contents and retains water, providing mechanical resistance against which circular smooth muscles can contract to maintain vigorous peristalsis",
          [
              "It is converted directly into glycogen by the liver",
              "It neutralises gastric hydrochloric acid in the mouth",
              "It produces insulin in the pancreas",
          ],
          "Roughage provides physical bulk and holds moisture, stimulating normal colonic stretch reflexes and peristaltic clearance.",
          "Fiber adds bulk to stimulate peristalsis."),
        T("What clinical problem commonly develops when a person consumes a diet lacking adequate fiber and water?",
          "**Constipation** (slow transit leading to excessive water reabsorption and hard, dry faeces that are painful to egest)",
          ["Diarrhoea and dehydration", "Kwashiorkor", "Type 1 diabetes"],
          "Lack of dietary fiber reduces bolus bulk, slowing colonic transit and resulting in excessive desiccation of stools.",
          "Low fiber causes hard dry stool constipation."),
        T("Which chronic colorectal disease risk is significantly reduced by maintaining a high-fiber diet throughout adult life?",
          "Colorectal cancer (colon cancer) and diverticular disease (formation of inflamed mucosal pouches)",
          ["Dental caries (cavities) in deciduous baby teeth", "Alcoholic cirrhosis of the hepatic liver lobes", "Anorexia nervosa and acute malnutrition"],
          "Fiber dilutes carcinogens, reduces contact time with the colonic mucosa, and promotes anti-inflammatory butyrate production.",
          "High fiber reduces colon cancer risk."),
    ]
    return finish(seed, 35, S35, pick(seed, v), "concept_explanation", ["fiber_function_peristalsis_error", "constipation_etiology_confusion"])


# --------------------------------------------------------------------------- Builders 36-40
def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the normal physiological homeostatic set-point range for **fasting blood glucose** in a healthy human adult?",
          "Approximately 3.5 to 5.5 mmol/L (or 70 to 100 mg/dL)",
          [
              "Approximately 15.0 to 25.0 mmol/L",
              "Zero mmol/L (blood should have no glucose)",
              "Approximately 100 to 200 mmol/L",
          ],
          "Tight homeostatic regulation maintains fasting glycaemia between 3.5 and 5.5 mmol/L (rising to < 7.8 mmol/L 2 hours post-meal).",
          "Normal fasting blood glucose range."),
        T("Why is maintaining a constant supply of glucose in the bloodstream critical for brain and nervous system function?",
          "Brain neurons depend almost exclusively on continuous blood glucose for cellular respiration and have virtually no intracellular glycogen reserves",
          ["Brain neurons can only survive on dietary fats", "Brain neurons have no mitochondria", "Brain neurons do not require any energy"],
          "The central nervous system cannot synthesize or store significant glucose; severe hypoglycaemia leads to coma and neuronal death.",
          "Brain requires continuous glucose supply."),
        T("What acute physiological crisis occurs if blood glucose drops severely below normal (< 2.5 mmol/L, **hypoglycaemia**)?",
          "Dizziness, confusion, sweating, tremors, loss of consciousness, and potentially fatal diabetic coma due to brain energy deprivation",
          ["Instant formation of dental caries and tooth decay", "Immediate development of protein-deficiency kwashiorkor", "Complete loss of all hydrochloric acid in the stomach"],
          "Neuroglycopenia starves cerebral cortex neurons of ATP, causing neurological collapse and coma.",
          "Low glucose causes dizziness, tremor, and coma."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["blood_glucose_set_point_range", "hypoglycaemia_brain_impact"])


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["beta", "insulin", "alpha", "glucagon", "normal"])
    svg = blood_glucose_loop_svg(letters, r)
    v = [
        T(f"In the pancreatic Islets of Langerhans, which cells are indicated by pointer **{letters['beta']}**, and which hormone do they secrete?",
          "Beta (beta) cells, which secrete the hormone **insulin**",
          ["Alpha cells, which secrete glucagon", "Acinar cells, which secrete pancreatic juice", "Chief cells, which secrete pepsin"],
          "Beta cells detect elevated blood glucose and respond by synthesizing and releasing insulin into circulation.",
          "Beta cells secrete insulin.", svg, "Blood glucose negative feedback diagram"),
        T(f"Which endocrine cells in the Islets of Langerhans are indicated by pointer **{letters['alpha']}**, and which hormone do they release in response to low blood glucose?",
          "Alpha (alpha) cells, which secrete the hormone **glucagon**",
          ["Beta cells, which secrete insulin", "Parietal cells, which secrete HCl", "Goblet cells, which secrete mucus"],
          "Alpha cells detect hypoglycaemia and secrete glucagon to mobilize stored hepatic glucose.",
          "Alpha cells secrete glucagon.", svg, "Blood glucose negative feedback diagram"),
        T(f"How do the endocrine secretions of the pancreas (Islets of Langerhans at pointers **{letters['beta']}** and **{letters['alpha']}**) differ from its exocrine secretions?",
          "Endocrine hormones are secreted directly into the bloodstream without ducts, whereas exocrine pancreatic enzymes are secreted via the pancreatic duct into the duodenum",
          ["Endocrine secretions enter the stomach, while exocrine secretions enter the brain", "There is no difference between endocrine and exocrine", "Endocrine secretions digest food mechanically"],
          "The pancreas is a dual organ: exocrine acini discharge enzymes into ducts; endocrine islets secrete hormones into capillary blood.",
          "Endocrine ductless vs exocrine duct secretions.", svg, "Blood glucose negative feedback diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 37, S37, it, "diagram_interpretation", ["alpha_beta_cells_hormone_swap", "endocrine_exocrine_pancreas_distinction"])


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["beta", "insulin", "alpha", "glucagon", "normal"])
    svg = blood_glucose_loop_svg(letters, r)
    v = [
        T(f"When blood glucose rises above the normal set-point at pointer **{letters['normal']}** following a meal, what three coordinated actions are stimulated by **insulin**?",
          "1. Promotes glucose uptake into body cells via GLUT transporters; 2. Stimulates liver and muscle cells to convert glucose to glycogen (glycogenesis); 3. Stimulates excess glucose conversion into fat (lipogenesis)",
          [
              "1. Stimulates the breakdown of glycogen; 2. Increases hunger; 3. Halts cellular respiration",
              "1. Increases urine excretion of glucose; 2. Decreases cell membrane permeability; 3. Produces bile",
              "1. Destroys all glucose in the blood; 2. Stimulates protein digestion; 3. Lowers body temperature",
          ],
          "Insulin lowers blood glucose by facilitating cellular uptake, glycogen synthesis, and fatty acid storage.",
          "Insulin promotes glucose uptake and glycogenesis.", svg, "Blood glucose feedback loop"),
        T(f"Why is the homeostatic control loop operating through insulin at pointer **{letters['insulin']}** classified as a **negative feedback mechanism**?",
          "Because the physiological response (lowering blood glucose) opposes and reverses the initial stimulus (elevated blood glucose), returning the system to normal",
          ["Because it produces negative, harmful side-effects in healthy humans", "Because it causes glucose levels to rise continuously without stopping", "Because it operates only at night"],
          "Negative feedback counteracts deviations from the set-point to restore equilibrium.",
          "Response reverses stimulus to restore set-point.", svg, "Blood glucose feedback loop"),
        T(f"Which target organs possess the primary cell receptors for the insulin hormone indicated at pointer **{letters['insulin']}**?",
          "Liver hepatocytes, skeletal muscle fibers, and adipose (fat) tissue cells",
          ["Teeth, hair follicles, and fingernails", "Red blood cells and stomach acid", "Lungs and trachea only"],
          "Liver, muscle, and fat tissue are the predominant insulin-responsive metabolic sinks for circulating glucose.",
          "Liver, muscle, and adipose target tissues.", svg, "Blood glucose feedback loop"),
    ]
    it = pick(seed, v)
    return finish(seed, 38, S38, it, "diagram_interpretation", ["insulin_target_tissues_error", "negative_feedback_definition_misunderstood"])


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["beta", "insulin", "alpha", "glucagon", "normal"])
    svg = blood_glucose_loop_svg(letters, r)
    v = [
        T(f"When blood glucose drops below the normal set-point (hypoglycaemia), what is the primary biochemical action of **glucagon** at pointer **{letters['glucagon']}**?",
          "It stimulates hepatocytes in the liver to hydrolyse stored glycogen into free glucose (**glycogenolysis**) and release it into the bloodstream",
          [
              "It stimulates cells to absorb more glucose from blood",
              "It stimulates the stomach to produce hydrochloric acid",
              "It converts proteins into bile salts",
          ],
          "Glucagon acts on liver hepatocytes to activate glycogen phosphorylase, releasing free glucose into systemic circulation.",
          "Glucagon stimulates glycogenolysis in liver.", svg, "Blood glucose feedback loop"),
        T(f"Besides glycogenolysis, what other metabolic pathway does glucagon (pointer **{letters['glucagon']}**) stimulate in the liver during prolonged fasting?",
          "**Gluconeogenesis** (the de novo synthesis of glucose from non-carbohydrate precursors like amino acids and glycerol)",
          ["Photosynthesis", "Alcoholic fermentation", "Cellulose synthesis"],
          "When glycogen reserves run low, glucagon promotes gluconeogenesis to maintain basal blood glucose levels.",
          "Making glucose from non-carbohydrates.", svg, "Blood glucose feedback loop"),
        T(f"Why do skeletal muscles NOT release free glucose into systemic blood in response to glucagon secreted by alpha cells at pointer **{letters['alpha']}**?",
          "Muscle cells lack the enzyme glucose-6-phosphatase; their glycogen is reserved exclusively for their own internal contraction energy",
          ["Skeletal muscle cells do not store any intracellular glycogen", "Glucagon hormone enzymatically destroys skeletal muscle fibers", "Skeletal muscles exclusively oxidize dietary lipids for energy"],
          "Only hepatocytes possess glucose-6-phosphatase, making the liver the sole organ capable of releasing free glucose to systemic blood.",
          "Only liver releases glucose to blood.", svg, "Blood glucose feedback loop"),
    ]
    it = pick(seed, v)
    return finish(seed, 39, S39, it, "diagram_interpretation", ["glucagon_vs_insulin_role_inversion", "liver_vs_muscle_glycogen_release"])


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    is_diab = (seed % 2 == 1)
    if is_diab:
        fast_g = round(r.uniform(7.5, 9.2), 1)
        pk_g = round(r.uniform(13.5, 16.5), 1)
        diag_label = "Diabetic patient (impaired glucose tolerance)"
    else:
        fast_g = round(r.uniform(4.2, 5.2), 1)
        pk_g = round(r.uniform(6.8, 7.6), 1)
        diag_label = "Healthy individual (normal glucose tolerance)"

    svg = glucose_tolerance_svg(fast_g, pk_g, is_diab, r)
    two_h_g = round(pk_g - 1.5 if is_diab else fast_g + 0.3, 1)

    v = [
        T(f"In an oral glucose tolerance test (OGTT), a patient had a fasting blood glucose of {fast_g} mmol/L and a 2-hour post-glucose level of {two_h_g} mmol/L. Based on diagnostic criteria (normal 2h < 7.8 mmol/L; diabetic 2h >= 11.1 mmol/L), what is the diagnosis?",
          diag_label,
          ["Healthy individual (normal glucose tolerance)" if is_diab else "Diabetic patient (impaired glucose tolerance)",
           "Patient suffering from acute scurvy",
           "Patient suffering from kwashiorkor"],
          f"A 2-hour blood glucose of {two_h_g} mmol/L {'exceeds the 11.1 mmol/L diabetic threshold' if is_diab else 'remains safely below the 7.8 mmol/L normal threshold'}.",
          "Compare the 2-hour value to the 7.8 and 11.1 mmol/L clinical cutoffs.", svg, "Glucose tolerance test graph"),
        T(f"Why does the blood glucose curve of a healthy individual rise following glucose ingestion but return to normal within 2 hours?",
          "Elevated glucose stimulates the pancreas to release insulin, which rapidly promotes cellular uptake and hepatic glycogenesis",
          ["The glucose evaporates out through the skin", "The stomach destroys all absorbed glucose", "The kidneys excrete all glucose into urine"],
          "Intact insulin secretion and insulin sensitivity clear circulating glucose into tissues within 120 minutes.",
          "Normal insulin clears glucose within 2 hours.", svg, "Glucose tolerance test graph"),
        T(f"In a diabetic individual whose 2-hour reading is {two_h_g} mmol/L, what physiological failure prevents the glucose curve from returning to baseline?",
          "Insufficient insulin production (Type 1) or target cell insulin resistance (Type 2) prevents efficient glucose uptake into tissues",
          ["The patient is secreting excessive amounts of pancreatic insulin", "The patient has no functional liver tissue for glycogenesis", "The small intestine has stopped absorbing water by osmosis"],
          "Without effective insulin signaling, glucose remains trapped in the extracellular bloodstream, producing prolonged hyperglycemia.",
          "Insulin deficiency or resistance prevents clearance.", svg, "Glucose tolerance test graph"),
    ]
    it = pick(seed, v)
    return finish(seed, 40, S40, it, "graph_data_analysis", ["glucose_tolerance_threshold_error", "ogtt_curve_interpretation_confusion"])


# --------------------------------------------------------------------------- Builders 41-45
def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the underlying pathophysiological cause of **Type 1 diabetes mellitus**?",
          "An autoimmune destruction of insulin-producing **beta cells** in the pancreatic Islets of Langerhans, resulting in absolute insulin deficiency",
          [
              "Eating too many sugary sweets as an adult",
              "A bacterial infection of the stomach mucosa",
              "A failure of the kidneys to filter blood",
          ],
          "Type 1 diabetes is an autoimmune disorder where autoantibodies and cytotoxic T cells destroy pancreatic beta cells, causing zero insulin production.",
          "Autoimmune destruction of beta cells."),
        T("How must a patient diagnosed with Type 1 diabetes mellitus be medically managed to sustain life?",
          "Through regular daily administration of exogenous **insulin injections** combined with blood glucose self-monitoring and diet control",
          [
              "Through taking oral vitamin C tablets only",
              "Through surgical removal of the liver",
              "Through eating only saturated animal fats",
          ],
          "Because endogenous insulin production is completely absent, lifelong exogenous insulin replacement is essential.",
          "Daily insulin injections and monitoring."),
        T("At what typical stage of life does Type 1 diabetes mellitus most commonly present?",
          "During childhood, adolescence, or early young adulthood (often historically called juvenile-onset diabetes)",
          ["Exclusively in elderly patients over 80 years old", "Only during infancy before 1 month of age", "Exclusively during pregnancy"],
          "Type 1 diabetes typically manifests in juveniles and young adults with rapid onset of symptoms.",
          "Childhood or early young adulthood onset."),
    ]
    return finish(seed, 41, S41, pick(seed, v), "concept_explanation", ["type_1_diabetes_etiology_confusion", "type1_vs_type2_age_of_onset"])


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why must clinical **insulin** be administered via subcutaneous injection rather than being taken as an oral pill or tablet?",
          "Because insulin is a **protein (polypeptide hormone)**; if ingested orally, it would be denatured by gastric hydrochloric acid and hydrolysed into inactive amino acids by pepsin and trypsin in the digestive tract",
          [
              "Because insulin tastes too bitter to be swallowed",
              "Because insulin is a mineral that cannot dissolve in water",
              "Because oral insulin would turn into glucose in the mouth",
          ],
          "Being a protein composed of 51 amino acids, oral insulin is rapidly digested by gastric and pancreatic proteases into useless fragments.",
          "Proteolytic enzymes digest protein hormones in the gut."),
        T("Which digestive enzymes in the stomach and small intestine would destroy oral insulin before it could reach the bloodstream?",
          "Gastric **pepsin** in the stomach and pancreatic **trypsin** and chymotrypsin in the duodenum",
          ["Salivary amylase and maltase", "Pancreatic lipase and bile salts", "Lactase and sucrase"],
          "Pepsin and trypsin cleave internal peptide bonds in polypeptide chains, destroying insulin's active quaternary conformation.",
          "Proteases: pepsin and trypsin."),
        T("In pharmacological biotechnology, why are researchers investigating enteric-coated nanoparticles or inhalable delivery systems for insulin?",
          "To shield the insulin peptide from gastric acid and enzymatic proteolysis so it can cross mucosal membranes intact",
          ["To convert injected insulin into a broad-spectrum antibiotic", "To allow liquid insulin to be stored safely at 100 °C", "To prevent pancreatic insulin from lowering blood glucose"],
          "Novel drug delivery systems aim to bypass gastrointestinal enzymatic degradation without requiring needle injections.",
          "Protecting peptide from digestive enzymes."),
    ]
    return finish(seed, 42, S42, pick(seed, v), "concept_explanation", ["insulin_is_protein_digestion_error", "oral_insulin_inactivation_mechanism"])


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary physiological defect in **Type 2 diabetes mellitus**?",
          "Peripheral target cells (liver, muscle, fat) develop **insulin resistance** (reduced sensitivity of insulin receptors), often coupled with relative pancreatic beta cell exhaustion",
          [
              "Immediate autoimmune destruction of 100% of pancreatic beta cells in childhood",
              "An total absence of any digestive enzymes in the duodenum",
              "A genetic mutation preventing teeth from chewing food",
          ],
          "In Type 2 diabetes, insulin is produced (often in high amounts initially), but target cells fail to respond adequately due to receptor downregulation.",
          "Target cell insulin resistance."),
        T("Which major modifiable lifestyle factors strongly predispose an individual to developing Type 2 diabetes mellitus?",
          "Obesity (especially visceral abdominal fat), a sedentary lack of physical exercise, and excessive chronic consumption of refined sugars and processed carbohydrates",
          [
              "Drinking large volumes of pure water",
              "Daily aerobic jogging and athletic training",
              "Eating leafy green vegetables and high-fiber legumes",
          ],
          "Excess adiposity and physical inactivity trigger chronic low-grade inflammation and downregulate cellular insulin receptors.",
          "Obesity and sedentary lifestyle."),
        T("What are the primary first-line non-pharmacological management strategies for early Type 2 diabetes?",
          "Lifestyle modification: weight loss through a low-glycaemic balanced diet and regular physical exercise (which increases insulin sensitivity)",
          [
              "Immediate surgical removal of the pancreas",
              "Total bed rest without any physical movement",
              "Consuming large amounts of table sugar to stimulate the pancreas",
          ],
          "Weight loss and aerobic exercise restore cellular insulin sensitivity and glucose clearance without requiring immediate medication.",
          "Diet, exercise, and weight loss."),
    ]
    return finish(seed, 43, S43, pick(seed, v), "concept_explanation", ["type_2_insulin_resistance_concept", "type_2_lifestyle_risk_factors"])


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    symptoms = [
        ("Glycosuria", "the presence of glucose in the urine due to blood levels exceeding the renal threshold (~10 mmol/L)"),
        ("Polyuria", "excessive and frequent urination caused by the osmotic diuretic effect of unabsorbed glucose in the kidney tubules"),
        ("Polydipsia", "excessive, unquenchable thirst triggered by severe cellular dehydration from continuous fluid loss in urine"),
        ("Polyphagia", "excessive hunger and constant eating because body cells are starved of glucose despite high blood levels"),
    ]
    idx = seed % len(symptoms)
    s_name, s_defn = symptoms[idx]
    wrong_s = [s[0] for s in symptoms if s[0] != s_name]
    v = [
        T(f"Which classic clinical symptom of uncontrolled diabetes mellitus is biologically defined as **{s_defn}**?",
          s_name, wrong_s,
          f"{s_name} is {s_defn}.",
          "Match the clinical term to its biological definition."),
        T("Why do patients with untreated diabetes mellitus excrete glucose in their urine (**glycosuria**) even though normal urine contains zero glucose?",
          "Blood glucose exceeds the renal reabsorption capacity of the proximal convoluted tubules (~10 mmol/L), so excess glucose spills into urine",
          ["The kidneys actively secrete glucose to get rid of water", "The bladder synthesizes glucose from urea", "Stomach acid leaks directly into the kidneys"],
          "When blood glucose surpasses the transport maximum ($T_m$) of renal carrier proteins, unabsorbed glucose remains in the filtrate and appears in urine.",
          "Renal threshold exceeded so glucose spills into urine."),
        T("Why does uncontrolled diabetes mellitus cause progressive weight loss and fatigue despite normal or increased food intake?",
          "Because without insulin action, cells cannot take up glucose for energy and are forced to catabolise muscle proteins and fat reserves",
          ["The body stops absorbing water by osmosis from the colon", "The person lacks any pancreatic digestive enzymes", "Concentrated bile salts destroy all body tissues"],
          "Cellular starvation in the presence of extracellular hyperglycemia drives breakdown of body lipids and skeletal muscle proteins.",
          "Cells break down fat and muscle when starved of glucose."),
    ]
    return finish(seed, 44, S44, pick(seed, v), "concept_explanation", ["glycosuria_renal_threshold_error", "polyuria_osmotic_mechanism"])


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the biological definition of a **balanced diet** for human nutrition?",
          "A diet that supplies all essential nutrients (carbohydrates, proteins, lipids, vitamins, minerals, water, and fiber) in the correct proportions to meet metabolic and energy requirements",
          [
              "A diet consisting of 100% pure protein shakes without any other foods",
              "A diet containing equal weights of sugar and salt",
              "A diet that provides zero calories every day",
          ],
          "A balanced diet provides both macronutrients (energy and structural components) and micronutrients (metabolic cofactors) in required ratios.",
          "All essential nutrients in correct proportions."),
        T("What is the primary physiological role of dietary **lipids (fats)** in human nutrition?",
          "Long-term energy storage, thermal insulation beneath the skin, mechanical cushioning for delicate organs, and structural component of cell membranes",
          ["Carrying genetic information like DNA", "Catalysing protein synthesis in ribosomes", "Filtering nitrogenous wastes in the kidneys"],
          "Lipids provide high energy density (38 kJ/g), cellular membrane phospholipids, and vehicle for fat-soluble vitamins (A, D, E, K).",
          "Energy storage, insulation, and cell membranes."),
        T("Why is excessive consumption of **saturated fats** and trans-fats associated with coronary heart disease?",
          "They elevate low-density lipoprotein (LDL) cholesterol in the blood, promoting the formation of atheromatous plaques in arterial walls",
          ["They cause the gastric mucosa to stop secreting pepsin", "They directly dissolve calcium phosphate tooth enamel", "They destroy the central lacteal vessels in villi"],
          "Saturated fatty acids increase circulating LDL particles, leading to endothelial atheroma formation and arterial narrowing.",
          "Elevated LDL cholesterol and arterial plaques."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["balanced_diet_definition_error", "saturated_fat_ldl_cardiovascular_risk"])


# --------------------------------------------------------------------------- Builders 46-50
def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    cohorts = ["Dietary Protein", "Dietary Energy (kcal)", "Serum Albumin", "Body Weight Index"]
    values = [round(r.uniform(15, 25), 1), round(r.uniform(70, 85), 1), round(r.uniform(18, 26), 1), round(r.uniform(55, 65), 1)]
    svg = malnutrition_bar_svg(cohorts, values, "% of Standard Value", r)
    v = [
        T("What is the specific nutritional deficiency that causes **Kwashiorkor** in young children?",
          "A severe deficiency of **dietary protein**, even when total carbohydrate calorie intake may be relatively adequate (e.g. exclusive maize/cassava porridge diet)",
          [
              "A complete lack of drinking water",
              "A deficiency of vitamin C only",
              "An excess consumption of animal red meat",
          ],
          "Kwashiorkor arises from high-carbohydrate, protein-poor diets ('displaced child' after weaning onto starchy pap).",
          "Severe protein deficiency with carbohydrate intake.", svg, "Kwashiorkor nutritional parameters graph"),
        T("What causes the characteristic **swollen abdomen (oedema)** and enlarged liver in a child suffering from Kwashiorkor?",
          "Lack of protein prevents the liver from synthesizing plasma albumin; reduced blood osmotic pressure causes fluid to leak from capillaries into peritoneal tissues (ascites)",
          ["The child has eaten too much solid food", "The child has swallowed large amounts of air", "The stomach wall has turned into bone"],
          "Hypoalbuminaemia lowers plasma oncotic pressure, resulting in fluid transudation into interstitial spaces and peritoneal ascites.",
          "Low blood albumin causes fluid leakage and swelling.", svg, "Kwashiorkor nutritional parameters graph"),
        T("What are other classic clinical signs of Kwashiorkor in children?",
          "Thin, wasted limbs, skin peeling and dermatosis, reddish/orange discolouration of hair, apathy, and immune impairment",
          ["Excessive linear height and hypertrophied muscles", "Rapid growth of thick dark scalp hair", "Extremely dense, unbreakable skeletal bones"],
          "Hypopigmentation of hair ('flag sign'), cutaneous lesions, lethargy, and fluid retention are hallmark physical signs.",
          "Discoloured hair, peeling skin, swollen belly.", svg, "Kwashiorkor nutritional parameters graph"),
    ]
    it = pick(seed, v)
    return finish(seed, 46, S46, it, "graph_data_analysis", ["kwashiorkor_oedema_mechanism_confusion", "kwashiorkor_vs_marasmus_deficiency"])


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    cohorts = ["Total Energy (kcal)", "Dietary Protein", "Muscle Mass", "Subcutaneous Fat"]
    values = [round(r.uniform(20, 32), 1), round(r.uniform(18, 30), 1), round(r.uniform(15, 25), 1), round(r.uniform(5, 12), 1)]
    svg = malnutrition_bar_svg(cohorts, values, "% of Normal Range", r)
    v = [
        T("What is the underlying nutritional etiology of **Marasmus**?",
          "Severe, comprehensive starvation involving an extreme deficiency of **both total energy (calories) and protein** across all food groups",
          [
              "A deficiency of protein only, while calories are abundant",
              "Consuming too much vitamin D in sunlight",
              "Eating too many leafy vegetables",
          ],
          "Marasmus represents generalized, balanced starvation with total calorie and protein deprivation.",
          "Total calorie and protein starvation.", svg, "Marasmus nutritional parameters graph"),
        T("How does the physical appearance of a child suffering from Marasmus fundamentally differ from one suffering from Kwashiorkor?",
          "A marasmic child is extremely emaciated ('skin and bone') with no subcutaneous fat and NO oedema, whereas a child with kwashiorkor exhibits fluid swelling (oedema)",
          [
              "A marasmic child has a swollen belly with fluid, while kwashiorkor has none",
              "A marasmic child is severely obese",
              "There is no clinical difference in appearance",
          ],
          "Absence of oedema and extreme wasting of muscle and adipose tissue give marasmic infants an 'old man' wrinkled facial appearance.",
          "Skin and bone wasting without fluid swelling.", svg, "Marasmus nutritional parameters graph"),
        T("Why do infants with Marasmus exhibit severe hypothermia and sunken eyes?",
          "Loss of subcutaneous insulating adipose fat impairs thermal retention, and loss of orbital fat pads causes eyes to sink into sockets",
          ["Because their core body temperature rises above 50 °C", "Because their blood plasma has turned into pure water", "Because they have zero circulating red blood cells"],
          "The body exhausts all triacylglycerol energy stores and catabolises functional structural tissues to preserve basal cardiac function.",
          "Loss of fat pads and muscle wasting.", svg, "Marasmus nutritional parameters graph"),
    ]
    it = pick(seed, v)
    return finish(seed, 47, S47, it, "graph_data_analysis", ["marasmus_vs_kwashiorkor_distinction", "oedema_absence_in_marasmus"])


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the clinical definition of **Anorexia nervosa** as a psychological eating disorder?",
          "A psychiatric disorder characterized by an intense irrational fear of gaining weight, distorted body image, and voluntary self-starvation leading to severe emaciation",
          [
              "A bacterial infection of the tongue causing loss of taste",
              "An inherited absence of the stomach sphincter muscles",
              "An uncontrollable craving to eat non-food items like chalk",
          ],
          "Anorexia nervosa involves obsessive caloric restriction, distorted body perception, and endocrine suppression (amenorrhoea).",
          "Fear of weight gain and voluntary self-starvation."),
        T("What is **Bulimia nervosa**, and what dental complication is frequently observed in bulimic patients?",
          "Binge eating followed by self-induced vomiting or laxative abuse; frequent exposure to acidic gastric juice causes severe erosion of tooth enamel",
          [
              "Refusing to eat any food; causes teeth to become unbreakable",
              "Eating only raw meat; causes teeth to turn into carnassials",
              "Drinking excess milk; causes teeth to grow continuously",
          ],
          "Regurgitated gastric hydrochloric acid (pH 1.5 - 2.0) dissolves calcium hydroxyapatite enamel, eroding lingual tooth surfaces.",
          "Binging and purging; acid erodes tooth enamel."),
        T("What life-threatening metabolic complication can arise from recurrent self-induced vomiting in bulimia nervosa?",
          "Severe **electrolyte imbalances** (particularly hypokalaemia / low potassium), which can trigger fatal cardiac arrhythmias and heart arrest",
          ["Complete loss of all red blood cells into the urine", "Spontaneous conversion of skeletal muscles into adipose fat", "Permanent structural destruction of the cerebral cortex"],
          "Loss of potassium and hydrogen ions in vomited gastric contents produces metabolic alkalosis and dangerous cardiac conduction defects.",
          "Low potassium causes cardiac arrhythmia."),
    ]
    return finish(seed, 48, S48, pick(seed, v), "concept_explanation", ["eating_disorders_complications_error", "dental_erosion_acid_link"])


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the biological definition of **obesity**?",
          "An abnormal or excessive accumulation of body fat (adipose tissue) that presents a risk to health, typically defined as a Body Mass Index (BMI) >= 30 kg/m²",
          [
              "Having a high muscle mass from weightlifting",
              "Weighing less than 40 kilograms",
              "Having a high concentration of vitamin C in the blood",
          ],
          "Obesity results from sustained positive energy balance where caloric intake exceeds metabolic and physical expenditure.",
          "Excessive body fat accumulation (BMI >= 30)."),
        T("Which chronic, life-threatening metabolic and vascular diseases are strongly correlated with clinical obesity?",
          "Type 2 diabetes mellitus, hypertension (high blood pressure), coronary artery disease, stroke, and certain cancers",
          ["Kwashiorkor and marasmus", "Type 1 autoimmune diabetes", "Anorexia nervosa"],
          "Adipokine secretion and free fatty acids from visceral fat promote endothelial dysfunction, insulin resistance, and atherosclerosis.",
          "Type 2 diabetes, hypertension, and heart disease."),
        T("What is the fundamental thermodynamic principle behind achieving healthy, long-term weight reduction in obesity management?",
          "Creating a sustained **negative energy balance** where daily caloric expenditure (basal metabolic rate + physical activity) exceeds dietary caloric intake",
          ["Drinking zero water for several consecutive weeks", "Eating pure refined table sugar immediately before going to bed", "Eliminating all daily physical muscular movement"],
          "Energy intake must be less than energy expenditure to force the body to mobilise and oxidize stored triacylglycerols in adipose tissue.",
          "Negative energy balance: burn more calories than consumed."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "concept_explanation", ["obesity_definition_and_risks", "energy_balance_thermodynamics"])


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    pairs = [
        ("Insulin vs Glucagon",
         "Insulin is secreted by beta cells to LOWER blood glucose by promoting cellular uptake and glycogenesis; glucagon is secreted by alpha cells to RAISE blood glucose by stimulating glycogenolysis",
         ["Insulin raises blood glucose, while glucagon lowers it",
          "Insulin is a digestive enzyme in the duodenum, while glucagon is an acid in the stomach",
          "Both hormones perform exactly the same function"]),
        ("Digestion vs Absorption",
         "Digestion is the mechanical and chemical breakdown of insoluble food into soluble nutrients; absorption is the passage of those soluble nutrients across the gut epithelium into blood or lymph",
         ["Digestion occurs in blood vessels, while absorption occurs in the mouth",
          "Digestion is taking food into the mouth, while absorption is chewing food",
          "Absorption occurs before digestion"]),
        ("Bile vs Pancreatic Juice",
         "Bile contains bile salts that mechanically emulsify fats with zero enzymes; pancreatic juice contains digestive enzymes (amylase, trypsin, lipase) and bicarbonate",
         ["Bile digests proteins with pepsin, while pancreatic juice emulsifies fats",
          "Bile is produced by the stomach, while pancreatic juice is produced by the liver",
          "Bile contains all digestive enzymes"]),
    ]
    idx = seed % len(pairs)
    title, correct, wrong = pairs[idx]
    v = [
        T(f"In an examination diagnostic debrief, a learner wrote an answer confusing **{title}**. What is the accurate, rigorous biological distinction?",
          correct, wrong,
          f"Accurate understanding: {correct}.",
          "Identify the precise biological distinction between these commonly confused terms."),
        T("A learner states: 'Bile digests fats into fatty acids and glycerol.' Why is this statement biologically INCORRECT?",
          "Bile contains no enzymes and only emulsifies fats into smaller droplets; pancreatic lipase is the enzyme that chemically hydrolyses fats into fatty acids and glycerol",
          ["Bile is a protein that turns into fat", "Bile only digests starch in the mouth", "Bile destroys all digestive organs"],
          "Bile acts as a physical detergent (emulsification); enzymatic cleavage is catalysed by pancreatic lipase.",
          "Bile emulsifies physically; lipase hydrolyses chemically."),
        T("A learner states: 'Insulin and glucagon are secreted into the duodenum through the pancreatic duct to digest sugar.' What is the fundamental error in this statement?",
          "Insulin and glucagon are endocrine hormones released directly into the bloodstream to regulate blood glucose homeostasis; they never enter the duodenum or digest food",
          ["Insulin is produced and secreted by the gall bladder", "Glucagon is a strong hydrochloric acid in the stomach", "The human pancreas does not produce any endocrine hormones in adults"],
          "Hormones travel via the circulatory system to target tissues; they are not exocrine enzymes in the intestinal lumen.",
          "Hormones circulate in blood, not the intestinal lumen."),
    ]
    it = pick(seed, v)
    return finish(seed, 50, S50, it, "diagnostic_autopsy", ["insulin_glucagon_confusion", "bile_emulsification_vs_digestion"])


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
