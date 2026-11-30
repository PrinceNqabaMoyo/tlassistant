# South African National Curriculum Mark Allocation Doctrine (Grades 7–12)

> **Authoritative Grounding**: Synthesized directly from `curriculum_source_files/` (`1,448` provincial/national examination papers and marking guidelines across Grades 7–12) and `caps-ai-backend/curriculum_docs_auto/` (`476` curriculum topic specifications across all 9 subjects).
>
> **Mechanical Enforcement**: Enforced across all generators, `evaluation_service.py`, `ledgerOfflineGrader.js`, and `authenticDiagnosticBank.js` by `python scripts/audit_mark_allocation_doctrine.py`.

---

## 1. Universal Core Invariants (All 9 Subjects, Grades 7–12)

1. **Zero Linear Mark Inflation**:
   - `question["marks"]` **MUST** equal the exact arithmetic sum of its constituent marking ticks (`sum(cell_marks.values())` for 2D tables, `sum(p["marks"] for p in sub_parts)` for multi-part questions, or `sum(mp["marks"] for mp in marking_schema)`).
   - Never assign `6 marks` to a single direct-entry cell or linearly scale `1/1` cell accuracy up to an arbitrary `declared_marks`.
2. **Three Canonical Mark Types**:
   - **`[A]` Accuracy Mark (`✓`)**: Awarded for an exact direct entry, correct classification, folio/account title, or final numerical accuracy.
   - **`[M]` Method Mark (`✓`)**: Awarded for demonstrating a valid formula, ratio setup, VAT/cost-price fraction, algebraic substitution, or intermediate working step.
   - **`[CA]` Consequential Accuracy / Method-with-Accuracy (`☑`)**: Awarded on column totals, balancing figures, or downstream steps when the learner applies the correct operation to their own earlier figures (provided at least one component is non-extraneous).
3. **South African Numeric & Currency Equivalence**:
   - Both comma decimal separators (`11 500,00`, `R11 500,00`, `12,5%`) and dot decimal separators (`11500.00`, `11500`, `11,500.00`) MUST be accepted equivalently across every numeric input and ledger cell unless rounding precision is explicitly tested.

---

## 2. Subject-Specific Mark Allocation Schedules

### 2.1 Accounting (Grades 10–12) & EMS Financial Literacy (Grades 7–9)

Grounded in `curriculum_source_files/Gr{10,11,12}_Accounting_Exam*.pdf`, `Gr{7,8,9}_EMS_Exam*.pdf`, and `caps-ai-backend/curriculum_docs_auto/Accounting_Gr{10,11,12}/`:

| Cell / Entry Archetype | Standard Marks | Mark Breakdown | Pedagogical Rule |
| :--- | :---: | :--- | :--- |
| **Direct Journal Entry** (`Doc No`, `Day`, `Details`, `Folio`, given `Bank` / `Analysis` posting) | **1 mark** | `1 [A]` (`✓`) | Single transcription or account-identification step with zero multi-step arithmetic. |
| **Accounting Equation Element** (`Account Debited`, `Account Credited`, `+ / -` sign & direct amount on $A = OE + L$) | **1 mark** per cell | `1 [A]` (`✓`) | Typically `3–6 marks` per transaction row across `Account Dr`, `Account Cr`, and `A / OE / L` effect cells. |
| **Single-Step Derived Cell** (e.g., $\text{Output VAT} = \text{Bank} - \text{Sales}$ when both are already visible; simple ledger balance `c/d`) | **1 mark** | `1 [A]` or `1 [CA]` (`✓` / `☑`) | Basic addition/subtraction of two adjacent figures. |
| **Two-Step Calculated Cell** (e.g., VAT extraction $R11\,500 \times \frac{15}{115}$, Cost of Sales $SP \times \frac{100}{100 + \text{mark-up}\%}$, monthly interest $P \times r \times \frac{m}{12}$, UIF $1\%$) | **2 marks** | `1 [M] + 1 [A]` (`✓✓`) | Requires selecting and applying a percentage/fraction formula before posting. Formula MUST appear in `worked_solution`. |
| **Multi-Step Adjustment / Valuation Cell** (e.g., Trade discount + settlement discount; pro-rata mid-year asset disposal depreciation; FIFO/Weighted-Average closing stock; Partnership salary + interest + residual profit share; SARS tax / Retained Income balancing) | **3 marks** (max **4** for 4-step note line) | `2 [M] + 1 [A/CA]` (`✓✓☑`) | Reserved strictly for compound year-end adjustments, Manufacturing overhead allocations, Cash Flow operating/tax notes, or Fixed Asset disposal calculations. |
| **Journal Column Total / Statement Subtotal / Balancing Total** | **1 mark** | `1 [CA]` (`☑`) | Consequential accuracy awarded if learner's column/section entries are summed accurately. |

