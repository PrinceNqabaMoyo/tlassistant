"""
Prerequisite Tree Service — Cross-Grade Prerequisite Lineage & Adaptive Descent
==============================================================================
Defines the cross-grade dependency graph across grades 7–12 for Mathematics,
Commercial Sciences (EMS/Accounting), and Natural/Physical Sciences.

Enforces Vertical Slicing:
When a student in Grade 11 struggles on a compound topic (e.g. Quadratic Equations),
this service enables the adaptive progression engine to step down the grade ladder
(Grade 10 Trinomials -> Grade 9 Common Factors -> Grade 8 Directed Integers -> Grade 7 Number Bonds)
rather than endlessly drilling the failing compound question.
"""

from typing import Dict, Any, List, Optional
import json
import pathlib
import re

_GRAPH_PATH = pathlib.Path(__file__).resolve().parent.parent / "data" / "curriculum_concept_graph.json"
CONCEPT_GRAPH: Dict[str, Any] = {}
_GRAPH_MTIME: float = 0.0


def _ensure_concept_graph_loaded() -> Dict[str, Any]:
    global CONCEPT_GRAPH, _GRAPH_MTIME
    if _GRAPH_PATH.exists():
        try:
            mtime = _GRAPH_PATH.stat().st_mtime
            if not CONCEPT_GRAPH or mtime > _GRAPH_MTIME:
                with open(_GRAPH_PATH, "r", encoding="utf-8") as _f:
                    CONCEPT_GRAPH = json.load(_f)
                _GRAPH_MTIME = mtime
        except Exception:
            pass
    return CONCEPT_GRAPH


_ensure_concept_graph_loaded()


def canonical_node_id(subject: str, grade: Any, topic: str) -> str:
    """Computes the deterministic canonical node identifier for the 458-topic concept graph."""
    s = re.sub(r"[^a-z0-9]+", "_", str(subject or "").strip().lower()).strip("_")
    if "economic" in s or "ems" in s:
        s = "ems"
    elif "math" in s and "lit" not in s and "tech" not in s:
        s = "mathematics"
    elif "math" in s and "lit" in s:
        s = "mathematical_literacy"
    elif "math" in s and "tech" in s:
        s = "technical_mathematics"
    elif "physic" in s:
        s = "physical_sciences"
    elif "life" in s:
        s = "life_sciences"
    elif "natural" in s:
        s = "natural_sciences"
    elif "account" in s:
        s = "accounting"
    elif "business" in s:
        s = "business_studies"
    g = str(grade or "").strip()
    t = re.sub(r"[^a-z0-9]+", "_", str(topic or "").strip().lower()).strip("_")
    return f"{s}:{g}:{t}"


