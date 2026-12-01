"""Shared Memo Contract Normalizer (Rule GP-4 compliant).

Enforces the canonical memorandum contract across all subjects and grades:
  1. MCQ: Starts with letter option and bold answer: `(A) **Option text** [marks]`
  2. Multi-part: Distinctly separated parts: `(a) **answer** [marks]`, `(b) **answer** [marks]`
  3. Single-part: `**answer** [marks]` followed by step-by-step working.
  4. Cell-by-cell derivations for tabular/journal questions.
"""
import re
from typing import Any, Dict, List, Optional

PART_SPLIT_RX = re.compile(r'(?mi)^\s*(?:\(?([a-z0-9])\)|\b([a-z0-9])\.)\s+')


def _extract_mcq_letter(q: Dict[str, Any]) -> str:
    """Returns 'A', 'B', 'C', 'D' if identifiable, else 'A'."""
    options = q.get("options") or []
    c_idx = q.get("correct_index")
    if isinstance(c_idx, int) and 0 <= c_idx < len(options):
        return chr(65 + c_idx)
    c_ans = str(q.get("correct_answer") or "").strip()
    if c_ans and options:
        for idx, opt in enumerate(options):
            if str(opt).strip().lower() == c_ans.lower():
                return chr(65 + idx)
            m = re.match(r'^([A-D])\s*[\).]\s*(.*)', str(opt), re.I)
            if m and (m.group(1).upper() == c_ans.upper() or m.group(2).strip().lower() == c_ans.lower()):
                return m.group(1).upper()
    m = re.match(r'^([A-D])\s*[\).]\s*', c_ans, re.I)
    if m:
        return m.group(1).upper()
    return "A"


def _clean_str(s: Any) -> str:
    if s is None:
        return ""
    if isinstance(s, (list, tuple)):
        val = "\n".join(str(x) for x in s if x is not None).strip()
    else:
        val = str(s).strip()
    val = re.sub(r'SS\s*\\?\[\s*[MA]\s*\\?\]', '', val).strip()
    return val


def _build_completed_markdown_table(q: Dict[str, Any]) -> str:
    """Reconstructs a complete Markdown table for any tabular/journal/ledger question
    by combining prefilled cells from `rows` and expected answers from `correct_map`.
    Required cells are rendered in **bold** so the memorandum displays the full
    completed accounting table.
    """
    table_schema = q.get("table_schema") if isinstance(q.get("table_schema"), dict) else None
    journal = q.get("journal") if isinstance(q.get("journal"), dict) else None

    headers = (
        q.get("headers")
        or (table_schema.get("headers") if table_schema else None)
        or (table_schema.get("columns") if table_schema else None)
        or (journal.get("headers") if journal else None)
    )
    rows = (
        q.get("rows")
        or (table_schema.get("rows") if table_schema else None)
        or (journal.get("rows") if journal else None)
    )
    correct_map = q.get("correct_map") if isinstance(q.get("correct_map"), dict) else {}
    if not correct_map and isinstance(q.get("correct_answer"), dict):
        correct_map = q["correct_answer"]

    if not isinstance(rows, list) or not rows:
        return ""

    # Determine column count
    col_count = 0
    if isinstance(headers, list) and headers:
        col_count = len(headers)
    else:
        for r in rows:
            if isinstance(r, list):
                col_count = max(col_count, len(r))
    if col_count == 0:
        return ""

    if not isinstance(headers, list) or not headers:
        headers = [f"Col {i + 1}" for i in range(col_count)]
    else:
        headers = [str(h if h is not None else "").replace("|", "/").replace("\n", " ").strip() or "Details" for h in headers]
        if len(headers) < col_count:
            headers.extend([f"Col {i + 1}" for i in range(len(headers), col_count)])

    md_lines = [
        "| " + " | ".join(headers[:col_count]) + " |",
        "| " + " | ".join(["---"] * col_count) + " |",
    ]

    for r_idx, row in enumerate(rows):
        if not isinstance(row, list):
            continue
        row_cells: List[str] = []
        for c_idx in range(col_count):
            cell = row[c_idx] if c_idx < len(row) else ""
            val_str = ""
            is_editable = False
            if isinstance(cell, dict):
                cid = str(cell.get("cell_id") or cell.get("coordinate") or f"r{r_idx}_c{c_idx}")
                is_editable = bool(cell.get("editable")) or cell.get("type") in ("required", "input") or (cid in correct_map)
                exp_val = (
                    correct_map.get(cid)
                    or correct_map.get(f"t0_r{r_idx}_c{c_idx}")
                    or correct_map.get(f"r{r_idx}_c{c_idx}")
                    or cell.get("expected")
                    or cell.get("value")
                )
                val_str = str(exp_val if exp_val is not None else "").strip()
            else:
                exp_val = (
                    correct_map.get(f"t0_r{r_idx}_c{c_idx}")
                    or correct_map.get(f"r{r_idx}_c{c_idx}")
                )
                if exp_val is not None:
                    val_str = str(exp_val).strip()
                    is_editable = True
                else:
                    val_str = str(cell if cell is not None else "").strip()

            val_str = val_str.replace("|", "/").replace("\n", " ")
            if is_editable and val_str:
                val_str = f"**{val_str}**"
            row_cells.append(val_str)
        md_lines.append("| " + " | ".join(row_cells) + " |")

    return "\n".join(md_lines)


