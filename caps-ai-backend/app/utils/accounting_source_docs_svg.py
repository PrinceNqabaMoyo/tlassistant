"""Deterministic 2D South African Accounting Source Document & Financial Extract SVG Builder.

Renders authentic, seed-varied examination source documents and named financial statement
extracts (Tax Invoices, Cash Register Rolls, Bank Statement Extracts, Payslip Advices,
Stock Count Cards, Trial Balance Extracts & Named Financial Statement Extracts).

Strict Stage D6 & Curriculum Authenticity Compliance:
  - Explicit `viewBox="0 0 600 <height>"`
  - >= 12 SVG vector primitives (`<rect>`, `<line>`, `<path>`, `<circle>`, `<text>`)
  - Named curriculum line-item labels (zero 'Source Extract Figure 1' or raw 'AFS EXTRACT')
  - Zero Answer Leak: prints ONLY given source figures already stated in the prompt;
    computed target cell values in `correct_map` are never rendered inside `<svg>`.
"""
from __future__ import annotations

import html
from typing import Dict, List, Tuple


def _esc(val: str) -> str:
    return html.escape(str(val or ""))


def build_source_document_svg(
    *,
    doc_type: str,
    biz_name: str,
    doc_ref: str,
    date_label: str,
    subtitle: str,
    given_lines: List[Tuple[str, str]],
    footnote: str = "",
) -> Dict[str, str]:
    """Render an archival-paper South African accounting source document or named financial extract SVG."""
    header_fill = "#13519C" if "INVOICE" in doc_type.upper() or "STATEMENT" in doc_type.upper() or "EXTRACT" in doc_type.upper() else "#1E293B"
    accent_fill = "#D97706"
    rows_y_start = 104
    row_step = 24
    visible_lines = given_lines[:6]
    height = max(250, rows_y_start + len(visible_lines) * row_step + 56)

    line_svg_parts: List[str] = []
    for idx, (lbl, val) in enumerate(visible_lines):
        ry = rows_y_start + idx * row_step
        stripe = "#F8FAFC" if idx % 2 == 0 else "#FFFFFF"
        line_svg_parts.append(
            f'<rect x="36" y="{ry - 15}" width="528" height="22" rx="3" fill="{stripe}" />'
            f'<text x="48" y="{ry}" font-family="system-ui, sans-serif" font-size="11.5" fill="#334155">{_esc(lbl)}</text>'
            f'<text x="552" y="{ry}" text-anchor="end" font-family="monospace" font-weight="700" font-size="11.5" fill="#0F172A">{_esc(val)}</text>'
        )

    foot_y = height - 22
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 {height}" class="source-doc-stimulus">'
        f'<rect x="16" y="12" width="568" height="{height - 24}" rx="10" fill="#FAF8F3" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="16" y="12" width="568" height="52" rx="10" fill="{header_fill}" />'
        f'<rect x="16" y="48" width="568" height="16" fill="{header_fill}" />'
        f'<circle cx="40" cy="38" r="9" fill="{accent_fill}" />'
        f'<path d="M36 38 L39 41 L45 35" stroke="#FFFFFF" stroke-width="2" fill="none" />'
        f'<text x="58" y="34" font-family="system-ui, sans-serif" font-size="13" font-weight="800" fill="#FFFFFF">{_esc(biz_name)}</text>'
        f'<text x="58" y="51" font-family="system-ui, sans-serif" font-size="10.5" fill="#DBEAFE">{_esc(subtitle)}</text>'
        f'<rect x="386" y="21" width="182" height="34" rx="6" fill="#0F172A" fill-opacity="0.35" stroke="#93C5FD" stroke-width="0.8" />'
        f'<text x="477" y="35" text-anchor="middle" font-family="monospace" font-size="9.5" font-weight="700" fill="#FDE68A">{_esc(doc_type)}</text>'
        f'<text x="477" y="48" text-anchor="middle" font-family="monospace" font-size="9.5" fill="#FFFFFF">{_esc(doc_ref)} · {_esc(date_label)}</text>'
        f'<line x1="36" y1="82" x2="564" y2="82" stroke="#CBD5E1" stroke-width="1" />'
        f'<text x="48" y="77" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#64748B">ACCOUNTING LINE ITEM / SOURCE DETAIL</text>'
        f'<text x="552" y="77" text-anchor="end" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#64748B">GIVEN AMOUNT / RATE</text>'
        + "".join(line_svg_parts)
        + f'<line x1="36" y1="{foot_y - 16}" x2="564" y2="{foot_y - 16}" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4 3" />'
        f'<text x="48" y="{foot_y}" font-family="system-ui, sans-serif" font-size="10" fill="#475569">{_esc(footnote or "Complete all unshaded accounting stationery cells below using the source information above.")}</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "type": "inline_svg",
        "diagram_role": "stimulus",
        "title": f"{doc_type} — {biz_name}",
        "svg": svg,
    }