# Declarative Cross-Grade Dependency Graph
# Key: (subject_normalized, grade_str, topic_normalized)
PREREQUISITE_GRAPH: Dict[str, Dict[str, Any]] = {
    # ── Grade 12 Mathematics ──
    "mathematics:12:calculus": {
        "target_grade": "11",
        "target_topic": "Functions",
        "target_subskill": "parabola_hyperbola_exponential",
        "gap_title": "Function graphs & average gradient (Grade 11)",
        "explanation": "Calculus limits and first derivatives require solid fluency in algebraic function notation, tangents, and average gradients.",
        "micro_drill_title": "Grade 11 Function Gradient Micro-Drill",
        "route": "grade11_functions_practice",
    },
    "mathematics:12:differential calculus": {
        "target_grade": "11",
        "target_topic": "Functions",
        "target_subskill": "parabola_hyperbola_exponential",
        "gap_title": "Function graphs & average gradient (Grade 11)",
        "explanation": "Calculus limits and first derivatives require solid fluency in algebraic function notation, tangents, and average gradients.",
        "micro_drill_title": "Grade 11 Function Gradient Micro-Drill",
        "route": "grade11_functions_practice",
    },
    "mathematics:12:trigonometry": {
        "target_grade": "11",
        "target_topic": "Trigonometry",
        "target_subskill": "reduction_formulae",
        "gap_title": "Trig reduction formulae & identities (Grade 11)",
        "explanation": "Grade 12 compound and double-angle formulas expand on Grade 11 CAST diagram reduction and basic quotient/square identities.",
        "micro_drill_title": "Grade 11 Trig Reductions Micro-Drill",
        "route": "grade11_trigonometry_practice",
    },
    "mathematics:12:patterns, sequences and series": {
        "target_grade": "11",
        "target_topic": "Patterns and Sequences",
        "target_subskill": "quadratic_patterns",
        "gap_title": "Quadratic number patterns & second differences (Grade 11)",
        "explanation": "Arithmetic and Geometric series summation formulas require isolating common differences (d) and ratios (r) mastered in Grade 11.",
        "micro_drill_title": "Grade 11 Quadratic Patterns Micro-Drill",
        "route": "grade11_patterns_sequences_practice",
    },

    # ── Grade 11 Mathematics ──
    "mathematics:11:quadratic equations": {
        "target_grade": "10",
        "target_topic": "Algebraic Expressions",
        "target_subskill": "trinomial_factorisation",
        "gap_title": "Trinomial factorisation (Grade 10)",
        "explanation": "Solving quadratic equations by factorisation requires finding factors of ac that sum to b: ax² + bx + c = 0.",
        "micro_drill_title": "Grade 10 Trinomial Factorisation Micro-Drill",
        "route": "grade10_algebraic_expressions_practice",
    },
    "mathematics:11:equations and inequalities": {
        "target_grade": "10",
        "target_topic": "Algebraic Expressions",
        "target_subskill": "trinomial_factorisation",
        "gap_title": "Trinomial factorisation & difference of squares (Grade 10)",
        "explanation": "Grade 11 quadratic equations and inequalities depend on Grade 10 factorisation techniques.",
        "micro_drill_title": "Grade 10 Factorisation Micro-Drill",
        "route": "grade10_algebraic_expressions_practice",
    },
    "mathematics:11:exponents and surds": {
        "target_grade": "10",
        "target_topic": "Exponents",
        "target_subskill": "exponent_laws",
        "gap_title": "Index laws & rational exponents (Grade 10)",
        "explanation": "Surd simplification and exponential equations require integer exponent rules (xᵃ × xᵇ = xᵃ⁺ᵇ, (xᵃ)ᵇ = xᵃᵇ).",
        "micro_drill_title": "Grade 10 Exponent Laws Micro-Drill",
        "route": "grade10_exponents_practice",
    },
    "mathematics:11:analytical geometry": {
        "target_grade": "10",
        "target_topic": "Analytical Geometry",
        "target_subskill": "distance_midpoint_gradient",
        "gap_title": "Distance, midpoint & gradient formulas (Grade 10)",
        "explanation": "Inclination of a line and parallel/perpendicular slopes build on coordinate geometry fundamentals.",
        "micro_drill_title": "Grade 10 Coordinate Geometry Micro-Drill",
        "route": "grade10_analytical_geometry_practice",
    },
    "mathematics:11:trigonometry": {
        "target_grade": "10",
        "target_topic": "Trigonometry",
        "target_subskill": "soh_cah_toa",
        "gap_title": "Right-angled triangle trig definitions (Grade 10)",
        "explanation": "Working in Cartesian quadrants requires sin θ = y/r, cos θ = x/r, tan θ = y/x.",
        "micro_drill_title": "Grade 10 Trig Ratios Micro-Drill",
        "route": "grade10_trigonometry1_practice",
    },

    # ── Grade 10 Mathematics ──
    "mathematics:10:algebraic expressions": {
        "target_grade": "9",
        "target_topic": "Algebraic Expressions",
        "target_subskill": "common_factors_and_binomials",
        "gap_title": "Common monomial factor extraction (Grade 9)",
        "explanation": "Factoring quadratic expressions requires finding the highest common factor (HCF) and grouping terms.",
        "micro_drill_title": "Grade 9 Common Factors Micro-Drill",
        "route": "grade9_algebraic_expressions_practice",
    },
    "mathematics:10:equations and inequalities": {
        "target_grade": "9",
        "target_topic": "Algebraic Equations",
        "target_subskill": "linear_equations_with_brackets",
        "gap_title": "Linear equations with fractions & brackets (Grade 9)",
        "explanation": "Solving quadratic or simultaneous equations requires isolating variables and balancing operations across the equals sign.",
        "micro_drill_title": "Grade 9 Linear Equations Micro-Drill",
        "route": "grade9_algebraic_equations_practice",
    },
    "mathematics:10:exponents": {
        "target_grade": "9",
        "target_topic": "Exponents",
        "target_subskill": "laws_of_exponents",
        "gap_title": "Product & quotient exponent laws (Grade 9)",
        "explanation": "Handling algebraic powers with negative indices requires the Grade 9 exponent laws.",
        "micro_drill_title": "Grade 9 Exponent Laws Micro-Drill",
        "route": "grade9_exponents_practice",
    },
    "mathematics:10:trigonometry": {
        "target_grade": "9",
        "target_topic": "Geometry of 2D Shapes",
        "target_subskill": "pythagoras_theorem",
        "gap_title": "Theorem of Pythagoras (Grade 9)",
        "explanation": "Calculating hypotenuse, adjacent, and opposite sides in right-angled triangles relies on a² + b² = c².",
        "micro_drill_title": "Grade 9 Pythagoras Theorem Micro-Drill",
        "route": "grade9_geometry_2d_practice",
    },

    # ── Grade 9 Mathematics ──
    "mathematics:9:algebraic expressions": {
        "target_grade": "8",
        "target_topic": "Algebraic Expressions",
        "target_subskill": "like_terms_and_distributive_law",
        "gap_title": "Like terms & distributive law (Grade 8)",
        "explanation": "Expanding binomial products requires distributing terms across brackets: a(b + c) = ab + ac.",
        "micro_drill_title": "Grade 8 Distributive Law Micro-Drill",
        "route": "grade8_algebraic_expressions_practice",
    },
    "mathematics:9:algebraic equations": {
        "target_grade": "8",
        "target_topic": "Algebraic Equations",
        "target_subskill": "linear_equations_integers",
        "gap_title": "Solving linear equations with directed integers (Grade 8)",
        "explanation": "Balancing equations with inverse operations requires confidence in signed integer arithmetic.",
        "micro_drill_title": "Grade 8 Integer Equations Micro-Drill",
        "route": "grade8_algebraic_equations_practice",
    },
    "mathematics:9:exponents": {
        "target_grade": "8",
        "target_topic": "Exponents",
        "target_subskill": "repeated_multiplication_powers",
        "gap_title": "Repeated multiplication & power notation (Grade 8)",
        "explanation": "Understanding that 2⁴ = 2 × 2 × 2 × 2 is essential before combining indices.",
        "micro_drill_title": "Grade 8 Power Notation Micro-Drill",
        "route": "grade8_exponents_practice",
    },

    # ── Grade 8 Mathematics ──
    "mathematics:8:algebraic expressions": {
        "target_grade": "7",
        "target_topic": "Whole Numbers",
        "target_subskill": "order_of_operations_bodmas",
        "gap_title": "Order of operations / BODMAS (Grade 7)",
        "explanation": "Evaluating algebraic expressions requires strict order of operations: Brackets, Orders/Powers, Division, Multiplication, Addition, Subtraction.",
        "micro_drill_title": "Grade 7 BODMAS Micro-Drill",
        "route": "grade7_whole_numbers_practice",
    },
    "mathematics:8:integers": {
        "target_grade": "7",
        "target_topic": "Whole Numbers",
        "target_subskill": "number_bonds_addition_subtraction",
        "gap_title": "Number bonds & number line arithmetic (Grade 7)",
        "explanation": "Directed integer arithmetic (+ and - signs) builds on whole number distance and number line direction.",
        "micro_drill_title": "Grade 7 Number Bonds Micro-Drill",
        "route": "grade7_whole_numbers_practice",
    },
    "mathematics:8:exponents": {
        "target_grade": "7",
        "target_topic": "Exponents",
        "target_subskill": "squares_cubes_quickfacts",
        "gap_title": "Mental squares & cubes (Grade 7)",
        "explanation": "Fluency with exponents requires instant recall of perfect squares (1² to 15²) and perfect cubes (1³ to 6³).",
        "micro_drill_title": "Grade 7 Squares & Cubes Micro-Drill",
        "route": "grade7_exponents_practice",
    },

    # ── Commercial Sciences (EMS / Accounting) ──
    "accounting:11:partnerships": {
        "target_grade": "10",
        "target_topic": "Sole Trader",
        "target_subskill": "general_ledger_trading_profit_loss",
        "gap_title": "General Ledger & Profit Calculation (Grade 10)",
        "explanation": "Partnership accounting divides net profit calculated through sole trader ledger accounts.",
        "micro_drill_title": "Grade 10 Sole Trader Ledger Micro-Drill",
        "route": "grade10_accounting_sole_trader_practice",
    },
    "accounting:11:bank reconciliation": {
        "target_grade": "10",
        "target_topic": "Sole Trader",
        "target_subskill": "crj_cpj_bank_columns",
        "gap_title": "Cash Receipts & Payments Journals (Grade 10)",
        "explanation": "Bank reconciliation requires comparing the CRJ and CPJ bank columns with the monthly bank statement.",
        "micro_drill_title": "Grade 10 Cash Journals Micro-Drill",
        "route": "grade10_accounting_sole_trader_practice",
    },
    "accounting:10:sole trader": {
        "target_grade": "9",
        "target_topic": "EMS Financial Literacy",
        "target_subskill": "crj_cpj_debtors_creditors",
        "gap_title": "Subsidiary Journals & General Ledger (Grade 9 EMS)",
        "explanation": "Sole trader financial accounting requires classifying source documents into CRJ, CPJ, DJ, and CJ.",
        "micro_drill_title": "Grade 9 EMS Journals Micro-Drill",
        "route": "grade9_ems_practice",
    },
    "ems:9:financial literacy": {
        "target_grade": "8",
        "target_topic": "EMS Financial Literacy",
        "target_subskill": "accounting_equation_a_oe_l",
        "gap_title": "The Accounting Equation: A = OE + L (Grade 8 EMS)",
        "explanation": "Recording journal transactions requires understanding effect on Assets, Owner's Equity, and Liabilities.",
        "micro_drill_title": "Grade 8 Accounting Equation Micro-Drill",
        "route": "grade8_ems_practice",
    },
    "ems:8:financial literacy": {
        "target_grade": "7",
        "target_topic": "EMS Financial Literacy",
        "target_subskill": "personal_and_business_budgets",
        "gap_title": "Income, Expenses & Personal Budgets (Grade 7 EMS)",
        "explanation": "Understanding owner's capital and net profit starts with calculating income vs. operational expenditure.",
        "micro_drill_title": "Grade 7 EMS Budgets Micro-Drill",
        "route": "grade7_ems_practice",
    },

    # ── Sciences (Natural Sciences & Physical Sciences) ──
    "physical sciences:11:newton's laws": {
        "target_grade": "10",
        "target_topic": "Mechanics",
        "target_subskill": "vectors_and_scalars",
        "gap_title": "Vector resolution & free-body diagrams (Grade 10)",
        "explanation": "Newton's second law (F_net = ma) requires resolving force vectors into horizontal and vertical components.",
        "micro_drill_title": "Grade 10 Force Vectors Micro-Drill",
        "route": "grade10_physics_mechanics_practice",
    },
    "physical sciences:11:stoichiometry": {
        "target_grade": "10",
        "target_topic": "Chemical Change",
        "target_subskill": "mole_concept_molar_mass",
        "gap_title": "Mole concept & molar mass (Grade 10)",
        "explanation": "Limiting reagents and percentage yields rely directly on calculating molar mass (n = m/M).",
        "micro_drill_title": "Grade 10 Mole Concept Micro-Drill",
        "route": "grade10_chemistry_mole_practice",
    },
    "physical sciences:10:mechanics": {
        "target_grade": "9",
        "target_topic": "Forces and Motion",
        "target_subskill": "speed_velocity_acceleration",
        "gap_title": "Speed, velocity & acceleration basics (Grade 9 NS)",
        "explanation": "Kinematics equations of motion require intuitive understanding of change in position over time (v = Δx/Δt).",
        "micro_drill_title": "Grade 9 Forces & Motion Micro-Drill",
        "route": "grade9_ns_practice",
    },
}


