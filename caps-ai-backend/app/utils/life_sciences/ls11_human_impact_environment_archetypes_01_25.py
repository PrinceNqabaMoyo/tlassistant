"""Grade 11 Life Sciences: Human Impact on the Environment - Subskills 01 to 25.

Grounding:
- Atmosphere and climate change (greenhouse effect, global warming, ocean acidification, ozone depletion)
- Water availability (scarcity in SA, dams, wetlands, alien trees, conservation)
- Water quality (eutrophication, acid mine drainage, thermal pollution, miniSASS, purification)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls11_human_impact_environment_common import (
    build_co2_temperature_trend_graph_svg,
    build_eutrophication_cascade_svg,
    build_greenhouse_radiation_balance_svg,
    build_minisass_macroinvertebrate_svg,
    build_ozone_depletion_mechanism_svg,
)


def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_greenhouse_effect_radiation_balance: Distinguish solar shortwave from terrestrial infrared re-radiation."""
    rng = random.Random(seed)
    svg = build_greenhouse_radiation_balance_svg(seed)
    solar_val = 340 + (seed % 9)
    trapped_pct = 75 + (seed % 10)
    
    return {
        "subskill_id": "01_greenhouse_effect_radiation_balance",
        "title": "Earth Radiation Balance and Greenhouse Mechanism",
        "question_text": (
            f"The planetary energy budget indicates an incoming solar irradiance of {solar_val} W/m² arriving as shortwave radiation, "
            f"while {trapped_pct}% of the outgoing longwave infrared radiation is absorbed and re-radiated by atmospheric greenhouse gases. "
            "Explain the difference between incoming solar radiation and outgoing terrestrial radiation in terms of wavelength, "
            "and identify the primary reason why greenhouse gases trap heat."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "solar_flux": solar_val,
            "trapped_pct": trapped_pct,
            "labels": ["Solar Radiation", "Infrared Heat", "Greenhouse Gas Layer", "Earth Surface"]
        },
        "marking_schema": [
            {"points": 1, "description": "Incoming solar energy arrives primarily as shortwave radiation (visible and UV light)."},
            {"points": 1, "description": "Earth's surface absorbs shortwave energy, heats up, and re-emits energy as longwave infrared (heat) radiation."},
            {"points": 1, "description": "Greenhouse gases absorb longwave infrared wavelengths and re-radiate thermal energy back toward Earth's surface instead of allowing it to escape directly into space."}
        ],
        "hints": [
            {"tier": 1, "text": "Recall the difference in wavelength between solar radiation and the heat radiating off Earth's warm ground."},
            {"tier": 2, "text": "Solar radiation is shortwave; terrestrial re-radiation is longwave infrared radiation."},
            {"tier": 3, "text": "State that the Sun emits shortwave light, Earth emits longwave infrared, and greenhouse gas molecules absorb and re-emit longwave infrared back downward."}
        ],
        "correct_answer": (
            "Incoming solar radiation consists of shortwave radiation (visible/UV), which readily penetrates the atmosphere. "
            "The warmed Earth re-emits energy as longwave infrared radiation. Greenhouse gases (CO₂, CH₄, N₂O) absorb longwave infrared "
            "and re-radiate heat back toward the surface, maintaining global temperatures."
        )
    }


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_greenhouse_gas_sources_eskom: Anthropogenic greenhouse gas emissions from coal power and agriculture in SA."""
    rng = random.Random(seed)
    coal_pct = 80 + (seed % 6)
    cattle_ch4 = 90 + (seed % 15)
    
    return {
        "subskill_id": "02_greenhouse_gas_sources_eskom",
        "title": "Anthropogenic Greenhouse Gas Sources in South Africa",
        "question_text": (
            f"South Africa generates approximately {coal_pct}% of its national electricity through coal-fired power stations, "
            f"while commercial livestock farming produces an estimated {cattle_ch4} million kilograms of methane annually via enteric fermentation. "
            "Identify the two principal greenhouse gases produced by these respective activities, and explain the chemical or biological process "
            "responsible for the generation of each gas."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_greenhouse_radiation_balance_svg(seed),
            "seed": seed,
            "coal_pct": coal_pct,
            "cattle_ch4": cattle_ch4,
            "labels": ["Coal Combustion", "CO₂", "Methane", "Enteric Fermentation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Coal-fired power stations emit carbon dioxide (CO₂) through the combustion of fossil fuels (carbon reacting with oxygen)."},
            {"points": 1, "description": "Ruminant livestock generate methane (CH₄) through anaerobic enteric fermentation by methanogenic microbes in their digestive tracts."},
            {"points": 1, "description": "Methane has a significantly higher global warming potential (GWP ~28-36× higher than CO₂) over a 100-year timeframe."}
        ],
        "hints": [
            {"tier": 1, "text": "Think about what burning carbon-rich fossil fuels produces versus the digestive gas released by cows."},
            {"tier": 2, "text": "Coal combustion releases carbon dioxide (CO₂); ruminant digestion releases methane (CH₄)."},
            {"tier": 3, "text": "State CO₂ from fossil fuel combustion and CH₄ from anaerobic enteric fermentation in ruminants."}
        ],
        "correct_answer": (
            "Coal combustion emits carbon dioxide (CO₂) when carbon in coal reacts with oxygen during combustion. "
            "Livestock emit methane (CH₄) through enteric fermentation, where anaerobic microbes in the rumen ferment fibrous cellulose."
        )
    }


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_global_warming_temperature_trends: Interpreting historical CO2 vs temperature anomaly correlation curves."""
    rng = random.Random(seed)
    svg = build_co2_temperature_trend_graph_svg(seed)
    co2_val = 418 + (seed % 5)
    temp_val = 1.15 + ((seed % 8) * 0.02)
    
    return {
        "subskill_id": "03_global_warming_temperature_trends",
        "title": "Historical Atmospheric CO₂ and Global Temperature Anomaly",
        "question_text": (
            f"Historical records show atmospheric CO₂ has accelerated from pre-industrial levels of ~280 ppm to {co2_val} ppm today, "
            f"accompanied by a global mean surface temperature anomaly of +{temp_val:.2f}°C. "
            "Describe the mathematical relationship shown between atmospheric CO₂ and mean surface temperature, and state the scientific term "
            "for the accelerated heating resulting from this anthropogenic greenhouse gas accumulation."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "co2_val": co2_val,
            "temp_val": temp_val,
            "labels": ["CO₂ (ppm)", "Temp Anomaly (°C)", "Correlation Curve"]
        },
        "marking_schema": [
            {"points": 1, "description": "Identifies a direct positive correlation / proportional relationship between rising CO₂ and rising temperature."},
            {"points": 1, "description": "Identifies the phenomenon as the enhanced greenhouse effect / anthropogenic global warming."},
            {"points": 1, "description": "Explains that higher CO₂ concentrations trap greater amounts of outgoing infrared radiation."}
        ],
        "hints": [
            {"tier": 1, "text": "Observe whether the two plotted curves move in the same direction over time."},
            {"tier": 2, "text": "Both curves ascend together, demonstrating a direct positive correlation."},
            {"tier": 3, "text": "State that there is a strong positive correlation, and the phenomenon is the enhanced greenhouse effect (global warming)."}
        ],
        "correct_answer": (
            "There is a direct positive correlation: as atmospheric CO₂ concentration increases, global mean surface temperature rises proportionally. "
            "This phenomenon is termed the enhanced greenhouse effect (or anthropogenic global warming)."
        )
    }


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_carbon_footprint_calculation: Quantitative calculation of personal/household CO2 emissions and reduction strategies."""
    rng = random.Random(seed)
    kwh_used = 450 + (seed % 10) * 20
    petrol_litres = 60 + (seed % 8) * 5
    co2_per_kwh = 0.95
    co2_per_litre = 2.30
    total_co2 = round((kwh_used * co2_per_kwh) + (petrol_litres * co2_per_litre), 1)

    return {
        "subskill_id": "04_carbon_footprint_calculation",
        "title": "Carbon Footprint Assessment and Mitigation",
        "question_text": (
            f"A South African household consumes {kwh_used} kWh of coal-generated electricity (emitting 0.95 kg CO₂/kWh) "
            f"and uses {petrol_litres} litres of petrol for transport (emitting 2.30 kg CO₂/litre) in a single month. "
            "Calculate their total monthly carbon footprint in kg CO₂, and recommend two practical measures to reduce this footprint."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_co2_temperature_trend_graph_svg(seed),
            "seed": seed,
            "kwh_used": kwh_used,
            "petrol_litres": petrol_litres,
            "total_co2": total_co2,
            "labels": ["Electricity CO₂", "Transport CO₂", "Carbon Footprint"]
        },
        "marking_schema": [
            {"points": 1, "description": f"Calculates electricity emission: {kwh_used} × 0.95 = {kwh_used * 0.95:.1f} kg CO₂."},
            {"points": 1, "description": f"Calculates petrol emission: {petrol_litres} × 2.30 = {petrol_litres * 2.30:.1f} kg CO₂ and sums to {total_co2} kg CO₂."},
            {"points": 1, "description": "Suggests two viable mitigation strategies (e.g. installing solar PV panels/solar geysers, using public transit/carpooling, LED lighting)."}
        ],
        "hints": [
            {"tier": 1, "text": "Multiply each consumption quantity by its respective emission factor, then sum the two products."},
            {"tier": 2, "text": f"Electricity = {kwh_used * 0.95:.1f} kg; Petrol = {petrol_litres * 2.30:.1f} kg."},
            {"tier": 3, "text": f"Total = {total_co2} kg CO₂. Measures include solar geyser installation and carpooling or switching to public transit."}
        ],
        "correct_answer": (
            f"Electricity emissions = {kwh_used} × 0.95 = {kwh_used * 0.95:.1f} kg CO₂. "
            f"Transport emissions = {petrol_litres} × 2.30 = {petrol_litres * 2.30:.1f} kg CO₂. "
            f"Total monthly carbon footprint = {total_co2} kg CO₂. "
            "Reduction measures: Install a solar water geyser / rooftop solar PV, and use carpooling or public transport."
        )
    }


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_deforestation_impacts: Ecological consequences of deforestation on carbon storage, hydrology, and soil."""
    rng = random.Random(seed)
    forest_loss_ha = 12000 + (seed % 15) * 500
    
    return {
        "subskill_id": "05_deforestation_impacts",
        "title": "Ecological Consequences of Deforestation",
        "question_text": (
            f"An indigenous forest area of {forest_loss_ha} hectares is clear-felled for commercial timber and agricultural grazing. "
            "Explain three major ecological consequences of large-scale deforestation, focusing specifically on atmospheric carbon balance, "
            "the hydrological cycle, and soil integrity."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_greenhouse_radiation_balance_svg(seed),
            "seed": seed,
            "forest_loss_ha": forest_loss_ha,
            "labels": ["Carbon Sink Loss", "Transpiration Reduction", "Soil Erosion"]
        },
        "marking_schema": [
            {"points": 1, "description": "Atmospheric impact: Loss of photosynthetic carbon sinks and release of stored carbon upon burning/decomposition, raising atmospheric CO₂."},
            {"points": 1, "description": "Hydrological impact: Reduced foliar transpiration leads to lower atmospheric humidity and diminished regional cloud/rainfall formation."},
            {"points": 1, "description": "Soil impact: Removal of root networks and canopy cover exposes topsoil to severe wind/water erosion and nutrient leaching."}
        ],
        "hints": [
            {"tier": 1, "text": "Consider what trees absorb through photosynthesis and what their roots and leaves do for soil and rainfall."},
            {"tier": 2, "text": "Trees store carbon, transpire water vapor into the air, and anchor soil with root networks."},
            {"tier": 3, "text": "Address loss of carbon sink (higher CO₂), reduced transpiration (drier regional climate), and accelerated topsoil erosion."}
        ],
        "correct_answer": (
            "1. Carbon balance: Destroys vital carbon sinks and releases stored carbon into the atmosphere as CO₂ through decay or burning. "
            "2. Hydrological cycle: Reduces transpiration from leaves, decreasing atmospheric moisture and reducing local cloud formation and rainfall. "
            "3. Soil integrity: Without protective tree canopies and anchoring root systems, topsoil is rapidly eroded by wind and heavy rainfall, leading to nutrient loss and siltation of rivers."
        )
    }


