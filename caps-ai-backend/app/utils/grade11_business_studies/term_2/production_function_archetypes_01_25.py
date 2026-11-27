"""Grade 11 Business Studies - Term 2 - Topic 16: The production function.
Archetypes 01 to 25: Production Systems, Production Planning & Production Control, and Safety Foundations.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_2.production_function_common import (
    MANUFACTURING_SCENARIOS,
    build_production_planning_and_control_cycle_svg,
    build_production_systems_matrix_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_meaning_and_role_of_production_function(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    svg = build_production_systems_matrix_svg(seed, highlight_system=scenario["system"])

    correct = "The process of transforming raw materials and inputs into finished goods of high quality to satisfy customer demand"
    distractors = [
        "The process of advertising goods and negotiating distribution channels with retail intermediaries",
        "The process of recruiting, inducting, and negotiating remuneration for factory line operators",
        "The administrative auditing of balance sheets and managing cash flow liquidity for shareholders",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="01_meaning_and_role_of_production_function",
        title="Meaning and Role of the Production Function",
        question_text=(
            f"Refer to the production system diagram. At {scenario['name']} based in {scenario['location']}, "
            f"management is reviewing its core operational mandate for manufacturing {scenario['product']}. "
            f"Which statement correctly defines the primary role and function of the production department in this enterprise?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "The production function is defined in Business Studies as the operational activity where inputs "
            "(raw materials, labour, capital, and technology) are transformed into finished products or services "
            "that meet specified quality standards and satisfy consumer requirements."
        ),
        hints=[
            "Focus on the conversion of industrial inputs into final salable products.",
            "Distinguish production from marketing, human resources, or financial accounting.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify definition of production function", "marks": 2},
            {"step": "Distinguish operational transformation from peripheral functions", "marks": 2},
        ],
        misconception_tags=["confusing_production_with_marketing", "narrow_definition_of_operations"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_02_characteristics_of_mass_flow_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "mass"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="mass")

    correct = "Continuous flow of high volumes of identical, standardized items moving sequentially through dedicated assembly lines"
    distractors = [
        "Intermittent manufacturing where workers change tools daily to handcraft bespoke individual orders",
        "Small groups of heterogeneous items produced exclusively upon receipt of advance customer deposits",
        "Flexible workshop setups where general-purpose tools are shared across completely unrelated goods",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="02_characteristics_of_mass_flow_production",
        title="Characteristics of Mass / Flow Production",
        question_text=(
            f"Refer to the production spectrum diagram. {scenario['name']} operates a continuous flow system for producing {scenario['product']}. "
            f"Which of the following is a defining operational characteristic of this mass production system?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Mass (flow or continuous) production is characterized by large quantities of standardized, identical products "
            "moving continuously along an automated or mechanical assembly line, where workers perform specialized, repetitive tasks."
        ),
        hints=[
            "Consider high volume, strict standardization, and continuous assembly line flow.",
            "Mass production avoids custom modifications between individual units.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify mass production characteristics", "marks": 2},
            {"step": "Recognize continuous assembly line standardized flow", "marks": 2},
        ],
        misconception_tags=["confusing_mass_with_batch", "ignoring_assembly_line_continuous_flow"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_03_advantages_of_mass_continuous_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "mass"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="mass")

    correct = "Substantially lower unit production cost achieved through economies of scale and rapid turnaround time"
    distractors = [
        "Unrestricted flexibility to customize every individual unit to distinct client specifications",
        "Negligible initial capital expenditure required for factory setup and tooling",
        "Total immunity of the production line from mechanical breakdowns or power interruptions",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="03_advantages_of_mass_continuous_production",
        title="Advantages of Mass Production",
        question_text=(
            f"Refer to the production systems comparative matrix. When {scenario['name']} scaled its operations to mass production for {scenario['product']}, "
            f"which major operational advantage did the company realize?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "A primary advantage of mass production is that high output volumes spread fixed overhead costs over millions of units, "
            "achieving economies of scale, dramatically reducing unit cost, and speeding up turnaround time."
        ),
        hints=[
            "Think about what happens to unit costs when fixed machinery costs are divided over huge volumes.",
            "Consider economies of scale and standardized speed.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify cost efficiency and economies of scale in mass production", "marks": 2},
            {"step": "Explain turnaround speed and unit cost reduction", "marks": 2},
        ],
        misconception_tags=["assuming_mass_production_is_flexible", "confusing_setup_cost_with_unit_cost"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_04_disadvantages_and_inflexibility_of_mass_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "mass"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="mass")

    correct = "Extreme operational inflexibility to switch products and the risk that a breakdown at one station halts the entire line"
    distractors = [
        "Excessively high variable cost per unit that forces selling prices above market averages",
        "The need to hire only highly paid master craftsmen with versatile tailoring or sculpting skills",
        "The inability to conduct standardized automated quality control checks across the output",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="04_disadvantages_and_inflexibility_of_mass_production",
        title="Disadvantages and Inflexibility of Mass Production",
        question_text=(
            f"Refer to the production systems matrix. What is the most severe operational risk and drawback faced by "
            f"{scenario['name']} when relying entirely on a mass continuous production line?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Mass production requires massive capital investment in dedicated, inflexible machinery. If market demand shifts "
            "or a single machine station suffers mechanical failure, the entire production line stops, generating heavy idle costs."
        ),
        hints=[
            "What happens if one automated station breaks on a connected conveyor line?",
            "Can dedicated mass production equipment easily produce bespoke goods?",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify operational vulnerability of linked assembly lines", "marks": 2},
            {"step": "Explain product inflexibility and high capital downtime risk", "marks": 2},
        ],
        misconception_tags=["assuming_assembly_lines_are_fault_tolerant", "confusing_worker_motivation_with_system_breakdown"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_05_characteristics_of_batch_production_systems(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "batch"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="batch")

    correct = "Goods are processed in specified group quantities, with each batch finishing completely before machinery is re-set for the next"
    distractors = [
        "A single unique item is fabricated from beginning to end by an individual artisan to client sketches",
        "An uninterrupted conveyor belt moves identical units non-stop without ever modifying equipment settings",
        "Raw materials are stored indefinitely because production only occurs once a year during annual audit reviews",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="05_characteristics_of_batch_production_systems",
        title="Characteristics of Batch Production Systems",
        question_text=(
            f"Refer to the production systems comparative matrix. At {scenario['name']} in {scenario['location']}, "
            f"production is organized into distinct batches of {scenario['product']}. "
            f"Which operational feature accurately describes this batch manufacturing method?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "In batch production, products pass through manufacturing stages in distinct groups (batches). "
            "All units in a batch complete an operation before the entire lot moves to the next station, allowing moderate variety."
        ),
        hints=[
            "Look for the term 'groups' or 'batches' moving through sequential stages.",
            "Machinery is reset or adjusted between different batches.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define batch production grouping mechanism", "marks": 2},
            {"step": "Contrast batch progression with continuous or custom fabrication", "marks": 2},
        ],
        misconception_tags=["confusing_batch_with_job", "assuming_batch_means_random_sizes"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_06_advantages_and_flexibility_of_batch_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "batch"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="batch")

    correct = "Enables product variety and adaptation to seasonal demand while still capturing bulk-purchasing discounts for raw materials"
    distractors = [
        "Completely eliminates all machinery setup time and retooling between product runs",
        "Guarantees the lowest theoretical unit cost among all production systems regardless of volume",
        "Requires zero warehouse space for storing work-in-progress or finished goods inventory",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="06_advantages_and_flexibility_of_batch_production",
        title="Advantages and Flexibility of Batch Production",
        question_text=(
            f"Refer to the production systems matrix. Why is batch production particularly advantageous for an enterprise like "
            f"{scenario['name']} that supplies varied product lines of {scenario['product']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Batch production provides vital flexibility: the business can switch recipes or designs to match seasonal demand "
            "or specific client orders, while still buying raw materials in bulk and achieving lower unit costs than job production."
        ),
        hints=[
            "Balance between variety/flexibility and bulk economies.",
            "Batch systems allow changing colors, sizes, or flavors without buying new factories.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify operational flexibility to seasonal variations", "marks": 2},
            {"step": "Explain bulk buying benefits relative to job production", "marks": 2},
        ],
        misconception_tags=["assuming_batch_eliminates_changeover_costs", "underestimating_batch_flexibility"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_07_disadvantages_and_storage_costs_of_batch_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "batch"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="batch")

    correct = "Downtime during machinery reset between batches and increased storage costs for work-in-progress and finished stock"
    distractors = [
        "Total inability to inspect products until the entire financial fiscal year has closed",
        "Extremely high craft wages because every machine operator must be an independent design engineer",
        "The permanent destruction of factory tooling whenever a different recipe or size is produced",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="07_disadvantages_and_storage_costs_of_batch_production",
        title="Disadvantages and Storage Costs of Batch Production",
        question_text=(
            f"Refer to the production systems comparative matrix. Which operational bottleneck and financial disadvantage is "
            f"most commonly experienced by {scenario['name']} when utilizing batch production?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Batch production inevitably incurs idle downtime while machines are cleaned and recalibrated for new batches. "
            "Furthermore, holding partially completed batches (work-in-progress) and finished stock increases warehouse storage costs."
        ),
        hints=[
            "Consider setup changeover time and inventory holding costs.",
            "Workers and machines often wait while the previous batch finishes or cools.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify machine setup downtime between batches", "marks": 2},
            {"step": "Explain warehouse and inventory carrying cost burden", "marks": 2},
        ],
        misconception_tags=["overlooking_machine_retooling_delays", "assuming_batch_has_zero_inventory"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_08_characteristics_of_job_custom_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "job"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="job")

    correct = "Manufacturing a single, unique, custom product built specifically to an individual customer's exact specifications"
    distractors = [
        "Producing identical standardized consumer commodities along an automated continuous flow line",
        "Baking hundreds of identical loaves of bread in repeating automated oven rotations",
        "Outsourcing all production overseas while the local enterprise only prints barcode labels",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="08_characteristics_of_job_custom_production",
        title="Characteristics of Job / Custom Production",
        question_text=(
            f"Refer to the production systems matrix. At {scenario['name']}, {scenario['leader']} oversees the manufacture of {scenario['product']}. "
            f"Which characteristic distinguishes this operation as a classic job production system?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Job production (jobbing) involves creating custom, one-off, unique items where each order is tailored to the exact "
            "requirements, dimensions, and specifications provided by the client, requiring skilled labor and general-purpose tools."
        ),
        hints=[
            "Keywords: unique, bespoke, custom, individual client specifications.",
            "Work begins only after specific customer instructions are agreed upon.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify bespoke, one-off nature of job production", "marks": 2},
            {"step": "Recognize customer-driven unique specifications", "marks": 2},
        ],
        misconception_tags=["confusing_job_with_batch", "assuming_job_production_is_automated"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_09_advantages_and_craftsmanship_of_job_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "job"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="job")

    correct = "High customer satisfaction and premium pricing power derived from superior craftsmanship, personalization, and high worker engagement"
    distractors = [
        "The lowest cost per unit in the manufacturing industry due to rapid mass automation",
        "The ability to produce tens of thousands of duplicate units within a 24-hour cycle",
        "Complete elimination of skilled manual craftsmanship in favor of autonomous robots",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="09_advantages_and_craftsmanship_of_job_production",
        title="Advantages and Craftsmanship of Job Production",
        question_text=(
            f"Refer to the production systems matrix. What is the primary competitive advantage that enables {scenario['name']} "
            f"to charge premium rates for its {scenario['product']} under a job production system?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Job production allows the business to deliver tailored, premium-quality products that meet exact client desires. "
            "Because each piece is custom-made by skilled artisans, the business can command premium prices and employees experience high job satisfaction."
        ),
        hints=[
            "Clients pay premium prices for unique, high-craftsmanship goods.",
            "Artisans stay motivated because every project presents unique creative challenges.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Explain premium pricing power and customization value", "marks": 2},
            {"step": "Link craftsmanship to high worker motivation and customer loyalty", "marks": 2},
        ],
        misconception_tags=["assuming_job_production_cannot_be_profitable", "confusing_craft_quality_with_mass_standardization"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_10_disadvantages_and_high_unit_costs_of_job_production(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice([s for s in MANUFACTURING_SCENARIOS if s["system"] == "job"])
    svg = build_production_systems_matrix_svg(seed, highlight_system="job")

    correct = "Significantly higher unit costs due to expensive skilled labor, slower completion times, and inability to buy materials in bulk"
    distractors = [
        "Inability to alter product designs once customer consultation has commenced",
        "Severe worker boredom resulting from repetitive, robotic assembly line movements",
        "High danger of producing tens of thousands of surplus unsold goods for warehouse storage",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="10_disadvantages_and_high_unit_costs_of_job_production",
        title="Disadvantages and High Unit Costs of Job Production",
        question_text=(
            f"Refer to the production systems comparative matrix. Which major cost and operational limitation must {scenario['name']} "
            f"manage when crafting custom {scenario['product']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Job production suffers from high unit costs: highly skilled artisans demand premium wages, production is slow and labor-intensive, "
            "and materials cannot be procured in massive bulk discounts because each job requires different inputs."
        ),
        hints=[
            "Think about raw material procurement without bulk discounts and skilled artisan wages.",
            "Each custom item takes considerable time to fabricate.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify lack of bulk purchasing discounts in jobbing", "marks": 2},
            {"step": "Explain high artisan labor cost and slow turnaround time", "marks": 2},
        ],
        misconception_tags=["assuming_jobbing_has_high_unsold_inventory", "ignoring_artisan_wage_premiums"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_11_scenario_identification_of_production_systems(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_systems_matrix_svg(seed, highlight_system=scenario["system"])

    system_display = {
        "mass": "Mass / Continuous flow production",
        "batch": "Batch production",
        "job": "Job / Custom production",
    }[scenario["system"]]

    correct = system_display
    all_systems = ["Mass / Continuous flow production", "Batch production", "Job / Custom production", "Lean artisan outsourcing"]
    options = [s for s in all_systems if s != correct][:3] + [correct]
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="11_scenario_identification_of_production_systems",
        title="Scenario Identification of Production Systems",
        question_text=(
            f"Refer to the production systems matrix. Consider the following enterprise:\n"
            f"'{scenario['name']} located in {scenario['location']} produces {scenario['product']}. "
            f"Operations are overseen by {scenario['leader']}.'\n"
            f"Based on the nature of this product and operational model, which production system is primarily utilized?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            f"Based on the operational characteristics of {scenario['name']}, the business utilizes {correct}. "
            "Matching product variety, volume, and machinery type to the CAPS classification establishes the correct system."
        ),
        hints=[
            f"Consider whether {scenario['product']} is made as a unique one-off, in groups, or on a continuous line.",
            "Check volume and degree of standardization.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Analyze enterprise scenario cues (volume, variety, machinery)", "marks": 2},
            {"step": "Correctly classify into Job, Batch, or Mass system", "marks": 2},
        ],
        misconception_tags=["misidentifying_manufacturing_system_from_scenario", "confusing_batch_runs_with_jobbing"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Applying",
    )


def build_12_comparative_evaluation_of_three_production_systems(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_production_systems_matrix_svg(seed, highlight_system="batch")

    correct = "Job has highest variety and highest unit cost; Mass has lowest variety and lowest unit cost; Batch offers intermediate balance"
    distractors = [
        "Mass has highest variety and highest unit cost; Job has lowest unit cost and automated robotics; Batch produces only luxury goods",
        "Batch has lowest flexibility; Job has highest speed and turnaround; Mass produces one-off items exclusively to order",
        "All three production systems incur identical unit costs and require identical specialized conveyor equipment",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="12_comparative_evaluation_of_three_production_systems",
        title="Comparative Evaluation of Three Production Systems",
        question_text=(
            "Refer to the production systems comparative matrix. Which statement accurately compares Job, Batch, and Mass production "
            "across the dimensions of product variety, operational flexibility, and unit production cost?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Along the production spectrum: Job production features extreme variety, maximum flexibility, and the highest unit cost. "
            "Mass production features virtually zero variety, minimal flexibility, and the lowest unit cost. Batch sits in the middle."
        ),
        hints=[
            "Compare the trade-off between volume and variety.",
            "High variety means high unit cost; high volume means low unit cost.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Evaluate trade-off between volume and variety across systems", "marks": 2},
            {"step": "Contrast unit cost implications of economies of scale", "marks": 2},
        ],
        misconception_tags=["inverted_volume_variety_relationship", "confusing_batch_spectrum_position"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Evaluating",
    )


def build_13_meaning_and_strategic_objectives_of_production_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="planning")

    correct = "Formulating operational policies, layouts, and resource schedules in advance to minimize cost and time while maximizing output"
    distractors = [
        "Auditing tax compliance records after year-end financial accounts have been published",
        "Inspecting only rejected units discarded by quality control officers at factory exits",
        "Terminating underperforming machine operators without conducting formal disciplinary hearings",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="13_meaning_and_strategic_objectives_of_production_planning",
        title="Meaning and Strategic Objectives of Production Planning",
        question_text=(
            f"Refer to the production architecture diagram. Before {scenario['name']} launches a new manufacturing cycle, "
            f"{scenario['leader']} coordinates production planning. What is the fundamental purpose of production planning?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Production planning is the proactive process of organizing resources (materials, labor, machinery, and plant layout) "
            "and designing operational workflows to reduce wasted time and expenditure, ensuring efficient capacity utilization."
        ),
        hints=[
            "Planning happens *before* physical manufacturing starts.",
            "Its goal is to optimize time, lower costs, and maximize finished output.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define production planning as proactive resource organization", "marks": 2},
            {"step": "Explain objectives of reducing costs, time, and maximizing output", "marks": 2},
        ],
        misconception_tags=["confusing_planning_with_reactive_control", "narrowing_planning_to_purchasing_only"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_14_factory_layout_and_material_flow_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="planning")

    correct = "Designing the physical placement of machines and workstations to ensure logical, unobstructed flow of materials and minimize handling delays"
    distractors = [
        "Painting factory walls in decorative corporate brand colors to impress overseas investors",
        "Arranging executive administrative offices directly inside high-noise heavy forging bays",
        "Stacking inflammable chemicals next to emergency fire exits to save warehouse walking time",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="14_factory_layout_and_material_flow_planning",
        title="Factory Layout and Material Flow Planning",
        question_text=(
            f"Refer to the production architecture diagram. During the factory planning stage at {scenario['name']}, "
            f"engineers analyze factory layout. Why is an optimal factory layout critical to production efficiency?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Factory layout planning determines the physical arrangement of equipment, storage areas, and workstations. "
            "A well-designed layout ensures a smooth, unidirectional flow of materials, reducing transit distance, bottlenecks, and handling damage."
        ),
        hints=[
            "Think about how materials move from receiving through assembly to dispatch.",
            "Minimize unnecessary movement, backtracking, and handling delays.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Explain rationale of factory layout and workstation positioning", "marks": 2},
            {"step": "Link smooth material flow to reduction of transit delays and costs", "marks": 2},
        ],
        misconception_tags=["treating_layout_as_purely_decorative", "ignoring_material_handling_bottlenecks"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_15_routing_determination_of_operation_sequence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="routing")

    correct = "Routing determines the best, cheapest, and most logical sequence of manufacturing operations from raw input to finished good"
    distractors = [
        "Routing sets the annual base salaries and pension contributions for administrative personnel",
        "Routing delivers finished goods via refrigerated logistics trucks to retail hypermarkets",
        "Routing measures the financial return on equity for external venture capital partners",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="15_routing_determination_of_operation_sequence",
        title="Routing: Determination of Operation Sequence",
        question_text=(
            f"Refer to the production architecture diagram. As part of production planning at {scenario['name']}, "
            f"the operations team performs 'routing'. What does routing determine in the manufacturing process?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Routing is the element of production planning that establishes the precise sequence of operations through which "
            "raw materials must pass. It identifies the most economical path, required tools, and technical specifications at each machine station."
        ),
        hints=[
            "Routing answers: What path or sequence must materials follow?",
            "It establishes the cheapest and most effective operational sequence.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define routing as establishing the operational sequence", "marks": 2},
            {"step": "Explain how routing identifies the cheapest and best path", "marks": 2},
        ],
        misconception_tags=["confusing_routing_with_external_transport", "confusing_routing_with_scheduling"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_16_scheduling_timing_and_prioritisation_of_tasks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="scheduling")

    correct = "Calculating operational durations, establishing start and completion dates for each job, and prioritizing tasks to meet delivery deadlines"
    distractors = [
        "Deciding which legal form of business ownership should be registered at the CIPC",
        "Negotiating long-term overdraft interest rates with commercial retail banking managers",
        "Drafting promotional brochures and running billboard campaigns in major metropolitan cities",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="16_scheduling_timing_and_prioritisation_of_tasks",
        title="Scheduling: Timing and Prioritisation of Tasks",
        question_text=(
            f"Refer to the production architecture diagram. During the planning phase at {scenario['name']}, "
            f"the production manager develops the production schedule. What is the core focus of scheduling?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Scheduling governs time in production. It calculates the time required for each task, determines exact start and finish "
            "dates, prioritizes urgent jobs, and synchronizes raw material arrivals with machine availability to meet customer deadlines."
        ),
        hints=[
            "Scheduling is all about time, timetables, and start/finish dates.",
            "It prevents idle waiting and synchronizes sequential operations.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define scheduling as operational time calculation and timetable setting", "marks": 2},
            {"step": "Explain prioritization and alignment with delivery deadlines", "marks": 2},
        ],
        misconception_tags=["confusing_scheduling_with_loading", "confusing_scheduling_with_routing"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_17_loading_allocation_of_workers_and_machinery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="loading")

    correct = "Allocating specific tasks and workloads to individual workers and machines to prevent overloading and eliminate idle capacity"
    distractors = [
        "Physically lifting pallets onto cargo vessels at Durban harbour using heavy dock cranes",
        "Depositing daily cash receipts into commercial banking automated teller machines",
        "Writing formal performance reprimands into employee permanent personnel files",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="17_loading_allocation_of_workers_and_machinery",
        title="Loading: Allocation of Workers and Machinery",
        question_text=(
            f"Refer to the production architecture diagram. In the production planning sequence at {scenario['name']}, "
            f"planners execute 'loading'. What does the loading process entail?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Loading is the allocation of work to specific machines and personnel based on operational capacity. "
            "It calculates machine operating hours to ensure that no machine or operator is overloaded while avoiding underutilization."
        ),
        hints=[
            "Loading links routing sequence to specific machines and operators.",
            "It balances workload capacity to prevent bottlenecks or idle machinery.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define loading as allocation of work to specific machines/workers", "marks": 2},
            {"step": "Explain capacity balancing and prevention of overloading", "marks": 2},
        ],
        misconception_tags=["confusing_factory_loading_with_freight_loading", "confusing_loading_with_scheduling"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_18_advantages_of_effective_production_planning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="planning")

    correct = "Prevents operational bottlenecks, ensures optimum utilization of machines and staff, minimizes wastage, and guarantees on-time deliveries"
    distractors = [
        "Guarantees that consumer prices can be doubled without causing any loss in customer demand",
        "Exempts the manufacturing enterprise from paying company income tax or municipal utility tariffs",
        "Eliminates the legal obligation to comply with the Occupational Health and Safety Act",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="18_advantages_of_effective_production_planning",
        title="Advantages of Effective Production Planning",
        question_text=(
            f"Refer to the production architecture diagram. How does rigorous production planning directly benefit "
            f"an industrial enterprise such as {scenario['name']}?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Effective production planning ensures that machines, staff, and materials are coordinated harmoniously. "
            "This eliminates costly idle time, minimizes material wastage, prevents factory bottlenecks, and ensures reliable customer delivery."
        ),
        hints=[
            "Look for operational efficiency: less waste, no bottlenecks, full capacity utilization.",
            "Planning links resource management to customer delivery reliability.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify operational efficiencies (reduced wastage, bottleneck prevention)", "marks": 2},
            {"step": "Explain strategic advantages of capacity utilization and timely delivery", "marks": 2},
        ],
        misconception_tags=["overestimating_tax_or_price_impact", "ignoring_operational_flow_benefits"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_19_meaning_and_purpose_of_production_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="dispatching")

    correct = "Monitoring, supervising, and regulating every operational task in real time to ensure actual execution matches the planned schedule and standards"
    distractors = [
        "Auditing employee medical aid claims submitted to third-party insurance administrators",
        "Designing television commercials for marketing campaigns across provincial broadcasters",
        "Setting corporate dividend payout ratios during annual general meetings of shareholders",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="19_meaning_and_purpose_of_production_control",
        title="Meaning and Purpose of Production Control",
        question_text=(
            f"Refer to the production architecture diagram. Once production planning is complete at {scenario['name']}, "
            f"management shifts focus to 'production control'. What is the purpose of production control?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Production control involves actively supervising each step of the manufacturing process as work occurs. "
            "It checks that work begins on time, follows the routing, meets quality standards, and triggers corrective action if deviations occur."
        ),
        hints=[
            "Control is active supervision during execution.",
            "It compares actual performance against the planned schedule.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define production control as real-time operational regulation", "marks": 2},
            {"step": "Explain alignment of actual execution against planned benchmarks", "marks": 2},
        ],
        misconception_tags=["confusing_planning_with_control", "viewing_control_as_solely_punitive"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_20_dispatching_converting_plans_into_operational_action(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="dispatching")

    correct = "Issuing production job orders, blueprints, tooling, and raw materials to machine stations to formally convert plans into physical action"
    distractors = [
        "Sending marketing newsletters via email to prospective retail buyers in regional shopping centers",
        "Delivering finished goods to customer homes using outsourced courier delivery services",
        "Calculating monthly payroll deductions and submitting Unemployment Insurance Fund (UIF) returns",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="20_dispatching_converting_plans_into_operational_action",
        title="Dispatching: Converting Plans into Operational Action",
        question_text=(
            f"Refer to the production control cycle. In the production control phase at {scenario['name']}, "
            f"the workshop supervisor initiates 'dispatching'. What does dispatching achieve in the factory?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Dispatching is the bridge between planning and physical production. It involves releasing official job orders, "
            "authorizing the movement of materials from storage to workstations, and issuing drawings, tools, and route sheets to operators."
        ),
        hints=[
            "Dispatching converts plans into action on the factory floor.",
            "It issues orders, drawings, materials, and instructions to workers.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define dispatching as operational order release", "marks": 2},
            {"step": "Explain conversion of planning into physical factory execution", "marks": 2},
        ],
        misconception_tags=["confusing_internal_factory_dispatch_with_external_shipping", "confusing_dispatch_with_planning"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_21_following_up_monitoring_bottlenecks_and_timelines(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="following_up")

    correct = "Tracking work progress against the master schedule, identifying operational bottlenecks or delays, and taking steps to restore flow"
    distractors = [
        "Calling job applicants who attended preliminary interviews to notify them of hiring decisions",
        "Monitoring consumer feedback comments posted on external social media advertising pages",
        "Renewing municipal trading licenses and property leasing contracts with municipal councils",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="21_following_up_monitoring_bottlenecks_and_timelines",
        title="Following-Up / Expediting: Monitoring Bottlenecks and Timelines",
        question_text=(
            f"Refer to the production control diagram. During manufacturing operations at {scenario['name']}, "
            f"supervisors perform 'following-up' (expediting). What is the primary role of following-up?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Following-up (or expediting) involves actively monitoring work-in-progress across machine stations. "
            "It checks whether jobs are progressing according to schedule, detects unexpected delays, material shortages, or machine bottlenecks, and facilitates adjustments."
        ),
        hints=[
            "Following-up monitors progress against timetables.",
            "Its goal is to identify bottlenecks early before deadlines are missed.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define following-up as progress tracking against schedule", "marks": 2},
            {"step": "Explain detection of bottlenecks and restoration of operational flow", "marks": 2},
        ],
        misconception_tags=["confusing_production_expediting_with_customer_service_follow_up", "neglecting_bottleneck_detection"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Analyzing",
    )


def build_22_inspection_quality_checks_and_sampling_methods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="inspection")

    correct = "Examining raw materials, work-in-progress, and finished goods against technical standards using visual checks, measurements, or random sampling"
    distractors = [
        "Verifying whether factory workers have submitted receipts for monthly travel expense reimbursements",
        "Inspecting the personal bank statements of trade union shop stewards before salary bargaining",
        "Evaluating customer credit scores before approving hire purchase installment agreements",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="22_inspection_quality_checks_and_sampling_methods",
        title="Inspection: Quality Checks and Sampling Methods",
        question_text=(
            f"Refer to the production control cycle. In the control process at {scenario['name']}, "
            f"inspectors examine units of {scenario['product']}. What does production inspection specifically involve?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Inspection involves checking raw inputs, semi-finished goods, and completed items against predetermined technical standards "
            "and legal requirements. Methods include 100% inspection, visual checks, and statistical random sampling."
        ),
        hints=[
            "Inspection evaluates physical quality against specifications.",
            "It occurs at multiple stages: raw inputs, during assembly, and final product.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define inspection across raw, WIP, and finished goods stages", "marks": 2},
            {"step": "Identify inspection methods (sampling, visual, measurement testing)", "marks": 2},
        ],
        misconception_tags=["limiting_inspection_strictly_to_finished_goods", "confusing_inspection_with_dispatching"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Understanding",
    )


def build_23_corrective_action_machine_servicing_and_reallocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)
    svg = build_production_planning_and_control_cycle_svg(seed, highlight_stage="corrective_action")

    correct = "Intervening to rectify deviations by repairing machines, retraining workers, rerouting jobs, or reallocating workloads to restore production standards"
    distractors = [
        "Immediately issuing public press releases apologizing for quarterly drop in corporate share prices",
        "Liquidating factory assets and declaring bankruptcy whenever an operational defect is discovered",
        "Increasing product retail prices to compensate for internal manufacturing waste and defect rates",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="23_corrective_action_machine_servicing_and_reallocation",
        title="Corrective Action: Machine Servicing and Reallocation",
        question_text=(
            f"Refer to the production control cycle. When inspections at {scenario['name']} identify defective units or machine slowdowns, "
            f"{scenario['leader']} implements 'corrective action'. What does corrective action entail?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Corrective action is the active intervention taken when actual performance deviates from the production plan. "
            "It includes repairing or servicing faulty machines, retraining operators, rerouting materials around bottlenecks, or adjusting schedules."
        ),
        hints=[
            "Corrective action fixes problems identified during follow-up and inspection.",
            "Examples: servicing machines, retraining staff, adjusting loading/routing.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Define corrective action as remedial intervention", "marks": 2},
            {"step": "Identify concrete remedies (servicing machinery, retraining, rescheduling)", "marks": 2},
        ],
        misconception_tags=["treating_corrective_action_as_purely_punitive", "confusing_corrective_action_with_financial_audits"],
        diagram_spec={"kind": "inline_svg", "svg": svg},
        blooms_taxonomy="Applying",
    )


def build_24_reasons_for_workplace_safety_legal_moral_financial(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Legal compliance with legislation (OHSA), moral responsibility to protect human lives, and financial prevention of lawsuits, fines, and downtime"
    distractors = [
        "Solely to qualify for municipal property tax rebates and free commercial advertising spots",
        "Exclusively to prevent trade union organizers from ever entering factory premises during working hours",
        "Purely to create decorative safety posters that improve the aesthetic appeal of the reception lobby",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="24_reasons_for_workplace_safety_legal_moral_financial",
        title="Reasons for Workplace Safety: Legal, Moral, and Financial",
        question_text=(
            f"At {scenario['name']} in {scenario['location']}, workers operate heavy machinery with risks including {scenario['hazard']}. "
            f"Why must management rigorously enforce workplace safety across legal, moral, and financial dimensions?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Workplace safety management rests on three pillars: Legal (abiding by the OHSA No. 85 of 1993 and avoiding prosecution), "
            "Moral (ethical duty of care to ensure workers return home uninjured), and Financial (avoiding costly compensation claims, downtime, fines, and reputational damage)."
        ),
        hints=[
            "Three pillars of safety: Legal, Moral, Financial.",
            "Think about avoiding fines/lawsuits, protecting human life, and preventing lost production time.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify legal obligations under OHSA", "marks": 1},
            {"step": "Explain moral duty of care for worker health and safety", "marks": 1},
            {"step": "Detail financial risks of accidents (lawsuits, lost hours, fines)", "marks": 2},
        ],
        misconception_tags=["viewing_safety_as_optional_overhead", "neglecting_moral_or_financial_dimensions"],
        diagram_spec=None,
        blooms_taxonomy="Analyzing",
    )


def build_25_requirements_for_a_safe_factory_environment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenario = rng.choice(MANUFACTURING_SCENARIOS)

    correct = "Prominently displayed safety policy and warning signs, fully stocked first-aid kits with trained first-aiders, and elimination of hazardous conditions"
    distractors = [
        "Unrestricted access for all employees to operate complex high-voltage machinery without protective gear",
        "Locking all fire escape routes during shifts to prevent factory workers from taking unauthorized smoke breaks",
        "Replacing certified machine safety guards with lightweight cardboard covers to save operating capital",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return make_6pillar_question(
        subskill_id="25_requirements_for_a_safe_factory_environment",
        title="Requirements for a Safe Factory Environment",
        question_text=(
            f"To satisfy statutory health and safety standards at {scenario['name']}, "
            f"what key physical and procedural requirements must be present on the factory floor?"
        ),
        options=options,
        correct_idx=options.index(correct),
        explanation=(
            "Statutory requirements for a safe factory environment include: a written safety policy endorsed by executive leadership, "
            "visible safety and hazard signage, stocked first-aid boxes with at least one certified first-aider on site, clear emergency exits, and safe working conditions."
        ),
        hints=[
            "Think about signage, first-aid accessibility, trained personnel, and physical hazard controls.",
            "Exits must remain clear, and warning signs must be visible.",
            "Distinguish production systems (mass, batch, jobbing), quality control vs assurance, and safety regulations to rule out distractors.",
        ],
        marking_schema=[
            {"step": "Identify visible hazard signage and safety policy display", "marks": 2},
            {"step": "Explain first-aid equipment and trained on-site responder requirements", "marks": 2},
        ],
        misconception_tags=["assuming_first_aid_is_voluntary", "neglecting_signage_and_physical_standards"],
        diagram_spec=None,
        blooms_taxonomy="Understanding",
    )


# ---------------------------------------------------------------------------
# Registry Map for 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_and_role_of_production_function": build_01_meaning_and_role_of_production_function,
    "02_characteristics_of_mass_flow_production": build_02_characteristics_of_mass_flow_production,
    "03_advantages_of_mass_continuous_production": build_03_advantages_of_mass_continuous_production,
    "04_disadvantages_and_inflexibility_of_mass_production": build_04_disadvantages_and_inflexibility_of_mass_production,
    "05_characteristics_of_batch_production_systems": build_05_characteristics_of_batch_production_systems,
    "06_advantages_and_flexibility_of_batch_production": build_06_advantages_and_flexibility_of_batch_production,
    "07_disadvantages_and_storage_costs_of_batch_production": build_07_disadvantages_and_storage_costs_of_batch_production,
    "08_characteristics_of_job_custom_production": build_08_characteristics_of_job_custom_production,
    "09_advantages_and_craftsmanship_of_job_production": build_09_advantages_and_craftsmanship_of_job_production,
    "10_disadvantages_and_high_unit_costs_of_job_production": build_10_disadvantages_and_high_unit_costs_of_job_production,
    "11_scenario_identification_of_production_systems": build_11_scenario_identification_of_production_systems,
    "12_comparative_evaluation_of_three_production_systems": build_12_comparative_evaluation_of_three_production_systems,
    "13_meaning_and_strategic_objectives_of_production_planning": build_13_meaning_and_strategic_objectives_of_production_planning,
    "14_factory_layout_and_material_flow_planning": build_14_factory_layout_and_material_flow_planning,
    "15_routing_determination_of_operation_sequence": build_15_routing_determination_of_operation_sequence,
    "16_scheduling_timing_and_prioritisation_of_tasks": build_16_scheduling_timing_and_prioritisation_of_tasks,
    "17_loading_allocation_of_workers_and_machinery": build_17_loading_allocation_of_workers_and_machinery,
    "18_advantages_of_effective_production_planning": build_18_advantages_of_effective_production_planning,
    "19_meaning_and_purpose_of_production_control": build_19_meaning_and_purpose_of_production_control,
    "20_dispatching_converting_plans_into_operational_action": build_20_dispatching_converting_plans_into_operational_action,
    "21_following_up_monitoring_bottlenecks_and_timelines": build_21_following_up_monitoring_bottlenecks_and_timelines,
    "22_inspection_quality_checks_and_sampling_methods": build_22_inspection_quality_checks_and_sampling_methods,
    "23_corrective_action_machine_servicing_and_reallocation": build_23_corrective_action_machine_servicing_and_reallocation,
    "24_reasons_for_workplace_safety_legal_moral_financial": build_24_reasons_for_workplace_safety_legal_moral_financial,
    "25_requirements_for_a_safe_factory_environment": build_25_requirements_for_a_safe_factory_environment,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())