def normalize_key(subject: str, grade: str, topic: str) -> str:
    """Normalize subject, grade, and topic into lookup key."""
    norm_subj = str(subject or '').strip().lower()
    if 'math' in norm_subj and 'lit' not in norm_subj and 'tech' not in norm_subj:
        norm_subj = 'mathematics'
    elif 'account' in norm_subj:
        norm_subj = 'accounting'
    elif 'ems' in norm_subj:
        norm_subj = 'ems'
    elif 'physic' in norm_subj:
        norm_subj = 'physical sciences'

    norm_grade = str(grade or '').strip()
    norm_topic = str(topic or '').strip().lower()

    # Match aliases
    if 'quadratic' in norm_topic or 'inequal' in norm_topic or 'equation' in norm_topic:
        if norm_grade == '11':
            norm_topic = 'quadratic equations'
        elif norm_grade == '10':
            norm_topic = 'equations and inequalities'
    elif 'exponent' in norm_topic or 'surd' in norm_topic or 'power' in norm_topic:
        if norm_grade == '11':
            norm_topic = 'exponents and surds'
        else:
            norm_topic = 'exponents'
    elif 'trig' in norm_topic:
        norm_topic = 'trigonometry'
    elif 'calculus' in norm_topic:
        norm_topic = 'calculus'
    elif 'sole trader' in norm_topic or 'ledger' in norm_topic:
        norm_topic = 'sole trader'
    elif 'partner' in norm_topic:
        norm_topic = 'partnerships'
    elif 'reconcil' in norm_topic:
        norm_topic = 'bank reconciliation'
    elif 'financial lit' in norm_topic:
        norm_topic = 'financial literacy'
    elif 'whole' in norm_topic or 'number' in norm_topic:
        norm_topic = 'whole numbers'

    return f"{norm_subj}:{norm_grade}:{norm_topic}"


