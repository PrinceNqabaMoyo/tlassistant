"""Grade 12 Business Studies Term 2 Topic 5: Business sectors & their environments.
Archetypes 01–25: Primary, Secondary, and Tertiary Sectors, Environments, and Micro/Market Challenges.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .business_sectors_environments_common import (
    ENTERPRISE_SECTORS_BANK,
    build_extent_of_control_concentric_rings_svg,
    build_intersectoral_supply_chain_flow_svg,
    build_three_sectors_three_environments_matrix_svg,
    make_6pillar_question,
)


def gen_01_primary_sector_definition_activities(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"At {ent['company']}, operations director {ent['director']} reviews economic activities across the enterprise.\n\n"
        f"Which statement best defines the 'primary sector' of the economy and identifies its core industrial activities?"
    )

    correct = (
        "The economic sector involved in the direct extraction, harvesting, and gathering of raw materials and natural resources "
        "directly from the earth, soil, oceans, and forests (e.g. agriculture, mining, forestry, and fishing)."
    )
    distractors = [
        "The sector focused on manufacturing, refining, assembling, and processing raw commodities into finished commercial products.",
        "The sector delivering professional, financial, logistics, wholesale, and retail distribution services to commercial consumers.",
        "The specialized governmental regulatory tier responsible for collecting national value-added taxes and corporate levies.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The primary sector encompasses extractive and agricultural industries that yield natural raw materials without conversion: "
        "crop and livestock farming, deep-sea fishing, commercial timber harvesting, and mineral/oil extraction."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Primary Sector Definition & Core Activities",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="01_primary_sector_definition_activities",
        misconception_tag="confusing_primary_extraction_with_secondary_processing",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_02_primary_sector_scenario_identification(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Consider the diversified operational divisions of {ent['company']}:\n"
        f"• Division A: {ent['primary_division']}\n"
        f"• Division B: {ent['secondary_division']}\n"
        f"• Division C: {ent['tertiary_division']}\n\n"
        f"Which division represents {ent['company']}'s operations in the primary business sector?"
    )

    correct = f"Division A: {ent['primary_division']}"
    distractors = [
        f"Division B: {ent['secondary_division']}",
        f"Division C: {ent['tertiary_division']}",
        "None of the divisions operate in the primary sector; all operate in the quaternary sector.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"Division A ({ent['primary_division']}) operates strictly in the primary sector, as it is directly extracting or harvesting "
        "natural biological or mineral resources from nature."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Primary Sector Scenario Identification",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="02_primary_sector_scenario_identification",
        misconception_tag="misclassifying_primary_division",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_03_secondary_sector_definition_activities(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} operates industrial manufacturing facilities in South Africa.\n\n"
        f"Which statement most accurately defines the 'secondary sector' and its economic contribution?"
    )

    correct = (
        "The economic sector that transforms, processes, and manufactures raw materials extracted by the primary sector "
        "into semi-finished goods, capital equipment, or finished consumer commodities (including construction and energy generation)."
    )
    distractors = [
        "The sector dedicated strictly to agricultural farming, ocean trawling, and coal mining operations.",
        "The retail and banking sector providing commercial loans, insurance policies, and marketing services to the public.",
        "The international judicial arbitration council resolving cross-border commercial maritime trade disputes.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The secondary sector adds value to raw materials through industrial conversion: steel mills, food canning, automotive assembly, "
        "textile manufacturing, oil refining, and civil building construction."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Secondary Sector Definition & Manufacturing Scope",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="03_secondary_sector_definition_activities",
        misconception_tag="confusing_secondary_manufacturing_with_tertiary_distribution",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_04_secondary_sector_scenario_identification(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Review the operational activities of {ent['company']}:\n"
        f"• Division 1: {ent['primary_division']}\n"
        f"• Division 2: {ent['secondary_division']}\n"
        f"• Division 3: {ent['tertiary_division']}\n\n"
        f"Which operational division belongs to the secondary business sector?"
    )

    correct = f"Division 2: {ent['secondary_division']}"
    distractors = [
        f"Division 1: {ent['primary_division']}",
        f"Division 3: {ent['tertiary_division']}",
        "Divisions 1 and 3 combined, excluding Division 2.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"Division 2 ({ent['secondary_division']}) transforms the raw harvest/ore through physical, chemical, or mechanical processing, "
        "placing it squarely in the secondary (manufacturing/processing) sector."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Secondary Sector Scenario Identification",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="04_secondary_sector_scenario_identification",
        misconception_tag="misclassifying_secondary_processing_division",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_05_tertiary_sector_definition_activities(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"South Africa's economy is predominantly service-driven. "
        f"Which statement best outlines the role and scope of the 'tertiary sector'?"
    )

    correct = (
        "The economic sector providing commercial, personal, and professional services, distribution, transport, wholesale, "
        "retail, banking, insurance, tourism, and communications that connect producers to final end-consumers."
    )
    distractors = [
        "The sector that extracts raw mineral ores, catches pelagic marine fish, and cultivates agricultural grain crops.",
        "The heavy industrial sector operating blast furnaces, chemical refineries, and vehicle assembly plants.",
        "The informal barter economy where goods are traded without monetary currency or commercial legal contracts.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The tertiary sector produces intangible services rather than physical goods. It encompasses retail trade, transport, logistics, "
        "financial services, healthcare, hospitality, entertainment, and telecommunications."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Tertiary Sector Definition & Service Architecture",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="05_tertiary_sector_definition_activities",
        misconception_tag="confusing_tertiary_services_with_primary_production",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_06_tertiary_sector_scenario_identification(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"An investment analyst evaluates the three operational wings of {ent['company']}:\n"
        f"• Division X: {ent['primary_division']}\n"
        f"• Division Y: {ent['secondary_division']}\n"
        f"• Division Z: {ent['tertiary_division']}\n\n"
        f"Which division represents {ent['company']}'s operations in the tertiary sector?"
    )

    correct = f"Division Z: {ent['tertiary_division']}"
    distractors = [
        f"Division X: {ent['primary_division']}",
        f"Division Y: {ent['secondary_division']}",
        "Divisions X and Y combined, excluding Division Z.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        f"Division Z ({ent['tertiary_division']}) provides downstream distribution, retail, customer advisory, or logistics services, "
        "classifying it as a tertiary sector activity."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="3", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Tertiary Sector Scenario Identification",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="06_tertiary_sector_scenario_identification",
        misconception_tag="misclassifying_tertiary_distribution_division",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_07_intersectoral_value_chain_linkages(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} operates an integrated value chain spanning primary extraction, secondary refining, and tertiary retail.\n\n"
        f"What is the economic concept of 'intersectoral linkages' across the value chain, and why does economic value increase at each successive stage?"
    )

    correct = (
        "Each successive sector adds value through processing, refining, packaging, branding, and distribution, "
        "transforming low-value raw commodities into high-utility, market-ready consumer products."
    )
    distractors = [
        "Each successive sector reduces the market price of goods by eliminating labour and transport costs entirely.",
        "The primary sector captures 95% of total retail selling value while secondary and tertiary sectors operate at a statutory loss.",
        "Value increases only because SARS imposes compounding excise luxury taxes at every intermediate step.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Intersectoral linkages represent the flow of inputs and outputs between sectors. Value is added at each stage: "
        "e.g. raw timber (primary) -> sawn planks/furniture (secondary) -> showroom sales/credit financing (tertiary)."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Intersectoral Value Chain Linkages",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="07_intersectoral_value_chain_linkages",
        misconception_tag="failing_to_recognize_value_addition_across_sectors",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_08_intersectoral_dependency_and_economic_flow(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"A severe prolonged drought strikes agricultural regions in South Africa, devastating citrus and sugarcane harvests.\n\n"
        f"How does this primary sector supply shock create an economic ripple effect across the secondary and tertiary sectors?"
    )

    correct = (
        "Secondary food canning and sugar milling plants face raw material shortages and soaring input costs (curbing factory output), "
        "which forces tertiary retailers and transport fleets to handle reduced volumes and pass price hikes to consumers."
    )
    distractors = [
        "Secondary manufacturing factories experience zero impact because they manufacture raw materials synthetically in laboratories.",
        "Tertiary retail supermarkets automatically double their operating profit margins during domestic crop failures.",
        "Primary sector farmers are granted complete ownership of all national commercial shipping ports.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Sectors are mutually interdependent: a failure in primary supply disrupts secondary production schedules, idle manufacturing capacity, "
        "and causes stockouts and price inflation in tertiary retail distribution."
    )

    svg = build_intersectoral_supply_chain_flow_svg(active_stage="1", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Intersectoral Dependencies & Supply Shock Ripple Effects",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="08_intersectoral_dependency_and_economic_flow",
        misconception_tag="viewing_sectors_as_isolated_economic_islands",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_09_micro_environment_definition_components(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"At {ent['company']}, the board reviews the company's internal operational architecture.\n\n"
        f"What is the 'micro environment' of a business, and what are its core internal components?"
    )

    correct = (
        "The immediate internal business environment comprising the enterprise's vision, mission, organizational culture, "
        "management structure, organizational resources (financial, physical, human, technological), and the eight business functions."
    )
    distractors = [
        "The industry environment consisting exclusively of competitors, suppliers, and retail consumers.",
        "The national macro environment consisting of PESTLE economic forces and parliamentary statutes.",
        "The international foreign exchange market regulating currency swaps and offshore bond yields.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The micro environment represents everything inside the business over which management exercises direct control: "
        "vision, mission, strategy, organizational structure, culture, physical assets, employees, and functional departments."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Environment Definition & Internal Components",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="09_micro_environment_definition_components",
        misconception_tag="confusing_micro_internal_elements_with_external_market_forces",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_10_micro_environment_business_functions(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} organizes its internal micro environment around the eight standard business functions.\n\n"
        f"Which list correctly identifies core business functions operating within the micro environment?"
    )

    correct = (
        "General Management, Financial, Human Resources, Production/Operations, Marketing, Public Relations, "
        "Purchasing/Procurement, and Administration."
    )
    distractors = [
        "Political lobbying, Currency devaluation, Consumer protection litigation, and Weather forecasting.",
        "Trade union shop-steward committees, CCMA conciliation desks, and SARS tax collection tribunals.",
        "Competitor price fixing, Environmental watchdog activism, and Municipal town planning oversight.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The eight standard business functions within the micro environment work interdependently: General Management, "
        "Finance, HR, Production, Marketing, PR, Purchasing, and Administration."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Environment: Eight Business Functions",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="10_micro_environment_business_functions",
        misconception_tag="confusing_internal_business_functions_with_external_institutions",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_11_micro_environment_full_control(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"When auditing management authority at {ent['company']}, executive leadership assesses its decision-making agency.\n\n"
        f"What is the extent of control that business management exercises over the micro environment, and why?"
    )

    correct = (
        "Full control (100% control); because management has direct authority to set business objectives, formulate internal policies, "
        "hire or deploy personnel, allocate budgets, and restructure operating processes."
    )
    distractors = [
        "Limited control / influence only; because internal decisions must be ratified by competitor companies.",
        "Zero control; because internal business operations are dictated entirely by international commodity markets.",
        "Shared control with municipal authorities; who determine daily factory work schedules.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Management has full (complete) control over the micro environment. Leadership determines the vision, hires and fires staff, "
        "chooses technology, designs operational workflows, and allocates financial capital without external operational veto."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Environment: Extent of Control (Full Control)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="11_micro_environment_full_control",
        misconception_tag="believing_managers_have_only_limited_control_over_internal_rules",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_12_market_environment_definition_components(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} conducts an environmental audit of its immediate industry landscape.\n\n"
        f"What is the 'market environment', and what are its key external components?"
    )

    correct = (
        "The industry environment immediately surrounding the business, comprising consumers/customers, suppliers, "
        "competitors, intermediaries (retailers/wholesalers/agents), civil society/NGOs, and trade unions."
    )
    distractors = [
        "The internal boardroom consisting of executive directors, physical factory equipment, and employee shift rosters.",
        "The broad macroeconomic landscape consisting of national tax legislation, inflation rates, and weather patterns.",
        "The personal household finances of individual corporate shareholders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The market environment sits between the micro and macro environments. It comprises industry stakeholders that directly interact "
        "with the firm: customers, suppliers, direct and indirect competitors, intermediaries, trade unions, and civil society."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="market", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Environment Definition & Key Stakeholders",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="12_market_environment_definition_components",
        misconception_tag="confusing_market_environment_with_macro_environment",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_13_market_environment_limited_control(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} faces aggressive pricing by competitors and demands for discounts from retail supermarket chains.\n\n"
        f"What is the extent of control that a business exercises over its market environment, and how can it exert influence?"
    )

    correct = (
        "Limited control (influence); a business cannot command independent competitors or consumers directly, "
        "but can exert influence through persuasive advertising, brand loyalty programs, exclusive supplier contracts, and competitive pricing."
    )
    distractors = [
        "Full control; because the company's chief executive officer can legally order competitors to cease commercial advertising.",
        "Zero control; because businesses cannot negotiate contracts with suppliers or run marketing campaigns.",
        "Constitutional control; enforced by municipal police issuing fines to consumers who buy competitor goods.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Businesses have limited control over the market environment. While management cannot dictate customer desires or competitor actions, "
        "it can influence market outcomes via advertising, competitive positioning, long-term vendor contracts, and superior customer service."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="market", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Environment: Extent of Control (Influence)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="13_market_environment_limited_control",
        misconception_tag="confusing_influence_with_absolute_control_in_markets",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_14_macro_environment_definition_components(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Strategic planners at {ent['company']} conduct a PESTLE environmental scan.\n\n"
        f"What is the 'macro environment', and what broad external forces make up its PESTLE framework?"
    )

    correct = (
        "The broad, overarching external environment surrounding the entire economy, comprising Political, Economic, "
        "Social, Technological, Legal, and Environmental forces."
    )
    distractors = [
        "The internal office environment encompassing cafeteria menus, executive desks, and computer keyboards.",
        "The bilateral commercial contract signed between a single buyer and a single raw material supplier.",
        "The municipal building permit issued for constructing factory warehouse perimeter fences.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The macro environment represents societal and global forces that affect all enterprises: Political stability, Economic conditions "
        "(interest/inflation), Social trends, Technological advances, Legal statutes, and Environmental ecological factors (PESTLE)."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Environment Definition & PESTLE Framework",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="14_macro_environment_definition_components",
        misconception_tag="misidentifying_pestle_macro_components",
        blooms_level="Understanding",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_15_macro_environment_zero_control(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"The South African Reserve Bank raises interest rates by 75 basis points while crude oil prices soar internationally.\n\n"
        f"What is the extent of control that {ent['company']} exercises over the macro environment, and what is the required strategic response?"
    )

    correct = (
        "Zero control (no control); individual businesses cannot influence macroeconomic policy or global commodity shocks, "
        "and must adapt through strategic scenario planning, cost hedging, and operational agility."
    )
    distractors = [
        "Full control; management can overturn the Reserve Bank's interest rate decree through an internal executive memo.",
        "Limited control; companies can legally withhold statutory VAT taxes to counteract rising crude oil prices.",
        "Total judicial control; where business owners can arrest ministers who implement monetary policy adjustments.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Management has no control over macro-environmental forces (interest rates, exchange rates, pandemics, statutory laws). "
        "Because these forces cannot be controlled or negotiated with, businesses must focus on proactive adaptation, contingency planning, and hedging."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="macro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Macro Environment: Extent of Control (Zero Control)",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="15_macro_environment_zero_control",
        misconception_tag="assuming_businesses_can_dictate_macroeconomic_policy",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_16_classifying_environments_from_scenarios(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)
    challenges = [
        ("micro", ent["micro_challenge"], "Micro environment (Full control)"),
        ("market", ent["market_challenge"], "Market environment (Limited control / influence)"),
        ("macro", ent["macro_challenge"], "Macro environment (Zero control)"),
    ]
    env_type, challenge_text, correct_ans = rng.choice(challenges)

    prompt = (
        f"Scenario: {ent['company']} reports the following major operational challenge:\n"
        f"\"{challenge_text}\"\n\n"
        f"In which business environment does this challenge originate, and what is management's extent of control?"
    )

    distractors = [c[2] for c in challenges if c[2] != correct_ans]
    distractors.append("Quaternary environment (Statutory governmental control)")
    options = [correct_ans] + distractors[:3]
    rng.shuffle(options)

    expl = (
        f"The challenge described relates to the {correct_ans}. Operational issues inside the firm are micro; "
        "dealings with competitors, suppliers, or customers are market; while economy-wide or regulatory shocks are macro."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Classifying Business Environments from Scenarios",
        prompt=prompt,
        options=options,
        correct_answer=correct_ans,
        explanation=expl,
        subskill_id="16_classifying_environments_from_scenarios",
        misconception_tag="misclassifying_environmental_challenges",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_17_extent_of_control_comparative_evaluation(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"A trainee manager at {ent['company']} is preparing a presentation on business environment control thresholds.\n\n"
        f"Which table correctly summarizes the comparative extent of control across the three business environments?"
    )

    correct = (
        "Micro: Full Control (100% internal authority); "
        "Market: Limited Control / Influence (via marketing, contracts, and negotiation); "
        "Macro: No / Zero Control (forces cannot be commanded; enterprise must adapt)."
    )
    distractors = [
        "Micro: Zero Control (forced to adapt passively); Market: Full Control (100% authority over competitors); Macro: Limited Control (partial influence).",
        "Micro: Full Control (100% internal authority); Market: Full Control (direct command over suppliers); Macro: Full Control (can legislate interest rates).",
        "Micro: Limited Control (via employee negotiations); Market: Zero Control (cannot influence buyers); Macro: Full Control (direct command over inflation).",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "The standard CAPS continuum of control is absolute: Micro = Full Control, Market = Limited Control (Influence), "
        "and Macro = No / Zero Control."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env=None, seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Comparative Extent of Control Evaluation",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="17_extent_of_control_comparative_evaluation",
        misconception_tag="reversing_control_levels_across_environments",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_18_micro_challenge_unskilled_labour_and_turnover(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} suffers from high employee turnover and critical technical skill shortages on its factory assembly line.\n\n"
        f"Since this challenge originates in the micro environment, which management strategy is within the firm's direct control to resolve it?"
    )

    correct = (
        "Conduct a comprehensive skills audit, implement accredited workplace learnership programs (via SETA grants), "
        "offer competitive retention incentives, and improve workplace working conditions."
    )
    distractors = [
        "Lobby the South African Reserve Bank to lower the commercial repo rate by 200 basis points.",
        "Sue competitor enterprises in the High Court for advertising vacancies in public newspapers.",
        "Refuse to pay employee salaries until all production quotas are exceeded by 50%.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Because human capital and workforce retention are micro-environmental factors, management has direct control to resolve them "
        "through training, competitive remuneration, improved leadership, and structured career pathways."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Challenge: Skills Deficits & Employee Turnover",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="18_micro_challenge_unskilled_labour_and_turnover",
        misconception_tag="seeking_macro_solutions_for_internal_hr_problems",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_19_micro_challenge_outdated_technology_and_machinery(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Production at {ent['company']} is constantly halted by frequent breakdowns of 20-year-old assembly line machinery.\n\n"
        f"What micro-environmental management intervention will permanently eliminate this operational bottleneck?"
    )

    correct = (
        "Formulate a capital expenditure plan to replace obsolete machinery with modern automated equipment "
        "and institute a rigorous preventative maintenance schedule."
    )
    distractors = [
        "Petition the Minister of Trade, Industry and Competition to ban all foreign machinery imports.",
        "Order factory technicians to work 24-hour shifts without overtime compensation under the BCEA.",
        "Close all retail distribution centers and convert the enterprise into a commercial micro-finance lender.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Capital equipment and physical assets belong to the micro environment. Management has full authority to budget for new machinery, "
        "finance upgrades, and enforce preventative maintenance protocols."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Challenge: Obsolete Machinery & Bottlenecks",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="19_micro_challenge_outdated_technology_and_machinery",
        misconception_tag="failing_to_apply_capital_budgeting_to_internal_bottlenecks",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_20_micro_challenge_liquidity_and_cash_flow(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"{ent['company']} struggles with negative operating cash flows despite booking healthy paper profits, leaving it unable to pay suppliers on time.\n\n"
        f"Which internal financial management strategy can the enterprise execute under its full control to restore cash liquidity?"
    )

    correct = (
        "Tighten debtor credit terms (reducing payment terms from 60 to 30 days), offer prompt settlement discounts to customers, "
        "and negotiate extended credit terms with key suppliers."
    )
    distractors = [
        "Request the South African Revenue Service to waive all company corporate tax liabilities permanently.",
        "Print private counterfeit paper bank notes in the company's administrative print shop.",
        "Force company shareholders to forfeit all personal private residential properties.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Working capital management is an internal micro function. The financial department has direct control to improve cash velocity "
        "by tightening debtor collection, discounting for cash, managing inventory reorder levels, and negotiating supplier credit."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Challenge: Working Capital & Liquidity Management",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="20_micro_challenge_liquidity_and_cash_flow",
        misconception_tag="confusing_paper_accounting_profit_with_cash_liquidity",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_21_micro_challenge_poor_leadership_and_culture(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"An internal audit at {ent['company']} uncovers low employee engagement, poor communication between departments, "
        f"and an autocratic leadership culture that penalizes innovation.\n\n"
        f"What organizational strategy can the board implement within the micro environment to transform this toxic culture?"
    )

    correct = (
        "Restructure management to adopt participative/democratic leadership, establish transparent feedback channels, "
        "align performance appraisals with collaborative values, and run team-building leadership workshops."
    )
    distractors = [
        "Demand that parliament enact new statutory criminal penalties against uncooperative employees.",
        "Increase customer product prices by 40% across all national retail outlets.",
        "Shut down all internal communication channels and prohibit employees from speaking to supervisors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Organizational culture and leadership style are core micro elements. The governing board and executive management have full authority "
        "to redefine core values, adopt participative leadership, and overhaul internal communication mechanisms."
    )

    svg = build_extent_of_control_concentric_rings_svg(active_env="micro", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Micro Challenge: Organizational Culture & Leadership Overhaul",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="21_micro_challenge_poor_leadership_and_culture",
        misconception_tag="treating_organizational_culture_as_an_immutable_macro_factor",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_22_market_challenge_competitor_rivalry_price_wars(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"A major rival enters {ent['company']}'s market sector, slashing retail prices by 25% and threatening the firm's market share.\n\n"
        f"Since this challenge originates in the market environment, how should {ent['company']} leverage its limited control/influence?"
    )

    correct = (
        "Differentiate its products through superior quality, exceptional customer after-sales service, and brand loyalty rewards, "
        "avoiding a mutually destructive price war while defending customer market share."
    )
    distractors = [
        "Order local municipal police to padlock the competitor's commercial storefronts.",
        "Issue an executive instruction commanding the rival company to double its prices immediately.",
        "Declare the competitor's marketing campaign illegal under the Basic Conditions of Employment Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "In the market environment, firms cannot control competitors directly. Instead, they exercise influence through strategic positioning: "
        "product differentiation, premium branding, loyalty rewards, and customer relationship management rather than price wars."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Challenge: Competitor Rivalry & Price Wars",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="22_market_challenge_competitor_rivalry_price_wars",
        misconception_tag="attempting_direct_coercive_control_over_competitors",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_23_market_challenge_supplier_reliability_and_costs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"The sole supplier of essential packaging materials to {ent['company']} unexpectedly increases prices by 35% "
        f"and repeatedly delivers shipments two weeks late.\n\n"
        f"Which market-environment strategy should {ent['company']} adopt to mitigate this supplier vulnerability?"
    )

    correct = (
        "Adopt a dual-sourcing procurement policy by onboarding alternative suppliers, negotiate fixed long-term Service Level Agreements (SLAs), "
        "or evaluate backward vertical integration to manufacture packaging in-house."
    )
    distractors = [
        "Force the supplier's executive directors to serve unpaid community service at company factories.",
        "Immediately cease all production and sell all company physical machinery for scrap metal.",
        "Accept all price increases and delivery delays without attempting any commercial negotiation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Supplier bargaining power is a key market force. Businesses influence suppliers through dual sourcing (eliminating single-source dependence), "
        "binding contracts with penalty clauses, bulk purchasing power, or backward integration."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s2_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Challenge: Supplier Monopoly & Price Increases",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="23_market_challenge_supplier_reliability_and_costs",
        misconception_tag="overlooking_dual_sourcing_and_backward_integration_remedies",
        blooms_level="Analyzing",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_24_market_challenge_changing_consumer_preferences(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Market research indicates that {ent['company']}'s primary consumer segment is rapidly shifting toward eco-friendly, "
        f"sugar-free, and sustainably packaged products.\n\n"
        f"How should the enterprise respond to this changing market-environment dynamic?"
    )

    correct = (
        "Reformulate product lines to meet healthy and eco-conscious preferences, rebrand packaging with recyclable materials, "
        "and market the new health benefits to attract modern consumers."
    )
    distractors = [
        "Sue consumer focus groups for defaming traditional product recipes.",
        "Refuse to alter products and petition the government to outlaw consumer lifestyle changes.",
        "Shut down all marketing departments and cease communication with the public.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Consumers hold ultimate purchasing power in the market environment. Businesses cannot force consumers to buy outdated products; "
        "they must adapt products, packaging, and marketing to align with shifting consumer tastes and societal values."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s3_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Challenge: Shifting Consumer Preferences",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="24_market_challenge_changing_consumer_preferences",
        misconception_tag="believing_businesses_can_force_consumers_to_buy_unwanted_goods",
        blooms_level="Applying",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


def gen_25_market_challenge_intermediary_power_and_costs(rng: random.Random) -> Dict[str, Any]:
    ent = rng.choice(ENTERPRISE_SECTORS_BANK)

    prompt = (
        f"Large supermarket retail chains serving as intermediaries for {ent['company']} demand steep 20% listing rebates "
        f"and threaten to remove the enterprise's products from retail shelves.\n\n"
        f"What strategic business countermeasure can {ent['company']} deploy to mitigate intermediary dominance?"
    )

    correct = (
        "Establish a direct-to-consumer (D2C) e-commerce sales channel, build branded retail boutique outlets, "
        "and diversify distribution across independent wholesale grocers."
    )
    distractors = [
        "Petition the CCMA to declare supermarket listing fees an unfair dismissal.",
        "Burn down competitor retail displays in shopping malls to create artificial shelf space.",
        "Surrender 100% of company voting shares to the supermarket procurement manager.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    expl = (
        "Intermediaries (wholesalers, retailers, agents) wield power over market access. To counter high listing fees and intermediary pressure, "
        "manufacturers build direct-to-consumer digital channels (D2C), partner with independent wholesalers, and create strong brand pull."
    )

    svg = build_three_sectors_three_environments_matrix_svg(active_cell="s3_e2", seed=rng.randint(1000, 9999))

    return make_6pillar_question(
        title="Market Challenge: Intermediary Dominance & D2C Countermeasures",
        prompt=prompt,
        options=options,
        correct_answer=correct,
        explanation=expl,
        subskill_id="25_market_challenge_intermediary_power_and_costs",
        misconception_tag="ignoring_disintermediation_and_direct_sales_strategies",
        blooms_level="Evaluating",
        diagram_spec={"kind": "inline_svg", "svg": svg, "diagram_role": "context"},
        term=2,
    )


SUBSKILLS_01_25 = [
    ("01_primary_sector_definition_activities", gen_01_primary_sector_definition_activities),
    ("02_primary_sector_scenario_identification", gen_02_primary_sector_scenario_identification),
    ("03_secondary_sector_definition_activities", gen_03_secondary_sector_definition_activities),
    ("04_secondary_sector_scenario_identification", gen_04_secondary_sector_scenario_identification),
    ("05_tertiary_sector_definition_activities", gen_05_tertiary_sector_definition_activities),
    ("06_tertiary_sector_scenario_identification", gen_06_tertiary_sector_scenario_identification),
    ("07_intersectoral_value_chain_linkages", gen_07_intersectoral_value_chain_linkages),
    ("08_intersectoral_dependency_and_economic_flow", gen_08_intersectoral_dependency_and_economic_flow),
    ("09_micro_environment_definition_components", gen_09_micro_environment_definition_components),
    ("10_micro_environment_business_functions", gen_10_micro_environment_business_functions),
    ("11_micro_environment_full_control", gen_11_micro_environment_full_control),
    ("12_market_environment_definition_components", gen_12_market_environment_definition_components),
    ("13_market_environment_limited_control", gen_13_market_environment_limited_control),
    ("14_macro_environment_definition_components", gen_14_macro_environment_definition_components),
    ("15_macro_environment_zero_control", gen_15_macro_environment_zero_control),
    ("16_classifying_environments_from_scenarios", gen_16_classifying_environments_from_scenarios),
    ("17_extent_of_control_comparative_evaluation", gen_17_extent_of_control_comparative_evaluation),
    ("18_micro_challenge_unskilled_labour_and_turnover", gen_18_micro_challenge_unskilled_labour_and_turnover),
    ("19_micro_challenge_outdated_technology_and_machinery", gen_19_micro_challenge_outdated_technology_and_machinery),
    ("20_micro_challenge_liquidity_and_cash_flow", gen_20_micro_challenge_liquidity_and_cash_flow),
    ("21_micro_challenge_poor_leadership_and_culture", gen_21_micro_challenge_poor_leadership_and_culture),
    ("22_market_challenge_competitor_rivalry_price_wars", gen_22_market_challenge_competitor_rivalry_price_wars),
    ("23_market_challenge_supplier_reliability_and_costs", gen_23_market_challenge_supplier_reliability_and_costs),
    ("24_market_challenge_changing_consumer_preferences", gen_24_market_challenge_changing_consumer_preferences),
    ("25_market_challenge_intermediary_power_and_costs", gen_25_market_challenge_intermediary_power_and_costs),
]
