"""Grade 10 Life Sciences: Introduction to Life Sciences (Subskills 26-50)

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. Introduction to life sciences.md
- South African National Curriculum Statement Standards for Life Sciences Grade 10

Covers:
26_scientific_data_tables
27_line_graph_construction_rules
28_line_graph_reading_and_trends
29_bar_graph_discrete_data
30_histogram_grouped_continuous_data
31_pie_chart_proportional_data
32_comparative_double_line_graphs
33_percentage_increase_calculation
34_percentage_decrease_calculation
35_rate_of_biological_process
36_interpolation_and_extrapolation
37_outliers_and_anomalous_data
38_formulating_valid_conclusions
39_personal_protective_equipment_ppe
40_ghs_hazard_pictograms
41_bunsen_burner_safety_and_flames
42_heating_flammable_liquids_water_bath
43_biological_specimen_handling_and_disposal
44_chemical_spills_and_emergency_response
45_ethical_principles_human_research
46_ethical_principles_animal_research
47_indigenous_knowledge_systems_biology
48_deductive_experimental_audit_rider
49_statistical_measures_biology_data
50_diagnostic_misconception_intro_autopsy
"""

import random
from typing import Dict, Any, List


def _make_q(seed: int, num: str, archetype: str, prompt: str, correct: str, options: List[str],
            diagram_spec: Any = None, tags: List[str] = None, hints: List[str] = None,
            marks: int = 2, worked_solution: str = "", steps: List[str] = None, difficulty: str = "medium") -> Dict[str, Any]:
    return {
        "id": f"ls10_intro_{seed}_{num}",
        "archetype": archetype,
        "subskill": archetype,
        "topic": "Introduction to life sciences",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 5,
        "suggested_duration_mins": 3,
        "modality": "multiple_choice",
        "question_type": "multiple_choice",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags or [],
        "hints": hints or [],
        "marks": marks,
        "total_marks": marks,
        "sample_answer": correct,
        "worked_solution": worked_solution or correct,
        "canonical_solution": correct,
        "solution_steps": steps or [],
        "difficulty": difficulty,
        "mode": "compound",
    }