def resolve_topic_node(subject: str, grade: Any, topic: str) -> Optional[Dict[str, Any]]:
    """Resolves (subject, grade, topic) to its authoritative node in curriculum_concept_graph.json v2.0."""
    graph = _ensure_concept_graph_loaded()
    nodes = graph.get("nodes", {})
    if not nodes:
        return None
    can_id = canonical_node_id(subject, grade, topic)
    if can_id in nodes:
        return nodes[can_id]

    subj_prefix = can_id.split(":")[0]
    g_str = str(grade or "").strip()
    t_low = str(topic or "").strip().lower()
    # Scoped fuzzy match within (subject_key, grade)
    best = None
    best_overlap = 0
    t_words = set(re.findall(r"[a-z0-9]{3,}", t_low))
    for k, n in nodes.items():
        if n.get("grade") != g_str or not k.startswith(subj_prefix + ":"):
            continue
        n_name = n.get("topic_name", "").lower()
        if t_low and (t_low in n_name or n_name in t_low):
            return n
        nw = set(re.findall(r"[a-z0-9]{3,}", n_name))
        ov = len(t_words & nw)
        if ov > best_overlap:
            best_overlap = ov
            best = n
    if best:
        return best
    # Fallback to first topic in (subject_key, grade)
    for k, n in nodes.items():
        if n.get("grade") == g_str and k.startswith(subj_prefix + ":"):
            return n
    return None