def _human_cell_label(cid: str, q: Dict[str, Any]) -> str:
    """Resolves a raw coordinate like `r0_c2` or `t0_r1_c3` into a human-readable column/row label."""
    table_schema = q.get("table_schema") if isinstance(q.get("table_schema"), dict) else {}
    journal = q.get("journal") if isinstance(q.get("journal"), dict) else {}
    headers = (
        q.get("headers")
        or table_schema.get("headers")
        or table_schema.get("columns")
        or journal.get("headers")
        or []
    )
    rows = q.get("rows") or table_schema.get("rows") or journal.get("rows") or []

    m = re.search(r"r(\d+)_c(\d+)", str(cid or ""))
    if m:
        r_idx, c_idx = int(m.group(1)), int(m.group(2))
        col_name = (
            str(headers[c_idx]).strip()
            if isinstance(headers, list) and c_idx < len(headers) and str(headers[c_idx]).strip()
            else f"Column {c_idx + 1}"
        )
        row_label = f"Row {r_idx + 1}"
        if isinstance(rows, list) and r_idx < len(rows) and isinstance(rows[r_idx], list):
            for probe_c in (0, 2, 1):
                if probe_c != c_idx and probe_c < len(rows[r_idx]):
                    cell_obj = rows[r_idx][probe_c]
                    raw_v = cell_obj.get("value") if isinstance(cell_obj, dict) else cell_obj
                    s_v = str(raw_v or "").strip()
                    if s_v and len(s_v) <= 42:
                        row_label = s_v
                        break
        return f"{row_label} — {col_name}"

    cleaned = re.sub(r"^title_", "", str(cid or "")).replace("_", " ").strip()
    return cleaned.title() if cleaned else "Entry"


