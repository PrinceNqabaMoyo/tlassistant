"""Subskills 26 to 50 for Grade 12 Life Sciences: The human endocrine system and homeostasis.

Covers:
- Blood glucose regulation (homeostatic range, insulin hyperglycaemic loop, glucagon hypoglycaemic loop, glycogenesis vs glycogenolysis, diabetes diagnostics & complications)
- Thermoregulation (core temperature ~37°C setpoint, cutaneous vasodilation, sweat gland evaporative cooling, cutaneous vasoconstriction, erector pili pilomotor reflex, shivering thermogenesis, heatstroke vs hypothermia)
- Osmoregulation (hypothalamic osmoreceptors, ADH water reabsorption in collecting ducts, dilute vs concentrated urine, diabetes insipidus, alcohol/caffeine diuretics)
- Salt homeostasis (adrenal cortex aldosterone secretion, sodium reabsorption in distal convoluted tubules, blood volume and pressure maintenance)
- Carbon dioxide and blood pH regulation (carbonic acid buffer system, exercise hypercapnia and acidosis, chemoreceptors in medulla oblongata, carotid and aortic bodies, hyperventilation corrective response, integrated exercise response)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_endocrine_homeostasis_common import (
    T,
    finish,
    pick,
    glucose_insulin_glucagon_svg,
    skin_thermoregulation_svg,
    osmoregulation_adh_svg,
    blood_co2_ph_loop_svg,
)


# ----------------------------------------------------------------------------
# 26. Blood Glucose Homeostatic Range & Set-Point
# ----------------------------------------------------------------------------
S26 = "26_blood_glucose_homeostatic_range_and_setpoint"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the normal physiological homeostatic range for blood glucose in a healthy, fasting human?",
          "**Approximately 3,5 to 5,5 mmol/L (or 70 to 100 mg/dL)**",
          ["15,0 to 25,0 mmol/L", "0,1 to 0,5 mmol/L", "100 to 200 mmol/L"],
          "Under fasting conditions, tight endocrine regulation maintains circulating glucose strictly between 3,5 and 5,5 mmol/L.",
          "Normal fasting blood glucose is maintained between 3,5 and 5,5 mmol/L.", None),
        T("Why must blood glucose concentration be maintained strictly above 3,5 mmol/L at all times?",
          "**Brain neurons depend almost entirely on a continuous supply of blood glucose** for aerobic ATP production and cannot store glycogen",
          ["Red blood cells burst when glucose concentration is low",
           "Low glucose causes bones to instantly demineralize",
           "Kidneys can only filter blood when glucose is above 10 mmol/L"],
          "The brain lacks substantial glycogen reserves; severe hypoglycaemia (<2,5 mmol/L) rapidly induces neuroglycopenia, seizures, and coma.",
          "Brain neurons require a continuous glucose supply because they cannot store glycogen.", None),
        T("What term designates the medical condition where blood glucose drops dangerously below normal physiological limits?",
          "**Hypoglycaemia**", ["Hyperglycaemia", "Glucosuria", "Ketoacidosis"],
          "Hypoglycaemia is abnormally low blood glucose, triggering sympathetic compensatory responses (tremors, sweating, tachycardia).",
          "Hypoglycaemia is blood glucose falling below normal physiological boundaries.", None),
    ]
    return finish(seed, 26, S26, pick(seed, v), "concept_explanation", ["blood_glucose_setpoint", "hypoglycaemia_brain_dependency"])


# ----------------------------------------------------------------------------
# 27. Hyperglycaemia Corrective Loop (Insulin)
# ----------------------------------------------------------------------------
S27 = "27_hyperglycaemia_corrective_loop_insulin_secretion"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = glucose_insulin_glucagon_svg(r)
    v = [
        T("Describe the corrective negative feedback sequence triggered when blood glucose **rises above normal** following a carbohydrate meal:",
          "Beta cells in the Islets of Langerhans detect high glucose $\\rightarrow$ Secrete **MORE INSULIN** into the blood $\\rightarrow$ Insulin stimulates **liver and muscle cells to absorb glucose and perform glycogenesis** $\\rightarrow$ Blood glucose drops back to normal set-point",
          ["Alpha cells secrete glucagon to break down glycogen into glucose",
           "The kidneys excrete all blood plasma into the urinary bladder",
           "The stomach stops absorbing water to dilute the bloodstream"],
          "High glucose triggers beta-cell insulin secretion; insulin promotes glucose uptake and hepatic glycogenesis, restoring normoglycaemia.",
          "Rising blood glucose triggers beta cells to secrete insulin, promoting glycogenesis.", spec),
        T("Which primary target organs absorb glucose from the blood and convert it into stored glycogen in response to insulin?",
          "The **liver (hepatocytes)** and **skeletal muscles**",
          ["The lungs and vocal cords", "The cerebral cortex and retinas exclusively", "The outer skin epidermis and nails"],
          "Insulin activates glycogen synthase in hepatocytes and skeletal myocytes, storing surplus carbohydrates as glycogen.",
          "The liver and skeletal muscles are the primary targets storing glycogen under insulin.", spec),
        T("How does insulin accelerate the transport of glucose into resting skeletal muscle and adipose cells across their plasma membranes?",
          "It stimulates the translocation and insertion of **GLUT4 glucose transporter carrier proteins** into the cell surface membrane",
          ["It dissolves the cell membrane so glucose flows in through open tears",
           "It creates micro-pores using digestive hydrochloric acid",
           "It binds glucose molecules to carbon dioxide gas bubbles"],
          "Insulin receptor phosphorylation mobilizes intracellular vesicles containing GLUT4 transporters to fuse with the sarcolemma/adipocyte membrane.",
          "Insulin mobilizes GLUT4 transporters to the cell membrane to facilitate glucose uptake.", spec),
    ]
    return finish(seed, 27, S27, pick(seed, v), "mechanism_analysis", ["hyperglycaemia_insulin_loop", "glut4_glucose_uptake_glycogenesis"])


# ----------------------------------------------------------------------------
# 28. Hypoglycaemia Corrective Loop (Glucagon)
# ----------------------------------------------------------------------------
S28 = "28_hypoglycaemia_corrective_loop_glucagon_secretion"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = glucose_insulin_glucagon_svg(r)
    v = [
        T("Describe the corrective homeostatic response that occurs when blood glucose **drops below normal** during fasting or strenuous exercise:",
          "Alpha cells in the Islets of Langerhans detect low glucose $\\rightarrow$ Secrete **MORE GLUCAGON** $\\rightarrow$ Glucagon stimulates the **liver to perform glycogenolysis** (hydrolyzing glycogen into glucose) $\\rightarrow$ Glucose released into blood $\\rightarrow$ Blood glucose rises back to normal",
          ["Beta cells secrete massive amounts of insulin to store all remaining glucose",
           "The brain shuts down all cellular respiration permanently",
           "The kidneys produce concentrated glucose from urine waste"],
          "Hypoglycaemia triggers alpha-cell glucagon release; glucagon stimulates hepatic glycogenolysis, restoring normoglycaemia.",
          "Low blood glucose stimulates alpha cells to secrete glucagon, inducing glycogenolysis.", spec),
        T("Why does muscle glycogen NOT directly contribute to raising blood glucose during glucagon-mediated corrective responses?",
          "Muscle cells **lack the enzyme glucose-6-phosphatase**, so phosphorylated glucose cannot cross the muscle cell membrane into the bloodstream and is used locally",
          ["Muscle glycogen is poisonous to the heart and kidneys",
           "Muscle cells destroy all glycogen whenever glucagon is present",
           "Muscle glycogen can only be converted into carbon monoxide"],
          "Because myocytes lack glucose-6-phosphatase, muscle glycogen is trapped for internal contraction; the liver alone buffers systemic blood glucose.",
          "Muscle cells lack glucose-6-phosphatase; only the liver releases free glucose into blood.", spec),
        T("In addition to glycogenolysis, what secondary metabolic pathway does glucagon stimulate in hepatocytes to synthesize glucose from non-carbohydrate precursors (amino acids, glycerol)?",
          "**Gluconeogenesis**", ["Glycolysis", "Lipogenesis", "Protein translation"],
          "Gluconeogenesis is the hepatic de novo synthesis of glucose from lactate, glycerol, and glucogenic amino acids under glucagon stimulation.",
          "Gluconeogenesis is the synthesis of glucose from non-carbohydrate sources by the liver.", spec),
    ]
    return finish(seed, 28, S28, pick(seed, v), "mechanism_analysis", ["hypoglycaemia_glucagon_loop", "hepatic_glycogenolysis_gluconeogenesis"])


# ----------------------------------------------------------------------------
# 29. Biochemical Pathways: Glycogenesis vs Glycogenolysis
# ----------------------------------------------------------------------------
S29 = "29_biochemical_pathways_glycogenesis_vs_glycogenolysis"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = glucose_insulin_glucagon_svg(r)
    v = [
        T("Contrast the biochemical terms **glycogenesis** and **glycogenolysis** in carbohydrate metabolism:",
          "**Glycogenesis** is the synthesis of insoluble glycogen from soluble glucose (promoted by **insulin**); **Glycogenolysis** is the breakdown of glycogen into glucose (promoted by **glucagon**)",
          ["Glycogenesis is the breakdown of proteins; Glycogenolysis is the synthesis of DNA",
           "Glycogenesis occurs only in plants; Glycogenolysis occurs only in bacteria",
           "Glycogenesis raises blood glucose; Glycogenolysis lowers blood glucose"],
          "Glycogenesis (glucose $\\rightarrow$ glycogen) stores glucose; glycogenolysis (glycogen $\\rightarrow$ glucose) mobilizes stored energy.",
          "Glycogenesis converts glucose to glycogen (insulin); Glycogenolysis converts glycogen to glucose (glucagon).", spec),
        T("Which cellular polysaccharide serves as the primary animal storage form of glucose stored compactly in the liver and skeletal muscles?",
          "**Glycogen**", ["Cellulose", "Starch", "Chitin"],
          "Glycogen is a highly branched $\\alpha$-D-glucose polymer optimized for rapid enzymatic mobilization during metabolic demand.",
          "Glycogen is the branched storage polysaccharide in animals.", spec),
        T("Why is storing glucose as insoluble **glycogen** rather than free glucose molecules within hepatocytes osmotically advantageous?",
          "Insoluble glycogen exerts **negligible osmotic pressure**, preventing hepatocytes from swelling and lysing by drawing in excess water",
          ["Glycogen dissolves completely in lipid cell membranes",
           "Glycogen allows liver cells to float on top of blood plasma",
           "Free glucose would instantly escape through the skin as sweat"],
          "Thousands of glucose units condensed into single glycogen granules minimize intracellular osmolarity, averting osmotic lysis.",
          "Insoluble glycogen prevents excessive osmotic water entry into hepatocytes.", spec),
    ]
    return finish(seed, 29, S29, pick(seed, v), "biochemical_pathways", ["glycogenesis_vs_glycogenolysis", "glycogen_osmotic_advantage"])


# ----------------------------------------------------------------------------
# 30. Diabetes Diagnostics: Fasting Glucose & OGTT
# ----------------------------------------------------------------------------
S30 = "30_diabetes_mellitus_diagnostic_tests_fasting_glucose_and_ogtt"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In clinical diagnostic criteria, what **fasting blood glucose level** confirms a diagnosis of Diabetes Mellitus?",
          "A fasting blood glucose level persistently **equal to or exceeding 7,0 mmol/L** (126 mg/dL)",
          ["A fasting blood glucose level between 4,0 and 5,0 mmol/L",
           "A fasting blood glucose level below 2,0 mmol/L",
           "Any blood glucose level that remains perfectly stable for 24 hours"],
          "According to WHO diagnostic thresholds, a verified fasting plasma glucose $\\ge 7,0$ mmol/L indicates Diabetes Mellitus.",
          "Fasting blood glucose $\\ge 7,0$ mmol/L indicates Diabetes Mellitus.", None),
        T("During an **Oral Glucose Tolerance Test (OGTT)**, a patient drinks a standardized 75 g glucose solution. What blood glucose curve distinguishes a diabetic patient from a healthy individual?",
          "In a diabetic patient, blood glucose rises to **abnormally high levels (>11,1 mmol/L at 2 hours) and remains elevated for hours**, failing to return to baseline",
          ["In a diabetic patient, blood glucose drops to zero within five minutes",
           "In a diabetic patient, the glucose curve is identical to a healthy person",
           "In a diabetic patient, blood glucose turns into pure lactic acid"],
          "Defective insulin secretion or severe insulin resistance impairs clearance, keeping post-challenge glucose $>11,1$ mmol/L at 2 hours.",
          "In diabetes, blood glucose spikes higher and fails to return to baseline at 2 hours.", None),
        T("Why does a simple **urine glucose test strip (e.g. Clinistix)** turn positive (glucosuria) in an untreated diabetic patient?",
          "Blood glucose exceeds the **renal threshold (~10 mmol/L)**, overwhelming the carrier proteins in proximal tubules so excess glucose spills into urine",
          ["The urinary bladder secretes its own glucose directly into urine",
           "The kidneys convert urea into glucose to conserve water",
           "The patient's ureters have dissolved from high acidity"],
          "When tubular transport maximum ($T_m$) for glucose is saturated, un-reabsorbed glucose flows into the loop of Henle and bladder.",
          "Glucosuria occurs when blood glucose exceeds the renal threshold of proximal tubules.", None),
    ]
    return finish(seed, 30, S30, pick(seed, v), "diagnostic_analysis", ["fasting_glucose_threshold", "ogtt_renal_threshold_glucosuria"])


# ----------------------------------------------------------------------------
# 31. Diabetes Clinical Complications: Ketoacidosis & Vascular Damage
# ----------------------------------------------------------------------------
S31 = "31_diabetes_clinical_complications_ketoacidosis_and_vascular_damage"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In untreated Type 1 Diabetes, why does the body begin breaking down fats rapidly, leading to the life-threatening condition **Diabetic Ketoacidosis (DKA)**?",
          "Because cells **cannot absorb glucose without insulin**, they starve metabolically and resort to **excessive fat catabolism**, generating acidic ketone bodies that drop blood pH",
          ["Because excessive insulin dissolves all body fat into glucose",
           "Because the liver stops filtering blood entirely",
           "Because the pancreas starts producing hydrochloric acid"],
          "Insulin lack forces cellular starvation; uninhibited lipolysis floods the liver with fatty acids, generating acidic ketones (acetoacetate, $\\beta$-hydroxybutyrate).",
          "Without insulin, cells starve of glucose and burn fats, generating acidic ketone bodies (DKA).", None),
        T("Why does chronic, uncontrolled high blood glucose over years cause long-term vascular complications such as **blindness (retinopathy), kidney failure (nephropathy), and amputations**?",
          "High glucose causes **microvascular damage to delicate capillary walls**, inducing endothelial dysfunction, thickening basement membranes, and occluding blood flow to vital tissues",
          ["High glucose makes blood vessels turn into rigid bone",
           "High glucose forces red blood cells to divide by meiosis",
           "High glucose attracts bacteria that digest blood vessel walls"],
          "Chronic hyperglycaemia drives advanced glycation end-products (AGEs) and sorbitol pathway flux, destroying microvascular capillary beds.",
          "Chronic hyperglycaemia damages capillary microvasculature, impairing perfusion to retinas, kidneys, and extremities.", None),
        T("Why do untreated diabetic patients experience **extreme, unquenchable thirst (polydipsia)**?",
          "Glucosuria creates high osmotic pressure in nephron filtrate, causing **osmotic diuresis (polyuria)**; massive water loss dehydrates tissues and stimulates the brain thirst centre",
          ["Glucose coats the tongue and physically absorbs all mouth saliva before swallowing",
           "The stomach requires ten litres of water to digest insulin",
           "The kidneys cannot produce urine without drinking water continuously"],
          "Unabsorbed luminal glucose draws water osmotically into urine (polyuria); resultant hypovolemia and hyperosmolarity trigger relentless polydipsia.",
          "Osmotic water loss in urine (polyuria) triggers dehydration and excessive thirst (polydipsia).", None),
    ]
    return finish(seed, 31, S31, pick(seed, v), "clinical_analysis", ["diabetic_ketoacidosis", "microvascular_complications_polydipsia"])


# ----------------------------------------------------------------------------
# 32. Thermoregulation Set-Point & Core Body Temperature (~37°C)
# ----------------------------------------------------------------------------
S32 = "32_thermoregulation_core_body_temperature_setpoint_37c"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the normal homeostatic set-point for human **core body temperature**?",
          "**Approximately 37,0 °C (acceptable physiological range: 36,5 °C to 37,5 °C)**",
          ["25,0 °C", "45,0 °C", "100,0 °C"],
          "Human core organs are maintained around ~37,0 °C, balancing metabolic heat production with environmental heat exchange.",
          "Normal core body temperature set-point is approximately 37,0 °C.", None),
        T("Where is the primary **thermoregulatory control centre** situated in the human central nervous system?",
          "The **hypothalamus** in the brain",
          ["The cerebellum", "The medulla oblongata", "The spinal cord lumbar region"],
          "The preoptic anterior hypothalamus functions as the body's central thermostat, comparing temperature signals against the ~37 °C reference.",
          "The hypothalamus is the primary thermoregulatory control centre in the brain.", None),
        T("Why is maintaining core temperature within narrow boundaries vital for human cellular biochemistry?",
          "Temperatures above 41 °C **denature essential metabolic enzymes**, while temperatures below 34 °C **slow down enzyme-substrate collision rates** to fatal levels",
          ["High temperatures freeze cellular cytoplasm into solid ice",
           "Low temperatures make DNA molecules replicate a thousand times faster",
           "Core temperature changes alter the number of chromosomes in cells"],
          "Protein tertiary conformation relies on weak bonds disrupted by hyperthermia; hypothermia reduces molecular kinetic energy, arresting vital metabolism.",
          "Extreme temperatures denature enzymes or drastically depress enzymatic reaction kinetics.", None),
    ]
    return finish(seed, 32, S32, pick(seed, v), "concept_explanation", ["thermoregulation_setpoint_37c", "hypothalamus_thermostat_enzymes"])


# ----------------------------------------------------------------------------
# 33. Cutaneous Vasodilation & Radiation Heat Loss
# ----------------------------------------------------------------------------
S33 = "33_cutaneous_vasodilation_in_high_temperature_heat_loss"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = skin_thermoregulation_svg(r)
    v = [
        T("When core body temperature rises above 37 °C on a hot day or during exercise, how do skin blood vessels respond to promote heat dissipation?",
          "Cutaneous arterioles **vasodilate (widen)**: precapillary sphincter muscles relax, allowing a **large volume of warm blood to flow through superficial capillaries near the skin surface**, maximizing heat loss by radiation and convection",
          ["Cutaneous arterioles constrict to zero diameter, blocking all blood flow to the skin",
           "Blood vessels in the skin rupture to allow blood to evaporate directly",
           "Arterioles convert all warm blood into cold lymph fluid"],
          "Sympathetic vasodilator withdrawal relaxes arteriolar smooth muscle; blood rushes into superficial capillary loops, radiating heat away from the body.",
          "Vasodilation increases blood flow to superficial skin capillaries, maximizing radiation heat loss.", spec),
        T("Why does a person's skin appear visibly **flushed and red** when they are overheated or exercising strenuously?",
          "The extensive **vasodilation of superficial dermal capillary beds** engorges the skin near the surface with oxygenated red blood",
          ["Blood pigments chemically change from red to bright orange in heat",
           "The epidermis produces red melanin pigments within five seconds",
           "Subcutaneous fat melts and stains the surface of the skin"],
          "Engorgement of superficial papillary dermal capillary loops with warm arterial blood produces the characteristic flushed erythema.",
          "Flushed skin is caused by increased blood volume flowing through dilated surface capillaries.", spec),
        T("Through which physical heat transfer mechanisms is body heat lost from dilated cutaneous blood vessels to the surrounding air?",
          "**Radiation** (electromagnetic infrared emission) and **Convection** (air currents carrying warmed air away from the skin)",
          ["Nuclear fission and gravitational attraction within dermal cells",
           "Sublimation and photosynthetic absorption",
           "Cellular endocytosis of cold photons"],
          "Warm blood transfers thermal energy across the epidermis to cooler air via infrared radiation, conduction, and convective air currents.",
          "Heat is lost from dilated skin vessels via radiation and convection.", spec),
    ]
    return finish(seed, 33, S33, pick(seed, v), "mechanism_analysis", ["cutaneous_vasodilation_heat_loss", "radiation_convection_cooling"])


# ----------------------------------------------------------------------------
# 34. Sweat Glands & Evaporative Cooling
# ----------------------------------------------------------------------------
S34 = "34_sweat_gland_activation_and_evaporative_cooling"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = skin_thermoregulation_svg(r)
    v = [
        T("How does the secretion of sweat by eccrine sweat glands physically cool the human body in high ambient temperatures?",
          "As sweat **evaporates from the skin surface**, it absorbs a large amount of **latent heat of vaporization** directly from skin tissues and blood capillaries, cooling the blood",
          ["Sweat absorbs cold nitrogen from the air and injects it into veins",
           "Sweat freezes into solid frost on the skin to lower temperature",
           "Sweat acts as a magnifying lens that reflects sunlight back into space"],
          "Water's high latent heat of vaporization (~2,4 kJ/g) extracts thermal energy from epidermal capillary blood as water molecules evaporate.",
          "Evaporating sweat absorbs latent heat of vaporization from the skin, cooling the blood.", spec),
        T("Why is evaporative cooling through sweating **severely impaired in hot, highly humid weather** (e.g. Durban in summer)?",
          "High atmospheric humidity means the air is already saturated with water vapor, so **sweat cannot readily evaporate from the skin surface**",
          ["Humid air physically freezes sweat glands closed",
           "Humidity causes sweat to turn into concentrated hydrochloric acid",
           "The hypothalamus ceases to function whenever relative humidity exceeds 50%"],
          "A low water vapor pressure gradient between moist skin and humid air slows evaporation; sweat drips off unevaporated without cooling the body.",
          "High ambient humidity slows the rate of sweat evaporation, impairing cooling.", spec),
        T("Which nervous pathway stimulates eccrine sweat glands to secrete watery sweat during thermal heat stress?",
          "**Sympathetic cholinergic nerve fibers** directed by the preoptic anterior hypothalamus",
          ["Somatic motor neurons from the lumbar spinal cord",
           "Parasympathetic cranial nerves from the medulla",
           "Sensory optic nerves from the retinas"],
          "Hypothalamic heat signals activate sympathetic postganglionic cholinergic fibers that release acetylcholine onto eccrine sweat glands.",
          "Sympathetic cholinergic nerves stimulate eccrine sweat glands during heat stress.", spec),
    ]
    return finish(seed, 34, S34, pick(seed, v), "mechanism_analysis", ["sweat_gland_activation", "evaporative_cooling_humidity_limit"])


# ----------------------------------------------------------------------------
# 35. Cutaneous Vasoconstriction & Heat Conservation
# ----------------------------------------------------------------------------
S35 = "35_cutaneous_vasoconstriction_in_low_temperature_heat_conservation"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = skin_thermoregulation_svg(r)
    v = [
        T("When external ambient temperatures drop and cold receptors detect cooling, how do skin blood vessels respond to conserve body heat?",
          "Cutaneous arterioles **vasoconstrict (narrow)**: smooth muscle sphincter walls contract, **reducing blood flow to superficial skin capillaries** and shunting warm blood through deep arteriovenous anastomoses to vital core organs",
          ["Cutaneous arterioles dilate ten times wider to absorb cold air",
           "Arterioles in the skin pump pure hot steam into outer layers",
           "Blood vessels dissolve their muscular walls to let blood pool in fat"],
          "Sympathetic noradrenergic tone constricts superficial dermal arterioles, shunting blood to deep core vessels and minimizing radiant heat loss.",
          "Vasoconstriction restricts blood flow to surface capillaries, conserving core body heat.", spec),
        T("Why does a person's skin appear **pale and feel cold to the touch** when exposed to freezing winter weather?",
          "**Cutaneous vasoconstriction** drastically reduces the volume of warm red blood circulating through superficial dermal capillary beds",
          ["The cold temperature destroys all red hemoglobin pigments in the body",
           "Cold air bleaches melanin pigments out of the skin within minutes",
           "Skin cells absorb white frost from the atmosphere into their cytoplasm"],
          "Restricted capillary perfusion diverts blood inward; the blanched, poorly perfused epidermis cools toward ambient temperature.",
          "Pale, cold skin results from reduced blood flow in constricted surface capillaries.", spec),
        T("What vascular structures in extremities (fingers, toes, ears) open during vasoconstriction to shunt blood directly from arterioles to deep venules, bypassing surface capillary loops?",
          "**Arteriovenous anastomoses (shunts)**",
          ["Lymphatic lacteals", "Bile canaliculi", "Haversian canals"],
          "Arteriovenous anastomoses bypass high-resistance superficial capillary beds, channeling blood directly to deep venous plexuses to minimize heat radiation.",
          "Arteriovenous shunts divert blood from surface capillary beds directly to deep core veins.", spec),
    ]
    return finish(seed, 35, S35, pick(seed, v), "mechanism_analysis", ["cutaneous_vasoconstriction_cold", "arteriovenous_shunts_core_heat"])


# ----------------------------------------------------------------------------
# 36. Pilomotor Reflex: Erector Pili Muscles & Goosebumps
# ----------------------------------------------------------------------------
S36 = "36_pilomotor_reflex_erector_pili_muscle_contraction_goosebumps"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = skin_thermoregulation_svg(r)
    v = [
        T("What causes the familiar appearance of **'goosebumps' (piloerection)** on human skin when exposed to cold temperatures?",
          "Contraction of tiny smooth **erector pili (arrectores pilorum) muscles** attached to hair follicles pulls the hairs into an upright, vertical position",
          ["Sudden crystallization of water droplets beneath the epidermis",
           "Rapid shivering of dermal sensory nerve endings",
           "Swelling of sweat glands with frozen oil"],
          "Sympathetic nerve stimulation contracts erector pili smooth muscles, pulling hair follicles vertically and depressing adjacent skin into goosebumps.",
          "Contraction of erector pili muscles pulls hair shafts erect, producing goosebumps.", spec),
        T("What is the primary evolutionary and physiological function of hair erection (piloerection) in densely furred mammals during cold weather?",
          "It **traps a thick layer of still, unmoving air** close to the skin surface, which acts as an **excellent thermal insulator** against heat loss",
          ["It increases the surface area of skin to radiate excess heat away",
           "It allows the animal to absorb water vapor directly through hair roots",
           "It creates aerodynamic lift allowing the animal to run faster in snow"],
          "Trapped still air is a poor conductor of heat; fluffing fur expands this insulating boundary layer, reducing conductive/convective heat loss.",
          "Erect hairs trap an insulating layer of still air, reducing convective heat loss.", spec),
        T("Why is the pilomotor reflex (goosebumps) largely considered a **vestigial response in modern humans** compared to furry mammals?",
          "Humans possess very **sparse, fine body hair** that is incapable of trapping a physiologically significant insulating layer of air",
          ["Human erector pili muscles lack nerve connections",
           "Human hairs are made of living nerve tissue rather than keratin",
           "Human goosebumps only appear when core temperature reaches 45 °C"],
          "Evolutionary loss of dense pelage leaves humans with vestigial piloerection that no longer provides substantial thermal insulation.",
          "Sparse human body hair cannot trap an effective insulating air layer, making it vestigial.", spec),
    ]
    return finish(seed, 36, S36, pick(seed, v), "mechanism_analysis", ["erector_pili_goosebumps", "insulating_air_boundary_layer"])


# ----------------------------------------------------------------------------
# 37. Metabolic Heat Generation: Shivering Thermogenesis
# ----------------------------------------------------------------------------
S37 = "37_metabolic_heat_generation_involuntary_muscle_shivering"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the physiological mechanism of **shivering thermogenesis** during cold exposure?",
          "The hypothalamus triggers **rapid, involuntary, oscillating contractions of antagonistic skeletal muscle groups**, generating significant **metabolic heat** as a byproduct of cellular respiration",
          ["Smooth muscles in the stomach churn food to produce mechanical friction",
           "Cardiac muscle beats ten times faster to heat up the aorta",
           "Bones vibrate against each other to create kinetic friction"],
          "Shivering recruits asynchronous motor units; because no external mechanical work is performed, nearly 100% of consumed ATP energy is dissipated as heat.",
          "Involuntary skeletal muscle contractions generate metabolic heat to warm the core.", None),
        T("Which cellular organelle in skeletal muscle fibers experiences a dramatic surge in oxygen consumption and ATP hydrolysis during shivering?",
          "**Mitochondria**", ["Golgi apparatus", "Ribosomes", "Centrosomes"],
          "Muscle shivering drives high mitochondrial oxidative phosphorylation, consuming glycogen/fatty acids and generating calorigenic heat.",
          "Mitochondria hydrolyze ATP during shivering contractions, releasing metabolic heat.", None),
        T("What involuntary motor pathway coordinates skeletal muscle shivering when core temperature drops?",
          "Somatic motor signals descending from the **posterior hypothalamus** via the reticulospinal tracts to alpha motor neurons in the spinal cord",
          ["Autonomic parasympathetic nerves from the vagus nerve directly",
           "Direct hormonal signals from the adrenal cortex",
           "Sensory olfactory nerves from the nasal cavity"],
          "The hypothalamic preoptic cold center disinhibits the posterior hypothalamic shivering center, driving rhythmical spinal motor discharges.",
          "Hypothalamic signals stimulate alpha motor neurons to drive involuntary muscle shivering.", None),
    ]
    return finish(seed, 37, S37, pick(seed, v), "mechanism_analysis", ["shivering_thermogenesis", "mitochondrial_metabolic_heat"])


# ----------------------------------------------------------------------------
# 38. Thermoregulatory Breakdown: Heatstroke vs Hypothermia
# ----------------------------------------------------------------------------
S38 = "38_thermoregulatory_failure_heatstroke_hyperthermia_vs_hypothermia"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What life-threatening clinical medical emergency occurs when core body temperature rises dangerously **above 40,5 °C**, often accompanied by the **cessation of sweating and neurological collapse**?",
          "**Heatstroke (hyperthermia)**", ["Hypothermia", "Myxoedema", "Cretinism"],
          "Heatstroke features thermoregulatory center failure; uncontrolled hyperthermia denatures cerebral proteins, causing delirium, convulsions, and coma.",
          "Heatstroke is severe hyperthermia (>40,5 °C) with thermoregulatory failure and neurological impairment.", None),
        T("What defines **hypothermia**, and what physiological catastrophe occurs when core temperature drops below 32 °C?",
          "Core temperature drops **below 35 °C**; below 32 °C, **shivering ceases, metabolic rate plummets, and cardiac arrhythmias (ventricular fibrillation) occur**",
          ["Core temperature rises above 45 °C and the skin turns blue",
           "Blood pressure triples and the brain overheats",
           "The person synthesizes excessive thyroxin and insulin"],
          "Severe hypothermia paralyzes hypothalamic pacemakers; shivering stops, consciousness fades, and lethal ventricular fibrillation supervenes.",
          "Hypothermia (<35 °C) halts shivering and induces fatal cardiac arrhythmias below 32 °C.", None),
        T("Why does a patient experiencing severe heatstroke typically present with **hot, dry, flushed skin** rather than profuse sweating?",
          "The **hypothalamic thermoregulatory centre has suffered functional failure** and severe systemic dehydration has depleted available body fluid for sweating",
          ["The patient's sweat glands have permanently turned into bone tissue",
           "The patient is breathing out all body water through the nose",
           "Sweating only occurs when body temperature is below 35 °C"],
          "Central thermoregulatory collapse and dehydration-induced hypovolemia shut down sweat secretion, causing skin to become hot, dry, and flushed.",
          "Hypothalamic failure and severe dehydration halt sweating, leaving skin hot and dry.", None),
    ]
    return finish(seed, 38, S38, pick(seed, v), "clinical_analysis", ["heatstroke_hyperthermia", "hypothermia_cardiac_arrest"])


# ----------------------------------------------------------------------------
# 39. Osmoregulation & Hypothalamic Osmoreceptors
# ----------------------------------------------------------------------------
S39 = "39_osmoregulation_concept_and_hypothalamic_osmoreceptors"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the precise biological definition of **osmoregulation** in the human body?",
          "The homeostatic control and maintenance of the **water potential and solute (osmotic) concentration of blood and tissue fluid** within narrow limits",
          ["The digestion of dietary fats into glycerol and fatty acids",
           "The production of gametes in reproductive organs during puberty",
           "The regulation of carbon dioxide gas in the lungs"],
          "Osmoregulation balances water gain (drinking, metabolic water) against water loss (urination, sweating, respiration) to maintain blood osmolarity.",
          "Osmoregulation is the regulation of water and solute balance in body fluids.", None),
        T("Where are the specialized sensory **osmoreceptor neurons** that continuously monitor blood water concentration located?",
          "In the **hypothalamus** of the brain",
          ["In the urinary bladder wall", "In the renal pelvis of the kidney", "In the left ventricle of the heart"],
          "Hypothalamic osmoreceptors detect microscopic changes (1-2%) in plasma osmolarity by shrinking (hypertonicity) or swelling (hypotonicity).",
          "Hypothalamic osmoreceptors monitor changes in blood osmotic concentration.", None),
        T("How do hypothalamic osmoreceptor cells physically respond when a person becomes dehydrated and blood plasma becomes hypertonic (concentrated)?",
          "Water exits the osmoreceptor cells by osmosis, causing them to **shrink in volume**, which generates nerve impulses that stimulate the **posterior pituitary to release Antidiuretic Hormone (ADH)**",
          ["Water rushes into osmoreceptors, causing them to swell and burst rapidly in plasma",
           "Osmoreceptors secrete pure sodium chloride into the ventricles",
           "Osmoreceptors dissolve their cell walls into cerebrospinal fluid"],
          "Cellular shrinkage activates stretch-inactivated cation channels, depolarizing osmoreceptors to trigger ADH neurosecretion and conscious thirst.",
          "Osmoreceptors shrink in hypertonic blood, triggering ADH release and thirst.", None),
    ]
    return finish(seed, 39, S39, pick(seed, v), "concept_explanation", ["osmoregulation_definition", "hypothalamic_osmoreceptors_shrinkage"])


# ----------------------------------------------------------------------------
# 40. Water Deficit (Dehydration) & Increased ADH
# ----------------------------------------------------------------------------
S40 = "40_water_deficit_dehydration_increased_adh_secretion"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = osmoregulation_adh_svg(r)
    v = [
        T("Describe the corrective negative feedback sequence triggered when a person becomes **dehydrated** (e.g. following heavy exercise without drinking water):",
          "Hypothalamic osmoreceptors detect low blood water potential $\\rightarrow$ Posterior pituitary secretes **MORE ADH** $\\rightarrow$ **Distal tubules and collecting ducts become MORE permeable to water** $\\rightarrow$ **MORE water is reabsorbed into medullary capillaries** $\\rightarrow$ Small volume of **concentrated, hypertonic urine** is excreted $\\rightarrow$ Blood water level restored",
          ["Pituitary secretes less ADH $\\rightarrow$ Large volume of dilute urine excreted",
           "The kidneys stop filtering blood and excrete pure glucose",
           "The adrenal cortex secretes adrenaline to destroy all urine in the bladder"],
          "High ADH mobilizes aquaporin-2 water channels into collecting duct apical membranes, driving water reabsorption into hypertonic medullary interstitium.",
          "Dehydration triggers increased ADH, increasing collecting duct permeability to conserve water.", spec),
        T("Which specific water channel transmembrane proteins are inserted into the apical membranes of collecting duct cells under ADH stimulation?",
          "**Aquaporins (specifically Aquaporin-2 / AQP2)**",
          ["Sodium-potassium ATPase pumps", "Hemoglobin channels", "Insulin receptor pores"],
          "ADH activates intracellular cAMP/PKA signaling, causing intracellular vesicles carrying AQP2 water channels to exocytose into the apical membrane.",
          "Aquaporin-2 water channels are inserted into collecting duct membranes by ADH.", spec),
        T("What are the physical characteristics of urine excreted by an individual experiencing acute water deficit?",
          "A **small volume of dark yellow, highly concentrated (hypertonic) urine**",
          ["A massive volume of clear, watery, dilute urine",
           "A large volume of blue urine containing red blood cells",
           "Zero urine output for twenty consecutive years"],
          "Maximal water reabsorption concentrates luminal solutes (urea, salts), yielding a minimal volume of hyperosmotic (up to 1 200 mOsm/L) urine.",
          "Dehydration produces a small volume of concentrated, hypertonic urine.", spec),
    ]
    return finish(seed, 40, S40, pick(seed, v), "mechanism_analysis", ["adh_dehydration_feedback_loop", "aquaporin_water_reabsorption"])


# ----------------------------------------------------------------------------
# 41. Water Excess & Suppressed ADH
# ----------------------------------------------------------------------------
S41 = "41_water_excess_high_fluid_intake_suppressed_adh_secretion"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = osmoregulation_adh_svg(r)
    v = [
        T("Describe the corrective homeostatic response when a person drinks **several litres of water** within a short time:",
          "Hypothalamic osmoreceptors detect high blood water potential (dilute blood) $\\rightarrow$ Posterior pituitary secretes **LESS ADH** $\\rightarrow$ Collecting ducts become **LESS permeable to water** $\\rightarrow$ **LESS water is reabsorbed into blood** $\\rightarrow$ A **large volume of clear, dilute (hypotonic) urine** is excreted",
          ["Pituitary secretes massive amounts of ADH to retain all fluid",
           "The kidneys shut down completely, causing severe fluid poisoning",
           "The liver converts all absorbed water into insoluble glycogen"],
          "Hypotonic blood suppresses ADH release; in the absence of ADH, collecting duct walls remain impermeable, allowing water to pass into urine.",
          "Fluid excess suppresses ADH, decreasing collecting duct permeability and producing copious dilute urine.", spec),
        T("What happens to the aquaporin water channels in kidney collecting duct cells when circulating ADH levels drop to near zero?",
          "Aquaporin channels are **removed from apical membranes via endocytosis** and stored in intracellular cytoplasmic vesicles",
          ["Aquaporin channels dissolve into digestive gastric juices",
           "Aquaporin channels turn into active glucose transport proteins",
           "Aquaporin channels replicate by mitosis inside the nucleus"],
          "Withdrawal of ADH causes clathrin-mediated endocytic retrieval of AQP2 channels, rendering the luminal apical membrane impermeable to water.",
          "Without ADH, aquaporin channels are internalized by endocytosis, making collecting ducts impermeable.", spec),
        T("What is the physiological term for the production and excretion of an abnormally large volume of dilute urine following excessive water intake?",
          "**Water diuresis**", ["Glucosuria", "Oliguria", "Anuria"],
          "Water diuresis is the physiological renal excretion of hypotonic urine (as low as 50 mOsm/L) to eliminate excess fluid volume.",
          "Water diuresis is the excretion of large volumes of dilute urine after fluid intake.", spec),
    ]
    return finish(seed, 41, S41, pick(seed, v), "mechanism_analysis", ["water_excess_suppressed_adh", "water_diuresis_endocytosis"])


# ----------------------------------------------------------------------------
# 42. Diabetes Insipidus: ADH Deficiency
# ----------------------------------------------------------------------------
S42 = "42_diabetes_insipidus_adh_deficiency_and_copious_dilute_urine"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What medical condition results from the **hyposecretion of Antidiuretic Hormone (ADH)** by the posterior pituitary (e.g. following head trauma)?",
          "**Diabetes Insipidus** (characterized by the continuous excretion of copious volumes of extremely dilute urine and relentless thirst)",
          ["Diabetes Mellitus", "Acromegaly", "Cushing's syndrome"],
          "Diabetes insipidus (central or nephrogenic) causes failure of water reabsorption, leading to massive hypotonic polyuria (10–20 L/day) and polydipsia.",
          "ADH deficiency causes Diabetes Insipidus with massive dilute polyuria.", None),
        T("How does a medical doctor conclusively distinguish between **Diabetes Insipidus** and **Diabetes Mellitus** in a patient presenting with severe polyuria?",
          "In Diabetes Mellitus, urine contains **high concentrations of glucose (glucosuria)**; in Diabetes Insipidus, urine is **completely free of glucose** ('insipid' = tasteless)",
          ["In Diabetes Insipidus, the patient turns completely yellow",
           "In Diabetes Mellitus, the patient cannot produce any urine at all",
           "There is no laboratory test capable of distinguishing between them"],
          "Mellitus refers to sweet honeyed urine (glucosuria from insulin failure); insipidus refers to tasteless, dilute watery urine (ADH failure).",
          "Diabetes Mellitus has glucose in urine (glucosuria); Diabetes Insipidus has zero glucose in urine.", None),
        T("What severe risk faces a patient with Diabetes Insipidus if they are denied continuous access to drinking water?",
          "Rapid, life-threatening **hypernatremic dehydration and circulatory hypovolemic shock**",
          ["Extreme weight gain and obesity",
           "Conversion of bones into cartilage",
           "Permanent blindness within thirty seconds"],
          "Inability to concentrate urine means obligate massive fluid excretion continues unabated, precipitating fatal dehydration if uncompensated by drinking.",
          "Denying fluid to a diabetes insipidus patient causes fatal hypernatremic dehydration.", None),
    ]
    return finish(seed, 42, S42, pick(seed, v), "clinical_analysis", ["diabetes_insipidus_adh_deficiency", "contrast_mellitus_vs_insipidus"])


# ----------------------------------------------------------------------------
# 43. Diuretics: Alcohol & Caffeine Action on ADH
# ----------------------------------------------------------------------------
S43 = "43_effects_of_alcohol_and_caffeine_diuretics_on_adh_secretion"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why does the consumption of **alcoholic beverages (ethanol)** induce frequent, excessive urination and secondary dehydration (a hangover)?",
          "Ethanol **inhibits the secretion of Antidiuretic Hormone (ADH)** by the posterior pituitary, causing kidney collecting ducts to become impermeable to water",
          ["Alcohol directly dissolves all kidney nephrons in the cortex",
           "Alcohol stimulates beta cells to release massive insulin into urine",
           "Alcohol freezes the ureter tubes so urine cannot flow backward"],
          "Ethanol blocks voltage-gated $Ca^{2+}$ channels in neurohypophyseal terminals, arresting ADH release and triggering profuse diuresis.",
          "Alcohol inhibits ADH secretion, causing excessive urination and dehydration.", None),
        T("What is the general biological definition of a **diuretic substance** (e.g. caffeine, alcohol, pharmaceutical diuretic pills)?",
          "Any substance that **promotes the production and excretion of urine**, increasing water loss from the body",
          ["A chemical that causes hair follicles to produce goosebumps",
           "A hormone that stimulates liver glycogenesis",
           "A mineral that strengthens skeletal bone density"],
          "Diuretics enhance diuresis by inhibiting ADH secretion or impairing tubular electrolyte/water reabsorption.",
          "A diuretic is any agent that increases urine production and fluid loss.", None),
        T("Why should endurance athletes avoid caffeinated energy drinks and alcohol prior to running a marathon in hot South African conditions?",
          "Their diuretic action **accelerates fluid loss in urine**, exacerbating dehydration and increasing the risk of heat exhaustion and heatstroke",
          ["They cause the runner's leg bones to soften and bend under load",
           "They prevent the runner's lungs from absorbing oxygen",
           "They cause the runner's skin to stop absorbing sunlight"],
          "Diuretic-induced fluid loss reduces circulating blood volume, impairing cutaneous vasodilation and sweating necessary for thermoregulation.",
          "Diuretics accelerate fluid loss, increasing the danger of dehydration and heat illness during athletics.", None),
    ]
    return finish(seed, 43, S43, pick(seed, v), "lifestyle_analysis", ["alcohol_caffeine_diuretic_action", "adh_inhibition_hangover_dehydration"])


# ----------------------------------------------------------------------------
# 44. Salt Homeostasis: Aldosterone Secretion
# ----------------------------------------------------------------------------
S44 = "44_salt_homeostasis_aldosterone_secretion_in_low_sodium"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Describe the negative feedback response triggered when circulating blood **sodium ion ($Na^+$) levels drop below normal**:",
          "Low sodium is detected by the adrenal cortex (and renin-angiotensin system) $\\rightarrow$ Adrenal cortex secretes **MORE ALDOSTERONE** $\\rightarrow$ **Distal convoluted tubules reabsorb MORE $Na^+$ into blood capillaries** $\\rightarrow$ Blood sodium restored to set-point",
          ["Adrenal cortex secretes less aldosterone $\\rightarrow$ Kidneys excrete all remaining sodium",
           "The thyroid gland secretes thyroxin to convert sodium into potassium",
           "The pancreas secretes insulin to freeze sodium in skeletal muscle"],
          "Hyponatremia stimulates aldosterone synthesis; aldosterone up-regulates distal tubule $Na^+$ reabsorption, defending extracellular osmolarity.",
          "Low sodium stimulates the adrenal cortex to secrete aldosterone, increasing renal sodium reabsorption.", None),
        T("In exchange for every three sodium ions ($Na^+$) actively reabsorbed under aldosterone stimulation, which cation is actively **secreted into the urine filtrate**?",
          "**Potassium ions ($K^+$)** (and hydrogen ions $H^+$)",
          ["Calcium ions ($Ca^{2+}$)", "Iron ions ($Fe^{3+}$)", "Lead ions ($Pb^{2+}$)"],
          "Basolateral $Na^+/K^+$-ATPase pumps extrude $3\\ Na^+$ into blood while transporting $2\\ K^+$ into tubular cells for apical secretion into urine.",
          "Aldosterone promotes sodium reabsorption in exchange for potassium secretion into urine.", None),
        T("What severe electrolyte disorder would develop if an individual's adrenal cortex was surgically removed and received no replacement aldosterone therapy?",
          "**Severe hyponatremia (fatal sodium depletion)** combined with **hyperkalemia (dangerously elevated blood potassium)** and cardiovascular collapse",
          ["Massive retention of sodium leading to giant bone growth overnight",
           "Immediate conversion of all blood into pure freshwater",
           "Total immunity to all bacterial and viral infections"],
          "Loss of aldosterone causes unchecked renal $Na^+$ wasting and $K^+$ retention (Addisonian crisis), precipitating fatal cardiac arrest.",
          "Lack of aldosterone causes lethal sodium wasting and dangerous potassium accumulation.", None),
    ]
    return finish(seed, 44, S44, pick(seed, v), "mechanism_analysis", ["aldosterone_sodium_reabsorption", "sodium_potassium_exchange"])


# ----------------------------------------------------------------------------
# 45. Aldosterone: Blood Pressure & Volume Regulation
# ----------------------------------------------------------------------------
S45 = "45_aldosterone_regulation_of_blood_pressure_and_volume"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does aldosterone-mediated sodium reabsorption directly contribute to **maintaining arterial blood pressure and blood volume**?",
          "As sodium ions ($Na^+$) are actively reabsorbed into blood capillaries, **water follows passively by osmosis**, expanding circulating blood plasma volume and elevating blood pressure",
          ["Sodium ions physically push blood cells faster through arteries",
           "Sodium ions cause the heart to beat 500 times per minute",
           "Sodium ions freeze the capillary walls so they cannot expand"],
          "Solute reabsorption creates an osmotic gradient; water follows $Na^+$ into peritubular capillaries, expanding intravascular volume.",
          "Water follows reabsorbed sodium by osmosis, expanding blood volume and raising blood pressure.", None),
        T("Which enzymatic hormonal cascade (abbreviated **RAAS**) stimulates the adrenal cortex to release aldosterone during blood loss or low arterial pressure?",
          "The **Renin-Angiotensin-Aldosterone System**",
          ["The Glycogen-Insulin-Glucagon System",
           "The Thyroxin-TSH-Calcitonin System",
           "The Gastrin-Secretin-Pepsin Cascade"],
          "Renal juxtaglomerular cells release renin in response to low perfusion; renin cleaves angiotensinogen to angiotensin I, converted to angiotensin II, stimulating aldosterone.",
          "The Renin-Angiotensin-Aldosterone System (RAAS) regulates aldosterone release.", None),
        T("Why do pharmaceutical blood pressure medications such as **ACE inhibitors** lower blood pressure in hypertensive patients?",
          "They **block the synthesis of Angiotensin II**, thereby **reducing aldosterone secretion** and promoting renal sodium and water excretion to lower blood volume",
          ["They cause all blood vessels in the kidneys to constrict tightly",
           "They stimulate the adrenal medulla to release continuous adrenaline",
           "They force the stomach to absorb twice as much dietary salt"],
          "Inhibiting angiotensin-converting enzyme (ACE) blunts aldosterone production, promoting natriuresis and vasodilation to lower arterial tension.",
          "ACE inhibitors reduce aldosterone secretion, decreasing sodium retention and lowering blood pressure.", None),
    ]
    return finish(seed, 45, S45, pick(seed, v), "mechanism_analysis", ["raas_aldosterone_blood_pressure", "osmotic_water_following_sodium"])


# ----------------------------------------------------------------------------
# 46. Carbon Dioxide & Blood pH Homeostasis
# ----------------------------------------------------------------------------
S46 = "46_carbon_dioxide_and_blood_ph_homeostatic_setpoint"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = blood_co2_ph_loop_svg(r)
    v = [
        T("What is the normal homeostatic physiological range for human **arterial blood pH**?",
          "**Approximately 7,35 to 7,45 (slightly alkaline / basic)**",
          ["1,0 to 2,0", "5,5 to 6,0", "9,0 to 10,0"],
          "Arterial blood pH is held strictly between 7,35 and 7,45; deviations below 7,35 (acidosis) or above 7,45 (alkalosis) threaten vital cellular enzymes.",
          "Normal arterial blood pH is tightly regulated between 7,35 and 7,45.", spec),
        T("Write the reversible chemical equation showing how dissolved carbon dioxide ($CO_2$) reacts with water ($H_2O$) in blood to form carbonic acid and hydrogen ions:",
          "**$CO_2 + H_2O \\rightleftharpoons H_2CO_3 \\rightleftharpoons H^+ + HCO_3^-$**",
          ["$CO_2 + O_2 \\rightleftharpoons CO_3 + H_2O$",
           "$CO_2 + NaCl \\rightleftharpoons NaCO_2 + Cl_2$",
           "$CO_2 + C_6H_{12}O_6 \\rightleftharpoons H_2O + ATP$"],
          "Carbonic anhydrase catalyzes the hydration of $CO_2$ into carbonic acid ($H_2CO_3$), which dissociates into hydrogen ions ($H^+$) and bicarbonate ($HCO_3^-$).",
          "Equation: $CO_2 + H_2O \\rightleftharpoons H_2CO_3 \\rightleftharpoons H^+ + HCO_3^-$.", spec),
        T("Why does an increase in the concentration of carbon dioxide in the blood cause blood pH to **decrease (become more acidic)**?",
          "Accumulated $CO_2$ drives the carbonic acid equilibrium to the right, **generating excess free hydrogen ions ($H^+$)** in the plasma",
          ["$CO_2$ absorbs all hydrogen ions and turns them into oxygen",
           "$CO_2$ causes the kidneys to excrete pure sodium hydroxide",
           "$CO_2$ destroys all red blood cells within two minutes"],
          "By Le Chatelier's principle, elevated $pCO_2$ drives hydration into $H_2CO_3$, releasing free $H^+$ ions that depress arterial pH.",
          "Elevated $CO_2$ produces carbonic acid that dissociates into $H^+$, lowering blood pH.", spec),
    ]
    return finish(seed, 46, S46, pick(seed, v), "chemical_homeostasis", ["blood_ph_setpoint", "carbonic_acid_bicarbonate_buffer"])


# ----------------------------------------------------------------------------
# 47. Exercise-Induced Hypercapnia & Respiratory Acidosis
# ----------------------------------------------------------------------------
S47 = "47_exercise_induced_hypercapnia_and_respiratory_acidosis"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = blood_co2_ph_loop_svg(r)
    v = [
        T("During strenuous physical exercise, why does the concentration of carbon dioxide in the blood rise sharply (**hypercapnia**)?",
          "Active contracting skeletal muscle fibers **accelerate the rate of aerobic cellular respiration**, producing large quantities of metabolic $CO_2$ as a byproduct",
          ["Muscle fibers absorb carbon dioxide from the surrounding air",
           "The lungs cease all exhalation of air during exercise",
           "Red blood cells convert oxygen gas into carbon dioxide molecules"],
          "Vastly accelerated mitochondrial Krebs cycle decarboxylation in contracting muscle tissue floods venous capillaries with $CO_2$.",
          "Contracting skeletal muscles accelerate cellular respiration, releasing surplus $CO_2$.", spec),
        T("What medical term designates an abnormally low blood pH (below 7,35) caused by the accumulation of respiratory carbon dioxide?",
          "**Respiratory acidosis**", ["Metabolic alkalosis", "Hypoglycaemia", "Acromegaly"],
          "Respiratory acidosis occurs when hypoventilation or excessive metabolic $CO_2$ production overwhelms buffering capacity, dropping pH $<7,35$.",
          "Respiratory acidosis is a low blood pH caused by excessive dissolved carbon dioxide.", spec),
        T("What happens to the oxygen-carrying affinity of hemoglobin when blood $pCO_2$ rises and pH drops during exercise (the **Bohr effect**)?",
          "Hemoglobin's affinity for oxygen **decreases**, facilitating the **rapid unloading of oxygen to working, metabolizing muscle tissues**",
          ["Hemoglobin binds oxygen tightly and refuses to release it",
           "Hemoglobin decomposes into pure amino acid crystals",
           "Hemoglobin converts oxygen into carbon dioxide inside capillaries"],
          "The Bohr effect ($H^+$ and $CO_2$ binding to hemoglobin) stabilizes the deoxygenated T-state, shifting the dissociation curve rightward to unload $O_2$.",
          "The Bohr effect: high $CO_2$ and low pH promote oxygen release from hemoglobin to muscles.", spec),
    ]
    return finish(seed, 47, S47, pick(seed, v), "exercise_physiology", ["hypercapnia_respiratory_acidosis", "bohr_effect_oxygen_unloading"])


# ----------------------------------------------------------------------------
# 48. Chemoreceptor Detection: Medulla & Carotid/Aortic Bodies
# ----------------------------------------------------------------------------
S48 = "48_chemoreceptor_detection_carotid_aortic_and_medulla_oblongata"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = blood_co2_ph_loop_svg(r)
    v = [
        T("Where are the specialized sensory **chemoreceptors** that detect rising carbon dioxide and falling pH in the human body located?",
          "**Central chemoreceptors in the medulla oblongata** and **Peripheral chemoreceptors in the carotid bodies and aortic arch**",
          ["In the retina of the eye and the cochlea of the ear",
           "In the dermis of the skin and hair follicles",
           "In the pancreas and adrenal cortex"],
          "Central chemoreceptors in the ventrolateral medulla monitor CSF $[H^+]$, while peripheral glomus cells in carotid/aortic bodies sample arterial $pCO_2$ and $pH$.",
          "Chemoreceptors are located in the medulla oblongata, carotid bodies, and aortic arch.", spec),
        T("What chemical change in the cerebrospinal fluid (CSF) directly stimulates **central chemoreceptors** in the medulla oblongata?",
          "An increase in **hydrogen ion ($H^+$) concentration (acidification)** resulting from $CO_2$ diffusing across the blood-brain barrier",
          ["A drop in sodium chloride concentration",
           "A surge in thyroxin and growth hormone",
           "A total absence of calcium ions in brain tissue"],
          "Lipophilic $CO_2$ diffuses across the blood-brain barrier into CSF, where carbonic anhydrase generates $H^+$, directly exciting central chemoreceptors.",
          "Hydrogen ions ($H^+$) generated from diffusing $CO_2$ stimulate central chemoreceptors in the medulla.", spec),
        T("Which cranial nerves transmit sensory action potentials from peripheral chemoreceptors in the carotid and aortic bodies to the brainstem?",
          "The **Glossopharyngeal nerve (Cranial Nerve IX)** from carotid bodies and the **Vagus nerve (Cranial Nerve X)** from aortic bodies",
          ["The Optic nerve (CN II) and Olfactory nerve (CN I) of the cranium",
           "The Facial nerve (CN VII) exclusively",
           "The Sciatic nerve and femoral nerve"],
          "Afferent sensory fibers travel via the glossopharyngeal (sinus nerve of Hering) and vagus nerves into the nucleus tractus solitarius (NTS) of the medulla.",
          "Glossopharyngeal (CN IX) and vagus (CN X) nerves transmit chemoreceptor signals to the medulla.", spec),
    ]
    return finish(seed, 48, S48, pick(seed, v), "sensory_physiology", ["central_vs_peripheral_chemoreceptors", "medulla_csf_hydrogen_detection"])


# ----------------------------------------------------------------------------
# 49. Respiratory Corrective Response: Hyperventilation
# ----------------------------------------------------------------------------
S49 = "49_respiratory_corrective_response_hyperventilation_and_heart_rate"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = blood_co2_ph_loop_svg(r)
    v = [
        T("Describe the corrective motor response orchestrated by the **respiratory centre in the medulla oblongata** when chemoreceptors detect high $CO_2$:",
          "The medulla sends increased motor nerve impulses via the **phrenic and intercostal nerves** to the **diaphragm and external intercostal muscles** $\\rightarrow$ Increases **breathing rate and depth (hyperventilation)** $\\rightarrow$ Excess $CO_2$ is rapidly exhaled $\\rightarrow$ Blood $pCO_2$ and pH return to normal",
          ["The medulla stops all breathing movements to trap carbon dioxide",
           "The medulla commands the stomach to digest all arterial blood",
           "The medulla commands the vocal cords to seal the trachea permanently"],
          "Rhythm generators in the medulla stimulate phrenic (diaphragm) and intercostal motor nerves, driving hyperventilation to eliminate surplus $CO_2$.",
          "Medulla stimulates diaphragm and intercostal muscles, increasing breathing rate to exhale excess $CO_2$.", spec),
        T("Which two major effector muscle groups execute the mechanical breathing movements directed by the respiratory centre?",
          "The **diaphragm** (innervated by phrenic nerves) and the **external intercostal muscles** (innervated by intercostal nerves)",
          ["The biceps brachii and triceps brachii of the arm",
           "The cardiac ventricles and aorta smooth muscle",
           "The erector pili muscles and facial muscles"],
          "The diaphragm and external intercostal muscles contract rhythmically to alter thoracic cavity volume and drive pulmonary ventilation.",
          "The diaphragm and external intercostal muscles execute breathing movements.", spec),
        T("Why does cardiovascular heart rate also accelerate alongside breathing rate during the corrective response to elevated carbon dioxide?",
          "To **pump blood through the pulmonary circulation faster**, accelerating the transport of $CO_2$ from tissues to alveoli and supplying oxygen to working muscles",
          ["To allow red blood cells to cool down to room temperature outside the core",
           "To force the liver to absorb all circulating adrenaline",
           "To prevent carbon dioxide from entering the brain"],
          "Cardiac acceleration elevates pulmonary perfusion, matching alveolar hyperventilation for maximal transpulmonary $CO_2$ diffusion.",
          "Accelerated heart rate speeds up pulmonary blood flow to rapidly eliminate $CO_2$.", spec),
    ]
    return finish(seed, 49, S49, pick(seed, v), "mechanism_analysis", ["respiratory_centre_medulla", "hyperventilation_co2_elimination"])


# ----------------------------------------------------------------------------
# 50. Integrated Homeostatic Response During Strenuous Exercise
# ----------------------------------------------------------------------------
S50 = "50_integrated_homeostatic_response_during_strenuous_exercise"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = blood_co2_ph_loop_svg(r)
    v = [
        T("During a strenuous 10 km endurance run on a hot afternoon, which four major homeostatic negative feedback systems operate simultaneously in an integrated manner?",
          "**Blood Glucose** (glucagon mobilizes liver glycogen), **Thermoregulation** (cutaneous vasodilation and sweating dissipate heat), **$CO_2$ and pH** (hyperventilation exhales metabolic acid), and **Osmoregulation** (ADH conserves water against sweat loss)",
          ["Metamorphosis, regeneration, germination, and pollination",
           "Mitosis, meiosis, cloning, and genetic engineering",
           "Hibernation, estivation, phototropism, and geotropism"],
          "Strenuous athletics challenges multiple homeostatic set-points simultaneously, recruiting endocrine and autonomic loops in coordinated synergy.",
          "Exercise coordinates glucose mobilization, thermoregulatory sweating, respiratory $CO_2$ excretion, and ADH water conservation.", spec),
        T("Why does an endurance athlete face a dangerous physiological conflict between **Thermoregulation** (diverting blood to skin for cooling) and **Cardiovascular Perfusion** (supplying blood to working muscles)?",
          "Sweating causes **dehydration and reduced blood volume (hypovolemia)**; the body must choose between maintaining cutaneous blood flow to prevent heatstroke versus maintaining arterial pressure to fuel muscles and the brain",
          ["The athlete's blood turns into pure muscle protein",
           "The athlete's heart stops beating whenever skin temperature exceeds 30 °C",
           "The brain stops receiving oxygen whenever a person exercises"],
          "Progressive dehydration decreases cardiac stroke volume; the circulatory system struggles to simultaneously perfuse working muscles and skin capillary beds.",
          "Hypovolemia forces a trade-off between cutaneous perfusion for cooling and arterial perfusion for muscles and brain.", spec),
        T("What critical concept in human physiology is demonstrated by the coordinated homeostatic responses during physical exercise?",
          "Homeostasis is a **dynamic, multi-organ equilibrium** where multiple organ systems interact cooperatively to defend internal stability under extreme metabolic challenge",
          ["Homeostasis is a static, rigid system that operates only during sleep",
           "The human body functions without any endocrine hormones during exercise",
           "Each organ operates in total isolation from the rest of the body"],
          "Homeostasis is an active, multi-system integration that dynamically recalibrates physiological fluxes to preserve internal tissue viability.",
          "Homeostasis is a dynamic multi-organ integration defending internal stability under stress.", spec),
    ]
    return finish(seed, 50, S50, pick(seed, v), "integrated_homeostasis", ["integrated_exercise_homeostasis", "multi_system_dynamic_equilibrium"])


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