def get_topic_handoff_frontier(
    subject: str,
    grade: Any,
    topic: str,
    diagnostic_pct: Optional[float] = None,
) -> Optional[Dict[str, Any]]:
    """Returns the Grade G-1 -> Grade G handoff frontier and Diagnostic-to-Frontier entry cursor."""
    node = resolve_topic_node(subject, grade, topic)
    if not node:
        return None

    subs = node.get("subskills", [])
    h_idx = int(node.get("handoff_entry_index", 0))
    ex_idx = int(node.get("exam_synthesis_start_index", max(1, int(len(subs) * 0.72))))
    h_sub = node.get("handoff_entry_subskill") or (subs[h_idx] if h_idx < len(subs) else subs[0])
    ex_sub = node.get("exam_synthesis_entry_subskill") or (subs[ex_idx] if ex_idx < len(subs) else subs[-1])
    prov = node.get("subskill_provenance", [])

    if diagnostic_pct is not None:
        pct = float(diagnostic_pct)
        if pct >= 80.0:
            rec_stage = "assessment"
            rec_idx = ex_idx
            rec_sub = ex_sub
        elif pct >= 60.0:
            rec_stage = "practice"
            rec_idx = h_idx
            rec_sub = h_sub
        else:
            rec_stage = "scaffold"
            rec_idx = 0
            rec_sub = subs[0] if subs else ""
    else:
        rec_stage = "practice"
        rec_idx = h_idx
        rec_sub = h_sub

    return {
        "node_id": node.get("node_id"),
        "subject": node.get("subject"),
        "subject_key": node.get("subject_key"),
        "grade": str(node.get("grade")),
        "topic": node.get("topic_name"),
        "total_subskills": len(subs),
        "handoff_entry_index": h_idx,
        "handoff_entry_subskill": h_sub,
        "exam_synthesis_start_index": ex_idx,
        "exam_synthesis_entry_subskill": ex_sub,
        "prior_grade_bridge_subskills": subs[:h_idx],
        "recommended_stage": rec_stage,
        "recommended_start_index": rec_idx,
        "recommended_start_subskill": rec_sub,
        "subskill_provenance": prov,
        "math_tool_bridge": node.get("math_tool_bridge"),
    }