def normalize_memo(q: Dict[str, Any]) -> str:
    """Normalizes the question's memorandum to strictly comply with the GP-4 contract."""
    if not isinstance(q, dict):
        return ""

    marks = int(q.get("marks") or 2)
    prompt = _clean_str(q.get("prompt") or q.get("question") or "")
    existing_ws = _clean_str(q.get("worked_solution") or q.get("canonical_solution") or q.get("explanation") or "")
    raw_sample = _clean_str(q.get("sample_answer") or q.get("correct_answer") or "")
    options = q.get("options")

    # -------------------------------------------------------------
    # 1. Multiple Choice Questions
    # -------------------------------------------------------------
    if options and isinstance(options, list) and len(options) >= 2:
        letter = _extract_mcq_letter(q)
        c_ans = raw_sample
        if not c_ans:
            c_idx = q.get("correct_index")
            if isinstance(c_idx, int) and 0 <= c_idx < len(options):
                c_ans = str(options[c_idx])
        c_ans = re.sub(r'^[A-D]\s*[\).]\s*', '', c_ans).strip()
        c_ans = " ".join(ln.strip() for ln in c_ans.splitlines() if ln.strip())
        mark_tag = f"[{marks} mark{'s' if marks != 1 else ''}]"
        header = f"({letter}) **{c_ans}** {mark_tag}"

        working = existing_ws
        if working.startswith(header):
            return working
        working = re.sub(r'^(?:Correct\s+Answer|Answer|Option)\s*:\s*.*?\n+', '', working, flags=re.I).strip()
        if working and working.lower() != c_ans.lower():
            return f"{header}\n\n**Explanation / Working:**\n{working}"
        return header

    # -------------------------------------------------------------
    # 2. Accounting / Tabular Journals & Statements (4-Layer Official Memorandum)
    # -------------------------------------------------------------
    md_table = _build_completed_markdown_table(q)
    journal_obj = q.get("journal") if isinstance(q.get("journal"), dict) else {}
    correct_map = q.get("correct_map") or journal_obj.get("correct_map")
    cell_marks = q.get("cell_marks") or journal_obj.get("cell_marks") or {}
    cell_hints = q.get("cell_hints") or journal_obj.get("cell_hints") or {}

    if md_table:
        mark_tag = f"[{marks} mark{'s' if marks != 1 else ''}]"
        if existing_ws and (
            "Official Marking Memorandum & Completed Table" in existing_ws
            or "Memorandum & Worked Solution" in existing_ws
        ):
            return existing_ws

        table_header = f"**Official Marking Memorandum & Completed Table** {mark_tag}"
        rule_text = ""
        hints_obj = q.get("hints") if isinstance(q.get("hints"), dict) else {}
        t1 = _clean_str(hints_obj.get("tier_1") or hints_obj.get("tier1") or "")
        t2 = _clean_str(hints_obj.get("tier_2") or hints_obj.get("tier2") or "")
        if t1 or t2:
            rule_text = " ".join(x for x in (t1, t2) if x)

        derivation_map = (
            q.get("derivation_map")
            or journal_obj.get("derivation_map")
            or q.get("cell_workings")
            or journal_obj.get("cell_workings")
            or {}
        )
        calc_lines: List[str] = []
        source_hints = derivation_map if (isinstance(derivation_map, dict) and derivation_map) else cell_hints
        if isinstance(source_hints, dict) and source_hints:
            for cid, ch in list(source_hints.items())[:8]:
                if str(cid).startswith("title_"):
                    continue
                lbl = _human_cell_label(str(cid), q)
                cm = int(cell_marks.get(cid, 1)) if isinstance(cell_marks, dict) else 1
                tick = "✓✓" if cm >= 2 else "✓"
                badge = "[1M + 1A]" if cm >= 2 else "[1A]"
                clean_ch = re.sub(r"\(r\d+_c\d+\)|\br\d+_c\d+\b", "", _clean_str(ch)).strip()
                calc_lines.append(f"- **{lbl}:** {clean_ch} {tick} {badge}")
        elif isinstance(correct_map, dict) and correct_map:
            for cid, val in list(correct_map.items())[:8]:
                if str(cid).startswith("title_"):
                    continue
                lbl = _human_cell_label(str(cid), q)
                cm = int(cell_marks.get(cid, 1)) if isinstance(cell_marks, dict) else 1
                tick = "✓✓" if cm >= 2 else "✓"
                badge = "[1M + 1A]" if cm >= 2 else "[1A]"
                calc_lines.append(f"- **{lbl}:** **{val}** {tick} {badge}")

        sections_out = [table_header]
        if rule_text:
            sections_out.append(f"**Accounting Principle & Double-Entry Rule:**\n{rule_text}")

        clean_existing = re.sub(r"\(r\d+_c\d+\)|\br\d+_c\d+\b", "", existing_ws).strip() if existing_ws else ""
        has_inline_md_table = bool(re.search(r"\|\s*:?-{3,}:?\s*\|", clean_existing))
        if clean_existing and not has_inline_md_table:
            sections_out.append(f"**Step-by-Step Working & Calculations:**\n{clean_existing}")
        elif calc_lines:
            sections_out.append("**Step-by-Step Working & Calculations:**\n" + "\n".join(calc_lines))

        sections_out.append(f"**Completed Official Stationery Table:**\n\n{md_table}")
        return "\n\n".join(sections_out)

    if isinstance(correct_map, dict) and correct_map:
        entries = []
        part_idx = 0
        for k, v in correct_map.items():
            if str(k).startswith("title_") or not str(v).strip():
                continue
            part_letter = chr(97 + (part_idx % 26))
            lbl = _human_cell_label(str(k), q)
            entries.append(f"({part_letter}) **{lbl}: {v}** [1A]")
            part_idx += 1
        if entries:
            header = "\n".join(entries[:12])
            if existing_ws and "Completed Accounting" not in existing_ws:
                clean_existing = re.sub(r"\(r\d+_c\d+\)|\br\d+_c\d+\b", "", existing_ws).strip()
                return f"{header}\n\n**Journal Derivations & Ledger Rules:**\n{clean_existing}"
            return header

    # -------------------------------------------------------------
    # 3. Multi-part Questions (prompt or ws has (a), (b) or 1., 2. or Step 1, Step 2)
    # -------------------------------------------------------------
    step_splits = re.split(r'(?mi)^\s*(?:Step\s*(\d+)[:.]|(?:\(?([a-z0-9])\)|\b([a-z0-9])\.)\s+)', existing_ws)
    # If existing_ws has step/part headers
    step_matches = list(re.finditer(r'(?mi)^\s*(?:Step\s*(\d+)[:.]|(?:\(?([a-z0-9])\)|\b([a-z0-9])\.)\s+)', existing_ws))
    if len(step_matches) >= 2:
        parts_out = []
        for i, m in enumerate(step_matches):
            label = chr(97 + i)
            start_pos = m.end()
            end_pos = step_matches[i+1].start() if i+1 < len(step_matches) else len(existing_ws)
            body = existing_ws[start_pos:end_pos].strip()
            # First line of body is the target answer/summary
            lines = [l.strip() for l in body.splitlines() if l.strip()]
            first_line = lines[0] if lines else "Refer to solution steps"
            first_line = re.sub(r'\s*\[\s*\d+\s*marks?\s*\]', '', first_line, flags=re.I).strip()
            first_line = re.sub(r'^\*\*|\*\*$', '', first_line).strip()
            rest_body = "\n".join(lines[1:]) if len(lines) > 1 else ""
            part_str = f"({label}) **{first_line}** [1 mark]"
            if rest_body:
                part_str += f"\n{rest_body}"
            parts_out.append(part_str)
        return "\n\n".join(parts_out)

    # -------------------------------------------------------------
    # 4. Standard Single-Part Calculation / Answer
    # -------------------------------------------------------------
    best_ans = raw_sample
    if not best_ans and existing_ws:
        best_ans = existing_ws.splitlines()[0].strip()
    if not best_ans:
        best_ans = "Refer to step-by-step solution"

    # Ensure best_ans is a single clean line for the bold header
    clean_lines = [l.strip() for l in best_ans.splitlines() if l.strip()]
    first_ans_line = clean_lines[0] if clean_lines else "Refer to solution"
    first_ans_line = re.sub(r'^\*\*(.*?)\*\*$', r'\1', first_ans_line).strip()

    mark_tag = f"[{marks} mark{'s' if marks != 1 else ''}]"
    best_ans_formatted = f"**{first_ans_line}** {mark_tag}"

    if existing_ws and existing_ws != first_ans_line:
        clean_ws = existing_ws
        if clean_ws.startswith(first_ans_line):
            clean_ws = clean_ws[len(first_ans_line):].strip()
        if clean_ws:
            return f"{best_ans_formatted}\n\n**Step-by-Step Working:**\n{clean_ws}"

    return best_ans_formatted
