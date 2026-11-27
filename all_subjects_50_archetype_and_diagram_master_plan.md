# Master Plan: Universal 50-Archetype Expansion & Grades 7–12 Diagram Doctrine Enforcement

> [!IMPORTANT]
> **Executive Baseline (Verified Against Disk Reality in Current Turn)**:
> 1. **50-Archetype Coverage Across All 30 Tracks (Grades 7–12, 458 Topics)**:
>    - Currently, **36 / 458 topics** (Mathematical Literacy Grades 10–12: `1,871` archetypes) expose $\ge 50$ subskills, while **422 / 458 topics** across the remaining **27 Subject-Grade tracks** (Senior Phase Grades 7–9 and FET Grades 10–12) still expose only `4..31` archetypes (totaling `4,441` catalog archetypes today).
>    - Furthermore, within Mathematical Literacy Grades 11–12, **8 topics** still use generic `subskill_1..52` or `gr11_tariffs_subskill_1..52` identifier naming instead of semantic snake_case subskill IDs, and **68 subskill calls** across Gr 10 (`Conversions and time`: 52), Gr 11 (`EXCHANGE RATES`, `Interest banking and inflation`, `PATTERNS RELATIONSHIPS AND REPRESENTATIONS`: 15), and Gr 12 (`plans and scale`: 1) throw runtime errors when invoked via `generate_variant(..., subskill=arch)` because `generator_registry.py` passes `subskill` whereas `gr10_conversions_and_time_generator.py` expects `archetype`, or local helper builders reference undefined `d_spec` / `net_payout` variables.
> 2. **Verification of [`mathlit_gr10_to_12_remediation_plan.md`](file:///c:/Users/princ/fundile-tlassistant-vite/mathlit_gr10_to_12_remediation_plan.md) Across All Grades (7–12)**:
>    - `REM-0`, `REM-1`, `REM-2`, `REM-4`, `REM-5`, `REM-6`, `REM-7`, and `REM-9` through `REM-14` currently report `PASS` in [`scripts/verify_plan.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/verify_plan.py).
>    - **Critical Gap Identified**: While `REM-0..REM-8` audited all **52 subskills per topic** for Gr 10–12 Mathematical Literacy (`1,871` archetypes via [`scripts/run_mathlit_comprehensive_diagram_audit.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/run_mathlit_comprehensive_diagram_audit.py)), `REM-9..REM-14` relied on [`scripts/audit_diagram_description_leak.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/audit_diagram_description_leak.py), which only sampled `count=1` default question per topic per seed (`3` calls per topic) instead of iterating over **100% of `get_topic_archetypes()`**!
>    - When we ran our full-archetype diagnostic across all **4,441 registered archetypes** in Grades 7–12 during this planning turn, it uncovered:
>      - **Senior Phase Grade 9 Natural Sciences**: `Cells as the basic units of life :: biological_hierarchy_and_microscopy` references `"The measured image"` without a rendered diagram payload (`REFS_NO_DIAG`).
>      - **FET Grade 12 Physical Sciences**: `Organic molecules :: isomers_drill` emits `diagram_spec: {'diagram_role': ..., 'name': ..., 'formula': ...}` with **no `kind` / `image_type`**, causing [`DiagramRenderer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/shared/mathx/DiagramRenderer.jsx) to return `null` (`GENERATED_NOT_RENDERED`).
>      - **FET Grade 10 Accounting**: `Accounting principles :: historical_cost_principle` references `"this figure"` in prose.
>      - **Visual Aid Companion Gap (`visualAidRegistry.js`)**: [`getAvailableVisualAids()`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/visualAidRegistry.js#L481-L600) has zero subject-level fallbacks for **Economic and Management Sciences (Grades 7–9)**, **Accounting (Grades 10–12)**, and **Business Studies (Grades 10–12)** (`d4_visual_aid_class == "NONE"`).

---

## 1. Architectural Vision & Core Invariants

Every topic across all **30 Subject-Grade tracks** (`458` curriculum topics $\times \ge 50$ archetypes = **$\ge 22,900$ distinct, curriculum-grounded archetypes**) must satisfy four non-negotiable architectural invariants:

```mermaid
flowchart TD
    subgraph P1["Phase 1: 3-Tier Curriculum & Figure Extraction"]
        C1["Tier 1: curriculum_docs/{Subject}/"]
        C2["Tier 2: curriculum_docs_auto/{Subject}_Gr{G}/Term {T}/{Topic}.md\n(258 >DIAGRAM[...] blocks + 691 Figure/Diagram/Graph specs)"]
        C3["Tier 3: curriculum_source_files/ (Textbooks & Past Exam PDFs)"]
        C1 & C2 & C3 --> SPEC["50+ Semantic Subskill Blueprints per Topic\n+ Seeded Diagram Specs (Zero Narrated Figures)"]
    end

    subgraph P2["Phase 2: Two-Surface Diagram & SimuLearn Architecture"]
        SPEC --> S1["Surface 1: Graded Question Card (UniversalWorkspace.jsx)\n• 100% Static 2D Exam Figure (DiagramRenderer.jsx)\n• Zero baked cross-grade labels; dynamic grade_mask pin isolation\n• Parameterized by rng: random.Random(seed) & bound to prompt"]
        SPEC --> S2["Surface 2: Enhancement Companion (CognitiveSidecarDrawer.jsx)\n• Tab 1: Static Annotated Master Atlas (Full labels & system context)\n• Tab 2: Live Interactive Simulation (Parameter sliders a,b,c,d / 3D)\n  + SimuLearn Step-by-Step Worked Replay for EVERY archetype"]
    end

    subgraph P3["Phase 3: Mechanical Gatekeeper & Live Browser Verification"]
        S1 & S2 --> GATE["Universal 5-Dimension Audit Engine (Grades 7-12)\n1. >= 50 semantic subskills per topic (0 '_subskill_N' shims)\n2. 0 DESCRIBED_NOT_DRAWN / 0 MISSING / 0 GENERATED_NOT_RENDERED\n3. schema_valid + seed_varies + bound_to_question across seeds 101,102,103\n4. 100% Visual Aid (Tab 1 + Tab 2) & SimuLearn Replay coverage"]
    end
```

---

## 2. Part A — Workflow & Skill Upgrades (Executing First to Govern All Expansions)

Before expanding generators, we will upgrade the workspace's workflow and skill specifications so every batch is mechanically governed by the new standard:

1. **[`reusable_50_archetype_workflow_plan.md`](file:///c:/Users/princ/fundile-tlassistant-vite/reusable_50_archetype_workflow_plan.md)**:
   - Upgrade **Phase 1 (Curriculum Extraction)** to mandate extracting every `>DIAGRAM[...]`, `Figure N.N`, `Diagram N`, and `Graph N` block from `curriculum_docs_auto/` as a formal `diagram_spec` blueprint.
   - Upgrade **Phase 2 ($\ge 50$ Archetypes)** to ban generic `subskill_1..52` or `<topic>_subskill_N` naming, requiring semantic snake_case archetype IDs (`01_<domain>_<concept>` or `<topic>_<specific_skill>`).
   - Upgrade **Phase 3 (Generator Implementation)** to enforce the **Two-Surface Visual Contract** ([`diagram_doctrine.md`](file:///c:/Users/princ/fundile-tlassistant-vite/diagram_doctrine.md)):
     - **Surface 1 (Question Card)**: Static 2D exam figure (`diagram_spec` with `kind`, `diagram_role: "identify" | "context"`, `grade_mask`, and seed-varying parameters bound to `question_text` and `worked_solution`).
     - **Surface 2 (Visual Tool & SimuLearn)**: Every archetype must resolve to a **Dual-Capacity Visual Aid** (Tab 1 Static Master Atlas + Tab 2 Live Interactive Simulation) AND emit structured `canonical_solution.steps` / `table_schema` / `diagram_spec` so [`SimuLearnPlayer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/simulearn/SimuLearnPlayer.jsx) renders a synchronized step-by-step worked replay for that exact archetype.
   - Upgrade **Phase 5 (Verification)** to run the universal Grades 7–12 5-Dimension Audit (`scripts/run_universal_comprehensive_diagram_audit.py`).
2. **[`.agents/skills/caps-generator-contract/SKILL.md`](file:///c:/Users/princ/fundile-tlassistant-vite/.agents/skills/caps-generator-contract/SKILL.md)**:
   - Add **Pillar 7: 50-Archetype Diversity & Two-Surface Visual/SimuLearn Contract** detailing exact `SUBSKILLS` (`len >= 50`), `DISPATCH_TABLE`, `diagram_spec` binding rules, and SimuLearn frame generation requirements.
3. **[`.agents/skills/simulearn-authoring/SKILL.md`](file:///c:/Users/princ/fundile-tlassistant-vite/.agents/skills/simulearn-authoring/SKILL.md)**:
   - Document how [`buildDynamicSimuLearnScript()`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/simulearn/SimuLearnPlayer.jsx#L426-L569) in [`SimuLearnPlayer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/simulearn/SimuLearnPlayer.jsx) and [`simulearn_service.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/services/simulearn_service.py) synthesize modality-native replays across all 5 grid types (`stepwise_math`, `journal_table`, `diagram_process`, `punnett_grid`, `stem_and_leaf_visual`, plus a new `diagram_and_steps` hybrid stage that displays the archetype's static/live figure alongside stepwise derivations).
4. **[`.agents/skills/flash-remediation-protocol/SKILL.md`](file:///c:/Users/princ/fundile-tlassistant-vite/.agents/skills/flash-remediation-protocol/SKILL.md)** & **[`.agents/AGENTS.md`](file:///c:/Users/princ/fundile-tlassistant-vite/.agents/AGENTS.md)**:
   - Update Link 2 & Link 5 of the 5-Link Generator Pipeline from `>= 5 distinct subskills` to **`>= 50 distinct semantic subskills`** with `0` `_subskill_N` shims and `100%` all-archetype diagram leak verification.

---

## 3. Part B — Full Grades 7–12 Verification & Extension of `mathlit_gr10_to_12_remediation_plan.md`

To ensure that **nothing in Grades 7–12 (especially Senior Phase Grades 7–9) is left out** of the diagram remediation and verification standard established in [`mathlit_gr10_to_12_remediation_plan.md`](file:///c:/Users/princ/fundile-tlassistant-vite/mathlit_gr10_to_12_remediation_plan.md):

1. **Upgrade [`scripts/audit_diagram_description_leak.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/audit_diagram_description_leak.py) to Full-Archetype Iteration (`--all-archetypes` default)**:
   - Instead of calling `generate_variant(..., count=1)` once per topic, iterate over **every subskill returned by `get_topic_archetypes(topic, grade, subject)`** across seeds `[101, 102, 103]`.
   - Narrow the false-positive regex `\bthe\s+(?:net|plan)\b` so Accounting/Physics phrases like `"the net profit"`, `"the net VAT"`, or `"the average net force"` are not misclassified as 3D geometric nets, while genuine `"the net of the prism/cylinder/cube"` or `"the floor/building/site plan"` are strictly caught.
2. **Create [`scripts/run_universal_comprehensive_diagram_audit.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/run_universal_comprehensive_diagram_audit.py)**:
   - Generalize the 5-Dimension Audit Engine (`D1: >=50 Archetypes`, `D2a: Diagram Need`, `D2b: Rendered Outcome`, `D3: Doctrine Method A/B/C`, `D4: Visual Aid Companion`, `D5: SimuLearn Coverage` + Anti-Shortcut Traces `schema_valid`, `seed_varies`, `bound_to_question`) from Mathematical Literacy Gr 10–12 to **all 9 subjects and all Grades 7–12** (`--grade 7..12`, `--subject <S>`).
   - Keep `scripts/run_mathlit_comprehensive_diagram_audit.py` intact (preserving its locked SHA-256 referee hash for `REM-0..REM-8`).
3. **Remediate All Immediate Full-Archetype Findings Across Grades 7–12**:
   - **Fix the 68 Subskill Routing & Variable Bugs in Gr 10–12 Mathematical Literacy**:
     - In [`gr10_conversions_and_time_generator.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/mathematical_literacy/gr10_conversions_and_time_generator.py): accept `subskill` as well as `archetype` and ensure `_normalize_generator_result` never receives `[None]`.
     - In [`gr11_exchange_rates_generator.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/mathematical_literacy/gr11_exchange_rates_generator.py) (`subskill_44`), [`gr11_interest_banking_inflation_generator.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/mathematical_literacy/gr11_interest_banking_inflation_generator.py) (`subskill_1..2`), [`gr11_patterns_relationships_generator.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/mathematical_literacy/gr11_patterns_relationships_generator.py) (`subskill_3, 8`), and [`gr12_plans_and_scale_generator.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/utils/mathematical_literacy/gr12_plans_and_scale_generator.py) (`42_damp_proof_course_dpc_location_and_purpose`): fix the undefined `net_payout`, `d_spec`, and `d_spec_41` references so all 1,871 Math Lit archetypes execute with `0` errors via `generate_variant()`.
     - Replace generic `subskill_1..52` / `gr11_tariffs_subskill_1..52` IDs in Gr 11–12 Math Lit with descriptive semantic snake_case archetype IDs.
   - **Fix Senior Phase (Grades 7–9) & FET Diagram Leaks**:
     - **Grade 9 Natural Sciences** (`Cells as the basic units of life :: biological_hierarchy_and_microscopy`): attach a seeded `diagram_spec` (`image_type: "plant_animal_cell_comparison"` / scale bar micrograph spec) so `"The measured image"` refers to a rendered figure.
     - **Grade 12 Physical Sciences** (`Organic molecules :: isomers_drill`): add `kind: "organic_structure"` to `diagram_spec` and wire `organic_structure` skeletal/structural formula rendering in [`PhysicsAndEconomicsGraphRenderer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/shared/mathx/PhysicsAndEconomicsGraphRenderer.jsx) and [`DiagramRenderer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/shared/mathx/DiagramRenderer.jsx).
     - **Grade 10 Accounting** (`Accounting principles :: historical_cost_principle`): replace `"this figure"` with `"this valuation amount"` or attach a `source_document` stimulus.
4. **Complete Visual Aid Companion & SimuLearn Coverage for Commerce & Senior Phase**:
   - Create [`CommerceAndAccountingAtlasAid.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/CommerceAndAccountingAtlasAid.jsx) (Dual-capacity: Tab 1 Static Annotated Accounting Cycle, Ledger T-Account & Business Environments Master Atlas + Tab 2 Live Interactive Accounting Equation $A = O + L$, VAT Inclusive/Exclusive Slider, Break-Even & Circular Flow Simulator) and register it in [`visualAidRegistry.js`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/visualAidRegistry.js) for **EMS (Grades 7–9)**, **Accounting (Grades 10–12)**, and **Business Studies (Grades 10–12)** so `d4_visual_aid_class == "NONE"` is `0` across all 30 tracks.
   - Enhance [`SimuLearnPlayer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/simulearn/SimuLearnPlayer.jsx) so when an archetype includes a `diagram_spec` or `table_schema`, `buildDynamicSimuLearnScript()` renders the interactive/annotated diagram or dynamic ledger table alongside the step-by-step calculation walkthrough (`100%` archetype-specific SimuLearn coverage).

---

## 4. Part C — Master 30-Track 50-Archetype Expansion Matrix (All 458 Topics Across Grades 7–12)

Below is the complete inventory of all **30 Subject-Grade tracks** (`458` topics) showing current vs. target archetype counts and required diagram modalities:

| Batch | Phase / Track | Grade | Subject | Topics | Current Archs | Target Archs ($\ge 50$/topic) | Primary Diagram & Visual Companion Modalities |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **Batch 1** | Workflow, Referee & Gr 7–12 Diagram Audit Gate | Gr 7–12 | All 9 Subjects | 458 | 4,441 | Audit Gate + MathLit 1,871 clean | Universal 5D Audit Engine + `CommerceAndAccountingAtlasAid.jsx` + `SimuLearnPlayer.jsx` hybrid stage |
| **Batch 2** | Senior Phase Mathematics | Gr 7 | Mathematics | 27 | 151 | $\ge 1,350$ | JSXGraph geometry (`angle_diagram`, `parallel_transversal`, `triangle`, `quadrilateral`), `number_line`, `dot_pattern`, `cube_net`, `bar_graph`, `pie_chart` + `PolynomialFunctionsAtlasAid` / `NumberPatternsGrowthAtlasAid` |
| **Batch 3** | Senior Phase Mathematics | Gr 8 | Mathematics | 26 | 161 | $\ge 1,300$ | Pythagoras `right_triangle`, `parallel_transversal`, `cartesian_point`, `function_graph`, `rectangular_prism_net`, `histogram`, `probability_spinner` |
| **Batch 4** | Senior Phase Mathematics | Gr 9 | Mathematics | 24 | 145 | $\ge 1,200$ | Linear `function_graph`, congruency/similarity `triangle`/`quadrilateral`, `cylinder_net`, `scatter_plot`, `tree_diagram` |
| **Batch 5** | Senior Phase Natural Sciences | Gr 7–9 | Natural Sciences | 53 (16+13+24) | 270 | $\ge 2,650$ | Heart-Standard Category A plates (`human_heart`, `alveolus_gas_exchange`, `particle_model`, `geyser_heating_element`, `optical_telescopes`, `plant_animal_cell`, `digestive_system`, `earth_seasons`) + `CircuitModalityRenderer` + `ph_scale` + `food_chain` |
| **Batch 6** | Senior Phase EMS | Gr 7–9 | Economic and Management Sciences | 40 (13+13+14) | 220 | $\ge 2,000$ | 2D interactive ledgers (`CRJ`, `CPJ`, `General Ledger`, `Trial Balance`, `Accounting Equation`) + `supply_demand`, `circular_flow`, `source_document`, `production_chain` + `CommerceAndAccountingAtlasAid` |
| **Batch 7** | FET Mathematics | Gr 10–12 | Mathematics | 37 (14+13+10) | 221 | $\ge 1,850$ | `function_graph` (parabola, hyperbola, exponential, cubic, trig), `circle_subtended_angle`, `circle_cyclic_quad`, `circle_tangent_secant`, `right_triangle`, `box_and_whisker`, `ogive`, `scatter_plot_regression`, `venn_3_sets`, `timeline_finance` |
| **Batch 8** | FET Technical Mathematics | Gr 10–12 | Technical Mathematics | 29 (11+10+8) | 165 | $\ge 1,450$ | `argand_diagram`, `radian_sector`, `trapezoidal_rule`, `function_graph`, `circle_geometry`, binary/mensuration vectors |
| **Batch 9** | FET Physical Sciences | Gr 10–12 | Physical Sciences | 53 (24+15+14) | 275 | $\ge 2,650$ | `FbdModalityRenderer`, `CircuitModalityRenderer`, `OpticsRayModalityRenderer`, `motion_graph`, `reaction_energy_profile`, `kc_equilibrium_graph`, `maxwell_boltzmann`, `organic_structure`, `electrochemical_cell`, `doppler_wavefronts` |
| **Batch 10** | FET Life Sciences | Gr 10–12 | Life Sciences | 31 (11+10+10) | 176 | $\ge 1,550$ | Category A plates (`human_heart`, `alveolus_gas_exchange`, `nephron_structure`, `human_eye`, `human_brain_reflex`, `meiosis_stages`, `dna_replication`, `chloroplast_mitochondrion`, `flower_anatomy`, `human_skeleton`) + `punnett_grid` + `cladogram` |
| **Batch 11** | FET Accounting | Gr 10–12 | Accounting | 49 (15+17+17) | 457 | $\ge 2,450$ | 2D interactive ledgers (`required`/`given`/`must_be_empty` cells + full Markdown table memos) + `source_document`, `timeline_finance`, `break_even`, `bar_graph` financial indicators |
| **Batch 12** | FET Business Studies | Gr 10–12 | Business Studies | 53 (19+19+15) | 265 | $\ge 2,650$ | `organogram`, `porters_five_forces`, `process_flow`, `supply_demand`, `concept_map` (SWOT/PESTLE matrices) + structured rubric/table schemas |
| **TOTAL** | **All 30 Curriculum Tracks** | **Gr 7–12** | **All 9 Subjects** | **458** | **4,441** | **$\ge 22,971$** | **100% Static Exam Figures + Dual-Capacity Live Companions + SimuLearn** |

---

## 5. Deterministic Generator Architecture for Every Expanded Topic

To keep every generator file `< 2,000` lines (Rule 4), cyclomatic complexity $\le 12$ (Purity/CC standard), and 100% deterministic (` lint_purity.py` exit `0`), each topic expansion will follow the modular package pattern proven in Mathematical Literacy:

1. **Package Layout**:
   - `caps-ai-backend/app/utils/{grade_subject}/{topic_slug}_generator.py` (Entry point exposing `SUBSKILLS: List[str]` of $\ge 50$ semantic snake_case IDs, `DISPATCH_TABLE: Dict[str, Callable[[random.Random], Dict[str, Any]]]`, `get_subskills()`, and `generate(seed, subskill, archetype_index, mode, count, **kwargs)`).
   - Sub-modules split cleanly by curriculum sub-strand (e.g. `{topic_slug}_part1.py`, `{topic_slug}_part2.py`) so no file ever approaches `2,000` lines.
2. **6-Pillar + Diagram + SimuLearn Payload Contract**:
   - Every builder `_arch_<name>(r: random.Random) -> Dict[str, Any]` parameterizes all numbers, South African names/contexts (`sa_naming_engine.py`), and diagram dimensions using `r = random.Random(seed)`.
   - Whenever the archetype tests or references a spatial, geometric, graphical, anatomical, apparatus, or tabular concept (or matches a `>DIAGRAM[...]` / `Figure N.N` block in `curriculum_docs_auto/`), the builder emits a seeded `diagram_spec` (or `table_schema`) whose values vary across seeds `101, 102, 103` and are bound directly to `question_text` and `worked_solution`.
   - Every builder emits structured `canonical_solution.steps` (`from_latex`, `to_latex`, `justification`) or `worked_solution` mark breakdowns (`✓ [1 Mark: Method ...]`) so `SimuLearnPlayer.jsx` plays a step-by-step animated replay for that exact archetype.
3. **Elimination of Synthetic Fallback Shims**:
   - In [`caps-ai-backend/app/services/generator_registry.py`](file:///c:/Users/princ/fundile-tlassistant-vite/caps-ai-backend/app/services/generator_registry.py#L2792-L2799), once all topics expose $\ge 50$ real subskills, remove the legacy `f"{slug}_subskill_{len(discovered_subskills) + 1}"` fallback shim so synthetic subskill padding can never mask an unexpanded generator.

---

## 6. Plan Items & Mechanical Exit Tests (`scripts/verify_plan.py --plan universal_50`)

Per **Rule 31 (Plan Compliance & Evidence-Based Completion Law)**, we will register `--plan universal_50` in [`scripts/verify_plan.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/verify_plan.py) with the following deterministic deliverables (`U50-0` through `U50-12`) and execute them in small batches (1 batch per turn, stopping for owner review after each batch):

| Item ID | Batch | Deliverable | Mechanical Exit Test Command (`Exit Code == 0`) |
| :--- | :---: | :--- | :--- |
| **`U50-0`** | **1** | Update [`reusable_50_archetype_workflow_plan.md`](file:///c:/Users/princ/fundile-tlassistant-vite/reusable_50_archetype_workflow_plan.md), [`.agents/AGENTS.md`](file:///c:/Users/princ/fundile-tlassistant-vite/.agents/AGENTS.md), and `.agents/skills/` (`caps-generator-contract`, `simulearn-authoring`, `flash-remediation-protocol`); add `--plan universal_50` to [`scripts/verify_plan.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/verify_plan.py) | `python scripts/verify_plan.py --plan universal_50 --item U50-0` |
| **`U50-1`** | **1** | Upgrade [`scripts/audit_diagram_description_leak.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/audit_diagram_description_leak.py) (all-archetype iteration) + build [`scripts/run_universal_comprehensive_diagram_audit.py`](file:///c:/Users/princ/fundile-tlassistant-vite/scripts/run_universal_comprehensive_diagram_audit.py) + fix the 68 MathLit subskill routing errors, Gr 9 NS cell micrograph, Gr 12 PS organic structure renderer, Gr 10 Accounting figure leak, [`CommerceAndAccountingAtlasAid.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/visual_aids/CommerceAndAccountingAtlasAid.jsx), and [`SimuLearnPlayer.jsx`](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/simulearn/SimuLearnPlayer.jsx) hybrid diagram+step stage; verify all `REM-0..REM-14` pass across all archetypes in Grades 7–12 | `python scripts/verify_plan.py --plan universal_50 --item U50-1` |
| **`U50-2`** | **2** | **Grade 7 Mathematics** (all 27 topics $\ge 50$ semantic archetypes = $\ge 1,350$ archetypes, 0 diagram leaks, 100% rendered `diagram_spec` & SimuLearn coverage) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 7 --subject "Mathematics" --strict` |
| **`U50-3`** | **3** | **Grade 8 Mathematics** (all 26 topics $\ge 50$ semantic archetypes = $\ge 1,300$ archetypes, 0 diagram leaks, 100% rendered `diagram_spec` & SimuLearn coverage) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 8 --subject "Mathematics" --strict` |
| **`U50-4`** | **4** | **Grade 9 Mathematics** (all 24 topics $\ge 50$ semantic archetypes = $\ge 1,200$ archetypes, 0 diagram leaks, 100% rendered `diagram_spec` & SimuLearn coverage) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 9 --subject "Mathematics" --strict` |
| **`U50-5`** | **5** | **Grades 7–9 Natural Sciences** (all 53 topics $\ge 50$ semantic archetypes = $\ge 2,650$ archetypes, all Senior Phase required diagrams/plates rendered, 0 diagram leaks) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 7 8 9 --subject "Natural Sciences" --strict` |
| **`U50-6`** | **6** | **Grades 7–9 Economic and Management Sciences** (all 40 topics $\ge 50$ semantic archetypes = $\ge 2,000$ archetypes, 2D ledgers + economics graphs + `CommerceAndAccountingAtlasAid`) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 7 8 9 --subject "Economic and Management Sciences" --strict` |
| **`U50-7`** | **7** | **Grades 10–12 Mathematics** (all 37 topics $\ge 50$ semantic archetypes = $\ge 1,850$ archetypes, all 81 `>DIAGRAM` + 25 `Figure` blocks rendered, 0 diagram leaks) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 10 11 12 --subject "Mathematics" --strict` |
| **`U50-8`** | **8** | **Grades 10–12 Technical Mathematics** (all 29 topics $\ge 50$ semantic archetypes = $\ge 1,450$ archetypes, all 70 `>DIAGRAM` blocks rendered, 0 diagram leaks) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 10 11 12 --subject "Technical Mathematics" --strict` |
| **`U50-9`** | **9** | **Grades 10–12 Physical Sciences** (all 53 topics $\ge 50$ semantic archetypes = $\ge 2,650$ archetypes, all 76 `>DIAGRAM` + 157 `Figure` blocks rendered, 0 diagram leaks) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 10 11 12 --subject "Physical Sciences" --strict` |
| **`U50-10`** | **10** | **Grades 10–12 Life Sciences** (all 31 topics $\ge 50$ semantic archetypes = $\ge 1,550$ archetypes, all 460 `Figure` blocks & Heart Standard plates rendered, 0 diagram leaks) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 10 11 12 --subject "Life Sciences" --strict` |
| **`U50-11`** | **11** | **Grades 10–12 Accounting** (all 49 topics $\ge 50$ semantic archetypes = $\ge 2,450$ archetypes, 100% 2D tabular schemas & full Markdown table memos, 0 diagram leaks) | `python scripts/run_universal_comprehensive_diagram_audit.py --grade 10 11 12 --subject "Accounting" --strict` |
| **`U50-12`** | **12** | **Grades 10–12 Business Studies** (all 53 topics $\ge 50$ semantic archetypes = $\ge 2,650$ archetypes) + remove synthetic `_subskill_` fallback shim in `generator_registry.py` + run full holistic gate `npm run test:audit` and regenerate `fundile-architecture.html` | `python scripts/verify_plan.py --plan universal_50 --all && npm run test:audit` |

---

## 7. Ready for Approval

Please review this Master Plan. Once you approve (or click **Proceed**), I will execute **Batch 1 (`U50-0` & `U50-1`)** first—upgrading the workflow/skill docs, fixing the immediate Grades 7–12 full-archetype diagram and Math Lit subskill issues, verifying `REM-0..REM-14` across 100% of archetypes in Grades 7–12, and reporting the `verify_plan.py` table before proceeding batch-by-batch through `U50-2`..`U50-12`.