def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_global_warming_consequences: Sea level rise, extreme weather, and biome shifting."""
    rng = random.Random(seed)
    temp_rise = 1.5 + ((seed % 6) * 0.2)
    sea_rise_cm = 45 + (seed % 15)

    return {
        "subskill_id": "06_global_warming_consequences",
        "title": "Consequences of Global Warming on Natural and Human Systems",
        "question_text": (
            f"Climate models project that a global mean surface temperature increase of {temp_rise:.1f}°C will result in an estimated {sea_rise_cm} cm rise "
            "in mean sea levels and increased frequencies of extreme meteorological events. "
            "Explain the two distinct physical mechanisms driving global sea level rise, and describe how shifting climate belts impact South African biomes."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_co2_temperature_trend_graph_svg(seed),
            "seed": seed,
            "temp_rise": temp_rise,
            "sea_rise_cm": sea_rise_cm,
            "labels": ["Thermal Expansion", "Glacial Melt", "Biome Shift", "Sea Level Rise"]
        },
        "marking_schema": [
            {"points": 1, "description": "Thermal expansion: Seawater expands as its temperature increases, increasing the overall ocean volume."},
            {"points": 1, "description": "Glacial melt: Melting of terrestrial ice sheets and mountain glaciers adds new liquid water into the global ocean basin."},
            {"points": 1, "description": "Biome impacts: Desertification expands arid Karoo/Savanna biomes westward while shrinking vulnerable Fynbos and Forest biomes."}
        ],
        "hints": [
            {"tier": 1, "text": "What happens to liquid water when it heats up, and where does melting land-ice go?"},
            {"tier": 2, "text": "The two physical mechanisms are thermal expansion of warming ocean water and melting of land-based glaciers and continental ice sheets."},
            {"tier": 3, "text": "Explain thermal expansion and land-ice melting, and describe the contraction of the Fynbos biome due to increased aridification."}
        ],
        "correct_answer": (
            "Sea level rise is driven by: (1) Thermal expansion of ocean water (water expands in volume as it warms), and (2) Melting of land-based continental ice sheets and mountain glaciers adding volume to oceans. "
            "In South Africa, shifting climate belts cause aridification, expanding desert/Karoo conditions and threatening endemic biomes like the Fynbos and Succulent Karoo with extinction."
        )
    }


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_ocean_acidification: Chemical mechanism of ocean acidification and impacts on calcifying marine organisms."""
    rng = random.Random(seed)
    ph_drop = 0.12 + ((seed % 5) * 0.02)

    return {
        "subskill_id": "07_ocean_acidification",
        "title": "Ocean Acidification Chemistry and Marine Calcification",
        "question_text": (
            f"Over the industrial era, absorption of anthropogenic CO₂ has driven a drop of {ph_drop:.2f} in global ocean surface pH. "
            "Write the sequential chemical equations showing how dissolved carbon dioxide forms carbonic acid and releases hydrogen ions (H⁺), "
            "and explain why this chemical change prevents marine molluscs and corals from constructing calcium carbonate (CaCO₃) shells."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_greenhouse_radiation_balance_svg(seed),
            "seed": seed,
            "ph_drop": ph_drop,
            "labels": ["CO₂ Dissolution", "Carbonic Acid", "H⁺ Release", "CaCO₃ Dissolution"]
        },
        "marking_schema": [
            {"points": 1, "description": "Forms carbonic acid: CO₂ + H₂O ⇌ H₂CO₃."},
            {"points": 1, "description": "Dissociation into hydrogen ions: H₂CO₃ ⇌ H⁺ + HCO₃⁻ (elevating [H⁺] and lowering pH)."},
            {"points": 1, "description": "Excess H⁺ binds with carbonate ions (H⁺ + CO₃²⁻ → HCO₃⁻), depleting free CO₃²⁻ required by corals and molluscs to precipitate calcium carbonate (CaCO₃)."}
        ],
        "hints": [
            {"tier": 1, "text": "Carbon dioxide dissolves in water to form an acid, releasing free hydrogen ions."},
            {"tier": 2, "text": "The released H⁺ ions react with carbonate ions (CO₃²⁻), reducing the carbonate available to bind with calcium (Ca²⁺)."},
            {"tier": 3, "text": "CO₂ + H₂O → H₂CO₃ → H⁺ + HCO₃⁻. Excess H⁺ depletes carbonate ions (CO₃²⁻), preventing organisms from depositing calcium carbonate (CaCO₃) shells."}
        ],
        "correct_answer": (
            "CO₂ + H₂O ⇌ H₂CO₃ (carbonic acid), which dissociates: H₂CO₃ ⇌ H⁺ + HCO₃⁻. "
            "The free H⁺ ions react with available carbonate ions: H⁺ + CO₃²⁻ ⇌ HCO₃⁻ (bicarbonate). "
            "This severely depletes the concentration of carbonate ions (CO₃²⁻) in seawater, making it difficult or impossible for corals, molluscs, and plankton to build and maintain calcium carbonate (CaCO₃) shells and skeletons."
        )
    }


