import React, { useState, useEffect, useRef } from 'react';
import KaTeXRenderer from '../shared/KaTeXRenderer';
import DiagramRenderer from '../workspace/shared/mathx/DiagramRenderer';
import HumanHeartSvg from '../workspace/modalities/diagram_bank/HumanHeartSvg';
import AlveolusGasExchangeSvg from '../workspace/modalities/diagram_bank/AlveolusGasExchangeSvg';
import ParticleModelSvg from '../workspace/modalities/diagram_bank/ParticleModelSvg';
import GeyserHeatingElementSvg from '../workspace/modalities/diagram_bank/GeyserHeatingElementSvg';
import OpticalTelescopesSvg from '../workspace/modalities/diagram_bank/OpticalTelescopesSvg';
import AccountingTableSimStage from './AccountingTableSimStage';

// Pre-packaged canonical scripts for instantaneous zero-latency offline playback
const DEFAULT_SCRIPTS = {
  alveolus_gas_exchange: {
    archetype: 'gas_exchange_alveolus_sync',
    title: 'Alveolar Gaseous Exchange: Ventilation, Perfusion & Diffusion Across 0,5 µm Membrane',
    subject: 'Life Sciences',
    grade: 11,
    grid_type: 'diagram_process',
    diagram_type: 'alveolus_gas_exchange',
    frames: [
      {
        time_ms: 0,
        action: 'set_state',
        state: 'ventilation',
        phase: 'ventilation',
        sound: null,
        ecg_segment: 'Inspiratory Phase',
        latex: 'P_{\\text{alveolar}} = 104\\text{ mmHg } (\\text{O}_2) \\quad P_{\\text{alveolar}} = 40\\text{ mmHg } (\\text{CO}_2)',
        narrative: 'Phase 1: Inhalation (Ventilation). Contraction of the diaphragm and external intercostals expands thoracic volume, pulling fresh air into the alveolar lumen. Alveolar pO2 is 104 mmHg and pCO2 is 40 mmHg.',
      },
      {
        time_ms: 3500,
        action: 'set_state',
        state: 'perfusion',
        phase: 'perfusion',
        sound: null,
        ecg_segment: 'Pulmonary Arteriole Inflow',
        latex: 'P_{\\text{venous}} = 40\\text{ mmHg } (\\text{O}_2) \\quad P_{\\text{venous}} = 45\\text{ mmHg } (\\text{CO}_2)',
        narrative: 'Phase 2: Perfusion. Deoxygenated blood pumped from the right ventricle arrives via the pulmonary artery. Inflow capillary blood has low pO2 (40 mmHg) and high pCO2 (45 mmHg). Erythrocytes flow in single file.',
      },
      {
        time_ms: 7500,
        action: 'set_state',
        state: 'diffusion',
        phase: 'diffusion',
        sound: null,
        ecg_segment: 'Trans-Membrane Gas Exchange',
        latex: '\\Delta P_{\\text{O}_2} = 104 - 40 = 64\\text{ mmHg} \\quad \\Delta P_{\\text{CO}_2} = 45 - 40 = 5\\text{ mmHg}',
        narrative: 'Phase 3: Passive Diffusion. A steep partial pressure gradient of 64 mmHg drives oxygen across the ultra-thin 0,5 µm respiratory membrane into the RBCs, binding to hemoglobin to form oxyhemoglobin. Carbon dioxide diffuses down its gradient (5 mmHg) into the alveolar lumen.',
      },
      {
        time_ms: 12000,
        action: 'set_state',
        state: 'oxygenation',
        phase: 'oxygenation',
        sound: null,
        ecg_segment: 'Pulmonary Venule Outflow',
        latex: '\\text{Hb-O}_2 \\text{ Saturation} = 98\\% \\quad P_{\\text{arterial}} = 100\\text{ mmHg}',
        narrative: 'Phase 4: Oxygenated Outflow & Exhalation. Blood leaving the pulmonary capillary is fully oxygenated (98% Hb-O2, pO2 100 mmHg), returning via the four pulmonary veins to the left atrium of the heart for systemic distribution. CO2 is exhaled.',
      },
    ],
  },
  particle_model_matter: {
    archetype: 'particle_model_states_and_phase_changes',
    title: 'Kinetic Particle Model: Solid Lattice, Latent Heat & Phase Transitions',
    subject: 'Natural Sciences',
    grade: 8,
    grid_type: 'diagram_process',
    diagram_type: 'particle_model',
    frames: [
      {
        time_ms: 0,
        action: 'set_state',
        state: 'solid',
        phase: 'solid',
        sound: null,
        ecg_segment: 'Crystalline Solid (< 0 °C)',
        latex: 'T < 0^\\circ\\text{C} \\quad \\bar{E}_k \\propto T \\quad \\text{Strong Intermolecular Lattice Forces}',
        narrative: 'Phase 1: Solid State. Particles are closely packed in a regular geometric crystal lattice. Particles cannot change positions; they vibrate continuously about fixed equilibrium points. Strong intermolecular forces maintain fixed shape and fixed volume.',
      },
      {
        time_ms: 3500,
        action: 'set_state',
        state: 'melting',
        phase: 'melting',
        sound: null,
        ecg_segment: 'Melting Plateau (0 °C Latent Heat)',
        latex: 'T = 0^\\circ\\text{C} \\quad Q = m L_f \\quad \\Delta T = 0',
        narrative: 'Phase 2: Melting (Latent Heat of Fusion). At 0 °C, thermal energy added does NOT increase temperature. Instead, latent heat breaks the rigid intermolecular lattice bonds, allowing particles to slip out of their fixed positions into a fluid liquid.',
      },
      {
        time_ms: 7500,
        action: 'set_state',
        state: 'liquid',
        phase: 'liquid',
        sound: null,
        ecg_segment: 'Liquid State (0 °C to 100 °C)',
        latex: '0^\\circ\\text{C} < T < 100^\\circ\\text{C} \\quad \\text{Fluid Close Packing (Rolling Motion)}',
        narrative: 'Phase 3: Liquid State. Particles remain in close contact but possess sufficient kinetic energy to roll and slide past each other randomly. Liquids have a fixed volume but take the shape of their container.',
      },
      {
        time_ms: 12000,
        action: 'set_state',
        state: 'boiling',
        phase: 'boiling',
        sound: null,
        ecg_segment: 'Boiling Plateau (100 °C Latent Heat)',
        latex: 'T = 100^\\circ\\text{C} \\quad Q = m L_v \\quad \\Delta T = 0',
        narrative: 'Phase 4: Boiling (Latent Heat of Vaporisation). At 100 °C, added heat is absorbed to completely overcome all remaining intermolecular attractive forces. Particles break free from the liquid surface into rapid vapor particles.',
      },
      {
        time_ms: 16500,
        action: 'set_state',
        state: 'gas',
        phase: 'gas',
        sound: null,
        ecg_segment: 'Gas State (> 100 °C)',
        latex: 'T > 100^\\circ\\text{C} \\quad p V = n R T \\quad \\text{Elastic High-Velocity Collisions}',
        narrative: 'Phase 5: Gas State. Particles are widely separated with negligible intermolecular forces. They move rapidly in straight lines, colliding elastically with each other and container walls to exert gas pressure.',
      },
    ],
  },
  geyser_heating_element: {
    archetype: 'geyser_heating_element_heat_transfer',
    title: 'Domestic Geyser: Electrical Resistance Heating, Convection & Thermostat Cut-Off',
    subject: 'Natural Sciences',
    grade: 8,
    grid_type: 'diagram_process',
    diagram_type: 'geyser_heating_element',
    frames: [
      {
        time_ms: 0,
        action: 'set_state',
        state: 'heating',
        phase: 'heating',
        sound: null,
        ecg_segment: 'Joule Heating (P = I²R)',
        latex: 'P = I^2 R = (13,0\\text{ A})^2 \\times 17,6\\,\\Omega = 3000\\text{ W } (3,0\\text{ kW})',
        narrative: 'Phase 1: Electrical Resistance Heating. 230 V mains electricity flows through the submerged coiled nichrome/copper element at the base of the tank. Electrical energy is converted directly into thermal energy via Joule heating.',
      },
      {
        time_ms: 4000,
        action: 'set_state',
        state: 'convection',
        phase: 'convection',
        sound: null,
        ecg_segment: 'Thermal Convection Currents',
        latex: '\\rho_{\\text{hot}} < \\rho_{\\text{cold}} \\quad \\text{Buoyancy Force Drives Circulation}',
        narrative: 'Phase 2: Thermal Convection Circulation. Heated water expands and becomes less dense than cold water. The warm water rises along the central axis of the cylinder, while denser cooler water sinks along the insulated outer walls to be heated at the bottom.',
      },
      {
        time_ms: 8500,
        action: 'set_state',
        state: 'stratification',
        phase: 'stratification',
        sound: null,
        ecg_segment: 'Thermal Stratification',
        latex: 'T_{\\text{top}} = 65^\\circ\\text{C} \\quad T_{\\text{bottom}} = 25^\\circ\\text{C}',
        narrative: 'Phase 3: Thermal Stratification. The long vertical cold water dip tube delivers replacement municipal water directly to the bottom. Less dense hot water accumulates at the top, where the outlet pipe draws it for household use without mixing with incoming cold water.',
      },
      {
        time_ms: 13000,
        action: 'set_state',
        state: 'cut_off',
        phase: 'cut_off',
        sound: null,
        ecg_segment: 'Thermostat Safety Cut-Off',
        latex: 'T \\ge T_{\\text{setpoint}} (65^\\circ\\text{C}) \\implies \\text{Bimetallic Strip Bends } \\implies I = 0\\text{ A}',
        narrative: 'Phase 4: Thermostat Safety Cut-Off. As water reaches 65 °C, differential thermal expansion causes the bimetallic strip in the thermostat probe to bend away from the contact points, breaking the circuit and cutting power to the heating element.',
      },
    ],
  },
  optical_telescopes: {
    archetype: 'optical_telescopes_salt_vs_refractor',
    title: 'Astronomical Optical Telescopes: Newtonian/SALT Reflection vs Keplerian Refraction',
    subject: 'Natural Sciences',
    grade: 8,
    grid_type: 'diagram_process',
    diagram_type: 'optical_telescopes',
    frames: [
      {
        time_ms: 0,
        action: 'set_state',
        state: 'starlight_inflow',
        phase: 'starlight_inflow',
        sound: null,
        ecg_segment: 'Incident Parallel Starlight',
        latex: '\\text{Aperture } D = 11\\text{ m (SALT)} \\quad \\text{Light Gathering Power } \\propto D^2',
        narrative: 'Phase 1: Light Gathering Power. Distant astronomical objects emit parallel light waves. The light gathering power of a telescope depends on the surface area of its objective aperture (proportional to diameter squared).',
      },
      {
        time_ms: 4000,
        action: 'set_state',
        state: 'reflection',
        phase: 'reflection',
        sound: null,
        ecg_segment: 'Primary Mirror Reflection (Zero Chromatic Defect)',
        latex: '\\theta_r = \\theta_i \\quad \\text{Zero Chromatic Aberration in Curved Mirrors}',
        narrative: 'Phase 2: Newtonian Reflection (SALT Standard). In a reflecting telescope, parallel starlight reflects off the concave primary mirror. Because the law of reflection (angle of incidence equals angle of reflection) is independent of wavelength, mirrors reflect all colors to the exact same focus with zero chromatic aberration.',
      },
      {
        time_ms: 8500,
        action: 'set_state',
        state: 'refraction',
        phase: 'refraction',
        sound: null,
        ecg_segment: 'Convex Objective Lens Refraction',
        latex: 'M = \\frac{f_o}{f_e} = \\frac{800\\text{ mm}}{20\\text{ mm}} = 40\\times',
        narrative: 'Phase 3: Keplerian Refraction. In a refracting telescope, light passes through a glass convex objective lens. The light rays bend (refract) and converge to form a real inverted intermediate image at the principal focus F.',
      },
      {
        time_ms: 13000,
        action: 'set_state',
        state: 'dispersion',
        phase: 'dispersion',
        sound: null,
        ecg_segment: 'Chromatic Aberration in Lenses',
        latex: 'n_{\\text{blue}} > n_{\\text{red}} \\implies f_{\\text{blue}} < f_{\\text{red}} \\quad (\\text{Color Fringing Defect})',
        narrative: 'Phase 4: Chromatic Aberration Limitation. Glass has a higher refractive index for short wavelengths (blue light) than long wavelengths (red light). Consequently, blue light refracts more steeply and focuses closer to the lens than red light, creating blurred color fringes around celestial objects. This is why the world’s largest astronomical observatories (like SALT in Sutherland) are reflecting telescopes!',
      },
    ],
  },
  cardiac_cycle: {
    archetype: 'cardiac_cycle_sync',
    title: 'The Human Cardiac Cycle: Atrial Systole, Ventricular Systole & Diastole',
    subject: 'Life Sciences',
    grade: 10,
    grid_type: 'diagram_process',
    diagram_type: 'human_heart',
    frames: [
      {
        time_ms: 0,
        action: 'set_state',
        state: 'atrial_systole',
        sound: null,
        ecg_segment: 'P wave to PR interval',
        narrative: 'Phase 1: Atrial Systole (0,1 s). The SA node fires; both atria contract simultaneously, forcing blood through the open tricuspid and bicuspid (mitral) valves into the relaxed ventricles.',
      },
      {
        time_ms: 3500,
        action: 'set_state',
        state: 'ventricular_systole',
        sound: 'lubb',
        ecg_segment: 'QRS complex to ST segment',
        narrative: 'Phase 2: Ventricular Systole (0,3 s). Ventricles contract forcefully. High pressure snaps the atrioventricular valves shut (first heart sound: "lubb"). The aortic and pulmonary semi-lunar valves open, pumping blood into the aorta and pulmonary artery.',
      },
      {
        time_ms: 7500,
        action: 'set_state',
        state: 'general_diastole',
        sound: 'dubb',
        ecg_segment: 'T wave to TP segment',
        narrative: 'Phase 3: General Diastole (0,4 s). Both atria and ventricles relax. Falling ventricular pressure causes blood to recoil against the semi-lunar valves, snapping them shut (second heart sound: "dubb"). Blood flows passively into atria.',
      },
    ],
  },
  accounting_crj_vat: {
    archetype: 'crj_vat_split',
    title: 'Recording Cash Sales with 15% VAT in the Cash Receipts Journal',
    subject: 'Accounting',
    grid_type: 'accounting_table',
    business_title: 'Cash Receipts Journal of Phambili Traders — March 2026',
    headers: ['Doc', 'Day', 'Details', 'Fol', 'Bank', 'Sales', 'Output VAT', 'Cost of Sales'],
    initial_rows: [
      [
        { cell_id: 'r0_c0', given_value: 'CRT 01', is_required: false },
        { cell_id: 'r0_c1', given_value: '4', is_required: false },
        { cell_id: 'r0_c2', given_value: 'Cash Sales', is_required: false },
        { cell_id: 'r0_c3', given_value: 'N1', is_required: false },
        { cell_id: 'r0_c4', expected: '11 500,00', is_required: true, tick: '✓' },
        { cell_id: 'r0_c5', expected: '10 000,00', is_required: true, tick: '✓✓' },
        { cell_id: 'r0_c6', expected: '1 500,00', is_required: true, tick: '☑' },
        { cell_id: 'r0_c7', given_value: '8 000,00', is_required: false },
      ],
    ],
    frames: [
      {
        time_ms: 0,
        action: 'introduce_ledger',
        operation_badge: 'Step 1: Read Source Document',
        formula_note: 'Cash Register Roll CRT 01: Total cash received = R11 500,00 (incl. 15% VAT). Cost of sales = R8 000,00.',
        narrative: 'Inspect the pre-filled source document details (CRT 01, Day 4, Cash Sales) and identify the required columns.',
      },
      {
        time_ms: 2500,
        action: 'type_cell',
        cell_id: 'r0_c4',
        value: '11 500,00',
        target_header: 'Bank',
        mark_badge: '1 Mark [A] ✓',
        operation_badge: 'Step 2: Post Gross Bank',
        formula_note: 'Direct transfer from CRT 01: Bank = R11 500,00 (full cash deposited)',
        narrative: 'Bank always receives the full gross VAT-inclusive cash amount directly from the cash register roll: 11 500,00.',
      },
      {
        time_ms: 5200,
        action: 'derive_cell',
        cell_id: 'r0_c5',
        target_header: 'Sales',
        mark_badge: '2 Marks [M+A] ✓✓',
        operation_badge: 'Step 3a: Calculate Exclusive Sales',
        working_title: 'Rough Working Pad — Extracting Exclusive Sales (100/115)',
        working_steps: [
          'Formula: Exclusive Sales = Inclusive Cash × 100 ÷ 115',
          'Substitution: R11 500,00 × 100 ÷ 115 = R10 000,00',
        ],
        formula_note: 'R11 500,00 × 100 ÷ 115 = R10 000,00',
        narrative: 'Derive exclusive Sales on the working pad first using the 100/115 VAT fraction before writing into the journal.',
      },
      {
        time_ms: 7800,
        action: 'type_cell',
        cell_id: 'r0_c5',
        value: '10 000,00',
        target_header: 'Sales',
        mark_badge: '2 Marks [M+A] ✓✓',
        operation_badge: 'Step 3b: Post Clean Figure to Sales',
        formula_note: 'Post clean figure 10 000,00 into Sales (no formulas inside the ledger cell).',
        narrative: 'Post only the derived exclusive figure (10 000,00) into the Sales column.',
      },
      {
        time_ms: 10200,
        action: 'derive_cell',
        cell_id: 'r0_c6',
        target_header: 'Output VAT',
        mark_badge: '1 Mark [CA] ☑',
        operation_badge: 'Step 4a: Calculate Output VAT',
        working_title: 'Rough Working Pad — Deriving 15% Output VAT',
        working_steps: [
          'Formula: Output VAT = Gross Bank − Exclusive Sales (or Gross × 15 ÷ 115)',
          'Substitution: R11 500,00 − R10 000,00 = R1 500,00',
        ],
        formula_note: 'R11 500,00 − R10 000,00 = R1 500,00',
        narrative: 'Calculate the 15% Output VAT payable to SARS on your working pad.',
      },
      {
        time_ms: 12600,
        action: 'type_cell',
        cell_id: 'r0_c6',
        value: '1 500,00',
        target_header: 'Output VAT',
        mark_badge: '1 Mark [CA] ☑',
        operation_badge: 'Step 4b: Post Output VAT & Cross-Cast',
        formula_note: 'Check: Sales (10 000,00) + Output VAT (1 500,00) = Bank (11 500,00) ✓',
        narrative: 'Record 1 500,00 in Output VAT and verify that Sales + Output VAT cross-casts to Bank.',
      },
    ],
  },
  math_quadratic_trinomial: {
    archetype: 'quadratic_factorisation',
    title: 'Factorising a Quadratic Trinomial: x² + 5x + 6',
    subject: 'Mathematics',
    grid_type: 'stepwise_math',
    frames: [
      {
        time_ms: 0,
        action: 'show_expression',
        latex: 'x^2 + 5x + 6',
        narrative: 'Goal: Factorise the trinomial into two binomial brackets (x + a)(x + b).'
      },
      {
        time_ms: 2500,
        action: 'formula_callout',
        latex: '\\text{Find } a, b \\text{ where } a \\cdot b = 6 \\text{ and } a + b = 5',
        narrative: 'Step 1: Look for factors of the constant term (+6) that sum to the middle coefficient (+5).'
      },
      {
        time_ms: 5500,
        action: 'show_step',
        latex: '2 \\times 3 = 6 \\quad \\text{and} \\quad 2 + 3 = 5',
        narrative: 'Step 2: The factor pair is +2 and +3.'
      },
      {
        time_ms: 8500,
        action: 'final_solution',
        latex: '(x + 2)(x + 3)',
        narrative: 'Step 3: Write the factorised form: (x + 2)(x + 3).'
      }
    ]
  },
  physics_kinematics_dx: {
    archetype: 'kinematics_1d',
    title: 'Kinematics: Displacement Equation Δx = v_i Δt + ½ a Δt²',
    subject: 'Physical Sciences',
    grid_type: 'stepwise_math',
    frames: [
      {
        time_ms: 0,
        action: 'list_knowns',
        latex: 'v_i = 10\\text{ m/s}, \\quad a = 2\\text{ m/s}^2, \\quad \\Delta t = 4\\text{ s}',
        narrative: 'Step 1: Write down all given variables.'
      },
      {
        time_ms: 3000,
        action: 'show_formula',
        latex: '\\Delta x = v_i \\Delta t + \\frac{1}{2} a \\Delta t^2',
        narrative: 'Step 2: Choose the equation of motion containing vi, a, and Δt.'
      },
      {
        time_ms: 6500,
        action: 'substitute_values',
        latex: '\\Delta x = (10)(4) + \\frac{1}{2}(2)(4)^2 = 40 + 16',
        narrative: 'Step 3: Substitute knowns. Remember to square the time first (4² = 16).'
      },
      {
        time_ms: 9500,
        action: 'final_solution',
        latex: '\\Delta x = 56\\text{ m}',
        narrative: 'Step 4: Compute final displacement: 56 metres.'
      }
    ]
  },
  lifesciences_punnett_square: {
    archetype: 'monohybrid_cross',
    title: 'Monohybrid Cross: Heterozygous Parents (Bb × Bb)',
    subject: 'Life Sciences',
    grid_type: 'punnett_grid',
    headers: ['Gametes', 'B', 'b'],
    frames: [
      {
        time_ms: 0,
        action: 'highlight_prompt',
        latex: '\\text{Parents: } Bb \\times Bb \\quad (\\text{Brown dominant to blue})',
        narrative: 'Parental genotypes: Both parents are heterozygous (Bb).'
      },
      {
        time_ms: 2500,
        action: 'type_cell',
        cell_id: 'r0_c0',
        value: 'BB',
        label: 'Square 1: B from Mother, B from Father',
        narrative: 'Square 1: Homozygous Dominant (BB) - Brown phenotype.'
      },
      {
        time_ms: 5000,
        action: 'type_cell',
        cell_id: 'r0_c1',
        value: 'Bb',
        label: 'Square 2: B from Mother, b from Father',
        narrative: 'Square 2: Heterozygous (Bb) - Brown phenotype.'
      },
      {
        time_ms: 7500,
        action: 'type_cell',
        cell_id: 'r1_c0',
        value: 'Bb',
        label: 'Square 3: b from Mother, B from Father',
        narrative: 'Square 3: Heterozygous (Bb) - Brown phenotype.'
      },
      {
        time_ms: 9500,
        action: 'type_cell',
        cell_id: 'r1_c1',
        value: 'bb',
        label: 'Square 4: b from Mother, b from Father',
        narrative: 'Square 4: Homozygous Recessive (bb) - Blue phenotype.'
      },
      {
        time_ms: 11000,
        action: 'final_solution',
        latex: '\\text{Ratio: } 3\\text{ Brown} : 1\\text{ Blue} \\quad (75\\% : 25\\%)',
        narrative: 'Summary: 3 : 1 phenotypic ratio (75% probability of dominant trait).'
      }
    ]
  }
};

