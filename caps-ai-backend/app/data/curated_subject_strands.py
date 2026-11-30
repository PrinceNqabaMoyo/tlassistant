"""
Authoritative South African National Curriculum Strand Lineages, Sub-Domain Classifiers,
and Quantitative Mathematics Tool Bridges (Concept-DAG v2.0 — CDG-1).
========================================================================================
Eliminates cross-subject bucket contamination (e.g. Accounting -> Business Studies,
Physical Sciences -> Life Sciences) and noisy 4-letter English word-overlap bridges.
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Set, Tuple

# Strict vertical parent discipline rules: source_subject_key -> allowed target_subject_keys
ALLOWED_VERTICAL_SUBJECT_LINEAGES: Dict[str, Set[str]] = {
    "mathematics": {"mathematics"},
    "technical_mathematics": {"technical_mathematics", "mathematics"},
    "mathematical_literacy": {"mathematical_literacy", "mathematics"},
    "accounting": {"accounting", "ems"},
    "business_studies": {"business_studies", "ems"},
    "ems": {"ems"},
    "physical_sciences": {"physical_sciences", "natural_sciences"},
    "life_sciences": {"life_sciences", "natural_sciences"},
    "natural_sciences": {"natural_sciences"},
}

EMS_FINANCIAL_LITERACY_KEYWORDS = (
    "accounting",
    "journal",
    "ledger",
    "trial balance",
    "source document",
    "cash",
    "credit",
    "debtor",
    "creditor",
    "income and expenses",
    "budgets",
    "savings",
    "transactions",
)

NS_LIFE_AND_LIVING_KEYWORDS = (
    "biosphere",
    "biodiversity",
    "sexual reproduction",
    "variation",
    "photosynthesis",
    "interdependence",
    "microorganism",
    "cells",
    "systems in the human",
    "human reproduction",
    "circulatory",
    "digestive",
)


def is_ems_financial_literacy(topic_name: str) -> bool:
    t = (topic_name or "").lower()
    if "national budget" in t:
        return False
    return any(k in t for k in EMS_FINANCIAL_LITERACY_KEYWORDS)


def is_ns_life_and_living(topic_name: str) -> bool:
    t = (topic_name or "").lower()
    return any(k in t for k in NS_LIFE_AND_LIVING_KEYWORDS)


def classify_topic_strand(subject_key: str, topic_name: str) -> str:
    """Classifies any of the 458 curriculum topics into a fine-grained vertical curriculum strand."""
    t = (topic_name or "").lower()

    if subject_key in ("mathematics", "technical_mathematics"):
        if any(k in t for k in ("trigonometry", "angular movement", "circles, angles", "circles angles")):
            return "math_trigonometry"
        if "analytical geometry" in t:
            return "math_analytical_geometry"
        if any(k in t for k in ("euclidean", "geometry of 2d", "geometry of straight", "pythagoras", "construction", "transformation", "proportionality")) or t.strip() == "geometry":
            return "math_euclidean_geometry"
        if any(k in t for k in ("measurement", "mensuration", "surface area", "perimeter", "geometry of 3d")):
            return "math_measurement_3d"
        if any(k in t for k in ("calculus", "differentiation", "integration")):
            return "math_calculus_functions"
        if any(k in t for k in ("function", "graphs", "relationships")):
            return "math_functions_graphs"
        if any(k in t for k in ("pattern", "sequence", "series")):
            return "math_patterns_sequences"
        if any(k in t for k in ("exponent", "surd", "logarithm")):
            return "math_exponents_surds"
        if any(k in t for k in ("equation", "equalit", "inequalit", "linear programming", "complex number")):
            return "math_equations_inequalities"
        if any(k in t for k in ("finance", "financial")):
            return "math_finance"
        if any(k in t for k in ("statistic", "data")):
            return "math_statistics_data"
        if any(k in t for k in ("probability", "investigation")):
            return "math_probability"
        return "math_algebra_numbers"

    if subject_key == "mathematical_literacy":
        if any(k in t for k in ("income", "budget", "banking", "interest", "tax", "tariff", "exchange", "inflation", "financial")):
            return "mlit_finance"
        if any(k in t for k in ("map", "plan", "scale", "assembly", "packaging", "model")):
            return "mlit_maps_plans"
        if any(k in t for k in ("conversion", "measuring", "perimeter", "area", "volume", "weight", "bmi", "time")):
            return "mlit_measurement"
        if "pattern" in t or "relationship" in t:
            return "mlit_patterns"
        if "data" in t:
            return "mlit_data"
        if "probability" in t:
            return "mlit_probability"
        return "mlit_numbers"

    if subject_key == "accounting":
        if any(k in t for k in ("reconcil", "control account", "age analysis")):
            return "acc_reconciliation_control"
        if any(k in t for k in ("tangible", "fixed asset", "disposal", "managing resources")):
            return "acc_fixed_assets"
        if any(k in t for k in ("inventor",)):
            return "acc_inventory"
        if any(k in t for k in ("vat", "value added", "valued added")):
            return "acc_vat"
        if any(k in t for k in ("cost accounting", "manufacturing")):
            return "acc_cost_manufacturing"
        if any(k in t for k in ("budget",)):
            return "acc_budgeting"
        if any(k in t for k in ("ethics", "internal control")):
            return "acc_ethics_control"
        if any(k in t for k in ("analysis and int", "cash flow", "financial statement", "final account", "partnership", "compan", "non profit", "clubs")):
            return "acc_statements_entities"
        if any(k in t for k in ("salaries", "sole trader")):
            return "acc_journals_ledgers"
        return "acc_concepts_equation"

    if subject_key == "business_studies":
        if any(k in t for k in ("micro", "market environment", "macro", "environment", "sector")):
            return "bs_environments_sectors"
        if any(k in t for k in ("ownership", "company", "acquiring", "business plan", "venture", "opportunit", "location", "contract")):
            return "bs_ownership_ventures"
        if any(k in t for k in ("function", "marketing", "production", "human resource", "quality", "investment", "insurance", "securit")):
            return "bs_functions_operations"
        if any(k in t for k in ("ethics", "professionalism", "social responsibility", "csr", "citizenship", "human rights", "socio economic", "legislation")):
            return "bs_ethics_legislation"
        return "bs_leadership_teams_presentation"

    if subject_key == "ems":
        if is_ems_financial_literacy(topic_name):
            if any(k in t for k in ("journal", "credit", "source document", "transaction")):
                return "ems_fin_journals"
            if any(k in t for k in ("ledger", "trial balance", "cycle")):
                return "ems_fin_ledgers"
            return "ems_fin_concepts_budgets"
        if any(k in t for k in ("entrepreneur", "business", "ownership", "management", "production", "factors")):
            return "ems_entrepreneurship"
        return "ems_economy"

    if subject_key == "physical_sciences":
        if any(k in t for k in ("vector", "motion", "newton", "momentum", "projectile", "work energy", "mechanical energy", "skills for science", "units")):
            return "phys_mechanics"
        if any(k in t for k in ("pulse", "wave", "sound", "electromagnetic", "optics", "optical", "doppler")):
            return "phys_waves_optics"
        if any(k in t for k in ("magnet", "electrostatic", "electric circuit", "electromagnetism", "electrodynamics")):
            return "phys_electricity_magnetism"
        if any(k in t for k in ("hydrosphere", "lithosphere")):
            return "phys_earth_systems"
        if any(k in t for k in ("matter", "atom", "periodic table", "bonding", "particles", "intermolecular", "ideal gas", "organic")):
            return "chem_matter_materials"
        return "chem_chemical_change"

    if subject_key == "life_sciences":
        if any(k in t for k in ("cell", "chemistry of life", "dna", "meiosis", "genetics")):
            return "life_cells_genetics"
        if any(k in t for k in ("plant", "photosynthesis", "respiration")):
            return "life_plants_energetics"
        if any(k in t for k in ("animal", "human", "gaseous", "excretion", "reproduct", "endocrine", "nutrition", "support systems", "transport systems")):
            return "life_physiology"
        return "life_biodiversity_ecology_evolution"

    if subject_key == "natural_sciences":
        if is_ns_life_and_living(topic_name):
            return "ns_life_living"
        if any(k in t for k in ("earth", "lithosphere", "mining", "atmosphere", "solar system", "moon", "sun", "star", "astronomy", "looking into space")):
            return "ns_earth_beyond"
        if any(k in t for k in ("energy", "heat", "electric", "static", "circuit", "resistance", "forces", "visible light")):
            return "ns_energy_change"
        return "ns_matter_materials"

    return f"{subject_key}_general"


# Cross-subject strand compatibility when Grade 10 FET steps down to Grade 9 Senior Phase
FET_TO_SENIOR_STRAND_MAP: Dict[str, List[str]] = {
    # Accounting Gr 10 -> EMS Gr 9/8/7 Financial Literacy ONLY
    "acc_reconciliation_control": ["ems_fin_journals", "ems_fin_ledgers"],
    "acc_fixed_assets": ["ems_fin_ledgers", "ems_fin_concepts_budgets"],
    "acc_inventory": ["ems_fin_journals", "ems_fin_ledgers"],
    "acc_vat": ["ems_fin_journals", "ems_fin_concepts_budgets"],
    "acc_cost_manufacturing": ["ems_fin_concepts_budgets", "ems_fin_ledgers"],
    "acc_budgeting": ["ems_fin_concepts_budgets", "ems_fin_journals"],
    "acc_ethics_control": ["ems_fin_concepts_budgets", "ems_fin_journals"],
    "acc_statements_entities": ["ems_fin_ledgers", "ems_fin_journals"],
    "acc_journals_ledgers": ["ems_fin_journals", "ems_fin_ledgers"],
    "acc_concepts_equation": ["ems_fin_ledgers", "ems_fin_concepts_budgets"],
    # Business Studies Gr 10 -> EMS Gr 9/8/7 Economy & Entrepreneurship ONLY
    "bs_environments_sectors": ["ems_economy", "ems_entrepreneurship"],
    "bs_ownership_ventures": ["ems_entrepreneurship", "ems_economy"],
    "bs_functions_operations": ["ems_entrepreneurship", "ems_economy"],
    "bs_ethics_legislation": ["ems_economy", "ems_entrepreneurship"],
    "bs_leadership_teams_presentation": ["ems_entrepreneurship", "ems_economy"],
    # Physical Sciences Gr 10 -> Natural Sciences Gr 9/8/7 Matter, Energy & Earth ONLY
    "phys_mechanics": ["ns_energy_change"],
    "phys_waves_optics": ["ns_energy_change"],
    "phys_electricity_magnetism": ["ns_energy_change"],
    "phys_earth_systems": ["ns_earth_beyond", "ns_matter_materials"],
    "chem_matter_materials": ["ns_matter_materials"],
    "chem_chemical_change": ["ns_matter_materials"],
    # Life Sciences Gr 10 -> Natural Sciences Gr 9/8/7 Life & Living ONLY
    "life_cells_genetics": ["ns_life_living"],
    "life_plants_energetics": ["ns_life_living"],
    "life_physiology": ["ns_life_living"],
    "life_biodiversity_ecology_evolution": ["ns_life_living"],
    # Math Lit Gr 10 -> Mathematics Gr 9
    "mlit_finance": ["math_finance", "math_algebra_numbers"],
    "mlit_maps_plans": ["math_measurement_3d", "math_euclidean_geometry"],
    "mlit_measurement": ["math_measurement_3d", "math_algebra_numbers"],
    "mlit_patterns": ["math_functions_graphs", "math_patterns_sequences"],
    "mlit_data": ["math_statistics_data"],
    "mlit_probability": ["math_probability"],
    "mlit_numbers": ["math_algebra_numbers"],
    # Within-Mathematics FET->Senior bridges when strand starts in Gr10
    "math_trigonometry": ["math_euclidean_geometry"],
    "math_analytical_geometry": ["math_functions_graphs", "math_euclidean_geometry"],
    "math_calculus_functions": ["math_functions_graphs"],
    "math_finance": ["math_algebra_numbers", "math_equations_inequalities"],
}


def resolve_vertical_parent_candidates(
    src_node: Dict[str, Any],
    all_nodes: List[Dict[str, Any]],
    target_grade: Optional[int] = None,
) -> List[Dict[str, Any]]:
    """Returns strictly discipline-pure lower-grade candidate nodes for src_node."""
    src_subj = src_node["subject_key"]
    src_gr = int(src_node["grade"])
    src_strand = classify_topic_strand(src_subj, src_node["topic_name"])

    grades_to_try = [target_grade] if target_grade is not None else list(range(src_gr - 1, 6, -1))

    for g in grades_to_try:
        if g is None or g >= src_gr or g < 7:
            continue
        g_str = str(g)
        # Prefer same subject first (e.g. Gr11 Accounting -> Gr10 Accounting)
        same_subj = [n for n in all_nodes if n["grade"] == g_str and n["subject_key"] == src_subj]
        if same_subj:
            if src_subj == "ems":
                fin = is_ems_financial_literacy(src_node["topic_name"])
                filtered = [n for n in same_subj if is_ems_financial_literacy(n["topic_name"]) == fin]
                if filtered:
                    same_subj = filtered
            elif src_subj == "natural_sciences":
                strand_exact = [n for n in same_subj if classify_topic_strand(n["subject_key"], n["topic_name"]) == src_strand]
                if strand_exact:
                    return strand_exact
            strand_matches = [n for n in same_subj if classify_topic_strand(n["subject_key"], n["topic_name"]) == src_strand]
            if strand_matches:
                return strand_matches
            mapped_strands = FET_TO_SENIOR_STRAND_MAP.get(src_strand, [])
            mapped_matches = [n for n in same_subj if classify_topic_strand(n["subject_key"], n["topic_name"]) in mapped_strands]
            if mapped_matches:
                return mapped_matches
            return same_subj

        # Otherwise step across FET -> Senior Phase boundary (Gr10 -> Gr9/8/7)
        allowed_subjs = ALLOWED_VERTICAL_SUBJECT_LINEAGES.get(src_subj, {src_subj}) - {src_subj}
        cross = [n for n in all_nodes if n["grade"] == g_str and n["subject_key"] in allowed_subjs]
        if cross:
            if src_subj == "accounting":
                cross = [n for n in cross if is_ems_financial_literacy(n["topic_name"])]
            elif src_subj == "business_studies":
                cross = [n for n in cross if not is_ems_financial_literacy(n["topic_name"])]
            elif src_subj == "physical_sciences":
                cross = [n for n in cross if not is_ns_life_and_living(n["topic_name"])]
            elif src_subj == "life_sciences":
                cross = [n for n in cross if is_ns_life_and_living(n["topic_name"])]

            mapped_strands = FET_TO_SENIOR_STRAND_MAP.get(src_strand, [])
            strand_filtered = [n for n in cross if classify_topic_strand(n["subject_key"], n["topic_name"]) in mapped_strands]
            if strand_filtered:
                return strand_filtered
            if cross:
                return cross

    return []


# Authoritative Cross-Discipline Quantitative Mathematics Tool Bridges
# Surfaced as optional secondary [Practice Grade X Maths Skill] chips on Science/Commerce regressions
QUANTITATIVE_MATH_TOOL_BRIDGES: List[Dict[str, Any]] = [
    {
        "bridge_id": "vectors_trig_components",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["vector", "newton", "work energy", "momentum"],
        "subskill_keywords": ["component", "incline", "angle", "bearing", "resolve", "friction", "tension", "work"],
        "target_node": "mathematics:10:trigonometry_1",
        "target_subskill_hint": "right_angled_triangle",
        "expected_grade": "10",
        "title": "Right-Angled Triangle Trig Ratios (sin, cos, tan)",
        "reason": "Resolving 2D force and work vectors relies on Grade 10 SOH-CAH-TOA component trigonometry.",
    },
    {
        "bridge_id": "kinematics_quadratic_formula",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["projectile", "motion in one dimension"],
        "subskill_keywords": ["time", "quadratic", "ground", "cliff", "catch", "simultaneous", "height"],
        "target_node": "mathematics:11:equations_and_inequalities",
        "target_subskill_hint": "14_quadratic_formula_rounded_two_decimals",
        "expected_grade": "11",
        "title": "Quadratic Formula for Kinematics Equations",
        "reason": "Solving Δy = v_i·Δt + ½a·Δt² for Δt requires the Grade 11 quadratic formula.",
    },
    {
        "bridge_id": "equilibrium_quadratic_kc",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["chemical equilibrium"],
        "subskill_keywords": ["kc", "rice", "equilibrium", "concentration", "quadratic", "unknown"],
        "target_node": "mathematics:11:equations_and_inequalities",
        "target_subskill_hint": "07_quadratic_algebraic_fraction_lcd",
        "expected_grade": "11",
        "title": "Algebraic Fractions & Quadratic Equations (Kc)",
        "reason": "Solving Kc equilibrium expressions for x requires clearing rational denominators and solving quadratics.",
    },
    {
        "bridge_id": "acids_bases_exponents_logs",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["acids and bases"],
        "subskill_keywords": ["ph", "hydronium", "hydroxide", "kw", "ka", "log"],
        "target_node": "mathematics:11:exponents_and_surds",
        "target_subskill_hint": "exponential_equation",
        "expected_grade": "11",
        "title": "Powers of 10 & Exponential Laws for pH",
        "reason": "Converting between [H3O+] = 10^(-pH) and Kw = 10^(-14) relies on Grade 11 exponent laws.",
    },
    {
        "bridge_id": "circuits_reciprocal_resistance",
        "source_subjects": ["physical_sciences", "natural_sciences"],
        "topic_keywords": ["electric circuit", "resistance", "series and parallel"],
        "subskill_keywords": ["parallel", "ohm", "internal", "current", "voltage", "power", "resistor"],
        "target_node": "mathematics:10:equations_and_inequalities",
        "target_subskill_hint": "44_literal_equation_reciprocal_fractions_resistance",
        "expected_grade": "10",
        "title": "Reciprocal Fractions & Literal Equations (1/Rp)",
        "reason": "Parallel resistor networks (1/Rp = 1/R1 + 1/R2) and V = IR rearrangements use Grade 10 literal equations.",
    },
    {
        "bridge_id": "stoichiometry_molar_ratios",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["quantitative aspects", "rate and extent", "electrochemical", "types of reaction", "ideal gas"],
        "subskill_keywords": ["mole", "limiting", "yield", "concentration", "volume", "mass", "titration", "gas"],
        "target_node": "mathematics:10:equations_and_inequalities",
        "target_subskill_hint": "39_literal_equation_linear_isolate_single_term",
        "expected_grade": "10",
        "title": "Proportional Ratios & Formula Rearrangement",
        "reason": "Stoichiometric mole ratios (n = m/M = cV) require proportional scaling and formula isolation.",
    },
    {
        "bridge_id": "waves_optics_formula_isolation",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["wave", "sound", "electromagnetic", "optics", "optical", "doppler"],
        "subskill_keywords": ["frequency", "wavelength", "doppler", "photon", "work_function", "snell", "speed"],
        "target_node": "mathematics:10:equations_and_inequalities",
        "target_subskill_hint": "39_literal_equation_linear_isolate_single_term",
        "expected_grade": "10",
        "title": "Isolating Variables in Rational Wave Formulas",
        "reason": "Rearranging v = fλ, E = hc/λ, and the Doppler equation relies on Grade 10 literal equation algebra.",
    },
    {
        "bridge_id": "electrostatics_scientific_notation",
        "source_subjects": ["physical_sciences"],
        "topic_keywords": ["electrostatics"],
        "subskill_keywords": ["coulomb", "electric_field", "charge", "nano", "micro", "force"],
        "target_node": "mathematics:10:exponents",
        "target_subskill_hint": "scientific",
        "expected_grade": "10",
        "title": "Scientific Notation & Negative Exponents (10^-9 C)",
        "reason": "Coulomb's Law with microcoulombs (10^-6) and nanocoulombs (10^-9) requires Grade 10 exponent laws.",
    },
    {
        "bridge_id": "accounting_vat_percentages",
        "source_subjects": ["accounting"],
        "topic_keywords": ["vat", "value added", "valued added", "analysis and int"],
        "subskill_keywords": ["vat", "inclusive", "exclusive", "mark_up", "markup", "percentage", "ratio", "indicator"],
        "target_node": "mathematics:9:fractions",
        "target_subskill_hint": "percentage",
        "expected_grade": "9",
        "title": "Percentages, Fractions & Mark-Up Ratios (15/115 vs 15/100)",
        "reason": "Extracting VAT from VAT-inclusive totals (× 15/115) and mark-up percentages relies on Grade 9 fraction proportions.",
    },
    {
        "bridge_id": "accounting_depreciation_decay",
        "source_subjects": ["accounting"],
        "topic_keywords": ["fixed", "tangible", "disposal", "managing resources"],
        "subskill_keywords": ["depreciation", "diminishing", "carrying", "cost_price", "pro_rata", "disposal"],
        "target_node": "mathematics:11:finance_growth_and_decay",
        "target_subskill_hint": "depreciation",
        "expected_grade": "11",
        "title": "Straight-Line & Reducing-Balance Depreciation Math",
        "reason": "Calculating pro-rata and diminishing-balance asset depreciation parallels Mathematics financial decay.",
    },
    {
        "bridge_id": "accounting_cost_breakeven",
        "source_subjects": ["accounting"],
        "topic_keywords": ["cost accounting", "manufacturing", "budget"],
        "subskill_keywords": ["break_even", "breakeven", "unit_cost", "variable", "fixed", "variance"],
        "target_node": "mathematics:10:equations_and_inequalities",
        "target_subskill_hint": "38_word_problem_financial_fixed_variable_cost",
        "expected_grade": "10",
        "title": "Break-Even Fixed & Variable Cost Equations",
        "reason": "Break-even volume FC / (SP - VC) models total revenue equal to fixed plus variable cost.",
    },
    {
        "bridge_id": "lifesciences_genetics_probability",
        "source_subjects": ["life_sciences"],
        "topic_keywords": ["genetics", "population ecology"],
        "subskill_keywords": ["ratio", "probability", "punnett", "percentage", "mark_recapture", "estimate"],
        "target_node": "mathematics:10:probability",
        "target_subskill_hint": "probability",
        "expected_grade": "10",
        "title": "Probability Ratios & Proportional Sampling",
        "reason": "Punnett phenotypic probabilities and Petersen mark-recapture estimates rely on Grade 10 probability & ratios.",
    },
]


def find_math_tool_bridge(
    subject_key: str,
    grade: str,
    topic_name: str,
    subskill_id: str = "",
    misconception_tags: Optional[List[str]] = None,
    nodes: Optional[Dict[str, Any]] = None,
) -> Optional[Dict[str, Any]]:
    """Finds an optional secondary Mathematics skill bridge for quantitative Science/Commerce topics."""
    if subject_key in ("mathematics", "technical_mathematics", "mathematical_literacy"):
        return None
    t_low = (topic_name or "").lower()
    sub_low = (subskill_id or "").lower() + " " + " ".join(misconception_tags or []).lower()
    src_gr = int(grade) if str(grade).isdigit() else 10

    best = None
    best_score = 0
    for rule in QUANTITATIVE_MATH_TOOL_BRIDGES:
        if subject_key not in rule["source_subjects"]:
            continue
        if not any(tk in t_low for tk in rule["topic_keywords"]):
            continue
        exp_gr = int(rule["expected_grade"])
        # Do not point a Grade 10 learner to a Grade 11 Maths topic; downgrade to Gr10 equivalent if needed
        score = 2
        score += sum(3 for sk in rule["subskill_keywords"] if sk in sub_low)
        if score > best_score:
            best_score = score
            best = dict(rule)

    if not best:
        return None

    tgt_node_id = best["target_node"]
    exp_gr = int(best["expected_grade"])
    if exp_gr > src_gr:
        # Step down target node to src_gr if available
        parts = tgt_node_id.split(":")
        downgraded = f"{parts[0]}:{src_gr}:{parts[2]}"
        if nodes and downgraded in nodes:
            tgt_node_id = downgraded
            exp_gr = src_gr
        elif nodes and f"mathematics:{src_gr}:equations_and_inequalities" in nodes:
            tgt_node_id = f"mathematics:{src_gr}:equations_and_inequalities"
            exp_gr = src_gr

    resolved_sub = best["target_subskill_hint"]
    tgt_topic_name = tgt_node_id.split(":")[-1].replace("_", " ").title()
    tgt_subj_name = "Mathematics"
    if nodes and tgt_node_id in nodes:
        tnode = nodes[tgt_node_id]
        tgt_topic_name = tnode["topic_name"]
        tgt_subj_name = tnode["subject"]
        subs = tnode.get("subskills", [])
        if resolved_sub not in subs:
            matches = [s for s in subs if resolved_sub in s.lower()]
            resolved_sub = matches[0] if matches else (subs[0] if subs else "")

    return {
        "bridge_id": best["bridge_id"],
        "target_node": tgt_node_id,
        "target_subject": tgt_subj_name,
        "target_grade": str(exp_gr),
        "target_topic": tgt_topic_name,
        "target_subskill": resolved_sub,
        "expected_grade": str(exp_gr),
        "title": best["title"],
        "reason": best["reason"],
    }


# Clean curated horizontal bridge pairings (same grade, genuinely synergistic disciplines ONLY)
CURATED_HORIZONTAL_SYNERGIES: List[Tuple[str, str, str, str, str]] = [
    # (subj_a, strand_a, subj_b, strand_b, relationship)
    ("mathematics", "math_trigonometry", "physical_sciences", "phys_mechanics", "2D vector resolution & inclined-plane trigonometry"),
    ("mathematics", "math_equations_inequalities", "physical_sciences", "chem_chemical_change", "Quadratic & rational equations in stoichiometry and equilibrium"),
    ("mathematics", "math_functions_graphs", "physical_sciences", "phys_mechanics", "Gradient & area-under-curve kinematics graph interpretation"),
    ("mathematics", "math_calculus_functions", "physical_sciences", "phys_mechanics", "Instantaneous rate of change in kinematics (v = dx/dt, a = dv/dt)"),
    ("mathematics", "math_trigonometry", "technical_mathematics", "math_trigonometry", "Shared trigonometric identities & angular mechanics"),
    ("mathematics", "math_calculus_functions", "technical_mathematics", "math_calculus_functions", "Applied differentiation & integration modeling"),
    ("mathematics", "math_finance", "mathematical_literacy", "mlit_finance", "Compound interest, inflation & depreciation modeling"),
    ("mathematics", "math_finance", "accounting", "acc_fixed_assets", "Straight-line & diminishing-balance asset depreciation"),
    ("mathematics", "math_statistics_data", "mathematical_literacy", "mlit_data", "Quartiles, ogives, box-and-whisker & bivariate data analysis"),
    ("mathematics", "math_probability", "life_sciences", "life_cells_genetics", "Mendelian inheritance ratios & probability trees"),
    ("accounting", "acc_ethics_control", "business_studies", "bs_ethics_legislation", "Corporate governance, King Code ethics & internal controls"),
    ("accounting", "acc_budgeting", "business_studies", "bs_functions_operations", "Financial function budgeting & operational resource allocation"),
    ("physical_sciences", "chem_matter_materials", "life_sciences", "life_cells_genetics", "Biomolecular bonding, water polarity & macromolecule chemistry"),
    ("natural_sciences", "ns_energy_change", "mathematics", "math_equations_inequalities", "Formula substitution & proportional relationships in energy systems"),
    ("ems", "ems_fin_concepts_budgets", "mathematics", "math_algebra_numbers", "Percentages, ratios & arithmetic in household and business budgets"),
]