### 2.2 Mathematics & Technical Mathematics (Grades 7–12)

Grounded in `curriculum_source_files/Gr{7..12}_Mathematics_Exam_*.pdf`, `Gr{10..12}_TechnicalMathematics_Exam_*.pdf`, and `curriculum_docs_auto/Mathematics_Gr*/`:

- **Routine Simplification / Factorisation / Linear Equation**: `2–3 marks` (`1 [M]` expansion/factor pair + `1 [M]` simplification + `1 [A]` final form).
- **Quadratic / Simultaneous / Exponential / Trigonometric Equation**: `3–5 marks` (`1 [M]` standard form / identity + `1 [M]` factorisation / quadratic formula substitution + `1–2 [A]` roots / general solution).
- **Euclidean & Analytical Geometry / Calculus**: `2–6 marks` (`1 [M]` theorem reason / derivative rule + `1–2 [M]` substitution & manipulation + `1 [A]` value).
- **MCQs (Diagnostic / Quick Check)**: `1–2 marks` in Grades 7–9; `2 marks` in Grades 10–12.

### 2.3 Physical Sciences (Grades 10–12) & Natural Sciences (Grades 7–9)

Grounded in `curriculum_source_files/Gr{10..12}_PhysicalSciences_*.pdf`, `Gr{7..9}_NS_Exam*.pdf`, and `curriculum_docs_auto/PhysicalSciences_Gr*/`:

- **Law / Principle Definition**: `2 marks` (`✓✓` — all key relationships present; `0` if inverted proportionality).
- **Standard Formula Calculation** (e.g., $F_{\text{net}} = ma$, $v_f = v_i + a\Delta t$, $n = \frac{m}{M}$, $V = IR$, $pH = -\log[\text{H}_3\text{O}^+]$):
  - `1 mark [M]` Official Data Sheet formula verbatim (no numbers substituted yet),
  - `1–2 marks [M]` Correct SI substitution,
  - `1 mark [A]` Final magnitude **with correct SI unit** (and direction for vectors). Total: `3–5 marks`.
- **Multi-Stage Stoichiometry / Work-Energy / Internal Resistance**: `5–6 marks` (`[M]` + `[CA]` across linked sub-steps).

### 2.4 Mathematical Literacy (Grades 10–12)

Grounded in `curriculum_source_files/Gr{10..12}_MathematicalLiteracy_Exam_*.pdf` and `curriculum_docs_auto/MathematicalLiteracy_Gr*/`:

- **Direct Table / Annexure / Map Reading**: `2 marks` (`1 [M]` locating tier/row + `1 [A]` value).
- **Sliding-Scale Tariff / Tax Threshold / Scale Conversion / Packaging**: `3–5 marks` (`1 [M]` bracket split + `1–2 [M]` rate multiplication + `1 [CA]` VAT/rebate + `1 [A]` rounded Rand/unit).

### 2.5 Life Sciences (Grades 10–12) & Business Studies (Grades 10–12) & EMS Economy/Entrepreneurship (Grades 7–9)

Grounded in `curriculum_source_files/Gr{10..12}_LifeSciences_*.pdf`, `Gr{10..12}_BusinessStudies_*.pdf`, and `curriculum_docs_auto/`:

- **Biological / Business Term Identification or Label Pin**: `1 mark [A]` per label/term.
- **FET Business Studies Fact / Statement (`Outline`, `Explain`, `Discuss`, `Advise`)**: Split-tick `2 marks` (`✓` core fact + `✓` qualification/outcome) per required point (e.g., *"State TWO..."* = `2 × 1 = 2 marks`; *"Explain TWO..."* = `2 × 2 = 4 marks`).
- **Life Sciences Mechanism / Tabulation**: `1 mark` table framing + `2 marks` per paired comparison row (`3–5 marks`), or `1 mark` per sequential physiological cause-effect step (`2–4 marks`).

---

## 3. Official 4-Layer Memorandum Contract for Tabular (`ledger`) Questions

Every Accounting and EMS `ledger` question MUST emit a `worked_solution` containing all four sections:
1. **Layer 1 — Accounting Rule & Double-Entry Effect**: Explicit statement of source document, subsidiary book, General Ledger accounts debited/credited, and $A = OE + L$ impact.
2. **Layer 2 — Step-by-Step Calculations & Formulas**: Explicit working for every cell carrying `>= 1` calculation step (e.g., $\text{Sales} = R11\,500 \times \frac{100}{115} = R10\,000{,}00$).
3. **Layer 3 — Completed Official Marking Table**: Full Markdown table reproducing the question's headers and rows with all required learner entries **bolded** and annotated with tick markers (`✓`, `✓✓`, `☑`).
4. **Layer 4 — Mark Allocation Summary**: Itemized list of `[A]`, `[M]`, and `[CA]` marks summing exactly to `question["marks"]`.