def resolve_archetype_regression(
    subject: str,
    grade: Any,
    topic: str,
    failing_subskill: str = "",
    consecutive_errors: int = 1,
    misconception_tags: Optional[List[str]] = None,
    missed_criteria: Optional[List[str]] = None,
) -> Optional[Dict[str, Any]]:
    """Misconception- & step-keyword-aware brick selector on the Concept-DAG v2.0.

    - Strike 1 (consecutive_errors <= 1): targets same-grade component subskill (unless already in bridge).
    - Strike 2 (consecutive_errors == 2): steps down to Grade G-1 prerequisite brick specific to the archetype.
    - Strike 3+ (consecutive_errors >= 3): steps down to deep_root_prerequisite (Grade G-2) if available.
    - Attaches optional secondary `math_tool_bridge` for quantitative Science/Commerce topics.
    """
    graph = _ensure_concept_graph_loaded()
    nodes = graph.get("nodes", {})
    node = resolve_topic_node(subject, grade, topic)
    if not node:
        return None

    from app.data.curated_subject_strands import find_math_tool_bridge

    subs = node.get("subskills", [])
    ap = node.get("archetype_prerequisites") or {}
    h_idx = int(node.get("handoff_entry_index", 0))
    ex_idx = int(node.get("exam_synthesis_start_index", 0))
    src_gr = int(node.get("grade", 10))

    effective_sub = str(failing_subskill or "").strip()
    if not effective_sub or effective_sub not in subs:
        effective_sub = subs[ex_idx] if ex_idx < len(subs) else (subs[-1] if subs else "")

    sub_idx = subs.index(effective_sub) if effective_sub in subs else ex_idx
    bricks = list(ap.get(effective_sub, []))

    # If failing subskill is an early bridge item without its own bricks, synthesize vertical descent brick
    if not bricks:
        v_edge = graph.get("vertical_prerequisites", {}).get(node["node_id"])
        if v_edge:
            bricks = [{
                "brick_role": "prior_grade_prerequisite",
                "expected_grade": str(v_edge.get("expected_grade") or v_edge.get("target_grade")),
                "target_node": v_edge["target_node"],
                "target_subject": v_edge.get("target_subject") or node["subject"],
                "target_grade": str(v_edge["target_grade"]),
                "target_topic": v_edge["target_topic"],
                "target_subskill": v_edge["target_subskill"],
                "concept_label": v_edge.get("gap_title") or v_edge["target_topic"],
                "trigger_keywords": [],
            }]
        elif subs:
            bricks = [{
                "brick_role": "same_grade_component",
                "expected_grade": str(src_gr),
                "target_node": node["node_id"],
                "target_subject": node["subject"],
                "target_grade": str(src_gr),
                "target_topic": node["topic_name"],
                "target_subskill": subs[0],
                "concept_label": f"Core foundation ({node['topic_name']})",
                "trigger_keywords": [],
            }]

    if not bricks:
        return None

    signal_text = " ".join((misconception_tags or []) + (missed_criteria or []) + [effective_sub]).lower()
    signal_tokens = set(re.findall(r"[a-z0-9]{3,}", signal_text))

    already_in_bridge = sub_idx < h_idx
    if consecutive_errors <= 1 and not already_in_bridge:
        desired_roles = ("same_grade_component", "prior_grade_prerequisite", "deep_root_prerequisite")
    elif consecutive_errors == 2 or (consecutive_errors <= 2 and already_in_bridge):
        desired_roles = ("prior_grade_prerequisite", "deep_root_prerequisite", "same_grade_component")
    else:
        desired_roles = ("deep_root_prerequisite", "prior_grade_prerequisite", "same_grade_component")

    chosen = None
    for role in desired_roles:
        role_cands = [b for b in bricks if b.get("brick_role") == role]
        if not role_cands:
            continue
        best_b = role_cands[0]
        best_sc = -1.0
        for b in role_cands:
            kw_toks = set(b.get("trigger_keywords") or []) | set(re.findall(r"[a-z0-9]{3,}", str(b.get("target_subskill", "")).lower()))
            sc = len(signal_tokens & kw_toks) * 5.0
            if sc > best_sc:
                best_sc = sc
                best_b = b
        chosen = dict(best_b)
        break

    if not chosen:
        chosen = dict(bricks[0])

    # Normalize expected_grade for same_grade_component vs prior_grade_prerequisite
    t_node_id = chosen.get("target_node", node["node_id"])
    t_subj_key = t_node_id.split(":")[0]
    if chosen.get("brick_role") == "same_grade_component":
        exp_gr = str(chosen.get("expected_grade") or src_gr)
        action = "regress_intra_topic_foundation"
    else:
        exp_gr = str(chosen.get("expected_grade") or chosen.get("target_grade") or max(7, src_gr - 1))
        action = "regress_to_prerequisite"

    math_bridge = find_math_tool_bridge(
        subject_key=node.get("subject_key") or node["node_id"].split(":")[0],
        grade=str(src_gr),
        topic_name=node["topic_name"],
        subskill_id=effective_sub,
        misconception_tags=misconception_tags,
        nodes=nodes,
    )

    explanation = (
        f"Stepping to foundational skill: {chosen.get('concept_label')} "
        f"before returning to Grade {src_gr} {node['topic_name']}."
    )

    return {
        "action": action,
        "brick_role": chosen.get("brick_role", "prior_grade_prerequisite"),
        "expected_grade": exp_gr,
        "concept_label": chosen.get("concept_label") or chosen.get("target_topic"),
        "gap_title": chosen.get("concept_label") or chosen.get("target_topic"),
        "subject_key": t_subj_key,
        "target_node": t_node_id,
        "target_subject": chosen.get("target_subject") or node["subject"],
        "target_grade": str(chosen.get("target_grade") or exp_gr),
        "target_topic": chosen.get("target_topic") or node["topic_name"],
        "target_subskill": chosen.get("target_subskill") or "",
        "explanation": explanation,
        "micro_drill_title": f"Grade {chosen.get('target_grade') or exp_gr} {chosen.get('target_topic')} Prerequisite Drill",
        "math_tool_bridge": math_bridge,
    }


