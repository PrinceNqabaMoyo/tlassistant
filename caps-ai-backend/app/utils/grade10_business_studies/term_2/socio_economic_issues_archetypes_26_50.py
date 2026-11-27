"""Grade 10 Business Studies Term 2 Topic 6: Contemporary Socio-Economic Issues.
Archetype Builders 26 to 50.

Focus areas:
- Piracy, Intellectual Property (Copyright, Patents, Trademarks), and R&D Incentives
- Counterfeiting, Bootlegging, Brand Reputation, and Consumer Safety
- Industrial Action, Protected vs Unprotected Strikes, and Dispute Resolution
- Political Disturbances, Civil Unrest, Supply Chain Disruptions, and Investor Confidence
- Workplace Violence, Hostile Environments, Crime Types, and Security Overheads

Compliant with:
- 6-pillar contract
- Zero diagram leaks
- Dynamic seed entropy
- File size < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_2.socio_economic_issues_common import (
    SA_BUSINESS_ENTITIES,
    build_piracy_counterfeiting_flow_svg,
    build_socio_economic_radar_svg,
    build_strike_dispute_timeline_svg,
    make_6pillar_question,
)


def _b26_def_piracy_intellectual_property(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    definitions = [
        ("The unauthorized copying, reproduction, distribution, or commercial exploitation of original artistic, literary, or technological works without the creator's legal consent", True),
        ("The formal registration of an annual corporate tax return with the national revenue service", False),
        ("The routine physical delivery of raw materials from accredited commercial suppliers", False),
        ("The lawful purchase of an original retail textbook from a registered university bookstore", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"Creative developers at {biz['name']} in {biz['location']} discover duplicate digital copies of their proprietary software online. "
        "Which statement most accurately defines the socio-economic and legal offence of piracy?"
    )
    explanation = (
        "Piracy is the unauthorized reproduction, distribution, or use of copyrighted material (software, music, films, books) "
        "without permission or royalty payments to the rightful intellectual property owner."
    )
    svg = build_piracy_counterfeiting_flow_svg("Copyright Law", "Digital Media", "Piracy", seed=seed)
    hints = [
        "Focus on unauthorized reproduction and exploitation of original creative work.",
        "Think of intellectual property theft without paying royalties.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="26_def_piracy_intellectual_property",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["piracy_definition_scope", "ip_infringement_basics"],
    )


def _b27_piracy_impact_revenue_loss(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    impacts = [
        ("Direct erosion of sales revenue and royalty income, which prevents creators and commercial firms from recovering production costs", True),
        ("An automatic subsidy deposited into the business bank account by online download platforms", False),
        ("A complete exemption from paying monthly commercial electricity tariffs", False),
        ("Instant doubling of retail customer footfall at physical high-street storefronts", False),
    ]
    correct = [i[0] for i in impacts if i[1]][0]
    opts = rng.sample([i[0] for i in impacts], 4)

    prompt = (
        f"The commercial director at {biz['name']} evaluates financial losses resulting from illicit torrent distribution. "
        "How does widespread digital or physical piracy directly undermine the financial viability of creative and software businesses?"
    )
    explanation = (
        "Piracy deprives businesses and creators of legitimate sales revenues and royalties, making it impossible to cover high "
        "initial production costs or sustain employment in the creative and software sectors."
    )
    svg = build_piracy_counterfeiting_flow_svg("Copyright", "Software Code", "Piracy", seed=seed)
    hints = [
        "Consider what happens to cash flow when consumers download or buy illicit copies instead of genuine products.",
        "Reflect on lost royalties and unpaid development expenditure.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="27_piracy_impact_revenue_loss",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["revenue_erosion_piracy", "royalty_loss_mechanisms"],
    )


def _b28_piracy_impact_rd_disincentive(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    effects = [
        ("It discourages innovators and investors from funding research and development, knowing their intellectual capital will be unlawfully duplicated", True),
        ("It compels companies to quadruple their annual technological research budgets", False),
        ("It ensures that local inventors receive automatic international acclaim and sovereign grant funding", False),
        ("It eliminates all patent filing fees across international commercial registries", False),
    ]
    correct = [e[0] for e in effects if e[1]][0]
    opts = rng.sample([e[0] for e in effects], 4)

    prompt = (
        f"At {biz['name']}, board members debate whether to allocate R5 million to develop a new educational application. "
        "How does the prevalence of digital piracy create a severe disincentive for research, development, and artistic innovation?"
    )
    explanation = (
        "When businesses cannot protect their innovations from unauthorized duplication, they face immense risk of failing to recoup "
        "heavy R&D investments, leading to reduced innovation, fewer jobs, and stagnation in technological sectors."
    )
    svg = build_piracy_counterfeiting_flow_svg("Patent & Copyright", "Proprietary Tech", "Piracy", seed=seed)
    hints = [
        "Think of the risk of investing millions in R&D if rivals copy it immediately without consequence.",
        "Consider why venture capitalists become reluctant to back unprotected innovations.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="28_piracy_impact_rd_disincentive",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["rd_disincentive_ip", "innovation_stagnation_piracy"],
    )


def _b29_ip_remedy_copyright_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    remedies = [
        ("The exclusive statutory legal right granted to creators of original literary works, music, films, photographs, and computer programs to prevent unauthorized copying", True),
        ("A municipal license permitting an enterprise to sell cooked meals on public pavements", False),
        ("A certificate approving the mechanical safety of heavy factory machinery", False),
        ("A legal document transferring commercial real estate ownership between two private companies", False),
    ]
    correct = [r[0] for r in remedies if r[1]][0]
    opts = rng.sample([r[0] for r in remedies], 4)

    prompt = (
        f"The creative team at {biz['name']} has authored an original series of technical training manuals. "
        "Which legal intellectual property remedy automatically protects these original literary and artistic works against unauthorized duplication?"
    )
    explanation = (
        "Copyright protects original literary, dramatic, musical, and artistic works, sound recordings, films, and computer programs, "
        "granting the author exclusive rights to reproduce, distribute, or adapt their creative expression."
    )
    svg = build_piracy_counterfeiting_flow_svg("Copyright Act", "Technical Manuals", "Unauthorized Copying", seed=seed)
    hints = [
        "Look for the legal protection designed for written manuals, books, music, and software.",
        "Recall the difference between copyright (creative expression) and patents (inventions).",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="29_ip_remedy_copyright_protection",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["copyright_scope_definition", "literary_software_protection"],
    )


def _b30_ip_remedy_patent_registration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    aspects = [
        ("An exclusive statutory right granted by the state for a novel invention, technological device, or unique industrial manufacturing process", True),
        ("A distinctive slogan or brand song used in national radio commercials", False),
        ("A casual gentleman's agreement sealed with an unrecorded handshake", False),
        ("A temporary tax clearance certificate issued by the South African Revenue Service", False),
    ]
    correct = [a[0] for a in aspects if a[1]][0]
    opts = rng.sample([a[0] for a in aspects], 4)

    prompt = (
        f"Engineers at {biz['name']} have engineered a brand new energy-efficient filtration mechanism. "
        "Which formal intellectual property instrument must management register with the CIPC to protect this novel technical invention?"
    )
    explanation = (
        "A patent is a 20-year monopoly right granted by the Companies and Intellectual Property Commission (CIPC) for a new, "
        "inventive, and industrially applicable device, process, or apparatus, preventing competitors from making or selling the invention."
    )
    svg = build_piracy_counterfeiting_flow_svg("Patent Protection", "Filtration Mechanism", "Imitation", seed=seed)
    hints = [
        "Focus on new technological inventions and unique physical or chemical processes.",
        "Remember that patents protect novel scientific and industrial inventions.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="30_ip_remedy_patent_registration",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["patent_vs_copyright", "cipc_patent_registration"],
    )


def _b31_ip_remedy_trademark_brand_defense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    markers = [
        ("A legally registered distinctive word, logo, symbol, or slogan that uniquely identifies and distinguishes a firm's goods or services from competitors", True),
        ("A chemical formula published in an open public scientific textbook", False),
        ("A standard monthly electricity meter reading report issued by the municipality", False),
        ("An internal spreadsheet listing raw material procurement purchase orders", False),
    ]
    correct = [m[0] for m in markers if m[1]][0]
    opts = rng.sample([m[0] for m in markers], 4)

    prompt = (
        f"{biz['name']} has operated under its distinctive brand logo for over a decade. "
        "What form of intellectual property protection safeguards this brand symbol and name against confusing imitation by market rivals?"
    )
    explanation = (
        "A trademark is a registered sign, word, design, logo, or slogan that distinguishes goods and services of one enterprise "
        "from those of competitors, protecting brand equity and preventing deceptive consumer confusion."
    )
    svg = build_piracy_counterfeiting_flow_svg("Trade Marks Act", "Corporate Logo & Name", "Brand Cloning", seed=seed)
    hints = [
        "Think of brand logos, corporate slogans, and distinguishing symbols.",
        "Recall what stops competitors from using identical logos on their goods.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="31_ip_remedy_trademark_brand_defense",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["trademark_brand_identification", "logo_protection_law"],
    )


def _b32_def_counterfeiting_imitation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    features = [
        ("The fraudulent manufacture and commercial distribution of fake products bearing forged brand names, logos, and packaging designed to deceive consumers", True),
        ("The genuine production of factory overstock sold at discounted prices during annual clearance sales", False),
        ("The legal white-label packaging of store-brand groceries produced by licensed subcontracting dairies", False),
        ("The recycling of discarded cardboard cartons into paper packaging materials", False),
    ]
    correct = [f[0] for f in features if f[1]][0]
    opts = rng.sample([f[0] for f in features], 4)

    prompt = (
        f"Investigators near {biz['name']} intercept shipments of fake branded merchandise from an unauthorized warehouse. "
        "Which description most accurately captures the meaning of counterfeiting in commercial trade?"
    )
    explanation = (
        "Counterfeiting is the fraudulent production and sale of goods imitating genuine branded products, using forged trademarks "
        "and deceptive packaging to mislead consumers into believing they are purchasing authentic items."
    )
    svg = build_piracy_counterfeiting_flow_svg("Trade Marks Act", "Branded Goods", "Counterfeiting", seed=seed)
    hints = [
        "Focus on forged brand names, fake logos, and deceptive imitation of genuine items.",
        "Contrast counterfeit goods with genuine factory seconds or generic store brands.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="32_def_counterfeiting_imitation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["counterfeiting_definition", "forged_trademarks_deception"],
    )


def _b33_counterfeiting_brand_reputation_damage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    damages = [
        ("When substandard fake goods fail or break, disgruntled consumers blame the genuine brand owner, destroying brand trust and hard-won reputation", True),
        ("Counterfeit imitations enhance consumer loyalty and brand prestige across international retail markets", False),
        ("The genuine brand owner automatically collects royalty payments from the illicit counterfeit distributors", False),
        ("Counterfeiting guarantees that the authentic business will never experience warranty claims", False),
    ]
    correct = [d[0] for d in damages if d[1]][0]
    opts = rng.sample([d[0] for d in damages], 4)

    prompt = (
        f"Brand custodians at {biz['name']} receive customer complaints about defective knock-off products bought at flea markets. "
        "How does the proliferation of counterfeit merchandise inflict long-term damage on the authentic business's market reputation?"
    )
    explanation = (
        "When cheap, substandard counterfeit products malfunction or fail, deceived consumers often hold the authentic brand responsible, "
        "eroding consumer confidence, tarnishing brand prestige, and degrading customer goodwill."
    )
    svg = build_piracy_counterfeiting_flow_svg("Brand Protection", "Authentic Goods", "Counterfeiting", seed=seed)
    hints = [
        "Think about consumer reactions when a cheap fake item breaks quickly.",
        "Consider who the consumer blames if they believed the fake item was genuine.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="33_counterfeiting_brand_reputation_damage",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["brand_equity_erosion", "consumer_distrust_fakes"],
    )


def _b34_counterfeiting_consumer_safety_hazards(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    hazards = [
        ("Severe consumer health hazards from toxic chemicals in fake cosmetics, ineffective fake medicines, or catastrophic brake failure from counterfeit auto components", True),
        ("Guaranteed medical wellness and extended life expectancy for patients consuming unlicensed pharmaceuticals", False),
        ("Enhanced vehicle safety and improved fuel economy resulting from unregulated counterfeit engine filters", False),
        ("Complete protection against electrical fires when using uncertified imitation power transformers", False),
    ]
    correct = [h[0] for h in hazards if h[1]][0]
    opts = rng.sample([h[0] for h in hazards], 4)

    prompt = (
        f"Product safety regulators inspecting retail stalls in {biz['location']} seize counterfeit goods. "
        "What acute consumer safety hazards arise when counterfeit medicines, cosmetics, and automotive parts enter the commercial market?"
    )
    explanation = (
        "Counterfeit products bypass rigorous quality control; fake pharmaceuticals contain inert or toxic substances, "
        "fake cosmetics cause chemical burns, and fake brake pads cause fatal road collisions, endangering human life."
    )
    svg = build_piracy_counterfeiting_flow_svg("SABS Standards", "Safety Critical Goods", "Counterfeiting", seed=seed)
    hints = [
        "Consider the absence of quality control in illicit workshops.",
        "Think of extreme examples: fake pills, fake brake pads, toxic cosmetic ingredients.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="34_counterfeiting_consumer_safety_hazards",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["consumer_safety_hazards", "substandard_counterfeit_risks"],
    )


def _b35_def_bootlegging_illicit_goods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    features = [
        ("The illegal manufacturing, smuggling, or unauthorized commercial distribution of regulated products like alcohol, tobacco, or media without paying statutory excise duties", True),
        ("The lawful exportation of fresh citrus fruit through registered commercial sea cargo ports", False),
        ("The statutory collection of customs duties by registered state revenue officials", False),
        ("The licensed retail sale of craft beverages complying with all municipal liquor board regulations", False),
    ]
    correct = [f[0] for f in features if f[1]][0]
    opts = rng.sample([f[0] for f in features], 4)

    prompt = (
        f"Community leaders in {biz['location']} raise alarms regarding illicit alcohol and untaxed cigarettes sold in back alleys. "
        "Which statement most accurately defines bootlegging in the South African socio-economic context?"
    )
    explanation = (
        "Bootlegging refers to the illegal manufacture, smuggling, and distribution of regulated goods (especially alcohol, tobacco, and recorded media) "
        "to evade statutory excise taxes, health standards, and government regulations."
    )
    svg = build_piracy_counterfeiting_flow_svg("Excise Compliance", "Regulated Goods", "Bootlegging", seed=seed)
    hints = [
        "Think of illicit liquor and untaxed cigarettes smuggled into townships.",
        "Focus on evasion of excise duties and health regulations.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="35_def_bootlegging_illicit_goods",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["bootlegging_definition", "illicit_excise_evasion"],
    )


def _b36_bootlegging_unfair_price_competition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    competition = [
        ("Because bootleggers evade VAT, excise duties, and labor compliance costs, they undercut legitimate law-abiding retailers on shelf price", True),
        ("Bootleggers are legally required to price their products 50% higher than authentic retail store prices", False),
        ("Legitimate retailers receive full tax refunds whenever bootleggers operate in their immediate neighbourhood", False),
        ("Bootlegging creates fair, transparent market equilibrium by subsidising formal commercial shopping malls", False),
    ]
    correct = [c[0] for c in competition if c[1]][0]
    opts = rng.sample([c[0] for c in competition], 4)

    prompt = (
        f"A licensed beverage retailer near {biz['name']} in {biz['location']} struggles against informal illicit sellers. "
        "Why does illicit bootlegging create severe and unfair price competition against legitimate, tax-paying businesses?"
    )
    explanation = (
        "Legitimate businesses pay excise duties, VAT, corporate tax, and fair wages; bootleggers evade all taxes and regulatory overheads, "
        "allowing them to sell illicit goods at artificially cheap prices that legitimate stores cannot match."
    )
    svg = build_piracy_counterfeiting_flow_svg("Tax Compliance", "Consumer Goods", "Bootlegging", seed=seed)
    hints = [
        "Consider what taxes and compliance costs legitimate retailers must pay.",
        "Notice why illicit sellers can charge significantly lower prices.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="36_bootlegging_unfair_price_competition",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["unfair_price_undercutting", "illicit_margin_advantages"],
    )


def _b37_bootlegging_government_tax_losses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    losses = [
        ("Billions of Rands in uncollected excise duties and VAT are lost, starving the state of revenue needed for schools, clinics, and infrastructure", True),
        ("The national treasury experiences an immediate surplus that eliminates the national sovereign debt", False),
        ("State hospitals receive direct private grant funding from illicit smuggling syndicates", False),
        ("Municipalities are relieved of all constitutional responsibilities to provide potable piped water", False),
    ]
    correct = [l[0] for l in losses if l[1]][0]
    opts = rng.sample([l[0] for l in losses], 4)

    prompt = (
        f"Fiscal policy analysts evaluating the macro environment of {biz['sector']} in South Africa review illicit trade data. "
        "What major macroeconomic consequence does large-scale bootlegging impose on national tax collections and public service delivery?"
    )
    explanation = (
        "Illicit trade and bootlegging deprive the South African Revenue Service (SARS) of billions in uncollected excise duties and VAT, "
        "reducing the national budget available for public hospitals, schools, policing, and vital road infrastructure."
    )
    svg = build_piracy_counterfeiting_flow_svg("SARS Revenue", "Public Services", "Bootlegging", seed=seed)
    hints = [
        "Think of the impact on national tax coffers when tobacco and alcohol bypass customs.",
        "Consider how lost tax revenue shrinks funding for roads, hospitals, and schools.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="37_bootlegging_government_tax_losses",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["tax_base_erosion", "sars_excise_losses"],
    )


def _b38_def_strikes_industrial_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    definitions = [
        ("A collective, temporary concerted refusal by employees to work, undertaken to compel their employer to accept workplace demands", True),
        ("A permanent resignation of an individual executive without submitting written notice", False),
        ("The routine dismissal of an incompetent employee following a fair disciplinary hearing", False),
        ("An annual company team-building weekend organized at a coastal resort", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"Factory workers at {biz['name']} down tools following a breakdown in wage negotiations. "
        "Which statement most accurately defines a strike under the Labour Relations Act (LRA)?"
    )
    explanation = (
        "Under the Labour Relations Act, a strike is a collective, concerted refusal to work (including a retardation or obstruction of work) "
        "by employees to compel their employer, or another employer, to resolve a workplace grievance or accept employment demands."
    )
    svg = build_strike_dispute_timeline_svg("Industrial Action", "Labour Dispute", "Collective Bargaining", seed=seed)
    hints = [
        "Focus on collective and concerted refusal to work by workers.",
        "Remember that strikes aim to pressure employers to resolve grievances or grant demands.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="38_def_strikes_industrial_action",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["strike_definition_lra", "collective_action_scope"],
    )


def _b39_strikes_protected_vs_unprotected(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    distinctions = [
        ("A protected strike adheres to all LRA procedures (CCMA referral, 30 days, 48h notice), preventing dismissal, whereas an unprotected strike bypasses rules and permits disciplinary dismissal", True),
        ("An unprotected strike grants striking workers complete immunity from criminal prosecution for vandalism", False),
        ("A protected strike requires employees to pay daily compensation fees to the company management", False),
        ("There is zero legal distinction between protected and unprotected strikes under South African statutory law", False),
    ]
    correct = [d[0] for d in distinctions if d[1]][0]
    opts = rng.sample([d[0] for d in distinctions], 4)

    prompt = (
        f"Management and union representatives at {biz['name']} consult labour attorneys during an impasse. "
        "What is the crucial legal distinction between a protected strike and an unprotected (wildcat) strike in South Africa?"
    )
    explanation = (
        "A protected strike complies with LRA procedural steps (conciliation at CCMA, 30-day certificate, 48-hour written notice), "
        "giving workers immunity from dismissal for striking; an unprotected strike does not comply, leaving participants vulnerable to dismissal."
    )
    svg = build_strike_dispute_timeline_svg("Legal Compliance", "Protected vs Unprotected", "CCMA Conciliation", seed=seed)
    hints = [
        "Look for compliance with statutory notice and CCMA conciliation steps.",
        "Recall what happens to employment protection during an illegal wildcat strike.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="39_strikes_protected_vs_unprotected",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["protected_strike_compliance", "wildcat_dismissal_risk"],
    )


def _b40_strikes_forms_go_slow_sit_in(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    forms = [
        ("A 'go-slow' involves deliberately reducing working speed and productivity without completely leaving the premises, while a 'sit-in' involves occupying the workplace", True),
        ("A 'go-slow' refers to driving delivery vehicles below 20 km/h on national toll freeways", False),
        ("A 'sit-in' involves management locking employees outside the factory security gates", False),
        ("A 'go-slow' guarantees that factory machinery operates without any fuel or electrical consumption", False),
    ]
    correct = [f[0] for f in forms if f[1]][0]
    opts = rng.sample([f[0] for f in forms], 4)

    prompt = (
        f"Instead of walking out, assembly workers at {biz['name']} deliberately slow down manufacturing line throughput to 20% of standard pace. "
        "Which form of industrial action does this deliberate slowdown illustrate, and how does it compare to a sit-in?"
    )
    explanation = (
        "A 'go-slow' is a form of industrial action where workers report for duty but deliberately perform tasks at an agonizingly slow pace to retard production; "
        "a 'sit-in' involves occupying factory floors or offices and refusing to vacate until demands are heard."
    )
    svg = build_strike_dispute_timeline_svg("Industrial Action Forms", "Go-Slow / Sit-In", "Dispute Escalation", seed=seed)
    hints = [
        "Focus on intentional reduction of working pace while remaining on the clock.",
        "Distinguish a go-slow from a total walkout or employer lockout.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="40_strikes_forms_go_slow_sit_in",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["go_slow_definition", "industrial_action_varieties"],
    )


def _b41_strikes_impact_production_backlogs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    impacts = [
        ("Manufacturing lines halt, customer delivery deadlines are breached, orders are cancelled, and contractual financial penalties accrue", True),
        ("Factory production instantly accelerates to record-breaking output levels", False),
        ("All domestic and international supply chains achieve zero-cost transportation", False),
        ("Corporate clients immediately double their advance payment deposits without receiving merchandise", False),
    ]
    correct = [i[0] for i in impacts if i[1]][0]
    opts = rng.sample([i[0] for i in impacts], 4)

    prompt = (
        f"Due to a two-week strike at {biz['name']} in {biz['location']}, assembly halls remain dark. "
        "What immediate operational and commercial damage does prolonged industrial strike action inflict on manufacturing firms?"
    )
    explanation = (
        "Prolonged strikes halt production lines, create massive order backlogs, cause missed customer deadlines, lead to cancelled contracts, "
        "and inflict heavy penalty fees, potentially driving clients permanently to competitors."
    )
    svg = build_strike_dispute_timeline_svg("Production Halt", "Operational Impact", "Supply Chain Disruption", seed=seed)
    hints = [
        "Trace what happens to orders, production, and deadlines when machines are idle.",
        "Think of client penalties and missed fulfillment dates.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="41_strikes_impact_production_backlogs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["production_backlog_costs", "contractual_penalty_breach"],
    )


def _b42_strikes_impact_no_work_no_pay(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    principles = [
        ("Employers are not legally obligated to pay wages or salaries to striking workers for days on which no labour was provided", True),
        ("Employers must pay double overtime wages to workers while they participate in picket marches", False),
        ("Striking workers receive guaranteed state compensation equal to their full gross monthly earnings", False),
        ("The company must deposit 100% of executive bonuses into striking workers' personal bank accounts", False),
    ]
    correct = [p[0] for p in principles if p[1]][0]
    opts = rng.sample([p[0] for p in principles], 4)

    prompt = (
        f"During industrial strike action at {biz['name']}, payroll administrators apply statutory wage deductions. "
        "What does the fundamental legal principle of 'no work, no pay' establish regarding employee remuneration during strike action?"
    )
    explanation = (
        "Under the 'no work, no pay' statutory rule, employers have the legal right to withhold wages, salaries, and benefits "
        "for the exact duration that striking workers withdraw their labour, creating direct financial pressure on employees."
    )
    svg = build_strike_dispute_timeline_svg("Remuneration", "No Work No Pay", "Statutory Rule", seed=seed)
    hints = [
        "Recall what happens to paychecks when workers withdraw their labour.",
        "Remember that employers are under no obligation to pay for unworked hours.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="42_strikes_impact_no_work_no_pay",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["no_work_no_pay_rule", "strike_wage_withholding"],
    )


def _b43_strikes_impact_property_damage_intimidation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    consequences = [
        ("Damage to plant machinery, physical intimidation of non-striking staff, and bitter lingering hostility between labour and executive leadership", True),
        ("Immediate establishment of lifelong harmonious friendships between union shop stewards and board directors", False),
        ("Automatic upgrade and modernization of damaged warehouse premises paid by labour unions", False),
        ("Total immunity from municipal bylaws regarding noise, traffic, and public road blockades", False),
    ]
    correct = [c[0] for c in consequences if c[1]][0]
    opts = rng.sample([c[0] for c in consequences], 4)

    prompt = (
        f"A strike outside {biz['name']} turns volatile when picketers blockade factory entrances. "
        "What detrimental secondary impacts can occur when industrial action is accompanied by intimidation and violence?"
    )
    explanation = (
        "Strike violence and intimidation lead to damaged premises, burnt delivery vehicles, physical trauma for non-striking staff, "
        "and toxic workplace relationships that hinder productivity long after the formal wage agreement is signed."
    )
    svg = build_strike_dispute_timeline_svg("Strike Volatility", "Vandalism & Intimidation", "Secondary Strike Risk", seed=seed)
    hints = [
        "Consider secondary consequences beyond simple work stoppage.",
        "Notice property damage, threat to non-strikers, and damaged labor relations.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="43_strikes_impact_property_damage_intimidation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["strike_violence_fallout", "post_strike_labor_hostility"],
    )


def _b44_def_political_disturbance_unrest(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    definitions = [
        ("Public protests, riots, service delivery demonstrations, and civil unrest triggered by political grievances that disrupt normal civic and economic life", True),
        ("The regular municipal parliamentary debate broadcast live on public television", False),
        ("The peaceful voting process conducted during national democratic general elections", False),
        ("An internal company meeting called to discuss the quarterly financial dividend policy", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"Regional business chambers near {biz['location']} review emergency response protocols. "
        "Which statement most accurately defines political disturbances and civil unrest within the macro business environment?"
    )
    explanation = (
        "Political disturbances encompass civil unrest, riots, service delivery protests, and politically motivated disruptions "
        "that destabilize communities, block transport arteries, and temporarily shut down economic commerce."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Focus on riots, service protests, and public disruptions motivated by political or civic grievances.",
        "Distinguish between peaceful voting and turbulent civic unrest.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="44_def_political_disturbance_unrest",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["civil_unrest_definition", "political_disturbance_scope"],
    )


def _b45_political_disturbance_supply_disruption(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    disruptions = [
        ("Burning tyres block transport corridors, logistics trucks cannot deliver inputs, retail shelves empty, and employees are stranded", True),
        ("Logistics delivery turnaround times improve by 75% across regional highways", False),
        ("Raw material supplier costs immediately drop to zero across all transport routes", False),
        ("Freight carriers are granted unlimited free diesel fuel at regional distribution depots", False),
    ]
    correct = [d[0] for d in disruptions if d[1]][0]
    opts = rng.sample([d[0] for d in disruptions], 4)

    prompt = (
        f"During widespread service delivery protests in {biz['location']}, logistics routes connected to {biz['name']} are blocked. "
        "How do violent political disturbances and road blockades directly paralyze commercial business supply chains?"
    )
    explanation = (
        "Road barricades, burning debris, and transit shutdowns prevent trucks from transporting raw materials and finished stock, "
        "empty retail shelves, and prevent workers from safely commuting, bringing commerce to an absolute standstill."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Think of blocked highways, stranded delivery trucks, and empty store shelves.",
        "Consider worker commuting hazards during public protests.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="45_political_disturbance_supply_disruption",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["supply_chain_paralysis", "transit_blockade_impact"],
    )


def _b46_political_disturbance_investor_flight(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    consequences = [
        ("Declining business confidence leads foreign and domestic investors to withdraw capital, cancel expansion projects, and downgrade sovereign credit ratings", True),
        ("Foreign multinational conglomerates immediately double their direct capital investments in regional factories", False),
        ("Domestic commercial banks lower all commercial lending interest rates to zero percent", False),
        ("The South African Rand strengthens rapidly against all major global reserve currencies", False),
    ]
    correct = [c[0] for c in consequences if c[1]][0]
    opts = rng.sample([c[0] for c in consequences], 4)

    prompt = (
        f"Economists reviewing macroeconomic trends in the {biz['sector']} industry warn of sustained civil unrest. "
        "What long-term macroeconomic damage does persistent political instability inflict upon investor confidence and capital inflows?"
    )
    explanation = (
        "Persistent civil unrest elevates perceived country risk, causing foreign and local investors to halt or disinvest capital, "
        "reducing infrastructure development, triggering sovereign credit downgrades, and dampening job creation."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Consider how investors view capital safety in countries plagued by riots.",
        "Think of disinvestment, project cancellations, and sovereign downgrades.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="46_political_disturbance_investor_flight",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["capital_flight_instability", "investor_confidence_erosion"],
    )


def _b47_def_workplace_violence_intimidation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    definitions = [
        ("Any act or threat of physical assault, harassment, verbal abuse, or hostile intimidation occurring at the workplace", True),
        ("A constructive performance appraisal meeting discussing agreed quarterly targets", False),
        ("A friendly game of soccer played during the company weekend social league", False),
        ("An administrative query regarding a claim submitted on medical aid expenses", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"The health and safety committee at {biz['name']} updates the firm's occupational conduct code. "
        "Which statement most accurately defines workplace violence and intimidation under modern labour standards?"
    )
    explanation = (
        "Workplace violence includes physical assaults, threats of assault, verbal abuse, sexual harassment, bullying, "
        "and coercive intimidation that creates a hostile, dangerous, and fear-filled work environment."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Include both physical assaults and emotional/verbal harassment or intimidation.",
        "Distinguish between constructive appraisals and hostile behavior.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="47_def_workplace_violence_intimidation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["workplace_violence_scope", "hostile_environment_definition"],
    )


def _b48_violence_impact_trauma_turnover(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    impacts = [
        ("Victimized workers experience psychological trauma, chronic stress, increased medical sick leave, and high staff resignation rates", True),
        ("Employees display heightened organizational loyalty and enthusiastically volunteer for unpaid overtime", False),
        ("Workplace teamwork, collaboration, and mutual trust reach all-time historic peaks", False),
        ("The company's commercial reputation as an employer of choice improves across national surveys", False),
    ]
    correct = [i[0] for i in impacts if i[1]][0]
    opts = rng.sample([i[0] for i in impacts], 4)

    prompt = (
        f"Human resource officers at {biz['name']} investigate an incident involving bullying and physical threats on the factory floor. "
        "What destructive human resource consequences follow if management fails to decisively stamp out workplace violence?"
    )
    explanation = (
        "Unaddressed violence and intimidation destroy morale, cause acute post-traumatic stress and depression, inflate sick leave, "
        "and prompt skilled, valuable employees to resign, leaving the firm with high turnover and toxic workplace culture."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Consider the mental health impact on employees who feel unsafe at work.",
        "Think of resignations, absenteeism, and lost organizational productivity.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="48_violence_impact_trauma_turnover",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["trauma_retention_loss", "toxic_culture_attrition"],
    )


def _b49_crime_types_theft_hijacking_cyber(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    threats = [
        ("Armed robbery of cash takings, transit cargo hijacking, cable/copper vandalism, and digital ransomware extortion", True),
        ("Registering annual corporate financial accounts with the national intellectual property regulator", False),
        ("Paying monthly municipal property assessments and utility tariffs on time", False),
        ("Conducting routine fire evacuation drills under certified emergency safety marshals", False),
    ]
    correct = [t[0] for t in threats if t[1]][0]
    opts = rng.sample([t[0] for t in threats], 4)

    prompt = (
        f"Security consultants at {biz['name']} in {biz['location']} present a commercial crime risk matrix. "
        "Which grouping identifies the most prevalent physical and digital crimes threatening commercial enterprises in South Africa?"
    )
    explanation = (
        "South African enterprises face severe crime risks including cash-in-transit/store armed robberies, cargo truck hijacking, "
        "infrastructure/cable theft disrupting utilities, burglary, and increasingly sophisticated digital fraud and cyber ransomware."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Look for real threats: armed robbery, logistics hijacking, infrastructure theft, and cybercrime.",
        "Contrast real crimes with routine administrative compliance actions.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="49_crime_types_theft_hijacking_cyber",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["commercial_crime_typologies", "cyber_physical_crime_matrix"],
    )


def _b50_crime_impact_security_insurance_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biz = rng.choice(SA_BUSINESS_ENTITIES)
    overheads = [
        ("Heavy expenditures on armed response guards, electric fencing, CCTV networks, tracking devices, and escalating insurance premiums", True),
        ("A complete reduction of all security overhead costs to zero Rands per month", False),
        ("An automatic subsidy from insurance underwriters covering all operational transport expenses", False),
        ("A statutory exemption releasing the company from paying any municipal security levies", False),
    ]
    correct = [o[0] for o in overheads if o[1]][0]
    opts = rng.sample([o[0] for o in overheads], 4)

    prompt = (
        f"Reviewing financial statements for {biz['name']}, financial director {biz['owner']} examines overhead expenses. "
        "What massive recurring cost burden does endemic crime impose on South African commercial business operations?"
    )
    explanation = (
        "Operating in high-crime environments forces businesses to divert substantial capital into private security forces, "
        "perimeter defenses (fencing, cameras, access control), vehicle tracking, and exorbitant insurance premiums, squeezing profit margins."
    )
    svg = build_socio_economic_radar_svg("Labour Unrest & Crime", seed=seed)
    hints = [
        "Think of the security infrastructure South African businesses must install.",
        "Consider guards, armed response, CCTV, vehicle trackers, and insurance premiums.",
        "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    ]
    return make_6pillar_question(
        subskill_id="50_crime_impact_security_insurance_costs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["security_overhead_inflation", "crime_insurance_premium_burden"],
    )


# ---------------------------------------------------------------------------
# Registry of Builders 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_def_piracy_intellectual_property": _b26_def_piracy_intellectual_property,
    "27_piracy_impact_revenue_loss": _b27_piracy_impact_revenue_loss,
    "28_piracy_impact_rd_disincentive": _b28_piracy_impact_rd_disincentive,
    "29_ip_remedy_copyright_protection": _b29_ip_remedy_copyright_protection,
    "30_ip_remedy_patent_registration": _b30_ip_remedy_patent_registration,
    "31_ip_remedy_trademark_brand_defense": _b31_ip_remedy_trademark_brand_defense,
    "32_def_counterfeiting_imitation": _b32_def_counterfeiting_imitation,
    "33_counterfeiting_brand_reputation_damage": _b33_counterfeiting_brand_reputation_damage,
    "34_counterfeiting_consumer_safety_hazards": _b34_counterfeiting_consumer_safety_hazards,
    "35_def_bootlegging_illicit_goods": _b35_def_bootlegging_illicit_goods,
    "36_bootlegging_unfair_price_competition": _b36_bootlegging_unfair_price_competition,
    "37_bootlegging_government_tax_losses": _b37_bootlegging_government_tax_losses,
    "38_def_strikes_industrial_action": _b38_def_strikes_industrial_action,
    "39_strikes_protected_vs_unprotected": _b39_strikes_protected_vs_unprotected,
    "40_strikes_forms_go_slow_sit_in": _b40_strikes_forms_go_slow_sit_in,
    "41_strikes_impact_production_backlogs": _b41_strikes_impact_production_backlogs,
    "42_strikes_impact_no_work_no_pay": _b42_strikes_impact_no_work_no_pay,
    "43_strikes_impact_property_damage_intimidation": _b43_strikes_impact_property_damage_intimidation,
    "44_def_political_disturbance_unrest": _b44_def_political_disturbance_unrest,
    "45_political_disturbance_supply_disruption": _b45_political_disturbance_supply_disruption,
    "46_political_disturbance_investor_flight": _b46_political_disturbance_investor_flight,
    "47_def_workplace_violence_intimidation": _b47_def_workplace_violence_intimidation,
    "48_violence_impact_trauma_turnover": _b48_violence_impact_trauma_turnover,
    "49_crime_types_theft_hijacking_cyber": _b49_crime_types_theft_hijacking_cyber,
    "50_crime_impact_security_insurance_costs": _b50_crime_impact_security_insurance_costs,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())
