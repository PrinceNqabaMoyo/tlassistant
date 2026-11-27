"""Grade 11 Life Sciences: Animal Nutrition Subskills 01-25.

Discrete semantic subskill builders 01 to 25 covering dentition, holozoic nutrition stages,
alimentary canal anatomy, digestive juices, peristalsis, and enzyme kinetics.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_animal_nutrition_common import (
    DIGESTIVE_DATA,
    VILLUS_DATA,
    T,
    build_curated_plate_question,
    dentition_svg,
    enzyme_ph_curves_svg,
    enzyme_temp_curve_svg,
    finish,
    label_item,
    peristalsis_svg,
    pick,
    pick_letters,
    tooth_anatomy_svg,
)

S01 = "holozoic_nutrition_five_sequential_stages_ingestion_to_egestion"
S02 = "herbivore_dentition_diastema_horny_pad_ridged_molars"
S03 = "carnivore_dentition_carnassials_shearing_and_dagger_canines"
S04 = "omnivore_dentition_human_dental_formula_heterodont"
S05 = "tooth_macroscopic_anatomy_enamel_dentine_pulp_cavity"
S06 = "mechanical_versus_chemical_digestion_mastication_and_hydrolysis"
S07 = "oral_cavity_digestion_bolus_formation_salivary_amylase"
S08 = "pharyngeal_deglutition_epiglottis_reflex_preventing_aspiration"
S09 = "oesophageal_peristalsis_circular_and_longitudinal_muscle_mechanics"
S10 = "stomach_anatomy_cardiac_and_pyloric_sphincter_gating"
S11 = "gastric_juice_composition_hydrochloric_acid_pepsin_activation"
S12 = "stomach_mucosal_protection_mucus_barrier_and_peptic_ulcer_pathogenesis"
S13 = "small_intestine_gross_anatomy_duodenum_jejunum_ileum"
S14 = "liver_bile_synthesis_gallbladder_storage_lipid_emulsification"
S15 = "pancreatic_juice_secretion_bicarbonate_neutralization_of_chyme"
S16 = "pancreatic_enzymes_amylase_trypsin_lipase_hydrolysis"
S17 = "carbohydrate_sequential_chemical_digestion_starch_to_monosaccharides"
S18 = "protein_sequential_chemical_digestion_polypeptides_to_amino_acids"
S19 = "lipid_chemical_digestion_triglycerides_to_fatty_acids_glycerol"
S20 = "enzyme_activity_kinetics_ph_sensitivity_curves_alimentary_canal"
S21 = "enzyme_activity_kinetics_temperature_optimum_and_thermal_denaturation"
S22 = "small_intestine_macroscopic_folding_plicae_circulares_surface_area"
S23 = "intestinal_villus_histological_structure_and_epithelial_layers"
S24 = "villus_microvilli_brush_border_membrane_transport_mechanisms"
S25 = "villus_goblet_cells_mucus_secretion_and_epithelial_lubrication"


# --------------------------------------------------------------------------- Builders 01-05
def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    stages = [
        ("Ingestion", "the intake of food into the alimentary canal through the mouth"),
        ("Digestion", "the mechanical and chemical breakdown of insoluble food into soluble nutrients"),
        ("Absorption", "the passage of digested soluble nutrients through the gut epithelium into blood and lymph"),
        ("Assimilation", "the incorporation and utilization of absorbed nutrients by body cells for energy and growth"),
        ("Egestion", "the expulsion of undigested, unabsorbed waste material (faeces) from the body via the anus"),
    ]
    idx = seed % len(stages)
    name, defn = stages[idx]
    wrong_names = [s[0] for s in stages if s[0] != name]
    v = [
        T(f"Which stage of holozoic nutrition is biologically defined as {defn}?",
          name, wrong_names,
          f"{name} is defined as {defn}.",
          "Identify which of the 5 sequential nutrition stages matches this definition."),
        T("What is the correct biological sequence of the five stages of holozoic animal nutrition?",
          "Ingestion -> Digestion -> Absorption -> Assimilation -> Egestion",
          [
              "Ingestion -> Absorption -> Digestion -> Assimilation -> Egestion",
              "Digestion -> Ingestion -> Assimilation -> Absorption -> Egestion",
              "Ingestion -> Digestion -> Egestion -> Absorption -> Assimilation",
          ],
          "Food is first ingested, then digested into soluble monomers, absorbed into circulation, assimilated by cells, and residual waste is egested.",
          "Recall what must happen to food before nutrients can enter body cells."),
        T("How does **egestion** biologically differ from **excretion**?",
          "Egestion is the removal of undigested food residue that never entered cells, whereas excretion is the removal of metabolic cellular wastes",
          [
              "Egestion only occurs in plants, whereas excretion occurs in animals",
              "Egestion removes carbon dioxide and urea, whereas excretion removes cellulose",
              "There is no biological difference between the two terms",
          ],
          "Faeces is unabsorbed dietary matter (egestion), while urine and sweat contain cellular metabolic byproducts (excretion).",
          "Distinguish digestive tract residue from cellular metabolic wastes."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["egestion_excretion_confusion", "nutrition_stages_sequence_error"])


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["pad", "incisor", "diastema", "molar"])
    svg = dentition_svg("herbivore", letters, r)
    v = [
        T(f"Pointer **{letters['diastema']}** marks a wide toothless gap between the front incisors and the cheek molars in herbivores. What is this space called?",
          "Diastema", ["Carnassial cleft", "Pulp cavity", "Alveolar socket"],
          "The diastema allows the tongue to manipulate grass and chew food continuously while gathering new vegetation.",
          "Herbivore gap between biting and grinding teeth.", svg, "Herbivore skull profile showing diastema"),
        T(f"Pointer **{letters['pad']}** indicates the tough keratinised structure on the upper jaw against which the lower incisors bite. What is this structure called?",
          "A horny pad (dental pad)", ["A carnassial blade", "An enamel ridge", "A mandibular incisor"],
          "Ruminant herbivores lack upper incisors; instead, grasses are clamped against the tough horny pad.",
          "Upper jaw biting pad.", svg, "Herbivore skull profile showing dental pad"),
        T(f"Pointer **{letters['molar']}** indicates cheek teeth with sharp, crescent-shaped enamel ridges. What functional role do these teeth perform in herbivores?",
          "Grinding and crushing fibrous plant cell walls (cellulose) through sideways chewing motions",
          ["Tearing raw flesh from animal prey", "Piercing and holding struggling prey", "Injecting chemical digestive enzymes"],
          "Herbivore molars grind tough cellulose fibers to expose cell contents for fermentation.",
          "Chewing tough plant material.", svg, "Herbivore skull profile showing ridged molars"),
        T(f"Why do the cheek teeth at pointer **{letters['molar']}** continue to grow throughout much of a grazing herbivore's life?",
          "To compensate for the severe wear and abrasion caused by grinding abrasive silica in grasses",
          ["To allow the animal to switch to eating meat in winter", "Because teeth are made of cellulose", "To prevent bacteria from producing plaque"],
          "Grass contains abrasive silica particles that rapidly grind down teeth, requiring deep roots or open-rooted growth.",
          "Abrasive grass wears down teeth.", svg, "Herbivore skull profile showing tooth wear adaptations"),
    ]
    it = pick(seed, v)
    return finish(seed, 2, S02, it, "diagram_interpretation", ["diastema_function_misunderstood", "dental_pad_identification_error"])


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["incisor", "canine", "carnassial", "jaw"])
    svg = dentition_svg("carnivore", letters, r)
    v = [
        T(f"Pointer **{letters['canine']}** indicates an elongated, pointed tooth in the carnivore skull. What is the primary function of this tooth?",
          "Piercing, grasping struggling prey, and delivering a killing bite",
          ["Grinding fibrous cellulose cell walls", "Emulsifying dietary fat globules", "Filtering plankton from water"],
          "Carnivore canines are large and curved to hold prey firmly and sever blood vessels or the spinal cord.",
          "Dagger tooth for capturing prey.", svg, "Carnivore skull profile showing canine tooth"),
        T(f"Pointer **{letters['carnassial']}** indicates a specialized shearing pair formed by the last upper premolar and first lower molar. These teeth are called",
          "carnassial teeth", ["wisdom teeth", "incisive tusks", "diastemal plates"],
          "Carnassials act like scissor blades, shearing through tough flesh, tendons, and bone.",
          "Scissor-like flesh shearing teeth.", svg, "Carnivore skull profile showing carnassials"),
        T(f"How does jaw movement in the carnivore skull at pointer **{letters['jaw']}** differ from that of a grazing herbivore?",
          "The carnivore jaw joint is a tight hinge permitting only vertical up-and-down biting, preventing joint dislocation when holding prey",
          ["The carnivore jaw rotates in circular sideways motions to grind bones", "The carnivore lower jaw does not move at all", "The carnivore jaw slides freely forward and backward"],
          "Carnivores have a cylindrical hinge joint allowing powerful vertical scissor action without sideways dislocation.",
          "Vertical scissor bite vs sideways grinding.", svg, "Carnivore skull profile showing jaw joint"),
    ]
    it = pick(seed, v)
    return finish(seed, 3, S03, it, "diagram_interpretation", ["carnassial_identification_error", "jaw_hinge_movement_confusion"])


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["incisor", "canine", "premolar", "molar"])
    svg = dentition_svg("omnivore", letters, r)
    v = [
        T(f"In the adult human dental formula represented at pointer **{letters['incisor']}** (2.1.2.3 / 2.1.2.3), what does the first number '2' represent?",
          "2 chisel-shaped incisors per quadrant adapted for biting and cutting food pieces",
          ["2 large canine teeth for killing prey", "2 pairs of wisdom teeth", "2 deciduous milk teeth remaining"],
          "Human dental formula counts teeth in one half of one jaw: 2 incisors, 1 canine, 2 premolars, 3 molars.",
          "Chisel biting teeth in front.", svg, "Human dental formula diagram"),
        T(f"Pointer **{letters['molar']}** indicates the 3 molars in the adult dental formula. What is the total number of molars present in the complete adult human dentition?",
          "12 molars (3 per quadrant across all 4 quadrants)",
          ["6 molars", "8 molars", "16 molars"],
          "With 3 molars per quadrant: 3 x 4 = 12 total molars (including 4 third molars / wisdom teeth).",
          "Multiply the quadrant molar count by 4 quadrants.", svg, "Human dental formula diagram"),
        T(f"Why is the human dentition (featuring different tooth types like canine pointer **{letters['canine']}**) described as **heterodont** and **omnivore-adapted**?",
          "Humans possess different morphological tooth types (incisors, canines, premolars, molars) allowing consumption of both plant and animal foods",
          ["All human teeth have exactly the same shape and size like a reptile", "Human teeth are replaced continuously every two years", "Humans only possess molars without any cutting teeth"],
          "Heterodont dentition features varied tooth shapes suited to a broad, generalized omnivorous diet.",
          "Different tooth shapes for diverse diet.", svg, "Human dental formula diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 4, S04, it, "diagram_interpretation", ["dental_formula_calculation_error", "heterodont_definition_confusion"])


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    parts = [
        ("enamel", "Enamel", "is the hardest, highly mineralized outer protective layer of the crown"),
        ("dentine", "Dentine", "is the bone-like substance forming the bulk of the tooth under the enamel"),
        ("pulp", "Pulp cavity", "contains living connective tissue, blood vessels for nourishment, and nerve fibers for sensation"),
        ("cementum", "Cementum", "is the specialized calcified substance covering the root and anchoring the tooth to the jawbone"),
        ("gum", "Gum (gingiva)", "is the mucosal tissue covering the alveolar bone of the jaw"),
    ]
    it = label_item(seed, random.Random(seed), parts, tooth_anatomy_svg, None, "Molar tooth cross-section diagram", ["Carnassial", "Diastema"], "tooth tissue")
    return finish(seed, 5, S05, it, "diagram_labelling", ["enamel_dentine_density_swap", "pulp_cavity_contents_error"])


# --------------------------------------------------------------------------- Builders 06-10
def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the fundamental biological distinction between **mechanical digestion** and **chemical digestion**?",
          "Mechanical digestion physically breaks food into smaller pieces to increase surface area without altering chemical bonds, while chemical digestion uses hydrolytic enzymes to break chemical bonds into soluble monomers",
          [
              "Mechanical digestion uses enzymes in the stomach, while chemical digestion uses teeth in the mouth",
              "Mechanical digestion only breaks down proteins, while chemical digestion only breaks down water",
              "Mechanical digestion converts starch directly into glucose without enzymes",
          ],
          "Mechanical breakdown increases the substrate surface area exposed to hydrolytic digestive enzymes.",
          "Physical fragmentation vs enzymatic chemical cleavage."),
        T("Why is mechanical mastication (chewing) by teeth essential for efficient chemical digestion?",
          "It dramatically increases the surface area-to-volume ratio of food particles, giving enzymes greater access to substrate molecules",
          ["It neutralises strong stomach acid", "It destroys all harmful bacteria immediately", "It converts insoluble proteins into fats"],
          "Smaller food fragments provide a vastly expanded surface area for enzyme-substrate collisions.",
          "Surface area to volume ratio for enzyme action."),
        T("Which of the following processes is an example of **mechanical digestion** rather than chemical digestion?",
          "The churning and churning contractions of the muscular stomach wall and the emulsification of fats by bile",
          [
              "The conversion of starch into maltose by salivary amylase",
              "The hydrolysis of proteins into peptides by pepsin",
              "The breakdown of maltose into glucose by maltase",
          ],
          "Muscular churning and bile emulsification physically disperse fats into droplets without breaking covalent bonds.",
          "Physical mixing and fat droplet dispersal without enzymes."),
    ]
    return finish(seed, 6, S06, pick(seed, v), "concept_explanation", ["mechanical_chemical_digestion_distinction", "bile_emulsification_enzyme_misconception"])


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which digestive enzyme is secreted into the oral cavity by the salivary glands, and what is its specific substrate?",
          "Salivary amylase (ptyalin), which hydrolyses cooked starch into the disaccharide maltose",
          [
              "Pepsin, which digests dietary proteins into amino acids",
              "Pancreatic lipase, which hydrolyses lipids into glycerol",
              "Maltase, which breaks down sucrose into fructose",
          ],
          "Salivary amylase initiates carbohydrate digestion by cleaving alpha-1,4-glycosidic bonds in starch to yield maltose.",
          "Enzyme in saliva that breaks down starch."),
        T("What is the physiological role of **mucus (mucin)** secreted in saliva?",
          "It lubricates food particles and binds them into a smooth, cohesive bolus for safe, painless swallowing",
          ["It provides a strongly acidic environment with pH 1.5", "It chemically hydrolyses dietary proteins", "It emulsifies fat droplets"],
          "Mucin acts as a slippery lubricant facilitating bolus cohesion and oesophageal transit.",
          "Lubricating food for swallowing."),
        T("What is the pH environment of human saliva, and why is this significant?",
          "Slightly alkaline to neutral (pH 6.8 - 7.2), which represents the optimum pH for salivary amylase activity",
          ["Strongly acidic (pH 1.5) to dissolve tooth enamel", "Extremely basic (pH 12.0) to denature all enzymes", "Variable between pH 0 and 14"],
          "Salivary amylase functions optimally near neutral pH (6.8 - 7.0).",
          "Neutral oral cavity pH."),
    ]
    return finish(seed, 7, S07, pick(seed, v), "concept_explanation", ["salivary_amylase_substrate_error", "saliva_ph_optimum_misunderstood"])


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("During deglutition (swallowing), what is the vital physiological reflex performed by the **epiglottis**?",
          "It flaps down over the glottis to close off the trachea (windpipe), preventing food from entering the respiratory tract",
          [
              "It opens wide to allow food to enter the lungs for oxygenation",
              "It secretes hydrochloric acid to sterilize the bolus",
              "It contracts circular muscles to pump food into the stomach",
          ],
          "The cartilaginous epiglottis covers the laryngeal opening during swallowing to prevent choking and aspiration pneumonia.",
          "Cartilage flap covering the airway."),
        T("If a person talks or laughs while swallowing, food may accidentally 'go down the wrong pipe'. Which anatomical aperture failed to close properly?",
          "The glottis (opening to the larynx and trachea)",
          ["The cardiac sphincter", "The pyloric sphincter", "The ileocaecal valve"],
          "Talking requires vocal cord vibration and an open glottis, allowing food to slip past the epiglottis into the trachea.",
          "Opening to the respiratory windpipe."),
        T("What is the muscular pharynx in the human digestive and respiratory systems?",
          "A common passage for both food travelling to the oesophagus and air travelling to the trachea",
          ["A digestive organ that absorbs glucose into the blood", "An endocrine gland that secretes insulin", "A storage sac for bile"],
          "The pharynx is the crossroads of the digestive and respiratory tracts.",
          "Common food and airway crossroad."),
    ]
    return finish(seed, 8, S08, pick(seed, v), "concept_explanation", ["epiglottis_function_inversion", "glottis_trachea_aspiration_error"])


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["bolus", "contract", "relax", "wall"])
    svg = peristalsis_svg(letters, r)
    v = [
        T(f"Pointer **{letters['contract']}** marks a region behind the bolus where circular smooth muscle undergoes contraction. What wave-like muscular process is illustrated?",
          "Peristalsis", ["Deglutition", "Mastication", "Emulsification"],
          "Peristalsis is the rhythmic, coordinated contraction and relaxation of smooth muscles propelling contents through the gut.",
          "Muscular wave of the gut.", svg, "Oesophageal peristalsis diagram"),
        T(f"At pointer **{letters['contract']}**, circular smooth muscle contracts while at pointer **{letters['relax']}** longitudinal muscle contracts and circular muscle relaxes. What is the effect on the food bolus?",
          "The bolus is squeezed forward down the alimentary canal towards the stomach, even if the person is upside down",
          ["The bolus is forced backwards out of the mouth", "The bolus stops moving entirely", "The bolus is converted directly into bile"],
          "Peristalsis is an active, involuntary muscular transport mechanism independent of gravity.",
          "Squeezing bolus forward.", svg, "Oesophageal peristalsis diagram"),
        T(f"What type of muscle tissue makes up the wall at pointer **{letters['wall']}**, and is its contraction voluntary or involuntary?",
          "Involuntary smooth muscle controlled by the autonomic nervous system",
          ["Voluntary skeletal muscle controlled by conscious thought", "Cardiac muscle with intercalated discs", "Rigid cartilage tissue without contractions"],
          "The oesophageal and intestinal muscularis externa consists of involuntary smooth muscle.",
          "Smooth involuntary muscle.", svg, "Oesophageal peristalsis diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 9, S09, it, "diagram_interpretation", ["peristalsis_muscle_coordination_error", "gravity_dependence_misconception"])


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    # Uses curated plate or macroscopic anatomical questions
    target_key = pick(seed, ["stomach", "esophagus", "liver", "pancreas"])
    plate_q = build_curated_plate_question(seed, "digestive_system", DIGESTIVE_DATA, target_key, r)
    v = [
        plate_q,
        T("What is the function of the **cardiac sphincter** located at the junction of the oesophagus and stomach?",
          "It acts as a physiological muscular ring valve that prevents acidic stomach contents from refluxing back into the oesophagus",
          [
              "It pumps oxygenated blood from the heart to the stomach",
              "It regulates the release of bile into the duodenum",
              "It absorbs water directly into the coronary arteries",
          ],
          "The lower oesophageal (cardiac) sphincter relaxes to admit the bolus and constricts to prevent acid reflux (heartburn).",
          "Valve between oesophagus and stomach."),
        T("What is the function of the **pyloric sphincter** located at the exit of the stomach?",
          "It controls the gradual, metered release of acidic liquid chyme into the duodenum of the small intestine",
          [
              "It prevents food from entering the large intestine",
              "It produces digestive enzymes like trypsin and lipase",
              "It stores bile produced by the liver",
          ],
          "The pyloric sphincter squirts small aliquots of chyme into the duodenum to ensure optimal neutralization and enzymatic digestion.",
          "Exit valve from stomach to duodenum."),
    ]
    it = pick(seed, v)
    return finish(seed, 10, S10, it, "plate_identification", ["cardiac_pyloric_sphincter_swap", "acid_reflux_mechanism_confusion"])


# --------------------------------------------------------------------------- Builders 11-15
def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary function of **hydrochloric acid (HCl)** secreted by parietal cells in gastric juice?",
          "It provides an acidic pH (1.5 - 2.0) that activates inactive pepsinogen into active pepsin and kills ingested microorganisms",
          [
              "It directly hydrolyses dietary fats into fatty acids",
              "It neutralises acidic chyme to protect the duodenum",
              "It emulsifies large lipid droplets into microscopic micelles",
          ],
          "Gastric HCl creates the optimal pH (1.5-2.0) for pepsin and denatures food proteins while destroying pathogens.",
          "Stomach acid activations and microbial defense."),
        T("In the stomach, the proteolytic enzyme **pepsin** is initially secreted in an inactive form called **pepsinogen**. Why is this inactive precursor necessary?",
          "To prevent the enzyme from auto-digesting the cellular proteins of the gastric mucosa that synthesize it",
          ["To allow pepsin to digest carbohydrates instead of proteins", "Because pepsinogen is active in neutral saliva", "To prevent bile from entering the stomach"],
          "Synthesizing proteases as inactive zymogens protects gland cells from intracellular enzymatic self-destruction.",
          "Protecting gastric cells from self-digestion."),
        T("What is the specific catalytic action of active **pepsin** in the stomach?",
          "It hydrolyses complex proteins into shorter polypeptide chains and peptides",
          ["It completely breaks proteins down into single free amino acids", "It converts starch into maltose", "It splits triglycerides into glycerol"],
          "Pepsin is an endopeptidase that cleaves internal peptide bonds, producing polypeptide fragments.",
          "Initial protein breakdown into polypeptides."),
    ]
    return finish(seed, 11, S11, pick(seed, v), "concept_explanation", ["hcl_digests_food_misconception", "pepsinogen_activation_mechanism"])


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How is the inner stomach lining protected from the corrosive hydrochloric acid (pH 2) and proteolytic pepsin in gastric juice?",
          "Goblet cells and surface mucous cells secrete a thick, alkaline mucus barrier rich in bicarbonate ions that coats the gastric mucosa",
          ["The stomach lining is made of mineralised enamel like teeth", "Stomach acid is neutralized immediately after secretion", "The stomach has no cellular lining"],
          "The gastric mucosal barrier consists of thick bicarbonate-rich mucus and tight junctions preventing acid penetration.",
          "Thick alkaline mucus shield."),
        T("What is a **peptic ulcer**, and what is a frequent microbiological cause of its development in the stomach?",
          "An erosion or sore in the stomach mucosa frequently caused by infection with the bacterium *Helicobacter pylori*",
          [
              "A bacterial infection of the tongue caused by eating too much sugar",
              "A benign tumor in the salivary glands caused by virus infection",
              "An inherited absence of the small intestine",
          ],
          "*Helicobacter pylori* bacteria disrupt the protective mucosal coating, allowing acid and pepsin to erode the underlying tissue.",
          "Stomach sore caused by H. pylori and acid."),
        T("Why can excessive, prolonged consumption of non-steroidal anti-inflammatory drugs (NSAIDs like aspirin or ibuprofen) cause gastric ulcers?",
          "They inhibit prostaglandin synthesis, which reduces protective mucus and bicarbonate secretion in the stomach wall",
          ["They increase the production of salivary amylase in the mouth", "They stimulate the liver to overproduce bile", "They paralyze the peristaltic muscles of the oesophagus"],
          "Prostaglandins promote mucosal blood flow and mucus secretion; blocking them weakens the stomach's protective lining.",
          "Inhibiting protective mucus production."),
    ]
    return finish(seed, 12, S12, pick(seed, v), "concept_explanation", ["peptic_ulcer_etiology_confusion", "mucus_barrier_role_underestimated"])


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = pick(seed, ["small_intestine", "stomach", "liver", "pancreas"])
    plate_q = build_curated_plate_question(seed, "digestive_system", DIGESTIVE_DATA, target_key, r)
    v = [
        plate_q,
        T("What are the three anatomical subdivisions of the human small intestine in sequential order from stomach to large intestine?",
          "Duodenum -> Jejunum -> Ileum",
          [
              "Ileum -> Jejunum -> Duodenum",
              "Duodenum -> Colon -> Ileum",
              "Jejunum -> Duodenum -> Caecum",
          ],
          "The small intestine begins at the C-shaped duodenum, continues into the jejunum, and terminates in the long absorptive ileum.",
          "Three parts of small intestine."),
        T("What major biological events occur specifically in the **duodenum**?",
          "Acidic chyme is neutralised by alkaline secretions, and bile and pancreatic juice enter via the hepatopancreatic ampulla to perform chemical digestion",
          ["Water is reabsorbed to form solid faeces before exiting via the rectum", "Teeth chew food into a bolus", "Insulin is absorbed into red blood cells"],
          "The duodenum is the primary site where digestive secretions from the liver and pancreas mix with chyme.",
          "Mixing bile and pancreatic juice with chyme."),
    ]
    it = pick(seed, v)
    return finish(seed, 13, S13, it, "plate_identification", ["small_intestine_subdivisions_order", "duodenum_primary_role_error"])


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = pick(seed, ["liver", "gallbladder", "stomach", "pancreas"])
    plate_q = build_curated_plate_question(seed, "digestive_system", DIGESTIVE_DATA, target_key, r)
    v = [
        plate_q,
        T("Where is **bile** produced, where is it temporarily stored and concentrated, and into which gut region is it released?",
          "Produced by the liver, stored in the gall bladder, and released into the duodenum via the common bile duct",
          [
              "Produced by the gall bladder, stored in the pancreas, and released into the stomach",
              "Produced by the stomach, stored in the spleen, and released into the colon",
              "Produced by the pancreas, stored in the liver, and released into the mouth",
          ],
          "Hepatocytes synthesize bile continuously; it is concentrated in the gall bladder and discharged into the duodenum post-meal.",
          "Liver makes bile, gall bladder stores it."),
        T("What is the precise mechanical role of bile salts in **emulsification** of dietary fats?",
          "They break large insoluble lipid globules into microscopic droplets, vastly increasing the surface area for pancreatic lipase action",
          ["They chemically hydrolyse triglycerides into fatty acids and glycerol", "They convert lipids into carbohydrates", "They coagulate proteins in gastric juice"],
          "Bile contains no enzymes; its amphipathic salts disperse fats into a fine emulsion to accelerate lipase activity.",
          "Fat dispersal into small droplets without enzymes."),
        T("Does bile contain any digestive enzymes?",
          "No, bile contains no hydrolytic enzymes; its action is entirely non-enzymatic emulsification and acid neutralization",
          ["Yes, bile contains pepsin and trypsin", "Yes, bile contains salivary amylase", "Yes, bile contains maltase and lactase"],
          "Bile is an emulsifier and pH buffer containing bile salts and pigments (bilirubin), but zero enzymes.",
          "Bile contains zero enzymes."),
    ]
    it = pick(seed, v)
    return finish(seed, 14, S14, it, "concept_explanation", ["bile_contains_enzymes_misconception", "liver_gallbladder_role_swap"])


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target_key = pick(seed, ["pancreas", "liver", "stomach", "small_intestine"])
    plate_q = build_curated_plate_question(seed, "digestive_system", DIGESTIVE_DATA, target_key, r)
    v = [
        plate_q,
        T("What is the function of **sodium bicarbonate ($NaHCO_3$)** present in pancreatic juice?",
          "It neutralises the acidic chyme arriving from the stomach, creating an alkaline pH (7.5 - 8.5) necessary for pancreatic enzyme activity",
          ["It activates pepsinogen into active pepsin in the mouth before swallowing", "It converts glucose into glycogen in the colon", "It breaks down dietary cellulose"],
          "Pancreatic bicarbonate raises duodenal pH to alkaline levels (7.8-8.2), neutralizing gastric acid and optimizing pancreatic enzymes.",
          "Bicarbonate neutralises acidic chyme."),
        T("Why would pancreatic enzymes (amylase, trypsin, lipase) fail to function if the pancreas secreted no sodium bicarbonate?",
          "The high acidity of unbuffered stomach chyme (pH 2) would denature the pancreatic enzymes, destroying their active sites",
          ["The enzymes would convert into hydrochloric acid inside the lumen", "The enzymes would digest the liver instead", "The enzymes would turn into lipids"],
          "Pancreatic enzymes have alkaline pH optima; low pH denatures their tertiary protein structure.",
          "Acid denatures pancreatic enzymes."),
    ]
    it = pick(seed, v)
    return finish(seed, 15, S15, it, "concept_explanation", ["bicarbonate_neutralization_purpose", "enzyme_denaturation_by_acid"])


# --------------------------------------------------------------------------- Builders 16-20
def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    enzymes = [
        ("Pancreatic amylase", "Starch", "Maltose (disaccharide)", "cleaves remaining starch molecules in the duodenum"),
        ("Trypsin", "Proteins and polypeptides", "Shorter peptides", "cleaves peptide bonds in an alkaline duodenal environment"),
        ("Pancreatic lipase", "Emulsified lipids (triglycerides)", "Fatty acids and glycerol", "hydrolyses ester bonds in emulsified fat droplets"),
    ]
    idx = seed % len(enzymes)
    e_name, sub, prod, desc = enzymes[idx]
    wrong_prods = [e[2] for e in enzymes if e[0] != e_name] + ["Free amino acids", "Polypeptides"]
    v = [
        T(f"What is the substrate and primary end-product of the pancreatic enzyme **{e_name}**?",
          f"Substrate: {sub} -> End-product: {prod}",
          [
              f"Substrate: {prod} -> End-product: {sub}",
              "Substrate: Cellulose -> End-product: Starch",
              "Substrate: Mineral salts -> End-product: Vitamins",
          ],
          f"{e_name} acts on {sub.lower()} to yield {prod.lower()}.",
          "Match enzyme to its substrate and end product."),
        T("Which three major hydrolytic enzymes are present in pancreatic juice secreted into the duodenum?",
          "Pancreatic amylase (carbohydrates), trypsin (proteins), and pancreatic lipase (lipids)",
          [
              "Pepsin (proteins), salivary amylase (starch), and hydrochloric acid",
              "Bile salts (fats), mucin (lubricant), and rennin",
              "Insulin (glucose), glucagon (glycogen), and adrenaline",
          ],
          "Pancreatic exocrine juice provides comprehensive enzymatic digestion for all 3 major macronutrient classes.",
          "Three digestive enzymes from pancreas."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "concept_explanation", ["pancreatic_enzyme_substrate_confusion", "trypsin_vs_pepsin_ph_mixup"])


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the complete sequential pathway of **carbohydrate chemical digestion** from dietary starch to absorbable monomer?",
          "Starch -(amylase)-> Maltose -(maltase)-> Glucose",
          [
              "Starch -(pepsin)-> Amino acids -(lipase)-> Glucose",
              "Starch -(maltase)-> Sucrose -(amylase)-> Fructose",
              "Glucose -(amylase)-> Starch -(lipase)-> Glycogen",
          ],
          "Amylase (salivary & pancreatic) splits starch into maltose; intestinal maltase then cleaves maltose into absorbable glucose.",
          "Starch to disaccharide to monosaccharide."),
        T("Which disaccharide-cleaving enzymes are present on the brush border of the small intestinal epithelium (succus entericus)?",
          "Maltase (maltose -> glucose), sucrase (sucrose -> glucose + fructose), and lactase (lactose -> glucose + galactose)",
          [
              "Pepsin, trypsin, and chymotrypsin",
              "Pancreatic lipase, bile salts, and cholesterol esterase",
              "Salivary amylase, gastric acid, and rennin",
          ],
          "Intestinal brush border disaccharidases perform the terminal hydrolysis of disaccharides into absorbable monosaccharides.",
          "Disaccharidases in small intestine."),
        T("What is the primary absorbable end-product of carbohydrate digestion that enters the intestinal blood capillaries?",
          "Monosaccharides (principally glucose, along with galactose and fructose)",
          ["Disaccharides like sucrose that cannot cross the mucosa", "Insoluble cellulose fibers", "Triglycerides"],
          "Only single-ring monosaccharide sugars can cross the intestinal epithelial transport carriers into the bloodstream.",
          "Single-sugar units absorbed."),
    ]
    return finish(seed, 17, S17, pick(seed, v), "concept_explanation", ["carbohydrate_digestion_steps_error", "disaccharidase_specificity_confusion"])


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the sequential pathway of **protein chemical digestion** through the human alimentary canal?",
          "Proteins -(pepsin in stomach)-> Polypeptides -(trypsin in duodenum)-> Peptides -(peptidases in ileum)-> Amino acids",
          [
              "Proteins -(amylase)-> Maltose -(pepsin)-> Amino acids",
              "Proteins -(lipase)-> Fatty acids -(trypsin)-> Polypeptides",
              "Amino acids -(pepsin)-> Peptides -(trypsin)-> Proteins",
          ],
          "Proteins are sequentially cleaved into polypeptides by gastric pepsin, then into short peptides by trypsin, and finally into amino acids by peptidases.",
          "Stepwise protein cleavage to amino acids."),
        T("Why are proteins not completely broken down into individual amino acids in the stomach?",
          "Pepsin is an endopeptidase that cleaves internal bonds into polypeptides; terminal exopeptidases are located in the small intestine",
          ["Because stomach acid destroys all protein molecules", "Because the stomach has no blood supply", "Because food leaves the stomach within 1 second"],
          "Complete hydrolysis to free amino acids requires subsequent action by duodenal trypsin and intestinal brush-border peptidases.",
          "Stomach only begins protein cleavage."),
        T("What are the absorbable monomers produced by complete protein digestion?",
          "Amino acids", ["Polypeptides", "Monosaccharides", "Fatty acids"],
          "Proteins must be hydrolyzed to individual amino acids (or di/tripeptides) for absorption into villus capillaries.",
          "Protein building blocks absorbed."),
    ]
    return finish(seed, 18, S18, pick(seed, v), "concept_explanation", ["protein_digestion_sequence_error", "pepsin_complete_breakdown_misconception"])


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are the chemical end-products of dietary triglyceride (lipid) hydrolysis by pancreatic lipase?",
          "Fatty acids and glycerol",
          ["Glucose and amino acids", "Starch and glycogen", "Hydrochloric acid and bile salts produced in the stomach"],
          "Pancreatic lipase hydrolyses the ester bonds in triglycerides to yield free fatty acids and glycerol (or monoglycerides).",
          "Monomers of fats and oils."),
        T("Why does lipid digestion proceed at an extremely slow rate in patients with an obstructed bile duct (e.g. gallstones)?",
          "Without bile salts to emulsify fats into tiny droplets, lipase can only act on the limited surface area of large lipid globules",
          ["Bile contains the only enzyme that digests lipids", "Lipase is produced exclusively by the gall bladder", "Stomach acid cannot enter the duodenum without bile"],
          "Bile emulsification is vital to provide sufficient surface area for water-soluble lipase to access hydrophobic lipid molecules.",
          "Reduced surface area without bile emulsification."),
        T("Unlike amino acids and glucose, where do the majority of digested fatty acids and glycerol go upon absorption into the intestinal villus?",
          "They are re-esterified into chylomicrons and absorbed into the central lymphatic **lacteal** rather than the blood capillaries",
          ["They enter the red blood cells directly in the ileum", "They are exhaled through the lungs", "They are stored in tooth enamel"],
          "Long-chain fatty acids enter the central lacteal vessel and travel through the lymphatic thoracic duct to the bloodstream.",
          "Fat absorption into lymphatic lacteals."),
    ]
    return finish(seed, 19, S19, pick(seed, v), "concept_explanation", ["lipid_end_products_confusion", "lacteal_absorption_route_missed"])


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["pepsin", "amylase", "trypsin"])
    svg = enzyme_ph_curves_svg(letters, r)
    v = [
        T(f"Pointer **{letters['pepsin']}** indicates an enzyme with an optimum activity peak at pH 2.0. Which digestive enzyme is this?",
          "Pepsin (gastric protease in the stomach)",
          ["Salivary amylase (active in mouth)", "Pancreatic trypsin (in duodenum)", "Intestinal maltase (brush border)"],
          "Pepsin requires a strongly acidic environment (pH 1.5 - 2.0) provided by gastric hydrochloric acid for catalytic activity.",
          "Stomach enzyme at pH 2.", svg, "Enzyme pH activity curves"),
        T(f"Pointer **{letters['trypsin']}** indicates an enzyme with an optimum peak at alkaline pH (8.0 - 8.5). Which digestive enzyme does this curve represent?",
          "Pancreatic trypsin (acting in the alkaline duodenum)",
          ["Gastric pepsin", "Salivary amylase", "Carbonic anhydrase"],
          "Pancreatic enzymes like trypsin operate optimally in the alkaline milieu created by sodium bicarbonate in the duodenum.",
          "Alkaline duodenal protease.", svg, "Enzyme pH activity curves"),
        T(f"What happens to the molecular structure and catalytic activity of salivary amylase (pointer **{letters['amylase']}**) when the swallowed bolus enters the stomach at pH 2.0?",
          "The strong acidity disrupts hydrogen and ionic bonds, denaturing the enzyme's active site and permanently terminating its activity",
          ["The enzyme works 10 times faster in the acidic stomach", "The enzyme is converted into pepsin", "The enzyme transforms into a lipid molecule"],
          "Extreme deviations from an enzyme's pH optimum cause denaturation of its active site.",
          "Acid denatures salivary amylase in stomach.", svg, "Enzyme pH activity curves"),
    ]
    it = pick(seed, v)
    return finish(seed, 20, S20, it, "diagram_interpretation", ["enzyme_ph_optimum_identification", "amylase_denaturation_in_stomach"])


# --------------------------------------------------------------------------- Builders 21-25
def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["optimum", "denature", "kinetic"])
    svg = enzyme_temp_curve_svg(letters, r)
    v = [
        T(f"Pointer **{letters['optimum']}** marks the peak rate of reaction on the temperature curve. What temperature is this for human digestive enzymes?",
          "37 °C (normal human body core temperature)",
          ["0 °C (freezing point)", "60 °C (boiling water)", "100 °C (steam temperature)"],
          "Human enzymes evolved to exhibit maximum catalytic turnover at normal physiological body temperature (37°C).",
          "Normal human core body temperature.", svg, "Enzyme temperature activity curve"),
        T(f"Beyond pointer **{letters['optimum']}**, between 45 °C and 60 °C (pointer **{letters['denature']}**), the reaction rate drops sharply to zero. Why does this collapse occur?",
          "Excessive thermal energy breaks hydrogen and disulphide bonds, permanently denaturing the tertiary conformation of the active site",
          ["The substrate molecules all evaporate into gas", "The enzyme turns into glucose", "The water in the gut turns into ice"],
          "High temperatures cause irreversible denaturation of the enzyme's active site, preventing substrate binding.",
          "Heat breaks bonds and denatures active site.", svg, "Enzyme temperature activity curve"),
        T(f"At low temperatures near 10 °C (pointer **{letters['kinetic']}**), why is the rate of enzymatic digestion very low?",
          "Molecules have low kinetic energy, leading to infrequent collisions between enzymes and substrates, but the enzyme is not denatured",
          ["The enzyme has been permanently destroyed by the cold", "The active site has melted", "The substrate has converted into acid"],
          "Low temperatures deactivate enzymes reversibly by lowering kinetic collisions without disrupting covalent or ionic bonds.",
          "Low kinetic energy causes slow collisions.", svg, "Enzyme temperature activity curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 21, S21, it, "diagram_interpretation", ["temperature_optimum_identification", "denaturation_vs_low_kinetic_energy"])


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are the three structural levels of folding in the small intestine that collectively provide an enormous surface area for nutrient absorption?",
          "Circular folds (plicae circulares), microscopic finger-like projections (villi), and submicroscopic hair-like brush border (microvilli)",
          [
              "Teeth, tongue, and salivary glands",
              "Cardiac sphincter, pyloric sphincter, and ileocaecal valve",
              "Lacteal, blood capillary, and goblet cell",
          ],
          "Plicae circulares increase area 3-fold, villi increase it 10-fold, and microvilli increase it 20-fold, achieving a surface area of ~250-300 square meters.",
          "Three levels of intestinal surface expansion."),
        T("Why is an immense internal surface area biologically necessary in the small intestine?",
          "To maximise the rate of nutrient absorption by diffusion and active transport before food moves into the colon",
          ["To store large quantities of bile", "To produce hydrochloric acid", "To allow teeth to chew food inside the gut lumen during peristalsis"],
          "High surface area ensures maximum contact between digested soluble nutrients and epithelial transport proteins.",
          "Maximizing absorption rate."),
        T("What anatomical feature causes chyme to spiral slowly through the small intestine rather than moving in a straight line?",
          "The circular mucosal folds (plicae circulares / valves of Kerckring)",
          ["The cardiac sphincter of the stomach", "The gall bladder", "The epiglottis"],
          "Circular folds force chyme to swirl through the lumen, continually exposing fresh nutrients to the absorptive villi.",
          "Circular folds swirl chyme."),
    ]
    return finish(seed, 22, S22, pick(seed, v), "concept_explanation", ["surface_area_three_levels_confusion", "plicae_circulares_function_error"])


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    # Campbell curated plate for intestinal villus
    target_key = pick(seed, ["columnar_epithelium", "microvilli", "goblet_cell", "lacteal", "capillary_network"])
    plate_q = build_curated_plate_question(seed, "intestinal_villus", VILLUS_DATA, target_key, r)
    v = [
        plate_q,
        T("Why is the epithelial layer of an intestinal villus composed of only a **single layer of columnar cells**?",
          "To minimize the diffusion distance, enabling rapid and efficient absorption of digested nutrients into underlying capillaries and lacteals",
          ["To prevent any nutrients from entering the blood", "To protect against acidic gastric juice", "To anchor teeth into the intestine"],
          "A single cell layer minimizes diffusion barrier thickness according to Fick's law of diffusion.",
          "Thin single layer reduces diffusion distance."),
        T("Which histological cells in the villus epithelium are specialized to secrete protective lubricating mucus?",
          "Goblet cells", ["Parietal cells", "Chief cells", "Alpha islet cells"],
          "Mucus-secreting goblet cells interspersed among columnar enterocytes lubricate chyme and protect the epithelial barrier.",
          "Mucus-secreting epithelial cells."),
    ]
    it = pick(seed, v)
    return finish(seed, 23, S23, it, "plate_identification", ["villus_epithelium_thickness_purpose", "goblet_cell_identification_error"])


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are **microvilli**, and how do they differ in scale from **villi**?",
          "Microvilli are microscopic plasma membrane foldings (brush border) on individual columnar epithelial cells, whereas villi are macroscopic multicellular finger-like projections of the intestinal mucosa",
          [
              "Microvilli are large muscles that pump chyme, while villi are teeth",
              "Microvilli are glands in the stomach, while villi are found in the mouth",
              "Microvilli and villi are identical in size and shape",
          ],
          "Villi are tissue folds visible under light microscopy; microvilli are submicroscopic cellular membrane folds visible under electron microscopy.",
          "Microscopic cell membrane folds vs tissue projections."),
        T("Why is the intestinal brush border (microvilli) equipped with embedded carrier proteins and enzymes?",
          "To perform terminal nutrient hydrolysis and actively transport monosaccharides and amino acids against concentration gradients",
          ["To filter sand out of drinking water", "To store bile for several years", "To secrete hydrochloric acid into blood"],
          "Brush-border membrane transport proteins (e.g. SGLT1 glucose-sodium cotransporters) mediate secondary active transport.",
          "Membrane transport and terminal enzymes."),
        T("By what two transport mechanisms are glucose and amino acids absorbed across the microvilli membrane into epithelial cells?",
          "Facilitated diffusion and secondary active transport (sodium cotransport)",
          ["Bulk phagocytosis and endocytosis only", "Simple passive osmosis only", "Direct filtration through nuclear pores"],
          "Glucose absorption utilizes sodium-dependent active transport (SGLT1) and facilitated diffusion (GLUT2).",
          "Active transport and facilitated diffusion."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "concept_explanation", ["microvilli_vs_villi_scale_confusion", "active_transport_nutrient_absorption"])


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the dual physiological function of the **mucus** secreted by intestinal goblet cells?",
          "It lubricates the moving chyme to prevent abrasive mucosal damage and forms a protective physical barrier against digestive enzymes and gut microbes",
          [
              "It breaks down lipids into fatty acids and glycerol",
              "It stores glycogen for release during fasting",
              "It produces bile salts to emulsify fats",
          ],
          "Intestinal mucus provides mechanical lubrication and chemical protection against autodigestion and bacterial adherence.",
          "Lubrication and protection against enzymes."),
        T("What would be the pathological consequence if goblet cells failed to secrete mucus along the small intestine?",
          "The moving chyme would cause mechanical abrasion, and pancreatic proteases would damage the fragile enterocyte cell membrane",
          ["The small intestine would become completely filled with teeth", "The person would immediately stop producing saliva", "Blood glucose would drop to zero"],
          "Mucus depletion leads to epithelial erosion, inflammation, and loss of absorptive barrier integrity.",
          "Abrasion and enzymatic damage to epithelium."),
        T("What structural shape gives **goblet cells** their distinctive name in histology?",
          "Their apical region is distended with mucinogen droplets like a wine goblet or chalice, while the nucleus sits at the narrow basal pole",
          ["They look like a square cube with motile flagella along the lumen", "They are shaped like long sharp needles", "They are round like red blood cells"],
          "The accumulation of apical mucin granules distends the cell into a cup or goblet shape.",
          "Wine goblet or chalice shape."),
    ]
    return finish(seed, 25, S25, pick(seed, v), "concept_explanation", ["goblet_cell_mucus_function", "enterocyte_protection_mechanism"])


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
