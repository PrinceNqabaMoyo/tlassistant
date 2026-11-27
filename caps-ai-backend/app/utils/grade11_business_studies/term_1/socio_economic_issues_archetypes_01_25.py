"""Grade 11 Business Studies - Term 1 - Topic 4: Contemporary socio economic factors & businesses.
Archetypes 01 to 25: Contemporary Socio-Economic Issues (Low Income, Inflation, Crime, Misconduct,
Resources, Dumping, Strikes) and Introduction to Piracy & Copyright.

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- Dynamic seed variation (random.Random(seed))
- VECTOR_2D_OR_GRAPH diagram specs
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .socio_economic_issues_common import (
    SA_SOCIO_ECONOMIC_SCENARIOS,
    build_industrial_relations_escalation_flowchart_svg,
    build_ip_protection_spectrum_svg,
    build_socio_economic_impact_radar_svg,
    make_socio_question,
)

# ---------------------------------------------------------------------------
# Archetype Builders 01 to 25
# ---------------------------------------------------------------------------

def q01_low_income(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="income")
    
    prompt = (
        f"In {sc['city']}, a large portion of the surrounding community earns low wages or relies on social grants. "
        "How does a skewed income profile and widespread low income levels impact business operations in South Africa?"
    )
    options = [
        "It severely limits consumer disposable buying power, restricting demand largely to basic essential goods and reducing sales margins.",
        "It leads to an immediate doubling of high-end luxury retail sales across all suburban shopping malls.",
        "It legally forces commercial banks to cancel all mortgage and vehicle financing loans.",
        "It prevents private enterprises from listing public shares on the Johannesburg Stock Exchange.",
    ]
    correct_idx = 0
    expl = "Low income levels limit disposable consumer spending, forcing households to spend exclusively on essential basic goods (food, transport), which dampens overall consumer demand and restricts business growth."
    points = [
        "Limits consumer purchasing power and disposable income.",
        "Reduces demand for non-essential products and constrains enterprise profitability.",
    ]
    return make_socio_question(
        "01_low_income_levels_and_skewed_distribution",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_poverty_stimulates_luxury_consumption",
        diagram_spec=diag,
    )


def q02_inflation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="income")
    
    prompt = (
        f"Headline consumer price inflation rose to 6.8%, driving up transport and grocery costs in {sc['city']}. "
        "What is the direct consequence of rising inflation on business revenue and cost structures?"
    )
    options = [
        "It erodes consumer disposable income resulting in reduced sales, while simultaneously escalating raw material and production costs.",
        "It automatically reduces factory utility electricity bills by half.",
        "It eliminates the need for businesses to negotiate annual wage increases with workers.",
        "It permanently freezes interest rates set by the South African Reserve Bank.",
    ]
    correct_idx = 0
    expl = "Inflation increases raw material and operating costs for businesses while decreasing consumer purchasing power, squeezing profit margins and often forcing businesses to cut costs or retrench staff."
    points = [
        "Erodes household purchasing power and disposable income.",
        "Escalates raw material input costs and squeezes profit margins.",
    ]
    return make_socio_question(
        "02_inflation_impact_on_disposable_income",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_inflation_with_operating_cost_reductions",
        diagram_spec=diag,
    )


def q03_social_demographics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="income")
    
    prompt = (
        f"{sc['company']} operates in an ethnically and culturally diverse regional market. "
        "Why must businesses closely monitor social, cultural, and demographic trends in South Africa?"
    )
    options = [
        "Diverse population groups have distinct consumer preferences, spending patterns, and cultural values that shape market demand.",
        "To ensure that only consumers from a specific cultural group are permitted inside retail premises.",
        "To lobby parliament to enforce a single uniform consumer diet across all nine provinces.",
        "To avoid paying corporate income tax on products sold to multicultural communities.",
    ]
    correct_idx = 0
    expl = "South Africa's diverse demographic composition (age, gender, cultural background) influences lifestyle and consumption patterns. Businesses must tailor offerings to accommodate these diverse preferences."
    points = [
        "Demographic factors (age, gender, culture) dictate consumer spending habits.",
        "Adapting product lines to diverse preferences expands market reach and sales.",
    ]
    return make_socio_question(
        "03_social_cultural_demographic_diversity",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_demographic_analysis_with_discriminatory_retail_practices",
        diagram_spec=diag,
    )


def q04_economic_crime(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"A cyber syndicate attempted credit card fraud and payment diversion against {sc['company']}. "
        "Which criminal activities are classified as 'economic crime' (white-collar crime) in CAPS Business Studies?"
    )
    options = [
        "Fraud, money laundering, identity theft, and embezzlement of corporate funds for illegal personal gain.",
        "Lawful submission of audited financial statements to the Companies and Intellectual Property Commission (CIPC).",
        "Collective wage negotiations conducted between shop stewards and shift managers.",
        "Offering trade discounts to retail customers who purchase goods in bulk cash transactions.",
    ]
    correct_idx = 0
    expl = "Economic crime involves obtaining money illegally through deception, fraud, money laundering, shell companies, or cyber theft, causing direct financial losses and forcing businesses to spend heavily on security."
    points = [
        "Encompasses fraud, money laundering, identity theft, and cyber crime.",
        "Causes substantial financial loss and forces businesses to invest heavily in security systems.",
    ]
    return make_socio_question(
        "04_economic_crime_fraud_and_money_laundering",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_economic_crime_with_standard_accounting_compliance",
        diagram_spec=diag,
    )


def q05_ethical_misconduct_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"The board of {sc['company']} introduced an internal Ethics Code of Conduct. "
        "What is the definition of 'ethical misconduct' in a business environment?"
    )
    options = [
        "Any unacceptable behaviour or dishonest activity by employees that violates the values, policies, and professional integrity of the business.",
        "An employee politely requesting an annual performance appraisal from their supervisor.",
        "A business deciding to donate surplus inventory to a registered non-profit children's home.",
        "The lawful registration of a proprietary trademark with the National Intellectual Property Office.",
    ]
    correct_idx = 0
    expl = "Ethical misconduct refers to unacceptable behaviour by staff or executives that contradicts the business's core values and code of conduct, such as bribery, sexual harassment, or misappropriation of company assets."
    points = [
        "Behavior by employees that is inconsistent with corporate values and ethics.",
        "Includes corruption, sexual harassment, and financial mismanagement.",
    ]
    return make_socio_question(
        "05_ethical_misconduct_definition_and_scope",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_ethical_misconduct_with_standard_hr_processes",
        diagram_spec=diag,
    )


def q06_sexual_harassment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"A departmental head at {sc['company']} made unsolicited, inappropriate advances toward a subordinate. "
        "What constitutes sexual harassment in the workplace, and what is its psychological and operational impact?"
    )
    options = [
        "Unwelcome conduct of a sexual nature that causes discomfort, fear, and embarrassment, severely degrading employee concentration and morale.",
        "A formal written warning issued to an employee for chronic unexcused absenteeism.",
        "A team celebration held in the cafeteria after achieving quarterly sales targets.",
        "A supervisor offering technical mentoring to a junior apprentice on machine operations.",
    ]
    correct_idx = 0
    expl = "Sexual harassment involves unwelcome conduct of a sexual nature. It violates human dignity, creates a hostile work environment, induces stress and embarrassment, and sharply reduces victim productivity."
    points = [
        "Unwelcome or unwanted conduct of a sexual nature in the workplace.",
        "Causes emotional distress, embarrassment, decreased productivity, and potential legal lawsuits.",
    ]
    return make_socio_question(
        "06_sexual_harassment_definition_and_impact",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_sexual_harassment_with_routine_performance_discipline",
        diagram_spec=diag,
    )


def q07_corruption(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"A procurement officer at {sc['company']} accepted an illicit cash payment to award a supply tender to an unqualified contractor. "
        "Which type of ethical misconduct does this represent?"
    )
    options = [
        "Corruption, which involves dishonest dealings such as bribery, kickbacks, and the misuse of entrusted power for personal financial gain.",
        "Corporate Social Investment (CSI), which aims to uplift disadvantaged communities.",
        "Hedging against inflation by purchasing precious metals and commercial property.",
        "An informal networking session held at a national chamber of commerce breakfast.",
    ]
    correct_idx = 0
    expl = "Corruption is any dishonest act—such as bribery, kickbacks, or tender collusion—where an individual in authority abuses their position of power to secure illegal personal enrichment."
    points = [
        "Dishonest acts including bribery, collusion, theft, and kickbacks.",
        "Misuse of power or corporate position for unauthorized personal monetary gain.",
    ]
    return make_socio_question(
        "07_corruption_bribery_and_misuse_of_power",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_bribery_with_corporate_social_investment",
        diagram_spec=diag,
    )


def q08_mismanagement_funds(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"An accountant at {sc['company']} approved unauthorized, irregular expenditures that bypassed financial controls. "
        "What is meant by 'mismanagement of funds' in the context of workplace ethical misconduct?"
    )
    options = [
        "The wrongful, reckless, or irregular expenditure and diversion of enterprise funds by a person entrusted with financial authority.",
        "Investing enterprise surplus capital into low-risk government treasury bonds.",
        "Distributing audited financial dividends to registered corporate shareholders.",
        "Paying monthly salaries to production workers through electronic bank transfers.",
    ]
    correct_idx = 0
    expl = "Mismanagement of funds refers to the wrongful, negligent, or fraudulent use of company money, including irregular expenditure, disregarding financial policies, and abusing fiduciary trust."
    points = [
        "Wrongful use or irregular expenditure of funds not belonging to the individual.",
        "Abuse of financial authority and disregard of statutory accounting guidelines.",
    ]
    return make_socio_question(
        "08_mismanagement_of_funds_and_irregular_expenditure",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_mismanagement_with_authorized_treasury_investments",
        diagram_spec=diag,
    )


def q09_misconduct_reputation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"Following an internal corruption scandal, {sc['company']} suffered negative media coverage. "
        "What are the severe commercial consequences of workplace ethical misconduct on a business?"
    )
    options = [
        "Damaged brand reputation, loss of consumer trust, investor disinvestment, and costly legal liability lawsuits.",
        "An immediate increase in enterprise share valuation on international stock exchanges.",
        "Exemption from paying municipal rates and taxes to local government councils.",
        "Guaranteed priority status when bidding for state infrastructure procurement tenders.",
    ]
    correct_idx = 0
    expl = "Ethical misconduct destroys corporate reputation, scares away institutional investors, alienates loyal customers, and exposes the enterprise to expensive lawsuits and regulatory penalties."
    points = [
        "Destroys corporate image and customer loyalty.",
        "Causes investor disinvestment and exposes the company to severe legal lawsuits.",
    ]
    return make_socio_question(
        "09_ethical_misconduct_impact_on_reputation_investors",
        seed, prompt, options, correct_idx, expl, points,
        "believes_corruption_improves_share_valuation",
        diagram_spec=diag,
    )


def q10_population_growth(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="resources")
    
    prompt = (
        f"Rapid urban population expansion in the region surrounding {sc['city']} has heightened demand for basic amenities. "
        "How does rapid population growth impact both business enterprises and national resources in South Africa?"
    )
    options = [
        "It increases demand for basic goods and jobs, while placing severe strain on natural resources, municipal infrastructure, and state support systems.",
        "It instantly converts all unemployed residents into qualified software engineers.",
        "It causes an immediate surplus of potable drinking water in all municipal dams.",
        "It eliminates all traffic congestion and industrial shipping delays nationwide.",
    ]
    correct_idx = 0
    expl = "Rapid population growth expands consumer demand for basic goods but puts immense strain on water, electricity, and municipal infrastructure, while increasing unemployment if jobs are not created."
    points = [
        "Places severe strain on water, energy, and municipal infrastructure.",
        "Increases competition for limited employment opportunities, straining social services.",
    ]
    return make_socio_question(
        "10_population_growth_and_infrastructure_strain",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_population_growth_creates_instant_resource_surpluses",
        diagram_spec=diag,
    )


def q11_illiteracy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="skills")
    
    prompt = (
        f"{sc['company']} discovers that several factory candidates in {sc['city']} cannot read or write. "
        "What operational challenge does high illiteracy pose to modern commercial enterprises?"
    )
    options = [
        "Difficulty entering into written employment contracts, communicating written safety instructions, and training workers on modern machinery.",
        "An immediate increase in automated high-precision manufacturing speed.",
        "Lowering enterprise compliance costs under the Occupational Health and Safety Act.",
        "Eliminating the necessity to display emergency fire evacuation signs.",
    ]
    correct_idx = 0
    expl = "Illiteracy makes it difficult for workers to read employment contracts, understand written safety protocols, or operate digital machinery, which elevates workplace hazard risks and limits employability."
    points = [
        "Creates barriers in executing formal written contracts and safety compliance.",
        "Restricts training adaptability and limits workers to basic manual tasks.",
    ]
    return make_socio_question(
        "11_illiteracy_and_written_contract_barriers",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_illiteracy_with_enhanced_manufacturing_automation",
        diagram_spec=diag,
    )


def q12_skills_shortage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="skills")
    
    prompt = (
        f"In the {sc['industry']} sector, {sc['company']} struggles to recruit certified artisans and technical specialists. "
        "How does a severe lack of skills among workers affect business productivity and operational costs?"
    )
    options = [
        "It causes frequent manufacturing errors, slow task completion, high rework rates, and requires inflated training budgets.",
        "It results in flawless product quality with zero defect rates on the assembly line.",
        "It eliminates all company expenditure on human resource recruitment agencies.",
        "It allows the enterprise to replace all workplace safety equipment with oral instructions.",
    ]
    correct_idx = 0
    expl = "Unskilled employees take longer to perform tasks, make frequent operational errors that lead to product rework, and require significant enterprise expenditure on remedial training."
    points = [
        "Reduces productivity and increases operational errors and wastage.",
        "Forces businesses to spend considerable time and capital on corrective training.",
    ]
    return make_socio_question(
        "12_skills_shortage_productivity_and_rework",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_unskilled_labour_produces_zero_defect_outputs",
        diagram_spec=diag,
    )


def q13_unavailability_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="resources")
    
    prompt = (
        f"Water shortages and coal supply bottlenecks disrupted continuous processing at {sc['company']}. "
        "Why does the unavailability or scarcity of non-renewable natural resources threaten business sustainability?"
    )
    options = [
        "Non-renewable resources like coal, oil, and clean water cannot be recovered once depleted, halting production or driving input costs up steeply.",
        "Scarcity immediately causes all international commodity prices to drop to zero.",
        "Depletion of resources allows factories to operate without purchasing any raw materials.",
        "Scarcity permits manufacturing firms to print their own national legal tender currency.",
    ]
    correct_idx = 0
    expl = "Non-renewable resources (fossil fuels, minerals) are finite. When depleted or restricted, businesses face soaring procurement costs, production halts, and must invest in expensive alternatives."
    points = [
        "Non-renewable resources cannot be replaced once exhausted.",
        "Scarcity halts manufacturing schedules and dramatically drives up procurement costs.",
    ]
    return make_socio_question(
        "13_unavailability_of_scarce_natural_resources",
        seed, prompt, options, correct_idx, expl, points,
        "believes_resource_scarcity_leads_to_zero_procurement_costs",
        diagram_spec=diag,
    )


def q14_inefficiency_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="resources")
    
    prompt = (
        f"An internal audit at {sc['company']} revealed that 22% of raw timber was discarded due to poor cutting calibration. "
        "What is the definition and business impact of 'inefficiency in the use of resources'?"
    )
    options = [
        "Producing less output than the maximum possible from available inputs, resulting in unnecessary wastage, higher unit costs, and profit erosion.",
        "Achieving maximum output from minimal raw materials under lean manufacturing guidelines.",
        "Recycling 100% of industrial wastewater back into municipal drinking supplies.",
        "Exporting high-quality finished merchandise to overseas trading partners.",
    ]
    correct_idx = 0
    expl = "Inefficiency occurs when actual production output falls short of the potential yield from raw materials. Wastage escalates production costs, accelerates resource depletion, and reduces profitability."
    points = [
        "Occurs when output is less than maximum possible yield from inputs.",
        "Excessive wastage drives up production unit costs and depletes natural resources.",
    ]
    return make_socio_question(
        "14_inefficiency_in_resource_use_and_wastage",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_inefficiency_with_lean_manufacturing_success",
        diagram_spec=diag,
    )


def q15_exhaustion_resources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="resources")
    
    prompt = (
        f"A commercial deep-level mining venture near {sc['city']} shut down following the total exhaustion of ore deposits. "
        "What are the wider economic and societal ramifications when critical natural resources become completely exhausted?"
    )
    options = [
        "Factory closures, severe regional job losses, energy crises, and businesses being forced to substitute with costly synthetic alternatives.",
        "An immediate surge in permanent employment across all regional mining towns.",
        "The permanent elimination of all corporate greenhouse gas emissions without capital cost.",
        "A sudden inflow of risk-free foreign direct investment into depleted mining shafts.",
    ]
    correct_idx = 0
    expl = "Resource exhaustion leads to mine closures, retrenchments, regional economic decay, and power/energy crises, compelling industries to invest heavily in alternative technologies."
    points = [
        "Causes operational shutdowns, retrenchments, and regional economic collapse.",
        "Forces reliance on costly synthetic alternatives and triggers energy crises.",
    ]
    return make_socio_question(
        "15_exhaustion_of_resources_and_energy_crisis",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_mine_exhaustion_triggers_employment_surges",
        diagram_spec=diag,
    )


def q16_dumping_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="dumping")
    
    prompt = (
        f"Foreign textile exporters are flooding the South African market with surplus shirts priced at R25 each, below local production costs. "
        "Which socio-economic trade practice does this represent in CAPS Business Studies?"
    )
    options = [
        "Dumping, where a foreign country or company exports excess goods to another country at prices far below its domestic home market price.",
        "Franchising, where an entrepreneur purchases the rights to operate a licensed business model.",
        "Collective bargaining, where unions negotiate fair remuneration packages for factory workers.",
        "Corporate Social Investment, where businesses invest in local community education bursaries.",
    ]
    correct_idx = 0
    expl = "Dumping occurs when international producers export surplus goods at artificially low prices—often below production costs—flooding the importing market and undercutting domestic producers."
    points = [
        "Exporting goods to an international market at prices lower than in the home market.",
        "Floods local markets with subsidized or excess foreign merchandise.",
    ]
    return make_socio_question(
        "16_dumping_definition_and_international_pricing",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_dumping_with_franchising_or_csi",
        diagram_spec=diag,
    )


def q17_dumping_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="dumping")
    
    prompt = (
        f"Due to the influx of cheap dumped apparel in {sc['city']}, {sc['company']} lost 35% of its wholesale orders. "
        "What is the damaging long-term impact of dumping on local South African manufacturing businesses?"
    )
    options = [
        "Local businesses cannot match artificially suppressed prices, leading to factory closures, loss of manufacturing capacity, and mass worker retrenchments.",
        "Local businesses double their profit margins because imported raw materials become free.",
        "It guarantees that local workers receive automatic statutory wage increases from SARS.",
        "It completely eliminates all competition from domestic sole traders.",
    ]
    correct_idx = 0
    expl = "Local producers cannot compete against dumped goods priced below cost. As sales collapse, domestic factories are forced to shut down, causing de-industrialization and widespread job losses."
    points = [
        "Domestic firms cannot compete with unfairly subsidized import pricing.",
        "Leads to factory insolvencies, de-industrialisation, and widespread retrenchments.",
    ]
    return make_socio_question(
        "17_dumping_impact_on_local_industry_closures",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_dumping_increases_local_manufacturing_profitability",
        diagram_spec=diag,
    )


def q18_strikes_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="action")
    
    prompt = (
        f"Following deadlocked wage negotiations at {sc['company']}, employees collectively refused to enter the plant to work. "
        "What is a 'strike' as a form of industrial action, and what triggers it?"
    )
    options = [
        "A collective refusal to work organized by employees or their trade union to compel the employer to accept unresolved demands regarding wages or conditions.",
        "An employer locking the factory gates to prevent employees from reporting for duty.",
        "A routine fire evacuation drill conducted under the Occupational Health and Safety Act.",
        "An informal golf weekend where managers discuss quarterly sales targets.",
    ]
    correct_idx = 0
    expl = "A strike is a concerted, collective stoppage of work by employees or their union to exert economic pressure on the employer to resolve workplace grievances, wage disputes, or working condition disputes."
    points = [
        "Collective refusal to work organized by employees or their union.",
        "Triggered by unresolved disputes over remuneration, working hours, or labour conditions.",
    ]
    return make_socio_question(
        "18_strikes_and_industrial_action_overview",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_strike_with_employer_lockout_or_fire_drill",
        diagram_spec=diag,
    )


def q19_crime_vs_mismanagement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="crime")
    
    prompt = (
        f"Management at {sc['company']} is revising audit controls. "
        "What is the key distinction between 'economic crime' and 'mismanagement of funds'?"
    )
    options = [
        "Economic crime involves illegal, deceptive activities like fraud or theft for unlawful gain, whereas mismanagement involves wrongful, negligent, or irregular use of funds by someone entrusted with authority.",
        "Economic crime only occurs in state parastatals, whereas mismanagement is restricted to spaza shops.",
        "Economic crime is completely legal under the Companies Act, whereas mismanagement carries the death penalty.",
        "There is zero distinction; both terms refer exclusively to software piracy.",
    ]
    correct_idx = 0
    expl = "Economic crime involves unlawful deception, theft, or money laundering (often by external or internal actors). Mismanagement of funds involves negligence, reckless spending, or policy violations by an authorized custodian of funds."
    points = [
        "Economic crime involves fraudulent or deceptive illegal gain.",
        "Mismanagement involves negligent, irregular expenditure by an authorized custodian.",
    ]
    return make_socio_question(
        "19_economic_crime_vs_mismanagement_comparison",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_economic_crime_and_mismanagement_are_identical",
        diagram_spec=diag,
    )


def q20_socio_cost_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed)
    
    prompt = (
        f"Operating amidst socio-economic challenges in {sc['city']}, {sc['company']} incurs rising costs for security, remedial staff training, and dispute mediation. "
        "How do contemporary socio-economic challenges directly affect the cost structures of South African enterprises?"
    )
    options = [
        "They impose significant non-productive expenditure (security, training, legal compliance, waste remediation), increasing unit production costs.",
        "They automatically reduce all raw material transport costs by half.",
        "They grant companies total tax exemption on all imported capital equipment.",
        "They guarantee that enterprise profit margins will increase by 25% each quarter.",
    ]
    correct_idx = 0
    expl = "Socio-economic issues force firms to spend large amounts on non-productive overheads (armed security, fraud audits, employee basic education, strike recovery), which drives up total production costs."
    points = [
        "Forces heavy overhead expenditure on security, remedial training, and compliance.",
        "Drives up operating cost per unit and depresses overall enterprise profit margins.",
    ]
    return make_socio_question(
        "20_socio_economic_cost_structure_impact",
        seed, prompt, options, correct_idx, expl, points,
        "believes_socio_economic_challenges_lower_production_costs",
        diagram_spec=diag,
    )


def q21_piracy_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed, highlight="copyright")
    
    prompt = (
        "Unauthorized bootleg copies of movies, music albums, and branded sportswear are replicated and sold in informal markets without owner consent. "
        "What is the definition of 'piracy' in CAPS Business Studies?"
    )
    options = [
        "The illegal replication, imitation, and unauthorized commercial sale of another person's protected work or intellectual property without permission.",
        "The legal importation of raw cotton fabrics under a certified customs clearance permit.",
        "The standard franchising of a fast-food brand to an independent restaurant owner.",
        "A formal strike where workers picket outside a commercial factory.",
    ]
    correct_idx = 0
    expl = "Piracy is the unauthorized, illegal replication, imitation, or distribution of copyrighted, patented, or trademarked material without the express consent of the intellectual property owner."
    points = [
        "Illegal copying, replication, or imitation of an owner's protected work.",
        "Sold or distributed without the permission or compensation of the registered owner.",
    ]
    return make_socio_question(
        "21_piracy_definition_and_unauthorized_replication",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_piracy_with_legal_customs_importation_or_franchising",
        diagram_spec=diag,
    )


def q22_piracy_impact_sectors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed, highlight="copyright")
    
    prompt = (
        "A software development firm and a recorded music label discover their products are being shared freely on illicit torrent sites. "
        "What is the immediate operational and commercial impact of piracy on the software and creative media sectors?"
    )
    options = [
        "Massive loss of sales revenue, inability to recoup research and development costs, and reduced motivation to produce new artistic or digital works.",
        "An immediate increase in royalty payments received by artists and developers.",
        "The complete elimination of cyber security threats across corporate networks.",
        "Guaranteed long-term employment contracts for all production studio staff.",
    ]
    correct_idx = 0
    expl = "Piracy deprives creators of fair sales income and royalties, making it impossible to recover development costs. This destroys incentives for artistic innovation and causes job losses in creative industries."
    points = [
        "Causes substantial financial loss in sales revenue and royalties.",
        "Demotivates artists/developers and threatens the viability of creative sectors.",
    ]
    return make_socio_question(
        "22_piracy_impact_on_creative_and_software_sectors",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_piracy_increases_royalty_payouts_to_creators",
        diagram_spec=diag,
    )


def q23_piracy_economic_consequences(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed, highlight="copyright")
    
    prompt = (
        "Beyond individual businesses, how does widespread commercial piracy affect the broader South African economy and state fiscus?"
    )
    options = [
        "It deprives the government of billions in Value Added Tax (VAT) and corporate tax revenues, while discouraging foreign direct investment.",
        "It provides the National Treasury with unearned windfall corporate tax receipts.",
        "It creates high-paying, formal pension-backed engineering careers for youth.",
        "It automatically reduces consumer price inflation across all food staples.",
    ]
    correct_idx = 0
    expl = "Pirated goods trade in the informal, unrecorded black market, evading VAT and corporate income taxes. This deprives the fiscus of critical tax revenue and deters international investment."
    points = [
        "Erodes national tax revenues (VAT, company tax, customs excise).",
        "Discourages foreign investment and harms national intellectual capital.",
    ]
    return make_socio_question(
        "23_economic_consequences_of_piracy_royalties_tax",
        seed, prompt, options, correct_idx, expl, points,
        "believes_piracy_generates_tax_receipts_for_the_fiscus",
        diagram_spec=diag,
    )


def q24_ip_framework(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed)
    
    prompt = (
        "Businesses rely on legal mechanisms to safeguard inventions, creative expressions, and brand symbols against piracy. "
        "Which three statutory instruments constitute the primary legal framework for Intellectual Property (IP) protection in South Africa?"
    )
    options = [
        "Copyright, Patents, and Trademarks.",
        "Overdrafts, Debentures, and Mortgages.",
        "Strikes, Lockouts, and Picketing.",
        "Monopolies, Oligopolies, and Cartels.",
    ]
    correct_idx = 0
    expl = "The three pillars of intellectual property protection defined in CAPS are: Copyright (creative/artistic works), Patents (technological inventions), and Trademarks (distinct brand logos and symbols)."
    points = [
        "Three IP solutions: Copyright, Patent, and Trademark.",
        "Provide legal mechanisms to prosecute piracy and protect intellectual capital.",
    ]
    return make_socio_question(
        "24_intellectual_property_legal_framework",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_ip_protections_with_credit_instruments_or_market_structures",
        diagram_spec=diag,
    )


def q25_copyright_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_ip_protection_spectrum_svg(seed, highlight="copyright")
    
    prompt = (
        f"An author published an original textbook on business management in {sc['city']}. "
        "What exclusive rights are granted to the author under 'copyright' protection?"
    )
    options = [
        "The exclusive legal right to publish, reproduce, perform, or record an original literary or artistic work, and to prevent unlawful replication.",
        "The exclusive right to manufacture any physical chemical compound for 50 years.",
        "The legal right to evict commercial tenants without a high court order.",
        "The right to operate a commercial retail store without municipal trading licences.",
    ]
    correct_idx = 0
    expl = "Copyright is an exclusive legal right assigned to creators of original literary, musical, dramatic, or artistic works to reproduce, publish, and sell their work, allowing legal action against infringers."
    points = [
        "Exclusive legal right to print, publish, perform, or record original creative work.",
        "Protects intellectual property from unauthorized copying or distribution.",
    ]
    return make_socio_question(
        "25_copyright_definition_and_original_works",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_copyright_with_patent_rights_or_tenant_evictions",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 01-25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_low_income_levels_and_skewed_distribution": q01_low_income,
    "02_inflation_impact_on_disposable_income": q02_inflation,
    "03_social_cultural_demographic_diversity": q03_social_demographics,
    "04_economic_crime_fraud_and_money_laundering": q04_economic_crime,
    "05_ethical_misconduct_definition_and_scope": q05_ethical_misconduct_overview,
    "06_sexual_harassment_definition_and_impact": q06_sexual_harassment,
    "07_corruption_bribery_and_misuse_of_power": q07_corruption,
    "08_mismanagement_of_funds_and_irregular_expenditure": q08_mismanagement_funds,
    "09_ethical_misconduct_impact_on_reputation_investors": q09_misconduct_reputation,
    "10_population_growth_and_infrastructure_strain": q10_population_growth,
    "11_illiteracy_and_written_contract_barriers": q11_illiteracy,
    "12_skills_shortage_productivity_and_rework": q12_skills_shortage,
    "13_unavailability_of_scarce_natural_resources": q13_unavailability_resources,
    "14_inefficiency_in_resource_use_and_wastage": q14_inefficiency_resources,
    "15_exhaustion_of_resources_and_energy_crisis": q15_exhaustion_resources,
    "16_dumping_definition_and_international_pricing": q16_dumping_definition,
    "17_dumping_impact_on_local_industry_closures": q17_dumping_impact,
    "18_strikes_and_industrial_action_overview": q18_strikes_overview,
    "19_economic_crime_vs_mismanagement_comparison": q19_crime_vs_mismanagement,
    "20_socio_economic_cost_structure_impact": q20_socio_cost_structure,
    "21_piracy_definition_and_unauthorized_replication": q21_piracy_definition,
    "22_piracy_impact_on_creative_and_software_sectors": q22_piracy_impact_sectors,
    "23_economic_consequences_of_piracy_royalties_tax": q23_piracy_economic_consequences,
    "24_intellectual_property_legal_framework": q24_ip_framework,
    "25_copyright_definition_and_original_works": q25_copyright_definition,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())