def get_prerequisite(subject: str, grade: str, topic: str, subskill: Optional[str] = None) -> Optional[Dict[str, Any]]:
    """Look up direct prerequisite for the given subject, grade, and topic across all 458 topics.
    When `subskill` is supplied, returns the archetype-specific prior-grade prerequisite brick.
    """
    graph = _ensure_concept_graph_loaded()
    if subskill:
        arch_reg = resolve_archetype_regression(
            subject=subject,
            grade=grade,
            topic=topic,
            failing_subskill=subskill,
            consecutive_errors=2,
        )
        if arch_reg and int(arch_reg.get("target_grade", 99)) < int(str(grade) if str(grade).isdigit() else 10):
            return arch_reg

    can_id = canonical_node_id(subject, grade, topic)
    vert_edges = graph.get("vertical_prerequisites", {})
    if can_id in vert_edges:
        return dict(vert_edges[can_id])

    # Legacy curated key lookup
    key = normalize_key(subject, grade, topic)
    if key in PREREQUISITE_GRAPH:
        return dict(PREREQUISITE_GRAPH[key])

    # Fallback fuzzy scan across concept graph vertical edges
    norm_topic = str(topic or '').lower()
    for graph_key, data in vert_edges.items():
        k_subj, k_grade, k_topic = graph_key.split(':', 2)
        if str(grade) == k_grade and k_subj in can_id:
            if k_topic in norm_topic or norm_topic in k_topic:
                return dict(data)

    # Fallback fuzzy scan across legacy curated graph
    for graph_key, data in PREREQUISITE_GRAPH.items():
        k_subj, k_grade, k_topic = graph_key.split(':', 2)
        if str(grade) == k_grade and k_subj in str(subject).lower():
            if k_topic in norm_topic or norm_topic in k_topic:
                return dict(data)

    return None


