"""Grade 12 Life Sciences: Human Responses to the Environment Archetypes 26 to 50.

Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Human responses to the environment.md

Covers:
- Visual physiology: accommodation, pupillary reflex & optical defects (26–34)
- Campbell Curated Plate 'human_ear' anatomy & functions (35–42)
- Auditory transduction pathway, balance mechanisms & ear pathologies (43–50)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_human_responses_environment_common import (
    build_curated_ear_plate_spec,
    build_ear_balance_vestibular_svg,
    build_eye_accommodation_ray_diagram_svg,
    build_pupillary_light_reflex_svg,
)


def archetype_26_accommodation_distant_vision_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    distance_str = rng.choice(["a bird in the sky 20 metres away", "a tree 15 metres across the road", "the board 8 metres away"])

    question_text = (
        f"A learner looks up to observe {distance_str} (distant vision > 6 m).\n\n"
        f"Which sequence accurately details the physiological changes that occur in the ciliary muscles, suspensory ligaments, "
        f"crystalline lens, and refractive power to focus parallel light rays sharply onto the yellow spot (fovea centralis)?"
    )
    correct = (
        "Ciliary muscles relax → Suspensory ligaments become taut (tighten) → Elastic lens is pulled flat (less convex) → "
        "Refractive power decreases (focal length increases) → Parallel light rays focus sharply onto the retina."
    )
    distractors = [
        "Ciliary muscles contract → Suspensory ligaments slacken → Lens becomes more convex and rounded → Refractive power increases → Light rays focus onto the cornea.",
        "Ciliary muscles contract → Suspensory ligaments tighten → Lens slides backward into the vitreous humour → Eyeball elongates.",
        "Radial iris muscles contract → Suspensory ligaments dissolve → Lens turns completely flat like a pane of glass."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_accommodation_distant_vision_mechanics",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies ciliary muscles relax and suspensory ligaments become taut", "marks": 1},
            {"criterion": "Identifies lens becomes less convex / flattened, decreasing refractive power to focus parallel rays onto retina", "marks": 1}
        ],
        "hints": [
            "For distant objects (>6m), parallel light rays require less bending (refraction).",
            "When the ciliary muscle ring relaxes, it expands outward, pulling the suspensory ligaments tight.",
            "Taut ligaments pull the lens into a less convex, flatter shape."
        ],
        "misconception_tags": ["distant_vision_ciliary_contraction_error", "lens_convexity_inversion"]
    }


def archetype_27_accommodation_near_vision_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    near_str = rng.choice(["a textbook held 30 cm away", "a smartphone screen 25 cm from the face", "a needle being threaded 20 cm away"])

    question_text = (
        f"A student focuses on {near_str} (near vision < 6 m).\n\n"
        f"Explain the antagonistic mechanical coordination between the ciliary body and suspensory ligaments that allows "
        f"the eye to bend divergent light rays onto the retina."
    )
    correct = (
        "Ciliary muscles contract (ring narrows inward) → Suspensory ligaments slacken (relax) → Tension on lens capsule is released → "
        "Elastic lens recoils into a more convex (rounder) shape → Refractive power increases → Divergent light rays focus sharply onto the retina."
    )
    distractors = [
        "Ciliary muscles relax → Suspensory ligaments tighten → Lens is pulled into a thinner flat disc → Refraction decreases.",
        "Ciliary muscles contract → Suspensory ligaments pull outward with massive force → Lens is stretched into an oval.",
        "Pupil constricts and pushes the cornea inward against the lens until light rays become parallel."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_accommodation_near_vision_mechanics",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies ciliary muscles contract and suspensory ligaments slacken", "marks": 1},
            {"criterion": "Explains elastic recoil makes lens more convex/rounded, increasing refractive power for divergent rays", "marks": 1}
        ],
        "hints": [
            "Near objects emit divergent light rays that require stronger bending (higher refractive power).",
            "When the ciliary muscles contract, tension on the suspensory ligaments is released.",
            "Slack ligaments allow the elastic lens to bulge into a more convex, rounded shape."
        ],
        "misconception_tags": ["near_vision_ligament_tightening_error", "ciliary_muscle_relaxation_myth"]
    }


def archetype_28_accommodation_loss_presbyopia_aging(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"As humans age past 45 years, many develop PRESBYOPIA, finding it increasingly difficult to read fine print "
        f"without holding reading material at arm's length.\n\n"
        f"What is the underlying biophysical cause of presbyopia, and why does reading glasses with convex lenses correct it?"
    )
    correct = (
        "The crystalline lens loses protein elasticity and becomes rigid, preventing it from bulging into a sufficiently convex "
        "shape when suspensory ligaments slacken; converging (convex) lenses provide the additional refraction required to focus divergent rays on the retina."
    )
    distractors = [
        "The ciliary muscles atrophy completely and fall into the vitreous humour; concave lenses shrink the eyeball.",
        "The retina dissolves into cerebrospinal fluid; cylindrical lenses reflect light away from the optic nerve.",
        "The cornea turns into opaque bone; surgical removal of the pupil restores distant vision."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_accommodation_loss_presbyopia_aging",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies progressive loss of lens elasticity/flexibility with age", "marks": 1},
            {"criterion": "Explains inability to achieve sufficient convexity for near vision, corrected with convex (converging) reading lenses", "marks": 1}
        ],
        "hints": [
            "Even if the ciliary muscle contracts and the ligaments slacken, what if the lens itself is too stiff to bulge?",
            "A stiff lens cannot become rounded enough for near vision.",
            "Loss of lens elasticity causes presbyopia, corrected by convex reading lenses."
        ],
        "misconception_tags": ["ciliary_paralysis_presbyopia_myth", "concave_reading_glasses_error"]
    }


def archetype_29_pupillary_reflex_bright_light_miosis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"When a person walks out of a dark cinema into blazing midday sunshine, their eyes immediately execute the PUPILLARY LIGHT REFLEX.\n\n"
        f"Which coordinated neuromuscular mechanism constricts the pupil, and what is its protective physiological purpose?"
    )
    correct = (
        "Circular iris muscles contract while radial iris muscles relax → Pupil aperture constricts (narrows) → "
        "Limits the intensity of photons entering the posterior chamber to prevent phototoxic bleaching and damage to retinal photoreceptors."
    )
    distractors = [
        "Radial iris muscles contract while circular iris muscles relax → Pupil aperture dilates widely to absorb maximum ultraviolet energy.",
        "Ciliary muscles contract and pull the iris backward until the cornea touches the lens.",
        "Suspensory ligaments snap shut across the pupil opening like window blinds."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_pupillary_reflex_bright_light_miosis",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pupillary_light_reflex_svg(seed),
        "marking_schema": [
            {"criterion": "States circular iris muscles contract and radial iris muscles relax", "marks": 1},
            {"criterion": "Explains pupil constricts to limit light entry, protecting delicate retinal rods/cones from damage", "marks": 1}
        ],
        "hints": [
            "In bright light, you need LESS light to enter the eye.",
            "Which iris muscles act as a drawstring bag to close the opening? Circular muscles.",
            "Circular contract, radial relax -> pupil constricts to protect photoreceptors."
        ],
        "misconception_tags": ["radial_muscle_contraction_in_bright_light", "pupil_voluntary_control_myth"]
    }


def archetype_30_pupillary_reflex_dim_light_mydriasis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"A person steps from a well-lit living room into an unlit garden at night.\n\n"
        f"Describe the antagonistic action of the iris muscles during this adaptation to dim light, and explain how it optimizes vision."
    )
    correct = (
        "Radial iris muscles contract while circular iris muscles relax → Pupil aperture dilates (widens) → "
        "Maximizes the quantity of available photons entering the eye to stimulate sensitive rods in the peripheral retina."
    )
    distractors = [
        "Circular iris muscles contract while radial iris muscles relax → Pupil constricts into a pinpoint to concentrate light onto cones.",
        "Cornea expands outward like a telescope to gather ambient heat radiation from the night sky.",
        "Eyelids close halfway to force the lens to emit its own fluorescent light."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_pupillary_reflex_dim_light_mydriasis",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_pupillary_light_reflex_svg(seed),
        "marking_schema": [
            {"criterion": "States radial iris muscles contract and circular iris muscles relax", "marks": 1},
            {"criterion": "Explains pupil dilates to admit maximum light to stimulate retinal rods in low illumination", "marks": 1}
        ],
        "hints": [
            "In dim light, the eye is starved of photons.",
            "To let maximum light in, radial spokes pull the pupil wide open (dilation).",
            "Radial contract, circular relax -> pupil dilates to stimulate rods."
        ],
        "misconception_tags": ["circular_contraction_in_dim_light", "dim_light_cone_stimulation_fallacy"]
    }


def archetype_31_myopia_short_sightedness_etiology_and_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"A teenager with MYOPIA (near-sightedness) can read a book clearly without glasses, but cannot read the classroom "
        f"chalkboard 6 metres away clearly because distant images appear blurred.\n\n"
        f"What anatomical defect causes myopia, where is the distant image focused, and how is it corrected optically?"
    )
    correct = (
        "Cause: Eyeball is too long (anterior-posteriorly) or cornea/lens is too convex (refracts too strongly) | "
        "Focal point: Distant image is focused IN FRONT OF the retina | Correction: Spectacles with CONCAVE (diverging) lenses."
    )
    distractors = [
        "Cause: Eyeball is too short or lens is too flat | Focal point: Focused behind the retina | Correction: Convex (converging) lenses.",
        "Cause: Cornea is completely clouded over | Focal point: Light cannot enter the pupil | Correction: Antibiotic eye drops.",
        "Cause: Optic nerve is severed | Focal point: Focused on the iris | Correction: Wearing sunglasses in dim rooms."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_myopia_short_sightedness_etiology_and_correction",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies anatomical cause (eyeball too long or lens too convex)", "marks": 1},
            {"criterion": "Identifies image focused in front of retina, corrected by concave (diverging) lenses", "marks": 1}
        ],
        "hints": [
            "Myopia = Short-sighted (can see near, cannot see far).",
            "Because the eyeball is too long or bends light too much, the rays cross BEFORE reaching the retina.",
            "Concave (diverging) lenses spread light rays slightly before entering the eye to push the focus back onto the retina."
        ],
        "misconception_tags": ["myopia_hypermetropia_confusion", "convex_lens_for_myopia_error"]
    }


def archetype_32_hypermetropia_long_sightedness_etiology_and_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"An individual diagnosed with HYPERMETROPIA (far-sightedness) can clearly see distant landscapes, but struggles to read "
        f"text close to their face.\n\n"
        f"What is the structural cause of hypermetropia, where is the near image focused, and how do corrective lenses rectify this condition?"
    )
    correct = (
        "Cause: Eyeball is too short from front to back or lens is too flat (insufficient refractive power) | "
        "Focal point: Light rays converge to a focus BEHIND the retina | Correction: Spectacles with CONVEX (converging) lenses."
    )
    distractors = [
        "Cause: Eyeball is too long and cone cells are missing | Focal point: Focused in front of the retina | Correction: Concave lenses.",
        "Cause: Sclera has torn open | Focal point: Focused in the vitreous humour | Correction: Surgical replacement of the eyelids.",
        "Cause: Pupil is stuck permanently open | Focal point: Focused on the fovea | Correction: Dark polarized sunglasses."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_hypermetropia_long_sightedness_etiology_and_correction",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies cause (eyeball too short or lens too flat / unable to become sufficiently convex)", "marks": 1},
            {"criterion": "Identifies image focused behind retina, corrected by convex (converging) lenses", "marks": 1}
        ],
        "hints": [
            "Hypermetropia = Far-sighted (can see far, cannot see near).",
            "The eyeball is too short or doesn't bend light enough, so the focal point falls behind the retina.",
            "Convex (converging) lenses bend light rays inward before they enter the eye, bringing the focus forward onto the retina."
        ],
        "misconception_tags": ["hypermetropia_concave_lens_myth", "image_in_front_of_retina_error"]
    }


def archetype_33_astigmatism_corneal_curvature_irregularity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"An optometrist diagnoses a patient with ASTIGMATISM after the patient reports that images at all distances appear distorted, "
        f"with vertical lines in focus while horizontal lines appear blurred.\n\n"
        f"What anatomical defect causes astigmatism, and how is it corrected?"
    )
    correct = (
        "Cause: Uneven or irregular curvature of the cornea (or crystalline lens), resembling a rugby ball rather than a spherical soccer ball | "
        "Correction: Prescribed CYLINDRICAL lenses (or refractive laser surgery) that compensate for the asymmetrical meridian curvature."
    )
    distractors = [
        "Cause: Complete absence of the optic nerve since birth | Correction: Insertion of titanium cochlear implants into the iris.",
        "Cause: Accumulation of pus behind the eardrum | Correction: Surgical insertion of plastic grommets into the pupil.",
        "Cause: Excessive tear production by the lacrimal gland | Correction: Spherical concave lenses."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_astigmatism_corneal_curvature_irregularity",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies irregular/uneven curvature of the cornea or lens", "marks": 1},
            {"criterion": "Identifies correction with cylindrical lenses or laser surgery", "marks": 1}
        ],
        "hints": [
            "Think of an eyeball curved like the side of a rugby ball instead of a round ball.",
            "Light rays in different planes (horizontal vs vertical) are bent differently.",
            "Astigmatism is caused by irregular corneal curvature, corrected with cylindrical lenses."
        ],
        "misconception_tags": ["astigmatism_spherical_lens_error", "retinal_astigmatism_fallacy"]
    }


def archetype_34_cataracts_lens_protein_opacification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"An elderly patient gradually develops misty, blurred vision, desaturated colours, and severe glare from oncoming "
        f"car headlights. An ophthalmologist observes that the normally crystal-clear biconvex lens has become milky white and cloudy.\n\n"
        f"What is this visual defect called, what causes the cloudiness, and how is it definitively treated in modern medicine?"
    )
    correct = (
        "Condition: CATARACTS | Cause: Progressive denaturation and clumping of crystalline lens structural proteins (crystallins) "
        "due to aging or UV exposure | Treatment: Surgical extraction of the cloudy natural lens and implantation of an artificial plastic Intraocular Lens (IOL)."
    )
    distractors = [
        "Condition: GLAUCOMA | Cause: Sclera detaching from the cornea | Treatment: Wearing strong concave reading glasses.",
        "Condition: PRESBYOPIA | Cause: Bacterial infection of the iris | Treatment: Oral antibiotics and daily eye drops.",
        "Condition: ASTIGMATISM | Cause: Optic nerve myelin degeneration | Treatment: Wearing dark sunglasses at night."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_cataracts_lens_protein_opacification",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_eye_accommodation_ray_diagram_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Cataracts and protein denaturation/opacification of the lens", "marks": 1},
            {"criterion": "Identifies surgical removal of natural cloudy lens and replacement with artificial Intraocular Lens (IOL)", "marks": 1}
        ],
        "hints": [
            "What condition causes the crystalline lens to turn opaque or milky?",
            "Glasses cannot make an opaque cloudy lens clear again.",
            "Cataracts are treated by surgically replacing the cloudy lens with an artificial intraocular lens (IOL)."
        ],
        "misconception_tags": ["cataract_spectacle_cure_myth", "cataract_glaucoma_confusion"]
    }


# ---------------------------------------------------------------------------
# Campbell Curated Plate Subskills 35–42 ('human_ear')
# ---------------------------------------------------------------------------

def archetype_35_curated_plate_ear_pinna(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "pinna")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the outer cartilaginous flap indicated by pin {target_pin} in the coronal cross-section of the human ear, "
        f"and state its primary acoustic function."
    )
    correct = (
        f"Pin {target_pin} is the Pinna (Auricle): a flexible cartilaginous structure covered in skin that collects airborne "
        f"sound waves from the surrounding environment and funnels them directly into the external auditory canal."
    )
    distractors = [
        f"Pin {target_pin} is the Tympanic Membrane: a taut skin that vibrates ossicles.",
        f"Pin {target_pin} is the Semicircular Canal: a fluid loop that controls posture.",
        f"Pin {target_pin} is the Cochlea: a coiled snail-shell bone that transmits auditory air pressure."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_curated_plate_ear_pinna",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Pinna (Auricle)", "marks": 1},
            {"criterion": "Explains collecting and directing airborne sound waves into the auditory canal", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the visible external ear on the outside of the skull.",
            "It acts like a funnel for sound waves.",
            f"Pin {target_pin} is the pinna."
        ],
        "misconception_tags": ["pinna_ossicle_confusion", "pinna_nerve_transduction_myth"]
    }


def archetype_36_curated_plate_ear_auditory_canal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "auditory_canal")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the conduit indicated by pin {target_pin} leading into the skull, and state two protective adaptations "
        f"found within its epithelial lining."
    )
    correct = (
        f"Pin {target_pin} is the External Auditory Canal (Meatus): it channels sound waves toward the eardrum, lined with "
        f"fine hairs that filter out airborne particles and ceruminous glands that secrete earwax (cerumen) to trap dust and kill bacteria."
    )
    distractors = [
        f"Pin {target_pin} is the Eustachian Tube: it equalizes air pressure with the stomach and secretes saliva.",
        f"Pin {target_pin} is the Cochlear Duct: it pumps perilymph fluid into the pinna.",
        f"Pin {target_pin} is the Auditory Nerve: it connects the teeth directly to the cerebellum."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_curated_plate_ear_auditory_canal",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Auditory Canal (External Meatus)", "marks": 1},
            {"criterion": "Identifies protective adaptations: hairs trap dust; cerumen (earwax) traps dirt, lubricates, and has antibacterial properties", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the tube connecting the outer ear flap to the eardrum.",
            "What glands line this canal and what sticky protective substance do they make?",
            f"Pin {target_pin} is the auditory canal with ceruminous glands producing earwax."
        ],
        "misconception_tags": ["auditory_canal_eustachian_tube_swap", "earwax_waste_myth"]
    }


def archetype_37_curated_plate_ear_tympanic_membrane(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "tympanic_membrane")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the partition indicated by pin {target_pin} separating the outer ear from the middle ear cavity, "
        f"and explain its mechanical role in acoustic transmission."
    )
    correct = (
        f"Pin {target_pin} is the Tympanic Membrane (Eardrum): a taut, delicate membrane that vibrates in exact resonance "
        f"with incoming sound waves, converting airborne pressure fluctuations into mechanical vibrations of the malleus."
    )
    distractors = [
        f"Pin {target_pin} is the Oval Window: it pushes cochlear fluid directly through the middle ear ossicles.",
        f"Pin {target_pin} is the Round Window: it secretes mucus to fill the pinna.",
        f"Pin {target_pin} is the Cupula: it detects rotational movement of the head."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_curated_plate_ear_tympanic_membrane",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Tympanic Membrane (Eardrum)", "marks": 1},
            {"criterion": "Explains conversion of air sound pressure waves into mechanical vibrations transferred to the malleus", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the boundary between the auditory canal and the middle ear bones.",
            "It acts like the skin on a drum.",
            f"Pin {target_pin} is the tympanic membrane (eardrum)."
        ],
        "misconception_tags": ["tympanic_membrane_oval_window_confusion", "eardrum_static_barrier_myth"]
    }


def archetype_38_curated_plate_ear_ossicles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "auditory_ossicles")
    target_pin = spec["target_pin"]

    question_text = (
        f"Observe the anatomical region marked by pin {target_pin} within the tympanic cavity.\n\n"
        f"Identify the chronological mechanical bridge connecting the lateral boundary to the medial vestibular opening, "
        f"and state its biomechanical role in overcoming acoustic impedance:"
    )
    correct = (
        f"Pin {target_pin} indicates the Auditory Ossicles: Malleus, Incus, and Stapes form an articulated lever system "
        f"that concentrates acoustic energy from a large surface area onto the much smaller stapedial footplate, generating ~20-fold pressure gain."
    )
    distractors = [
        f"Pin {target_pin} indicates the Auditory Ossicles: Stapes, Incus, and Malleus; they function as dampers to attenuate acoustic signals by 90%.",
        f"Pin {target_pin} indicates the Semicircular Canals: Ampulla, Crista, and Cupula; they regulate hydraulic drainage into the pharynx.",
        f"Pin {target_pin} indicates the Cochlear Chambers: Scala vestibuli, Scala media, and Scala tympani; they absorb excess photons."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_curated_plate_ear_ossicles",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": "Names the 3 ossicles in correct sequence: Malleus (hammer), Incus (anvil), Stapes (stirrup)", "marks": 1},
            {"criterion": "Explains mechanical lever amplification and area concentration onto the smaller oval window", "marks": 1}
        ],
        "hints": [
            "Remember the order: Hammer -> Anvil -> Stirrup (Malleus -> Incus -> Stapes).",
            "Why is the footplate of the stapes on the oval window so much smaller than the eardrum? To multiply pressure.",
            "The 3 ossicles amplify vibrations and transfer them to the oval window."
        ],
        "misconception_tags": ["ossicle_sequence_inversion", "ossicle_damping_myth"]
    }


def archetype_39_curated_plate_ear_eustachian_tube(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "eustachian_tube")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the duct indicated by pin {target_pin} connecting the middle ear cavity to the nasopharynx, and explain "
        f"why it is essential for normal hearing when climbing a mountain or during an airplane takeoff."
    )
    correct = (
        f"Pin {target_pin} is the Eustachian Tube: it opens during swallowing or yawning to equalize air pressure between the "
        f"middle ear cavity and the external atmosphere, preventing pain or rupture of the tympanic membrane."
    )
    distractors = [
        f"Pin {target_pin} is the Auditory Canal: it drains earwax into the lungs to lubricate alveoli.",
        f"Pin {target_pin} is the Semicircular Duct: it balances rotational head movements during flight.",
        f"Pin {target_pin} is the Cochlear Canal: it circulates blood from the heart to the stapes."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_curated_plate_ear_eustachian_tube",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Eustachian Tube", "marks": 1},
            {"criterion": "Explains equalizing middle ear air pressure with external atmospheric pressure across the eardrum", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} leads downward from the middle ear toward the back of the throat (nasopharynx).",
            "When your ears 'pop' in an airplane, air is moving through this tube.",
            f"Pin {target_pin} is the Eustachian tube, equalizing middle ear atmospheric pressure."
        ],
        "misconception_tags": ["eustachian_tube_sound_channel_myth", "middle_ear_fluid_filled_myth"]
    }


def archetype_40_curated_plate_ear_cochlea(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "cochlea")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the spiral bony chamber indicated by pin {target_pin} in the inner ear, and name the sensory organ "
        f"contained within it that transduces mechanical fluid waves into electrical nerve impulses."
    )
    correct = (
        f"Pin {target_pin} is the Cochlea: a fluid-filled, spiral snail-like structure containing the ORGAN OF CORTI, "
        f"whose sensory hair cells rest on the basilar membrane and bend to generate action potentials."
    )
    distractors = [
        f"Pin {target_pin} is the Semicircular Canal: it contains cristae that detect sound pitch.",
        f"Pin {target_pin} is the Tympanic Cavity: it contains air that pushes the malleus.",
        f"Pin {target_pin} is the Vestibule: it contains otoliths that detect musical rhythms."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_curated_plate_ear_cochlea",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Cochlea", "marks": 1},
            {"criterion": "Identifies the Organ of Corti with sensory hair cells as the transducer of sound waves", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the snail-shell-like coiled organ.",
            "What is the actual hearing organ housed inside the cochlea?",
            f"Pin {target_pin} is the cochlea containing the Organ of Corti."
        ],
        "misconception_tags": ["cochlea_balance_confusion", "organ_of_corti_middle_ear_myth"]
    }


def archetype_41_curated_plate_ear_semicircular_canals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "semicircular_canals")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the three interconnected loops indicated by pin {target_pin} positioned in three mutually perpendicular "
        f"planes, and explain what form of equilibrium they monitor."
    )
    correct = (
        f"Pin {target_pin} indicates the Semicircular Canals: three fluid-filled loops arranged at right angles to each other "
        f"that detect DYNAMIC EQUILIBRIUM (speed and direction of rotational or angular head movements)."
    )
    distractors = [
        f"Pin {target_pin} indicates the Auditory Ossicles: they vibrate against the eardrum to detect gravity.",
        f"Pin {target_pin} indicates the Cochlea: it separates high pitch from low pitch sounds in the outer ear.",
        f"Pin {target_pin} indicates the Eustachian Tubes: they detect linear acceleration when running."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_curated_plate_ear_semicircular_canals",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Semicircular Canals", "marks": 1},
            {"criterion": "Identifies dynamic equilibrium (rotational / angular movement in 3 planes)", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the 3 looping rings above the cochlea.",
            "Because they lie in 3 dimensions (X, Y, Z planes), they detect turning/rotating the head.",
            f"Pin {target_pin} is the semicircular canals for dynamic balance."
        ],
        "misconception_tags": ["semicircular_canals_hearing_myth", "canals_static_balance_confusion"]
    }


def archetype_42_curated_plate_ear_auditory_nerve(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    spec = build_curated_ear_plate_spec(seed, "auditory_nerve")
    target_pin = spec["target_pin"]

    question_text = (
        f"Identify the cranial nerve trunk indicated by pin {target_pin} exiting the inner ear, and state which cerebral "
        f"lobe receives and interprets its acoustic impulses."
    )
    correct = (
        f"Pin {target_pin} is the Auditory Nerve (Vestibulocochlear Nerve / Cranial Nerve VIII): it carries sensory action "
        f"potentials from the organ of Corti to the auditory cortex in the TEMPORAL LOBE of the cerebrum for interpretation as sound."
    )
    distractors = [
        f"Pin {target_pin} is the Optic Nerve: it transmits hearing signals to the occipital lobe of the cerebrum.",
        f"Pin {target_pin} is the Facial Motor Nerve: it contracts the pinna when a whistle blows.",
        f"Pin {target_pin} is the Spinal Cord: it carries sound directly to the heart and stomach."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_curated_plate_ear_auditory_nerve",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": spec,
        "marking_schema": [
            {"criterion": f"Identifies pin {target_pin} as the Auditory Nerve (Vestibulocochlear Nerve)", "marks": 1},
            {"criterion": "Identifies conduction of sensory impulses to the auditory centre in the Temporal lobe of the cerebrum", "marks": 1}
        ],
        "hints": [
            f"Pin {target_pin} points to the thick nerve leaving the cochlea and vestibular organs.",
            "Which lobe of the brain sits near your ears (temporal lobe)?",
            f"Pin {target_pin} is the auditory nerve carrying impulses to the temporal lobe."
        ],
        "misconception_tags": ["auditory_nerve_occipital_lobe_error", "auditory_nerve_motor_myth"]
    }


# ---------------------------------------------------------------------------
# Auditory Transduction, Balance & Pathology Subskills 43–50
# ---------------------------------------------------------------------------

def archetype_43_hearing_transduction_pathway_step_by_step(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"Determine the correct physiological progression through which acoustic energy moves "
        f"from the external cranial perimeter until it is interpreted as conscious sound in the cerebrum.\n\n"
        f"Which sequence is entirely accurate?"
    )
    correct = (
        "External pinna → Auditory meatus → Tympanic membrane → "
        "Ossicles (malleus, incus, stapes) → Oval window → Cochlear fluid → "
        "Organ of Corti hair cells → Cranial nerve VIII → Temporal auditory cortex."
    )
    distractors = [
        "Pinna → Cranial nerve VIII → Eardrum → Cochlea → Auditory tube → Round window → Occipital lobe.",
        "Eardrum → Semicircular ducts → Stapes → Incus → Malleus → Oval window → Cerebellar cortex.",
        "Pinna → Auditory tube → Nasopharynx → Auditory meatus → Round window → Cochlear duct → Frontal lobe."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_hearing_transduction_pathway_step_by_step",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_curated_ear_plate_spec(seed, "cochlea"),
        "marking_schema": [
            {"criterion": "Traces complete chronological pathway: Pinna -> Canal -> Eardrum -> Ossicles -> Oval Window -> Cochlear fluid -> Organ of Corti -> Auditory Nerve -> Temporal Lobe", "marks": 2}
        ],
        "hints": [
            "Follow the wave from outside in: Outer ear -> Middle ear bones -> Inner ear fluid -> Hair cells -> Nerve -> Brain.",
            "Remember the ossicle order: Malleus -> Incus -> Stapes.",
            "Air waves -> Eardrum -> Ossicles -> Oval window -> Cochlear fluid -> Organ of Corti -> Auditory nerve -> Cerebrum."
        ],
        "misconception_tags": ["hearing_sequence_inversion", "eustachian_tube_in_hearing_pathway"]
    }


def archetype_44_cochlear_hair_cell_mechanotransduction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"Within the cochlea, fluid pressure waves travel through the perilymph of the vestibular and tympanic canals. "
        f"How does the ORGAN OF CORTI mechanically transduce these fluid waves into nerve impulses?"
    )
    correct = (
        "Fluid pressure waves cause the flexible basilar membrane to oscillate up and down, shearing embedded sensory hair cells "
        "against the overlying stationary tectorial membrane; the bending of stereocilia depolarizes hair cells to trigger action potentials in the auditory nerve."
    )
    distractors = [
        "Hair cells burn glucose anaerobically to emit visible laser beams that travel along the auditory nerve.",
        "Fluid waves dissolve the hair cells, and the resulting calcium precipitate conducts electricity directly to the brain.",
        "The tectorial membrane spins like an electric turbine to pump neurotransmitters into the Eustachian tube."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_cochlear_hair_cell_mechanotransduction",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_curated_ear_plate_spec(seed, "cochlea"),
        "marking_schema": [
            {"criterion": "Explains basilar membrane vibration shears hair cells against the tectorial membrane", "marks": 1},
            {"criterion": "Identifies mechanical bending of hair cell stereocilia generates action potentials in auditory nerve fibers", "marks": 1}
        ],
        "hints": [
            "What membrane lies beneath the hair cells (basilar membrane)?",
            "What gelatinous shelf lies above the hair cells (tectorial membrane)?",
            "Shearing between the vibrating basilar membrane and stationary tectorial membrane bends the hair cells."
        ],
        "misconception_tags": ["cochlear_hair_burn_myth", "hair_cell_dissolution_fallacy"]
    }


def archetype_45_round_window_pressure_relief_dissipation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"Located immediately inferior to the oval window on the medial wall of the middle ear is the ROUND WINDOW, "
        f"covered by a flexible secondary tympanic membrane.\n\n"
        f"What would happen to hearing if the round window membrane became completely rigid and calcified?"
    )
    correct = (
        "Severe conductive hearing loss: because cochlear fluids (water) are incompressible, inward movement of the stapes footplate "
        "at the oval window requires compensatory outward bulging of the round window; a rigid round window prevents fluid displacement, stopping hair cell stimulation."
    )
    distractors = [
        "Hearing would become 100 times more sensitive because fluid pressure would rise to infinite atmospheres.",
        "The pinna would fall off due to excessive suction inside the external auditory canal.",
        "No change would occur because airborne sound waves travel directly through middle ear air without touching cochlear fluid."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_round_window_pressure_relief_dissipation",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_curated_ear_plate_spec(seed, "cochlea"),
        "marking_schema": [
            {"criterion": "Identifies cochlear fluids (perilymph/endolymph) are incompressible liquids", "marks": 1},
            {"criterion": "Explains round window bulges outward into middle ear to dissipate pressure waves; rigid window prevents fluid displacement", "marks": 1}
        ],
        "hints": [
            "Can you compress water in a closed bottle with rigid walls?",
            "When the stapes pushes the oval window IN, something must bulge OUT to let the fluid move.",
            "The round window acts as a pressure release valve to allow fluid displacement in the cochlea."
        ],
        "misconception_tags": ["incompressible_fluid_oversight", "round_window_sound_entry_myth"]
    }


def archetype_46_dynamic_balance_semicircular_canals_cristae(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    motion_type = rng.choice([
        "spinning around on an office chair or doing a cartwheel",
        "turning the head rapidly to check blind spots while driving",
        "performing a figure-skating pirouette",
    ])

    question_text = (
        f"When an athlete executes {motion_type}, which receptor organ in the inner ear detects the movement, "
        f"and what biophysical mechanism initiates action potentials to the cerebellum?"
    )
    correct = (
        "Receptor: CRISTA AMPULLARIS inside the swollen ampullae of the semicircular canals | "
        "Mechanism: Inertia of endolymph fluid pushes against the gelatinous CUPULA, deflecting embedded sensory hair cells "
        "and sending nerve impulses along the vestibular branch to the cerebellum."
    )
    distractors = [
        "Receptor: Organ of Corti in the cochlea | Mechanism: Sound vibrations heat up the perilymph to evaporate sweat.",
        "Receptor: Maculae in the utricle | Mechanism: Light photons strike the eardrum to alter blood pressure.",
        "Receptor: Tympanic membrane | Mechanism: Malleus bangs against the temporal bone to alert the cerebrum."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_dynamic_balance_semicircular_canals_cristae",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ear_balance_vestibular_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Cristae in the ampullae of the semicircular canals as the dynamic equilibrium receptor", "marks": 1},
            {"criterion": "Explains endolymph inertia deflects the gelatinous cupula, bending sensory hair cells to send impulses to cerebellum", "marks": 1}
        ],
        "hints": [
            "Dynamic balance = movement, spinning, rotation.",
            "The 3 semicircular canals have swollen bases called ampullae.",
            "Inside the ampulla, the crista and cupula detect endolymph fluid flow."
        ],
        "misconception_tags": ["macula_dynamic_balance_confusion", "cochlea_balance_myth"]
    }


def archetype_47_static_balance_maculae_otoliths_gravity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    head_posture = rng.choice([
        "tilting the head sideways toward the shoulder while standing still",
        "bending forward to tie shoelaces in total darkness",
        "standing upright in an elevator that accelerates upward",
    ])

    question_text = (
        f"When an individual engages in {head_posture}, they remain fully aware of their head position relative to gravity without visual cues.\n\n"
        f"Which sensory structures in the inner ear detect this static equilibrium and linear acceleration?"
    )
    correct = (
        "Receptors: MACULAE located within the UTRICLE and SACCULE of the vestibule | "
        "Mechanism: Gravity acts on dense calcium carbonate OTOLITHS embedded in a gelatinous membrane, causing it to slide "
        "and bend sensory hair cells, firing impulses along the vestibular nerve to the cerebellum."
    )
    distractors = [
        "Receptors: Cristae in the cochlear duct | Mechanism: Coiled snail shells vibrate directly against the auditory canal.",
        "Receptors: Organ of Corti | Mechanism: High frequency sound waves pull the eardrum downward.",
        "Receptors: Eustachian valve | Mechanism: Swallowing air equalizes balance inside the pharynx."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_static_balance_maculae_otoliths_gravity",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ear_balance_vestibular_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies Maculae in the Utricle and Saccule (vestibule) as static equilibrium receptors", "marks": 1},
            {"criterion": "Explains gravitational pull on dense calcium carbonate otoliths bends hair cells to signal head position to cerebellum", "marks": 1}
        ],
        "hints": [
            "Static balance = gravity, head tilt, and linear acceleration without spinning.",
            "Where are the otoliths (calcium carbonate 'ear stones') found? In the maculae of the utricle and saccule.",
            "Gravity pulls the heavy otoliths, sliding the membrane and bending hair cells."
        ],
        "misconception_tags": ["crista_static_balance_confusion", "otolith_in_semicircular_canal_error"]
    }


def archetype_48_equilibrium_integration_cerebellar_posture_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"Vestibular sensory impulses from the cristae ampullaris and maculae travel via the vestibular nerve to the CEREBELLUM.\n\n"
        f"How does the cerebellum integrate these vestibular inputs with visual and proprioceptive signals to maintain posture and balance?"
    )
    correct = (
        "The cerebellum continuously cross-checks vestibular input with visual data from the eyes and proprioceptive feedback "
        "from muscle spindles, sending subconscious motor corrective impulses to postural skeletal muscles to maintain equilibrium."
    )
    distractors = [
        "The cerebellum ignores inner ear data and relies exclusively on heart sounds to determine which way is down.",
        "Vestibular signals trigger conscious voluntary memory retrieval in the medulla oblongata.",
        "The cerebellum converts balance impulses into digestive enzymes secreted into the stomach."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_equilibrium_integration_cerebellar_posture_control",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ear_balance_vestibular_svg(seed),
        "marking_schema": [
            {"criterion": "Identifies integration of vestibular, visual, and proprioceptive inputs by the Cerebellum", "marks": 1},
            {"criterion": "Explains subconscious motor commands sent to postural skeletal muscles to maintain balance", "marks": 1}
        ],
        "hints": [
            "Why is it harder to balance on one leg with your eyes closed?",
            "The cerebellum integrates 3 streams: inner ear (vestibular), eyes (visual), and muscles/joints (proprioception).",
            "The cerebellum integrates balance signals to adjust postural muscle tone."
        ],
        "misconception_tags": ["cerebellum_sensory_isolation_myth", "conscious_cerebellar_balance_error"]
    }


def archetype_49_otitis_media_middle_ear_infection_and_grommets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)

    question_text = (
        f"A young child suffers from recurrent acute OTITIS MEDIA following an upper respiratory throat infection. "
        f"The child experiences severe ear pain, fever, and muffled hearing due to pus accumulating in the middle ear.\n\n"
        f"How did pathogens enter the middle ear, why does pus impair hearing, and how does surgical insertion of a GROMMET treat this condition?"
    )
    correct = (
        "Pathogens spread from the infected throat via the Eustachian tube into the middle ear; pus fluid dampens ossicle vibrations "
        "and bulges the eardrum; a tiny plastic spool (grommet / tympanostomy tube) is inserted into a small slit in the eardrum to ventilate and drain the middle ear."
    )
    distractors = [
        "Pathogens entered through the cochlear aqueduct from the brain; a grommet is an electronic hearing chip inserted into the auditory nerve.",
        "Pathogens were inhaled through the earwax in the pinna; grommets are metal clamps that lock the stapes onto the incus.",
        "Otitis media is caused by loss of cones in the retina; grommets are artificial lenses placed in the cornea."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_otitis_media_middle_ear_infection_and_grommets",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_curated_ear_plate_spec(seed, "tympanic_membrane"),
        "marking_schema": [
            {"criterion": "Identifies pathogen spread via Eustachian tube and pus fluid dampening tympanic/ossicle vibration", "marks": 1},
            {"criterion": "Explains grommet (tympanostomy tube) insertion into eardrum to drain fluid and equalize middle ear pressure", "marks": 1}
        ],
        "hints": [
            "The Eustachian tube connects the throat to the middle ear.",
            "If fluid fills the normally air-filled middle ear, the eardrum and bones cannot vibrate freely.",
            "A grommet is inserted in the eardrum to drain pus and ventilate the middle ear."
        ],
        "misconception_tags": ["otitis_media_outer_ear_infection_myth", "grommet_electronic_device_error"]
    }


def archetype_50_hearing_loss_conductive_vs_sensorineural(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    hearing_type = rng.choice([
        ("CONDUCTIVE HEARING LOSS", "impaction of earwax, perforation of the eardrum, or otosclerosis fusing the ossicles; treated with earwax removal, surgical repair, or acoustic hearing aids"),
        ("SENSORINEURAL HEARING LOSS", "irreversible acoustic trauma destroying hair cells in the Organ of Corti or auditory nerve damage; treated with surgically implanted Cochlear Implants"),
    ])
    loss_name, loss_details = hearing_type

    question_text = (
        f"Auditory pathology distinguishes between two primary categories of deafness: conductive hearing loss and sensorineural hearing loss.\n\n"
        f"Which statement accurately characterizes the anatomical site of lesion, underlying causes, and medical intervention for '{loss_name}'?"
    )
    correct = f"{loss_name}: Caused by defects in the {loss_details}."
    distractors = [
        f"{loss_name}: Caused by viral infection of the optic nerve; treated with convex reading glasses.",
        f"{loss_name}: Caused by the pinna growing too large; treated by surgical amputation of the outer ear.",
        f"{loss_name}: Caused by high blood sugar in the cerebellum; treated by insulin injections directly into the eardrum."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_hearing_loss_conductive_vs_sensorineural",
        "term": 2,
        "caps_weight_percent": 14,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_curated_ear_plate_spec(seed, "auditory_nerve"),
        "marking_schema": [
            {"criterion": "Accurately contrasts Conductive (outer/middle ear mechanical transmission) vs Sensorineural (inner ear hair cell/nerve damage)", "marks": 1},
            {"criterion": "Associates appropriate interventions (acoustic hearing aids vs cochlear implants)", "marks": 1}
        ],
        "hints": [
            "Conductive = problem with conducting vibrations through outer or middle ear (wax, eardrum tear, fused ossicles).",
            "Sensorineural = problem with sensing or transmitting in inner ear or nerve (hair cell damage, nerve damage).",
            f"Review the anatomical location and interventions for {loss_name}."
        ],
        "misconception_tags": ["conductive_sensorineural_swap", "cochlear_implant_for_wax_error"]
    }
