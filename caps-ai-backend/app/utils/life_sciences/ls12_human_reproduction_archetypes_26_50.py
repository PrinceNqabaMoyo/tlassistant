"""Grade 12 Life Sciences: Human Reproduction - Archetypes 26 to 50.

Fully compliant with South African National Curriculum Standards:
- Topic: Human Reproduction (Grade 12 Term 2 Topic 2)
- Subskills 26 to 50
- Vector 2D / Graph SVG diagrams (26-37, 40-44)
- 100% deterministic Python logic, zero LLM calls
- Complies with 6-Pillar Generator Contract and Strict Anti-Leak Law
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_human_reproduction_common import (
    T,
    finish,
    pick,
    menstrual_cycle_graph_svg,
    fertilization_cleavage_svg,
    fetus_extra_embryonic_svg,
)

# ----------------------------------------------------------------------------
# 26. Menstrual Cycle: Menstruation (Days 1–5)
# ----------------------------------------------------------------------------
S26 = "26_menstrual_cycle_phase_1_menstruation_days_1_to_5_endometrial_shedding"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("What physiological event defines **Day 1** of the human menstrual cycle?",
          "The onset of **menstruation** (the breakdown and shedding of the functional layer of the uterine endometrium)",
          ["The rupture of the Graafian follicle during ovulation",
           "The peak concentration of progesterone in maternal blood",
           "The completion of Meiosis II by a fertilized zygote"],
          "Day 1 is clinically marked by the first day of menstrual bleeding caused by the sloughing off of the endometrium.",
          "Day 1 is marked by the start of menstrual bleeding.", spec),
        T("Which hormonal drop triggers the onset of menstrual bleeding around Day 1 of the cycle?",
          "A sharp drop in both **progesterone and oestrogen** following degeneration of the corpus luteum",
          ["A massive surge in thyroid-stimulating hormone",
           "An abrupt increase in human chorionic gonadotropin",
           "A spike in oxytocin secreted by the placenta"],
          "When the corpus luteum degenerates, circulating progesterone and estrogen fall, depriving the endometrium of hormonal support.",
          "Falling progesterone and estrogen cause the endometrium to break down.", spec),
        T("Approximately how long does the normal **menstruation phase** persist in a typical 28-day menstrual cycle?",
          "**3 to 5 days** (typically Days 1 to 5)",
          ["14 to 16 days after ejaculation", "21 to 28 days in the oviduct", "Only 2 hours before lysing"],
          "The menstrual bleeding phase lasts roughly 3 to 7 days, averaging 5 days in healthy reproductive cycles.",
          "Menstruation typically lasts from Day 1 to Day 5.", spec),
    ]
    return finish(seed, 26, S26, pick(seed, v), "diagram_interpretation", ["menstrual_phase_days_1_to_5", "progesterone_withdrawal_bleeding"])


# ----------------------------------------------------------------------------
# 27. Follicular Phase: FSH Stimulation
# ----------------------------------------------------------------------------
S27 = "27_menstrual_cycle_phase_2_follicular_phase_fsh_graafian_follicle_growth"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("During the follicular phase (Days 6 to 13), which hormone secreted by the anterior pituitary gland stimulates the development of a primary follicle into a mature **Graafian follicle**?",
          "**Follicle-stimulating hormone (FSH)**",
          ["Oxytocin", "Prolactin", "Calcitonin"],
          "FSH stimulates granulosa cells in the ovarian cortex, driving primary follicle growth into a fluid-filled mature Graafian follicle.",
          "FSH stimulates ovarian follicle development during the follicular phase.", spec),
        T("Inside the developing Graafian follicle, what primary steroid sex hormone is synthesized and secreted in increasing quantities by the follicular granulosa cells?",
          "**Oestrogen**", ["Progesterone", "Testosterone", "Aldosterone"],
          "The developing follicle acts as an endocrine organ, secreting rising concentrations of oestrogen into the bloodstream.",
          "The developing follicle secretes oestrogen.", spec),
        T("What structural feature characterizes a fully mature **Graafian follicle** just prior to ovulation?",
          "A large, fluid-filled cavity (**antrum**) containing follicular fluid, surrounding a secondary oocyte enclosed in a zona pellucida",
          ["A dense calcified crystalline shell that permanently blocks all enzyme entry",
           "A cluster of multi-flagellated sperm cells",
           "A fully formed amniotic membrane"],
          "A mature tertiary Graafian follicle features an expansive antrum filled with liquor folliculi and a cumulus oophorus surrounding the secondary oocyte.",
          "The mature Graafian follicle contains a large fluid-filled antrum.", spec),
    ]
    return finish(seed, 27, S27, pick(seed, v), "diagram_interpretation", ["follicular_phase_fsh", "graafian_follicle_maturation"])


# ----------------------------------------------------------------------------
# 28. Estrogen: Endometrial Repair & Feedback
# ----------------------------------------------------------------------------
S28 = "28_menstrual_cycle_estrogen_endometrial_repair_and_fsh_negative_feedback"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("What is the physiological effect of rising oestrogen levels on the **uterine endometrium** during the proliferative phase (Days 6 to 13)?",
          "It stimulates **mitotic proliferation and repair of the endometrium**, thickening the lining and reforming spiral blood vessels",
          ["It causes the endometrium to slough off completely",
           "It stops all blood flow to the pelvic organs",
           "It dissolves the muscular myometrium"],
          "Oestrogen stimulates endometrial stromal cell division, re-epithelialisation, and angiogenesis to repair post-menstrual tissue.",
          "Oestrogen repairs and thickens the endometrium after menstruation.", spec),
        T("How does rising moderate oestrogen during the mid-follicular phase regulate the secretion of FSH from the anterior pituitary gland?",
          "Via **negative feedback**, inhibiting FSH secretion to prevent multiple follicles from maturing simultaneously",
          ["Via positive feedback, stimulating massive FSH release",
           "By completely destroying pituitary gonadotroph cells",
           "By converting FSH into progesterone in the liver"],
          "Negative feedback by oestrogen depresses FSH, ensuring that only the single dominant follicle with highest receptor density survives (monovulation).",
          "Moderate oestrogen exerts negative feedback on FSH.", spec),
        T("What unique endocrine response is triggered when oestrogen levels reach a **sustained high peak threshold** around Days 12 to 13 of the cycle?",
          "It switches to **positive feedback**, triggering a massive surge of **luteinizing hormone (LH)** from the pituitary gland",
          ["It causes immediate menopause within 24 hours by halting oogenesis",
           "It converts the uterus into an ovary",
           "It halts all heart contractions"],
          "High threshold oestrogen (>200 pg/mL for >36 hours) acts on the hypothalamus/pituitary to trigger the pre-ovulatory LH surge.",
          "Peak oestrogen triggers the pre-ovulatory LH surge via positive feedback.", spec),
    ]
    return finish(seed, 28, S28, pick(seed, v), "diagram_interpretation", ["estrogen_endometrial_repair", "estrogen_feedback_loops"])


# ----------------------------------------------------------------------------
# 29. Ovulation: Day 14 LH Surge
# ----------------------------------------------------------------------------
S29 = "29_menstrual_cycle_phase_3_ovulation_day_14_lh_surge_follicle_rupture"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("Which pituitary hormonal surge is the direct, essential trigger for **ovulation** on approximately Day 14 of the cycle?",
          "A dramatic surge in **luteinizing hormone (LH)**",
          ["A drop in prolactin", "A surge in adrenaline", "A drop in insulin"],
          "The pre-ovulatory LH surge triggers proteolytic follicular rupture and release of the secondary oocyte ~24–36 hours later.",
          "The LH surge triggers ovulation on Day 14.", spec),
        T("In human reproductive biology, what specific event occurs during **ovulation**?",
          "The **Graafian follicle ruptures**, releasing a secondary oocyte surrounded by corona radiata cells into the pelvic cavity near the Fallopian tube",
          ["The blastocyst implants into the endometrium",
           "The cervix dilates to 10 cm",
           "The sperm cell loses its flagellum"],
          "Ovulation is the discharge of the secondary oocyte from the mature ovarian Graafian follicle.",
          "Ovulation is the release of the secondary oocyte from the ruptured Graafian follicle.", spec),
        T("How long does an ovulated secondary oocyte remain capable of being fertilised as it traverses the Fallopian tube?",
          "Approximately **12 to 24 hours**",
          ["7 to 10 days", "48 to 72 hours", "Only 30 seconds"],
          "If sperm are not present within 12–24 hours post-ovulation, the oocyte begins apoptotic autolysis.",
          "The ovulated egg remains fertile for about 12 to 24 hours.", spec),
    ]
    return finish(seed, 29, S29, pick(seed, v), "diagram_interpretation", ["ovulation_day_14", "lh_surge_follicle_rupture"])


# ----------------------------------------------------------------------------
# 30. Luteal Phase: Corpus Luteum
# ----------------------------------------------------------------------------
S30 = "30_menstrual_cycle_phase_4_luteal_phase_corpus_luteum_progesterone_secretion"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("Following ovulation, what yellow glandular structure develops from the remnants of the ruptured Graafian follicle under the influence of LH?",
          "**The corpus luteum**", ["The corpus callosum", "The polar body", "The placenta"],
          "The luteinized granulosa and theca cells of the ruptured follicle transform into the steroidogenic corpus luteum.",
          "The ruptured follicle becomes the corpus luteum.", spec),
        T("Which two steroid hormones are secreted in abundance by the **corpus luteum** during the luteal phase (Days 15 to 28)?",
          "High levels of **progesterone** and moderate levels of **oestrogen**",
          ["High levels of testosterone and insulin",
           "High levels of FSH and LH",
           "Only oxytocin and prolactin"],
          "The corpus luteum secretes high progesterone and estrogen, preparing the reproductive tract for pregnancy.",
          "The corpus luteum secretes progesterone and oestrogen.", spec),
        T("What is the primary target organ of progesterone secreted during the luteal phase?",
          "**The uterine endometrium**", ["The kidney tubule", "The thyroid gland", "The skeletal muscles"],
          "Progesterone converts the proliferative endometrium into a nutrient-rich secretory bed receptive to blastocyst implantation.",
          "Progesterone targets the uterine endometrium.", spec),
    ]
    return finish(seed, 30, S30, pick(seed, v), "diagram_interpretation", ["luteal_phase_corpus_luteum", "corpus_luteum_progesterone_secretion"])


# ----------------------------------------------------------------------------
# 31. Progesterone: Endometrial Maintenance
# ----------------------------------------------------------------------------
S31 = "31_menstrual_cycle_progesterone_vascular_secretory_endometrium_maintenance"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("What physiological transformations does **progesterone** induce in the uterine endometrium during the secretory phase?",
          "It stimulates endometrial glands to secrete **glycogen-rich fluid**, increases **vascularity (coiling of spiral arteries)**, and maintains mucosal thickness",
          ["It causes the endometrium to break down and shed immediately",
           "It induces rapid skeletal ossification in the pelvic wall",
           "It halts all blood flow through the uterine arteries"],
          "Progesterone transforms the endometrium into a spongy, glandular, vascular secretory tissue ready to nourish an implanting blastocyst.",
          "Progesterone increases vascularity and glandular secretion in the endometrium.", spec),
        T("Why is high progesterone essential throughout early pregnancy?",
          "It **maintains the vascular endometrium** and **suppresses myometrial uterine contractions**, preventing miscarriage",
          ["It accelerates fetal bone fractures",
           "It stimulates the maternal immune system to reject foreign DNA",
           "It triggers maternal ovulation every two weeks"],
          "Progesterone maintains the endometrial decidua and quiets uterine smooth muscle, preventing pregnancy loss.",
          "Progesterone maintains the uterine lining and prevents contractions during pregnancy.", spec),
        T("How does high progesterone feedback to the anterior pituitary gland during the luteal phase?",
          "It **inhibits the secretion of FSH and LH** (negative feedback), preventing the maturation of new ovarian follicles during pregnancy or the luteal phase",
          ["It stimulates double ovulation of 20 eggs",
           "It causes the pituitary gland to release all stored hormones at once",
           "It converts the pituitary into an adrenal gland"],
          "Progesterone inhibits GnRH/FSH/LH release, pausing follicular development until the current cycle resolves.",
          "Progesterone inhibits FSH and LH via negative feedback to prevent new follicles from maturing.", spec),
    ]
    return finish(seed, 31, S31, pick(seed, v), "diagram_interpretation", ["progesterone_endometrial_maintenance", "progesterone_negative_feedback_fsh"])


# ----------------------------------------------------------------------------
# 32. Luteal Degeneration (Corpus Albicans)
# ----------------------------------------------------------------------------
S32 = "32_hormonal_feedback_without_fertilization_corpus_luteum_degeneration_corpus_albicans"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("If fertilisation does NOT occur, what is the fate of the corpus luteum approximately 10 to 12 days post-ovulation (around Day 26)?",
          "It degenerates and regresses into an inactive white fibrous scar called the **corpus albicans**",
          ["It grows into a permanent malignant tumor",
           "It moves down the Fallopian tube into the vagina",
           "It transforms into a mature secondary oocyte"],
          "In the absence of embryonic hCG, luteal cells undergo luteolysis, transforming into the pale fibrous corpus albicans.",
          "The corpus luteum degenerates into the scar-like corpus albicans.", spec),
        T("What immediate endocrine change results from the regression of the corpus luteum into a corpus albicans?",
          "A **precipitous drop in blood progesterone and oestrogen levels**",
          ["A permanent spike in insulin and glucagon",
           "A massive increase in testosterone",
           "Total cessation of all bodily hormone synthesis"],
          "Luteolysis halts steroidogenesis; circulating progesterone and estrogen plummet to basal levels by Day 28.",
          "Progesterone and oestrogen levels drop sharply when the corpus luteum degenerates.", spec),
        T("How does the drop in progesterone at the end of the 28-day cycle enable the **next menstrual cycle** to begin?",
          "It **removes negative feedback inhibition** on the pituitary, allowing **FSH secretion to resume** and stimulate a new cohort of follicles",
          ["It causes permanent menopause in all women by destroying follicles",
           "It forces the ovaries to dissolve completely",
           "It converts blood into amniotic fluid"],
          "Loss of steroid negative feedback disinhibits the hypothalamic-pituitary axis, permitting a new rise in FSH to initiate cycle Day 1.",
          "Falling progesterone removes inhibition on the pituitary, allowing FSH to rise for the next cycle.", spec),
    ]
    return finish(seed, 32, S32, pick(seed, v), "diagram_interpretation", ["corpus_luteum_degeneration", "cycle_restart_fsh_disinhibition"])


# ----------------------------------------------------------------------------
# 33. Interpreting 4-Hormone Menstrual Graphs
# ----------------------------------------------------------------------------
S33 = "33_interpreting_4_hormone_menstrual_cycle_graphs_fsh_lh_estrogen_progesterone"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("During the 28-day menstrual cycle, which hormone exhibits a **sharp, steep spike immediately preceding ovulation** on Day 14?",
          "**Luteinizing hormone (LH)**", ["Progesterone", "FSH", "Prolactin"],
          "The prominent sharp peak at Day 13–14 corresponds to the pre-ovulatory LH surge.",
          "LH shows the sharpest peak just before ovulation at Day 14.", spec),
        T("During the menstrual cycle, which hormone remains low throughout the first 14 days and then rises to form a **large dome-shaped curve during the luteal phase (Days 15–28)**?",
          "**Progesterone**", ["FSH", "LH", "Oxytocin"],
          "Progesterone is minimal prior to ovulation and rises exclusively after the corpus luteum forms in the luteal phase.",
          "Progesterone dominates the second half (luteal phase) of the cycle.", spec),
        T("During the menstrual cycle, what physiological event is occurring in the uterine wall between **Day 1 and Day 5**?",
          "**Menstruation**: the vascular functional layer of the endometrium is being sloughed off and discharged",
          ["Implantation of the morula into the myometrium", "Peak secretion of progesterone by the placenta", "Formation of the corpus luteum from the zygote"],
          "Days 1–5 show the minimum endometrial thickness following menstrual sloughing.",
          "Days 1 to 5 show the shedding of the endometrium during menstruation.", spec),
    ]
    return finish(seed, 33, S33, pick(seed, v), "diagram_interpretation", ["menstrual_graph_interpretation", "hormonal_curves_peak_identification"])


# ----------------------------------------------------------------------------
# 34. Fertilization Mechanism
# ----------------------------------------------------------------------------
S34 = "34_fertilization_mechanism_capacitation_acrosome_reaction_cortical_granules"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fertilization_cleavage_svg(r)
    v = [
        T("In human reproduction, what is the precise biological definition of **fertilisation**?",
          "The fusion of the haploid nucleus of a mature sperm cell ($n$) with the haploid nucleus of a mature ovum ($n$) to form a diploid zygote ($2n$)",
          ["The attachment of the blastocyst to the uterine endometrium",
           "The release of an egg from the Graafian follicle",
           "The division of the zygote into identical twins"],
          "Fertilisation restores the diploid chromosome number ($2n = 46$) by fusing male and female pronuclei.",
          "Fertilisation is the fusion of haploid sperm and ovum nuclei to form a diploid zygote.", spec),
        T("What physiological mechanism (the **cortical reaction**) prevents polyspermy (fertilisation by more than one sperm cell)?",
          "Upon the first sperm entry, cortical granules release enzymes that harden the **zona pellucida** into an impenetrable fertilisation membrane",
          ["The ovum secretes concentrated hydrochloric acid",
           "The Fallopian tube contracts to crush all other sperm",
           "The female white blood cells consume all remaining sperm within one second"],
          "Exocytosis of cortical granules alters zona pellucida sperm receptors (zona reaction), permanently blocking polyspermy.",
          "The cortical reaction hardens the zona pellucida to prevent polyspermy.", spec),
        T("In which anatomical region of the female reproductive tract does fertilisation normally occur?",
          "The **upper third (ampulla) of the Fallopian tube (oviduct)**",
          ["The uterine endometrial cavity", "The cervical canal", "The vaginal fornix"],
          "Fertilisation normally takes place in the ampullary region of the Fallopian tube.",
          "Fertilisation occurs in the upper third of the Fallopian tube.", spec),
    ]
    return finish(seed, 34, S34, pick(seed, v), "diagram_interpretation", ["fertilization_mechanism", "cortical_reaction_blocks_polyspermy"])


# ----------------------------------------------------------------------------
# 35. Cleavage Cascade: Morula Formation
# ----------------------------------------------------------------------------
S35 = "35_cleavage_cascade_zygote_mitotic_cleavage_to_morula_solid_cell_ball"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fertilization_cleavage_svg(r)
    v = [
        T("What term designates the series of rapid mitotic cell divisions undergone by the zygote as it moves along the Fallopian tube without overall growth in size?",
          "**Cleavage**", ["Meiosis", "Ovulation", "Menarche"],
          "Cleavage partitions the large zygote cytoplasm into progressively smaller blastomeres without increasing the embryo's total mass.",
          "Cleavage is the rapid mitotic division of the zygote without growth in size.", spec),
        T("During early embryonic cleavage, identify stage **3**: a solid ball of 16 to 32 blastomeres resembling a mulberry.",
          "**The morula**", ["The blastocyst", "The fetus", "The gastrula"],
          "By Day 3–4 post-fertilisation, cleavage produces a compact solid sphere of cells termed the morula (Latin for mulberry).",
          "The solid ball of cells formed by cleavage is the morula.", spec),
        T("Why does the total volume and mass of the embryo NOT increase during the cleavage stages from zygote to morula?",
          "The cells divide rapidly by mitosis inside the rigid, non-elastic **zona pellucida**, which confines total embryonic volume",
          ["The cells lose their nuclear chromosomes with each division",
           "The embryo is frozen at zero degrees Celsius",
           "The cells undergo continuous apoptotic shrinkage"],
          "Until hatching from the zona pellucida, the embryo is physically constrained; each cleavage division halves blastomere cell size.",
          "The rigid zona pellucida confines the dividing cells, preventing overall growth.", spec),
    ]
    return finish(seed, 35, S35, pick(seed, v), "diagram_interpretation", ["cleavage_divisions", "morula_solid_ball_stage"])


# ----------------------------------------------------------------------------
# 36. Blastocyst Differentiation
# ----------------------------------------------------------------------------
S36 = "36_blastocyst_formation_inner_cell_mass_and_trophoblast_differentiation"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fertilization_cleavage_svg(r)
    v = [
        T("In the early development sequence, identify stage **4**: a hollow fluid-filled sphere of cells containing an inner cell mass and an outer cellular layer.",
          "**The blastocyst**", ["The morula", "The polar body", "The zygote"],
          "By Day 5–6, fluid accumulation creates the blastocyst cavity (blastocoele) surrounded by trophoblast cells with an inner cell mass.",
          "The hollow fluid-filled ball of cells is the blastocyst.", spec),
        T("What is the developmental fate of the **inner cell mass (embryoblast)** of the blastocyst?",
          "It differentiates to form the **embryo proper** and extra-embryonic membranes",
          ["It forms the maternal uterine myometrium",
           "It dissolves into amniotic fluid",
           "It develops into the umbilical arteries only"],
          "The pluripotent inner cell mass gives rise to all tissues and organs of the developing human fetus.",
          "The inner cell mass develops into the embryo proper.", spec),
        T("What is the primary role of the outer cell layer of the blastocyst, termed the **trophoblast**?",
          "It releases proteolytic enzymes that facilitate **implantation into the endometrium** and develops into the fetal portion of the **placenta**",
          ["It forms the central nervous system of the fetus during neurulation",
           "It produces mature spermatozoa",
           "It synthesizes pulmonary surfactant"],
          "Trophoblast cells erode endometrial capillaries to establish implantation and form chorionic villi.",
          "The outer trophoblast facilitates implantation and forms the placenta.", spec),
    ]
    return finish(seed, 36, S36, pick(seed, v), "diagram_interpretation", ["blastocyst_anatomy", "inner_cell_mass_vs_trophoblast"])


# ----------------------------------------------------------------------------
# 37. Implantation in Endometrium
# ----------------------------------------------------------------------------
S37 = "37_implantation_blastocyst_burrowing_into_vascular_endometrium_days_6_to_8"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fertilization_cleavage_svg(r)
    v = [
        T("In human reproduction, what is meant by the term **implantation**?",
          "The process whereby the **blastocyst attaches and embeds into the thick, vascular lining of the uterine endometrium**",
          ["The penetration of the ovum by a single sperm cell in the oviduct",
           "The ejection of the secondary oocyte from the ovary",
           "The surgical cutting of the vas deferens"],
          "Implantation occurs approximately 6 to 8 days following fertilisation, embedding the blastocyst into maternal endometrial tissue.",
          "Implantation is the embedding of the blastocyst into the uterine endometrium.", spec),
        T("Approximately how many days after fertilisation does **implantation** typically occur in the human uterus?",
          "**6 to 8 days** after fertilisation",
          ["Within 2 hours", "30 to 40 days", "Exactly 9 months"],
          "The blastocyst reaches the uterine cavity by Day 5 and implants between Days 6 and 8 post-conception.",
          "Implantation occurs around Day 6 to 8 post-fertilisation.", spec),
        T("What must the blastocyst do prior to establishing direct cellular contact with the endometrium for implantation?",
          "**Hatch from the zona pellucida** (shedding its outer glycoprotein coat)",
          ["Undergo meiotic reduction division",
           "Synthesize adult haemoglobin",
           "Develop complete limbs and digits"],
          "Hatching involves proteolytic digestion of the zona pellucida, exposing the trophoblast surface for adhesion to endometrial microvilli.",
          "The blastocyst hatches from the zona pellucida before implanting.", spec),
    ]
    return finish(seed, 37, S37, pick(seed, v), "diagram_interpretation", ["implantation_definition", "blastocyst_hatching_timing"])


# ----------------------------------------------------------------------------
# 38. Trophoblast & hCG
# ----------------------------------------------------------------------------
S38 = "38_trophoblast_hcg_secretion_maintaining_corpus_luteum_pregnancy_tests"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which pregnancy hormone is secreted by the blastocyst's trophoblast cells immediately following implantation to signal that pregnancy has occurred?",
          "**Human chorionic gonadotropin (hCG)**",
          ["Oxytocin", "Prolactin", "Luteinizing hormone"],
          "Trophoblast cells secrete hCG, which enters maternal blood and prevents luteal regression.",
          "Trophoblast cells secrete hCG upon implantation."),
        T("What is the vital physiological role of **hCG** during the first 10 to 12 weeks of human pregnancy?",
          "It **maintains the corpus luteum**, ensuring continuous secretion of **progesterone and oestrogen** to prevent menstruation",
          ["It triggers contractions of the uterine myometrium",
           "It stimulates the fetal kidneys to excrete bile",
           "It causes the placenta to detach from the uterine wall"],
          "hCG mimics LH, rescuing the corpus luteum and sustaining progesterone output until the mature placenta takes over steroidogenesis.",
          "hCG maintains the corpus luteum to keep progesterone levels high."),
        T("What is the scientific basis of modern home **urine pregnancy tests**?",
          "Monoclonal antibodies on the test strip detect the presence of **human chorionic gonadotropin (hCG)** excreted in maternal urine",
          ["Measuring the concentration of testosterone in urine",
           "Detecting fetal red blood cells in the bladder",
           "Measuring changes in urinary glucose levels"],
          "Home pregnancy tests use immunoassay strips specific to the beta subunit of hCG, detectable in urine ~10–14 days post-fertilisation.",
          "Home pregnancy tests detect hCG in maternal urine."),
    ]
    return finish(seed, 38, S38, pick(seed, v), "concept_explanation", ["hcg_hormone_function", "pregnancy_test_monoclonal_antibodies"])


# ----------------------------------------------------------------------------
# 39. Placental Transition: Week 12
# ----------------------------------------------------------------------------
S39 = "39_placental_transition_placenta_progesterone_secretion_from_week_12"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("By approximately the **10th to 12th week of gestation**, which organ takes over the primary secretion of progesterone to maintain pregnancy?",
          "**The placenta**", ["The maternal thyroid gland", "The fetal liver", "The corpus albicans"],
          "The luteal-placental shift occurs around weeks 8–12, after which the syncytiotrophoblast of the mature placenta produces all necessary progesterone.",
          "The placenta takes over progesterone production by week 12."),
        T("What happens to the **corpus luteum** in the ovary once the placenta assumes full endocrine progesterone synthesis?",
          "It **gradually regresses and degenerates**, as its hormonal function is no longer required",
          ["It transforms into a second fetus",
           "It ruptures and causes severe abdominal haemorrhage",
           "It restarts monthly ovulation immediately"],
          "Once the placenta achieves endocrine autonomy, the corpus luteum slowly atrophies into an inactive remnant.",
          "The corpus luteum regresses after the placenta takes over hormone synthesis."),
        T("Why is the successful transition of endocrine function to the placenta critical around week 12?",
          "Failure of the placenta to produce sufficient progesterone causes **endometrial sloughing and spontaneous abortion (miscarriage)**",
          ["It causes the maternal skeleton to calcify permanently",
           "It leads to the production of four identical twins",
           "It forces the fetus to breathe air prematurely"],
          "Progesterone withdrawal at any stage of pregnancy triggers uterine contractions and endometrial breakdown.",
          "Sufficient placental progesterone is required to prevent miscarriage."),
    ]
    return finish(seed, 39, S39, pick(seed, v), "concept_explanation", ["luteal_placental_shift", "placental_progesterone_maintenance"])


# ----------------------------------------------------------------------------
# 40. Extra-Embryonic Membranes: Amnion & Fluid
# ----------------------------------------------------------------------------
S40 = "40_extra_embryonic_membranes_amnion_and_amniotic_fluid_shock_absorption"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fetus_extra_embryonic_svg(r)
    v = [
        T("Identify the thin inner transparent extra-embryonic membrane enclosing the fluid-filled cavity surrounding the developing fetus.",
          "**The amnion**", ["The chorion", "The allantois", "The yolk sac"],
          "The amnion is the innermost fetal membrane forming a fluid-filled sac that encloses the developing fetus.",
          "The innermost membrane enclosing the fetus is the amnion.", spec),
        T("State TWO vital physiological functions of the **amniotic fluid** surrounding the fetus in utero:",
          "**Acts as a shock absorber** (cushioning against mechanical trauma) and **maintains a constant temperature** while preventing fetal tissues from sticking together",
          ["Provides 90% of the oxygen for fetal cellular respiration",
           "Pumps maternal arterial blood directly into the fetal brain",
           "Digests proteins into amino acids for the mother"],
          "Amniotic fluid buffers against physical impacts, maintains thermal homeostasis, allows symmetrical musculoskeletal movement, and prevents amniotic band adhesions.",
          "Amniotic fluid cushions the fetus against mechanical shocks and maintains temperature.", spec),
        T("What clinical diagnostic procedure inserts a needle through the maternal abdomen to sample fetal cells shed into the **amniotic fluid**?",
          "**Amniocentesis**", ["Laparoscopy", "Biopsy of the ovary", "Dialysis"],
          "Amniocentesis samples amniocytes suspended in amniotic fluid to analyze fetal chromosomal karyotypes (e.g. Down syndrome).",
          "Amniocentesis samples amniotic fluid for fetal genetic testing.", spec),
    ]
    return finish(seed, 40, S40, pick(seed, v), "diagram_identification", ["amnion_membrane_anatomy", "amniotic_fluid_functions"])


# ----------------------------------------------------------------------------
# 41. Extra-Embryonic Membranes: Chorion
# ----------------------------------------------------------------------------
S41 = "41_extra_embryonic_membranes_chorion_and_chorionic_villi_maternal_interlock"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fetus_extra_embryonic_svg(r)
    v = [
        T("Identify the tough outer extra-embryonic membrane that develops elaborate **chorionic villi** to interlock with the maternal endometrium.",
          "**The chorion**", ["The amnion", "The yolk sac", "The allantois"],
          "The chorion is the outermost fetal membrane; its branching chorionic villi invade maternal decidua to construct the placenta.",
          "The outermost fetal membrane forming the placenta is the chorion.", spec),
        T("What is the primary physiological function of the microscopic **chorionic villi** projecting into maternal blood spaces?",
          "Greatly **increasing the surface area** for the diffusional exchange of respiratory gases, nutrients, and metabolic wastes between mother and fetus",
          ["Blocking all ultrasound sound waves during scans",
           "Filtering urine produced by the maternal bladder",
           "Synthesizing maternal insulin"],
          "Branching chorionic villi create an enormous surface area (~14 square meters at term) optimized for passive and active transplacental exchange.",
          "Chorionic villi provide a massive surface area for maternal-fetal exchange.", spec),
        T("Which prenatal diagnostic test biopsies tissue from the chorionic villi at 10 to 12 weeks of pregnancy to detect chromosomal abnormalities?",
          "**Chorionic Villus Sampling (CVS)**",
          ["Amniocentesis", "Ultrasound Doppler", "Pap smear"],
          "CVS biopsies chorionic villus tissue transcervically or transabdominally for early fetal karyotyping.",
          "Chorionic villus sampling biopsies placental villi for genetic analysis.", spec),
    ]
    return finish(seed, 41, S41, pick(seed, v), "diagram_identification", ["chorion_membrane_function", "chorionic_villi_surface_area"])


# ----------------------------------------------------------------------------
# 42. Placenta Physiology: Exchange
# ----------------------------------------------------------------------------
S42 = "42_placenta_physiology_diffusional_nutrient_respiratory_waste_exchange"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fetus_extra_embryonic_svg(r)
    v = [
        T("What dual physiological role is performed by the **placenta** during human gestation?",
          "**Exchange organ** (transporting oxygen/nutrients from mother to fetus, and carbon dioxide/urea from fetus to mother) and **endocrine gland** (secreting progesterone)",
          ["Skeletal support and muscular contraction organ",
           "Digestive stomach that grinds solid food for the fetus",
           "Air-breathing lung that inhales atmospheric nitrogen directly"],
          "The placenta acts as fetal lungs, kidneys, intestine, and endocrine gland simultaneously.",
          "The placenta exchanges nutrients, gases, and wastes, and secretes progesterone.", spec),
        T("Which substances diffuse across the placental membrane from the **maternal blood into the fetal circulation**?",
          "**Oxygen, glucose, amino acids, vitamins, mineral ions, and maternal IgG antibodies**",
          ["Carbon dioxide, urea, and uric acid",
           "Digestive enzymes and gastric acid",
           "Bile salts and adult red blood cells"],
          "Nutrients and respiratory oxygen diffuse down concentration gradients into fetal capillary blood, accompanied by protective maternal IgG antibodies.",
          "Oxygen, nutrients, and antibodies diffuse from mother to fetus across the placenta.", spec),
        T("Which metabolic excretory wastes diffuse across the placental barrier from the **fetal blood into the maternal circulation** for excretion by maternal kidneys and lungs?",
          "**Carbon dioxide ($CO_2$) and urea**",
          ["Oxygen and glucose", "Glycogen and insulin", "Fibrinogen and platelets"],
          "Fetal metabolic by-products ($CO_2$, urea, creatinine) cross the placenta into maternal veins and are cleared by maternal renal and respiratory systems.",
          "Carbon dioxide and urea diffuse from fetal blood to maternal blood.", spec),
    ]
    return finish(seed, 42, S42, pick(seed, v), "diagram_identification", ["placental_exchange_physiology", "maternal_fetal_transport"])


# ----------------------------------------------------------------------------
# 43. Separation of Maternal & Fetal Blood
# ----------------------------------------------------------------------------
S43 = "43_separation_of_maternal_and_fetal_blood_microcirculation_high_pressure_buffer"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fetus_extra_embryonic_svg(r)
    v = [
        T("Why is it vital that **maternal blood and fetal blood do NOT mix directly** across the placental membrane?",
          "Maternal blood has a **higher systolic blood pressure** that would rupture delicate fetal capillaries, and **immune incompatibility (e.g. ABO/Rh antigens)** would trigger fatal agglutination",
          ["Fetal blood is warm while maternal blood is freezing cold",
           "Mixing blood would permanently stop the mother's heartbeat",
           "Fetal blood contains no cellular DNA"],
          "The placental barrier buffers against high maternal arterial pressure and prevents maternal antibodies/leukocytes from attacking foreign fetal paternal antigens.",
          "Blood separation protects fetal capillaries from high maternal pressure and prevents immune agglutination.", spec),
        T("How do substances pass between maternal and fetal circulations if the bloodstreams never physically touch or mix?",
          "Via **diffusion, facilitated diffusion, active transport, and pinocytosis** across the thin microscopic placental barrier (chorionic villus wall and capillary endothelium)",
          ["Through large open holes in the umbilical cord",
           "By vaporisation into gas bubbles",
           "By white blood cells carrying individual molecules on their surfaces"],
          "Maternal blood pools in intervillous spaces; nutrients and gases cross the thin syncytiotrophoblast and capillary endothelial cells without cellular mixing.",
          "Transport occurs via diffusion across the microscopic placental membrane.", spec),
        T("What protective immunological benefit does cross-placental transfer of maternal **IgG antibodies** confer on the newborn infant?",
          "**Passive immunity** protecting the neonate against infectious pathogens for several months after birth until the infant's own immune system matures",
          ["Permanent immunity against all genetic mutations and chromosomal defects",
           "The ability to produce insulin without a pancreas",
           "Immunity to physical fractures"],
          "Maternal IgG antibodies transferred across the placenta grant temporary passive humoral immunity during early infancy.",
          "Maternal IgG antibodies cross the placenta to provide passive immunity for the newborn.", spec),
    ]
    return finish(seed, 43, S43, pick(seed, v), "diagram_identification", ["separation_maternal_fetal_blood", "placental_barrier_pressure_buffer"])


# ----------------------------------------------------------------------------
# 44. Umbilical Cord Anatomy
# ----------------------------------------------------------------------------
S44 = "44_umbilical_cord_anatomy_one_umbilical_vein_and_two_umbilical_arteries"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = fetus_extra_embryonic_svg(r)
    v = [
        T("What is the vascular composition of the human **umbilical cord** connecting the fetus to the placenta?",
          "**One umbilical vein** and **two umbilical arteries** embedded in gelatinous Wharton's jelly",
          ["Two umbilical veins and one umbilical artery",
           "Four veins and no arteries",
           "One continuous open tube without blood vessels"],
          "The umbilical cord contains three vessels: a single large vein and two smaller coiled arteries surrounded by Wharton's jelly.",
          "The umbilical cord contains one vein and two arteries.", spec),
        T("What type of blood is transported by the single **umbilical vein** in the fetus?",
          "**Oxygenated, nutrient-rich blood** travelling from the placenta towards the fetal heart",
          ["Deoxygenated, waste-laden blood travelling away from the fetus",
           "Pure digestive enzymes from the maternal liver",
           "Amniotic fluid pumped into the fetal lungs"],
          "Unlike adult veins, the umbilical vein carries freshly oxygenated, nutrient-saturated blood from the placenta to the fetal vena cava via the ductus venosus.",
          "The umbilical vein transports oxygenated nutrient-rich blood from placenta to fetus.", spec),
        T("What type of blood is transported by the **two umbilical arteries**?",
          "**Deoxygenated, metabolic waste-laden blood** travelling from the fetal internal iliac arteries back to the placenta",
          ["Oxygenated blood from the maternal lungs via direct fusion",
           "Arterial blood containing maternal milk",
           "Hormones travelling to the mother's brain"],
          "The two umbilical arteries return oxygen-depleted blood containing fetal carbon dioxide and urea to placental villi for excretion.",
          "The umbilical arteries carry deoxygenated waste-laden blood from fetus to placenta.", spec),
    ]
    return finish(seed, 44, S44, pick(seed, v), "diagram_identification", ["umbilical_cord_vascular_anatomy", "umbilical_vein_vs_arteries"])


# ----------------------------------------------------------------------------
# 45. Teratogens & Placental Vulnerabilities
# ----------------------------------------------------------------------------
S45 = "45_placental_barrier_vulnerabilities_teratogens_alcohol_nicotine_rubella_hiv"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What term designates environmental agents, chemicals, or microorganisms capable of crossing the placenta and causing congenital birth defects or developmental malformations in the embryo?",
          "**Teratogens**", ["Antigens", "Antibodies", "Prostaglandins"],
          "Teratogens (e.g. alcohol, thalidomide, rubella virus) disrupt embryonic morphogenesis during critical organogenic developmental windows.",
          "Agents that cause developmental birth defects are teratogens."),
        T("What severe developmental condition can afflict children born to mothers who consume alcohol during pregnancy?",
          "**Fetal Alcohol Syndrome (FAS)**, characterized by microcephaly, distinct facial dysmorphisms, and permanent cognitive impairment",
          ["Sickle cell anaemia", "Cystic fibrosis", "Down syndrome"],
          "Alcohol readily crosses the placental barrier; fetal ethanol toxicity impairs neuronal migration, causing microcephaly, stunted growth, and neurobehavioral deficits.",
          "Maternal alcohol consumption causes Fetal Alcohol Syndrome (FAS)."),
        T("Which infectious pathogen can cross the placental barrier or be transmitted during childbirth, requiring preventative antiretroviral therapy (PMTCT) in South African clinics?",
          "**Human Immunodeficiency Virus (HIV)**",
          ["Bacterial pneumonia", "Athlete's foot fungus", "Poliomyelitis"],
          "Vertical transmission of HIV from mother to child is prevented using maternal and neonatal antiretroviral therapy (PMTCT regimens).",
          "Antiretrovirals prevent mother-to-child transmission of HIV."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["teratogens_placental_barrier", "fetal_alcohol_syndrome_prevention"])


# ----------------------------------------------------------------------------
# 46. Hormonal Contraception
# ----------------------------------------------------------------------------
S46 = "46_contraception_hormonal_combined_pill_and_injections_ovulation_suppression"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary biological mechanism of action of **hormonal contraceptives** (such as the combined oral contraceptive pill or Depo-Provera injection)?",
          "They maintain steady levels of synthetic **progesterone and oestrogen**, which inhibit pituitary secretion of **FSH and LH via negative feedback**, thereby **suppressing ovulation**",
          ["They physically dissolve all sperm cells entering the uterus",
           "They permanently seal the Fallopian tubes with scar tissue",
           "They destroy all primordial follicles in the ovaries"],
          "By mimicking luteal steroid levels, hormonal contraceptives suppress the mid-cycle LH surge, preventing ovulation; they also thicken cervical mucus.",
          "Hormonal contraceptives suppress FSH and LH to prevent ovulation."),
        T("How does the synthetic progesterone component in contraceptive injections (e.g. Petogen, Depo-Provera) provide secondary contraceptive protection?",
          "It **thickens cervical mucus** to impede sperm penetration and makes the **endometrium thin and hostile** to implantation",
          ["It increases body temperature to 42 degrees Celsius",
           "It neutralizes all testosterone in the male partner",
           "It forces the uterus into continuous active labour"],
          "Progestins thicken cervical mucus into a viscous plug impassable to sperm and cause endometrial atrophy.",
          "Progestins thicken cervical mucus and prevent endometrial receptivity."),
        T("Do hormonal contraceptive pills provide protection against **Sexually Transmitted Infections (STIs)** including HIV?",
          "**No**, hormonal methods prevent pregnancy only; they offer **zero protection against STIs and HIV**",
          ["Yes, they destroy all viruses in bodily fluids",
           "Yes, but only if taken with fruit juice",
           "Yes, because they contain antibiotics"],
          "Hormonal contraceptives regulate endocrine gametogenesis but do not create a physical barrier against pathogen transmission.",
          "Hormonal contraceptives do not protect against STIs or HIV."),
    ]
    return finish(seed, 46, S46, pick(seed, v), "concept_explanation", ["hormonal_contraception_mechanism", "ovulation_suppression_fsh_lh"])


# ----------------------------------------------------------------------------
# 47. Barrier Contraception
# ----------------------------------------------------------------------------
S47 = "47_contraception_barrier_methods_male_female_condoms_and_sti_prevention"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which contraceptive method is the ONLY method that provides **dual protection**: preventing both unintended pregnancy AND transmission of **STIs (including HIV)**?",
          "**Male and female barrier condoms (latex or polyurethane)**",
          ["Combined oral contraceptive pills",
           "Intrauterine contraceptive devices (IUDs)",
           "Surgical vasectomy"],
          "Condoms provide a physical sheath preventing bodily fluid contact, protecting against both gamete fusion and pathogen exchange.",
          "Condoms provide dual protection against pregnancy and STIs/HIV."),
        T("How do **barrier methods** of contraception (such as male condoms, female condoms, and cervical diaphragms) work mechanically?",
          "They create a physical barrier that **prevents spermatozoa from entering the cervix and female reproductive tract**",
          ["They alter pituitary hormone secretion to stop ovulation",
           "They cause chemical sterilization of the ovarian cortex",
           "They accelerate embryonic passage through the Fallopian tube"],
          "Barrier methods physically separate ejaculated semen from the female reproductive mucosal surfaces.",
          "Barrier methods physically block sperm from entering the female tract."),
        T("What is a common cause of barrier contraceptive failure among adolescents?",
          "**Incorrect or inconsistent usage**, slippage, breakage due to oil-based lubricants, or late application during intercourse",
          ["Development of antibodies against latex in 99% of people",
           "Condoms expiring within 5 minutes of opening",
           "Microscopic sperm passing directly through intact latex rubber"],
          "User-dependent factors (improper unrolling, lack of tip reservoir space, oil lubricant degradation) account for typical-use failure rates.",
          "Incorrect or inconsistent use causes barrier failure."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["barrier_contraception_condoms", "dual_protection_sti_hiv"])


# ----------------------------------------------------------------------------
# 48. Intrauterine Devices (IUD)
# ----------------------------------------------------------------------------
S48 = "48_contraception_intrauterine_devices_iud_copper_vs_hormonal_mechanisms"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is an **Intrauterine Device (IUD / loop)** and where is it positioned?",
          "A small, T-shaped plastic or copper device inserted by a healthcare professional **into the uterine cavity** to prevent pregnancy for 5 to 10 years",
          ["A circular ring worn on the finger",
           "A capsule implanted beneath the skin of the forearm",
           "A patch applied to the shoulder"],
          "An IUD is a long-acting reversible contraceptive deployed directly inside the endometrial cavity.",
          "An IUD is a T-shaped device inserted into the uterine cavity."),
        T("What is the contraceptive mechanism of action of a **copper-releasing IUD**?",
          "Copper ions release into the uterine cavity, acting as a **spermicide** (paralyzing sperm motility) and inducing a localized sterile inflammatory reaction preventing fertilisation",
          ["It permanently stops the heart of the female",
           "It emits radioactive gamma rays that destroy follicles",
           "It blocks the Fallopian tubes with copper wire"],
          "Copper ions alter cervical mucus and are toxic to sperm flagellar motility and enzymatic viability, preventing fertilisation.",
          "Copper IUDs release copper ions that act as a spermicide."),
        T("How does a **hormone-releasing IUD** (e.g. Mirena) prevent conception?",
          "It continuously releases low-dose **levonorgestrel (progestin)**, thinning the endometrium and thickening cervical mucus to block sperm transit",
          ["It freezes the ovaries at zero degrees",
           "It stimulates the pituitary to release continuous oxytocin",
           "It converts all ova into male sperm cells"],
          "Hormonal IUDs deliver localized progestin, suppressing endometrial proliferation and creating an impassable cervical mucus barrier.",
          "Hormonal IUDs release progestin to thin the endometrium and thicken cervical mucus."),
    ]
    return finish(seed, 48, S48, pick(seed, v), "concept_explanation", ["iud_mechanisms", "copper_vs_hormonal_iud"])


# ----------------------------------------------------------------------------
# 49. Surgical Sterilization
# ----------------------------------------------------------------------------
S49 = "49_contraception_surgical_sterilization_vasectomy_versus_tubal_ligation"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Compare the surgical contraceptive procedures **vasectomy** in males and **tubal ligation** in females:",
          "Vasectomy involves **cutting and tying the vas deferens (sperm ducts)**; Tubal ligation involves **cutting and tying the Fallopian tubes (oviducts)**",
          ["Vasectomy removes the penis; Tubal ligation removes the ovaries",
           "Vasectomy removes the urinary bladder; Tubal ligation removes the cervix",
           "Both procedures involve removing the pituitary gland"],
          "Vasectomy blocks sperm transport from the epididymis; tubal ligation blocks ovum and sperm encounter in the Fallopian tube.",
          "Vasectomy severs the vas deferens; tubal ligation severs the Fallopian tubes."),
        T("Why does a man who has undergone a successful vasectomy still produce normal **ejaculatory semen** during orgasm?",
          "Semen volume is composed predominantly ($>95\\%$) of secretions from the **seminal vesicles and prostate gland**, which enter the urethra downstream of the vas deferens cut",
          ["The vas deferens reconnects itself during intercourse",
           "The testes manufacture synthetic semen directly in the penis",
           "Sperm cells turn into liquid seminal fluid"],
          "Sperm contribute only 2–5% of semen volume. Accessory glands continue contributing their fluids to the ejaculate, which simply lacks sperm (azoospermia).",
          "Seminal vesicles and prostate gland still contribute >95% of semen volume."),
        T("Does tubal ligation in a female affect her normal **menstrual cycle, ovulation, or ovarian hormone production**?",
          "**No**, because ovarian blood supply remains intact; hormones circulate via the bloodstream, and ovulation still occurs, but the egg cannot meet sperm and degenerates",
          ["Yes, it induces immediate permanent menopause by arresting all follicles",
           "Yes, it stops the ovaries from producing oestrogen",
           "Yes, menstruation ceases entirely"],
          "Tubal ligation is purely mechanical duct occlusion; endocrine hormones travel through pelvic blood vessels, maintaining normal cyclic menses.",
          "Tubal ligation does not alter hormone production or monthly menstruation."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "concept_explanation", ["surgical_sterilization_comparison", "vasectomy_and_tubal_ligation"])


# ----------------------------------------------------------------------------
# 50. Infertility & Assisted Reproduction (IVF & ICSI)
# ----------------------------------------------------------------------------
S50 = "50_infertility_causes_and_assisted_reproductive_technology_ivf_icsi"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is a common physiological cause of **female infertility** resulting from pelvic inflammatory disease (PID) or sexually transmitted infections?",
          "**Occlusion (blockage) and scarring of the Fallopian tubes**, preventing sperm from reaching the ovum or trapping the fertilised egg",
          ["Excessive production of umbilical cords in the ovary",
           "The presence of three X chromosomes in heart cells",
           "Enlargement of the vocal cords during puberty"],
          "Tubal scarring (salpingitis from chlamydia/gonorrhea) mechanically obstructs gamete transit, causing infertility or ectopic gestation.",
          "Blockage of Fallopian tubes prevents sperm from reaching the egg."),
        T("What assisted reproductive technology involves harvesting mature oocytes from the ovary, fertilising them with sperm in a laboratory culture dish, and transferring the resulting blastocyst into the uterus?",
          "**In Vitro Fertilisation (IVF)**",
          ["Amniocentesis", "Tubal ligation", "Somatic cell nuclear transfer"],
          "IVF bypasses obstructed Fallopian tubes by performing fertilisation and early cleavage in vitro before uterine embryo transfer.",
          "IVF fertilises eggs in a laboratory dish before uterine embryo transfer."),
        T("What specialised micromanipulation technique (**ICSI**) is utilized in IVF laboratories when male infertility is caused by severe low sperm count (oligozoospermia) or poor sperm motility?",
          "**Intracytoplasmic Sperm Injection (ICSI)**: injecting a single selected spermatozoon directly into the cytoplasm of a mature secondary oocyte",
          ["Surgically replacing the testicles with synthetic implants",
           "Administering large volumes of testosterone directly to the baby",
           "Filtering the mother's blood through an artificial kidney"],
          "ICSI overcomes defective sperm motility or acrosome reactions by mechanically injecting an individual sperm directly into the ooplasm.",
          "ICSI injects a single sperm directly into the oocyte cytoplasm."),
    ]
    return finish(seed, 50, S50, pick(seed, v), "scientific_investigation", ["infertility_causes_tubal_occlusion", "ivf_and_icsi_technologies"])


BUILDERS_26_50: Dict[str, Any] = {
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