def _build_26_scientific_data_tables(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rules = [
        {
            "rule": "Units of measurement must appear only in the column or row heading, never inside the individual numerical data cells.",
            "bad_practice": "Writing '15 s', '25 s', '35 s' repeatedly inside every single data cell.",
            "reason": "Writing units inside data cells clutters the table, violates scientific formatting standards, and hampers computational analysis.",
        },
        {
            "rule": "The independent variable must be placed in the first (leftmost) column, and the dependent variable (and its repeated trials) in subsequent columns to the right.",
            "bad_practice": "Placing dependent variable trial readings in the left column and the independent variable randomly in the middle.",
            "reason": "Standard scientific reading convention requires reading the input treatment (independent variable) first before inspecting the responding outcome.",
        },
        {
            "rule": "A clear, descriptive heading must be written above the table stating both the independent and dependent variables (e.g., 'Table showing the effect of temperature on amylase reaction time').",
            "bad_practice": "Leaving the table unlabelled or writing only 'Table 1' or 'Results'.",
            "reason": "Tables must be standalone documents that communicate complete experimental context without requiring external text reference.",
        },
    ]
    r = rng.choice(rules)

    prompt = (
        "A Grade 10 learner records experimental data from an enzyme investigation in a laboratory notebook. "
        "Which of the following describes a mandatory, non-negotiable scientific convention for biological data tables?"
    )
    correct = r["rule"]
    options = [
        correct,
        r["bad_practice"],
        "Data cells must be shaded in bright colours to make high values visually prominent.",
        "Learners should omit column headers entirely and write explanations in freehand footnotes.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="26", archetype="26_scientific_data_tables",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["units_in_data_cells_error", "table_formatting_convention_error"],
        hints=[
            "Recall standard CAPS table formatting criteria.",
            "Units must be placed in the column heading, not repeated in every cell.",
            "Independent variable goes in the first column.",
        ],
        marks=2,
        worked_solution=(
            "1. Formal table formatting rules in Life Sciences:\n"
            f"   - {r['rule']}\n"
            "   - Units belong in the header only (e.g. 'Time (s)').\n"
            f"2. {r['bad_practice']} is an explicit error."
        ),
        steps=[
            "Recall data table presentation rules",
            "Identify prohibition against repeating units in numeric cells",
            "Select standard scientific table convention",
        ],
        difficulty="easy",
    )


def _build_27_line_graph_construction_rules(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    criteria = [
        {
            "aspect": "Axis assignment",
            "correct": "Independent variable on the horizontal x-axis; dependent variable on the vertical y-axis.",
            "distractor": "Dependent variable on the x-axis; independent variable on the y-axis.",
        },
        {
            "aspect": "Axis labelling",
            "correct": "Each axis must be clearly labelled with the variable name and its appropriate SI unit in parentheses (e.g., 'Temperature (°C)').",
            "distractor": "Axes should only be numbered without variable names or units.",
        },
        {
            "aspect": "Scale calibration",
            "correct": "Scales on both axes must be linear, continuous, divided into equal increments (e.g. 2, 4, 6, 8), and occupy more than 50% of the grid.",
            "distractor": "Scale numbers should simply replicate the raw data values directly without equal spacing.",
        },
        {
            "aspect": "Point plotting and line drawing",
            "correct": "Data points must be plotted accurately with small dots enclosed in circles (⊙) or neat crosses (×), joined by a smooth best-fit curve or ruled lines.",
            "distractor": "Points should be shaded as large thick circles and connected with freehand zig-zag sketches.",
        },
    ]
    c = rng.choice(criteria)

    prompt = (
        f"When constructing a **line graph** from continuous biological experimental data, "
        f"what is the required scientific standard regarding **{c['aspect']}**?"
    )
    correct = c["correct"]
    options = [
        correct,
        c["distractor"],
        "Coordinates should be marked on unlined plain paper without an underlying grid.",
        "Descriptive titles must be omitted to save space on the page.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="27", archetype="27_line_graph_construction_rules",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["swapping_axes_on_line_graphs", "unequal_scale_increments"],
        hints=[
            "Remember: x-axis = independent variable, y-axis = dependent variable.",
            "Scales must be uniform and linear.",
            f"Consider the specific rule for {c['aspect']}.",
        ],
        marks=2,
        worked_solution=(
            f"1. Standard criteria for line graphs: {c['correct']}\n"
            f"2. {c['distractor']} violates core plotting rubrics."
        ),
        steps=[
            f"Identify line graph criterion: {c['aspect']}",
            "Select authoritative CAPS graphing rubric standard",
        ],
        difficulty="easy",
    )


def _build_28_line_graph_reading_and_trends(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Plant height over days
    rates = rng.choice([
        {"t_opt": 37, "act_opt": 85, "name": "human salivary amylase", "substrate": "starch"},
        {"t_opt": 40, "act_opt": 92, "name": "potato catalase", "substrate": "hydrogen peroxide"},
        {"t_opt": 35, "act_opt": 78, "name": "yeast invertase", "substrate": "sucrose"},
    ])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 260" width="100%" height="260">
  <!-- seed:{seed} -->
  <rect width="480" height="260" fill="#f8fafc" rx="8"/>
  <text x="240" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Effect of Temperature on {rates['name'].title()} Activity</text>
  
  <!-- Axes -->
  <line x1="60" y1="210" x2="430" y2="210" stroke="#334155" stroke-width="2"/>
  <line x1="60" y1="210" x2="60" y2="40" stroke="#334155" stroke-width="2"/>
  
  <!-- Labels -->
  <text x="245" y="245" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b">Temperature (°C)</text>
  <text x="20" y="125" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b" transform="rotate(-90 20 125)">Reaction Rate (%)</text>

  <!-- Axis markings -->
  <text x="60" y="224" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#64748b">0</text>
  <text x="130" y="224" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#64748b">20</text>
  <text x="200" y="224" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#64748b">30</text>
  <text x="270" y="224" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#64748b">{rates['t_opt']}</text>
  <text x="340" y="224" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#64748b">50</text>
  <text x="410" y="224" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#64748b">60</text>

  <!-- Curve -->
  <path d="M 60,205 Q 180,180 270,60 Q 320,80 370,210" fill="none" stroke="#2563eb" stroke-width="3"/>
  <circle cx="270" cy="60" r="4" fill="#dc2626"/>
  <line x1="270" y1="60" x2="270" y2="210" stroke="#dc2626" stroke-width="1" stroke-dasharray="3 3"/>
  <text x="270" y="50" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#dc2626">Optimum: {rates['t_opt']} °C ({rates['act_opt']}%)</text>
</svg>'''

    prompt = (
        f"Refer to the accompanying line graph depicting the relationship between temperature and reaction rate for **{rates['name']}**.\n\n"
        f"Describe the biological trend shown by the graph from **0 °C to 60 °C**, and identify the **optimum temperature**."
    )
    correct = (
        f"As temperature increases from 0 °C to {rates['t_opt']} °C, enzyme activity increases rapidly due to increased kinetic energy and collision frequency between enzyme and substrate. "
        f"Activity peaks at the optimum temperature of {rates['t_opt']} °C (reaching {rates['act_opt']}%). Beyond {rates['t_opt']} °C, activity sharply declines to 0% as excessive thermal agitation denatures the enzyme active site."
    )
    options = [
        correct,
        f"Reaction rate increases continuously and infinitely from 0 °C to 60 °C because thermal energy permanently stabilizes enzyme active sites.",
        f"Optimum temperature is 60 °C, where the enzyme achieves its maximum rate of 100%.",
        f"The enzyme is completely denatured at 0 °C and permanently revived at 50 °C.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="28", archetype="28_line_graph_reading_and_trends",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["misinterpreting_graph_trend", "confusing_optimum_with_maximum_scale"],
        hints=[
            "Trace the curve from left to right.",
            f"Note the peak at {rates['t_opt']} °C.",
            "Explain the kinetic increase before the peak and thermal denaturation after the peak.",
        ],
        marks=3,
        worked_solution=(
            f"1. 0 °C to {rates['t_opt']} °C: kinetic energy increases collisions between enzyme active sites and substrate molecules.\n"
            f"2. Peak ({rates['t_opt']} °C): optimum rate of {rates['act_opt']}%.\n"
            f"3. Above {rates['t_opt']} °C: hydrogen bonds breaking alters tertiary structure, denaturing active sites and causing rapid loss of activity."
        ),
        steps=[
            "Identify kinetic increase phase below optimum",
            f"Read optimum temperature coordinate: {rates['t_opt']} °C",
            "Identify denaturation collapse phase above optimum",
        ],
        difficulty="medium",
    )


def _build_29_bar_graph_discrete_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    categories = [
        {"cat": "Walking", "val": 35},
        {"cat": "Bicycle", "val": 15},
        {"cat": "Bus", "val": 45},
        {"cat": "Taxi", "val": 60},
        {"cat": "Car", "val": 25},
    ]
    total_learners = sum(c["val"] for c in categories)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 240" width="100%" height="240">
  <!-- seed:{seed} -->
  <rect width="460" height="240" fill="#f8fafc" rx="8"/>
  <text x="230" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Mode of Transport Used by Grade 10 Learners (n={total_learners})</text>
  
  <!-- Y-axis -->
  <line x1="50" y1="200" x2="420" y2="200" stroke="#334155" stroke-width="1.5"/>
  <line x1="50" y1="200" x2="50" y2="40" stroke="#334155" stroke-width="1.5"/>
  <text x="18" y="120" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#1e293b" transform="rotate(-90 18 120)">Number of Learners</text>

  <!-- Bars -->
  <rect x="70" y="112" width="45" height="88" fill="#38bdf8"/>
  <text x="92" y="215" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e293b">Walk (35)</text>

  <rect x="140" y="162" width="45" height="38" fill="#38bdf8"/>
  <text x="162" y="215" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e293b">Bike (15)</text>

  <rect x="210" y="87" width="45" height="113" fill="#38bdf8"/>
  <text x="232" y="215" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e293b">Bus (45)</text>

  <rect x="280" y="50" width="45" height="150" fill="#38bdf8"/>
  <text x="302" y="215" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e293b">Taxi (60)</text>

  <rect x="350" y="137" width="45" height="63" fill="#38bdf8"/>
  <text x="372" y="215" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#1e293b">Car (25)</text>
</svg>'''

    prompt = (
        f"A biological survey records the primary mode of transport (Walk, Bike, Bus, Taxi, Car) used by Grade 10 learners, "
        f"as illustrated in the accompanying vector bar graph.\n\n"
        f"1. Why is a **bar graph** (with distinct spaces between bars) the correct graphical format for these discrete categories rather than a histogram?\n"
        f"2. Which mode of transport (Walk, Bike, Bus, Taxi, or Car) represents the **modal category**?"
    )
    correct = (
        "1. Bar graphs are used because 'Mode of Transport' is a discrete, categorical (qualitative) variable with separate, non-continuous classes. "
        "2. The modal category is Taxi (60 learners)."
    )
    options = [
        correct,
        "1. Bar graphs are used because time is continuous; 2. Modal category is Bicycle (15 learners).",
        "1. Histograms should have been used because transport is measured in kilograms; 2. Modal category is Car.",
        "1. Line graphs must always replace bar graphs in Life Sciences; 2. Modal category is Walking.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="29", archetype="29_bar_graph_discrete_data",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["confusing_bar_graph_with_histogram", "misunderstanding_discrete_variables"],
        hints=[
            "Bar graphs are used for discrete categories with separate bars.",
            "Histograms are used for continuous data with touching bars.",
            "The modal category is the one with the highest frequency.",
        ],
        marks=2,
        worked_solution=(
            "1. Discrete categories (walking, bike, bus, taxi, car) have no intermediate values, requiring separate bars with spaces.\n"
            "2. Highest bar: Taxi (60 learners), representing the mode."
        ),
        steps=[
            "Recognize categorical nature of transport mode",
            "State rule: separate bars with spaces for discrete categories",
            "Identify mode from tallest bar (Taxi = 60)",
        ],
        difficulty="easy",
    )


def _build_30_histogram_grouped_continuous_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bins = [
        {"range": "40–49%", "count": 4},
        {"range": "50–59%", "count": 9},
        {"range": "60–69%", "count": 18},
        {"range": "70–79%", "count": 12},
        {"range": "80–89%", "count": 7},
    ]
    total_n = sum(b["count"] for b in bins)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 230" width="100%" height="230">
  <!-- seed:{seed} -->
  <rect width="460" height="230" fill="#f8fafc" rx="8"/>
  <text x="230" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Histogram: Test Score Distribution (n={total_n})</text>
  
  <!-- Axes -->
  <line x1="60" y1="180" x2="410" y2="180" stroke="#334155" stroke-width="1.5"/>
  <line x1="60" y1="180" x2="60" y2="40" stroke="#334155" stroke-width="1.5"/>
  <text x="235" y="215" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b">Test Score Range (%)</text>
  <text x="22" y="110" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#1e293b" transform="rotate(-90 22 110)">Frequency</text>

  <!-- Touching Bars (Histogram) -->
  <rect x="60" y="152" width="60" height="28" fill="#a78bfa" stroke="#6d28d9"/>
  <rect x="120" y="117" width="60" height="63" fill="#a78bfa" stroke="#6d28d9"/>
  <rect x="180" y="54" width="60" height="126" fill="#a78bfa" stroke="#6d28d9"/>
  <rect x="240" y="96" width="60" height="84" fill="#a78bfa" stroke="#6d28d9"/>
  <rect x="300" y="131" width="60" height="49" fill="#a78bfa" stroke="#6d28d9"/>

  <text x="90" y="195" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#334155">40-49</text>
  <text x="150" y="195" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#334155">50-59</text>
  <text x="210" y="195" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#334155">60-69</text>
  <text x="270" y="195" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#334155">70-79</text>
  <text x="330" y="195" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#334155">80-89</text>
</svg>'''

    prompt = (
        "Consider the accompanying vector histogram depicting the test score distribution of a Grade 10 Life Sciences cohort.\n\n"
        "What defines the essential graphical structure of a **histogram**, and why do the vertical bars touch without gaps?"
    )
    correct = (
        "Histograms depict continuous quantitative data grouped into class intervals. The bars touch without gaps because the intervals "
        "form a continuous numeric scale along the horizontal axis, indicating that data flow seamlessly from one class boundary to the next."
    )
    options = [
        correct,
        "Histograms represent discrete qualitative categories; bars touch simply to save ink during exam printing.",
        "Bars touch because the teacher forgot to add spaces between categories.",
        "Histograms are identical to bar charts and spaces can be inserted anywhere at the learner's preference.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="30", archetype="30_histogram_grouped_continuous_data",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["confusing_histogram_and_bar_graph", "gaps_in_histograms_error"],
        hints=[
            "Histograms are used for continuous data divided into equal intervals.",
            "Because the scale is continuous, there are no empty gaps between bars.",
        ],
        marks=2,
        worked_solution=(
            "1. Continuous quantitative variable: test score percentages grouped in intervals (40-49, 50-59, etc.).\n"
            "2. Structural invariant: Bars touch without gaps to show numerical continuity along the x-axis."
        ),
        steps=[
            "Identify continuous nature of grouped numeric data",
            "Explain touching bars as representation of continuous scale boundaries",
        ],
        difficulty="medium",
    )


def _build_31_pie_chart_proportional_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Blood group proportions in a population
    # Say total = 200 learners: O = 90 (45%), A = 80 (40%), B = 20 (10%), AB = 10 (5%)
    n_total = 200
    n_o = 90
    pct_o = (n_o / n_total) * 100
    deg_o = (n_o / n_total) * 360

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 220" width="100%" height="220">
  <!-- seed:{seed} -->
  <rect width="420" height="220" fill="#f8fafc" rx="8"/>
  <text x="210" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">ABO Blood Group Frequency (n={n_total})</text>
  
  <g transform="translate(130, 115)">
    <!-- Pie slices -->
    <!-- O: 45% (162 deg) -->
    <path d="M 0,0 L 75,0 A 75,75 0 0,1 -68,32 Z" fill="#ef4444"/>
    <!-- A: 40% (144 deg) -->
    <path d="M 0,0 L -68,32 A 75,75 0 0,1 -23,-71 Z" fill="#3b82f6"/>
    <!-- B: 10% (36 deg) -->
    <path d="M 0,0 L -23,-71 A 75,75 0 0,1 23,-71 Z" fill="#10b981"/>
    <!-- AB: 5% (18 deg) -->
    <path d="M 0,0 L 23,-71 A 75,75 0 0,1 75,0 Z" fill="#f59e0b"/>
  </g>

  <!-- Legend -->
  <g transform="translate(250, 60)">
    <rect x="0" y="0" width="12" height="12" fill="#ef4444"/><text x="18" y="10" font-family="sans-serif" font-size="11" fill="#1e293b">Group O: {n_o} ({pct_o:g}%)</text>
    <rect x="0" y="25" width="12" height="12" fill="#3b82f6"/><text x="18" y="35" font-family="sans-serif" font-size="11" fill="#1e293b">Group A: 80 (40%)</text>
    <rect x="0" y="50" width="12" height="12" fill="#10b981"/><text x="18" y="60" font-family="sans-serif" font-size="11" fill="#1e293b">Group B: 20 (10%)</text>
    <rect x="0" y="75" width="12" height="12" fill="#f59e0b"/><text x="18" y="85" font-family="sans-serif" font-size="11" fill="#1e293b">Group AB: 10 (5%)</text>
  </g>
</svg>'''

    prompt = (
        f"In a sample of **{n_total} learners**, **{n_o} learners** have blood group O.\n\n"
        f"To represent this category accurately in a **pie chart**, calculate:\n"
        f"1. The **percentage (%)** of learners with blood group O.\n"
        f"2. The exact **sector angle in degrees (°)** required to draw the slice on paper with a protractor."
    )
    correct = (
        f"1. Percentage = {pct_o:g}% "
        f"($\\frac{{{n_o}}}{{{n_total}}} \\times 100 = {pct_o:g}\\%$); "
        f"2. Sector Angle = {deg_o:g}° "
        f"($\\frac{{{n_o}}}{{{n_total}}} \\times 360^\\circ = {deg_o:g}^\\circ$)."
    )
    options = [
        correct,
        f"1. Percentage = {pct_o:g}%; 2. Sector Angle = {pct_o:g}° (Substituted percentage directly as angle)",
        f"1. Percentage = {n_o}%; 2. Sector Angle = {n_o * 2}° (Assumed total was 100)",
        f"1. Percentage = 25%; 2. Sector Angle = 90° (Guessed a right angle)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="31", archetype="31_pie_chart_proportional_data",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["pie_chart_degree_calculation_error", "confusing_percentage_with_angle"],
        hints=[
            f"Percentage = (Part / Whole) × 100 = ({n_o} / {n_total}) × 100.",
            f"Angle = (Part / Whole) × 360° = ({n_o} / {n_total}) × 360°.",
            f"Or: ({pct_o:g} / 100) × 360° = {deg_o:g}°.",
        ],
        marks=3,
        worked_solution=(
            f"1. Percentage = ({n_o} / {n_total}) × 100 = {pct_o:g}%\n"
            f"2. A full circle contains 360°.\n"
            f"3. Sector Angle = ({n_o} / {n_total}) × 360° = {deg_o:g}°."
        ),
        steps=[
            f"Calculate percentage: ({n_o}/{n_total}) × 100 = {pct_o:g}%",
            f"Calculate sector angle: ({n_o}/{n_total}) × 360 = {deg_o:g}°",
        ],
        difficulty="medium",
    )


def _build_32_comparative_double_line_graphs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 240" width="100%" height="240">
  <!-- seed:{seed} -->
  <rect width="480" height="240" fill="#f8fafc" rx="8"/>
  <text x="240" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Average Height of Boys vs Girls (Age 10–18 Years)</text>
  
  <!-- Axes -->
  <line x1="60" y1="190" x2="430" y2="190" stroke="#334155" stroke-width="1.5"/>
  <line x1="60" y1="190" x2="60" y2="40" stroke="#334155" stroke-width="1.5"/>
  <text x="245" y="225" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e293b">Age (Years)</text>
  <text x="20" y="115" text-anchor="middle" font-family="sans-serif" font-size="10" fill="#1e293b" transform="rotate(-90 20 115)">Average Height (cm)</text>

  <!-- Boys line (Blue) -->
  <path d="M 80,170 L 140,150 L 200,130 L 260,95 L 340,65 L 410,50" fill="none" stroke="#2563eb" stroke-width="2.5"/>
  <!-- Girls line (Pink/Purple) -->
  <path d="M 80,168 L 140,145 L 200,118 L 260,105 L 340,95 L 410,90" fill="none" stroke="#ec4899" stroke-width="2.5" stroke-dasharray="4 3"/>

  <!-- Legend -->
  <line x1="280" y1="140" x2="310" y2="140" stroke="#2563eb" stroke-width="2.5"/>
  <text x="315" y="144" font-family="sans-serif" font-size="10" fill="#1e293b">Boys</text>
  <line x1="280" y1="158" x2="310" y2="158" stroke="#ec4899" stroke-width="2.5" stroke-dasharray="4 3"/>
  <text x="315" y="162" font-family="sans-serif" font-size="10" fill="#1e293b">Girls</text>
</svg>'''

    prompt = (
        "Refer to the comparative double line graph illustrating the average height of boys and girls between ages 10 and 18 years.\n\n"
        "At what approximate age interval do **girls temporarily exceed boys in average height**, and what hormonal/biological developmental factor explains this growth crossover?"
    )
    correct = (
        "Between ages 11 and 13 years. This crossover occurs because the female adolescent pubertal growth spurt begins approximately "
        "one to two years earlier than the male growth spurt, driven by earlier increases in oestrogen and growth hormone secretion."
    )
    options = [
        correct,
        "Between ages 16 and 18 years, because males stop growing completely after age 15.",
        "Girls are taller than boys across every age from birth to adulthood because females carry two X chromosomes.",
        "There is zero crossover; boys are taller than girls at all points on the graph.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="32", archetype="32_comparative_double_line_graphs",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["reading_comparative_line_graphs", "growth_spurt_biological_timing"],
        hints=[
            "Observe where the dashed pink line rises above the solid blue line.",
            "Notice the intersection point around age 11–13.",
            "Recall that the female adolescent growth spurt occurs earlier than the male growth spurt.",
        ],
        marks=2,
        worked_solution=(
            "1. Graph interpretation: Between ages 11 and 13, the girls' curve sits above the boys' curve.\n"
            "2. Biological basis: Adolescent growth spurt initiates earlier in females (~10–11 yrs) than males (~12–13 yrs)."
        ),
        steps=[
            "Locate intersection coordinates on double line graph",
            "Identify age range where female trajectory exceeds male trajectory (11–13 yrs)",
            "Correlate with earlier onset of female pubertal growth spurt",
        ],
        difficulty="medium",
    )


def _build_33_percentage_increase_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    initial = rng.choice([20, 25, 40, 50])
    final = rng.choice([35, 45, 68, 75])
    diff = final - initial
    pct_inc = round((diff / initial) * 100, 1)

    prompt = (
        f"In an experiment measuring yeast cellular respiration, the volume of carbon dioxide released increased from "
        f"**{initial} cm³** at 20 °C to **{final} cm³** at 30 °C.\n\n"
        f"Calculate the **percentage increase** in carbon dioxide production.\n"
        f"Formula: $\\text{{Percentage Increase}} = \\frac{{\\text{{Final Value}} - \\text{{Initial Value}}}}{{\\text{{Initial Value}}}} \\times 100$."
    )
    correct = (
        f"{pct_inc:g}% "
        f"($\\frac{{{final} - {initial}}}{{{initial}}} \\times 100 = \\frac{{{diff}}}{{{initial}}} \\times 100 = {pct_inc:g}\\%$)"
    )
    distractor_div_final = round((diff / final) * 100, 1)
    options = [
        correct,
        f"{distractor_div_final:g}% (Divided by final value instead of initial value)",
        f"{diff}% (Subtracted values but omitted dividing by initial)",
        f"{pct_inc / 10:g}% (Divided by 10 instead of 100)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="33", archetype="33_percentage_increase_calculation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["dividing_by_final_value_in_percentage_change", "percentage_increase_arithmetic_error"],
        hints=[
            "Always divide the difference by the ORIGINAL (initial) value, not the final value.",
            f"Difference = {final} - {initial} = {diff}.",
            f"Percentage Increase = ({diff} / {initial}) × 100.",
        ],
        marks=2,
        worked_solution=(
            f"1. Absolute increase: {final} - {initial} = {diff} cm³\n"
            f"2. Relative fraction: {diff} / {initial} = {diff / initial:.4f}\n"
            f"3. Multiply by 100: {pct_inc:g}%"
        ),
        steps=[
            f"Calculate increase: {final} - {initial} = {diff}",
            f"Divide by initial: {diff} / {initial}",
            f"Multiply by 100: {pct_inc:g}%",
        ],
        difficulty="easy",
    )


def _build_34_percentage_decrease_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    initial = rng.choice([80, 100, 120, 150])
    final = rng.choice([48, 65, 72, 90])
    diff = initial - final
    pct_dec = round((diff / initial) * 100, 1)

    prompt = (
        f"A potato cylinder immersed in a concentrated salt solution decreased in mass from an initial mass of "
        f"**{initial} g** to a final mass of **{final} g** due to water loss by osmosis.\n\n"
        f"Calculate the **percentage decrease** in potato mass.\n"
        f"Formula: $\\text{{Percentage Decrease}} = \\frac{{\\text{{Initial Value}} - \\text{{Final Value}}}}{{\\text{{Initial Value}}}} \\times 100$."
    )
    correct = (
        f"{pct_dec:g}% "
        f"($\\frac{{{initial} - {final}}}{{{initial}}} \\times 100 = \\frac{{{diff}}}{{{initial}}} \\times 100 = {pct_dec:g}\\%$)"
    )
    distractor_div_final = round((diff / final) * 100, 1)
    options = [
        correct,
        f"{distractor_div_final:g}% (Divided by final mass instead of initial mass)",
        f"{diff}% (Reported raw mass loss without percentage calculation)",
        f"{100 - pct_dec:g}% (Calculated percentage remaining rather than percentage decrease)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="34", archetype="34_percentage_decrease_calculation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["dividing_by_final_value_in_percentage_change", "calculating_remaining_instead_of_lost"],
        hints=[
            "Find the mass lost: Initial - Final.",
            "Divide by the INITIAL mass.",
            f"({diff} / {initial}) × 100 = {pct_dec:g}%.",
        ],
        marks=2,
        worked_solution=(
            f"1. Mass decrease: {initial} - {final} = {diff} g\n"
            f"2. Fraction of initial: {diff} / {initial}\n"
            f"3. Multiply by 100: {pct_dec:g}%"
        ),
        steps=[
            f"Calculate mass decrease: {initial} - {final} = {diff} g",
            f"Divide by initial mass: {diff} / {initial}",
            f"Multiply by 100: {pct_dec:g}%",
        ],
        difficulty="easy",
    )


def _build_35_rate_of_biological_process(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    vol = rng.choice([15, 24, 36, 48])
    mins = rng.choice([3, 4, 6, 8])
    rate = vol / mins

    prompt = (
        f"During an investigation on photosynthesis, an Elodea shoot collected **{vol} cm³ of oxygen gas** "
        f"over an incubation period of **{mins} minutes** in a micro-burette.\n\n"
        f"Calculate the **rate of photosynthesis** in **cm³ of oxygen per minute (cm³/min)**.\n"
        f"Formula: $\\text{{Rate}} = \\frac{{\\Delta y}}{{\\Delta x}} = \\frac{{\\text{{Volume of Gas Collected}}}}{{\\text{{Time in Minutes}}}}$."
    )
    correct = f"{rate:g} cm³/min (${vol} \\div {mins} = {rate:g}\\text{{ cm}}^3/\\text{{min}}$)"
    distractor_mult = vol * mins
    options = [
        correct,
        f"{distractor_mult} cm³/min (Multiplied volume by time instead of dividing)",
        f"{mins / vol:.2f} cm³/min (Inverted formula: divided time by volume)",
        f"{rate * 60:g} cm³/min (Converted minutes to seconds incorrectly)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="35", archetype="35_rate_of_biological_process",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["inverting_rate_formula", "multiplying_instead_of_dividing_for_rate"],
        hints=[
            "Rate = Quantity produced / Time taken.",
            f"Divide {vol} cm³ by {mins} minutes.",
        ],
        marks=2,
        worked_solution=(
            f"1. Rate formula: Volume / Time\n"
            f"2. Calculation: {vol} cm³ / {mins} min = {rate:g} cm³/min\n"
            "3. Oxygen is produced at a steady rate of {rate:g} cm³ every minute."
        ),
        steps=[
            "State rate formula: Volume / Time",
            f"Substitute values: {vol} / {mins}",
            f"Calculate rate: {rate:g} cm³/min",
        ],
        difficulty="easy",
    )


def _build_36_interpolation_and_extrapolation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In a seed germination trial, learners measured shoot height at temperatures of 15 °C, 20 °C, 25 °C, and 30 °C. "
        "A student used the temperature data points to estimate shoot growth at **22 °C**, and then projected the shoot growth at **65 °C**.\n\n"
        "1. Which estimation represents **interpolation** and which represents **extrapolation**?\n"
        "2. Why is extrapolating biological data to 65 °C scientifically unreliable?"
    )
    correct = (
        "Estimating at 22 °C is interpolation (estimating within the range of experimentally tested data points); "
        "projecting at 65 °C is extrapolation (projecting beyond tested boundaries). Extrapolation to 65 °C is unreliable "
        "because high temperatures cause enzyme denaturation and thermal death, destroying the biological trend."
    )
    options = [
        correct,
        "Estimating at 22 °C is extrapolation; projecting at 65 °C is interpolation. Both are 100% accurate because biological data sets are linear.",
        "Both estimations are interpolation because both use numbers.",
        "Extrapolation to 65 °C is perfectly reliable because plant cells grow faster the hotter they become.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="36", archetype="36_interpolation_and_extrapolation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["confusing_interpolation_and_extrapolation", "unwarranted_extrapolation_fallacy"],
        hints=[
            "Inter = within (inside measured data range).",
            "Extra = outside (beyond tested boundaries).",
            "Living systems encounter catastrophic denaturation at extreme temperatures.",
        ],
        marks=2,
        worked_solution=(
            "1. 22 °C lies between 15 °C and 30 °C -> Interpolation.\n"
            "2. 65 °C lies far beyond 30 °C -> Extrapolation.\n"
            "3. Unreliable: biological kinetics do not remain linear; enzymes denature, killing the organism."
        ),
        steps=[
            "Distinguish interpolation (internal) from extrapolation (external)",
            "Identify biological pitfall: thermal denaturation breaks physical trends at extreme temperatures",
        ],
        difficulty="medium",
    )


def _build_37_outliers_and_anomalous_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # 5 trials: 4 consistent, 1 obvious anomaly
    t1 = rng.choice([24, 25, 26])
    t2 = t1 + rng.choice([-1, 0, 1])
    t3 = 78  # obvious anomalous outlier!
    t4 = t1 + rng.choice([-1, 1])
    t5 = t1 + rng.choice([0, 1])

    valid_trials = [t1, t2, t4, t5]
    mean_correct = round(sum(valid_trials) / len(valid_trials), 1)
    mean_all = round((sum(valid_trials) + t3) / 5.0, 1)

    prompt = (
        f"A learner records the time taken (seconds) for an enzyme reaction across 5 identical replicate trials:\n"
        f"Trial 1: {t1} s | Trial 2: {t2} s | Trial 3: {t3} s | Trial 4: {t4} s | Trial 5: {t5} s.\n\n"
        f"Identify the **anomalous result (outlier)**, explain how it should be handled when calculating the mean, "
        f"and state the **scientifically corrected mean reaction time**."
    )
    correct = (
        f"Anomalous result: Trial 3 ({t3} s). It must be excluded from the average calculation because it reflects an obvious experimental error. "
        f"Corrected mean = {mean_correct:g} s "
        f"($\\frac{{{t1} + {t2} + {t4} + {t5}}}{{4}} = \\frac{{{sum(valid_trials)}}}{{4}} = {mean_correct:g}\\text{{ s}}$)."
    )
    options = [
        correct,
        f"Anomalous result: None; all data must be included. Uncorrected mean = {mean_all:g} s.",
        f"Anomalous result: Trial 1 ({t1} s). Corrected mean = {t3} s.",
        "Anomalous result: Trial 3. The entire experiment must be discarded and replaced with computer predictions.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="37", archetype="37_outliers_and_anomalous_data",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["including_outliers_in_average", "failing_to_detect_anomalous_readings"],
        hints=[
            f"Notice that Trial 3 ({t3} s) is wildly different from the other ~{t1} s readings.",
            "Anomalies must be excluded before calculating the true mean.",
            f"Average the 4 valid trials: ({t1} + {t2} + {t4} + {t5}) / 4.",
        ],
        marks=2,
        worked_solution=(
            f"1. Outlier detection: Trial 3 ({t3} s) deviates enormously from the cluster (~{t1} s).\n"
            f"2. Methodological rule: Exclude anomalous outliers to prevent skewing the central tendency.\n"
            f"3. Sum of valid replicates: {sum(valid_trials)}\n"
            f"4. Corrected mean: {sum(valid_trials)} / 4 = {mean_correct:g} s."
        ),
        steps=[
            f"Identify outlier: Trial 3 ({t3} s)",
            "Discard outlier from dataset",
            f"Calculate mean of valid trials: {sum(valid_trials)} / 4 = {mean_correct:g} s",
        ],
        difficulty="medium",
    )


def _build_38_formulating_valid_conclusions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "aim": "To determine the effect of soil pH on the germination percentage of maize seeds.",
            "data": "Germination was 12% at pH 4, 45% at pH 5, 88% at pH 6.5, 92% at pH 7, and 30% at pH 9.",
            "valid_conclusion": "Maize seed germination is highest in neutral to slightly acidic soils (optimum pH 6.5–7.0) and decreases significantly in strongly acidic or alkaline soils.",
            "bad_conclusion_1": "Maize is a delicious cereal crop enjoyed by millions of South Africans.",
            "bad_conclusion_2": "All plant species on Earth require a pH of exactly 7 to germinate.",
        },
        {
            "aim": "To investigate the effect of light intensity on the rate of transpiration in bean plants.",
            "data": "Transpiration was 2 mm/h in darkness, 8 mm/h under 100 W lamp, and 16 mm/h under 200 W lamp.",
            "valid_conclusion": "Increasing light intensity causes an increase in the rate of transpiration in bean plants.",
            "bad_conclusion_1": "Transpiration was measured in millimeters using a potometer.",
            "bad_conclusion_2": "Bean plants produce high levels of protein in their pods.",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"Consider an investigation with the following parameters:\n\n"
        f"**Aim:** {sc['aim']}\n"
        f"**Results:** {sc['data']}\n\n"
        f"Which statement represents a scientifically valid **conclusion** for this investigation?"
    )
    correct = sc["valid_conclusion"]
    options = [
        correct,
        sc["bad_conclusion_1"],
        sc["bad_conclusion_2"],
        "The hypothesis is proven to be a permanent universal law of nature.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="38", archetype="38_formulating_valid_conclusions",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["conclusion_not_addressing_aim", "overgeneralization_in_conclusions"],
        hints=[
            "A conclusion must directly answer the original aim or hypothesis.",
            "It must be based solely on the experimental data collected.",
            "Avoid irrelevant opinions or wild overgeneralizations.",
        ],
        marks=2,
        worked_solution=(
            f"1. The conclusion must directly link the independent variable to the dependent variable: {sc['valid_conclusion']}\n"
            "2. General opinions, procedural summaries, or sweeping overgeneralizations are scientifically invalid."
        ),
        steps=[
            f"Review experimental aim: {sc['aim']}",
            f"Inspect data trend: {sc['data']}",
            "Select conclusion answering aim with empirical evidence",
        ],
        difficulty="easy",
    )


def _build_39_personal_protective_equipment_ppe(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    protocols = [
        {
            "hazard": "handling concentrated hydrochloric acid and sodium hydroxide during biochemical food tests",
            "ppe": "Safety goggles/glasses, chemical-resistant nitrile gloves, buttoned lab coat, and closed-toe leather shoes",
            "danger": "Corrosive chemicals can cause permanent ocular blindness from splashes and severe chemical skin burns.",
        },
        {
            "hazard": "dissecting a mammalian sheep heart using scalpels and dissecting needles",
            "ppe": "Protective disposable gloves, lab coat, safety goggles, and cutting away from one's body on a stable dissection board",
            "danger": "Sharp surgical blades can cause severe lacerations, while fresh biological tissues present potential biohazard infection risks.",
        },
        {
            "hazard": "heating ethanol in a boiling water bath over a Bunsen burner",
            "ppe": "Safety goggles, heat-resistant tongs/gloves, lab coat, with hair tied back securely and burner flame kept at a distance",
            "danger": "Ethanol is highly volatile and flammable; direct exposure to open flames causes flash fire explosions.",
        },
    ]
    p = rng.choice(protocols)

    prompt = (
        f"When executing a practical investigation involving **{p['hazard']}**:\n\n"
        f"What mandatory **Personal Protective Equipment (PPE)** and safety precautions must be employed, and what hazard is mitigated?"
    )
    correct = f"PPE: {p['ppe']}. Hazard mitigated: {p['danger']}"
    options = [
        correct,
        "PPE: Open-toed sandals and sunglasses. Hazard mitigated: Heat exhaustion.",
        "PPE: Cotton wool earmuffs and rubber apron only. Hazard mitigated: Acoustic noise from bubbling water.",
        "PPE: None, because high school laboratory reagents are 100% harmless.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="39", archetype="39_personal_protective_equipment_ppe",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["ppe_selection_error", "underestimating_laboratory_hazards"],
        hints=[
            "Safety goggles protect eyes from chemical splashes.",
            "Gloves and lab coats protect skin from corrosive chemicals and biohazards.",
            "Closed-toe shoes protect feet from falling glassware or spills.",
        ],
        marks=2,
        worked_solution=(
            f"1. Lab activity: {p['hazard']}.\n"
            f"2. Mandatory PPE: {p['ppe']}.\n"
            f"3. Risk mitigation: {p['danger']}"
        ),
        steps=[
            "Identify specific laboratory hazard",
            "Select required PPE combination",
            "State physiological injury prevented",
        ],
        difficulty="easy",
    )


def _build_40_ghs_hazard_pictograms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    symbols = [
        {
            "name": "Corrosive",
            "meaning": "Causes severe chemical burns to skin and irreversible serious eye damage; corrodes metals",
            "example": "Concentrated hydrochloric acid (HCl), sodium hydroxide (NaOH)",
            "svg_sym": '<polygon points="50,15 85,50 50,85 15,50" fill="none" stroke="#dc2626" stroke-width="4"/><rect x="35" y="35" width="30" height="8" fill="#1e293b"/><circle cx="45" cy="55" r="5" fill="#dc2626"/><text x="50" y="70" text-anchor="middle" font-family="sans-serif" font-size="9" font-weight="bold">CORROSIVE</text>',
        },
        {
            "name": "Flammable",
            "meaning": "Substance ignites easily and burns rapidly in the presence of an ignition source, spark, or heat",
            "example": "Ethanol, acetone, methylated spirits",
            "svg_sym": '<polygon points="50,15 85,50 50,85 15,50" fill="none" stroke="#dc2626" stroke-width="4"/><path d="M 50,30 Q 60,50 50,70 Q 40,50 50,30" fill="#f59e0b"/><text x="50" y="78" text-anchor="middle" font-family="sans-serif" font-size="9" font-weight="bold">FLAME</text>',
        },
        {
            "name": "Toxic (Acute Toxicity)",
            "meaning": "Substance is fatal or toxic if swallowed, inhaled, or absorbed through the skin even in small doses",
            "example": "Potassium cyanide, mercury, formaldehyde",
            "svg_sym": '<polygon points="50,15 85,50 50,85 15,50" fill="none" stroke="#dc2626" stroke-width="4"/><circle cx="50" cy="45" r="10" fill="#0f172a"/><line x1="38" y1="65" x2="62" y2="65" stroke="#0f172a" stroke-width="3"/><text x="50" y="78" text-anchor="middle" font-family="sans-serif" font-size="9" font-weight="bold">SKULL</text>',
        },
    ]
    sym = rng.choice(symbols)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 180" width="100%" height="180">
  <!-- seed:{seed} -->
  <rect width="380" height="180" fill="#f8fafc" rx="8"/>
  <text x="190" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">GHS Chemical Hazard Pictogram</text>
  
  <g transform="translate(140, 40)">
    {sym['svg_sym']}
  </g>
</svg>'''

    prompt = (
        f"A reagent bottle in the biology laboratory displays the international **GHS hazard symbol** illustrated in the diagram.\n\n"
        f"Identify the hazard represented by this symbol, explain its physiological risk, and provide an example of a laboratory chemical carrying this label."
    )
    correct = f"Hazard: {sym['name']}. Meaning: {sym['meaning']}. Examples: {sym['example']}."
    distractor_sym = rng.choice([s for s in symbols if s != sym])
    options = [
        correct,
        f"Hazard: {distractor_sym['name']}. Meaning: {distractor_sym['meaning']}. Examples: Distilled water.",
        "Hazard: Radioactive fallout. Meaning: The chemical emits nuclear gamma rays.",
        "Hazard: Safe for oral consumption. Meaning: The solution can be used as a sports drink.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="40", archetype="40_ghs_hazard_pictograms",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["misidentifying_ghs_hazard_symbols", "underestimating_chemical_risks"],
        hints=[
            "GHS symbols feature red diamond borders with black pictograms.",
            f"Analyze the symbol displayed: {sym['name']}.",
            "Recall common chemicals used in biology practicals (e.g. acids, ethanol).",
        ],
        marks=2,
        worked_solution=(
            f"1. GHS Symbol: Red diamond enclosing {sym['name']}.\n"
            f"2. Meaning: {sym['meaning']}.\n"
            f"3. Common laboratory examples: {sym['example']}."
        ),
        steps=[
            f"Identify hazard pictogram: {sym['name']}",
            f"State hazard definition: {sym['meaning']}",
            f"Name representative laboratory chemicals: {sym['example']}",
        ],
        difficulty="easy",
    )


def _build_41_bunsen_burner_safety_and_flames(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    flames = [
        {
            "flame": "Yellow safety flame (luminous flame)",
            "air_hole": "closed",
            "characteristics": "quiet, highly visible bright yellow, cooler temperature (~300 °C), produces soot/carbon deposits on glassware",
            "usage": "used strictly when the burner is lit but not currently heating anything, making the flame visible so burns are prevented",
        },
        {
            "flame": "Blue roaring heating flame (non-luminous flame)",
            "air_hole": "fully open",
            "characteristics": "faintly visible, roaring sound, distinct inner pale blue cone, extremely hot (~1000 °C), complete hydrocarbon combustion with zero soot",
            "usage": "used for all laboratory heating, placing glassware just above the tip of the inner blue cone where temperature is maximal",
        },
    ]
    fl = rng.choice(flames)

    prompt = (
        f"In Life Sciences laboratories, the Bunsen burner is used for heating test tubes and water baths. "
        f"Consider the **{fl['flame']}**.\n\n"
        f"What is the position of the burner air hole, what are the physical characteristics of this flame, "
        f"and what is its specific laboratory purpose?"
    )
    correct = (
        f"Air hole: {fl['air_hole'].upper()}. "
        f"Characteristics: {fl['characteristics']}. "
        f"Purpose: {fl['usage']}."
    )
    distractor_fl = flames[1] if fl == flames[0] else flames[0]
    options = [
        correct,
        f"Air hole: {distractor_fl['air_hole'].upper()}. Characteristics: {distractor_fl['characteristics']}. Purpose: {distractor_fl['usage']}.",
        "Air hole: Jammed with wet paper. Characteristics: Produces purple laser light. Purpose: Sterilizing the entire room.",
        "Air hole: Submerged in cold water. Characteristics: Freezes test tubes instantly. Purpose: Making ice cream.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="41", archetype="41_bunsen_burner_safety_and_flames",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["confusing_bunsen_flames", "improper_burner_operation"],
        hints=[
            "Closed air hole = less oxygen = yellow, luminous, cooler safety flame.",
            "Open air hole = maximum oxygen = blue, roaring, roaring hot heating flame.",
            f"For the {fl['flame']}, check the air hole position.",
        ],
        marks=2,
        worked_solution=(
            f"1. Flame type: {fl['flame']}.\n"
            f"2. Air collar position: {fl['air_hole']}.\n"
            f"3. Physical traits: {fl['characteristics']}.\n"
            f"4. Safe use: {fl['usage']}."
        ),
        steps=[
            f"Identify flame type: {fl['flame']}",
            f"Determine air hole status: {fl['air_hole']}",
            f"State thermal characteristics and application: {fl['usage']}",
        ],
        difficulty="easy",
    )


def _build_42_heating_flammable_liquids_water_bath(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During a starch test on a green leaf (photosynthesis investigation), chlorophyll must be extracted from the leaf "
        "by boiling it in **ethanol**.\n\n"
        "Explain the mandatory laboratory safety protocol for heating ethanol, and state why heating ethanol directly "
        "over a naked Bunsen burner flame is strictly prohibited."
    )
    correct = (
        "Protocol: Place the test tube of ethanol containing the leaf inside a beaker of boiling water (hot water bath), "
        "with the Bunsen burner extinguished or kept at a safe distance. "
        "Rationale: Ethanol is highly volatile and flammable; its vapors ignite instantly if exposed to a naked flame, causing a flash explosion."
    )
    options = [
        correct,
        "Protocol: Hold the boiling tube of ethanol directly inside the roaring blue flame. Rationale: High flames kill flammable alcohol vapors.",
        "Protocol: Heat ethanol in an open metal frying pan over red-hot coals. Rationale: Water baths dilute the chlorophyll.",
        "Protocol: Mix ethanol with potassium chlorate and ignite with a match. Rationale: Chlorophyll only dissolves under open fire.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="42", archetype="42_heating_flammable_liquids_water_bath",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["direct_heating_of_flammable_solvents", "water_bath_safety_protocol"],
        hints=[
            "Ethanol boils at ~78 °C and is extremely flammable.",
            "Never heat ethanol over an open flame.",
            "Always use a hot water bath with the burner turned off.",
        ],
        marks=2,
        worked_solution=(
            "1. Ethanol is a volatile organic solvent with a low flash point.\n"
            "2. Direct heating over an open flame causes vapour ignition and severe flash fires.\n"
            "3. Standard safety protocol: Immerse the boiling tube in a beaker of hot water (water bath)."
        ),
        steps=[
            "Identify flammability of ethanol",
            "Mandate hot water bath protocol",
            "Explain flash fire prevention rationale",
        ],
        difficulty="easy",
    )


def _build_43_biological_specimen_handling_and_disposal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    specimens = [
        {
            "specimen": "Bacterial and fungal agar Petri dish cultures",
            "handling": "keep plates sealed with Parafilm/tape, never open culture dishes, and incubate below 25 °C in schools to avoid culturing human pathogens",
            "disposal": "autoclave at 121 °C under 15 psi pressure for 20 minutes, or soak completely in 10% domestic bleach (sodium hypochlorite) for 24 hours before disposal",
        },
        {
            "specimen": "Mammalian dissection organs (e.g., sheep kidneys, pluck/lungs, heart)",
            "handling": "wear nitrile gloves, cut away from body with sharp dissection scissors/scalpel, and sterilize dissection boards with disinfectant",
            "disposal": "double-bag in heavy biohazard bags, freeze if necessary, and dispose of via certified medical/biological waste incineration services",
        },
        {
            "specimen": "Cheek cell swabs on cotton buds",
            "handling": "swab only one's own mouth gently, place immediately into disinfectant after mounting, never share swabs",
            "disposal": "immerse used cotton buds and coverslips in a beaker of fresh disinfectant (e.g. Virkon or bleach) immediately after use",
        },
    ]
    sp = rng.choice(specimens)

    prompt = (
        f"When working with **{sp['specimen']}** in a school Life Sciences laboratory:\n\n"
        f"What is the correct protocol for safe biological handling during the practical, "
        f"and how must the biological material be safely sterilized or disposed of at the conclusion of the session?"
    )
    correct = f"Handling: {sp['handling']}. Disposal: {sp['disposal']}."
    options = [
        correct,
        "Handling: Eat lunch next to specimens. Disposal: Throw live cultures into municipal storm drains.",
        "Handling: Allow learners to take live pathogen plates home. Disposal: Wash in bathroom sink with warm water.",
        "Handling: Leave open on windowsill for 3 weeks. Disposal: Burn in an open classroom trash can.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="43", archetype="43_biological_specimen_handling_and_disposal",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["biohazard_disposal_error", "improper_microbial_handling"],
        hints=[
            "School microbes must never be human pathogens (incubate < 25 °C).",
            "Petri dishes must remain sealed.",
            "Sterilization requires autoclaving (steam under pressure) or bleach soaking.",
        ],
        marks=2,
        worked_solution=(
            f"1. Safe handling protocol: {sp['handling']}\n"
            f"2. Biosecure disposal protocol: {sp['disposal']}\n"
            "3. Prevents pathogenic contamination and biohazard outbreaks."
        ),
        steps=[
            f"Identify handling rules for {sp['specimen']}",
            "Detail sterile disposal procedure (autoclaving/bleach/biohazard incineration)",
        ],
        difficulty="medium",
    )


def _build_44_chemical_spills_and_emergency_response(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    emergencies = [
        {
            "accident": "A beaker of concentrated hydrochloric acid breaks, splashing corrosive liquid into a learner's eyes.",
            "action": "Lead the learner immediately to the eye-wash station, hold eyelids open forcefully, and flush continuously with cold running water for at least 15 to 20 minutes while summoning emergency medical assistance.",
            "prohibited": "Rubbing eyes with paper towels or attempting to neutralize the acid inside the eye with strong sodium hydroxide.",
        },
        {
            "accident": "A learner accidentally spills concentrated sodium hydroxide over their forearm and lab coat.",
            "action": "Remove contaminated clothing immediately, take learner to safety shower/tap, and flush the affected skin area with copious cold water for at least 15 minutes, alerting the educator.",
            "prohibited": "Covering the burn with greasy petroleum jelly or applying concentrated acid to neutralize it on the skin.",
        },
    ]
    em = rng.choice(emergencies)

    prompt = (
        f"An emergency occurs in the Life Sciences laboratory:\n\n"
        f"\"{em['accident']}\"\n\n"
        f"What is the immediate, life-preserving first aid response, and what action is strictly prohibited?"
    )
    correct = f"Immediate action: {em['action']} Prohibited action: {em['prohibited']}"
    options = [
        correct,
        f"Immediate action: {em['prohibited']} Prohibited action: {em['action']}",
        "Immediate action: Have the learner sit quietly with closed eyes for an hour. Prohibited action: Calling an ambulance.",
        "Immediate action: Apply dry sand directly into the eye. Prohibited action: Using any water.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="44", archetype="44_chemical_spills_and_emergency_response",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["chemical_burn_first_aid_error", "neutralization_fallacy_in_tissue_spills"],
        hints=[
            "Chemical splashes require immediate, continuous flushing with water for 15–20 minutes.",
            "Never attempt chemical neutralization on living human tissue (exothermic reactions cause thermal burns).",
            "Remove contaminated clothing immediately.",
        ],
        marks=2,
        worked_solution=(
            f"1. Emergency: {em['accident']}\n"
            f"2. First aid: {em['action']}\n"
            f"3. Prohibited: {em['prohibited']} (chemical neutralisation produces severe exothermic heat that intensifies tissue damage)."
        ),
        steps=[
            "Identify chemical burn emergency",
            "Prescribe immediate 15–20 min continuous water irrigation",
            "Prohibit chemical neutralization on living tissue",
        ],
        difficulty="medium",
    )


def _build_45_ethical_principles_human_research(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    principles = [
        {
            "name": "Voluntary Informed Consent",
            "desc": "Participants (or their legal guardians if minors) must be fully informed in clear language of the purpose, procedures, risks, and benefits of the study before freely agreeing in writing to participate without coercion.",
        },
        {
            "name": "Right to Withdraw",
            "desc": "Participants must be explicitly informed that they can withdraw from the biological study at any time without penalty, loss of benefits, or necessity to provide a justification.",
        },
        {
            "name": "Confidentiality and Anonymity",
            "desc": "All participant biological and medical data must be anonymized using alphanumeric codes, securely stored, and never published with identifiable personal details.",
        },
    ]
    pr = rng.choice(principles)

    prompt = (
        f"A biomedical research team designs an epidemiological study examining blood glucose levels in high school athletes. "
        f"Which statement defines the core ethical research principle of **{pr['name']}**?"
    )
    correct = pr["desc"]
    distractor_pr = rng.choice([p for p in principles if p != pr])
    options = [
        correct,
        distractor_pr["desc"],
        "Participants must be paid cash bonuses to force them to remain in the study even if they experience illness.",
        "Researchers are permitted to publish full names and residential addresses in public newspapers.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="45", archetype="45_ethical_principles_human_research",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["human_research_ethics_violation", "confusing_consent_with_coercion"],
        hints=[
            "Research on humans requires voluntary participation and safety.",
            f"Focus on the specific meaning of {pr['name']}.",
            "Minors require parental/guardian consent.",
        ],
        marks=2,
        worked_solution=(
            f"1. Ethical pillar: {pr['name']}.\n"
            f"2. Core definition: {pr['desc']}\n"
            "3. Enforces Nuremberg Code, Declaration of Helsinki, and South African national health research guidelines."
        ),
        steps=[
            f"Identify ethical standard: {pr['name']}",
            f"Retrieve definition: {pr['desc']}",
            "Eliminate coercive and privacy-violating distractors",
        ],
        difficulty="easy",
    )


def _build_46_ethical_principles_animal_research(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    three_rs = [
        {
            "r": "Replacement",
            "definition": "Substituting conscious living vertebrate animals with non-sentient alternatives whenever possible, such as cell and tissue cultures, human computer simulations, or organoids.",
            "example": "Using cultured human liver cell lines to test cosmetic drug toxicity instead of live rabbits.",
        },
        {
            "r": "Reduction",
            "definition": "Employing experimental designs and statistical methods that use the minimum number of animals necessary to achieve robust, statistically valid results.",
            "example": "Applying rigorous sample-size power calculations to reduce mouse subjects from 200 to 40.",
        },
        {
            "r": "Refinement",
            "definition": "Alleviating or minimizing potential pain, suffering, distress, or lasting harm, and enhancing animal welfare through enriched housing, anesthesia, analgesia, and humane endpoints.",
            "example": "Administering post-operative analgesics and providing nesting material in rodent cages.",
        },
    ]
    target_r = rng.choice(three_rs)

    prompt = (
        f"In biological and biomedical research, animal experimentation is strictly governed by the internationally "
        f"mandated **3Rs framework**.\n\n"
        f"Define the principle of **{target_r['r']}**, and provide a concrete practical example of its implementation."
    )
    correct = f"Definition: {target_r['definition']} Example: {target_r['example']}"
    distractor_r = rng.choice([r for r in three_rs if r != target_r])
    options = [
        correct,
        f"Definition: {distractor_r['definition']} Example: {distractor_r['example']}",
        "Definition: Re-using the same animal for 50 painful experiments to save purchase costs.",
        "Definition: Releasing laboratory animals into city streets when the experiment is completed.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="46", archetype="46_ethical_principles_animal_research",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["animal_research_ethics_3rs", "confusing_replacement_reduction_refinement"],
        hints=[
            "The 3Rs are: Replacement, Reduction, and Refinement.",
            "Replacement = avoid using animals entirely.",
            "Reduction = use fewer animals.",
            "Refinement = minimize pain and improve welfare.",
        ],
        marks=2,
        worked_solution=(
            f"1. Principle: {target_r['r']}.\n"
            f"2. Mandate: {target_r['definition']}\n"
            f"3. Practical application: {target_r['example']}"
        ),
        steps=[
            f"Recall definition of {target_r['r']}",
            f"Select corresponding biological implementation: {target_r['example']}",
        ],
        difficulty="easy",
    )


def _build_47_indigenous_knowledge_systems_biology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    iks_examples = [
        {
            "plant": "Aloe ferox (Bitter Aloe / iNhlaba / Kaapse Aalwyn)",
            "community": "San, Khoi, and Xhosa traditional healers",
            "use": "Bitter yellow sap (aloin) used as a purgative, wound-healing antiseptic, and skin protectant, now validated for antimicrobial and anti-inflammatory properties.",
        },
        {
            "plant": "Sutherlandia frutescens (Cancer Bush / Kankerbos / Unwele)",
            "community": "Khoi, San, and Zulu traditional herbalists",
            "use": "Infusion of leaves used as a traditional tonic to boost immune function, stimulate appetite, and treat fevers, validated for canavanine and GABA active compounds.",
        },
        {
            "plant": "Artemisia afra (African Wormwood / Lengana / Umhlonyane)",
            "community": "Sotho, Tswana, Xhosa, and Zulu communities",
            "use": "Inhalation of steam from boiled leaves used to treat respiratory infections, coughs, colds, and bronchial ailments, validated for essential volatile oils (thujone, cineole).",
        },
    ]
    ik = rng.choice(iks_examples)

    prompt = (
        f"South African Indigenous Knowledge Systems (IKS) possess centuries of empirical botanical and physiological expertise. "
        f"Consider **{ik['plant']}**.\n\n"
        f"Which historical traditional knowledge and validated medicinal application is associated with this indigenous plant?"
    )
    correct = f"Traditional knowledge: {ik['community']}. Traditional application: {ik['use']}"
    options = [
        correct,
        "Traditional knowledge: Discovered by European astronauts in 1969 on the moon.",
        "Traditional knowledge: Used exclusively as synthetic motor oil in steam trains.",
        "Traditional knowledge: Completely toxic in all preparations with zero active medicinal chemicals or cultural value.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="47", archetype="47_indigenous_knowledge_systems_biology",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["indigenous_knowledge_systems_botany", "ethnobotanical_medicinal_plants"],
        hints=[
            "South African curriculum emphasizes IKS in biodiversity and pharmacology.",
            f"Think of traditional uses for {ik['plant']}.",
            "Traditional herbalists used indigenous flora for respiratory, immune, or wound healing.",
        ],
        marks=2,
        worked_solution=(
            f"1. Indigenous species: {ik['plant']}.\n"
            f"2. Traditional custodians: {ik['community']}.\n"
            f"3. Validated ethnobotanical pharmacology: {ik['use']}."
        ),
        steps=[
            f"Identify indigenous plant: {ik['plant']}",
            f"Connect with cultural knowledge system: {ik['community']}",
            f"State validated pharmacological application: {ik['use']}",
        ],
        difficulty="easy",
    )


def _build_48_deductive_experimental_audit_rider(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A group of Grade 10 learners presents an investigative report claiming to test whether 'Music enhances plant growth'. "
        "Their procedure was as follows:\n\n"
        "• Plant 1 (potted fern) was kept on a sunny classroom windowsill and played rock music 8 hours a day, watered 100 ml daily.\n"
        "• Plant 2 (potted cactus) was kept in a dark cupboard without music, watered 10 ml weekly.\n"
        "After 3 weeks, Plant 1 grew 5 cm and Plant 2 grew 0 cm. The learners concluded: 'Rock music dramatically increases plant growth.'\n\n"
        "Perform a rigorous scientific autopsy of this report. Identify **three fatal methodological flaws** that invalidate this investigation."
    )
    correct = (
        "1. Multiple confounding variables: Species differed (fern vs cactus), sunlight exposure differed (windowsill vs dark cupboard), "
        "and water volume differed (100 ml vs 10 ml), meaning growth differences cannot be attributed to music.\n"
        "2. Inadequate sample size: Only one plant per treatment was tested (n=1), providing zero statistical reliability.\n"
        "3. Lack of a valid control: No identical fern under identical sunlight and water conditions was grown in silence."
    )
    options = [
        correct,
        "1. The learners played rock music instead of classical Mozart; 2. The music was not loud enough; 3. Ferns do not have human ears.",
        "1. Plants only listen to music on weekends; 2. Cacti cannot grow in pots; 3. The investigation lasted 3 weeks instead of 30 years.",
        "1. Water was measured in metric millilitres instead of imperial gallons; 2. The lab report was written in blue fountain ink instead of graphite pencil; 3. Desert cacti are artificial plants.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="48", archetype="48_deductive_experimental_audit_rider",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["deductive_experimental_audit", "multiple_confounding_variables", "lack_of_control_setup"],
        hints=[
            "Look for uncontrolled variables (sunlight, water, plant species).",
            "Examine sample size (only 1 plant per group).",
            "Check for a true negative control setup.",
        ],
        marks=3,
        worked_solution=(
            "1. Confounding variables: Species, light, and water all differed simultaneously, destroying internal validity.\n"
            "2. Sample size: n=1 has zero reliability and cannot account for biological variance.\n"
            "3. Control: No identical fern without music was maintained under identical light and water conditions."
        ),
        steps=[
            "Diagnose confounding variables (species, light, water)",
            "Diagnose sample size deficiency (n=1)",
            "Diagnose absence of controlled baseline setup",
        ],
        difficulty="hard",
    )


def _build_49_statistical_measures_biology_data(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Sample dataset of leaf lengths in mm: e.g. 5 leaves
    base = rng.choice([40, 50, 60])
    v1 = base - 6
    v2 = base - 2
    v3 = base
    v4 = base + 4
    v5 = base + 14
    dataset = [v1, v2, v3, v4, v5]
    rng.shuffle(dataset)

    mean_val = sum(dataset) / 5.0
    sorted_data = sorted(dataset)
    median_val = sorted_data[2]
    range_val = sorted_data[-1] - sorted_data[0]

    prompt = (
        f"A learner measures the length of 5 leaves (in mm) sampled randomly from a Protea bush:\n"
        f"Lengths: {dataset[0]} mm, {dataset[1]} mm, {dataset[2]} mm, {dataset[3]} mm, {dataset[4]} mm.\n\n"
        f"Calculate the **mean**, **median**, and **range** of this biological sample."
    )
    correct = f"Mean = {mean_val:g} mm; Median = {median_val} mm; Range = {range_val} mm."
    distractor_med = sorted_data[1]
    options = [
        correct,
        f"Mean = {mean_val:g} mm; Median = {distractor_med} mm; Range = {range_val * 2} mm.",
        f"Mean = {sum(dataset)} mm; Median = {median_val} mm; Range = {mean_val:g} mm.",
        f"Mean = {range_val} mm; Median = {mean_val:g} mm; Range = {median_val} mm.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="49", archetype="49_statistical_measures_biology_data",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["mean_median_range_calculation_error", "skewed_distribution_statistics"],
        hints=[
            f"Mean = Sum / Count = {sum(dataset)} / 5 = {mean_val:g} mm.",
            f"Median = rank numbers in order: {sorted_data}; pick middle value.",
            f"Range = Maximum ({sorted_data[-1]}) - Minimum ({sorted_data[0]}).",
        ],
        marks=3,
        worked_solution=(
            f"1. Mean = ({' + '.join(str(x) for x in dataset)}) / 5 = {sum(dataset)} / 5 = {mean_val:g} mm.\n"
            f"2. Ranked set: {sorted_data}. Median = {median_val} mm.\n"
            f"3. Range = {sorted_data[-1]} - {sorted_data[0]} = {range_val} mm."
        ),
        steps=[
            f"Calculate Mean: {sum(dataset)} / 5 = {mean_val:g} mm",
            f"Rank dataset and select Median: {median_val} mm",
            f"Calculate Range: {sorted_data[-1]} - {sorted_data[0]} = {range_val} mm",
        ],
        difficulty="medium",
    )


def _build_50_diagnostic_misconception_intro_autopsy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    errors = [
        {
            "fallacy": "Correlation implies Causation",
            "example": "A student finds that ice cream sales and shark attacks both increase during December in Durban, and concludes that eating ice cream causes sharks to attack swimmers.",
            "autopsy": "Correlation (two variables changing together) does NOT prove causation. Both variables are independently driven by a confounding third variable: hot summer weather, which leads to both more ice cream consumption and more swimmers entering the sea.",
        },
        {
            "fallacy": "Theories become Laws with enough evidence",
            "example": "A student writes: 'If a biological theory is tested enough times, it gets promoted into a scientific law.'",
            "autopsy": "Theories and laws are fundamentally distinct types of scientific knowledge. A scientific law describes WHAT happens under specific conditions (often as a mathematical relationship), while a scientific theory EXPLAINS HOW and WHY natural phenomena occur. Theories never become laws.",
        },
        {
            "fallacy": "Science produces 100% absolute immutable proof",
            "example": "A student asserts: 'Unlike history or literature, biological science provides absolute, unchangeable facts that can never be questioned once discovered.'",
            "autopsy": "Scientific knowledge is inherently tentative and evidence-based. Explanations are continually refined, modified, or rejected as new technologies and empirical observations emerge (e.g. electron microscopy revolutionizing cell theory).",
        },
    ]
    err = rng.choice(errors)

    prompt = (
        f"In epistemological debriefs in Life Sciences, learners frequently encounter classic scientific fallacies.\n\n"
        f"Consider the fallacy: **\"{err['fallacy']}\"**.\n"
        f"Illustrative case: \"{err['example']}\"\n\n"
        f"Provide the authoritative scientific autopsy explaining why this reasoning is fatally flawed."
    )
    correct = err["autopsy"]
    options = [
        correct,
        "The reasoning is valid because science is based on common sense and personal intuition.",
        "The reasoning is flawed because only physicists are allowed to formulate theories.",
        "The reasoning is flawed because all biological phenomena are random accidents that have no explanations.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="50", archetype="50_diagnostic_misconception_intro_autopsy",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["correlation_vs_causation_fallacy", "theory_vs_law_epistemology", "tentative_nature_of_science"],
        hints=[
            f"Focus on the fallacy: {err['fallacy']}.",
            "Correlation does not equal causation.",
            "Theories explain 'why'; laws describe 'what'.",
        ],
        marks=2,
        worked_solution=(
            f"1. Fallacy diagnosed: {err['fallacy']}.\n"
            f"2. Epistemological autopsy: {err['autopsy']}\n"
            "3. Scientific literacy requires distinguishing causation from correlation, and tentative theories from descriptive laws."
        ),
        steps=[
            f"Identify fallacy: {err['fallacy']}",
            f"Analyze illustrative case: {err['example']}",
            f"Deliver authoritative scientific autopsy: {err['autopsy']}",
        ],
        difficulty="medium",
    )


BUILDERS_26_50 = {
    "26_scientific_data_tables": _build_26_scientific_data_tables,
    "27_line_graph_construction_rules": _build_27_line_graph_construction_rules,
    "28_line_graph_reading_and_trends": _build_28_line_graph_reading_and_trends,
    "29_bar_graph_discrete_data": _build_29_bar_graph_discrete_data,
    "30_histogram_grouped_continuous_data": _build_30_histogram_grouped_continuous_data,
    "31_pie_chart_proportional_data": _build_31_pie_chart_proportional_data,
    "32_comparative_double_line_graphs": _build_32_comparative_double_line_graphs,
    "33_percentage_increase_calculation": _build_33_percentage_increase_calculation,
    "34_percentage_decrease_calculation": _build_34_percentage_decrease_calculation,
    "35_rate_of_biological_process": _build_35_rate_of_biological_process,
    "36_interpolation_and_extrapolation": _build_36_interpolation_and_extrapolation,
    "37_outliers_and_anomalous_data": _build_37_outliers_and_anomalous_data,
    "38_formulating_valid_conclusions": _build_38_formulating_valid_conclusions,
    "39_personal_protective_equipment_ppe": _build_39_personal_protective_equipment_ppe,
    "40_ghs_hazard_pictograms": _build_40_ghs_hazard_pictograms,
    "41_bunsen_burner_safety_and_flames": _build_41_bunsen_burner_safety_and_flames,
    "42_heating_flammable_liquids_water_bath": _build_42_heating_flammable_liquids_water_bath,
    "43_biological_specimen_handling_and_disposal": _build_43_biological_specimen_handling_and_disposal,
    "44_chemical_spills_and_emergency_response": _build_44_chemical_spills_and_emergency_response,
    "45_ethical_principles_human_research": _build_45_ethical_principles_human_research,
    "46_ethical_principles_animal_research": _build_46_ethical_principles_animal_research,
    "47_indigenous_knowledge_systems_biology": _build_47_indigenous_knowledge_systems_biology,
    "48_deductive_experimental_audit_rider": _build_48_deductive_experimental_audit_rider,
    "49_statistical_measures_biology_data": _build_49_statistical_measures_biology_data,
    "50_diagnostic_misconception_intro_autopsy": _build_50_diagnostic_misconception_intro_autopsy,
}