function formatSaSimCellValue(raw) {
  const s = String(raw ?? '').trim();
  if (!s) return '';
  if (/^-?\d+\.\d+$/.test(s)) {
    const [intPart, decPart] = s.split('.');
    const neg = intPart.startsWith('-') ? '-' : '';
    const absInt = intPart.replace(/^-/, '');
    const grouped = absInt.replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
    return `${neg}${grouped},${decPart}`;
  }
  if (/^-?\d{4,}$/.test(s)) {
    const neg = s.startsWith('-') ? '-' : '';
    const absInt = s.replace(/^-/, '');
    return `${neg}${absInt.replace(/\B(?=(\d{3})+(?!\d))/g, ' ')}`;
  }
  return s;
}

export function buildDynamicSimuLearnScript(question, fallbackSubject = 'Mathematics', fallbackGrade = 7, fallbackTopic = '') {
  if (!question || typeof question !== 'object') return null;

  const subject = question.subject || fallbackSubject || 'Mathematics';
  const grade = question.grade || fallbackGrade || 7;
  const topic = question.topic || fallbackTopic || question.archetype || 'Worked Example';
  const arch = String(question.archetype || question.subskill || topic || '').toLowerCase();
  const promptText = String(question.question_text || question.prompt || question.question || '').replace(/\$\$?/g, '');

  // Special interactive visual replay 1: Stem-and-Leaf Plot (Maths #23)
  if (arch.includes('stem') && arch.includes('leaf')) {
    return {
      archetype: 'stem_and_leaf_dynamic',
      title: `SimuLearn Walkthrough • Constructing & Reading a Stem-and-Leaf Plot`,
      subject,
      grade,
      grid_type: 'stem_and_leaf_visual',
      frames: [
        {
          time_ms: 0,
          action: 'show_data',
          raw_numbers: [12, 15, 18, 21, 24, 24, 29, 32, 37],
          active_num: null,
          stems: { '1': [], '2': [], '3': [] },
          narrative: 'Step 1: Order the raw data from smallest to largest: 12, 15, 18, 21, 24, 24, 29, 32, 37. Each 2-digit number splits into a Stem (tens digit) and a Leaf (units digit).'
        },
        {
          time_ms: 2800,
          action: 'slot_stem',
          raw_numbers: [12, 15, 18, 21, 24, 24, 29, 32, 37],
          active_num: '12, 15, 18 → Stem 1 | Leaves 2  5  8',
          stems: { '1': [2, 5, 8], '2': [], '3': [] },
          narrative: 'Step 2: Group the 10s (12, 15, 18). Write "1" in the Stem column and slot the unit digits (2, 5, 8) in ascending order in the Leaf column.'
        },
        {
          time_ms: 5600,
          action: 'slot_stem',
          raw_numbers: [12, 15, 18, 21, 24, 24, 29, 32, 37],
          active_num: '21, 24, 24, 29 → Stem 2 | Leaves 1  4  4  9',
          stems: { '1': [2, 5, 8], '2': [1, 4, 4, 9], '3': [] },
          narrative: 'Step 3: Group the 20s (21, 24, 24, 29). Repeated values like 24 appear twice in the leaf row (1, 4, 4, 9) — this shows the mode!'
        },
        {
          time_ms: 8400,
          action: 'slot_stem',
          raw_numbers: [12, 15, 18, 21, 24, 24, 29, 32, 37],
          active_num: '32, 37 → Stem 3 | Leaves 2  7   (Key: 2 | 4 = 24)',
          stems: { '1': [2, 5, 8], '2': [1, 4, 4, 9], '3': [2, 7] },
          narrative: 'Step 4: Group the 30s (32, 37) under Stem 3. Always include the Key (e.g. 2 | 4 means 24) and count the leaves to verify all 9 values are recorded.'
        }
      ]
    };
  }

  // Special interactive visual replay 2: Equation Transposition & Balance (Maths #16, #17, #18)
  if (arch.includes('equation') || arch.includes('inspection') || arch.includes('solve_for')) {
    const solSteps = question.canonical_solution?.steps || [];
    if (solSteps.length > 0) {
      const frames = solSteps.map((st, idx) => ({
        time_ms: idx * 2800,
        action: idx === solSteps.length - 1 ? 'final_solution' : 'show_step',
        latex: st.to_latex || st.from_latex || String(st),
        from_latex: st.from_latex || null,
        operation_badge: st.justification || st.rule || (idx === 0 ? 'Apply inverse operation to both sides (keep equation balanced)' : 'Isolate the variable'),
        narrative: `Step ${idx + 1}: ${st.justification || st.explanation || `Transform ${st.from_latex || ''} into ${st.to_latex || ''}`}`
      }));
      return {
        archetype: arch || 'equation_balance',
        title: `SimuLearn Walkthrough • Balancing & Solving ${topic}`,
        subject,
        grade,
        grid_type: 'stepwise_math',
        frames
      };
    }
  }

  // Dynamic synthesis from journal/table_schema/rows, canonical_solution.steps, or worked_solution lines
  const dSpec = question.diagram_spec || question.diagram || question.graph || question.function_graph || null;

  // 1. 2D Accounting / EMS Stationery Synthesizer (question.journal || question.table_schema || question.rows)
  const journalObj = (question.journal && typeof question.journal === 'object' && question.journal) || null;
  const schemaObj = (question.table_schema && typeof question.table_schema === 'object' && question.table_schema) || null;
  const rawTableObj = question.table_data || question.tables || null;

  const rawRows =
    (Array.isArray(question.rows) && question.rows) ||
    (Array.isArray(journalObj?.rows) && journalObj.rows) ||
    (Array.isArray(schemaObj?.rows) && schemaObj.rows) ||
    (Array.isArray(rawTableObj) ? rawTableObj : rawTableObj?.rows || rawTableObj?.data) ||
    [];

  const rawHeaders =
    (Array.isArray(question.headers) && question.headers) ||
    (Array.isArray(journalObj?.headers) && journalObj.headers) ||
    (Array.isArray(schemaObj?.headers) && schemaObj.headers) ||
    (Array.isArray(schemaObj?.columns) && schemaObj.columns) ||
    (Array.isArray(rawTableObj?.headers) && rawTableObj.headers) ||
    [];

  const cmap = { ...(journalObj?.correct_map || {}), ...(question.correct_map || {}) };
  const cMarks = { ...(journalObj?.cell_marks || {}), ...(question.cell_marks || {}) };
  const cHints = { ...(journalObj?.cell_hints || {}), ...(question.cell_hints || {}) };
  const cDerivations = {
    ...(journalObj?.derivation_map || {}),
    ...(question.derivation_map || {}),
    ...(journalObj?.cell_workings || {}),
    ...(question.cell_workings || {}),
  };

  if (Array.isArray(rawRows) && rawRows.length > 0) {
    const colCount = Math.max(
      rawHeaders.length,
      ...rawRows.map((r) => (Array.isArray(r) ? r.length : 0))
    );
    const headers = Array.from({ length: colCount }, (_, idx) => String(rawHeaders[idx] ?? `Col ${idx + 1}`));
    const requiredCells = [];

    const initialRows = rawRows.map((r, rIdx) => {
      const cellsArr = Array.isArray(r) ? r : (r?.cells || Object.values(r || {}));
      return Array.from({ length: colCount }, (_, cIdx) => {
        const c = cellsArr[cIdx];
        if (c && typeof c === 'object') {
          const cid = String(c.cell_id || c.coordinate || `r${rIdx}_c${cIdx}`);
          const expectedVal = cmap[cid] ?? cmap[`r${rIdx}_c${cIdx}`] ?? c.expected ?? c.solution ?? '';
          const formattedExpected = formatSaSimCellValue(expectedVal);
          const isReq = Boolean(
            c.editable ||
            c.type === 'required' ||
            c.status === 'required' ||
            c.required ||
            c.is_input ||
            cmap[cid] !== undefined
          );
          const weight = Number(cMarks[cid] || 1);
          const tick = weight >= 2 ? '✓✓' : '✓';
          if (isReq && String(expectedVal).trim() !== '') {
            requiredCells.push({
              cell_id: cid,
              rIdx,
              cIdx,
              val: formattedExpected,
              rawVal: String(expectedVal),
              header: headers[cIdx] || `Col ${cIdx + 1}`,
              rowLabel: String(cellsArr[0]?.value ?? cellsArr[2]?.value ?? `Row ${rIdx + 1}`).trim(),
              weight,
              tick,
              hint: cHints[cid] || '',
              derivation: cDerivations[cid] || '',
            });
          }
          return {
            cell_id: cid,
            given_value: isReq ? '' : formatSaSimCellValue(c.value ?? c.val ?? ''),
            expected: formattedExpected,
            is_required: isReq && String(expectedVal).trim() !== '',
            tick,
          };
        }
        return {
          cell_id: `r${rIdx}_c${cIdx}`,
          given_value: formatSaSimCellValue(c ?? ''),
          expected: '',
          is_required: false,
          tick: '✓',
        };
      });
    });

    if (requiredCells.length > 0 || initialRows.length >= 1) {
      const t1 =
        (typeof question.hints === 'object' && (question.hints?.tier_1 || question.hints?.tier1)) ||
        question.hints?.[0] ||
        'Inspect the source document details and pre-filled columns on the accounting stationery.';
      const t2 =
        (typeof question.hints === 'object' && (question.hints?.tier_2 || question.hints?.tier2)) ||
        question.hints?.[1] ||
        'Apply the double-entry accounting rule and extract any VAT or cost-of-sales percentages.';
      const t3 =
        (typeof question.hints === 'object' && (question.hints?.tier_3 || question.hints?.tier3)) ||
        question.hints?.[2] ||
        'Verify that debit and credit columns cross-cast accurately.';

      const businessTitle =
        journalObj?.title_fields?.[0]?.value ||
        question.title ||
        `${topic} Stationery`;

      const frames = [
        {
          time_ms: 0,
          action: 'introduce_ledger',
          operation_badge: 'Step 1: Inspect Source Document & Columns',
          formula_note: t1,
          narrative: `Read the transaction carefully and inspect the pre-filled stationery columns before posting. ${t1}`,
        },
      ];

      let stepClockMs = 2600;
      requiredCells.slice(0, 8).forEach((cell, idx) => {
        const markType = cell.weight >= 2 ? 'M+A' : 'A';
        const rawWorking = String(cell.derivation || cell.hint || '').trim();
        const isCalculated =
          Boolean(rawWorking && /[×÷+−*/%]|\b100\s*\/\s*115\b|\b15\s*\/\s*115\b/.test(rawWorking)) ||
          cell.weight >= 2;

        if (isCalculated) {
          const workingLine = rawWorking || `${cell.header}: Apply ${t2} → ${cell.val}`;
          const ruleStep = cell.hint && cell.derivation && cell.hint !== cell.derivation
            ? cell.hint
            : `Rule for ${cell.header}: Work out the derived figure on your calculation pad before posting.`;

          frames.push({
            time_ms: stepClockMs,
            action: 'derive_cell',
            cell_id: cell.cell_id,
            target_header: cell.header,
            mark_badge: `${cell.weight} Mark${cell.weight > 1 ? 's' : ''} [${markType}] ${cell.tick}`,
            operation_badge: `Step ${idx + 2}a: Derive ${cell.header}`,
            working_title: `Rough Working Pad — ${cell.header}${cell.rowLabel ? ` (${cell.rowLabel})` : ''}`,
            working_steps: [
              ruleStep,
              `Calculation: ${workingLine}`,
            ],
            formula_note: workingLine,
            narrative: `Step ${idx + 2}a (${cell.header}): Derive the figure on the rough working pad first — ${workingLine}.`,
          });
          stepClockMs += 2600;

          frames.push({
            time_ms: stepClockMs,
            action: 'type_cell',
            cell_id: cell.cell_id,
            value: cell.val,
            target_header: cell.header,
            mark_badge: `${cell.weight} Mark${cell.weight > 1 ? 's' : ''} [${markType}] ${cell.tick}`,
            operation_badge: `Step ${idx + 2}b: Post Clean Figure to ${cell.header}`,
            formula_note: `Post clean derived figure ${cell.val} into ${cell.header} (never write formulas inside a ledger cell).`,
            narrative: `Step ${idx + 2}b (${cell.header}): Record only the clean final answer (${cell.val}) in the stationery column.`,
          });
          stepClockMs += 2400;
        } else {
          frames.push({
            time_ms: stepClockMs,
            action: 'type_cell',
            cell_id: cell.cell_id,
            value: cell.val,
            target_header: cell.header,
            mark_badge: `${cell.weight} Mark${cell.weight > 1 ? 's' : ''} [${markType}] ${cell.tick}`,
            operation_badge: `Step ${idx + 2}: Transfer ${cell.header}`,
            formula_note: rawWorking || `Direct source transfer: ${cell.header} = ${cell.val}`,
            narrative: rawWorking
              ? `Step ${idx + 2} (${cell.header}): ${rawWorking}`
              : `Step ${idx + 2}: Enter ${cell.val} directly into the ${cell.header} column.`,
          });
          stepClockMs += 2600;
        }
      });

      frames.push({
        time_ms: stepClockMs,
        action: 'final_solution',
        operation_badge: 'Final Check: Cross-Cast & Double-Entry Balance',
        formula_note: t3,
        narrative: `Stationery complete! Cross-check every required entry and verify your totals: ${t3}`,
      });

      return {
        archetype: arch || 'dynamic_accounting_table',
        title: `SimuLearn Worked Stationery • ${topic}`,
        subject,
        grade,
        grid_type: 'accounting_table',
        business_title: businessTitle,
        headers,
        initial_rows: initialRows,
        diagram_spec: dSpec,
        frames,
      };
    }
  }

  // 2. Canonical steps synthesis
  const canonicalSteps = question.canonical_solution?.steps;
  if (Array.isArray(canonicalSteps) && canonicalSteps.length > 0) {
    const frames = canonicalSteps.map((st, idx) => {
      const fromLtx = st.from_latex || null;
      const toLtx = st.to_latex || st.latex || st.step || '';
      return {
        time_ms: idx * 2800,
        action: idx === canonicalSteps.length - 1 ? 'final_solution' : 'show_step',
        from_latex: fromLtx,
        latex: toLtx,
        operation_badge: st.justification || st.rule || `Step ${idx + 1}`,
        narrative: st.justification
          ? `Step ${idx + 1}: ${st.justification}`
          : `Step ${idx + 1}: Apply algebraic/scientific rule to obtain ${String(toLtx).replace(/\\/g, '')}.`,
      };
    });
    return {
      archetype: arch || 'dynamic_canonical',
      title: `SimuLearn Worked Solution • ${topic}`,
      subject,
      grade,
      grid_type: dSpec ? 'diagram_and_steps' : 'stepwise_math',
      diagram_spec: dSpec,
      frames,
    };
  }

  // 3. Diagram + 3-Tier Hint + Memo Synthesizer
  const rawWorked = String(question.worked_solution || question.explanation || question.sample_answer || '').trim();
  const hasQuestionContext = Boolean(dSpec || rawWorked || question.prompt || question.question_text || question.hints || question.expected_answer || question.correct_answer);
  if (hasQuestionContext) {
    const rawLines = rawWorked
      ? rawWorked
          .split(/\n+/)
          .map((l) => l.replace(/^\*\*.*?\*\*:?\s*/, '').trim())
          .filter((l) => l.length > 2 && !l.startsWith('| ---'))
      : [];

    if (rawLines.length >= 3) {
      const frames = rawLines.slice(0, 6).map((line, idx) => {
        const cleanMath = line.replace(/\$/g, '');
        return {
          time_ms: idx * 2800,
          action: idx === Math.min(6, rawLines.length) - 1 ? 'final_solution' : 'show_step',
          latex: `\\text{${cleanMath.slice(0, 95).replace(/[{}]/g, '')}}`,
          operation_badge: `Step ${idx + 1} of ${Math.min(6, rawLines.length)}`,
          narrative: line.replace(/\$/g, ''),
        };
      });
      return {
        archetype: arch || 'dynamic_worked_solution',
        title: `SimuLearn Worked Solution • ${topic}`,
        subject,
        grade,
        grid_type: dSpec ? 'diagram_and_steps' : 'stepwise_math',
        diagram_spec: dSpec,
        frames,
      };
    }

    const t1 = (typeof question.hints === 'object' && (question.hints?.tier_1 || question.hints?.tier1)) || question.hints?.[0] || 'Carefully inspect the given parameters and identify the knowns and unknowns.';
    const t2 = (typeof question.hints === 'object' && (question.hints?.tier_2 || question.hints?.tier2)) || question.hints?.[1] || 'Identify the governing scientific, mathematical, or curriculum rule.';
    const t3 = (typeof question.hints === 'object' && (question.hints?.tier_3 || question.hints?.tier3)) || question.hints?.[2] || 'Substitute the given values into the governing relation and evaluate.';
    const finalAns = String(question.expected_answer || question.correct_answer || question.ideal_answer || (rawLines[0] || 'Verified')).replace(/\$/g, '');

    const frames = [
      {
        time_ms: 0,
        action: 'setup_givens',
        latex: `\\text{Problem Setup: } ${String(question.prompt || topic).slice(0, 85).replace(/[{}]/g, '')}`,
        operation_badge: 'Step 1: Inspect Givens',
        narrative: `Step 1: ${t1}`,
      },
      {
        time_ms: 2800,
        action: 'governing_rule',
        latex: `\\text{Governing Principle: } ${String(t2).slice(0, 85).replace(/[{}]/g, '')}`,
        operation_badge: 'Step 2: Core Concept',
        narrative: `Step 2: ${t2}`,
      },
      {
        time_ms: 5600,
        action: 'procedural_application',
        latex: `\\text{Application: } ${String(rawLines[0] || t3).slice(0, 85).replace(/[{}]/g, '')}`,
        operation_badge: 'Step 3: Execute Working',
        narrative: `Step 3: ${rawLines[0] || t3}`,
      },
      {
        time_ms: 8400,
        action: 'final_solution',
        latex: `\\mathbf{\\text{Verified Result: } ${finalAns.slice(0, 75).replace(/[{}]/g, '')}}`,
        operation_badge: 'Step 4: Verified Conclusion',
        narrative: `Step 4: Final conclusion is ${finalAns}.`,
      },
    ];

    return {
      archetype: arch || 'dynamic_structured_4step',
      title: `SimuLearn Worked Solution • ${topic}`,
      subject,
      grade,
      grid_type: dSpec ? 'diagram_and_steps' : 'stepwise_math',
      diagram_spec: dSpec,
      frames,
    };
  }

  return null;
}

