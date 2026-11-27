"""Grade 12 Life Sciences: Human Reproduction - Archetypes 01 to 25.

Fully compliant with South African National Curriculum Standards:
- Topic: Human Reproduction (Grade 12 Term 2 Topic 2)
- Subskills 01 to 25
- Campbell Curated Plates for anatomical identification (01-14)
- Vector 2D / Graph SVG diagrams (19-20, 25)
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
    build_reproductive_plate_spec,
    sperm_cell_svg,
    menstrual_cycle_graph_svg,
)

# ----------------------------------------------------------------------------
# 01. Testes & Seminiferous Tubules
# ----------------------------------------------------------------------------
S01 = "01_male_anatomy_testes_seminiferous_tubules_and_leydig_cells"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "testis", seed)
    pin = spec["target_pin"]
    v = [
        T(f"In the male reproductive system, which organ designated by pin **{pin}** contains the seminiferous tubules responsible for spermatogenesis and interstitial cells of Leydig producing testosterone?",
          "**The testis (testicle)**",
          ["The prostate gland", "The seminal vesicle", "The urinary bladder"],
          "The testes are the primary male gonads located inside the scrotum, housing seminiferous tubules and testosterone-secreting Leydig cells.",
          "The testis produces sperm cells and secretes testosterone.", spec),
        T(f"Which endocrine hormone is synthesized and secreted by the interstitial cells of Leydig located between the seminiferous tubules of the organ at pin **{pin}**?",
          "**Testosterone**", ["Estrogen", "Progesterone", "Oxytocin"],
          "Interstitial cells of Leydig in the testes produce the primary androgen testosterone under luteinizing hormone (LH) stimulation.",
          "Leydig cells in the testis synthesize testosterone.", spec),
        T(f"What cellular process occurs continuously within the germinal epithelium lining the seminiferous tubules of the organ designated by pin **{pin}** from puberty onwards?",
          "**Spermatogenesis** (meiotic production of haploid sperm cells)",
          ["Glycogenesis", "Ultrafiltration", "Cellular respiration of urea"],
          "Spermatogenesis takes place within the seminiferous tubules, producing millions of spermatozoa daily.",
          "Spermatogenesis occurs in the seminiferous tubules of the testis.", spec),
    ]
    return finish(seed, 1, S01, pick(seed, v), "diagram_identification", ["testis_anatomy_function", "seminiferous_tubules_leydig_cells"])


# ----------------------------------------------------------------------------
# 02. Scrotum & Thermoregulation
# ----------------------------------------------------------------------------
S02 = "02_male_anatomy_scrotum_thermoregulation_testicular_temperature"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "scrotum", seed)
    pin = spec["target_pin"]
    v = [
        T(f"In the male reproductive system, what is the vital physiological function of the external sac designated by pin **{pin}**?",
          "**Thermoregulation**: holding the testes outside the abdominal cavity at a temperature **$2\\text{--}3^\\circ\\text{C}$ below core body temperature** required for viable spermatogenesis",
          ["Storing concentrated urine before expulsion",
           "Synthesizing seminal plasma prostaglandins",
           "Filtering lymph fluid before it reaches the penis"],
          "Human spermatogenesis is heat-sensitive; the scrotum maintains testicular temperature at approximately 34–35°C (2–3°C cooler than the 37°C abdominal core).",
          "The scrotum holds testes 2-3°C cooler than core body temperature for sperm production.", spec),
        T(f"Identify the cutaneous sac designated by pin **{pin}** that encloses and protects the testes.",
          "**The scrotum**", ["The epididymis", "The prepuce (foreskin)", "The prostate gland"],
          "The scrotum is an external pouch of skin and smooth muscle (dartos and cremaster) housing the testes.",
          "The external pouch holding the testes is the scrotum.", spec),
        T(f"How do the dartos and cremaster muscles of the organ at pin **{pin}** respond when ambient environmental temperature drops sharply?",
          "They **contract**, pulling the testes closer to the warm pelvic core to prevent excessive testicular cooling",
          ["They relax completely, allowing the testes to hang lower",
           "They secrete alkaline sweat to insulate the epididymis",
           "They constrict the urethra to conserve body heat"],
          "Cold temperatures cause muscular contraction that elevates the testes closer to abdominal warmth.",
          "Scrotal muscles contract in cold temperatures to conserve heat.", spec),
    ]
    return finish(seed, 2, S02, pick(seed, v), "diagram_identification", ["scrotum_thermoregulation", "spermatogenesis_temperature_optimum"])


# ----------------------------------------------------------------------------
# 03. Epididymis
# ----------------------------------------------------------------------------
S03 = "03_male_anatomy_epididymis_sperm_maturation_motility_storage"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "epididymis", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What physiological processes occur within the tightly coiled tubular structure designated by pin **{pin}** situated along the posterior surface of the testis?",
          "**Maturation of immature spermatozoa** (gaining forward motility) and **temporary storage** of sperm prior to ejaculation",
          ["Initial meiotic reduction division of primary spermatocytes",
           "Neutralisation of acidic urine inside the urethra",
           "Production of testosterone and luteinizing hormone"],
          "Sperm exiting the seminiferous tubules enter the epididymis, where they undergo physiological maturation, acquire flagellar motility, and are stored.",
          "The epididymis is the site of sperm maturation and temporary storage.", spec),
        T(f"Identify the comma-shaped, highly convoluted duct system designated by pin **{pin}**.",
          "**The epididymis**", ["The vas deferens", "The seminal vesicle", "The bulbourethral gland"],
          "The epididymis consists of a head, body, and tail capping the posterior border of each testis.",
          "The comma-shaped structure on the testis is the epididymis.", spec),
        T(f"If a male develops bilateral infection and occlusion of the duct designated by pin **{pin}**, what reproductive consequence will result?",
          "**Infertility** due to failure of mature motile spermatozoa to reach the vas deferens, while testosterone production remains unaffected",
          ["Complete loss of secondary sexual characteristics",
           "Inability of the anterior pituitary gland to secrete LH and FSH",
           "Total cessation of urine expulsion from the bladder"],
          "Occlusion of the epididymis blocks sperm transit into the ejaculate (azoospermia), causing infertility without impairing testicular endocrine hormone synthesis.",
          "Blockage of the epididymis prevents sperm transit, causing infertility.", spec),
    ]
    return finish(seed, 3, S03, pick(seed, v), "diagram_identification", ["epididymis_sperm_maturation", "epididymal_storage_function"])


# ----------------------------------------------------------------------------
# 04. Vas Deferens
# ----------------------------------------------------------------------------
S04 = "04_male_anatomy_vas_deferens_sperm_transport_peristalsis"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "vas_deferens", seed)
    pin = spec["target_pin"]
    v = [
        T(f"What is the biological function of the thick muscular tube designated by pin **{pin}** that ascends from the epididymis into the pelvic cavity?",
          "**Propelling mature spermatozoa** from the epididymis to the ejaculatory duct and urethra via smooth muscle peristaltic contractions during ejaculation",
          ["Filtering urea and salts from arterial blood",
           "Synthesizing testosterone from cholesterol precursors",
           "Maintaining an optimal temperature of 34 degrees Celsius"],
          "The vas deferens (sperm duct) conducts sperm from the epididymis through the inguinal canal and over the bladder to the ejaculatory duct.",
          "The vas deferens transports sperm from the epididymis to the urethra.", spec),
        T(f"Identify the muscular sperm-conducting tube designated by pin **{pin}**.",
          "**The vas deferens (sperm duct)**", ["The ureter", "The urethra", "The Fallopian tube"],
          "The vas deferens connects the epididymis to the ejaculatory duct.",
          "The sperm duct is the vas deferens.", spec),
        T(f"Which surgical permanent contraceptive procedure involves cutting, ligating, or cauterizing a section of the duct designated by pin **{pin}**?",
          "**Vasectomy**", ["Tubal ligation", "Amniocentesis", "Circumcision"],
          "A vasectomy interrupts the continuity of the vas deferens, preventing sperm from entering the ejaculate.",
          "A vasectomy involves cutting and sealing the vas deferens.", spec),
    ]
    return finish(seed, 4, S04, pick(seed, v), "diagram_identification", ["vas_deferens_transport", "vasectomy_sterilization"])


# ----------------------------------------------------------------------------
# 05. Seminal Vesicles
# ----------------------------------------------------------------------------
S05 = "05_male_anatomy_seminal_vesicles_alkaline_fructose_nutrient_fluid"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "seminal_vesicle", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the paired glandular accessory structures designated by pin **{pin}** situated on the posterior bladder wall.",
          "**The seminal vesicles**", ["The prostate gland", "The Cowper's glands", "The kidneys"],
          "The seminal vesicles are convoluted sac-like glands posterior to the urinary bladder that open into the vas deferens to form ejaculatory ducts.",
          "The paired sac-like glands behind the bladder are the seminal vesicles.", spec),
        T(f"What is the key component secreted by the accessory gland at pin **{pin}** that supplies metabolic energy for sperm flagellar motility?",
          "**Fructose** (a simple monosaccharide sugar)",
          ["Sucrose", "Cellulose", "Glycogen"],
          "Seminal vesicle fluid is rich in fructose, the primary metabolic nutrient catabolized by sperm mitochondria to generate ATP for swimming.",
          "The seminal vesicles secrete fructose for sperm ATP energy.", spec),
        T(f"What proportion of the total volume of seminal fluid (semen) is contributed by the glandular secretions of pin **{pin}**?",
          "Approximately **$60\\%\\text{--}70\\%$** of total semen volume",
          ["Less than $5\\%$ of total volume", "Exactly $100\\%$ of total volume", "Approximately $10\\%$ of total volume"],
          "Seminal vesicles produce the majority of seminal plasma (about 60–70%), containing alkaline buffers, fructose, prostaglandins, and clotting proteins.",
          "The seminal vesicles contribute 60-70% of total semen volume.", spec),
    ]
    return finish(seed, 5, S05, pick(seed, v), "diagram_identification", ["seminal_vesicle_secretion", "fructose_sperm_energy"])


# ----------------------------------------------------------------------------
# 06. Prostate Gland
# ----------------------------------------------------------------------------
S06 = "06_male_anatomy_prostate_gland_milky_alkaline_fluid_acid_neutralization"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "prostate_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the single walnut-sized glandular organ designated by pin **{pin}** located immediately inferior to the neck of the urinary bladder surrounding the urethra.",
          "**The prostate gland**", ["The seminal vesicle", "The bulbourethral gland", "The epididymis"],
          "The prostate gland encircles the proximal urethra directly below the bladder base.",
          "The gland encircling the urethra below the bladder is the prostate gland.", spec),
        T(f"What is the primary physiological role of the thin, milky alkaline fluid secreted by the gland designated by pin **{pin}**?",
          "**Neutralizing acidity** in both the male urethra (from residual urine) and the female vagina, enhancing sperm survival and motility",
          ["Stimulating the production of red blood cells in bone marrow",
           "Destroying sperm cells that have defective morphology",
           "Coagulating blood inside the penile arteries"],
          "Prostatic fluid contains alkaline bicarbonate, citrate, and enzymes that neutralize vaginal acidity (pH ~4.0), raising the pH to optimal sperm survival levels (pH 6.0–6.5).",
          "Prostatic secretions neutralize vaginal and urethral acidity.", spec),
        T(f"If the organ designated by pin **{pin}** undergoes benign enlargement or cancerous hypertrophy, which common clinical symptom typically develops?",
          "**Difficulty urinating (dysuria or urinary retention)** due to mechanical compression of the prostatic urethra",
          ["Inability of the testes to produce testosterone",
           "Accelerated loss of facial and body hair",
           "Immediate rupture of the scrotum"],
          "Because the urethra passes through the center of the prostate gland, prostatic hypertrophy compresses the urethral lumen, obstructing urinary outflow.",
          "Enlargement of the prostate compresses the urethra, causing urinary difficulty.", spec),
    ]
    return finish(seed, 6, S06, pick(seed, v), "diagram_identification", ["prostate_gland_anatomy", "alkaline_acid_neutralization"])


# ----------------------------------------------------------------------------
# 07. Cowper's (Bulbourethral) Glands
# ----------------------------------------------------------------------------
S07 = "07_male_anatomy_cowpers_bulbourethral_glands_pre_ejaculatory_mucus"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "cowpers_gland", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the small, pea-sized accessory glands designated by pin **{pin}** located along the membranous urethra inferior to the prostate gland.",
          "**Cowper's glands (bulbourethral glands)**",
          ["The seminal vesicles", "The adrenal glands", "The interstitial Leydig glands"],
          "Cowper's glands are pea-sized exocrine glands flanking the urethra at the base of the penis.",
          "The pea-sized glands below the prostate are Cowper's glands.", spec),
        T(f"What is the key physiological function of the clear, alkaline mucus secreted by the gland designated by pin **{pin}** prior to ejaculation?",
          "**Lubricating the urethra** and **neutralizing trace acidic urine droplets** in the urethral canal before sperm pass through",
          ["Providing 90% of the fructose for sperm respiration",
           "Triggering primary oocyte maturation in the female ovary",
           "Stimulating the synthesis of human chorionic gonadotropin"],
          "Pre-ejaculatory fluid from bulbourethral glands neutralizes acidic urine traces in the urethra and lubricates the glans penis for coitus.",
          "Cowper's glands secrete alkaline pre-ejaculatory mucus to lubricate and neutralize the urethra.", spec),
        T(f"Why can pre-ejaculatory fluid secreted by the gland at pin **{pin}** occasionally lead to unplanned pregnancy even if ejaculation occurs outside the vagina (coitus interruptus)?",
          "It may pick up and carry **residual active spermatozoa** remaining in the urethra from previous ejaculations",
          ["It contains embryonic stem cells that self-fertilize",
           "It directly stimulates female parthenogenesis",
           "It converts vaginal epithelial cells into blastocysts"],
          "Although bulbourethral fluid contains no sperm initially, it flushes out residual spermatozoa from the urethral tract, carrying fertile sperm cells.",
          "Pre-ejaculatory fluid can carry residual sperm from earlier ejaculations.", spec),
    ]
    return finish(seed, 7, S07, pick(seed, v), "diagram_identification", ["cowpers_glands_function", "pre_ejaculatory_fluid_neutralization"])


# ----------------------------------------------------------------------------
# 08. Urethra & Penis
# ----------------------------------------------------------------------------
S08 = "08_male_anatomy_urethra_and_penis_erectile_tissue_internal_fertilization"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("male_reproductive", "penis", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the external copulatory organ designated by pin **{pin}** containing erectile tissue (corpora cavernosa and corpus spongiosum) that facilitates internal fertilisation.",
          "**The penis**", ["The scrotum", "The testis", "The prostate gland"],
          "The penis contains erectile tissue columns that engorge with blood during sexual arousal, producing the erection necessary for vaginal intromission.",
          "The male external copulatory organ is the penis.", spec),
        T("What dual physiological function is served by the male **urethra** that differs fundamentally from the female urethra?",
          "It serves as a **common duct for both the excretion of urine and the expulsion of semen (ejaculation)** at different times",
          ["It connects the kidneys directly to the testes",
           "It produces progesterone during puberty",
           "It acts exclusively as an endocrine hormone duct"],
          "In males, the urethra is urogenital, conveying both urine from the bladder and semen from reproductive ducts; in females, the urinary and reproductive tracts are completely separate.",
          "The male urethra conducts both urine and semen (at separate times).", spec),
        T("What physiological mechanism prevents urine from mixing with semen during sexual arousal and ejaculation?",
          "The **internal urethral sphincter muscle** at the bladder base contracts involuntarily, tightly closing the bladder neck",
          ["The kidneys temporarily cease filtering blood for 24 hours",
           "The ureters clamp closed at the renal pelvis",
           "The Cowper's gland physically plugs the urinary bladder"],
          "Sympathetic reflexes contract the internal sphincter, preventing both retrograde ejaculation into the bladder and contamination of semen with urine.",
          "The internal urethral sphincter contracts to prevent urine from mixing with semen.", spec),
    ]
    return finish(seed, 8, S08, pick(seed, v), "diagram_identification", ["penis_erectile_anatomy", "dual_function_male_urethra"])


# ----------------------------------------------------------------------------
# 09. Ovaries: Oogenesis & Endocrine Role
# ----------------------------------------------------------------------------
S09 = "09_female_anatomy_ovaries_oogenesis_and_estrogen_progesterone_secretion"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("female_reproductive", "ovary", seed)
    pin = spec["target_pin"]
    v = [
        T(f"In the female reproductive system, which primary gonadal organ designated by pin **{pin}** is the site of oogenesis and secretes the hormones oestrogen and progesterone?",
          "**The ovary**", ["The uterus", "The Fallopian tube", "The urinary bladder"],
          "The ovaries are paired female gonads responsible for producing female gametes (ova) and the steroid sex hormones estrogen and progesterone.",
          "The ovary produces ova and secretes estrogen and progesterone.", spec),
        T(f"Which endocrine structure forms inside the organ at pin **{pin}** following ovulation, secreting high levels of progesterone during the second half of the menstrual cycle?",
          "**The corpus luteum**", ["The Graafian follicle", "The zona pellucida", "The polar body"],
          "The ruptured Graafian follicle collapses and transforms into the glandular corpus luteum under luteinizing hormone (LH).",
          "The corpus luteum forms in the ovary after ovulation.", spec),
        T(f"Which anterior pituitary hormone stimulates the growth and maturation of primary ovarian follicles within the organ at pin **{pin}** at the start of each menstrual cycle?",
          "**Follicle-stimulating hormone (FSH)**",
          ["Human chorionic gonadotropin (hCG)", "Oxytocin", "Prolactin"],
          "FSH secreted by the anterior pituitary stimulates follicular cells in the ovary to mature into a Graafian follicle.",
          "FSH stimulates follicle development in the ovary.", spec),
    ]
    return finish(seed, 9, S09, pick(seed, v), "diagram_identification", ["ovary_anatomy_functions", "ovarian_hormone_secretion"])


# ----------------------------------------------------------------------------
# 10. Fallopian Tubes (Oviducts)
# ----------------------------------------------------------------------------
S10 = "10_female_anatomy_fallopian_tubes_oviducts_ciliated_epithelium_fertilization_site"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("female_reproductive", "fallopian_tube", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the ciliated muscular duct designated by pin **{pin}** that extends from near the ovary to the uterus and serves as the normal anatomical site of **fertilisation**.",
          "**The Fallopian tube (oviduct / uterine tube)**",
          ["The cervix", "The ureter", "The vagina"],
          "The Fallopian tubes conduct the ovum towards the uterus; fertilisation normally occurs in the ampulla (upper third) of the Fallopian tube.",
          "The Fallopian tube is the normal site of fertilization.", spec),
        T(f"What cellular specialisation lining the inner lumen of the duct at pin **{pin}** creates fluid currents that sweep the ovulated secondary oocyte towards the uterus?",
          "**Ciliated columnar epithelium**",
          ["Keratinised stratified squamous epithelium",
           "Simple squamous endothelial cells",
           "Transitional urinary epithelium"],
          "Beating cilia and rhythmic muscular peristalsis along the Fallopian tube lumen move the non-motile ovum towards the uterine cavity.",
          "Ciliated epithelium propels the egg along the Fallopian tube.", spec),
        T(f"What clinical condition occurs when a fertilised blastocyst implants and begins developing inside the duct designated by pin **{pin}** instead of reaching the uterine endometrium?",
          "**Tubal ectopic pregnancy**",
          ["Endometriosis", "Placenta praevia", "Gestational diabetes"],
          "Implantation within the narrow Fallopian tube lumen constitutes a tubal ectopic pregnancy, which risks rupture and internal haemorrhage.",
          "Implantation in the Fallopian tube is an ectopic pregnancy.", spec),
    ]
    return finish(seed, 10, S10, pick(seed, v), "diagram_identification", ["fallopian_tube_anatomy", "site_of_fertilization"])


# ----------------------------------------------------------------------------
# 11. Fimbriae
# ----------------------------------------------------------------------------
S11 = "11_female_anatomy_fimbriae_oocyte_capture_ciliary_currents"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("female_reproductive", "fimbriae", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the delicate finger-like projections designated by pin **{pin}** situated at the distal infundibulum of the Fallopian tube fringing the ovary.",
          "**The fimbriae**", ["The labia minora", "The myometrial rugae", "The chorionic villi"],
          "The fimbriae are finger-like ciliated mucosal fringes at the ovarian end of the oviduct.",
          "The finger-like projections fringing the ovary are the fimbriae.", spec),
        T(f"What is the physiological role of the structures designated by pin **{pin}** during the process of ovulation on day 14?",
          "They swell with blood and sweep rhythmically over the ovarian surface, **capturing the ovulated secondary oocyte** and directing it into the Fallopian tube lumen",
          ["They secrete thick acidic mucus to block incoming sperm cells",
           "They form the structural foundation of the amniotic sac",
           "They synthesize progesterone to stimulate uterine contraction"],
          "At ovulation, fimbriae beat towards the ostium, creating a fluid current that draws the released oocyte-cumulus complex into the oviduct.",
          "Fimbriae sweep over the ovary to capture the released ovum.", spec),
        T(f"Why are the structures at pin **{pin}** not directly fused to the ovarian wall, creating an anatomical gap between ovary and oviduct?",
          "The female peritoneal cavity is anatomically open; the ovary sheds the oocyte into the peritoneal space where fimbriae capture it",
          ["To allow female gametes to circulate throughout the kidneys",
           "To allow the uterus to rotate during pregnancy",
           "To permit the entry of lymph into the bloodstream"],
          "Unlike male ducts which are continuous, the female tract opens into the peritoneal cavity via the ostium surrounded by fimbriae.",
          "The fimbriae hover over the ovary without direct fusion.", spec),
    ]
    return finish(seed, 11, S11, pick(seed, v), "diagram_identification", ["fimbriae_oocyte_capture", "ovulation_infundibulum_ciliary_currents"])


# ----------------------------------------------------------------------------
# 12. Uterus: Myometrium
# ----------------------------------------------------------------------------
S12 = "12_female_anatomy_uterus_myometrium_muscle_contractions_parturition"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("female_reproductive", "uterus_myometrium", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the thick, middle muscular layer of the uterine wall designated by pin **{pin}**.",
          "**The myometrium**", ["The endometrium", "The perimetrium", "The epimysium"],
          "The myometrium consists of interwoven bundles of smooth muscle fibers forming the bulk of the uterine wall.",
          "The muscular layer of the uterus is the myometrium.", spec),
        T(f"Which posterior pituitary hormone stimulates powerful rhythmic contractions of the muscle layer designated by pin **{pin}** during labour and childbirth (parturition)?",
          "**Oxytocin**", ["Prolactin", "Estrogen", "Luteinizing hormone"],
          "Oxytocin binds to myometrial receptors, stimulating uterine contractions that dilate the cervix and expel the fetus during delivery.",
          "Oxytocin stimulates contractions of the uterine myometrium.", spec),
        T(f"How does the structure designated by pin **{pin}** accommodate fetal growth throughout the 40 weeks of normal human gestation?",
          "Its smooth muscle cells undergo substantial **hypertrophy** (enlargement) and **hyperplasia** (division), expanding the uterine cavity by over 500-fold",
          ["Its cells dissolve completely to make room for amniotic fluid",
           "It hardens into a rigid bony protective cage",
           "It detaches from the pelvic ligaments and floats freely"],
          "Under estrogen stimulation, myometrial smooth muscle fibers undergo massive hypertrophy and hyperplasia to enclose the growing fetus and placenta.",
          "The myometrium undergoes hypertrophy and stretches to accommodate the growing fetus.", spec),
    ]
    return finish(seed, 12, S12, pick(seed, v), "diagram_identification", ["uterine_myometrium_anatomy", "oxytocin_parturition_contractions"])


# ----------------------------------------------------------------------------
# 13. Uterus: Endometrium
# ----------------------------------------------------------------------------
S13 = "13_female_anatomy_endometrium_vascular_lining_blastocyst_implantation"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("female_reproductive", "endometrium", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the highly vascularised, glandular inner mucosal lining of the uterus designated by pin **{pin}**.",
          "**The endometrium**", ["The myometrium", "The perimetrium", "The peritoneum"],
          "The endometrium is the inner mucous membrane lining the uterine cavity, consisting of a basal layer and a cyclic functional layer.",
          "The inner lining of the uterus is the endometrium.", spec),
        T(f"What critical reproductive event occurs within the tissue layer designated by pin **{pin}** approximately 6 to 8 days following fertilisation?",
          "**Implantation** (the blastocyst attaches and embeds into the vascular mucosal lining)",
          ["Ovulation of the mature secondary oocyte",
           "Meiotic crossing over between non-sister chromatids",
           "Capacitation of swimming spermatozoa"],
          "Implantation involves the blastocyst trophoblast invading the secretory endometrium to establish the maternal-fetal exchange interface.",
          "The blastocyst implants into the vascular endometrium.", spec),
        T(f"What physiological event occurs to the functional layer of the tissue at pin **{pin}** when fertilisation does NOT occur and progesterone levels plummet?",
          "**Menstruation** (sloughing off and discharge of the endometrial lining along with blood via the vagina)",
          ["Permanent calcification of the uterine cavity",
           "Conversion of the endometrium into skeletal muscle",
           "Rapid division forming an unfertilised embryo"],
          "Withdrawal of progesterone causes constriction of spiral arterioles, endometrial ischemia, tissue necrosis, and menstrual sloughing.",
          "The endometrium breaks down and sheds during menstruation.", spec),
    ]
    return finish(seed, 13, S13, pick(seed, v), "diagram_identification", ["endometrium_implantation", "menstrual_shedding_functional_layer"])


# ----------------------------------------------------------------------------
# 14. Cervix & Vagina
# ----------------------------------------------------------------------------
S14 = "14_female_anatomy_cervix_and_vagina_birth_canal_copulatory_organ"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    spec = build_reproductive_plate_spec("female_reproductive", "cervix", seed)
    pin = spec["target_pin"]
    v = [
        T(f"Identify the narrow, muscular inferior neck of the uterus designated by pin **{pin}** that projects into the upper vagina.",
          "**The cervix**", ["The fimbriae", "The clitoris", "The labia majora"],
          "The cervix is the lower cylindrical portion of the uterus connecting the uterine cavity with the vaginal canal.",
          "The lower neck of the uterus is the cervix.", spec),
        T(f"What clinical screening procedure samples exfoliated epithelial cells from the structure designated by pin **{pin}** to detect early premalignant changes caused by Human Papillomavirus (HPV)?",
          "**Pap smear (Papanicolaou test)**",
          ["Amniocentesis", "Mammogram", "Karyotype blood test"],
          "A Pap smear samples cervical epithelial cells to screen for cervical dysplasia and human papillomavirus-associated cervical carcinoma.",
          "A Pap smear screens for abnormal cervical cells.", spec),
        T(f"What physiological transformation must the structure designated by pin **{pin}** undergo during the first stage of labour to permit passage of the baby into the birth canal?",
          "**Effacement (thinning) and complete dilation** to approximately **10 cm diameter**",
          ["Permanent closure by a dense fibrous scar",
           "Rapid production of testosterone",
           "Inversion into the abdominal cavity"],
          "Cervical effacement and dilation to 10 cm are required for fetal head descent through the vaginal birth canal during parturition.",
          "The cervix thins and dilates to 10 cm during labour.", spec),
    ]
    return finish(seed, 14, S14, pick(seed, v), "diagram_identification", ["cervix_anatomy_function", "pap_smear_cervical_dilation"])


# ----------------------------------------------------------------------------
# 15. Puberty Onset & Endocrine Control
# ----------------------------------------------------------------------------
S15 = "15_puberty_onset_hypothalamic_gnrh_pituitary_fsh_lh_activation"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which master hypothalamic neurohormone initiates puberty in both males and females by triggering the release of pituitary gonadotropins?",
          "**Gonadotropin-releasing hormone (GnRH)**",
          ["Thyroid-stimulating hormone (TSH)", "Adrenocorticotropic hormone (ACTH)", "Antidiuretic hormone (ADH)"],
          "Pulsatile GnRH secretion from the hypothalamus stimulates anterior pituitary gonadotrophs to secrete FSH and LH.",
          "GnRH from the hypothalamus triggers puberty by stimulating FSH and LH release."),
        T("What are the two **gonadotropic hormones** secreted by the anterior pituitary gland that stimulate the gonads during puberty?",
          "**Follicle-stimulating hormone (FSH)** and **Luteinizing hormone (LH)**",
          ["Estrogen and Progesterone", "Testosterone and Aldosterone", "Insulin and Glucagon"],
          "FSH and LH are pituitary gonadotropins regulating gametogenesis and sex steroid synthesis in both sexes.",
          "FSH and LH are the two pituitary gonadotropins."),
        T("In human biological development, how is **puberty** defined?",
          "The developmental transition phase during which an individual undergoes sexual maturation, develops secondary sexual characteristics, and becomes biologically capable of reproduction",
          ["The period of embryonic cleavage preceding implantation",
           "The permanent cessation of monthly menstrual cycles and ovulation around age 50",
           "The process of surgical sterilization in adulthood"],
          "Puberty marks the physical, hormonal, and gametogenic maturation enabling sexual reproduction.",
          "Puberty is the process of sexual maturation leading to reproductive capacity."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "concept_explanation", ["puberty_onset_gnrh", "pituitary_gonadotropins_fsh_lh"])


# ----------------------------------------------------------------------------
# 16. Male Secondary Sexual Characteristics
# ----------------------------------------------------------------------------
S16 = "16_male_secondary_sexual_characteristics_testosterone_anabolic_effects"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which primary androgen hormone drives the development of male secondary sexual characteristics during puberty?",
          "**Testosterone** (secreted by Leydig cells in the testes)",
          ["Estrogen", "Progesterone", "Human chorionic gonadotropin"],
          "Testosterone promotes laryngeal enlargement, facial hair growth, skeletal muscle hypertrophy, and spermatogenesis.",
          "Testosterone drives male secondary sexual development."),
        T("Which of the following physical changes is a characteristic male **secondary sexual characteristic** induced by testosterone during puberty?",
          "**Deepening of the voice** (due to laryngeal enlargement and vocal cord thickening)",
          ["Development of glandular breast tissue and lactation",
           "Widening of the pelvic girdle for childbirth",
           "Cyclic shedding of the uterine endometrial lining"],
          "Testosterone stimulates laryngeal cartilage growth (Adam's apple) and lengthens vocal cords, lowering vocal pitch.",
          "Laryngeal enlargement and voice deepening are male secondary characteristics."),
        T("What anabolic physiological effect does testosterone exert on the musculoskeletal system during male adolescent development?",
          "Stimulating **protein synthesis**, leading to increased skeletal muscle mass and bone mineral density",
          ["Accelerating calcium loss from long bones",
           "Inhibiting the proliferation of bone marrow stem cells",
           "Converting striated muscle fibers into adipose tissue"],
          "Testosterone is a potent anabolic steroid enhancing amino acid uptake, myofibrillar protein synthesis, and bone elongation.",
          "Testosterone increases skeletal muscle mass and bone density."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "concept_explanation", ["male_secondary_sexual_characteristics", "testosterone_anabolic_effects"])


# ----------------------------------------------------------------------------
# 17. Female Secondary Sexual Characteristics
# ----------------------------------------------------------------------------
S17 = "17_female_secondary_sexual_characteristics_estrogen_adipose_menarche"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which primary steroid hormone secreted by maturing ovarian follicles stimulates the development of female secondary sexual characteristics during puberty?",
          "**Oestrogen**", ["Testosterone", "Prolactin", "Luteinizing hormone"],
          "Oestrogen promotes breast development, fat distribution around hips and thighs, pelvic widening, and menarche.",
          "Oestrogen stimulates female secondary sexual development."),
        T("What term designates the **first occurrence of menstruation** in a female experiencing puberty?",
          "**Menarche**", ["Menopause", "Gestation", "Ovulation"],
          "Menarche is the onset of the first menstrual bleed, signifying the establishment of ovarian cyclic endocrine activity.",
          "The first menstrual period is called menarche."),
        T("Which anatomical adaptation in the female skeleton is specifically induced by oestrogen to facilitate future childbearing?",
          "**Widening and flaring of the pelvic girdle** with an increased subpubic angle and circular pelvic inlet",
          ["Fusion of the cranial sutures into a solid dome",
           "Shortening of the femoral neck",
           "Calcification of the intervertebral discs"],
          "Oestrogen alters pelvic architecture, broadening the pelvic brim and outlet to allow passage of the fetal head during birth.",
          "Oestrogen widens the pelvic girdle for childbirth."),
    ]
    return finish(seed, 17, S17, pick(seed, v), "concept_explanation", ["female_secondary_sexual_characteristics", "menarche_pelvic_widening"])


# ----------------------------------------------------------------------------
# 18. Spermatogenesis: Meiotic Stages
# ----------------------------------------------------------------------------
S18 = "18_spermatogenesis_seminiferous_tubules_meiotic_differentiation_timing"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Trace the correct sequential meiotic pathway of **spermatogenesis** from diploid germ cell to mature gametes:\n1. Secondary spermatocytes ($n$)\n2. Spermatogonia ($2n$)\n3. Spermatids ($n$)\n4. Primary spermatocytes ($2n$)\n5. Mature spermatozoa ($n$)",
          "**2 $\\rightarrow$ 4 $\\rightarrow$ 1 $\\rightarrow$ 3 $\\rightarrow$ 5**",
          ["4 $\\rightarrow$ 2 $\\rightarrow$ 1 $\\rightarrow$ 3 $\\rightarrow$ 5",
           "2 $\\rightarrow$ 1 $\\rightarrow$ 4 $\\rightarrow$ 3 $\\rightarrow$ 5",
           "3 $\\rightarrow$ 4 $\\rightarrow$ 2 $\\rightarrow$ 1 $\\rightarrow$ 5"],
          "Spermatogonia ($2n$) differentiate into primary spermatocytes ($2n$), which undergo Meiosis I into secondary spermatocytes ($n$), Meiosis II into spermatids ($n$), then differentiate into spermatozoa ($n$).",
          "Spermatogonia -> primary spermatocytes -> secondary spermatocytes -> spermatids -> spermatozoa."),
        T("How many functional haploid spermatozoa are produced from each single diploid primary spermatocyte ($2n$) completing meiosis?",
          "**Four functional haploid sperm cells ($n$)**",
          ["One functional sperm cell and three polar bodies",
           "Two functional diploid sperm cells",
           "Eight functional haploid cells"],
          "Male meiosis is symmetric: each primary spermatocyte completes Meiosis I and II to yield 4 equal viable spermatids.",
          "One primary spermatocyte produces 4 functional sperm cells."),
        T("What term designates the structural transformation phase where non-motile circular spermatids differentiate into streamlined flagellated spermatozoa?",
          "**Spermiogenesis**", ["Spermatocytogenesis", "Parturition", "Blastogenesis"],
          "Spermiogenesis involves shedding excess cytoplasm, condensing the nucleus, forming the acrosome, and growing the flagellum.",
          "Spermiogenesis is the maturation of spermatids into flagellated spermatozoa."),
    ]
    return finish(seed, 18, S18, pick(seed, v), "concept_explanation", ["spermatogenesis_stages", "spermiogenesis_meiotic_yield"])


# ----------------------------------------------------------------------------
# 19. Sperm Cell Structure: Acrosome
# ----------------------------------------------------------------------------
S19 = "19_sperm_cell_structure_acrosome_hydrolytic_enzymes_penetration"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = sperm_cell_svg(r)
    v = [
        T("In a human spermatozoon, what is the specialized organelle capping the anterior nucleus that contains hydrolytic enzymes?",
          "**The acrosome**", ["The centrosome", "The mitochondrion", "The basal body"],
          "The acrosome is a modified lysosomal cap derived from the Golgi apparatus, enclosing enzymes like hyaluronidase and acrosin.",
          "The enzymatic cap over the sperm nucleus is the acrosome.", spec),
        T("What is the essential function of the **acrosome reaction** during fertilisation in the Fallopian tube?",
          "Releasing **hydrolytic enzymes** (e.g. hyaluronidase) to digest a pathway through the cellular corona radiata and glycoprotein zona pellucida of the ovum",
          ["Generating ATP energy to propel the sperm flagellum",
           "Neutralizing acidic vaginal secretions",
           "Injecting paternal mitochondrial DNA into the ovum"],
          "Enzymes released from the acrosome digest the protective extracellular coats surrounding the secondary oocyte, permitting membrane fusion.",
          "Acrosomal enzymes digest the outer layers of the ovum for penetration.", spec),
        T("Which cellular organelle within developing spermatids gives rise to the enzyme-rich **acrosome**?",
          "**The Golgi body (Golgi apparatus)**",
          ["The rough endoplasmic reticulum", "The nucleolus", "The peroxisome"],
          "The Golgi apparatus packages hydrolytic proteases into an acrosomal vesicle that flattens over the anterior sperm nucleus.",
          "The acrosome develops from the Golgi apparatus.", spec),
    ]
    return finish(seed, 19, S19, pick(seed, v), "diagram_identification", ["sperm_acrosome_function", "acrosome_reaction_zona_pellucida"])


# ----------------------------------------------------------------------------
# 20. Sperm Cell: Middle Piece & Flagellum
# ----------------------------------------------------------------------------
S20 = "20_sperm_cell_midpiece_mitochondria_atp_and_axial_flagellum_motility"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = sperm_cell_svg(r)
    v = [
        T("In the human spermatozoon, which cellular organelles are densely clustered in a spiral sheath within the **middle piece**?",
          "**Mitochondria**", ["Ribosomes", "Chloroplasts", "Lysosomes"],
          "The middle piece contains a spiral array of mitochondria catabolizing fructose to generate ATP for flagellar beating.",
          "Mitochondria are packed in the middle piece of the sperm.", spec),
        T("What is the biological function of the high concentration of mitochondria in the sperm middle piece?",
          "Performing aerobic cellular respiration to generate **ATP energy** required for flagellar propulsion through the female reproductive tract",
          ["Storing genetic information for transmission to the zygote",
           "Digesting the jelly coat surrounding the ovum",
           "Synthesizing testosterone during swimming"],
          "Mitochondrial ATP fuels the dynein motor protein slide mechanism within the axial flagellar axoneme.",
          "Mitochondria supply ATP energy for sperm motility.", spec),
        T("What structural feature forms the core of the sperm **tail (flagellum)**, enabling sinusoidal wave-like propulsion?",
          "An **axoneme** composed of a '$9+2$' microtubule arrangement powered by dynein motor protein arms",
          ["A solid rod of calcified hydroxyapatite",
           "A double helix of naked DNA strands",
           "A tube of striated skeletal muscle sarcomeres"],
          "The flagellum contains the classic eukaryotic $9+2$ microtubular axoneme that slides to generate swimming motility.",
          "The sperm tail contains a 9+2 microtubule axoneme.", spec),
    ]
    return finish(seed, 20, S20, pick(seed, v), "diagram_identification", ["sperm_midpiece_mitochondria", "flagellar_motility_atp"])


# ----------------------------------------------------------------------------
# 21. Oogenesis Timeline: Prenatal Arrest
# ----------------------------------------------------------------------------
S21 = "21_oogenesis_timeline_prenatal_meiotic_arrest_prophase_i_and_primordial_follicles"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the chronological onset of **oogenesis** differ fundamentally from spermatogenesis?",
          "Oogenesis commences **before birth during fetal development**, whereas spermatogenesis commences only at **puberty**",
          ["Oogenesis commences after menopause",
           "Oogenesis takes only 20 minutes from start to finish",
           "Oogenesis occurs exclusively inside the placenta"],
          "Female germ cells (oogonia) undergo mitosis in the fetal ovary and enter Meiosis I before birth, remaining arrested until puberty.",
          "Oogenesis begins before birth; spermatogenesis begins at puberty."),
        T("At which specific meiotic stage are primary oocytes arrested inside primordial follicles from before birth until puberty?",
          "**Prophase I**", ["Metaphase II", "Anaphase I", "Telophase II"],
          "Fetal primary oocytes arrest in the dictyate stage of Prophase I, where they remain dormant for 12 to 50 years until monthly recruitment.",
          "Primary oocytes are arrested in Prophase I until puberty."),
        T("Approximately how many primary oocytes are present at birth in a female infant, and how many will ultimately be ovulated over her reproductive lifespan?",
          "Approximately **1 to 2 million present at birth**, but only about **400 to 500 will be ovulated** between menarche and menopause",
          ["Exactly 100 present at birth, and all 100 are ovulated",
           "Over 50 billion present at birth, with 10 000 ovulated annually",
           "Zero present at birth; all are formed de novo every month"],
          "Atresia degenerates the vast majority of follicles; only ~400 follicles reach full pre-ovulatory Graafian maturity across 35 reproductive years.",
          "Millions are present at birth, but only ~400 are ovulated over a lifetime."),
    ]
    return finish(seed, 21, S21, pick(seed, v), "concept_explanation", ["oogenesis_prenatal_timeline", "meiotic_arrest_prophase_i"])


# ----------------------------------------------------------------------------
# 22. Oogenesis: Asymmetric Cytokinesis
# ----------------------------------------------------------------------------
S22 = "22_oogenesis_monthly_cycle_secondary_oocyte_and_first_polar_body_asymmetry"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the outcome of the **unequal (asymmetric) cytokinesis** that occurs when a primary oocyte completes Meiosis I?",
          "One large nutrient-rich **secondary oocyte ($n$)** and one tiny non-functional **first polar body ($n$)**",
          ["Four identical viable haploid ova",
           "Two equal-sized diploid daughter cells",
           "Two secondary oocytes and no polar bodies"],
          "Asymmetric cytokinesis concentrates virtually all the cytoplasm, organelles, and maternal mRNA into the secondary oocyte to nourish the future embryo.",
          "Meiosis I yields one large secondary oocyte and one tiny polar body."),
        T("What is the biological significance of concentrating almost all cytoplasm into a single secondary oocyte during oogenesis?",
          "It provides the zygote with adequate **nutrients, mitochondria, and cellular machinery** to survive cleavage and early development before implantation",
          ["It allows the ovum to swim faster than the sperm",
           "It prevents the ovum from undergoing mutations",
           "It enables the egg to survive inside dry desert air"],
          "The massive cytoplasm of the ovum sustains metabolic cleavage divisions until placental exchange is established.",
          "Cytoplasmic concentration provides nutrients for early embryonic cleavage."),
        T("What is the ultimate biological fate of the tiny **polar bodies** produced during oogenesis?",
          "They contain minimal cytoplasm and **degenerate / disintegrate**, playing no role in fertilisation",
          ["They develop into the umbilical cord",
           "They fertilise second sperm to form identical twins",
           "They transform into the placenta"],
          "Polar bodies are evolutionary mechanisms to discard surplus chromosome sets while conserving embryonic cytoplasmic mass.",
          "Polar bodies degenerate and play no reproductive role."),
    ]
    return finish(seed, 22, S22, pick(seed, v), "concept_explanation", ["oogenesis_asymmetric_cytokinesis", "polar_body_degeneration"])


# ----------------------------------------------------------------------------
# 23. Oogenesis: Second Meiotic Arrest
# ----------------------------------------------------------------------------
S23 = "23_oogenesis_second_meiotic_arrest_at_metaphase_ii_until_sperm_entry"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("At which stage of meiosis is the human egg halted when it is released from the ovary during **ovulation**?",
          "**Metaphase II (as a secondary oocyte)**",
          ["Prophase I", "Telophase II", "Interphase S-phase"],
          "The ovulated egg is not a mature ovum; it is a secondary oocyte arrested at Metaphase II by cytostatic factor.",
          "The ovulated egg is arrested at Metaphase II as a secondary oocyte."),
        T("What physiological event triggers the completion of **Meiosis II** in the secondary oocyte?",
          "**Penetration of the oocyte by a fertilising sperm cell**",
          ["Release of oxytocin during labour",
           "Implantation of the blastocyst in the endometrium",
           "Drop in progesterone at menstruation"],
          "Sperm entry elevates intracellular calcium, inactivating cytostatic factors and allowing completion of Anaphase II and Telophase II.",
          "Meiosis II only finishes when a sperm penetrates the oocyte."),
        T("If a secondary oocyte ovulated into the Fallopian tube is NOT fertilised by a sperm cell within 24 hours, what happens?",
          "It **never completes Meiosis II**, degenerates, and is cleared by phagocytes in the reproductive tract",
          ["It divides mitotically into an unfertilised twin",
           "It returns to the ovary and re-enters a follicle",
           "It undergoes parthenogenesis"],
          "Without sperm entry, the secondary oocyte remains arrested at Metaphase II and undergoes apoptotic autolysis within 12–24 hours.",
          "Unfertilised secondary oocytes degenerate without finishing Meiosis II."),
    ]
    return finish(seed, 23, S23, pick(seed, v), "concept_explanation", ["metaphase_ii_arrest", "sperm_triggered_meiotic_completion"])


# ----------------------------------------------------------------------------
# 24. Comparative Matrix: Spermatogenesis vs Oogenesis
# ----------------------------------------------------------------------------
S24 = "24_comparative_matrix_spermatogenesis_vs_oogenesis_gamete_yield_and_lifespan"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Compare the **numerical yield** of viable gametes produced from one primary germ cell completing meiosis in human males versus females:",
          "Spermatogenesis produces **4 viable sperm cells**; Oogenesis produces **1 viable ovum** (and 3 degenerating polar bodies)",
          ["Spermatogenesis produces 1 sperm cell; Oogenesis produces 4 ova",
           "Both processes produce 2 viable gametes",
           "Spermatogenesis produces 8 sperm; Oogenesis produces 2 ova"],
          "Spermatogenesis is symmetric yielding 4 spermatozoa; oogenesis is highly asymmetric yielding 1 ovum and 3 non-functional polar bodies.",
          "Spermatogenesis yields 4 viable sperm; oogenesis yields 1 viable ovum."),
        T("How do the functional lifespans of human spermatozoa and unfertilised secondary oocytes compare after release into the female tract?",
          "Sperm cells remain viable for approximately **48 to 72 hours**; unfertilised oocytes remain viable for only **12 to 24 hours**",
          ["Sperm survive 10 minutes; oocytes survive 9 months",
           "Both survive for exactly 7 days",
           "Sperm survive 1 hour; oocytes survive 3 weeks"],
          "Sperm retain fertilising capacity for 2–3 days in supportive cervical and tubal fluid; the ovulated oocyte degenerates within 12–24 hours if unfertilised.",
          "Sperm survive 48-72 hours; secondary oocytes survive 12-24 hours."),
        T("Compare the continuity and timing of gamete production between human males and females across their lifespans:",
          "Males produce sperm **continuously from puberty until old age**; females produce ova in a **monthly cycle from menarche to menopause**",
          ["Males produce sperm only during spring; females produce eggs continuously",
           "Both males and females cease gamete production at age 30",
           "Males cease production at puberty; females begin at menopause"],
          "Spermatogonial stem cells continuously self-renew throughout life; women possess a finite non-renewable follicle reserve exhausted at menopause.",
          "Male spermatogenesis is continuous; female oogenesis is cyclic and ceases at menopause."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "concept_explanation", ["spermatogenesis_vs_oogenesis_matrix", "gamete_viability_lifespan"])


# ----------------------------------------------------------------------------
# 25. Menstrual Cycle Overview
# ----------------------------------------------------------------------------
S25 = "25_menstrual_cycle_overview_ovarian_cycle_versus_uterine_endometrial_cycle"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = menstrual_cycle_graph_svg(r)
    v = [
        T("The human menstrual cycle (~28 days) integrates which two synchronized physiological sub-cycles?",
          "The **Ovarian cycle** (follicle development and ovulation) and the **Uterine (Endometrial) cycle** (endometrial breakdown, repair, and secretion)",
          ["The Renal cycle and the Hepatic cycle",
           "The Cardiac cycle and the Pulmonary cycle",
           "The Lymphatic cycle and the Skeletal cycle"],
          "The menstrual cycle coordinates ovarian follicle dynamics with endometrial preparation for blastocyst implantation.",
          "The menstrual cycle consists of the ovarian cycle and uterine endometrial cycle.", spec),
        T("Which four hormones interact in complex positive and negative feedback loops to regulate the 28-day menstrual cycle?",
          "**FSH, LH, Oestrogen, and Progesterone**",
          ["Insulin, Glucagon, Adrenaline, and Cortisol",
           "Testosterone, Aldosterone, Calcitonin, and Oxytocin",
           "Thyroxine, TSH, Growth Hormone, and Melatonin"],
          "Pituitary gonadotropins (FSH and LH) control the ovaries; ovarian steroids (oestrogen and progesterone) control the uterus and feedback to the pituitary.",
          "FSH, LH, oestrogen, and progesterone regulate the menstrual cycle.", spec),
        T("What is the average duration of the standard human menstrual cycle, and on which day does ovulation typically occur in a regular cycle?",
          "Average duration is **28 days**, with ovulation occurring on approximately **Day 14**",
          ["Average duration is 14 days, with ovulation on Day 1",
           "Average duration is 40 days, with ovulation on Day 35",
           "Average duration is 7 days, with ovulation on Day 7"],
          "In a typical 28-day cycle, ovulation occurs 14 days prior to the next menses (Day 14).",
          "A regular menstrual cycle is ~28 days with ovulation around Day 14.", spec),
    ]
    return finish(seed, 25, S25, pick(seed, v), "diagram_interpretation", ["menstrual_cycle_overview", "ovarian_and_uterine_cycles"])


BUILDERS_01_25: Dict[str, Any] = {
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