def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_ozone_layer_stratosphere_vs_troposphere: Distinguishing beneficial stratospheric ozone from harmful tropospheric ozone."""
    rng = random.Random(seed)
    altitude_strat = 20 + (seed % 6)

    return {
        "subskill_id": "08_ozone_layer_stratosphere_vs_troposphere",
        "title": "Stratospheric Ozone Shield vs Tropospheric Smog Ozone",
        "question_text": (
            f"Ozone (O₃) occurs naturally in the stratosphere at altitudes between 15 and {altitude_strat} km, but also accumulates at ground level in the troposphere. "
            "Contrast the physiological and ecological effects of stratospheric ozone with those of tropospheric ozone, "
            "and explain why ground-level ozone is classified as a harmful secondary pollutant."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_ozone_depletion_mechanism_svg(seed),
            "seed": seed,
            "altitude_strat": altitude_strat,
            "labels": ["Stratospheric Shield", "Tropospheric Smog", "UV Filtration", "Respiratory Irritant"]
        },
        "marking_schema": [
            {"points": 1, "description": "Stratospheric ozone is beneficial: absorbs 97–99% of harmful solar ultraviolet (UV-B/UV-C) radiation."},
            {"points": 1, "description": "Tropospheric ozone is harmful: a major component of photochemical smog formed when NOx and VOCs react in sunlight."},
            {"points": 1, "description": "Ground-level impacts: damages respiratory tract (asthma, lung inflammation) and oxidizes plant leaf tissues/stomata, impairing photosynthesis."}
        ],
        "hints": [
            {"tier": 1, "text": "Remember the saying: 'Good up high, bad nearby'."},
            {"tier": 2, "text": "Stratosphere = protective UV shield; Troposphere = toxic smog that damages lungs and leaves."},
            {"tier": 3, "text": "State that stratospheric ozone filters harmful UV radiation, while tropospheric ozone acts as a toxic oxidizing agent causing respiratory distress and reduced crop yields."}
        ],
        "correct_answer": (
            "Stratospheric ozone ('good ozone') forms a protective shield that absorbs harmful ultraviolet (UV-B and UV-C) rays, protecting life from radiation damage. "
            "Tropospheric ozone ('bad ozone') is a secondary pollutant in photochemical smog formed by reactions between nitrogen oxides (NOx) and volatile organic compounds (VOCs) under sunlight. "
            "It acts as a potent oxidant that damages respiratory lung tissue in humans and damages plant stomata and chloroplasts, decreasing crop productivity."
        )
    }


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_ozone_depletion_cfc_mechanism: Catalytic cycle of CFC breakdown by UV releasing chlorine free radicals."""
    rng = random.Random(seed)
    svg = build_ozone_depletion_mechanism_svg(seed)
    cfc_lifetime_yrs = 75 + (seed % 15)

    return {
        "subskill_id": "09_ozone_depletion_cfc_mechanism",
        "title": "Catalytic Mechanism of Ozone Breakdown by CFCs",
        "question_text": (
            f"Chlorofluorocarbons (CFCs) have atmospheric lifetimes exceeding {cfc_lifetime_yrs} years and migrate into the stratosphere unchanged. "
            "Using the chemical reactions of chlorine photodissociation, explain why a single chlorine free radical (Cl•) is capable of destroying "
            "over 100,000 ozone (O₃) molecules in a catalytic chain reaction."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "cfc_lifetime_yrs": cfc_lifetime_yrs,
            "labels": ["Photodissociation", "Cl• Radical", "Ozone Destruction", "Catalytic Regeneration"]
        },
        "marking_schema": [
            {"points": 1, "description": "UV radiation breaks the carbon-chlorine bond in CFCs, releasing a free chlorine radical (CF₂Cl₂ + UV → CF₂Cl + Cl•)."},
            {"points": 1, "description": "The chlorine radical attacks ozone, producing chlorine monoxide and diatomic oxygen: Cl• + O₃ → ClO• + O₂."},
            {"points": 1, "description": "Chlorine monoxide reacts with free monoatomic oxygen: ClO• + O → Cl• + O₂, regenerating the Cl• radical to repeat the cycle thousands of times."}
        ],
        "hints": [
            {"tier": 1, "text": "Trace how the chlorine radical is regenerated at the end of the second reaction."},
            {"tier": 2, "text": "Cl• breaks O₃ into ClO• + O₂. Then ClO• reacts with free O, releasing Cl• again."},
            {"tier": 3, "text": "Because Cl• is regenerated unchanged at the end of each cycle, it acts as a catalyst that can break down tens of thousands of O₃ molecules."}
        ],
        "correct_answer": (
            "1. UV photodissociation: High-energy UV light breaks CFCs, releasing a reactive chlorine radical: CF₂Cl₂ + UV → CF₂Cl• + Cl•. "
            "2. Ozone attack: Cl• + O₃ → ClO• + O₂. "
            "3. Catalytic regeneration: ClO• + O → Cl• + O₂. "
            "Because the chlorine radical (Cl•) is regenerated intact, it is not consumed in the reaction and continuously breaks down additional ozone molecules in an ongoing catalytic cycle."
        )
    }


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_ozone_depletion_consequences: Biological consequences of elevated UV-B on humans and ecosystems."""
    rng = random.Random(seed)
    uv_increase_pct = 15 + (seed % 6) * 2

    return {
        "subskill_id": "10_ozone_depletion_consequences",
        "title": "Biological Effects of Elevated UV-B Radiation",
        "question_text": (
            f"Thinning of the stratospheric ozone layer allows an estimated {uv_increase_pct}% increase in UV-B radiation to reach the Earth's surface. "
            "Describe the pathological effects of elevated UV-B on human health, and explain the ecological threat it poses to marine trophic pyramids."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_ozone_depletion_mechanism_svg(seed),
            "seed": seed,
            "uv_increase_pct": uv_increase_pct,
            "labels": ["UV-B Radiation", "Skin Melanoma", "Cataracts", "Phytoplankton Loss"]
        },
        "marking_schema": [
            {"points": 1, "description": "Human health: UV-B damages DNA in skin cells, causing malignant melanoma and carcinomas."},
            {"points": 1, "description": "Human vision/immunity: Denatures proteins in eye lenses causing cataracts, and suppresses immune system function."},
            {"points": 1, "description": "Marine ecosystems: UV-B penetrates surface water, killing photosynthetic phytoplankton, which collapses the base of marine food webs."}
        ],
        "hints": [
            {"tier": 1, "text": "Consider the effect of intense UV on skin, eyes, and microscopic ocean algae."},
            {"tier": 2, "text": "Skin cancer (melanoma), cataracts (clouding of eye lens), and death of surface phytoplankton."},
            {"tier": 3, "text": "Mention skin cancer/melanoma, cataracts, and the destruction of phytoplankton, which collapses marine ecosystems."}
        ],
        "correct_answer": (
            "Human health consequences: Elevated UV-B induces DNA mutations in dermal cells leading to skin cancer (malignant melanoma and basal cell carcinoma), "
            "causes protein denaturation and clouding in the eye lens resulting in cataracts, and suppresses immune responses. "
            "Ecological consequences: UV-B penetrates the photic zone of oceans, inhibiting photosynthesis and killing unicellular phytoplankton, which decimates the foundational food source for marine food chains."
        )
    }


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_montreal_protocol_international_action: The 1987 treaty phasing out CFCs and signs of atmospheric recovery."""
    rng = random.Random(seed)
    year_ratified = 1987
    reduction_pct = 95 + (seed % 5)

    return {
        "subskill_id": "11_montreal_protocol_international_action",
        "title": "The Montreal Protocol and Stratospheric Recovery",
        "question_text": (
            f"Adopted in {year_ratified}, the Montreal Protocol led to a greater than {reduction_pct}% global phase-out in the production and consumption of ozone-depleting substances. "
            "Explain the international regulatory mechanisms enforced by the treaty, identify the chemical alternatives developed to replace CFCs, "
            "and explain why stratospheric ozone recovery requires several decades."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_ozone_depletion_mechanism_svg(seed),
            "seed": seed,
            "reduction_pct": reduction_pct,
            "labels": ["Montreal Protocol", "CFC Phase-out", "HFC Alternatives", "Long Lifetimes"]
        },
        "marking_schema": [
            {"points": 1, "description": "Treaty mechanism: Legally binding progressive phase-out timetables for production and use of CFCs and halons."},
            {"points": 1, "description": "Chemical alternatives: Hydrochlorofluorocarbons (HCFCs) and hydrofluorocarbons (HFCs) containing hydrogen, reducing ozone depletion potential."},
            {"points": 1, "description": "Delayed recovery: CFC molecules possess extremely long atmospheric lifespans (50–100+ years), so existing reservoirs remain active in the stratosphere."}
        ],
        "hints": [
            {"tier": 1, "text": "Consider what substances were banned, what replaced them, and why CFCs take so long to dissipate."},
            {"tier": 2, "text": "Banned CFCs; substituted with HCFCs/HFCs; delayed recovery is due to the 50–100 year atmospheric lifetime of CFCs."},
            {"tier": 3, "text": "State the legal phase-out of CFCs, substitution with HFCs, and explain that long atmospheric residence times delay full recovery."}
        ],
        "correct_answer": (
            "The Montreal Protocol established legally binding global quotas and deadlines to eliminate the production and use of chlorofluorocarbons (CFCs) and halons. "
            "Industries developed hydrochlorofluorocarbons (HCFCs) and hydrofluorocarbons (HFCs) as temporary substitutes because they degrade more readily in the lower atmosphere. "
            "Recovery requires decades because legacy CFC molecules already released have exceptionally long atmospheric residence times (50 to 100+ years) and continue to destroy ozone."
        )
    }


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_carbon_sink_and_tax_policy: Policy mechanisms including the South African Carbon Tax Act and carbon offsetting."""
    rng = random.Random(seed)
    tax_rate = 144 + (seed % 10) * 5

    return {
        "subskill_id": "12_carbon_sink_and_tax_policy",
        "title": "Carbon Tax Act and Economic Climate Policies in South Africa",
        "question_text": (
            f"Under South Africa's Carbon Tax Act, industrial emitters are levied a base rate of R{tax_rate} per tonne of CO₂ equivalent emitted. "
            "Explain the economic rationale of a carbon tax under the 'Polluter Pays' principle, and describe how revenue and carbon offsetting "
            "can incentivize investment into biological carbon sinks such as reforestation."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_greenhouse_radiation_balance_svg(seed),
            "seed": seed,
            "tax_rate": tax_rate,
            "labels": ["Carbon Tax", "Polluter Pays", "Carbon Offset", "Reforestation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Polluter Pays principle: Forces greenhouse gas emitters to internalize the external environmental and societal costs of their emissions."},
            {"points": 1, "description": "Economic incentive: Makes fossil-fuel-intensive production more expensive, encouraging transition to energy efficiency and renewable energy."},
            {"points": 1, "description": "Carbon offsets: Allows companies to reduce tax liabilities by funding biological carbon sequestration projects (e.g. afforestation, wetland restoration)."}
        ],
        "hints": [
            {"tier": 1, "text": "Why charge a fee per tonne of pollution, and how does planting trees help companies offset that fee?"},
            {"tier": 2, "text": "It penalizes high carbon emissions financially and allows tax rebates for projects that sequester carbon like reforestation."},
            {"tier": 3, "text": "Explain that taxing emissions internalizes environmental costs and that carbon credits from reforestation offset tax liabilities."}
        ],
        "correct_answer": (
            "The Carbon Tax operates on the 'Polluter Pays' principle by placing a financial penalty on greenhouse gas emissions, forcing corporations to internalize environmental damage. "
            "This economic burden incentivizes industries to adopt energy-efficient technologies and renewables. "
            "Under carbon offsetting schemes, companies can lower their tax burden by investing in certified carbon sequestration projects, such as planting indigenous forests (afforestation) and rehabilitating wetlands that absorb CO₂."
        )
    }


def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_south_africa_water_scarcity: Context of South Africa as a water-scarce country with low rainfall and high evaporation."""
    rng = random.Random(seed)
    sa_rain = 450 + (seed % 7) * 5
    world_rain = 860
    evap_rate = 1800 + (seed % 10) * 30

    return {
        "subskill_id": "13_south_africa_water_scarcity",
        "title": "South Africa as a Water-Scarce Country",
        "question_text": (
            f"South Africa receives an average annual rainfall of only ~{sa_rain} mm (compared to the global average of {world_rain} mm), "
            f"while potential annual evaporation rates exceed {evap_rate} mm across inland basins. "
            "Explain three geographical and climatic factors that make South Africa an inherently water-scarce nation, "
            "and describe how rainfall is distributed unevenly across the country from west to east."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "sa_rain": sa_rain,
            "world_rain": world_rain,
            "labels": ["Rainfall Scarcity", "High Evaporation", "East-West Gradient"]
        },
        "marking_schema": [
            {"points": 1, "description": "Low annual precipitation: Receives roughly half the global average rainfall (~450–490 mm/year)."},
            {"points": 1, "description": "High potential evaporation: Semi-arid climate and high temperatures cause evaporation rates to exceed precipitation by 3–4 times."},
            {"points": 1, "description": "Uneven spatial distribution: Arid western interior (<200 mm/yr) versus subtropical humid eastern coastal belt (>800 mm/yr)."}
        ],
        "hints": [
            {"tier": 1, "text": "Compare SA's average rainfall to the world average, and consider what hot sunny weather does to surface water."},
            {"tier": 2, "text": "Low rainfall, high evaporation, and an uneven distribution (dry west vs wet east)."},
            {"tier": 3, "text": "State the semi-arid rainfall deficiency (~450 mm), evaporation exceeding rainfall, and the steep west-to-east rainfall gradient."}
        ],
        "correct_answer": (
            "1. Below-average rainfall: South Africa averages only ~450–490 mm/year, well below the global average of ~860 mm. "
            "2. Extreme evaporation: High solar irradiance and warm temperatures cause potential evaporation to exceed precipitation across most catchments. "
            "3. Spatial distribution: Rainfall is highly skewed, ranging from hyper-arid in the western Northern Cape (<100–200 mm) to moist subtropical along the eastern escarpment and KwaZulu-Natal coast (>800–1000 mm)."
        )
    }