def get_intra_topic_foundation(
    subject: str,
    grade: str,
    topic: str,
    failing_subskill: Optional[str] = None
) -> Optional[Dict[str, Any]]:
    """Retrieves the K/R foundation subskill for intra-topic first-principles regression (MV-6)."""
    can_id = canonical_node_id(subject, grade, topic)
    nodes = CONCEPT_GRAPH.get("nodes", {})
    node = nodes.get(can_id)
    if not node:
        # Fuzzy scan
        for k, n in nodes.items():
            if n.get("grade") == str(grade) and (topic.lower() in n.get("topic_name", "").lower() or n.get("topic_name", "").lower() in topic.lower()):
                node = n
                break
                
    if not node:
        return None

    clusters = node.get("clusters", [])
    if not clusters:
        return None

    # Find the specific cluster containing the failing subskill
    target_cluster = None
    if failing_subskill:
        for c in clusters:
            if failing_subskill in c.get("subskills", []):
                target_cluster = c
                break

    # If failing subskill is already the foundation or not found, fall back to cluster 1 (pure foundational principles)
    if not target_cluster or (failing_subskill and target_cluster.get("foundation_subskill") == failing_subskill):
        target_cluster = clusters[0]

    return {
        "target_subskill": target_cluster.get("foundation_subskill"),
        "cluster_id": target_cluster.get("cluster_id"),
        "cluster_name": target_cluster.get("name"),
        "cognitive_distribution": target_cluster.get("cognitive_distribution", {}),
        "subject": node.get("subject"),
        "grade": str(node.get("grade")),
        "topic": node.get("topic_name"),
    }


def get_horizontal_bridges(subject: str, grade: str, topic: str) -> List[Dict[str, Any]]:
    """Retrieves cross-discipline horizontal curriculum bridges at the same grade."""
    can_id = canonical_node_id(subject, grade, topic)
    bridges = CONCEPT_GRAPH.get("horizontal_bridges", {})
    if can_id in bridges:
        return list(bridges[can_id])
    return []


def get_full_lineage(subject: str, grade: str, topic: str) -> List[Dict[str, Any]]:
    """Returns the full ancestral prerequisite path down to the foundational root (e.g. Grade 7)."""
    lineage = []
    curr_subj = subject
    curr_grade = str(grade)
    curr_topic = topic

    visited = set()
    while True:
        key = normalize_key(curr_subj, curr_grade, curr_topic)
        if key in visited:
            break
        visited.add(key)

        prereq = get_prerequisite(curr_subj, curr_grade, curr_topic)
        if not prereq:
            break

        lineage.append({
            "from_grade": curr_grade,
            "from_topic": curr_topic,
            "target_grade": prereq["target_grade"],
            "target_topic": prereq["target_topic"],
            "target_subskill": prereq["target_subskill"],
            "gap_title": prereq["gap_title"],
            "explanation": prereq["explanation"],
            "route": prereq.get("route", ""),
        })

        curr_grade = prereq["target_grade"]
        curr_topic = prereq["target_topic"]

    return lineage
