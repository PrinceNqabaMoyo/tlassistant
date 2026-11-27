# Fundile Hint System Specification (`hint_system_specification.md`)

> **Authoritative Reference for Rule 3 (`AGENTS.md`)**  
> **Scope**: All 458 Curriculum Topics · Grades 7–12 · All 9 Subjects · Standard & Pro Packages  
> **Core Invariant**: 100% deterministic, pre-baked at generation time (`0` LLM calls, `0` runtime token cost), zero final-answer leakage, and gated by progression stage.

---

## 1. Purpose & Pedagogical Goals

A hint system in an adaptive learning platform exists to bridge the gap between what a learner can do **independently** and what they can achieve **with targeted guidance** (Vygotsky’s *Zone of Proximal Development*).

To be optimal for Fundile, the hint engine must satisfy five pedagogical and engineering goals:

1. **Preserve Desirable Difficulty (Prevent "Bottom-Out" Gaming)**:
   Learners must never be able to click a single button upon question load to copy a finished answer. Help is revealed using the **Contingent Shift Principle**—starting with the least intrusive metacognitive nudge and escalating only when the learner remains stuck.
2. **Enforce the Scaffold vs. Practice Progression Boundary**:
   - **Scaffold Mode ($0\% \rightarrow 60\%$)** is for *acquisition*: hints are available upfront in sequential order (`Tier 1 → Tier 2 → Tier 3`) to build mental models.
   - **Practice Mode ($60\% \rightarrow 80\%$)** is for *independent retrieval*: the first attempt is **unassisted**. Only after an incorrect first submission does the workspace offer a **1-Retry Guided Repair** (`Tier 1 → Tier 2` + retry submission) before unlocking the full memorandum and SimuLearn replay.
   - **Diagnostic & Assessment Modes** are for *calibration and certification*: all hints and SimuLearn buttons are 100% locked (`🔒`).
3. **Distinguish Assisted Completion from Independent Mastery**:
   Solving a problem after viewing hints is valuable learning, but it is **not** evidence of unassisted exam readiness. Hint usage is recorded on every submission (`hint_tier_max`), and hint-assisted successes do not count as unassisted successes toward the Practice $\rightarrow$ Assessment ($80\%$) unlock gate.
4. **Modality-Native Guidance (Rule 3)**:
   - **2D Tabular & Ledger Modalities (Accounting, EMS Financial Literacy)** use **Cell-Level Contextual Hints** pinned to each `required` cell, plus table-level 3-tier structural hints.
   - **Quantitative, Analytical, Diagram & Theory Modalities** use **Deterministic 3-Tier Pre-Baked Hints** (`tier_1`, `tier_2`, `tier_3`).
5. **Zero Cost, Zero Latency, Offline-Ready**:
   All hints are deterministically computed inside the Python question generator from the seeded problem parameters (`random.Random(seed)`), serialized into the question payload, and work offline in the PWA/WebAPK with `0 ms` network wait.

---

## 2. The 3-Tier Cognitive Ladder (What Each Tier Must & Must Not Do)

Every question generator across all 9 subjects must emit a `hints` object (or 3-element list mapped to `tier_1`, `tier_2`, `tier_3`) obeying strict information boundaries:

| Tier | Name | Cognitive Role | What It MUST Contain | What It MUST NEVER Contain (Audit Failure) |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | **Location / Metacognitive Nudge** | Orient attention & extract givens | • Which part of the stimulus, diagram pin, table row, or case-study sentence to inspect.<br>• What variables/quantities are given and what target is being asked. | • The governing formula or equation.<br>• Numerical substitutions.<br>• The final answer or correct MCQ option text. |
| **Tier 2** | **Governing Rule / Conceptual Principle** | Supply the law, theorem, or rubric rule | • **Math/Sciences**: The governing formula, theorem reason, or physical law (e.g., $v^2 = u^2 + 2a\Delta x$, or *Exterior angle of $\triangle$ equals sum of interior opposite angles*).<br>• **Accounting/EMS**: The double-entry classification rule (*Dead Clic*, GAAP matching principle, or VAT fraction $\frac{15}{115}$ vs $\frac{15}{100}$).<br>• **Business Studies/Life Sciences**: The defining curriculum criterion that separates the target concept from sister concepts. | • The fully simplified final numeric answer.<br>• Direct instruction to pick an option (*"Select Option B"*). |
| **Tier 3** | **Procedural Setup / Discriminating Step** | Unstick execution while leaving the final step to the learner | • **Quantitative/Calculation**: The **first substitution or setup step** using the seeded numbers (e.g., *"Substitute $P = \text{R}12\,000$, $r = 0{,}08$, $n = 3$ into $A = P(1 + r)^n$ and evaluate"*), stopping **before** the final evaluated number.<br>• **MCQ / Conceptual**: The **contrast & elimination rule** (e.g., *"Eliminate external dispute bodies like the CCMA and punitive disciplinary hearings; choose the option that describes internal onboarding of a newly appointed employee"*). | • **NEVER** state `"Select [exact correct option]"` or repeat the verbatim `correct_answer` string.<br>• **NEVER** dump `question.worked_solution` or `question.explanation`. |

