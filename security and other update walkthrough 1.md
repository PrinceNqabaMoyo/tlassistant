# Holistic Pedagogy, Progressive Depth, Live Process Simulations, SOTA Calm UI & Adversarial Security Walkthrough

This walkthrough documents the completed two-stage platform upgrade across **Grades 7–12 and all 9 subjects**:
1. **Workspace & 2D FET Accounting Remediation (`WFR-0`–`WFR-18`: `19/19 PASS`)**
2. **Holistic Pedagogy, Progressive Depth, Live Biological Simulations, SOTA UI & Adversarial Security (`HPS-0`–`HPS-18`: `19/19 PASS`)**

---

## 1. Adversarial Security Hardening & Exam Anti-Cheat (`HPS-1`–`HPS-4`)

- **Authenticated Route & Role/Tier Guards**: Built [auth_guard.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/auth_guard.py) (`@require_auth`) and [authHeaders.js](file:///c:/Users/princ/fundile-tlassistant-vite/src/utils/authHeaders.js), enforcing Firebase ID Bearer verification and Firestore role/tier checks across `/api/school-admin/*` ([school_admin.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/api/school_admin.py)), `/api/teacher/*` ([teacher.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/api/teacher.py)), `/api/agent/chat` ([agent.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/api/agent.py)), and `/api/evaluate-typed` ([evaluation.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/api/evaluation.py)), plus strict origin allowlist CORS in [MainApp.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/MainApp.py) and [app/\_\_init\_\_.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/__init__.py).
- **Security Headers, Rate Limiting & Firestore Scoping**: Built [http_rate_limiter.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/http_rate_limiter.py), added `Content-Security-Policy`, `Strict-Transport-Security`, `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `Permissions-Policy` to [firebase.json](file:///c:/Users/princ/fundile-tlassistant-vite/firebase.json) and Flask responses, and scoped `/classes/{classId}` reads in [firestore.rules](file:///c:/Users/princ/fundile-tlassistant-vite/firestore.rules).
- **Shared-Device Privacy & Exam Anti-Cheat**: Scrubbed PII defaults and added `purgeAllClientStorageOnLogout()` in [studentStore.js](file:///c:/Users/princ/fundile-tlassistant-vite/src/services/studentStore.js) (wired into [useAppSessionReset.js](file:///c:/Users/princ/fundile-tlassistant-vite/src/app/hooks/useAppSessionReset.js)), stripped production `console.log`/`console.debug` in [vite.config.js](file:///c:/Users/princ/fundile-tlassistant-vite/vite.config.js), and implemented HMAC-signed `exam_token` server-side answer/memo stripping on `/api/generate` with deterministic server-side answer key reconstruction on `/api/mark`.

---

## 2. Entry Bundle Splitting (`94.8%` Reduction) & SOTA Calm UI (`HPS-5`–`HPS-7`)

- **Initial JS Bundle Reduced from `4,692.9 KB` to `244.01 KB` (`34.56 KB` gzip)**: Code-split role dashboards, visual aids, legacy workspaces, and mock school cohorts across [App.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/App.jsx), [StudentView.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/student/StudentView.jsx), [renderStudentContent.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/app/render/renderStudentContent.jsx), and [vite.config.js](file:///c:/Users/princ/fundile-tlassistant-vite/vite.config.js).
- **Unified Account Popover & Clean Role Dashboards**: Replaced the 8-pill top bar in [Header.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/ui/Header.jsx) with [AccountMenuPopover.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/ui/AccountMenuPopover.jsx), decoupled real-user onboarding states from demo cohorts via [isDemoOrTestPersona.js](file:///c:/Users/princ/fundile-tlassistant-vite/src/utils/isDemoOrTestPersona.js), and standardized vector Lucide icons and `tabular-nums` across [ParentDashboard.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/parent/ParentDashboard.jsx), [TeacherDashboard.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/teacher/TeacherDashboard.jsx), and [SchoolAdminView.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/admin/SchoolAdminView.jsx).

````carousel
![SOTA Global Header & Unified AccountMenuPopover](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps6_sota_header_popover.png)
<!-- slide -->
![Real Parent Clean Empty Onboarding State](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps7_parent_clean_empty_state.png)
<!-- slide -->
![Teacher LMS Dashboard with Vector Controls & Tabular KPIs](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps7_teacher_sota_dashboard.png)
````

---

## 3. Ordered Subskill Sequencing, Concept-DAG Regression & Progressive `1→6→12` Accounting Depth (`HPS-8`–`HPS-11`)

- **Ordered `K→R→C→P` Subskill Cursor & Concept-Graph Regression**: Wired `getNextSubskillIndex` in [studentStore.js](file:///c:/Users/princ/fundile-tlassistant-vite/src/services/studentStore.js) and live `/api/mark` `progression_decision` (`regress_intra_topic_foundation` on error 1 -> `regress_prerequisite` from `curriculum_concept_graph.json` on error 2+) in [LearnerAppContainer.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/student/LearnerAppContainer.jsx), removing all hardcoded `Factorising Trinomials / VAT Net vs Gross` banners.
- **Progressive Multi-Transaction Scaling & Source Document SVGs**: Built [accounting_multi_tx_builder.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/accounting_multi_tx_builder.py) and [accounting_source_docs_svg.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/accounting_source_docs_svg.py) wired into [accounting_ledger_builder.py](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/accounting_ledger_builder.py):
  - **1. Scaffold**: `1–4` rows (`4–5` marks) isolating a single transaction rule.
  - **2. Practice**: `6` rows (`15` marks) with 5 chronological mixed transactions, 1 excluded credit-invoice distractor, and monthly `[CA]` column totals.
  - **3. Exam**: `12` rows (`26` marks) with 10 chronological monthly transactions, cross-cast `[CA]` journal totals, and General Ledger Bank Closing Balance `[1M + 1CA]` posting.
  - **Specialized Edge Cases**: Added dedicated stationery builders for `petty_cash_imprest`, `bad_debts_provision`, `partnership_appropriation`, `share_buy_back`, and `weighted_average_stock` alongside `inventory` (FIFO).

![Paper-Light SimuLearn CRJ Stationery Replay](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/simulearn_crj_paper_light.png)

---

## 4. Live Biological/Molecular Process Simulations, Calm 3-Stage Aid Balance & 35-Master Pin Calibration (`HPS-12`–`HPS-16`)

- **Live Process Simulations Alongside Static Exam Plates**:
  - **Pumping Heart & Synchronized `P-QRS-T` ECG**: Upgraded [HumanHeartSvg.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/modalities/diagram_bank/HumanHeartSvg.jsx) and [CardiovascularAtlasAid.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/CardiovascularAtlasAid.jsx) with `[Pump Live (75 bpm)]` cycling through Atrial Systole (`0,1 s`), Ventricular Systole (`"Lubb"`, `0,3 s`), and General Diastole (`"Dubb"`, `0,4 s`) while Question Card mode remains 100% static.
  - **Xylem Cohesion-Tension, Phloem Translocation & Guard Cell Stomata**: Created [PlantTransportTranspirationAid.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/PlantTransportTranspirationAid.jsx) with Light, Wind, and Humidity sliders driving `K⁺` stomatal aperture and potometer rate.
  - **Live DNA Transcription & Ribosome Codon-by-Codon Translation**: Upgraded [BiomolecularStructureAid.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/BiomolecularStructureAid.jsx) with interactive `DNA 3′→5′` -> `mRNA 5′→3′` -> `tRNA anticodon` -> growing polypeptide chain stepping.
- **Calm 3-Stage `[Explore Interactive Model]` Balance**: Available inline anytime in **1. Scaffold** (`btn-inline-explore-model`), unlocked on the verdict bar after Attempt 1 **whether right or wrong** in **2. Practice** (`btn-verdict-explore-model`), and locked in **0. Diagnostic** and **3. Exam**.
- **35/35 Diagram Master & 311-Pin Pixel Calibration**: Built [HumanSkeletonSvg.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/modalities/diagram_bank/HumanSkeletonSvg.jsx) (fixing the broken SVG namespace rasterization on `human_skeleton_{textbook,exam_stipple}.jpg`), normalized 3 stipple plate aspect ratios, recalibrated off-target pins (`optical_telescopes`, `geyser_heating_element`, `human_skeleton`, `male_reproductive`, `solar_system_earth_space`), and verified `0` out-of-bounds or whitespace misses via [audit_diagram_pin_calibration.py](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/audit_diagram_pin_calibration.py).

````carousel
![Live Pumping Heart & Synchronized P-QRS-T ECG](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps12_pumping_heart_ecg_live.png)
<!-- slide -->
![Live Plant Xylem Transpiration Pull & Guard Cell Stomata Lab](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps12_plant_xylem_transpiration_live.png)
<!-- slide -->
![Live DNA Transcription & Ribosome Polypeptide Translation Lab](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps12_ribosome_translation_live.png)
<!-- slide -->
![Calibrated Optical Telescopes Pin Overlay](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps15_calibrated_optical_telescopes.png)
<!-- slide -->
![Mounted & Calibrated Human Skeleton Pin Overlay](/C:/Users/princ/.gemini/antigravity/brain/e158703d-eb5e-4677-9c37-405c0716674f/hps15_calibrated_human_skeleton.png)
````
