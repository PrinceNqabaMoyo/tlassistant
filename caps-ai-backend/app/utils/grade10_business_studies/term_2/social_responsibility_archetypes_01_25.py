"""Grade 10 Business Studies - Term 2 - Topic 7: Social responsibility.
Archetypes 01 through 25.

Strictly adhering to:
- 6-Pillar Generator Contract
- Subskills 01–25: Core Social Responsibility, CSR/CSI, Triple Bottom Line, Poverty, Inclusivity, and HIV/AIDS initiatives
- Dynamic seed-varied vector 2D SVGs
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict

from app.utils.grade10_business_studies.term_2.social_responsibility_common import (
    build_community_development_matrix_svg,
    build_csr_stakeholder_pyramid_svg,
    build_sustainable_initiatives_flow_svg,
    make_csr_question,
    pick_csr_enterprise,
)


# ---------------------------------------------------------------------------
# Archetypes 01–25
# ---------------------------------------------------------------------------

def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_social_responsibility_definition_meaning: Core definition of social responsibility."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "01_social_responsibility_definition_meaning"

    prompt = (
        f"At {ent['name']} ({ent['sector']}), management emphasizes responsible citizenship. "
        "Referring to the CSR framework, which statement most accurately defines SOCIAL RESPONSIBILITY under CAPS?"
    )

    options = [
        "The moral and ethical duty of individuals and organizations to act in the best interests of their community, environment, and society as a whole.",
        "The legal requirement to maximize quarterly dividend payouts to private shareholders at the expense of employee wages.",
        "The exclusive responsibility of national government departments to fund local charitable sports clubs.",
        "The internal process of calculating annual corporate tax deductions for industrial manufacturing plant depreciation.",
    ]
    correct_index = 0

    explanation = (
        "In standard South African practice, social responsibility means that individuals and businesses have a duty to take responsibility "
        "for the impact of their decisions and operations on society and the environment, contributing positively to community well-being."
    )
    marking_points = [
        "Defines social responsibility as the duty of individuals and businesses to act in the best interests of society and environment (1 mark).",
        "Identifies active contribution toward community well-being and moral citizenship (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="PHILANTHROPIC")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="social_responsibility_definition_error",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_csr_corporate_citizenship_concept: Corporate social responsibility (CSR) and business as a corporate citizen."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "02_csr_corporate_citizenship_concept"

    prompt = (
        f"{ent['owner']} states that {ent['name']} is a 'corporate citizen' in {ent['city']}. "
        "What does the concept of CORPORATE SOCIAL RESPONSIBILITY (CSR) require from a commercial business?"
    )

    options = [
        "Managing the social, environmental, and economic impacts of its operations ethically, responsibly, and in line with public stakeholder expectations.",
        "Operating exclusively to maximize short-term cash profits without regard for environmental pollution or community welfare.",
        "Delegating 100% of internal managerial decisions to local municipal ward councillors.",
        "Guaranteeing that all retail consumer goods are sold below cost price to prevent competitors from trading.",
    ]
    correct_index = 0

    explanation = (
        "Corporate Social Responsibility (CSR) recognizes businesses as corporate citizens. It obligates enterprises to manage "
        "their operations ethically across social, environmental, and financial dimensions, respecting stakeholder expectations."
    )
    marking_points = [
        "Defines CSR as managing social, environmental, and economic operational impacts responsibly (1 mark).",
        "Explains business obligations as an ethical corporate citizen in broader society (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csr_corporate_citizenship_concept",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_csr_three_pillars_triple_bottom_line: Triple Bottom Line: People, Planet, Profit."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "03_csr_three_pillars_triple_bottom_line"

    prompt = (
        f"In formulating its long-term strategy, {ent['name']} adopts the Triple Bottom Line framework. "
        "Referring to the sustainable business cycle diagram, what are the three core pillars of this framework?"
    )

    options = [
        "People (Social equity), Planet (Environmental sustainability), and Profit (Economic viability).",
        "Price, Promotion, and Placement.",
        "Planning, Organising, and Leading.",
        "Purchasing, Production, and Public Relations.",
    ]
    correct_index = 0

    explanation = (
        "The Triple Bottom Line measures business success across three dimensions: People (social responsibility and employee welfare), "
        "Planet (environmental stewardship and carbon reduction), and Profit (sustainable economic earnings)."
    )
    marking_points = [
        "Identifies People, Planet, and Profit as the three pillars of the Triple Bottom Line (2 marks).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="CIRCULAR")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="triple_bottom_line_pillars",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Remembering",
    )


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_csr_vs_csi_conceptual_distinction: Distinguishing overarching CSR from CSI."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "04_csr_vs_csi_conceptual_distinction"

    prompt = (
        f"During an executive meeting at {ent['name']}, the board differentiates CSR from CSI. "
        "What is the key distinction between Corporate Social Responsibility (CSR) and Corporate Social Investment (CSI)?"
    )

    options = [
        "CSR is the comprehensive strategic commitment to ethical operations across all functions, whereas CSI refers to specific external projects and funding allocated directly to community upliftment.",
        "CSR refers strictly to commercial bank interest rates, while CSI refers to municipal property taxes.",
        "CSI is mandatory under the South African Constitution, while CSR is prohibited by the Companies Act.",
        "CSR applies exclusively to foreign multinationals, while CSI applies only to informal spaza shops.",
    ]
    correct_index = 0

    explanation = (
        "CSR is the overarching operational philosophy ensuring all business operations are ethical, fair, and sustainable. "
        "CSI (Corporate Social Investment) is a component of CSR that involves actual financial resources, time, and projects dedicated to community upliftment."
    )
    marking_points = [
        "Distinguishes CSR as an overarching operational philosophy and ethical commitment (1 mark).",
        "Identifies CSI as specific external investment projects and funds dedicated to community upliftment (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="PHILANTHROPIC")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csr_vs_csi_distinction",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_csr_environmental_carbon_footprint_reduction: Reducing carbon footprints, energy efficiency, solar."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "05_csr_environmental_carbon_footprint_reduction"

    prompt = (
        f"{ent['name']} installs rooftop solar panels and replaces diesel delivery vans with electric vehicles. "
        "Under CAPS Section 2, what environmental social responsibility goal does this directly achieve?"
    )

    options = [
        "Reducing the enterprise's carbon footprint by curbing greenhouse gas emissions from fossil fuel combustion.",
        "Exempting the enterprise from paying municipal water sanitation tariffs.",
        "Allowing the enterprise to trade without registering with the Companies and Intellectual Property Commission (CIPC).",
        "Forcing local competitors to sell their delivery trucks to the business at salvage value.",
    ]
    correct_index = 0

    explanation = (
        "A carbon footprint measures the total greenhouse gas emissions caused directly and indirectly by an entity. "
        "Adopting solar power and electric vehicles reduces fossil fuel combustion and lowers emissions, protecting the environment."
    )
    marking_points = [
        "Defines carbon footprint as total greenhouse gas emissions from operational activities (1 mark).",
        "Explains reduction via renewable solar energy and clean transport adoption (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="CLEAN")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="carbon_footprint_reduction_goal",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_csr_environmental_waste_reduction_recycling: Waste reduction, recycling, and eliminating single-use plastics."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "06_csr_environmental_waste_reduction_recycling"

    prompt = (
        f"In its factory and retail stores, {ent['name']} replaces single-use plastic bags with biodegradable paper bags "
        "and recycles 95% of packaging waste. How does proactive waste recycling advance corporate social responsibility?"
    )

    options = [
        "It conserves natural resources, minimizes landfill pollution, and demonstrates environmental stewardship to conscious consumers.",
        "It increases the enterprise's monthly municipal commercial electricity bills by 50%.",
        "It legally prohibits consumers from purchasing groceries from rival retail outlets.",
        "It causes commercial bank mortgage interest rates to drop to zero percent per annum.",
    ]
    correct_index = 0

    explanation = (
        "Recycling waste and eliminating single-use plastics reduces landfill strain, prevents environmental degradation, "
        "conserves raw materials, and enhances the enterprise's reputation as a responsible environmental steward."
    )
    marking_points = [
        "Explains environmental benefits: reduced landfill waste and resource conservation (1 mark).",
        "Connects eco-friendly practices to positive brand perception among consumers (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="RECYCLING")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="waste_recycling_csr_impact",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_csr_community_charitable_donations: Corporate donations of food, funds, and goods to registered NGOs."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "07_csr_community_charitable_donations"

    prompt = (
        f"Like major South African retailers, {ent['name']} regularly donates surplus groceries and funds to local orphanages and soup kitchens. "
        "What is the primary community benefit of corporate charitable donation programmes?"
    )

    options = [
        "They provide immediate humanitarian relief and nutritional support to vulnerable, impoverished community members.",
        "They eliminate the need for the enterprise to maintain audited annual financial statements.",
        "They allow the enterprise to avoid complying with the Basic Conditions of Employment Act.",
        "They legally transfer ownership of all community residential properties to the enterprise.",
    ]
    correct_index = 0

    explanation = (
        "Charitable donations of surplus food and funds to non-profit organizations provide immediate relief to impoverished "
        "families, fight community food insecurity, and uplift vulnerable citizens who lack basic survival resources."
    )
    marking_points = [
        "Identifies immediate humanitarian relief and nutritional support to vulnerable communities (1 mark).",
        "Explains partnership with registered NGOs to channel surplus corporate resources effectively (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="POVERTY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="charitable_donations_impact",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_csr_employee_volunteering_programmes: Employer-supported volunteer programmes."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "08_csr_employee_volunteering_programmes"

    prompt = (
        f"{ent['name']} grants employees two paid days per year to participate in community volunteer projects, such as building school classrooms. "
        "How do corporate employee volunteering programmes benefit both the community and the business?"
    )

    options = [
        "The community receives direct skilled labour and infrastructure assistance, while the business fosters employee teamwork, empathy, and high workplace morale.",
        "The business is legally permitted to deduct volunteer hours from statutory annual leave entitlements without employee consent.",
        "Volunteering completely exempts the enterprise from paying statutory corporate income tax to SARS.",
        "Employee volunteering forces competitors to shut down operations in the local district.",
    ]
    correct_index = 0

    explanation = (
        "Employee volunteering programmes empower communities through hands-on skills and labour while developing employee "
        "leadership, social awareness, and team cohesion, enhancing corporate culture and employee job satisfaction."
    )
    marking_points = [
        "Explains community benefit: direct provision of time, labour, and technical skills (1 mark).",
        "Explains enterprise benefit: higher staff engagement, team cohesion, and brand pride (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="EDUCATION")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="employee_volunteering_dual_benefit",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_csr_stakeholder_engagement_local_communities: Stakeholder dialogue identifying real community priorities."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "09_csr_stakeholder_engagement_local_communities"

    prompt = (
        f"Before launching an expensive community project in {ent['city']}, {ent['name']} conducts stakeholder consultations with community leaders. "
        "Why is continuous stakeholder engagement essential for effective corporate social responsibility?"
    )

    options = [
        "It ensures that social investments address genuine community-identified needs rather than imposing irrelevant or paternalistic corporate assumptions.",
        "It allows the enterprise to secretly fix retail consumer grocery prices across the province.",
        "It forces local community leaders to pay monthly membership fees to the enterprise.",
        "It transfers all company debt obligations onto local non-profit charitable trusts.",
    ]
    correct_index = 0

    explanation = (
        "Meaningful stakeholder engagement ensures corporate social investments address real grassroots needs (e.g. clean drinking "
        "water or school libraries) rather than superficial projects, securing community ownership, buy-in, and project sustainability."
    )
    marking_points = [
        "Explains alignment of CSR projects with real community-prioritized needs (1 mark).",
        "Avoids ineffective paternalism and secures community buy-in and long-term sustainability (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="COMMUNITY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="stakeholder_engagement_authenticity",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_csr_business_benefits_brand_goodwill: Commercial advantages of CSR: brand reputation, loyalty, investor attractiveness."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "10_csr_business_benefits_brand_goodwill"

    prompt = (
        f"Extensive research indicates that businesses investing in genuine CSR initiatives often outperform peers financially. "
        f"What commercial advantages does {ent['name']} gain from a strong corporate social responsibility record?"
    )

    options = [
        "Enhanced brand reputation, stronger customer loyalty, competitive differentiation, and improved attractiveness to ethical ESG investors.",
        "An immediate state guarantee that the business will never face market competition.",
        "Legal exemption from complying with the Labour Relations Act and Employment Equity Act.",
        "The right to issue counterfeit currency notes during periods of high inflation.",
    ]
    correct_index = 0

    explanation = (
        "Strong CSR generates significant commercial value: consumers prefer patronising socially responsible brands, "
        "investors prioritize ESG-compliant firms, and the business builds public goodwill that protects it during economic shocks."
    )
    marking_points = [
        "Identifies enhanced brand reputation and customer loyalty as commercial benefits (1 mark).",
        "Connects ESG compliance to increased investor confidence and competitive differentiation (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="SHARED_VALUE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csr_commercial_advantages",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_csr_business_benefits_employee_retention: Workforce morale, job satisfaction, and staff retention."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "11_csr_business_benefits_employee_retention"

    prompt = (
        f"Staff turnover drops significantly at {ent['name']} following the rollout of community housing and youth education projects. "
        "How does authentic corporate social responsibility positively affect internal human resources?"
    )

    options = [
        "Employees experience greater pride, organizational purpose, and job satisfaction, resulting in higher productivity and reduced staff turnover.",
        "It eliminates the need for the enterprise to pay monthly wages to its administrative employees.",
        "It forces workers to sign indefinite contracts with zero entitlement to sick or parental leave.",
        "It allows supervisors to extend daily shifts to twenty hours without paying overtime rates.",
    ]
    correct_index = 0

    explanation = (
        "Employees take genuine pride in working for an ethical, socially conscious employer. This sense of shared purpose "
        "boosts employee morale, strengthens loyalty, reduces costly staff turnover, and attracts top talent."
    )
    marking_points = [
        "Explains that CSR builds employee pride, purpose, and workplace engagement (1 mark).",
        "Identifies concrete HR benefits: lower turnover, improved retention, and top talent attraction (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csr_employee_retention_link",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_csr_challenges_implementation_costs: Financial and managerial constraints in implementing CSR."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "12_csr_challenges_implementation_costs"

    prompt = (
        f"Some shareholders at {ent['name']} question spending capital on community projects during difficult economic conditions. "
        "What is a primary managerial challenge when implementing corporate social responsibility programmes?"
    )

    options = [
        "Balancing the immediate financial costs of community initiatives against short-term shareholder profit expectations and cash flow constraints.",
        "Complying with municipal bylaws that prohibit commercial businesses from donating to charities.",
        "Managing the rapid influx of foreign international currency resulting from local community donations.",
        "Dealing with commercial banks that automatically cancel company bank accounts whenever CSR is mentioned.",
    ]
    correct_index = 0

    explanation = (
        "CSR initiatives require dedicated financial capital and managerial time. In tough trading climates, management faces "
        "the challenge of balancing long-term social investments against immediate shareholder expectations for dividends and profitability."
    )
    marking_points = [
        "Identifies financial capital cost and management resource allocation as CSR challenges (1 mark).",
        "Explains the tension between short-term shareholder returns and long-term community investments (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ECONOMIC")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csr_cost_shareholder_tension",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_csr_sustainability_vs_superficial_pr: Sustainable community development vs greenwashing / PR stunts."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "13_csr_sustainability_vs_superficial_pr"

    prompt = (
        f"A commercial competitor spends R50 000 on a one-off publicity photo donation, but dumps untreated effluent into a river. "
        "How does CAPS distinguish genuine corporate social responsibility from superficial PR stunts (greenwashing)?"
    )

    options = [
        "Genuine CSR embeds long-term, measurable ethical practices and sustainable community empowerment into daily operations, rather than one-off promotional publicity stunts.",
        "Genuine CSR is conducted exclusively by government state-owned enterprises without private sector participation.",
        "Superficial PR stunts are legally mandated by the South African Revenue Service for tax deductions.",
        "There is no difference, as all social responsibility programmes are purely marketing advertisements.",
    ]
    correct_index = 0

    explanation = (
        "Authentic CSR is a sustained, integrated operational philosophy that creates measurable, long-term social and environmental value. "
        "Superficial PR or 'greenwashing' involves cosmetic, token donations designed merely for public relations while core operations remain unethical."
    )
    marking_points = [
        "Distinguishes authentic CSR as sustained operational ethics and measurable community empowerment (1 mark).",
        "Critiques greenwashing as token, superficial publicity masking unethical core operations (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="AUTHENTIC")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="greenwashing_vs_authentic_csr",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_csr_ethical_resource_utilization: Ethical deployment of physical, human, and financial resources."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "14_csr_ethical_resource_utilization"

    prompt = (
        f"CAPS emphasizes that CSR governs how an enterprise conducts operations ethically using human, physical, and financial resources. "
        f"Which practice at {ent['name']} exemplifies ethical resource utilization?"
    )

    options = [
        "Paying fair living wages (human), conserving clean water and energy (physical), and publishing transparent audited accounts (financial).",
        "Demanding 80-hour workweeks without overtime pay while dumping chemical waste into public stormwater drains.",
        "Hiding corporate revenues in offshore tax havens while claiming insolvency to avoid paying supplier invoices.",
        "Terminating all female employees immediately upon marriage to reduce future maternity leave liabilities.",
    ]
    correct_index = 0

    explanation = (
        "Ethical resource utilization means treating human resources with dignity (fair wages, safe conditions), "
        "stewarding physical resources responsibly (waste reduction, energy efficiency), and deploying financial resources transparently."
    )
    marking_points = [
        "Identifies fair remuneration and safe workplace conditions for human resources (1 mark).",
        "Identifies conservation of physical resources and financial accounting transparency (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ethical_resource_management",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_csr_corporate_governance_king_iv_link: King IV principles of ethical leadership and stakeholder-inclusive governance."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "15_csr_corporate_governance_king_iv_link"

    prompt = (
        f"{ent['name']} aligns its corporate governance with the South African King IV Code. "
        "How does King IV integrate corporate social responsibility into corporate governance?"
    )

    options = [
        "It advocates stakeholder-inclusive governance, holding that the board must balance the legitimate needs of employees, society, and the environment alongside shareholders.",
        "It dictates that companies must focus exclusively on maximizing shareholder wealth while ignoring community concerns.",
        "It requires company directors to serve unpaid voluntary prison sentences every five years.",
        "It prohibits private commercial companies from publishing annual integrated financial reports.",
    ]
    correct_index = 0

    explanation = (
        "King IV establishes a stakeholder-inclusive governance philosophy: an enterprise is an integral part of society and must "
        "operate ethically, accounting for the legitimate needs of employees, customers, communities, and the natural environment."
    )
    marking_points = [
        "Explains King IV stakeholder-inclusive governance philosophy (1 mark).",
        "Recognises director accountability for social justice, ethical leadership, and environmental sustainability (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="king_iv_stakeholder_governance",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_poverty_initiative_food_security_soup_kitchens: Food donation programmes and mobile feeding schemes."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "16_poverty_initiative_food_security_soup_kitchens"

    prompt = (
        f"To address rampant food insecurity in communities surrounding {ent['city']}, {ent['name']} establishes a daily mobile soup kitchen. "
        "Under CAPS Section 2, why are food donation and feeding schemes considered vital poverty alleviation initiatives?"
    )

    options = [
        "They deliver immediate nutritional relief to destitute families, preventing child malnutrition and restoring human dignity.",
        "They legally compel all community members to register as full-time factory employees without salary.",
        "They allow the enterprise to dispose of expired, toxic chemical waste under the disguise of food donations.",
        "They eliminate the need for the municipal government to maintain clean drinking water reservoirs.",
    ]
    correct_index = 0

    explanation = (
        "Food donation initiatives provide vital humanitarian relief: mobile feeding kitchens deliver immediate, life-sustaining "
        "nutrition to impoverished households and vulnerable children, addressing acute hunger while broader development programmes take root."
    )
    marking_points = [
        "Identifies immediate nutritional support and hunger relief for impoverished households (1 mark).",
        "Explains protection of community health, dignity, and basic human rights (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="POVERTY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="food_security_initiative_purpose",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_poverty_initiative_education_bursaries_learnerships: Providing matriculant bursaries, apprenticeships, learnerships."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "17_poverty_initiative_education_bursaries_learnerships"

    prompt = (
        f"{ent['name']} sponsors full university bursaries and technical learnerships for underprivileged matriculants from local township schools. "
        "How do corporate education and learnership initiatives provide a sustainable solution to poverty and inequality?"
    )

    options = [
        "They equip youth with scarce technical qualifications and workplace experience, breaking the intergenerational cycle of poverty through gainful employment.",
        "They allow the enterprise to avoid registering its employee employment contracts with the Department of Employment and Labour.",
        "They permanently freeze consumer price inflation across all provincial retail markets.",
        "They transfer all corporate income tax liabilities onto university student representative councils.",
    ]
    correct_index = 0

    explanation = (
        "Education is the most sustainable anti-poverty intervention. Bursaries and SETA-accredited learnerships equip disadvantaged youth "
        "with market-relevant skills, enabling them to secure high-value employment and permanently escape poverty."
    )
    marking_points = [
        "Explains how technical skills and qualifications enable access to formal employment (1 mark).",
        "Identifies breaking the intergenerational cycle of poverty through sustainable education (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="EDUCATION")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="education_poverty_alleviation_link",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_poverty_initiative_sme_incubation_entrepreneurship: Investing in startups, mentoring entrepreneurs, supply chain incubation."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "18_poverty_initiative_sme_incubation_entrepreneurship"

    prompt = (
        f"{ent['name']} establishes a small business incubator providing seed funding, financial readiness training, and procurement contracts to local youth startups. "
        "How does supporting emerging entrepreneurs address systemic poverty in South Africa?"
    )

    options = [
        "It stimulates grassroots economic growth, fosters innovation, and empowers emerging entrepreneurs to create new sustainable jobs in their own communities.",
        "It allows the enterprise to unlawfully seize majority equity control of all emerging local businesses without payment.",
        "It replaces the statutory South African Reserve Bank repurchase interest rate mechanism.",
        "It legally prohibits small business owners from opening personal commercial banking accounts.",
    ]
    correct_index = 0

    explanation = (
        "Supporting emerging entrepreneurs through incubation and procurement opportunities drives economic inclusion. "
        "Small businesses are the primary engine of job creation in South Africa, generating local income and self-sustaining growth."
    )
    marking_points = [
        "Explains SME incubation driving local economic growth and sustainable job creation (1 mark).",
        "Identifies supply chain procurement and financial readiness mentoring as empowerment levers (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="POVERTY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="sme_incubation_poverty_solution",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_poverty_initiative_workplace_skills_upskilling: Adult basic education, technical training, and workplace upskilling."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "19_poverty_initiative_workplace_skills_upskilling"

    prompt = (
        f"{ent['name']} introduces fully funded workplace Adult Basic Education and Training (ABET) and computer literacy programmes for general workers. "
        "How does workplace upskilling contribute to social responsibility?"
    )

    options = [
        "It elevates employee productivity, enhances worker self-esteem, and qualifies general workers for promotional career progression and higher wages.",
        "It allows the employer to lawfully deduct all training expenses from employee basic minimum wage paychecks.",
        "It eliminates all workplace safety obligations under the Occupational Health and Safety Act.",
        "It forces workers to sign agreements renouncing their statutory rights to join registered trade unions.",
    ]
    correct_index = 0

    explanation = (
        "Internal upskilling and ABET training empower historically disadvantaged employees with literacy and technical skills. "
        "This enhances career mobility, increases earning potential, and improves employee family welfare."
    )
    marking_points = [
        "Identifies ABET and workplace upskilling as pathways to higher earning potential and promotions (1 mark).",
        "Connects employee educational empowerment to poverty reduction and workplace dignity (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="EDUCATION")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="workplace_upskilling_csr",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_inclusivity_initiative_workplace_diversity_training: Diversity and equity education programmes."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "20_inclusivity_initiative_workplace_diversity_training"

    prompt = (
        f"To address racial, cultural, and gender friction in the workplace, {ent['name']} rolls out mandatory diversity workshops for all managers and staff. "
        "What is the primary objective of diversity education in promoting social inclusivity?"
    )

    options = [
        "To foster mutual respect, dismantle unconscious bias, value diverse perspectives, and cultivate an inclusive work environment where all employees feel respected.",
        "To enforce rigid racial segregation across factory cafeterias and office workstations.",
        "To eliminate all employee performance appraisal reviews and annual salary increments.",
        "To mandate that all employees speak only one single language during personal lunch breaks.",
    ]
    correct_index = 0

    explanation = (
        "Diversity training educates employees and managers on the value of different cultural and demographic backgrounds, "
        "dismantling prejudice, preventing discrimination, and building an inclusive, cohesive workplace."
    )
    marking_points = [
        "Explains purpose: dismantling bias and promoting respect across racial, gender, and cultural groups (1 mark).",
        "Identifies creation of a welcoming, psychologically safe, and inclusive organizational culture (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="diversity_training_objective",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_inclusivity_initiative_accessible_workplace_design: Workplace modifications for persons with disabilities."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "21_inclusivity_initiative_accessible_workplace_design"

    prompt = (
        f"{ent['name']} installs wheelchair access ramps, wide automated doorways, accessible restrooms, and visual emergency strobe alarms across all facilities. "
        "How do these physical infrastructure modifications advance social responsibility in the workplace?"
    )

    options = [
        "They ensure universal physical accessibility, removing structural barriers so that persons with disabilities can work safely and with dignity.",
        "They legally exempt the enterprise from paying municipal commercial electricity utility tariffs.",
        "They allow the business to pay disabled workers 50% below the statutory National Minimum Wage.",
        "They eliminate the need for enterprise managers to hold formal staff meetings.",
    ]
    correct_index = 0

    explanation = (
        "Universal physical design ensures that workplaces do not segregate or disadvantage employees with physical disabilities. "
        "Installing ramps, lifts, and adapted workstations upholds constitutional human rights and promotes genuine workplace inclusion."
    )
    marking_points = [
        "Identifies removal of physical barriers for persons with disabilities (1 mark).",
        "Connects universal accessibility to human dignity, safety, and equal employment opportunity (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="accessible_workplace_inclusion",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_inclusivity_initiative_mentorship_programmes: Structured workplace mentorship initiatives (e.g. COMENSA)."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "22_inclusivity_initiative_mentorship_programmes"

    prompt = (
        f"{ent['name']} partners with COMENSA to pair emerging junior supervisors from disadvantaged backgrounds with senior executive mentors. "
        "How do structured mentorship programmes promote inclusivity and employment equity?"
    )

    options = [
        "They provide one-on-one professional coaching, career guidance, and executive sponsorship, accelerating the advancement of historically disadvantaged employees into managerial roles.",
        "They allow senior executives to transfer their legal fiduciary liabilities directly onto junior trainees.",
        "They legally ban junior employees from ever seeking external employment opportunities with competitor firms.",
        "They replace all formal written company policy manuals with informal verbal agreements.",
    ]
    correct_index = 0

    explanation = (
        "Structured workplace mentoring and coaching (as promoted by professional bodies like COMENSA) bridge experience gaps, "
        "nurture managerial talent, and ensure historically disadvantaged employees have fair opportunities to advance to senior leadership."
    )
    marking_points = [
        "Explains mentorship role in one-on-one career coaching, guidance, and talent development (1 mark).",
        "Identifies accelerated progression of historically disadvantaged employees into management (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="EDUCATION")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="mentorship_equity_advancement",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_inclusivity_initiative_equal_opportunity_policies: Transparent recruitment, fair evaluation, and non-discrimination."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "23_inclusivity_initiative_equal_opportunity_policies"

    prompt = (
        f"{ent['name']} revamps its recruitment policies, establishing blind CV screening and diverse interview panels. "
        "What fundamental principle of social responsibility does this policy overhaul enforce?"
    )

    options = [
        "Equal opportunity and merit-based fair treatment, eliminating unfair discrimination in hiring, promotions, and remuneration.",
        "Allowing human resources managers to hire only personal family relatives for executive positions.",
        "Banning all male applicants from applying for technical engineering apprenticeships.",
        "Enforcing mandatory retirement for all workers upon reaching the age of thirty-five.",
    ]
    correct_index = 0

    explanation = (
        "Equal opportunity policies eliminate nepotism, racial and gender discrimination, ensuring that all candidates are evaluated "
        "fairly based on competence and merit, aligning with the Employment Equity Act and constitutional equality."
    )
    marking_points = [
        "Identifies equal opportunity, fairness, and non-discrimination in hiring and promotion (1 mark).",
        "Links objective recruitment processes to constitutional human rights and equity compliance (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="equal_opportunity_fair_hiring",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_hivaids_initiative_workplace_education_destigmatization: Ongoing workshops combating HIV/AIDS stigma."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "24_hivaids_initiative_workplace_education_destigmatization"

    prompt = (
        f"Following the example of the Volkswagen Group in South Africa, {ent['name']} conducts regular workplace workshops to combat HIV/AIDS stigma. "
        "Why is destigmatization through education a critical workplace health initiative?"
    )

    options = [
        "It eliminates irrational fear and discrimination, encouraging open coexistence and prompting affected workers to seek early medical testing and treatment without fear of dismissal.",
        "It gives employers the legal right to publish confidential medical test results on public factory bulletin boards.",
        "It allows the enterprise to immediately dismiss any employee who tests positive for chronic health conditions.",
        "It legally prohibits employees from accessing public healthcare clinics during weekend hours.",
    ]
    correct_index = 0

    explanation = (
        "HIV/AIDS stigma prevents workers from seeking testing and medical support. Workplace education debunks myths, "
        "fosters a compassionate, supportive culture, and encourages employees to access confidential testing and early treatment."
    )
    marking_points = [
        "Explains that education combats fear, prejudice, and discriminatory stigma (1 mark).",
        "Encourages voluntary testing and early access to medical treatment without fear of victimisation (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="HEALTHCARE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="hivaids_destigmatization_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_hivaids_initiative_voluntary_testing_counseling: Providing free voluntary counseling and testing (VCT) facilities."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "25_hivaids_initiative_voluntary_testing_counseling"

    prompt = (
        f"{ent['name']} partners with an occupational health provider to offer free, voluntary, and strictly confidential HIV counseling and testing (VCT) on site. "
        "What is the primary benefit of confidential workplace VCT programmes?"
    )

    options = [
        "It enables workers to know their health status early in a supportive environment, facilitating immediate access to treatment and wellness support while protecting medical confidentiality.",
        "It allows factory supervisors to reassign HIV-positive employees to unpaid night watch duties.",
        "It gives the company authority to cancel private life insurance policies without notifying employees.",
        "It mandates that employees wear colored badges identifying their personal blood test results.",
    ]
    correct_index = 0

    explanation = (
        "Voluntary Counseling and Testing (VCT) empowers workers with knowledge of their status under strict medical confidentiality. "
        "Early diagnosis enables timely access to ARVs and lifestyle counseling, keeping employees healthy and productive."
    )
    marking_points = [
        "Identifies early diagnosis and immediate access to treatment and counseling (1 mark).",
        "Emphasises strict protection of medical confidentiality and employee privacy rights (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="HEALTHCARE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="vct_confidentiality_benefit",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


# Master registry mapping for Archetypes 01–25
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_social_responsibility_definition_meaning": build_subskill_01,
    "02_csr_corporate_citizenship_concept": build_subskill_02,
    "03_csr_three_pillars_triple_bottom_line": build_subskill_03,
    "04_csr_vs_csi_conceptual_distinction": build_subskill_04,
    "05_csr_environmental_carbon_footprint_reduction": build_subskill_05,
    "06_csr_environmental_waste_reduction_recycling": build_subskill_06,
    "07_csr_community_charitable_donations": build_subskill_07,
    "08_csr_employee_volunteering_programmes": build_subskill_08,
    "09_csr_stakeholder_engagement_local_communities": build_subskill_09,
    "10_csr_business_benefits_brand_goodwill": build_subskill_10,
    "11_csr_business_benefits_employee_retention": build_subskill_11,
    "12_csr_challenges_implementation_costs": build_subskill_12,
    "13_csr_sustainability_vs_superficial_pr": build_subskill_13,
    "14_csr_ethical_resource_utilization": build_subskill_14,
    "15_csr_corporate_governance_king_iv_link": build_subskill_15,
    "16_poverty_initiative_food_security_soup_kitchens": build_subskill_16,
    "17_poverty_initiative_education_bursaries_learnerships": build_subskill_17,
    "18_poverty_initiative_sme_incubation_entrepreneurship": build_subskill_18,
    "19_poverty_initiative_workplace_skills_upskilling": build_subskill_19,
    "20_inclusivity_initiative_workplace_diversity_training": build_subskill_20,
    "21_inclusivity_initiative_accessible_workplace_design": build_subskill_21,
    "22_inclusivity_initiative_mentorship_programmes": build_subskill_22,
    "23_inclusivity_initiative_equal_opportunity_policies": build_subskill_23,
    "24_hivaids_initiative_workplace_education_destigmatization": build_subskill_24,
    "25_hivaids_initiative_voluntary_testing_counseling": build_subskill_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())
