"""Subskills 01 to 25 for Grade 12 Life Sciences: The human endocrine system and homeostasis.

Covers:
- Endocrine vs Exocrine glands (ductless vascular secretion vs ducts)
- Hormone definition, specific receptors, signal transduction
- Systematic comparison: Nervous system vs Endocrine system
- Homeostasis definition: tissue fluid equilibrium
- Curated Anatomical Master Plate: 'endocrine_system' (Subskills 05–18, 14 subskills across 7 anchors:
  hypothalamus, pituitary_gland, thyroid_gland, adrenal_glands, pancreas, ovaries, testes)
- Negative feedback homeostatic loops: general model, set-point, deviation, receptor, effector
- Thyroxin-TSH negative feedback loop, disorders (goitre, hypothyroidism, hyperthyroidism)
- Cold temperature adaptation via thyroxin BMR acceleration
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_endocrine_homeostasis_common import (
    T,
    finish,
    pick,
    build_endocrine_plate_spec,
    thyroxin_feedback_svg,
)


# ----------------------------------------------------------------------------
# 01. Endocrine vs Exocrine Glands
# ----------------------------------------------------------------------------
S01 = "01_endocrine_vs_exocrine_glands_ductless_secretion"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the fundamental anatomical difference between an **endocrine gland** and an **exocrine gland**?",
          "An **endocrine gland is ductless**, secreting hormones directly into surrounding blood capillaries, whereas an **exocrine gland secretes via ducts** onto epithelial surfaces or into body cavities",
          ["An endocrine gland produces enzymes, while an exocrine gland produces DNA",
           "An endocrine gland is found only in the brain, while an exocrine gland is found in the heart",
           "An endocrine gland secretes exclusively into the lymphatic system"],
          "Endocrine glands lack ducts and release chemical messengers directly into bloodstream capillaries; exocrine glands (sweat, salivary, gastric) secrete via ducts.",
          "Endocrine glands are ductless and secrete into the blood; exocrine glands secrete via ducts."),
        T("Which of the following human secretory structures is classified strictly as an **exocrine gland**?",
          "**Salivary gland (or sweat gland)**",
          ["Thyroid gland", "Adrenal cortex", "Pituitary gland"],
          "Salivary, sweat, and sebaceous glands discharge secretions through ducts onto body surfaces, classifying them as exocrine.",
          "Salivary and sweat glands possess ducts, classifying them as exocrine."),
        T("Why is the **pancreas** uniquely designated as a 'dual gland' (heterocrine / mixed gland) in human anatomy?",
          "It contains both an **exocrine portion** (acinar cells secreting digestive pancreatic juice via the pancreatic duct) and an **endocrine portion** (Islets of Langerhans secreting insulin and glucagon into blood)",
          ["It functions as a reproductive gonad during adolescence",
           "It produces both red blood cells and white blood cells",
           "It filters urea from renal nephrons while simultaneously pumping oxygenated arterial blood"],
          "The pancreas combines exocrine acini releasing digestive enzymes via ducts with endocrine Islets secreting hormones directly into blood capillaries.",
          "The pancreas has exocrine acinar ducts and ductless endocrine Islets of Langerhans."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["endocrine_exocrine_difference", "heterocrine_pancreas"])


# ----------------------------------------------------------------------------
# 02. Hormone Concept: Receptors & Signal Transduction
# ----------------------------------------------------------------------------
S02 = "02_hormone_concept_target_receptors_and_signal_transduction"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the precise biological definition of a **human hormone**?",
          "An **organic chemical messenger** synthesized in minute quantities by an endocrine gland, transported via the bloodstream, that binds to specific target receptors to alter cellular metabolism",
          ["An inorganic mineral absorbed through the small intestine to generate nerve impulses",
           "A structural protein forming the cytoskeleton of red blood cells",
           "A digestive enzyme that hydrolyzes dietary proteins in the gastric lumen"],
          "Hormones are blood-borne regulatory chemical messengers that elicit metabolic responses in specific target cells equipped with complementary receptors.",
          "Hormones are organic chemical messengers transported in blood to target receptors."),
        T("Why does a circulating hormone such as Thyroid-Stimulating Hormone (TSH) influence only thyroid follicular cells and not kidney or muscle cells?",
          "Only thyroid follicular cells possess **complementary, high-affinity receptor proteins** on their plasma membranes that specifically bind TSH",
          ["Thyroid cells are the only cells that receive arterial blood supply",
           "TSH is physically filtered out of the blood before reaching other organs",
           "Other body cells actively destroy TSH using digestive lysosomes"],
          "Hormone specificity depends entirely on the presence of complementary cell-surface or intracellular receptor proteins on target tissues.",
          "Only target cells possess specific receptor proteins that bind the hormone."),
        T("What happens to circulating hormone molecules after they have successfully bound to their target cell receptors and triggered their physiological response?",
          "They are gradually **inactivated and degraded by the liver** and excreted by the **kidneys in urine**",
          ["They multiply inside the bloodstream through mitosis",
           "They are converted permanently into glycogen granules in skeletal muscle",
           "They remain active in the blood circulation for the remainder of the individual's life"],
          "Hormonal signaling is transient: circulating molecules are enzymatically catabolized in hepatocytes and eliminated in renal filtrate.",
          "Hormones are degraded by the liver and excreted by the kidneys to terminate signaling."),
    ]
    return finish(seed, 2, S02, pick(seed, v), "concept_explanation", ["hormone_definition", "target_receptor_specificity"])


# ----------------------------------------------------------------------------
# 03. Comparison: Nervous System vs Endocrine System
# ----------------------------------------------------------------------------
S03 = "03_comparison_nervous_system_vs_endocrine_system"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In human coordination, how does the **speed of signal transmission** and **duration of response** in the nervous system compare to the endocrine system?",
          "The nervous system is **extremely rapid (milliseconds)** with **short-lived, transient effects**, whereas the endocrine system is **slower (seconds, minutes, or days)** with **prolonged, sustained effects**",
          ["The nervous system is much slower than the endocrine system in all situations",
           "Both systems operate at identical microsecond transmission speeds",
           "The endocrine system transmits electrical action potentials along nerve axons"],
          "Nerves conduct rapid electrochemical impulses for immediate, short-lived actions (reflexes); hormones travel in blood for sustained metabolic control.",
          "Nervous: rapid and short-lived; Endocrine: slower and prolonged."),
        T("What is the **nature of the signal** and the **pathway of transmission** in the human endocrine system compared to the nervous system?",
          "Endocrine: **chemical hormones transported via the bloodstream**; Nervous: **electrochemical nerve impulses conducted along specialized neurons**",
          ["Endocrine: sound waves conducted through bones; Nervous: fluid pressure waves",
           "Endocrine: nerve impulses in phloem; Nervous: chemical hormones in xylem",
           "Both systems transmit identical magnetic pulses through skeletal muscles"],
          "The nervous system relies on electrical action potentials along axons and neurotransmitters across synapses; the endocrine system relies on blood-borne hormones.",
          "Endocrine uses chemical hormones in blood; nervous uses electrical impulses along neurons."),
        T("How does the **target area specificity** of the nervous system compare to that of the endocrine system?",
          "The nervous response is highly **localized and specific** (innervating individual motor units or glands), whereas the endocrine response is often **widespread and systemic** (affecting multiple distant tissues)",
          ["The nervous system always affects every cell in the human body simultaneously",
           "The endocrine system can only affect target cells within two millimeters of the gland",
           "Neither system has any specificity regarding which cells respond"],
          "Point-to-point axonal wiring confers precise localized control to nerves; bloodstream distribution allows hormones to coordinate systemic organ networks.",
          "Nervous action is localized to specific effectors; endocrine action is widespread across systemic targets."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_comparison", ["nervous_vs_endocrine_comparison", "speed_duration_pathway_differences"])


# ----------------------------------------------------------------------------
# 04. Homeostasis Definition & Internal Environment
# ----------------------------------------------------------------------------
S04 = "04_homeostasis_definition_and_tissue_fluid_environment"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the precise biological definition of **homeostasis** in the human body?",
          "The maintenance of a **constant internal environment (blood and tissue fluid)** within narrow physiological limits, despite fluctuations in the external environment",
          ["The process by which the body grows from an infant into an adult",
           "The digestion of macromolecules into soluble monomers in the stomach",
           "The continuous multiplication of gametes in reproductive organs"],
          "Homeostasis (coined by Walter Cannon) is the dynamic maintenance of optimal internal physicochemical conditions for cellular function.",
          "Homeostasis is maintaining a constant internal environment within narrow limits."),
        T("Which extracellular fluid directly bathes living human tissue cells and forms their immediate **internal environment**?",
          "**Tissue fluid (interstitial fluid)**",
          ["Digestive gastric juice", "Amniotic fluid", "Synovial fluid"],
          "Tissue fluid derived from blood plasma directly surrounds tissue cells, serving as the medium across which nutrients and wastes are exchanged.",
          "Tissue fluid (interstitial fluid) forms the immediate internal environment of cells."),
        T("Why is the homeostatic maintenance of body temperature, blood glucose, and pH around fixed set-points essential for cell survival?",
          "To maintain optimal conditions for **metabolic enzyme activity**, preventing cellular protein denaturation or metabolic failure",
          ["To ensure that bones remain completely flexible like rubber",
           "To allow the body to survive without absorbing any oxygen gas",
           "To prevent the human heart from beating too frequently"],
          "Enzyme catalytic efficiency is exquisitely sensitive to temperature and pH; extreme deviations denature active sites, halting cellular respiration.",
          "Homeostasis maintains optimal conditions for enzyme catalysis and cellular metabolism."),
    ]
    return finish(seed, 4, S04, pick(seed, v), "concept_explanation", ["homeostasis_definition", "tissue_fluid_internal_environment"])


# ----------------------------------------------------------------------------
# 05. Curated Plate: Hypothalamus
# ----------------------------------------------------------------------------
S05 = "05_endocrine_plate_hypothalamus_adh_synthesis"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("hypothalamus", seed)
    pin = spec["target_pin"]
    v = [
        T(f"In the human endocrine system, which regulatory brain centre designated by pin **{pin}** synthesizes Antidiuretic Hormone (ADH) and controls pituitary gland secretion?",
          "**The hypothalamus**", ["The thyroid gland", "The adrenal gland", "The pancreas"],
          "The hypothalamus coordinates autonomic and endocrine functions, synthesizing ADH and oxytocin while releasing trophic neurohormones that govern the anterior pituitary.",
          "The hypothalamus synthesizes ADH and regulates the pituitary gland.", spec),
        T(f"Which essential homeostatic sensory receptors are located within the brain structure at pin **{pin}** to detect changes in blood water potential?",
          "**Osmoreceptors**", ["Proprioceptors", "Chemoreceptors for oxygen only", "Photoreceptors"],
          "Hypothalamic osmoreceptor neurons swell or shrink in response to blood osmolarity, modulating ADH neurosecretion accordingly.",
          "Osmoreceptors in the hypothalamus monitor blood water concentration.", spec),
        T(f"How do the neurohormones synthesized by cell bodies in the organ designated by pin **{pin}** reach the posterior pituitary gland?",
          "They travel **down specialized neurosecretory axons** within the pituitary stalk for storage in terminal axon bulbs",
          ["They are carried in cerebrospinal fluid across the meninges",
           "They are pumped through the carotid artery",
           "They diffuse across the cranial bone suture lines"],
          "Hypothalamic-hypophyseal axonal tracts convey pro-hormones directly to the posterior pituitary for release into medullary capillaries.",
          "Neurosecretory axons convey hormones from the hypothalamus to the posterior pituitary.", spec),
    ]
    return finish(seed, 5, S05, pick(seed, v), "diagram_identification", ["hypothalamus_adh_synthesis", "hypothalamic_osmoreceptors"])


# ----------------------------------------------------------------------------
# 06. Curated Plate: Pituitary Gland (Hypophysis)
# ----------------------------------------------------------------------------
S06 = "06_endocrine_plate_pituitary_gland_master_endocrine_role"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("pituitary_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Which endocrine structure designated by pin **{pin}** is known as the 'master gland' because its trophic hormones regulate the activity of other major endocrine glands?",
          "**The pituitary gland (hypophysis)**",
          ["The adrenal gland", "The parathyroid gland", "The pineal gland"],
          "The pituitary gland secretes TSH, ACTH, FSH, and LH, orchestrating downstream endocrine glands across the human body.",
          "The pituitary gland is the master gland regulating other endocrine organs.", spec),
        T(f"Which anterior pituitary trophic hormone stimulates the thyroid gland to synthesize and secrete thyroxin?",
          "**Thyroid-Stimulating Hormone (TSH)**",
          ["Growth Hormone (GH)", "Luteinizing Hormone (LH)", "Antidiuretic Hormone (ADH)"],
          "TSH secreted by anterior pituitary thyrotrophs binds to follicular cell receptors on the thyroid gland, stimulating thyroxin production.",
          "TSH stimulates the thyroid gland to produce thyroxin.", spec),
        T(f"Which hormone is stored in and released from the **posterior lobe** of the organ designated by pin **{pin}**?",
          "**Antidiuretic Hormone (ADH)**",
          ["Thyroid-Stimulating Hormone (TSH)", "Prolactin", "Follicle-Stimulating Hormone (FSH)"],
          "The posterior pituitary stores and releases hypothalamic neurohormones, principally ADH and oxytocin.",
          "The posterior pituitary releases ADH and oxytocin.", spec),
    ]
    return finish(seed, 6, S06, pick(seed, v), "diagram_identification", ["pituitary_master_gland", "anterior_vs_posterior_pituitary"])


# ----------------------------------------------------------------------------
# 07. Curated Plate: Pituitary Growth Hormone Disorders
# ----------------------------------------------------------------------------
S07 = "07_endocrine_plate_pituitary_growth_hormone_disorders"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("pituitary_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What clinical endocrine disorder results from the **hypersecretion of Growth Hormone (GH)** by the organ at pin **{pin}** during childhood before epiphyseal bone plates fuse?",
          "**Gigantism** (excessive linear elongation of long bones producing extreme tall stature)",
          ["Acromegaly", "Pituitary dwarfism", "Cretinism"],
          "Childhood GH hypersecretion accelerates chondrogenesis at open epiphyseal plates, producing proportional extreme vertical growth (gigantism).",
          "Childhood GH hypersecretion leads to gigantism.", spec),
        T(f"What clinical condition develops when the gland at pin **{pin}** hypersecretes Growth Hormone in **adulthood** (after epiphyseal plates have fused)?",
          "**Acromegaly** (disproportionate thickening and enlargement of bones in the hands, feet, jaw, and facial skull)",
          ["Gigantism", "Addison's disease", "Cushing's syndrome"],
          "Because adult long bones cannot lengthen further, excess GH causes periosteal appositional bone thickening, enlarging facial features and acral extremities.",
          "Adult GH hypersecretion causes acromegaly, thickening facial bones, hands, and feet.", spec),
        T(f"What is the phenotypic outcome of **hyposecretion of Growth Hormone** during childhood by the gland designated by pin **{pin}**?",
          "**Pituitary dwarfism** (proportionately small body stature with normal intellectual and cognitive development)",
          ["Cretinism (severe mental retardation and stunted growth)", "Acromegaly", "Down syndrome"],
          "Pituitary dwarfism results in proportionate short stature without cognitive impairment, distinguishing it from thyroid-deficient cretinism.",
          "Childhood GH hyposecretion causes proportionate pituitary dwarfism with normal intelligence.", spec),
    ]
    return finish(seed, 7, S07, pick(seed, v), "disorder_analysis", ["growth_hormone_disorders", "gigantism_acromegaly_pituitary_dwarfism"])


# ----------------------------------------------------------------------------
# 08. Curated Plate: Thyroid Gland Anatomy & Location
# ----------------------------------------------------------------------------
S08 = "08_endocrine_plate_thyroid_gland_anatomy_and_location"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("thyroid_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the butterfly-shaped endocrine organ designated by pin **{pin}** situated on the anterior surface of the trachea just below the larynx:",
          "**The thyroid gland**", ["The thymus gland", "The parathyroid gland", "The adrenal gland"],
          "The thyroid gland comprises two lateral lobes connected across the anterior trachea by a central median isthmus.",
          "The thyroid gland is located on the anterior trachea below the larynx.", spec),
        T(f"Which dietary trace mineral is an essential chemical constituent required by the organ at pin **{pin}** to synthesize thyroxin?",
          "**Iodine**", ["Iron", "Calcium", "Zinc"],
          "Thyroxin ($T_4$) contains four iodine atoms per molecule; dietary iodide deficiency directly impairs thyroid hormone synthesis.",
          "Iodine is the essential mineral required for thyroxin synthesis.", spec),
        T(f"Which primary hormone is synthesized, stored in colloid follicles, and secreted into the bloodstream by the organ at pin **{pin}**?",
          "**Thyroxin** (tetraiodothyronine / $T_4$)",
          ["Insulin (beta-islet hormone)", "Aldosterone", "Growth Hormone"],
          "Thyroid follicular epithelial cells iodinate thyroglobulin to synthesize and secrete thyroxin into circulation.",
          "The thyroid gland synthesizes and secretes thyroxin.", spec),
    ]
    return finish(seed, 8, S08, pick(seed, v), "diagram_identification", ["thyroid_gland_anatomy", "iodine_thyroxin_synthesis"])


# ----------------------------------------------------------------------------
# 09. Curated Plate: Thyroxin & Basal Metabolic Rate
# ----------------------------------------------------------------------------
S09 = "09_endocrine_plate_thyroxin_metabolic_rate_regulation"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("thyroid_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What is the primary physiological function of the hormone thyroxin secreted by the organ designated by pin **{pin}**?",
          "Regulating the **basal metabolic rate (BMR)**, cellular aerobic respiration, and overall energy expenditure in target tissues",
          ["Stimulating the reabsorption of glucose in kidney proximal tubules",
           "Inducing ovulation on Day 14 of the female menstrual cycle",
           "Triggering uterine muscle contractions during child parturition"],
          "Thyroxin up-regulates mitochondrial $Na^+/K^+$-ATPase expression and oxygen consumption across tissues, governing metabolic pace.",
          "Thyroxin regulates basal metabolic rate and cellular respiration.", spec),
        T(f"How does an increase in thyroxin secretion by the organ at pin **{pin}** affect heat production in the human body?",
          "It **increases metabolic heat production (calorigenic effect)** by accelerating cellular respiration across body tissues",
          ["It eliminates all cellular heat, cooling the body to room temperature",
           "It stops mitochondrial ATP production entirely",
           "It causes the skin to stop sweating completely"],
          "Thyroxin stimulates cellular oxygen consumption and uncouples oxidative phosphorylation, producing obligatory calorigenic body heat.",
          "Thyroxin increases cellular respiration and metabolic heat generation.", spec),
        T(f"In growing infants and young children, what critical developmental role is played by thyroxin from the organ at pin **{pin}**?",
          "Promoting **normal physical growth** and the **structural development of the brain and central nervous system**",
          ["Preventing the emergence of deciduous teeth",
           "Causing the skull sutures to fuse prematurely before birth",
           "Converting cartilage directly into skin epithelium"],
          "Adequate thyroxin is indispensable for neuronal myelinogenesis, dendritic branching, and skeletal linear growth during early life.",
          "Thyroxin is essential for physical and nervous system development in children.", spec),
    ]
    return finish(seed, 9, S09, pick(seed, v), "function_analysis", ["thyroxin_bmr_regulation", "thyroxin_growth_development"])


# ----------------------------------------------------------------------------
# 10. Curated Plate: Thyroid Disorders (Goitre & Hypothyroidism)
# ----------------------------------------------------------------------------
S10 = "10_endocrine_plate_thyroid_disorders_goitre_iodine_deficiency"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("thyroid_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What visible medical condition characterized by a swollen, enlarged neck mass results from chronic dietary **iodine deficiency** affecting the organ at pin **{pin}**?",
          "**A simple (endemic) goitre**",
          ["Cushing's syndrome", "Gigantism", "Addison's disease"],
          "Lack of iodine prevents thyroxin synthesis; uninhibited pituitary TSH hypersecretion continually stimulates thyroid follicular hyperplasia, swelling the gland into a goitre.",
          "Iodine deficiency causes thyroid enlargement, producing a goitre.", spec),
        T(f"What severe clinical disorder occurs in infants who suffer from congenital **hyposecretion of thyroxin** from the gland designated by pin **{pin}**?",
          "**Cretinism** (characterized by severe mental retardation, stunted physical growth, and infantile facial features)",
          ["Pituitary dwarfism", "Acromegaly", "Diabetes insipidus"],
          "Untreated infantile hypothyroidism leads to irreversible neurological deficits and dwarfism (cretinism), preventable by neonatal screening and thyroxin replacement.",
          "Congenital thyroxin deficiency in infants causes cretinism.", spec),
        T(f"Which combination of clinical symptoms is characteristic of **hyperthyroidism** (e.g. Graves' disease) affecting the organ at pin **{pin}**?",
          "**Elevated metabolic rate, accelerated heart rate, weight loss, heat intolerance, nervousness, and exophthalmos (protruding eyeballs)**",
          ["Depressed metabolic rate, extreme lethargy, weight gain, and cold intolerance",
           "Massive glucose in urine and excessive thirst",
           "Extremely low blood pressure and bronzed skin pigmentation"],
          "Excessive thyroxin accelerates metabolic rate, manifesting as cardiac palpitations, hyperthermia, weight loss despite increased appetite, and exophthalmos.",
          "Hyperthyroidism causes high BMR, tachycardia, weight loss, and exophthalmos.", spec),
    ]
    return finish(seed, 10, S10, pick(seed, v), "disorder_analysis", ["goitre_iodine_deficiency", "hypothyroidism_cretinism_hyperthyroidism"])


# ----------------------------------------------------------------------------
# 11. Curated Plate: Pancreas (Islets of Langerhans)
# ----------------------------------------------------------------------------
S11 = "11_endocrine_plate_pancreas_islets_of_langerhans"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("pancreas", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the mixed endocrine and exocrine organ designated by pin **{pin}** located along the posterior abdominal wall beneath the stomach:",
          "**The pancreas**", ["The liver", "The spleen", "The gallbladder"],
          "The pancreas is a retroperitoneal gland comprising an exocrine lobular parenchyma and endocrine micro-organs known as the Islets of Langerhans.",
          "The pancreas is situated behind the stomach in the posterior abdomen.", spec),
        T(f"What are the endocrine micro-clusters scattered throughout the tissue of the organ at pin **{pin}** called?",
          "**The Islets of Langerhans**",
          ["The Crypts of Lieberkühn", "Peyer's patches", "Malpighian corpuscles"],
          "The Islets of Langerhans contain alpha, beta, and delta endocrine cells that secrete metabolic hormones directly into pancreatic capillaries.",
          "The Islets of Langerhans are the endocrine cell clusters of the pancreas.", spec),
        T(f"Which two antagonistic hormones are synthesized and secreted by the Islets of Langerhans within the organ at pin **{pin}** to regulate blood glucose?",
          "**Insulin and Glucagon**",
          ["Thyroxin and TSH", "Adrenaline and Noradrenaline", "Aldosterone and Cortisol"],
          "Beta cells secrete insulin to lower blood glucose; alpha cells secrete glucagon to raise blood glucose.",
          "The Islets of Langerhans secrete insulin and glucagon.", spec),
    ]
    return finish(seed, 11, S11, pick(seed, v), "diagram_identification", ["pancreas_islets_of_langerhans", "endocrine_pancreas_anatomy"])


# ----------------------------------------------------------------------------
# 12. Curated Plate: Beta Cells & Insulin Action
# ----------------------------------------------------------------------------
S12 = "12_endocrine_plate_insulin_beta_cells_hypoglycaemic_action"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("pancreas", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Which specific endocrine cells within the organ designated by pin **{pin}** secrete the hypoglycaemic hormone **insulin**?",
          "**Beta ($\beta$) cells** of the Islets of Langerhans",
          ["Alpha ($\alpha$) cells", "Acinar epithelial cells", "Goblet cells"],
          "Beta cells constitute approximately 70% of islet cells and synthesize proinsulin, secreting active insulin in response to rising blood glucose.",
          "Beta cells of the Islets of Langerhans secrete insulin.", spec),
        T(f"How does insulin secreted by the organ at pin **{pin}** act on hepatocytes and skeletal muscle cells to lower blood glucose?",
          "It stimulates **glycogenesis** (converting soluble glucose into insoluble stored glycogen) and increases cellular glucose uptake",
          ["It stimulates glycogenolysis (converting glycogen into free glucose)",
           "It causes the kidneys to excrete all circulating glucose in urine",
           "It converts glucose into carbon monoxide gas in lungs"],
          "Insulin mobilizes GLUT4 transporters to cell surfaces and activates glycogen synthase, converting blood glucose into glycogen and fatty acids.",
          "Insulin stimulates cellular glucose uptake and glycogenesis in liver and muscle.", spec),
        T(f"Under what physiological condition do the beta cells in the organ designated by pin **{pin}** release a surge of insulin into circulation?",
          "When blood glucose concentration **rises above the normal homeostatic set-point** (e.g. shortly after a carbohydrate-rich meal)",
          ["During prolonged fasting when blood glucose drops below 3 mmol/L",
           "When the body is exposed to sub-zero freezing temperatures",
           "During intense aerobic starvation sprint intervals"],
          "Post-prandial hyperglycemia activates beta cell ATP-sensitive $K^+$ channels, depolarizing the membrane and stimulating insulin exocytosis.",
          "Insulin is secreted when blood glucose rises above the normal set-point.", spec),
    ]
    return finish(seed, 12, S12, pick(seed, v), "mechanism_analysis", ["insulin_beta_cells", "insulin_glycogenesis_hypoglycaemic"])


# ----------------------------------------------------------------------------
# 13. Curated Plate: Alpha Cells & Glucagon Action
# ----------------------------------------------------------------------------
S13 = "13_endocrine_plate_glucagon_alpha_cells_hyperglycaemic_action"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("pancreas", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Which endocrine cells in the organ designated by pin **{pin}** secrete the hyperglycaemic hormone **glucagon**?",
          "**Alpha ($\alpha$) cells** of the Islets of Langerhans",
          ["Beta ($\beta$) cells", "Chief cells", "Parietal cells"],
          "Alpha cells secrete glucagon into portal circulation whenever arterial glucose concentrations decline below baseline.",
          "Alpha cells of the Islets of Langerhans secrete glucagon.", spec),
        T(f"How does glucagon secreted by the organ at pin **{pin}** raise blood glucose back to normal during periods of fasting or exercise?",
          "It stimulates hepatocytes in the liver to perform **glycogenolysis** (hydrolyzing stored glycogen into free glucose released into the blood)",
          ["It stimulates muscle cells to absorb all circulating glucose",
           "It forces the kidneys to reabsorb all dietary proteins",
           "It inhibits the liver from releasing any carbohydrates"],
          "Glucagon activates hepatic glycogen phosphorylase via cAMP signaling, releasing free glucose into systemic circulation.",
          "Glucagon stimulates liver glycogenolysis, converting glycogen into blood glucose.", spec),
        T(f"Why are insulin and glucagon described by endocrinologists as **antagonistic hormones**?",
          "They exert **opposing physiological actions on the same homeostatic variable**: insulin lowers blood glucose while glucagon raises it",
          ["They physically bind together to form digestive enzymes",
           "They are synthesized in completely different hemispheres of the brain",
           "They both stimulate the exact same cellular biochemical pathways"],
          "Antagonistic hormones operate in opposing directions around a set-point, providing bidirectional fine-tuning of physiological parameters.",
          "Antagonistic hormones have opposing effects: insulin lowers and glucagon raises blood glucose.", spec),
    ]
    return finish(seed, 13, S13, pick(seed, v), "mechanism_analysis", ["glucagon_alpha_cells", "glucagon_glycogenolysis_hyperglycaemic"])


# ----------------------------------------------------------------------------
# 14. Curated Plate: Diabetes Mellitus (Type 1 vs Type 2)
# ----------------------------------------------------------------------------
S14 = "14_endocrine_plate_diabetes_mellitus_type1_vs_type2"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("pancreas", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What underlying pathophysiology causes **Type 1 Diabetes Mellitus**, an endocrine disorder directly involving the organ at pin **{pin}**?",
          "**Autoimmune destruction of pancreatic beta cells**, resulting in an absolute deficiency of insulin synthesis (usually juvenile onset)",
          ["Desensitization of insulin receptors due to adult obesity",
           "Excessive over-production of glucagon by healthy alpha cells",
           "Bacterial infection of the main pancreatic digestive duct"],
          "Type 1 diabetes is cell-mediated autoimmune destruction of islet beta cells, necessitating life-long exogenous insulin therapy.",
          "Type 1 diabetes involves autoimmune destruction of beta cells, causing insulin deficiency.", spec),
        T(f"How does **Type 2 Diabetes Mellitus** differ fundamentally in origin from Type 1 diabetes regarding the organ at pin **{pin}**?",
          "In Type 2 diabetes, the pancreas secretes insulin, but **target body cells exhibit insulin resistance (reduced receptor sensitivity)**, strongly linked to adult obesity and lifestyle",
          ["In Type 2 diabetes, the pancreas completely disappears from the abdomen",
           "In Type 2 diabetes, beta cells produce thyroid hormones instead",
           "In Type 2 diabetes, patients produce excessive insulin that poisons the kidneys"],
          "Type 2 diabetes features peripheral insulin resistance and progressive beta-cell dysfunction, managed primarily by diet, exercise, and oral hypoglycaemics.",
          "Type 2 diabetes features target cell insulin resistance and lifestyle risk factors.", spec),
        T(f"State THREE cardinal clinical signs of unmanaged **Diabetes Mellitus** resulting from dysfunction of the organ at pin **{pin}**:",
          "**Persistent hyperglycaemia (high blood glucose), glucosuria (glucose in urine), and polyuria (excessive urination due to osmotic diuresis)**",
          ["Low blood glucose, hyperthermia, and inability to produce sweat",
           "Elevated bone density, giant hands, and extreme sleepiness",
           "Blue skin pigmentation, coughing up blood, and rapid hair growth"],
          "High blood glucose exceeds the renal threshold (~10 mmol/L), spilling into urine (glucosuria) and drawing water osmotically (polyuria and compensatory polydipsia).",
          "Diabetes symptoms: persistent hyperglycaemia, glucosuria, and polyuria.", spec),
    ]
    return finish(seed, 14, S14, pick(seed, v), "disorder_analysis", ["diabetes_mellitus_type1_vs_type2", "glucosuria_polyuria_hyperglycaemia"])


# ----------------------------------------------------------------------------
# 15. Curated Plate: Adrenal Glands Anatomy
# ----------------------------------------------------------------------------
S15 = "15_endocrine_plate_adrenal_glands_suprarenal_anatomy"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("adrenal_glands", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the paired, cap-like endocrine organs designated by pin **{pin}** positioned superiorly on top of each kidney:",
          "**The adrenal glands (suprarenal glands)**",
          ["The ovaries", "The testes", "The parathyroid glands"],
          "The adrenal glands are situated retroperitoneally above the superior pole of each kidney, enveloped in protective perirenal adipose capsules.",
          "The adrenal glands are positioned on top of each kidney.", spec),
        T(f"What two anatomically distinct endocrine regions compose each of the organs designated by pin **{pin}**?",
          "An outer glandular **adrenal cortex** and an inner neuroendocrine **adrenal medulla**",
          ["An anterior hypophysis and a posterior infundibulum",
           "An outer follicular isthmus and an inner colloid capsule",
           "A central acinar duct and an external serous epithelium"],
          "The adrenal cortex (mesodermal origin) secretes steroid hormones; the inner medulla (neural crest origin) secretes catecholamines like adrenaline.",
          "Each adrenal gland comprises an outer cortex and an inner medulla.", spec),
        T(f"Which distinct hormones are synthesized by the **cortex** versus the **medulla** of the organ designated by pin **{pin}**?",
          "Cortex: **Aldosterone (and cortisol)**; Medulla: **Adrenaline (and noradrenaline)**",
          ["Cortex: Insulin; Medulla: Glucagon",
           "Cortex: Thyroxin; Medulla: TSH",
           "Cortex: Growth Hormone; Medulla: Prolactin"],
          "The cortex synthesizes mineralocorticoids (aldosterone) and glucocorticoids; the medulla releases fight-or-flight catecholamines.",
          "Adrenal cortex secretes aldosterone; adrenal medulla secretes adrenaline.", spec),
    ]
    return finish(seed, 15, S15, pick(seed, v), "diagram_identification", ["adrenal_gland_anatomy", "cortex_vs_medulla_hormones"])


# ----------------------------------------------------------------------------
# 16. Curated Plate: Adrenal Medulla & Adrenaline Action
# ----------------------------------------------------------------------------
S16 = "16_endocrine_plate_adrenal_medulla_adrenaline_fight_or_flight"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("adrenal_glands", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What emergency hormone is secreted by the inner medulla of the organ at pin **{pin}** during acute danger or emotional stress ('fight-or-flight' response)?",
          "**Adrenaline (epinephrine)**", ["Aldosterone", "Thyroxin", "Insulin"],
          "Sympathetic preganglionic fibers stimulate chromaffin cells in the adrenal medulla to release adrenaline into circulation during acute crisis.",
          "The adrenal medulla secretes adrenaline in fight-or-flight situations.", spec),
        T(f"State TWO vital cardiovascular and respiratory effects triggered by adrenaline released from the organ at pin **{pin}**:",
          "**Accelerates heart rate and stroke volume** (elevating blood pressure) and **dilates bronchioles** (increasing oxygen intake)",
          ["Slows down heart rate to ten beats per minute and constricts bronchioles",
           "Halts all blood flow to the brain and skeletal muscles",
           "Causes breathing to stop completely for five minutes"],
          "Adrenaline binds $\beta_1$ cardiac receptors to boost cardiac output and $\beta_2$ bronchial receptors to expand airways for maximal gas exchange.",
          "Adrenaline increases heart rate, cardiac output, and dilates bronchioles.", spec),
        T(f"How does adrenaline released from the organ at pin **{pin}** affect blood distribution and metabolic energy supply during emergency exertion?",
          "It causes **vasoconstriction in the skin and digestive tract** (diverting blood to skeletal muscles) and triggers **liver glycogenolysis** (elevating blood glucose)",
          ["It redirects all blood flow to the digestive stomach to digest food faster",
           "It turns all circulating glucose into insoluble starch in bone marrow",
           "It induces deep sleep and muscle paralysis"],
          "Selective vasoconstriction ($\alpha_1$) shunts oxygenated blood from viscera to skeletal muscles, while hepatic glycogenolysis fuels anaerobic/aerobic ATP output.",
          "Adrenaline redirects blood to skeletal muscles and elevates blood glucose.", spec),
    ]
    return finish(seed, 16, S16, pick(seed, v), "function_analysis", ["adrenaline_fight_or_flight", "sympathetic_endocrine_activation"])


# ----------------------------------------------------------------------------
# 17. Curated Plate: Adrenal Cortex & Aldosterone
# ----------------------------------------------------------------------------
S17 = "17_endocrine_plate_adrenal_cortex_aldosterone_mineralocorticoid"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_endocrine_plate_spec("adrenal_glands", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Which mineralocorticoid hormone is secreted by the outer cortex of the organ designated by pin **{pin}** to regulate sodium and water balance?",
          "**Aldosterone**", ["Adrenaline", "Thyroxin", "Glucagon"],
          "Zona glomerulosa cells of the adrenal cortex secrete aldosterone under renin-angiotensin-aldosterone system (RAAS) and potassium stimulation.",
          "The adrenal cortex secretes aldosterone to regulate sodium and water balance.", spec),
        T(f"How does aldosterone secreted by the organ at pin **{pin}** act on kidney nephrons to maintain blood pressure and blood volume?",
          "It stimulates the **active reabsorption of sodium ions ($Na^+$) into blood capillaries** from the distal convoluted tubules, with water following passively by osmosis",
          ["It forces all sodium ions to be excreted into the urinary bladder",
           "It stops the glomerulus from filtering any blood plasma",
           "It converts sodium ions into calcium crystals inside the ureter"],
          "Aldosterone up-regulates epithelial sodium channels (ENaC) and basolateral $Na^+/K^+$-ATPases, retaining $Na^+$ and expanding blood volume.",
          "Aldosterone stimulates sodium reabsorption in kidney tubules, with water following by osmosis.", spec),
        T(f"What happens to circulating levels of aldosterone secreted by the organ at pin **{pin}** when blood sodium concentration drops below normal?",
          "Aldosterone secretion **increases significantly** to stimulate greater sodium retention and restore normal electrolyte balance",
          ["Aldosterone secretion ceases entirely until blood sodium reaches zero",
           "Aldosterone is converted directly into adrenaline in the lungs",
           "The adrenal cortex dissolves into the renal pelvis"],
          "Hyponatremia and hypovolemia stimulate aldosterone secretion to conserve sodium and defend arterial blood pressure.",
          "Low blood sodium stimulates increased aldosterone secretion.", spec),
    ]
    return finish(seed, 17, S17, pick(seed, v), "mechanism_analysis", ["aldosterone_mineralocorticoid", "sodium_retention_blood_pressure"])


# ----------------------------------------------------------------------------
# 18. Curated Plate: Gonads (Testes & Ovaries)
# ----------------------------------------------------------------------------
S18 = "18_endocrine_plate_gonads_testes_and_ovaries"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    target = random.Random(seed).choice(["testes", "ovaries"])
    spec = build_endocrine_plate_spec(target, seed)
    pin = spec["target_pin"]
    if target == "testes":
        v = [
            T(f"Which primary male reproductive gonad designated by pin **{pin}** synthesizes and secretes the steroid sex hormone testosterone?",
              "**The testis (plural: testes)**", ["The prostate gland", "The adrenal gland", "The urinary bladder"],
              "Interstitial cells of Leydig situated between seminiferous tubules in the testes produce testosterone under LH stimulation.",
              "The testes secrete testosterone.", spec),
            T(f"What physiological processes are stimulated by testosterone secreted by the organ at pin **{pin}** from puberty onwards?",
              "**Spermatogenesis** (sperm production) and the development of **male secondary sexual characteristics** (deep voice, facial/body hair, muscular growth)",
              ["Uterine endometrial thickening during the luteal phase",
               "The digestion of proteins in the gastric stomach",
               "The synthesis of Antidiuretic Hormone in the distal kidney nephrons"],
              "Testosterone maintains spermatogenic germ cell lines and drives male secondary sexual maturation.",
              "Testosterone stimulates spermatogenesis and male secondary sexual characteristics.", spec),
        ]
    else:
        v = [
            T(f"Which paired female reproductive gonad designated by pin **{pin}** is the site of oogenesis and secretes oestrogen and progesterone?",
              "**The ovary (plural: ovaries)**", ["The uterus", "The Fallopian tube", "The adrenal gland"],
              "Ovaries contain ovarian follicles that produce oestrogen and the post-ovulatory corpus luteum that secretes progesterone.",
              "The ovaries secrete oestrogen and progesterone.", spec),
            T(f"What is the primary physiological role of progesterone secreted by the corpus luteum within the organ at pin **{pin}**?",
              "**Maintaining and vascularizing the uterine endometrium** in preparation for blastocyst implantation and pregnancy",
              ["Stimulating facial hair growth and broadening shoulders",
               "Causing rapid shedding of the endometrium during Day 1 of the cycle",
               "Breaking down stored liver glycogen into free blood glucose"],
              "Progesterone converts proliferative endometrium into a glandular, secretory receptive bed for embryonic implantation.",
              "Progesterone maintains the vascular endometrium for implantation and pregnancy.", spec),
        ]
    return finish(seed, 18, S18, pick(seed, v), "diagram_identification", ["gonadal_hormones", "testes_testosterone_ovaries_estrogen_progesterone"])


# ----------------------------------------------------------------------------
# 19. Negative Feedback Principles: Setpoint & Corrective Loops
# ----------------------------------------------------------------------------
S19 = "19_negative_feedback_principles_setpoint_and_corrective_loops"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the fundamental defining characteristic of a **negative feedback mechanism** in human physiological control systems?",
          "A control mechanism where a **deviation from the normal set-point triggers a corrective response that reverses (opposes) the original change**, restoring the variable back to the set-point",
          ["A mechanism that continuously amplifies and accelerates the original deviation until the organism dies",
           "A system where hormones are only secreted when blood flow completely stops",
           "A mechanism where no cellular receptors are required to detect environmental stimuli"],
          "Negative feedback opposes perturbations: an increase triggers actions that lower the parameter, while a decrease triggers actions that raise it.",
          "Negative feedback opposes deviations, returning the parameter back to its set-point."),
        T("State the FIVE essential functional components of a generalized biological negative feedback control loop in correct sequence:",
          "**Set-point $\\rightarrow$ Stimulus (Deviation) $\\rightarrow$ Receptor (Detector) $\\rightarrow$ Control Centre $\\rightarrow$ Effector $\\rightarrow$ Corrective Response**",
          ["Effector $\\rightarrow$ Set-point $\\rightarrow$ Muscle $\\rightarrow$ Gland $\\rightarrow$ Waste product",
           "Receptor $\\rightarrow$ Digestion $\\rightarrow$ Ingestion $\\rightarrow$ Excretion $\\rightarrow$ Set-point",
           "Stimulus $\\rightarrow$ Mutation $\\rightarrow$ Speciation $\\rightarrow$ Evolution $\\rightarrow$ Adaptation"],
          "A detector registers deviation from a reference set-point, sending signals to an integrator/control center that commands effectors to execute a corrective response.",
          "Components: set-point, stimulus, receptor, control centre, effector, corrective response."),
        T("How does a **positive feedback mechanism** differ fundamentally from negative feedback, and what is a CAPS Life Sciences example of positive feedback?",
          "Positive feedback **amplifies and reinforces the initial deviation** away from the set-point (e.g. **oxytocin release during labor contractions** or the LH surge prior to ovulation)",
          ["Positive feedback always cools the human body down during exercise",
           "Positive feedback prevents all hormones from being synthesized",
           "Positive feedback operates exclusively in dead mineralized skeletal bone tissue"],
          "Unlike homeostatic negative feedback that stabilizes variables, positive feedback drives processes to an explosive completion (parturition).",
          "Positive feedback amplifies deviations to completion, such as oxytocin during labor."),
    ]
    return finish(seed, 19, S19, pick(seed, v), "concept_explanation", ["negative_feedback_model", "setpoint_receptor_effector_loop"])


# ----------------------------------------------------------------------------
# 20. Thyroxin-TSH Negative Feedback Loop
# ----------------------------------------------------------------------------
S20 = "20_thyroxin_tsh_negative_feedback_loop_pituitary_thyroid_axis"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = thyroxin_feedback_svg(r)
    v = [
        T("In the hypothalamic-pituitary-thyroid axis, which endocrine sequence restores metabolic balance when circulating thyroxin concentrations drop?",
          "The adenohypophysis releases thyroid-stimulating hormone (TSH), prompting follicular cells to synthesize tetraiodothyronine",
          ["The adrenal cortex releases adrenaline to dissolve excess glycogen",
           "The neurohypophysis excretes antidiuretic hormone into gastric juice",
           "Parathyroid hormone converts calcitonin into digestive enzymes"],
          "Decreased thyroid hormone reduces negative feedback on anterior pituitary thyrotrophs, accelerating TSH release to stimulate follicular synthesis.",
          "TSH secretion stimulates thyroid follicular synthesis when thyroxin drops.", spec),
        T("How does an excess of circulating thyroxin prevent metabolic runaway in a healthy individual?",
          "It exerts negative feedback directly on anterior pituitary thyrotrophs, suppressing further TSH secretion",
          ["It forces renal podocytes to excrete red blood cells",
           "It stimulates pancreatic alpha cells to synthesize glucagon",
           "It induces immediate skeletal muscle atrophy"],
          "Elevated thyroxin binds nuclear thyroid hormone receptors in the pituitary, repressing TSH beta-subunit transcription.",
          "Thyroxin suppresses pituitary TSH secretion via negative feedback.", spec),
        T("What physiological parameter is stabilized by continuous reciprocal feedback between the pituitary gland and thyroid follicular tissue?",
          "Basal metabolic rate (BMR) and cellular oxygen consumption across systemic tissues",
          ["Total body skeletal height in fully grown adults",
           "Blood sodium concentration in distal convoluted tubules",
           "Gastric hydrochloric acid secretion during meals"],
          "Negative feedback maintains stable thyroid hormone concentrations, preserving optimal mitochondrial respiration and basal energy expenditure.",
          "Negative feedback stabilizes BMR and cellular respiration.", spec),
    ]
    return finish(seed, 20, S20, pick(seed, v), "mechanism_analysis", ["thyroxin_tsh_negative_feedback", "pituitary_thyroid_axis"])


# ----------------------------------------------------------------------------
# 21. Hypothyroidism & Elevated TSH Feedback Response
# ----------------------------------------------------------------------------
S21 = "21_hypothyroidism_feedback_response_elevated_tsh"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = thyroxin_feedback_svg(r)
    v = [
        T("In a clinical patient diagnosed with **primary hypothyroidism** (underactive thyroid gland), what blood test result is expected regarding **TSH and thyroxin levels**?",
          "**Abnormally LOW thyroxin** combined with **markedly ELEVATED blood TSH**",
          ["Abnormally high thyroxin combined with zero TSH",
           "Both thyroxin and TSH are completely absent from the blood",
           "Both thyroxin and TSH are ten times higher than normal"],
          "A failing thyroid cannot produce thyroxin; the absence of thyroxin negative feedback causes the pituitary to produce compensatory high TSH.",
          "Primary hypothyroidism features low thyroxin and high TSH due to lack of negative feedback.", spec),
        T("Why does a patient suffering from hypothyroidism typically present with **fatigue, weight gain, extreme cold intolerance, and sluggish reflexes**?",
          "Low thyroxin **depresses the basal metabolic rate (BMR)**, slowing cellular respiration, reducing metabolic heat production, and decreasing energy turnover",
          ["Low thyroxin causes the lungs to breathe out pure carbon monoxide",
           "Low thyroxin forces skeletal muscles to dissolve into liquid fat",
           "Low thyroxin prevents the heart from receiving any nerve impulses"],
          "Deficient thyroxin depresses mitochondrial respiration; fewer calories are burned as heat, causing cold intolerance and weight gain.",
          "Low thyroxin slows BMR, reducing energy expenditure and body heat generation.", spec),
        T("In adult patients, what severe edematous dermatological condition characterized by dry skin, facial puffiness, and swelling can develop from chronic unmanaged hypothyroidism?",
          "**Myxoedema**", ["Gigantism", "Acromegaly", "Diabetes insipidus"],
          "Severe adult hypothyroidism leads to myxoedema, characterized by subcutaneous mucopolysaccharide deposition and periorbital edema.",
          "Severe adult hypothyroidism causes myxoedema with facial puffiness and dry skin.", spec),
    ]
    return finish(seed, 21, S21, pick(seed, v), "clinical_analysis", ["hypothyroidism_elevated_tsh", "myxoedema_low_bmr"])


# ----------------------------------------------------------------------------
# 22. Hyperthyroidism & Suppressed TSH Feedback Response
# ----------------------------------------------------------------------------
S22 = "22_hyperthyroidism_feedback_response_suppressed_tsh"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = thyroxin_feedback_svg(r)
    v = [
        T("In a patient diagnosed with **hyperthyroidism** (e.g. Graves' disease), what characteristic pattern of blood hormone concentrations is detected in pathology lab tests?",
          "**Abnormally HIGH blood thyroxin** combined with **severely SUPPRESSED (near zero) blood TSH**",
          ["Extremely low thyroxin combined with massive TSH",
           "Both thyroxin and TSH are completely undetectable",
           "Normal thyroxin combined with massive adrenaline concentrations"],
          "Autonomous excessive thyroxin secretion exerts massive continuous negative feedback on anterior pituitary thyrotrophs, shutting down TSH release.",
          "Hyperthyroidism exhibits high thyroxin and suppressed TSH due to excessive negative feedback.", spec),
        T("Why does a hyperthyroid patient suffer from **weight loss despite an increased appetite, persistent sweating, and heat intolerance**?",
          "Excessive thyroxin causes an **abnormally elevated BMR**, accelerating cellular respiration and generating excessive metabolic heat that the body struggles to dissipate",
          ["Excess thyroxin destroys the gastrointestinal tract lining completely",
           "Excess thyroxin converts all body water into pure alcohol",
           "Excess thyroxin prevents dietary glucose from entering blood capillaries"],
          "Hypermetabolism burns caloric reserves rapidly, producing surplus calorigenic heat that manifests as profuse sweating and heat intolerance.",
          "Excess thyroxin accelerates BMR, causing calorigenic heat excess and rapid weight loss.", spec),
        T("What ocular clinical feature (termed **exophthalmos**) frequently characterizes patients suffering from autoimmune Graves' hyperthyroidism?",
          "**Protruding, bulging eyeballs** caused by retro-orbital connective tissue inflammation and swelling",
          ["Complete loss of both pupils and iris color",
           "The eyeballs turn opaque white like solid bone",
           "The eyelashes grow five centimeters long overnight"],
          "Graves' orbitopathy causes autoimmune cytokine-mediated fibroblast proliferation and mucopolysaccharide accumulation in retro-orbital adipose spaces.",
          "Exophthalmos is the protrusion of eyeballs due to retro-orbital inflammation in Graves' disease.", spec),
    ]
    return finish(seed, 22, S22, pick(seed, v), "clinical_analysis", ["hyperthyroidism_suppressed_tsh", "graves_disease_exophthalmos"])


# ----------------------------------------------------------------------------
# 23. Dietary Iodine Deficiency & Endemic Goitre Mechanism
# ----------------------------------------------------------------------------
S23 = "23_dietary_iodine_deficiency_and_endemic_goitre_mechanism"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = thyroxin_feedback_svg(r)
    v = [
        T("Explain the step-by-step physiological mechanism by which **dietary iodine deficiency** causes the formation of a **goitre**:",
          "Without iodine, the thyroid cannot synthesize thyroxin $\\rightarrow$ Lack of thyroxin removes negative feedback on the pituitary $\\rightarrow$ Pituitary secretes **chronic, excessive TSH** $\\rightarrow$ Continuous TSH overstimulates thyroid follicular cells, causing **glandular hyperplasia and swelling (goitre)**",
          ["Iodine deficiency causes calcium crystals to clog the thyroid duct, causing swelling",
           "Iodine deficiency causes thyroid cells to convert into adipose tissue cells",
           "Iodine deficiency makes the throat muscles contract into an irreversible cramp"],
          "The absence of the final product (thyroxin) leaves the pituitary uninhibited; relentless high TSH drives follicular cell proliferation, swelling the neck.",
          "Lack of iodine prevents thyroxin synthesis; uninhibited TSH overstimulates thyroid hypertrophy (goitre).", spec),
        T("In an individual with an iodine-deficiency goitre, will their circulating blood **TSH level** be abnormally high, normal, or abnormally low?",
          "**Abnormally HIGH**, because low circulating thyroxin fails to exert negative feedback inhibition on pituitary TSH secretion",
          ["Abnormally low, because iodine is required to build the TSH protein molecule",
           "Zero, because the pituitary gland dies in the absence of iodine",
           "Completely normal at all times"],
          "Because thyroxin is deficient, negative feedback is lost; the anterior pituitary continuously pumps out TSH to stimulate the thyroid.",
          "TSH is abnormally high due to the lack of thyroxin negative feedback inhibition.", spec),
        T("What public health intervention has successfully eliminated endemic iodine-deficiency goitre in South Africa and globally?",
          "**Mandatory iodization of commercial table salt ($KI$ or $KIO_3$)**",
          ["Adding chlorine gas to domestic drinking water supplies",
           "Banning all seafood and seaweed consumption in inland areas",
           "Vaccinating infants against thyroid viruses"],
          "Iodized salt provides a universal, cost-effective source of dietary iodide, ensuring adequate substrate for thyroxin synthesis.",
          "Universal iodization of table salt prevents endemic goitre.", spec),
    ]
    return finish(seed, 23, S23, pick(seed, v), "mechanism_analysis", ["goitre_formation_mechanism", "iodine_deficiency_high_tsh"])


# ----------------------------------------------------------------------------
# 24. Thermoregulation & Thyroxin Metabolic Adaptation
# ----------------------------------------------------------------------------
S24 = "24_temperature_regulation_interaction_with_thyroxin_metabolism"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("When a human is exposed to **prolonged, chronic cold environmental temperatures** over several weeks, how does the endocrine system adapt to maintain body temperature?",
          "The hypothalamus stimulates increased TSH release from the pituitary $\\rightarrow$ Thyroid secretes **MORE thyroxin** $\\rightarrow$ Elevated thyroxin **accelerates BMR and non-shivering thermogenesis**, generating additional metabolic body heat",
          ["The thyroid shuts down completely to prevent heat loss through the neck",
           "The pancreas converts all circulating blood into solid ice crystals",
           "The pituitary gland secretes massive amounts of insulin to freeze muscle cells"],
          "Prolonged cold acclimation activates the hypothalamic-pituitary-thyroid axis, up-regulating thyroxin to elevate cellular metabolic heat output.",
          "Chronic cold stimulates thyroxin secretion, elevating BMR to produce metabolic heat."),
        T("How does the metabolic role of **thyroxin** in thermoregulation differ from the immediate response of the **nervous system** during acute cold exposure?",
          "Nervous responses are **immediate (shivering, cutaneous vasoconstriction within seconds)**; thyroxin-mediated metabolic acclimation is **delayed and sustained (taking days or weeks to alter BMR)**",
          ["Thyroxin produces rapid shivering, while the nervous system secretes sweat",
           "The nervous system cools the body down, while thyroxin only warms the heart",
           "There is no difference; both operate within one millisecond"],
          "Nerves govern acute, emergency thermoregulatory reflexes (shivering); thyroxin drives long-term biochemical adaptations in basal respiration.",
          "Nervous response is immediate (shivering/vasoconstriction); thyroxin adaptation is prolonged (elevated BMR)."),
        T("In mammalian brown adipose tissue (BAT), what mitochondrial protein is activated to uncouple electron transport and generate pure heat under hormonal stimulation?",
          "**Thermogenin (Uncoupling Protein 1 / UCP1)**",
          ["ATP synthase", "Hemoglobin", "Cytochrome oxidase exclusively"],
          "UCP1 dissipates the proton gradient as heat rather than synthesizing ATP, enabling non-shivering thermogenesis during cold challenge.",
          "Thermogenin (UCP1) uncouples mitochondrial respiration to generate metabolic heat."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "adaptation_analysis", ["cold_acclimation_thyroxin", "shivering_vs_metabolic_thermogenesis"])


# ----------------------------------------------------------------------------
# 25. Clinical Management: Synthetic Thyroxin Replacement
# ----------------------------------------------------------------------------
S25 = "25_endocrine_disruptors_and_synthetic_thyroid_hormone_replacement"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the standard clinical treatment prescribed to patients suffering from **hypothyroidism** or whose thyroid gland was surgically removed?",
          "Daily oral administration of **synthetic thyroxin (levothyroxine / synthetic $T_4$)** to restore normal circulating hormone levels",
          ["Subcutaneous insulin injections before every meal",
           "Daily blood transfusions to supply donor thyroxin",
           "Inhaling concentrated iodine gas through an oxygen mask"],
          "Oral levothyroxine replaces deficient endogenous hormone, normalizing BMR, resolving fatigue, and re-establishing pituitary feedback.",
          "Hypothyroidism is managed with oral synthetic thyroxin (levothyroxine)."),
        T("How does therapeutic administration of **synthetic levothyroxine** affect circulating **TSH levels** in a hypothyroid patient?",
          "It **normalizes TSH levels** by restoring the missing negative feedback inhibition on the anterior pituitary gland",
          ["It causes TSH levels to multiply ten times higher",
           "It eliminates all TSH from the pituitary genome permanently",
           "It has no effect whatsoever on TSH secretion"],
          "Supplying exogenous thyroxin restores physiological negative feedback on pituitary thyrotrophs, dropping elevated TSH back to normal.",
          "Synthetic thyroxin restores negative feedback, normalizing elevated TSH levels."),
        T("What danger exists if a patient takes an **excessive dosage of synthetic levothyroxine** over a prolonged period?",
          "They can induce **iatrogenic (drug-induced) hyperthyroidism**, experiencing cardiac palpitations, osteoporosis, weight loss, and anxiety",
          ["They will develop severe infantile cretinism",
           "Their blood glucose will plummet to zero",
           "Their pituitary gland will expand to the size of a grapefruit"],
          "Excessive levothyroxine overdosing mimics Graves' hyperthyroidism, stressing the myocardium and causing bone mineral demineralization.",
          "Overdosing on synthetic thyroxin causes drug-induced hyperthyroidism and tachycardia."),
    ]
    return finish(seed, 25, S25, pick(seed, v), "clinical_analysis", ["levothyroxine_replacement_therapy", "restoration_of_tsh_feedback"])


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