---

## 3. Modality-Specific Hint Contracts (Rule 3)

### 3.1. 2D Ledgers, Journals & Financial Statements (Accounting Gr 10–12, EMS Gr 7–9)
In `LedgerModalityRenderer.jsx`, learners interact with a 2D grid of `given`, `required`, and `must_be_empty` cells.
1. **Cell-Level Hints (`cell.hint` / `cell_hints[row_id][col_id]`)**:
   - Every `required` cell must provide a localized micro-hint when the learner focuses that cell and requests help:
     - **Classification cells (Account / Folio / Details)**: Cue the source document and contra-account relationship (e.g., *"Receipt issued to a debtor settles their account → credit Debtors Control"*).
     - **Numeric amount cells**: State the arithmetic relationship from the transaction stimulus without giving the final computed number (e.g., *"Cost of Sales = Sales ($\text{R}15\,000$) $\times \frac{100}{100 + \text{Markup } 50\%}$"*).
2. **Table-Level 3-Tier Hints**:
   - `tier_1`: Identify which transaction days or adjustments affect this journal/statement section.
   - `tier_2`: State the accounting equation effect ($A = OE + L$) or balancing identity ($\text{Gross Profit} = \text{Sales} - \text{Cost of Sales}$).
   - `tier_3`: Walk through the setup of the anchor row (e.g., reconstructing Cost of Sales before computing Gross Profit).

### 3.2. Mathematics, Technical Mathematics, Mathematical Literacy & Physical Sciences
1. **Multi-Step Symbolic & Numeric Problems**:
   - Derived directly from `solution_graph` / `canonical_solution.steps`:
     - `tier_1`: Identify the given expression/diagram properties and the target variable.
     - `tier_2`: State `solution_graph[0]["rule"]` or governing formula in KaTeX (`$...$`) using South African comma decimals `{,}`.
     - `tier_3`: Show the initial transformation `solution_graph[0]["from"]` $\rightarrow$ `solution_graph[0]["to"]` (first step only, never the terminal step `solution_graph[-1]["to"]`).

### 3.3. Diagram & Pin-Identification Modalities (Life Sciences, Natural Sciences, Geography/Maps)
1. **Visual Feature Anchoring**:
   - `tier_1`: Direct the learner's eye to the visual landmark, position, or arrow direction at the target callout pin (`Part A` / `ref_1`) without naming the structure.
   - `tier_2`: State the biological/physical function performed at that site.
   - `tier_3`: Contrast the target structure with its commonly confused neighbour (e.g., *"Notice the thick muscular wall on the left side pumping blood to the systemic circuit, unlike the thinner right wall"*).

### 3.4. Scenario & Rubric Modalities (Business Studies, EMS Entrepreneurship, Theory Essays)
1. **Case-Study Extraction & Fact-Qualification Structure**:
   - `tier_1`: Point to the cue phrase in the scenario text that signals the business environment, legislation, or strategy.
   - `tier_2`: Define the core curriculum category and its statutory/strategic purpose.
   - `tier_3`: Provide the **Elimination / Contrast criterion** (for MCQs) or the **Fact + Qualification scaffold** (for rubric responses) without dictating the verbatim answer.

---

## 4. State Machine across Progression Modes

```mermaid
stateDiagram-v2
    [*] --> QuestionLoaded

    state "0. Diagnostic & 3. Exam Mode" as ExamDiag {
        Locked: Hints = LOCKED (Hidden)\nSimuLearn = LOCKED (Hidden)\nMemo = Unmounted until Submit
    }

    state "1. Scaffold Mode (0% -> 60%)" as Scaffold {
        S_Idle: Hints Drawer Available\nTier 1 Unlocked | Tier 2 Locked | Tier 3 Locked\nSimuLearn = Available
        S_T1: Tier 1 Viewed (hint_tier_max = 1)\nTier 2 Unlocked | Tier 3 Locked
        S_T2: Tier 2 Viewed (hint_tier_max = 2)\nTier 3 Unlocked
        S_T3: Tier 3 Viewed (hint_tier_max = 3)\nSetup Step Shown (Final Answer Still Hidden)
        S_Submitted: Submitted -> Full Memo & Active SimuLearn Unlocked
        S_Idle --> S_T1: Click Tier 1
        S_T1 --> S_T2: Click Tier 2
        S_T2 --> S_T3: Click Tier 3
        S_Idle --> S_Submitted: Submit Attempt
        S_T1 --> S_Submitted: Submit Attempt
        S_T2 --> S_Submitted: Submit Attempt
        S_T3 --> S_Submitted: Submit Attempt
    }

    state "2. Practice Mode (60% -> 80%)" as Practice {
        P_Attempt1: Attempt 1 (100% Unassisted)\nHints = Locked | SimuLearn = Locked | Memo = Unmounted
        P_Correct1: Correct on Attempt 1 (hint_tier_max = 0)\nCounts as UNASSISTED Mastery -> Unlocks Memo & SimuLearn
        P_Retry: Incorrect on Attempt 1 -> Guided Repair Mode\nUnlocks Tier 1 -> Tier 2 Hint + 1 Retry Attempt\n(Memo & SimuLearn Still Locked)
        P_Submitted2: Attempt 2 Submitted (hint_tier_max = 1 or 2)\nCounts as ASSISTED Completion (Not toward Exam Gate)\nUnlocks Full Memo & SimuLearn
        P_Attempt1 --> P_Correct1: Submit Attempt 1 (Score >= 60%)
        P_Attempt1 --> P_Retry: Submit Attempt 1 (Score < 60%)
        P_Retry --> P_Submitted2: Submit Retry Attempt 2
    }
```