export default function SimuLearnPlayer({
  archetypeKey = 'accounting_crj_vat',
  customScript = null,
  activeQuestion = null,
  subject = null,
  grade = null,
  topic = null,
  isOpen = true,
  embedded = false,
  onClose,
  onComplete,
}) {
  const dynamicQuestionScript = React.useMemo(
    () => buildDynamicSimuLearnScript(activeQuestion, subject, grade, topic),
    [activeQuestion, subject, grade, topic]
  );
  const script = customScript || dynamicQuestionScript || DEFAULT_SCRIPTS[archetypeKey] || DEFAULT_SCRIPTS.accounting_crj_vat;
  const frames = script.frames || [];

  const [currentFrameIndex, setCurrentFrameIndex] = useState(0);
  const [isPlaying, setIsPlaying] = useState(false);
  const [playbackSpeed, setPlaybackSpeed] = useState(1);
  const [tableValues, setTableValues] = useState({});
  const timerRef = useRef(null);

  useEffect(() => {
    if (isOpen) {
      setCurrentFrameIndex(0);
      setIsPlaying(false);
      setTableValues({});
    } else {
      setIsPlaying(false);
      if (timerRef.current) clearTimeout(timerRef.current);
    }
  }, [isOpen, archetypeKey, activeQuestion?.id, activeQuestion?.seed, script?.archetype]);

  const currentFrame = frames[currentFrameIndex] || frames[0] || {};
  const isFinished = currentFrameIndex >= frames.length - 1;

  // Sync table values up to current frame (unifying type_cell and fill_cell)
  useEffect(() => {
    const newValues = {};
    for (let i = 0; i <= currentFrameIndex; i++) {
      const f = frames[i];
      if (f && (f.action === 'type_cell' || f.action === 'fill_cell') && f.cell_id) {
        newValues[f.cell_id] = f.value;
      }
    }
    setTableValues(newValues);
  }, [currentFrameIndex, frames]);

  useEffect(() => {
    if (!isOpen || !isPlaying || isFinished) {
      if (timerRef.current) clearTimeout(timerRef.current);
      return;
    }

    const nextFrame = frames[currentFrameIndex + 1];
    const currentMs = currentFrame?.time_ms || 0;
    const nextMs = nextFrame?.time_ms || currentMs + 2500;
    const delta = Math.max(800, (nextMs - currentMs) / playbackSpeed);

    timerRef.current = setTimeout(() => {
      if (currentFrameIndex < frames.length - 1) {
        setCurrentFrameIndex((prev) => prev + 1);
      } else {
        setIsPlaying(false);
      }
    }, delta);

    return () => {
      if (timerRef.current) clearTimeout(timerRef.current);
    };
  }, [isOpen, isPlaying, currentFrameIndex, frames, playbackSpeed, isFinished, currentFrame?.time_ms]);

  if (!isOpen) return null;

  const handleRestart = () => {
    setCurrentFrameIndex(0);
    setTableValues({});
    setIsPlaying(true);
  };

  const handleNext = () => {
    if (currentFrameIndex < frames.length - 1) {
      setCurrentFrameIndex((prev) => prev + 1);
    }
  };

  const handlePrev = () => {
    if (currentFrameIndex > 0) {
      setCurrentFrameIndex((prev) => prev - 1);
    }
  };

  const isAccountingTableStage = script.grid_type === 'accounting_table' || script.grid_type === 'journal_table';

  return (
    <div
      data-testid={embedded ? 'embedded-simulearn-player' : 'modal-simulearn-player'}
      data-simulearn-archetype={script.archetype || activeQuestion?.subskill || activeQuestion?.archetype || archetypeKey || ''}
      data-canvas-register="paper_light_simulearn"
      className={
        embedded
          ? 'w-full flex flex-col animate-fade-in'
          : 'fixed inset-0 z-50 flex items-center justify-center p-3 sm:p-6 bg-slate-900/55 backdrop-blur-xs animate-fade-in'
      }
    >
      <div className="bg-white border border-slate-200 rounded-2xl shadow-2xl max-w-4xl w-full flex flex-col overflow-hidden text-slate-900 font-sans">
        {/* Paper-Light Studio Header */}
        <div className="flex items-center justify-between px-5 py-3.5 border-b border-slate-200 bg-slate-50">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-[#13519C] text-white flex items-center justify-center font-bold text-sm shadow-2xs">
              ▶
            </div>
            <div>
              <div className="flex items-center gap-2">
                <span className="text-[11px] px-2.5 py-0.5 rounded-full bg-blue-50 text-[#13519C] font-bold border border-blue-200">
                  SimuLearn • {script.subject}
                </span>
                <span className="text-xs font-mono font-semibold text-slate-500">
                  Step {currentFrameIndex + 1} of {frames.length}
                </span>
              </div>
              <h3 className="text-sm sm:text-base font-bold text-slate-900 mt-0.5">
                {script.title}
              </h3>
            </div>
          </div>
          {onClose && !embedded && (
            <button
              type="button"
              data-testid="btn-simulearn-close"
              onClick={onClose}
              className="p-1.5 rounded-lg text-slate-400 hover:text-slate-800 hover:bg-slate-200/70 transition-colors cursor-pointer"
              aria-label="Close SimuLearn"
            >
              ✕
            </button>
          )}
        </div>

        {/* Dynamic Paper-Light Simulation Stage */}
        <div className="p-5 sm:p-6 bg-slate-50/60 flex flex-col items-center justify-center min-h-[260px] relative">
          {isAccountingTableStage && (
            <AccountingTableSimStage
              script={script}
              currentFrame={currentFrame}
              tableValues={tableValues}
            />
          )}

          {script.grid_type === 'punnett_grid' && (
            <div className="flex flex-col items-center gap-3">
              <div className="grid grid-cols-3 gap-2 text-center text-sm font-semibold">
                <div className="p-2 text-slate-500">♀ \ ♂</div>
                <div className="p-2 bg-blue-50 border border-blue-200 rounded text-[#13519C] font-bold">B</div>
                <div className="p-2 bg-blue-50 border border-blue-200 rounded text-[#13519C] font-bold">b</div>

                <div className="p-2 bg-purple-50 border border-purple-200 rounded text-purple-900 font-bold">B</div>
                <div className={`p-3 rounded border font-mono transition-all duration-300 ${currentFrame.cell_id === 'r0_c0' ? 'bg-amber-50 border-[#FF9100] text-amber-950 ring-2 ring-[#FF9100]' : 'bg-white border-slate-200 text-slate-800'}`}>
                  {tableValues['r0_c0'] || '—'}
                </div>
                <div className={`p-3 rounded border font-mono transition-all duration-300 ${currentFrame.cell_id === 'r0_c1' ? 'bg-amber-50 border-[#FF9100] text-amber-950 ring-2 ring-[#FF9100]' : 'bg-white border-slate-200 text-slate-800'}`}>
                  {tableValues['r0_c1'] || '—'}
                </div>

                <div className="p-2 bg-purple-50 border border-purple-200 rounded text-purple-900 font-bold">b</div>
                <div className={`p-3 rounded border font-mono transition-all duration-300 ${currentFrame.cell_id === 'r1_c0' ? 'bg-amber-50 border-[#FF9100] text-amber-950 ring-2 ring-[#FF9100]' : 'bg-white border-slate-200 text-slate-800'}`}>
                  {tableValues['r1_c0'] || '—'}
                </div>
                <div className={`p-3 rounded border font-mono transition-all duration-300 ${currentFrame.cell_id === 'r1_c1' ? 'bg-amber-50 border-[#FF9100] text-amber-950 ring-2 ring-[#FF9100]' : 'bg-white border-slate-200 text-slate-800'}`}>
                  {tableValues['r1_c1'] || '—'}
                </div>
              </div>
            </div>
          )}

          {script.grid_type === 'stem_and_leaf_visual' && (
            <div className="flex flex-col items-center gap-4 w-full max-w-lg" data-testid="simulearn-stem-leaf">
              <div className="flex flex-wrap gap-1.5 justify-center">
                {(currentFrame.raw_numbers || []).map((num, idx) => (
                  <span
                    key={idx}
                    className="px-2.5 py-1 rounded-md bg-white border border-slate-300 font-mono text-xs text-slate-800 shadow-2xs"
                  >
                    <span className="text-[#13519C] font-bold">{Math.floor(num / 10)}</span>
                    <span className="text-amber-700 font-bold">{num % 10}</span>
                  </span>
                ))}
              </div>
              {currentFrame.active_num && (
                <div className="px-3 py-1 rounded-full bg-amber-100 border border-amber-300 text-amber-950 text-xs font-mono font-bold">
                  {currentFrame.active_num}
                </div>
              )}
              <table className="w-full max-w-xs border-collapse border border-slate-300 bg-white rounded-lg overflow-hidden text-sm font-mono">
                <thead className="bg-slate-100 text-slate-800">
                  <tr>
                    <th className="p-2 border-r border-slate-300 text-center w-24 text-[#13519C]">Stem (10s)</th>
                    <th className="p-2 text-left pl-4 text-amber-800">Leaf (Units)</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(currentFrame.stems || {}).map(([stemKey, leaves]) => (
                    <tr key={stemKey} className="border-t border-slate-200 bg-white">
                      <td className="p-2.5 border-r border-slate-300 text-center font-bold text-[#13519C]">{stemKey}</td>
                      <td className="p-2.5 pl-4 tracking-widest text-slate-800 font-bold">
                        {Array.isArray(leaves) && leaves.length > 0 ? leaves.join('   ') : '—'}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          {(script.grid_type === 'stepwise_math' || script.grid_type === 'diagram_and_steps') && (
            <div className="flex flex-col lg:flex-row items-start justify-center gap-4 w-full max-w-4xl" data-testid="simulearn-stepwise-stage">
              {script.diagram_spec && (
                <div className="w-full lg:w-1/2 p-3 bg-white rounded-xl border border-slate-300 shadow-xs text-slate-900" data-testid="simulearn-embedded-diagram">
                  <DiagramRenderer diagram={script.diagram_spec} />
                </div>
              )}
              <div className="flex flex-col gap-2.5 w-full max-w-xl bg-white rounded-xl border border-slate-200 p-4 shadow-xs">
                <div className="flex items-center justify-between border-b border-slate-100 pb-2">
                  <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500">
                    Step-by-Step Working Pad
                  </span>
                  {currentFrame.operation_badge && (
                    <span className="px-2.5 py-0.5 rounded-full bg-amber-100 border border-amber-300 text-amber-950 text-[11px] font-bold">
                      {currentFrame.operation_badge}
                    </span>
                  )}
                </div>
                {frames.slice(0, currentFrameIndex + 1).map((fItem, idx) => {
                  const isCurrent = idx === currentFrameIndex;
                  return (
                    <div
                      key={idx}
                      className={`p-3 rounded-xl border transition-all ${
                        isCurrent
                          ? 'bg-blue-50/70 border-[#13519C] text-slate-950 ring-1 ring-[#13519C]/30 shadow-2xs'
                          : 'bg-slate-50/80 border-slate-200 text-slate-600'
                      }`}
                    >
                      <div className="flex items-center justify-between mb-1">
                        <span className="font-mono text-[10px] font-bold text-[#13519C]">
                          Line {idx + 1}
                        </span>
                        {fItem.operation_badge && (
                          <span className="text-[10px] font-medium text-slate-500">
                            {fItem.operation_badge}
                          </span>
                        )}
                      </div>
                      {fItem.latex && (
                        <div className="text-sm sm:text-base overflow-x-auto text-slate-900">
                          <KaTeXRenderer latex={fItem.latex} />
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          )}

          {script.grid_type === 'diagram_process' && (
            <div className="flex flex-col items-center gap-4 w-full" data-testid="simulearn-diagram-process">
              <div className="flex flex-wrap items-center justify-center gap-2">
                <span className="px-3 py-1 rounded-full text-xs font-bold font-mono uppercase bg-blue-50 text-[#13519C] border border-blue-200" data-testid="sim-phase-badge">
                  Phase: {currentFrame.state ? currentFrame.state.replace(/_/g, ' ') : 'Static'}
                </span>
                {currentFrame.sound && (
                  <span className="px-3 py-1 rounded-full text-xs font-bold font-mono uppercase bg-rose-50 text-rose-800 border border-rose-200 animate-pulse" data-testid="sim-sound-badge">
                    Heart Sound: {currentFrame.sound}
                  </span>
                )}
                {currentFrame.ecg_segment && (
                  <span className="px-3 py-1 rounded-full text-xs font-mono text-cyan-900 bg-cyan-50 border border-cyan-200" data-testid="sim-ecg-badge">
                    ECG Trace: {currentFrame.ecg_segment}
                  </span>
                )}
              </div>

              <div className="bg-white p-4 rounded-2xl border border-slate-200 w-full flex justify-center max-w-xl shadow-xs">
                {script.diagram_type === 'alveolus_gas_exchange' ? (
                  <AlveolusGasExchangeSvg
                    state={currentFrame.state || 'alive'}
                    mode="alive"
                    phase={currentFrame.phase || currentFrame.state}
                    pins={[]}
                    gradeMask={script.grade === 9 ? 'g9' : 'g11'}
                  />
                ) : script.diagram_type === 'particle_model' ? (
                  <ParticleModelSvg
                    view="alive"
                    initialTemperature={currentFrame.state === 'solid' ? -15 : currentFrame.state === 'melting' ? 0 : currentFrame.state === 'liquid' ? 45 : currentFrame.state === 'boiling' ? 100 : 130}
                    pins={[]}
                    gradeMask="g8"
                    allowViewSwitch={false}
                  />
                ) : script.diagram_type === 'geyser_heating_element' ? (
                  <GeyserHeatingElementSvg
                    view="alive"
                    initialWaterTemp={currentFrame.state === 'heating' ? 30 : currentFrame.state === 'convection' ? 45 : currentFrame.state === 'stratification' ? 60 : 70}
                    thermostatSetpoint={65}
                    pins={[]}
                    gradeMask="g8"
                    allowViewSwitch={false}
                  />
                ) : script.diagram_type === 'optical_telescopes' ? (
                  <OpticalTelescopesSvg
                    view="alive"
                    initialMode={currentFrame.state === 'reflection' ? 'reflector' : currentFrame.state === 'refraction' ? 'refractor' : 'comparative'}
                    pins={[]}
                    gradeMask="g8"
                    allowViewSwitch={false}
                  />
                ) : (
                  <HumanHeartSvg
                    state={currentFrame.state || 'static'}
                    pins={[]}
                    landmarks={[
                      { text: 'Aorta', anchor: [320, 65], side: 'right' },
                      { text: 'Pulmonary Artery', anchor: [270, 110], side: 'left' },
                      { text: 'Superior Vena Cava', anchor: [140, 90], side: 'left' },
                    ]}
                    gradeMask="g10"
                  />
                )}
              </div>
            </div>
          )}

          {currentFrame.latex && !isAccountingTableStage && script.grid_type !== 'stepwise_math' && script.grid_type !== 'diagram_and_steps' && (
            <div className="mt-4 p-2.5 px-4 bg-white rounded-xl border border-slate-200 text-slate-900 text-sm animate-fade-in shadow-2xs">
              <KaTeXRenderer latex={currentFrame.latex} />
            </div>
          )}
        </div>

        {/* Procedural Thinking & Commentary Bar */}
        <div className="px-6 py-3.5 bg-amber-50/80 border-t border-amber-200/80 flex items-start gap-3">
          <span className="text-amber-600 text-base mt-0.5">💡</span>
          <p className="text-xs sm:text-sm text-slate-800 leading-relaxed font-medium">
            {currentFrame.narrative}
          </p>
        </div>

        {/* Progress Scrub Bar */}
        <div className="w-full bg-slate-200 h-1.5 cursor-pointer">
          <div
            className="bg-[#13519C] h-full transition-all duration-300"
            style={{ width: `${((currentFrameIndex + 1) / Math.max(1, frames.length)) * 100}%` }}
          />
        </div>

        {/* Playback Controls */}
        <div className="p-4 bg-white flex flex-wrap items-center justify-between gap-3 border-t border-slate-200">
          <div className="flex items-center gap-2">
            <button
              type="button"
              data-testid="btn-simulearn-restart"
              onClick={handleRestart}
              className="p-2 rounded-lg bg-slate-100 hover:bg-slate-200 text-slate-700 transition-colors cursor-pointer"
              title="Restart"
            >
              ↺
            </button>
            <button
              type="button"
              data-testid="btn-simulearn-prev"
              onClick={handlePrev}
              disabled={currentFrameIndex === 0}
              className="px-2.5 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 disabled:opacity-40 disabled:cursor-not-allowed text-slate-800 text-xs font-semibold transition-colors cursor-pointer flex items-center gap-1"
              title="Previous Step"
            >
              ⏮ Prev Step
            </button>
            <button
              type="button"
              data-testid="btn-simulearn-play-pause"
              onClick={() => setIsPlaying(!isPlaying)}
              className="px-4 py-2 rounded-lg bg-[#13519C] hover:bg-[#0f4280] text-white font-semibold text-xs transition-colors flex items-center gap-1.5 shadow-2xs cursor-pointer"
            >
              {isPlaying ? '⏸ Pause' : '▶ Auto-Play'}
            </button>
            <button
              type="button"
              data-testid="btn-simulearn-next"
              onClick={handleNext}
              disabled={isFinished}
              className="px-2.5 py-2 rounded-lg bg-slate-100 hover:bg-slate-200 disabled:opacity-40 disabled:cursor-not-allowed text-slate-800 text-xs font-semibold transition-colors cursor-pointer flex items-center gap-1"
              title="Next Step"
            >
              Next Step ⏭
            </button>
          </div>

          <div className="flex items-center gap-2">
            <div className="flex items-center bg-slate-100 rounded-lg p-0.5 border border-slate-200 text-[11px]">
              {[0.5, 1, 1.5, 2].map((speed) => (
                <button
                  key={speed}
                  type="button"
                  onClick={() => setPlaybackSpeed(speed)}
                  className={`px-2 py-1 rounded transition-colors cursor-pointer ${
                    playbackSpeed === speed
                      ? 'bg-white text-[#13519C] font-bold shadow-2xs'
                      : 'text-slate-500 hover:text-slate-800'
                  }`}
                >
                  {speed}x
                </button>
              ))}
            </div>

            <button
              type="button"
              data-testid="btn-simulearn-complete"
              onClick={() => {
                if (onComplete) onComplete();
                if (onClose) onClose();
              }}
              className="px-4 py-2 rounded-lg bg-emerald-600 hover:bg-emerald-700 text-white text-xs transition-colors shadow-2xs cursor-pointer font-bold"
            >
              Try Question Now →
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
