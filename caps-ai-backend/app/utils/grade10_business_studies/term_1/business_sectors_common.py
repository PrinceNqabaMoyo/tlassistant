"""Grade 10 Business Studies Term 1 Topic 5: Business Sectors.
Common Utilities, Formatters, Vector 2D SVG Spec Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple


def rand_fmt(val: float | int) -> str:
    """Formats monetary amounts with standard South African format (e.g. R50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        formatted = f"{int(abs_val):,}".replace(",", " ")
        return f"{sign}R{formatted}"
    formatted = f"{abs_val:,.2f}".replace(",", " ").replace(".", ",")
    return f"{sign}R{formatted}"


def num_fmt(val: float | int) -> str:
    """Formats raw numbers with space grouping (e.g. 50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        return f"{sign}{int(abs_val):,}".replace(",", " ")
    return f"{sign}{abs_val:,.2f}".replace(",", " ").replace(".", ",")


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders
# ---------------------------------------------------------------------------

def build_three_sectors_flow_svg(
    company_name: str,
    primary_name: str,
    secondary_name: str,
    tertiary_name: str,
    seed: int,
) -> str:
    """Draws a horizontal 3-tier economic production chain: Primary -> Secondary -> Tertiary."""
    palette = [
        {"p_bg": "#ECFDF5", "p_b": "#10B981", "p_t": "#047857", "s_bg": "#EFF6FF", "s_b": "#3B82F6", "s_t": "#1D4ED8", "t_bg": "#FEFCE8", "t_b": "#EAB308", "t_t": "#854D0E"},
        {"p_bg": "#F0FDF4", "p_b": "#16A34A", "p_t": "#15803D", "s_bg": "#F0F9FF", "s_b": "#0284C7", "s_t": "#0369A1", "t_bg": "#FFFBEB", "t_b": "#F59E0B", "t_t": "#92400E"},
    ]
    pal = palette[seed % len(palette)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
    <marker id="flowarrow" markerWidth="9" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="0 0, 9 3, 0 6" fill="#2563EB"/>
    </marker>
    <marker id="backarrow" markerWidth="9" markerHeight="6" refX="8" refY="3" orient="auto">
      <polygon points="9 0, 0 3, 9 6" fill="#64748B"/>
    </marker>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Three Business Sectors Economic Chain</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#059669">PRODUCTION CHAIN</text>

  <!-- Node 1: Primary Sector -->
  <rect x="35" y="80" width="200" height="160" rx="8" fill="{pal['p_bg']}" stroke="{pal['p_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="35" y="80" width="200" height="30" rx="8" fill="{pal['p_b']}"/>
  <text x="135" y="101" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">1. PRIMARY SECTOR</text>
  <text x="135" y="132" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="{pal['p_t']}">{primary_name}</text>
  <text x="135" y="155" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Extraction &amp; cultivation</text>
  <text x="135" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Agriculture, mining, forestry</text>
  <text x="135" y="189" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Supplies raw materials</text>
  <rect x="45" y="206" width="180" height="22" rx="4" fill="#FFFFFF" stroke="{pal['p_b']}"/>
  <text x="135" y="221" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="{pal['p_t']}">Raw Material Inputs</text>

  <!-- Forward Arrow 1 -->
  <line x1="237" y1="150" x2="267" y2="150" stroke="#2563EB" stroke-width="2.5" marker-end="url(#flowarrow)"/>

  <!-- Node 2: Secondary Sector -->
  <rect x="270" y="80" width="200" height="160" rx="8" fill="{pal['s_bg']}" stroke="{pal['s_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="270" y="80" width="200" height="30" rx="8" fill="{pal['s_b']}"/>
  <text x="370" y="101" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">2. SECONDARY SECTOR</text>
  <text x="370" y="132" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="{pal['s_t']}">{secondary_name}</text>
  <text x="370" y="155" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Manufacturing &amp; processing</text>
  <text x="370" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Factories, construction, energy</text>
  <text x="370" y="189" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Creates finished goods</text>
  <rect x="280" y="206" width="180" height="22" rx="4" fill="#FFFFFF" stroke="{pal['s_b']}"/>
  <text x="370" y="221" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="{pal['s_t']}">Manufacturing Stage</text>

  <!-- Forward Arrow 2 -->
  <line x1="472" y1="150" x2="502" y2="150" stroke="#2563EB" stroke-width="2.5" marker-end="url(#flowarrow)"/>

  <!-- Node 3: Tertiary Sector -->
  <rect x="505" y="80" width="200" height="160" rx="8" fill="{pal['t_bg']}" stroke="{pal['t_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="505" y="80" width="200" height="30" rx="8" fill="{pal['t_b']}"/>
  <text x="605" y="101" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">3. TERTIARY SECTOR</text>
  <text x="605" y="132" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="{pal['t_t']}">{tertiary_name}</text>
  <text x="605" y="155" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Commercial service industry</text>
  <text x="605" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Retail, banking, transport</text>
  <text x="605" y="189" font-family="system-ui, -apple-system, sans-serif" font-size="10" text-anchor="middle" fill="#475569">• Sells to end-consumers</text>
  <rect x="515" y="206" width="180" height="22" rx="4" fill="#FFFFFF" stroke="{pal['t_b']}"/>
  <text x="605" y="221" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="{pal['t_t']}">Services &amp; Distribution</text>

  <!-- Non-Linear Backward Linkage Curved Arc -->
  <path d="M 505 180 Q 370 260 235 180" fill="none" stroke="#64748B" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#backarrow)"/>
  <text x="370" y="260" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="#475569">Non-Linear Interdependence: Tertiary Services (Transport/Insurance) &amp; Secondary Tools Support Primary Sector</text>

  <!-- Footer Banner -->
  <rect x="35" y="280" width="670" height="52" rx="6" fill="#F1F5F9" stroke="#E2E8F0"/>
  <text x="50" y="302" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#0F172A">Economic Sectors Interdependence Principle:</text>
  <text x="50" y="322" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#475569">The sectors work together to create an economic chain of production; each sector relies on inputs and services from the other two.</text>
</svg>"""


def build_formal_vs_informal_matrix_svg(
    company_name: str,
    formal_enterprise: str,
    informal_enterprise: str,
    seed: int,
) -> str:
    """Draws a side-by-side comparative matrix between Formal and Informal sectors."""
    palette = [
        {"f_bg": "#EFF6FF", "f_b": "#2563EB", "f_h": "#1E40AF", "i_bg": "#FFFBEB", "i_b": "#D97706", "i_h": "#B45309"},
        {"f_bg": "#F0FDF4", "f_b": "#16A34A", "f_h": "#15803D", "i_bg": "#FEF2F2", "i_b": "#DC2626", "i_h": "#B91C1C"},
    ]
    pal = palette[seed % len(palette)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Formal vs Informal Sector Comparison</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#2563EB">DUAL ECONOMY</text>

  <!-- Column 1: Formal Sector -->
  <rect x="35" y="70" width="325" height="235" rx="8" fill="{pal['f_bg']}" stroke="{pal['f_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="35" y="70" width="325" height="32" rx="8" fill="{pal['f_h']}"/>
  <text x="197" y="92" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="bold" text-anchor="middle" fill="#FFFFFF">FORMAL SECTOR</text>

  <text x="50" y="125" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="{pal['f_h']}">Enterprise: {formal_enterprise}</text>
  <text x="50" y="148" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✓ <tspan font-weight="bold">Registration:</tspan> Registered with CIPC</text>
  <text x="50" y="170" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✓ <tspan font-weight="bold">Taxation:</tspan> Pays company tax to SARS</text>
  <text x="50" y="192" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✓ <tspan font-weight="bold">Labour Protection:</tspan> BCEA, COIDA, UIF enforced</text>
  <text x="50" y="214" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✓ <tspan font-weight="bold">Working Conditions:</tspan> Regular weekly/monthly pay</text>
  <text x="50" y="236" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✓ <tspan font-weight="bold">Economic Output:</tspan> Included in official GDP statistics</text>
  <text x="50" y="258" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✓ <tspan font-weight="bold">Scale:</tspan> Small, medium, and large corporations</text>
  <rect x="50" y="272" width="295" height="22" rx="4" fill="#FFFFFF" stroke="{pal['f_b']}"/>
  <text x="197" y="287" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="{pal['f_h']}">Regulated, monitored, and taxed</text>

  <!-- Column 2: Informal Sector -->
  <rect x="380" y="70" width="325" height="235" rx="8" fill="{pal['i_bg']}" stroke="{pal['i_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="380" y="70" width="325" height="32" rx="8" fill="{pal['i_h']}"/>
  <text x="542" y="92" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="bold" text-anchor="middle" fill="#FFFFFF">INFORMAL SECTOR</text>

  <text x="395" y="125" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="{pal['i_h']}">Enterprise: {informal_enterprise}</text>
  <text x="395" y="148" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✗ <tspan font-weight="bold">Registration:</tspan> Unregistered with CIPC</text>
  <text x="395" y="170" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✗ <tspan font-weight="bold">Taxation:</tspan> Does not pay profit tax to SARS</text>
  <text x="395" y="192" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✗ <tspan font-weight="bold">Labour Protection:</tspan> No BCEA/UIF benefits</text>
  <text x="395" y="214" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">✗ <tspan font-weight="bold">Working Conditions:</tspan> Long hours, irregular earnings</text>
  <text x="395" y="236" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">★ <tspan font-weight="bold">Economic Role:</tspan> Livelihoods &amp; poverty alleviation</text>
  <text x="395" y="258" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">★ <tspan font-weight="bold">Scale:</tspan> Spaza shops, street vendors, home services</text>
  <rect x="395" y="272" width="295" height="22" rx="4" fill="#FFFFFF" stroke="{pal['i_b']}"/>
  <text x="542" y="287" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" text-anchor="middle" fill="{pal['i_h']}">Vital grassroots survival &amp; entrepreneurship</text>

  <!-- Footer Tagline -->
  <text x="370" y="335" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#64748B">The informal sector provides vital livelihoods for over 2.9 million South Africans, contributing to poverty reduction.</text>
</svg>"""


def build_public_vs_private_continuum_svg(
    company_name: str,
    state_enterprise: str,
    private_company: str,
    seed: int,
) -> str:
    """Draws South Africa's Mixed Economy continuum: Public Sector vs Private Sector vs PPPs."""
    palette = [
        {"pub_bg": "#EFF6FF", "pub_b": "#1D4ED8", "priv_bg": "#F0FDF4", "priv_b": "#15803D", "ppp_bg": "#FAF5FF", "ppp_b": "#7C3AED"},
        {"pub_bg": "#F0F9FF", "pub_b": "#0369A1", "priv_bg": "#ECFDF5", "priv_b": "#047857", "ppp_bg": "#FDF2F8", "ppp_b": "#BE185D"},
    ]
    pal = palette[seed % len(palette)]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 370" width="100%" height="100%">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <rect width="740" height="370" fill="#F8FAFC" rx="10"/>
  <rect x="15" y="15" width="710" height="340" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="8" filter="url(#shadow)"/>

  <!-- Header -->
  <rect x="15" y="15" width="710" height="42" fill="#F1F5F9" rx="8"/>
  <text x="35" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{company_name} — Mixed Economy: Public vs Private Sectors</text>
  <text x="705" y="41" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#7C3AED">DUAL OWNERSHIP</text>

  <!-- Left: Public Sector -->
  <rect x="35" y="75" width="220" height="225" rx="8" fill="{pal['pub_bg']}" stroke="{pal['pub_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="35" y="75" width="220" height="32" rx="8" fill="{pal['pub_b']}"/>
  <text x="145" y="96" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">PUBLIC SECTOR</text>

  <text x="45" y="125" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="{pal['pub_b']}">SOE / Parastatal: {state_enterprise}</text>
  <text x="45" y="150" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Owner:</tspan> Government (State)</text>
  <text x="45" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Primary Aim:</tspan> Public welfare &amp; goods</text>
  <text x="45" y="194" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Funding:</tspan> State budgets &amp; taxes</text>
  <text x="45" y="216" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Mandate:</tspan> Basic infrastructure</text>
  <text x="45" y="238" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Examples:</tspan> Eskom, Transnet, SAA</text>
  <rect x="45" y="260" width="200" height="26" rx="4" fill="#FFFFFF" stroke="{pal['pub_b']}"/>
  <text x="145" y="277" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="{pal['pub_b']}">Service delivery &amp; equality</text>

  <!-- Center Bridge: Public-Private Partnerships (PPP) -->
  <rect x="270" y="105" width="200" height="165" rx="8" fill="{pal['ppp_bg']}" stroke="{pal['ppp_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="270" y="105" width="200" height="28" rx="8" fill="{pal['ppp_b']}"/>
  <text x="370" y="124" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#FFFFFF">COLLABORATION: PPP</text>
  <text x="370" y="152" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" text-anchor="middle" fill="{pal['ppp_b']}">Public-Private Partnership</text>
  <text x="370" y="174" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#334155">• Private finance &amp; skills</text>
  <text x="370" y="192" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#334155">• Public assets &amp; services</text>
  <text x="370" y="210" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" text-anchor="middle" fill="#334155">• Toll roads, hospitals, energy</text>
  <rect x="280" y="230" width="180" height="26" rx="4" fill="#FFFFFF" stroke="{pal['ppp_b']}"/>
  <text x="370" y="247" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="{pal['ppp_b']}">Shared risk &amp; efficiency</text>

  <!-- Right: Private Sector -->
  <rect x="485" y="75" width="220" height="225" rx="8" fill="{pal['priv_bg']}" stroke="{pal['priv_b']}" stroke-width="1.5" filter="url(#shadow)"/>
  <rect x="485" y="75" width="220" height="32" rx="8" fill="{pal['priv_b']}"/>
  <text x="595" y="96" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#FFFFFF">PRIVATE SECTOR</text>

  <text x="495" y="125" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="{pal['priv_b']}">Enterprise: {private_company}</text>
  <text x="495" y="150" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Owner:</tspan> Private individuals</text>
  <text x="495" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Primary Aim:</tspan> Generate profit</text>
  <text x="495" y="194" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Funding:</tspan> Owner equity &amp; bank debt</text>
  <text x="495" y="216" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Forms:</tspan> Sole trader, CC, (Pty) Ltd</text>
  <text x="495" y="238" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">• <tspan font-weight="bold">Contribution:</tspan> Innovation &amp; choice</text>
  <rect x="495" y="260" width="200" height="26" rx="4" fill="#FFFFFF" stroke="{pal['priv_b']}"/>
  <text x="595" y="277" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" text-anchor="middle" fill="{pal['priv_b']}">Wealth creation &amp; market choice</text>

  <!-- Footer Tagline -->
  <text x="370" y="335" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#64748B">In South Africa's mixed economy, the public and private sectors complement each other to drive national growth.</text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_business_sectors_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "flow",
    flow_vals: Optional[Tuple[str, str, str, str]] = None,
    matrix_vals: Optional[Tuple[str, str, str]] = None,
    continuum_vals: Optional[Tuple[str, str, str]] = None,
    misconception_tags: Optional[List[str]] = None,
    marks: int = 4,
    difficulty: str = "medium",
    mode: str = "compound",
) -> Dict[str, Any]:
    """Factory creating fully-compliant 6-pillar question payload with dynamic vector SVG diagram."""
    rng = random.Random(seed)
    shuffled_options = list(distractors[:3])
    shuffled_options.append(correct)
    rng.shuffle(shuffled_options)
    correct_idx = shuffled_options.index(correct)

    if diagram_type == "matrix" and matrix_vals is not None:
        svg_content = build_formal_vs_informal_matrix_svg(matrix_vals[0], matrix_vals[1], matrix_vals[2], seed)
    elif diagram_type == "continuum" and continuum_vals is not None:
        svg_content = build_public_vs_private_continuum_svg(continuum_vals[0], continuum_vals[1], continuum_vals[2], seed)
    elif flow_vals is not None:
        svg_content = build_three_sectors_flow_svg(flow_vals[0], flow_vals[1], flow_vals[2], flow_vals[3], seed)
    else:
        svg_content = build_three_sectors_flow_svg(
            "AgriFood Holdings Ltd",
            "Wheat Farming Estate",
            "Sasko Commercial Flour Mill",
            "Shoprite Supermarket Distribution",
            seed,
        )

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Business sectors",
        "grade": "10",
        "subject": "Business Studies",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "difficulty": difficulty,
        "mode": mode,
        "title": title,
        "question_text": prompt,
        "options": shuffled_options,
        "correct_answer": correct,
        "correct_option_index": correct_idx,
        "solution_steps": steps_text,
        "marking_schema": {
            "type": "rubric_concept_matching",
            "marks_allocated": marks,
            "distribution": [
                {"step": "Identification of business sector principles & definitions", "marks": 2},
                {"step": "Application of sector classification, economic linkages, or formality analysis", "marks": 2},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"business_sectors_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["business_sectors_classification"],
        "business_studies_format": {
            "modality": "rubric_concept_matching",
            "requires_sector_flow": (diagram_type == "flow"),
            "requires_case_quote": True,
        },
    }