### Mode Summary Table
| Feature | `diagnostic` | `scaffold` ($0\text{--}60\%$) | `practice` ($60\text{--}80\%$) | `assessment` ($\ge 80\%$) |
| :--- | :---: | :---: | :---: | :---: |
| **Hints Before 1st Submit** | 🔒 Locked | ✅ Sequential (`T1 → T2 → T3`) | 🔒 Locked (Unassisted 1st try) | 🔒 Locked |
| **On 1st Wrong Submit** | Advances to next probe | Unlocks Memo + SimuLearn | 🔄 **1 Retry with `T1 → T2` Hint** | Post-Exam Triage queued |
| **SimuLearn Before Submit** | 🔒 Locked | ✅ Available | 🔒 Locked until Submit | 🔒 Locked |
| **SimuLearn After Final Submit** | Debrief only | ✅ Exact Question Replay | ✅ Exact Question Replay | ✅ Post-Exam Triage Replay |
| **Counts Toward Exam Unlock ($80\%$)** | Baseline calibration | Up to $60\%$ Practice gate | **Only when `hint_tier_max == 0` & `attempt_no == 1`** | Certifies topic completion |

---

## 5. Strict UI Fallback Prohibition (Fixing Fact F1)

In [UniversalWorkspace.jsx](file:///c:/Users/princ/fundile-tlassistant-vite/src/components/workspace/UniversalWorkspace.jsx#L778-L782), the frontend previously fell back to `question.explanation` for Tier 2 and `question.worked_solution` for Tier 3 when `question.hints` was missing.
* **Mandatory Rule**: The frontend must **NEVER** fall back to `question.explanation`, `question.worked_solution`, `question.answer`, or `question.correct_answer` inside the pre-submit hints drawer.
* If a generator omits a tier (which fails offline audit **H2**), the UI fallback must be a neutral non-leaking metacognitive prompt (e.g., *"Break the problem into given values, governing rule, and step-by-step substitution"*).

---

## 6. Telemetry & Mastery Gating Schema

Every submission sent from `UniversalWorkspace.jsx` to the grading/progression pipeline and `student_model.record_submission()` must include the `hint_telemetry` metadata block:

```json
{
  "hint_telemetry": {
    "hint_tier_max": 0,
    "tiers_viewed": [],
    "cell_hints_viewed": 0,
    "simulearn_opened_pre_submit": false,
    "attempt_no": 1,
    "time_to_first_hint_ms": null,
    "is_unassisted_success": true
  }
}
```

### Mastery & Progression Rule:
* **`is_unassisted_success`** is `true` if and only if:
  `score / max_score >= 0.60` **AND** `hint_tier_max == 0` **AND** `cell_hints_viewed == 0` **AND** `simulearn_opened_pre_submit == false` **AND** `attempt_no == 1`.
* Crossing the **Practice $\rightarrow$ Exam Unlock ($80\%$)** threshold requires both the topic mastery score $\ge 0.80$ and at least **3 consecutive (or 5 cumulative) `is_unassisted_success == true`** attempts in Practice mode.

---

## 7. Deterministic Audit Invariants (`H1` – `H3`)

The automated audit script (`scripts/audit_23k_quality.py --stage hints`) enforces three mechanical checks across all 458 topics ($\ge 22,900$ archetypes):

1. **`H1` — Zero Final-Answer / Option Spoiler in Hints**:
   - For MCQs: Normalized `tier_1`, `tier_2`, and `tier_3` must **not** contain the prefix `"select "` followed by the correct option, nor have $> 75\%$ non-stopword token overlap with `correct_answer` while having $< 25\%$ overlap with all distractors.
   - For Numeric/Symbolic questions: `tier_1` and `tier_2` must not contain the final answer string; `tier_3` must show setup/intermediate values rather than the terminal answer string alone.
2. **`H2` — 100% Explicit 3-Tier Presence (Zero UI Fallback Reliance)**:
   - Every generated question must emit a valid 3-tier `hints` payload (`tier_1`, `tier_2`, `tier_3`, each $\ge 20$ characters and non-identical to `explanation` or `worked_solution`).
   - Every Accounting/EMS 2D table question must emit cell-level hints or row calculation guidance for its `required` cells.
3. **`H3` — Progressive Distinctness**:
   - `tier_1 != tier_2 != tier_3` (pairwise Jaccard token similarity $< 0.80$).
   - `tier_1` must not contain `=` with substituted answer numbers.