def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_dam_construction_impacts: Ecological and hydrological trade-offs of large reservoir construction."""
    rng = random.Random(seed)
    capacity_pct = 70 + (seed % 10)

    return {
        "subskill_id": "14_dam_construction_impacts",
        "title": "Ecological and Hydrological Trade-offs of Large Dams",
        "question_text": (
            f"A major river system is impounded by a new reservoir designed to store water at {capacity_pct}% mean annual runoff for municipal supply. "
            "Evaluate the socio-economic benefits of dam construction against two distinct negative ecological impacts on downstream river ecosystems, "
            "referring specifically to sediment transport and indigenous fish migration."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "capacity_pct": capacity_pct,
            "labels": ["Water Storage", "Silt Trapping", "Fish Migration Barrier", "Downstream Alteration"]
        },
        "marking_schema": [
            {"points": 1, "description": "Socio-economic benefit: Secures reliable water storage for domestic, industrial, and agricultural irrigation, and controls floods."},
            {"points": 1, "description": "Sediment trapping: The dam wall captures nutrient-rich silt, starving downstream floodplains, deltas, and coastal estuaries of sediments."},
            {"points": 1, "description": "Migration barrier: Impassable dam walls block upstream and downstream spawning migrations of indigenous migratory fish (e.g. yellowfish)."}
        ],
        "hints": [
            {"tier": 1, "text": "Dams give us water security and irrigation, but what happens to the sand/silt and migrating fish?"},
            {"tier": 2, "text": "Benefit: reliable water supply; Impacts: silt is trapped behind the wall, and fish cannot swim past the barrier to spawn."},
            {"tier": 3, "text": "State water storage/flood mitigation as the benefit, and silt deprivation and migration obstruction as the ecological damages."}
        ],
        "correct_answer": (
            "Socio-economic benefits: Guarantees reliable water supply for human settlements, industries, and agricultural irrigation during dry seasons, and provides flood mitigation. "
            "Ecological impacts: (1) Silt trapping: Nutrient-laden sediment is trapped behind the dam wall, starving downstream floodplains and estuaries of soil and minerals, causing riverbed scouring. "
            "(2) Migration blockage: The physical wall acts as an impassable barrier that prevents indigenous fish species (e.g., yellowfish) from reaching upstream breeding and spawning grounds."
        )
    }


def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_wetland_destruction_and_sponge_effect: Wetlands as nature's sponges for flood attenuation and water purification."""
    rng = random.Random(seed)
    wetland_loss_pct = 50 + (seed % 8)

    return {
        "subskill_id": "15_wetland_destruction_and_sponge_effect",
        "title": "Wetlands as Nature's Sponges and Consequences of Degradation",
        "question_text": (
            f"Over {wetland_loss_pct}% of South Africa's natural wetland areas have been degraded or lost due to drainage for agriculture, "
            "mining, and urbanization. Explain the 'sponge effect' of wetlands in flood attenuation and dry-season base flow maintenance, "
            "and describe how wetland vegetation purifies contaminated surface runoff."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "wetland_loss_pct": wetland_loss_pct,
            "labels": ["Wetland Sponge", "Flood Attenuation", "Base Flow", "Biofiltration"]
        },
        "marking_schema": [
            {"points": 1, "description": "Sponge effect (flood attenuation): Dense vegetation and peaty hydric soils absorb excess runoff during flash floods, slowing water velocity."},
            {"points": 1, "description": "Base flow maintenance: Slowly releases stored water during dry winter periods, maintaining sustained perennial stream flow."},
            {"points": 1, "description": "Biofiltration: Wetland plants (reeds, bulrushes) trap suspended sediment and absorb dissolved nitrates, phosphates, and heavy metals."}
        ],
        "hints": [
            {"tier": 1, "text": "How does a kitchen sponge work when water floods in, and what happens when you squeeze it slowly?"},
            {"tier": 2, "text": "Wetlands absorb floodwaters rapidly and release them gradually during the dry season, while reeds trap sediments and excess nutrients."},
            {"tier": 3, "text": "Explain flood attenuation (absorbing flood peaks), slow dry-season water release, and biological filtration of pollutants by reed beds."}
        ],
        "correct_answer": (
            "The 'sponge effect': During peak rainfall, wetland vegetation and organic soils absorb high volumes of surface runoff like a sponge, "
            "reducing downstream flood velocity and preventing erosion. During dry periods, wetlands slowly discharge stored water into river channels, "
            "maintaining base stream flow throughout droughts. "
            "Purification: Wetland plants (e.g. Typha, Phragmites) physically slow water to settle suspended sediments and actively take up excess agricultural nitrates, phosphates, and toxic heavy metals through root absorption."
        )
    }


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_agricultural_over_irrigation: Inefficient overhead irrigation vs drip irrigation and aquifer depletion."""
    rng = random.Random(seed)
    water_loss_pct = 35 + (seed % 10)
    irrig_pct = 60 + (seed % 6)

    return {
        "subskill_id": "16_agricultural_over_irrigation",
        "title": "Irrigation Inefficiencies and Groundwater Depletion",
        "question_text": (
            f"In South Africa, agriculture accounts for approximately {irrig_pct}% of total freshwater withdrawals, with conventional overhead center-pivot "
            f"sprinklers losing up to {water_loss_pct}% of applied water to evaporation before reaching root zones. "
            "Contrast overhead spray irrigation with subterranean drip irrigation in terms of water conservation, and explain the ecological hazards of groundwater over-extraction."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "water_loss_pct": water_loss_pct,
            "irrig_pct": irrig_pct,
            "labels": ["Overhead Sprayer", "Drip Irrigation", "Aquifer Depletion", "Salinisation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Overhead spraying: High evaporative and wind-drift losses because water droplets are sprayed into hot, dry air."},
            {"points": 1, "description": "Drip irrigation: Delivers precise volumes of water directly to plant root zones with minimal evaporation, reducing water usage by 40–60%."},
            {"points": 1, "description": "Groundwater hazard: Over-pumping lowers the water table, causes borehole drying, soil subsidence, and soil salinisation in arid regions."}
        ],
        "hints": [
            {"tier": 1, "text": "Spraying fine mist into hot air wastes water; dripping water directly onto soil roots saves water."},
            {"tier": 2, "text": "Drip irrigation reduces evaporation losses. Pumping out aquifers faster than recharge lowers the water table and can cause salinisation."},
            {"tier": 3, "text": "Compare overhead evaporation to root-targeted drip efficiency, and explain that excessive borehole pumping drops the groundwater table."}
        ],
        "correct_answer": (
            "Overhead center-pivot irrigation sprays fine water droplets into the atmosphere, causing massive water losses through direct evaporation and wind drift. "
            "In contrast, subterranean drip irrigation delivers low-pressure water directly to the plant root zone via perforated tubing, eliminating evaporative losses and saving up to 50% more water. "
            "Over-extraction of groundwater depletes subterranean aquifers faster than natural rainwater recharge, lowering the water table, causing boreholes and wetlands to dry up, and triggering soil salinisation."
        )
    }


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_alien_plant_invasion_water_loss: Invasive alien trees (Eucalyptus, Pine, Wattle) vs indigenous fynbos/savanna water consumption."""
    rng = random.Random(seed)
    litres_lost = 3 + ((seed % 5) * 0.4)

    return {
        "subskill_id": "17_alien_plant_invasion_water_loss",
        "title": "Impact of Invasive Alien Trees on Catchment Streamflow",
        "question_text": (
            f"Invasive alien woody trees (such as Eucalyptus, Acacia mearnsii / black wattle, and Pinus species) consume an estimated "
            f"{litres_lost:.1f} billion cubic metres of South Africa's surface water runoff every year. "
            "Explain the morphological and physiological adaptations that enable these alien species to consume significantly more water than indigenous fynbos or grassland plants."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "litres_lost": litres_lost,
            "labels": ["Invasive Alien Tree", "Deep Taproots", "High Transpiration", "Fynbos Water Balance"]
        },
        "marking_schema": [
            {"points": 1, "description": "Extensive, deep taproot systems: Alien trees penetrate deep into water tables and subterranean aquifers far beyond indigenous root depths."},
            {"points": 1, "description": "High transpiration rates: Dense, tall evergreen leaf canopies transpire water continuously throughout all seasons."},
            {"points": 1, "description": "Indigenous contrast: Indigenous fynbos and savanna plants have sclerophyllous leaves, small surface areas, and adaptations to conserve water."}
        ],
        "hints": [
            {"tier": 1, "text": "Compare the root depth and leaf size of a massive gum tree to a small indigenous fynbos protea or grass tuft."},
            {"tier": 2, "text": "Alien trees have deep roots that tap groundwater and massive canopies that transpire huge volumes of water year-round."},
            {"tier": 3, "text": "Explain deep taproot systems accessing groundwater aquifers and dense evergreen canopies driving high transpiration rates compared to drought-adapted indigenous plants."}
        ],
        "correct_answer": (
            "1. Deep root architecture: Invasive alien trees (e.g. Eucalyptus, Pine, Black Wattle) possess extensive, deep taproot systems that tap directly into subterranean water tables and riparian aquifers, which shallow-rooted indigenous plants cannot reach. "
            "2. Unregulated high transpiration: They maintain dense, tall evergreen leaf canopies that transpire immense volumes of water continuously throughout the year. "
            "In contrast, indigenous fynbos and savanna species have small, waxy, sclerophyllous leaves adapted to reduce transpiration and conserve water during dry seasons."
        )
    }


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_water_conservation_solutions: Working for Water programme, alien clearing, rainwater harvesting, and municipal recycling."""
    rng = random.Random(seed)
    jobs_created = 20000 + (seed % 10) * 1500

    return {
        "subskill_id": "18_water_conservation_solutions",
        "title": "National Water Conservation Programmes and Strategies",
        "question_text": (
            f"The South African government's 'Working for Water' initiative has cleared millions of hectares of invasive alien vegetation while creating over {jobs_created} jobs. "
            "Explain how the clearing of alien vegetation restores ecological streamflow, and identify two urban water conservation strategies that reduce municipal demand."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "jobs_created": jobs_created,
            "labels": ["Working for Water", "Catchment Recovery", "Rainwater Harvesting", "Greywater Recycling"]
        },
        "marking_schema": [
            {"points": 1, "description": "Streamflow restoration: Removing high-water-consuming alien trees reduces transpiration, allowing groundwater tables to recharge and surface streams to flow perennially."},
            {"points": 1, "description": "Rainwater harvesting: Capturing roof runoff in storage tanks for irrigation and non-potable domestic use."},
            {"points": 1, "description": "Greywater reuse / leak reduction: Recycling bath/shower/laundry water for flushing/gardening, and repairing municipal pipeline leaks."}
        ],
        "hints": [
            {"tier": 1, "text": "If you remove huge trees that drink water from riverbanks, what happens to the stream?"},
            {"tier": 2, "text": "Streamflow increases because less water is lost to tree transpiration. In cities, people can harvest rainwater and reuse greywater."},
            {"tier": 3, "text": "State that removing alien trees reduces catchment transpiration losses, and mention rooftop rainwater harvesting and greywater recycling."}
        ],
        "correct_answer": (
            "Clearing invasive alien plants drastically reduces catchment transpiration losses, allowing subterranean groundwater reserves to recover and increasing annual river and dam runoff by billions of litres. "
            "Urban water conservation strategies: (1) Rainwater harvesting (installing gutters and JoJo tanks to collect roof runoff for domestic and irrigation use), and "
            "(2) Greywater recycling (filtering laundry, shower, and sink water to flush toilets and irrigate gardens), alongside municipal maintenance to eliminate pipe leakage."
        )
    }


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_water_pollutants_overview: Point vs non-point source pollution: sewage pathogens, toxic heavy metals, and agrochemicals."""
    rng = random.Random(seed)
    ecoli_count = 1200 + (seed % 10) * 150

    return {
        "subskill_id": "19_water_pollutants_overview",
        "title": "Water Pollutant Classification: Point vs Non-Point Sources",
        "question_text": (
            f"A water monitoring station detects an Escherichia coli count of {ecoli_count} CFU/100 mL and elevated concentrations of lead and cadmium downstream of a city. "
            "Distinguish between point-source and non-point-source water pollution with relevant examples, and explain the health hazard of high fecal coliform counts in drinking water."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "ecoli_count": ecoli_count,
            "labels": ["Point Source", "Non-Point Source", "Pathogens", "Heavy Metals"]
        },
        "marking_schema": [
            {"points": 1, "description": "Point-source pollution: Pollutants discharge from a single, identifiable, localized conveyance (e.g. municipal sewage outfall pipe, factory drain)."},
            {"points": 1, "description": "Non-point-source pollution: Diffuse runoff from widespread agricultural fields, informal settlements, or roads without a single discharge point."},
            {"points": 1, "description": "Fecal coliform health hazard: E. coli indicates contamination by human/animal feces containing waterborne pathogens (Vibrio cholerae, Salmonella, Giardia) causing severe diarrheal disease and dehydration."}
        ],
        "hints": [
            {"tier": 1, "text": "Point source comes out of a specific pipe; non-point source washes off entire fields and streets."},
            {"tier": 2, "text": "High E. coli indicates sewage contamination and waterborne disease risks like cholera."},
            {"tier": 3, "text": "Define point vs non-point sources with examples, and explain that fecal coliforms signal dangerous waterborne pathogens like cholera and dysentery."}
        ],
        "correct_answer": (
            "Point-source pollution enters water bodies from a single, discrete, identifiable origin, such as a factory discharge pipe or municipal wastewater treatment outfall. "
            "Non-point-source pollution originates from broad, dispersed areas carried by rainfall runoff, such as fertilizer leaching from agricultural land or urban street runoff. "
            "High E. coli counts indicate contamination by untreated human sewage, posing severe health hazards from waterborne pathogens (e.g. Vibrio cholerae, Salmonella typhi, viral hepatitis) that cause gastroenteritis, cholera, and fatal dehydration."
        )
    }


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_eutrophication_mechanism: The step-by-step causal chain of eutrophication in aquatic ecosystems."""
    rng = random.Random(seed)
    svg = build_eutrophication_cascade_svg(seed)
    do_drop = 1.8 + ((seed % 6) * 0.2)

    return {
        "subskill_id": "20_eutrophication_mechanism",
        "title": "The Step-by-Step Eutrophication Mechanism",
        "question_text": (
            f"Following agricultural fertilizer runoff into a dam, dissolved oxygen (DO) levels drop to {do_drop:.1f} mg/L, causing extensive fish mortality. "
            "Provide the sequential 6-stage biological mechanism of eutrophication, explaining why decomposer bacterial respiration leads to the death of fish."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "do_drop": do_drop,
            "labels": ["Nutrient Runoff", "Algal Bloom", "Light Blockage", "Bacterial Decomposition", "Oxygen Depletion", "Fish Kill"]
        },
        "marking_schema": [
            {"points": 1, "description": "Stage 1–2: Nitrogen and phosphorus runoff causes rapid proliferation of algae on the water surface (algal bloom)."},
            {"points": 1, "description": "Stage 3–4: Dense surface algae block sunlight, killing submerged macrophytes; as nutrients deplete, the algae die and sink."},
            {"points": 1, "description": "Stage 5–6: Aerobic saprotrophic bacteria multiply exponentially to decompose dead biomass, exhausting dissolved oxygen and suffocating fish."}
        ],
        "hints": [
            {"tier": 1, "text": "Follow the sequence: fertilizer in → green algae bloom → dark water kills plants → algae die → bacteria eat dead algae using up O₂ → fish suffocate."},
            {"tier": 2, "text": "The key is that aerobic bacteria consume all dissolved oxygen during decomposition, not the algae themselves."},
            {"tier": 3, "text": "Detail nutrient enrichment, algal bloom, light blockage, death of plants/algae, exponential bacterial decomposition consuming oxygen, and fish asphyxiation."}
        ],
        "correct_answer": (
            "1. Nutrient enrichment: Agricultural fertilizers (nitrates and phosphates) or sewage enter the water body. "
            "2. Algal bloom: Rapid, explosive proliferation of algae and cyanobacteria on the water surface. "
            "3. Light blockage: Dense surface algae block sunlight, preventing photosynthesis and causing submerged aquatic plants to die. "
            "4. Algae die-off: As nutrients become exhausted, the algae die and sink to the benthic sediment. "
            "5. Bacterial decomposition: Aerobic saprotrophic bacteria multiply exponentially, consuming dead plant and algal organic matter. "
            "6. Anoxia and fish kill: Massive bacterial cellular respiration depletes dissolved oxygen (DO < 2 mg/L), causing hypoxia and suffocating fish and other aerobic aquatic organisms."
        )
    }


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_eutrophication_graph_interpretation: Longitudinal river profile plotting nutrients, DO, BOD, and fish populations."""
    rng = random.Random(seed)
    svg = build_eutrophication_cascade_svg(seed)
    bod_peak = 85 + (seed % 10) * 2

    return {
        "subskill_id": "21_eutrophication_graph_interpretation",
        "title": "Graphical Interpretation of River Oxygen Sag and BOD Profile",
        "question_text": (
            f"Downstream of an untreated municipal sewage discharge point, biological oxygen demand (BOD) spikes to {bod_peak} mg/L, "
            "while dissolved oxygen (DO) plummets in a classic 'oxygen sag curve'. "
            "Interpret the biological relationship between BOD and DO downstream of the discharge, and explain why fish populations disappear at the point of maximum oxygen sag."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "bod_peak": bod_peak,
            "labels": ["Oxygen Sag Curve", "BOD Spike", "Dissolved Oxygen", "Macroinvertebrate Shift"]
        },
        "marking_schema": [
            {"points": 1, "description": "Inverse relationship: As BOD spikes due to high organic sewage waste, DO drops inversely as aerobic bacteria consume oxygen."},
            {"points": 1, "description": "Oxygen sag: The point where bacterial consumption exceeds atmospheric re-aeration creates a zone of hypoxia/anoxia."},
            {"points": 1, "description": "Fish mortality: Fish require minimum dissolved oxygen concentrations (>4–5 mg/L) to support gill gas exchange; below this threshold, they asphyxiate."}
        ],
        "hints": [
            {"tier": 1, "text": "When bacteria demand lots of oxygen to break down waste, what is left for the fish?"},
            {"tier": 2, "text": "High BOD means bacteria consume oxygen rapidly, causing DO to plunge. Fish cannot extract enough oxygen through their gills."},
            {"tier": 3, "text": "Explain the inverse relationship between BOD and DO, and state that fish suffocate when DO drops below their physiological tolerance limit."}
        ],
        "correct_answer": (
            "There is an inverse relationship: The organic matter in sewage provides a massive food source for aerobic decomposing bacteria, causing Biological Oxygen Demand (BOD) to spike. "
            "As these bacteria respire, they consume dissolved oxygen faster than atmospheric diffusion can replenish it, causing dissolved oxygen (DO) to plunge (the oxygen sag). "
            "Fish have high metabolic oxygen requirements (>4–5 mg/L) and suffocate because their gills cannot extract sufficient oxygen from the hypoxic/anoxic water."
        )
    }


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_acid_mine_drainage_chemistry: Chemical oxidation of pyrite in gold/coal mines, low pH, and heavy metal mobilisation."""
    rng = random.Random(seed)
    amd_ph = 2.4 + ((seed % 6) * 0.1)

    return {
        "subskill_id": "22_acid_mine_drainage_chemistry",
        "title": "Acid Mine Drainage (AMD) Chemistry and Environmental Toxicity",
        "question_text": (
            f"Water decanting from abandoned gold mine shafts on the Witwatersrand exhibits a pH of {amd_ph:.1f} and carries high concentrations of toxic heavy metals. "
            "Explain the chemical process responsible for the formation of Acid Mine Drainage (AMD) from iron pyrite (FeS₂), "
            "and describe two ecological hazards that AMD poses to aquatic organisms and agricultural irrigation."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "amd_ph": amd_ph,
            "labels": ["Pyrite Oxidation", "Sulfuric Acid", "Heavy Metals Leaching", "Yellow Boy"]
        },
        "marking_schema": [
            {"points": 1, "description": "Chemical formation: Iron pyrite (FeS₂) exposed to oxygen and water is oxidized to form sulfuric acid (H₂SO₄) and iron hydroxide precipitates ('yellow boy')."},
            {"points": 1, "description": "Heavy metal mobilization: Highly acidic water (low pH) leaches toxic heavy metals (uranium, aluminium, lead, arsenic) from underground rock strata."},
            {"points": 1, "description": "Ecological hazard: Low pH and toxic heavy metals corrode fish gills, kill aquatic flora/fauna, and contaminate agricultural soils and food crops."}
        ],
        "hints": [
            {"tier": 1, "text": "Pyrite is iron sulfide (fool's gold). What happens when sulfide reacts with water and air?"},
            {"tier": 2, "text": "It oxidizes to sulfuric acid, creating extremely low pH water that dissolves toxic heavy metals."},
            {"tier": 3, "text": "State the oxidation of pyrite to sulfuric acid (H₂SO₄), the leaching of toxic heavy metals (uranium/aluminium), and their toxic effects on aquatic life and irrigated crops."}
        ],
        "correct_answer": (
            "Chemical formation: Deep mining exposes iron pyrite minerals (FeS₂) to atmospheric oxygen and groundwater. In the presence of bacteria (Acidithiobacillus), pyrite oxidizes: "
            "4FeS₂ + 15O₂ + 14H₂O → 4Fe(OH)₃ (yellow boy precipitate) + 8H₂SO₄ (sulfuric acid). "
            "Ecological hazards: (1) Extreme acidity (pH 2–3) denatures enzymes and burns gill membranes of aquatic organisms, destroying aquatic life. "
            "(2) The hyper-acidic water leaches toxic heavy metals and radioactive elements (aluminium, manganese, uranium) into groundwater and surface rivers, contaminating agricultural food chains and human drinking water."
        )
    }


def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_thermal_pollution_aquatic: Warm coolant discharge from thermal power stations and decreased dissolved oxygen solubility."""
    rng = random.Random(seed)
    temp_rise_c = 6 + (seed % 6)

    return {
        "subskill_id": "23_thermal_pollution_aquatic",
        "title": "Thermal Water Pollution and Dissolved Gas Solubility",
        "question_text": (
            f"Cooling effluent discharged from a thermal power station elevates downstream river temperatures by {temp_rise_c}°C above ambient levels. "
            "Explain the physical effect of increased water temperature on the solubility of dissolved oxygen (DO), "
            "and describe how this temperature rise exerts dual physiological stress on aquatic ectothermic organisms like fish."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "temp_rise_c": temp_rise_c,
            "labels": ["Cooling Effluent", "Gas Solubility", "Metabolic Rate Increase", "Thermal Shock"]
        },
        "marking_schema": [
            {"points": 1, "description": "Gas solubility: Dissolved oxygen solubility decreases as water temperature increases (gases are less soluble in warmer liquids)."},
            {"points": 1, "description": "Increased metabolic demand: As ectotherms warm, their metabolic rates and enzymatic cellular respiration accelerate, demanding more oxygen."},
            {"points": 1, "description": "Physiological crisis: Fish require more oxygen precisely when the ambient water contains substantially less dissolved oxygen, causing respiratory distress or suffocation."}
        ],
        "hints": [
            {"tier": 1, "text": "Do warm drinks hold dissolved gas better than cold drinks? What happens to a fish's metabolism when it gets hot?"},
            {"tier": 2, "text": "Warm water holds less dissolved oxygen, but fish metabolism speeds up, demanding more oxygen."},
            {"tier": 3, "text": "Explain that thermal discharge decreases oxygen solubility while increasing ectothermic metabolic oxygen demand, causing severe respiratory failure."}
        ],
        "correct_answer": (
            "Physical effect: Oxygen solubility is inversely proportional to temperature; as water temperature rises, dissolved oxygen gas escapes into the atmosphere, reducing DO concentration. "
            "Dual physiological stress: Ectothermic aquatic organisms (fish, larvae) cannot regulate internal body temperature. As ambient water warms: "
            "(1) Their basal metabolic rate and cellular respiration accelerate, increasing their physiological demand for oxygen. "
            "(2) Simultaneously, the available dissolved oxygen in the water is significantly diminished. This mismatch causes severe hypoxia, thermal shock, and death."
        )
    }


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_minisass_macroinvertebrate_bioindicators: Stream health assessment using macroinvertebrate sensitivity scores."""
    rng = random.Random(seed)
    svg = build_minisass_macroinvertebrate_svg(seed)
    site_score = 6.2 + ((seed % 7) * 0.4)

    return {
        "subskill_id": "24_minisass_macroinvertebrate_bioindicators",
        "title": "miniSASS Biological Stream Monitoring and Ecological Categories",
        "question_text": (
            f"A biological survey of a South African stream yields a miniSASS average score of {site_score:.2f}. "
            "Explain why benthic macroinvertebrates are superior indicators of chronic water quality compared to single chemical grab samples, "
            "and contrast the respiratory adaptations of pollution-sensitive stoneflies with pollution-tolerant bloodworms."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "site_score": site_score,
            "labels": ["miniSASS", "Stonefly (Score 13)", "Bloodworm (Score 2)", "Ecological Category"]
        },
        "marking_schema": [
            {"points": 1, "description": "Continuous bioindication: Macroinvertebrates reside in the stream bed over months, reflecting cumulative long-term water quality rather than a temporary snapshot."},
            {"points": 1, "description": "Stoneflies (sensitive, score 13): Possess delicate, external filamentous gills requiring turbulent, cold, pristine water with high dissolved oxygen (>8 mg/L)."},
            {"points": 1, "description": "Bloodworms (tolerant, score 2): Contain hemoglobin in their hemolymph that binds trace oxygen at extremely low partial pressures, allowing survival in hypoxic, sewage-polluted water."}
        ],
        "hints": [
            {"tier": 1, "text": "Living organisms reflect conditions over months, whereas a chemical test only tells you what is in the water at that exact second."},
            {"tier": 2, "text": "Stoneflies need clean, oxygen-rich water for their delicate gills. Bloodworms have hemoglobin to survive low oxygen."},
            {"tier": 3, "text": "Explain long-term biointegration vs snapshot chemical tests, and compare stonefly external gills to bloodworm hemoglobin oxygen-binding adaptations."}
        ],
        "correct_answer": (
            "Advantages of bioindicators: Benthic macroinvertebrates have long lifecycles (months to years) in the riverbed. Their community structure reflects cumulative, continuous ecological conditions and intermittent pollution events that a single instantaneous chemical grab sample would miss. "
            "Adaptation contrast: "
            "- Stonefly nymphs (Plecoptera, score 13) are highly sensitive because they respire via external filamentous gills that require turbulent, cold, pristine water saturated with dissolved oxygen. "
            "- Bloodworms (Chironomidae, score 2) are highly tolerant because they possess hemoglobin dissolved in their body fluids, which binds and extracts oxygen at extremely low partial pressures, allowing them to thrive in hypoxic, sewage-polluted organic sludge."
        )
    }


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_water_purification_stages: Physical screening, coagulation/flocculation, filtration, and chemical disinfection."""
    rng = random.Random(seed)
    chlorine_dose = 1.8 + ((seed % 5) * 0.2)

    return {
        "subskill_id": "25_water_purification_stages",
        "title": "Municipal Potable Water Treatment Stages",
        "question_text": (
            f"A municipal bulk water treatment plant processes raw river water, dosing alum for flocculation and applying {chlorine_dose:.1f} mg/L chlorine for disinfection. "
            "Outline the sequential stages of conventional municipal water purification (screening, coagulation/flocculation, sedimentation, sand filtration, disinfection), "
            "and explain the specific biochemical role of chlorination in preventing waterborne epidemics."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "chlorine_dose": chlorine_dose,
            "labels": ["Screening", "Flocculation", "Sedimentation", "Sand Filtration", "Chlorination"]
        },
        "marking_schema": [
            {"points": 1, "description": "Physical separation: Screening removes large debris, followed by alum addition (coagulation/flocculation) causing fine suspended particles to clump into heavy flocs."},
            {"points": 1, "description": "Clarification & filtration: Sedimentation allows flocs to settle to the bottom; clear supernatant is filtered through stratified sand and gravel layers to remove fine particulates."},
            {"points": 1, "description": "Chemical disinfection: Chlorination (forming hypochlorous acid) oxidizes bacterial cell walls and denatures microbial enzymes, destroying pathogenic bacteria, viruses, and parasites to eliminate waterborne diseases (cholera, typhoid)."}
        ],
        "hints": [
            {"tier": 1, "text": "Trace the path from gross trash removal to clumping fine dirt, filtering through sand, and killing invisible bacteria."},
            {"tier": 2, "text": "Alum clumps fine dirt (flocculation); sand traps remaining particles; chlorine kills pathogenic microbes."},
            {"tier": 3, "text": "Detail the 5 stages and explain that chlorine oxidizes and destroys pathogenic microbial cells, preventing outbreaks of cholera and typhoid."}
        ],
        "correct_answer": (
            "Sequential stages: "
            "1. Screening: Coarse bar screens physically intercept large debris (twigs, plastic, vegetation). "
            "2. Coagulation & Flocculation: Coagulants like aluminium sulphate (alum) are mixed into the water, neutralizing particle charges so fine suspended clay clumps into heavier 'flocs'. "
            "3. Sedimentation: Flocs settle to the bottom of large settling basins by gravity and are scraped away as sludge. "
            "4. Sand Filtration: Water passes through layers of sand, anthracite, and gravel, trapping micro-particles and cyst parasites. "
            "5. Disinfection: Chlorine gas or sodium hypochlorite is injected to form hypochlorous acid (HOCl), which penetrates microbial cell membranes and oxidizes essential enzymes, destroying pathogenic bacteria (Vibrio cholerae, Salmonella) and viruses, maintaining a protective residual concentration through the pipeline network."
        )
    }
