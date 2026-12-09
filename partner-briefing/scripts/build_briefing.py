#!/usr/bin/env python3
"""
Build the one-page partner briefing as a Word file from a JSON spec, then
check that the briefing body fits on one page.

Usage:
    python3 build_briefing.py briefing.json output.docx

The JSON spec (all text is plain; keep it short):
{
  "partner": "Example Org",
  "org": "ExNGO",   (your organization's short name; optional)
  "subtitle": "For: USDA agriculture opportunity, Zambia (ExNGO prime, Example Org sub)",
  "prepared": "2027-01-04",
  "prepared_for": "",   (optional; public facts only, never call details)
  "id_line": "HQ Lusaka, Zambia | No US EIN or UEI found | example.org",
  "sections": [
    {"heading": "Bottom line", "bullets": ["...", "..."]},
    {"heading": "Profile", "bullets": ["..."]},
    ...
  ],
  "sources": [
    {"n": 1, "label": "Gov", "text": "USAspending.gov recipient search, accessed 2027-01-04", "url": "https://..."},
    ...
  ]
}

Bullets may include source markers such as [1] or [3,4]. A bullet that starts
with "INTERNAL:" is shaded so readers see at a glance it must not be shared.

Optional page 2, "team_fit" (all of it is INTERNAL, so it may cite Internal
sources without the prefix):
  "team_fit": {
    "notice": "USDA agriculture opportunity FY2027 NOFO [6]"  (or "Funding notice not found"),
    "capabilities_date": "2026-10-01",
    "table": [["Dimension", "ExNGO", "Partner", "Complement or gap"],
              ["Sectors", "Nutrition, MEL [7]", "Health, nutrition [1]", "Complement: ..."], ...],
    "ideas": ["...", "..."],          (2 to 4; omit when no notice was found)
    "watch_outs": ["...", "..."]      (1 or 2)
  }

Before building, the script checks the spec and refuses to build (exit code 1,
"errors" in the printed JSON) if:
- a bullet cites a source labelled Internal but does not start with "INTERNAL:";
- a header line (subtitle, id_line, prepared_for) cites an Internal source
  (move call details or an emailed funding notice into the INTERNAL section);
- a bullet in "What we already know" (any heading containing "already know")
  does not start with "INTERNAL:";
- a bullet (outside "Questions for the call") has no source marker;
- a marker points to a source number that is not in the Sources list;
- a team-fit table cell (other than the Dimension column) has no source marker.
A team_fit with an empty table is allowed (no notice and no clear complement
or gap); then put the explanation, with markers, in "notice".
Fix the spec and rerun. Unused sources and unmarked questions are warnings.

After building, the script prints JSON with the page count of the body
(everything before the Sources page). body_pages must be 1. If it is 2, cut
words and rebuild; do not shrink the font below the defaults.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

BODY_PT = 11        # body text size; keep at 11 and cut words instead of shrinking
HEAD_PT = 12        # section headings
TITLE_PT = 15
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
GREY = RGBColor(0x55, 0x55, 0x55)


def shade(paragraph, hex_fill="FDECEA"):
    """Light background shading on a paragraph (used for INTERNAL items)."""
    ppr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    ppr.append(shd)


def bottom_border(paragraph):
    ppr = paragraph._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "1F3A5F")
    pbdr.append(bottom)
    ppr.append(pbdr)


def set_spacing(p, before=0, after=0, line=1.0):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line


def add_runs_with_markers(p, text, size):
    """Write text, rendering [n] source markers as small grey superscript-like runs."""
    parts = re.split(r"(\[[0-9, ]+\])", text)
    for part in parts:
        if not part:
            continue
        run = p.add_run(part)
        run.font.size = Pt(size if not re.fullmatch(r"\[[0-9, ]+\]", part) else size - 2)
        if re.fullmatch(r"\[[0-9, ]+\]", part):
            run.font.color.rgb = GREY


MARKER = re.compile(r"\[([0-9][0-9, ]*)\]")


def cited(text):
    """Return the set of source numbers cited in text, e.g. '[2,5]' -> {2, 5}."""
    nums = set()
    for m in MARKER.findall(text or ""):
        nums.update(int(x) for x in m.replace(" ", "").split(",") if x)
    return nums


def check_spec(spec):
    """Return (errors, warnings) for internal-source leaks and citation gaps."""
    errors, warnings = [], []
    sources = {int(s["n"]): s for s in spec.get("sources", [])}
    internal = {n for n, s in sources.items() if str(s.get("label", "")).strip().lower() == "internal"}
    used = set()
    for key in ("subtitle", "id_line", "prepared_for"):
        nums = cited(spec.get(key, ""))
        used |= nums
        if nums & internal:
            errors.append(f"Header line '{key}' cites Internal source(s) {sorted(nums & internal)}: "
                          "keep header lines public and move this fact into an INTERNAL bullet.")
        for n in nums - set(sources):
            errors.append(f"Header line '{key}' cites [{n}], which is not in the Sources list.")
    for sec in spec.get("sections", []):
        heading = sec.get("heading", "")
        is_internal_sec = "already know" in heading.lower()
        is_questions = heading.lower().startswith("questions")
        for b in sec.get("bullets", []):
            nums = cited(b)
            used |= nums
            short = (b[:70] + "...") if len(b) > 70 else b
            marked = b.strip().startswith("INTERNAL:")
            if nums & internal and not marked:
                errors.append(f"[{heading}] cites Internal source(s) {sorted(nums & internal)} but does not "
                              f"start with 'INTERNAL:': {short}")
            if is_internal_sec and not marked:
                errors.append(f"[{heading}] bullet must start with 'INTERNAL:': {short}")
            if not nums:
                (warnings if is_questions else errors).append(f"[{heading}] has no source marker: {short}")
            for n in nums - set(sources):
                errors.append(f"[{heading}] cites [{n}], which is not in the Sources list: {short}")
    tf = spec.get("team_fit")
    if tf:
        for row in tf.get("table", [])[1:]:
            for cell in row[1:]:
                nums = cited(cell); used |= nums
                if not nums:
                    short = (str(cell)[:50] + "...") if len(str(cell)) > 50 else str(cell)
                    errors.append(f"[Team fit table, row '{row[0]}'] cell has no source marker: {short}")
                for n in nums - set(sources):
                    errors.append(f"[Team fit table] cites [{n}], which is not in the Sources list.")
        for key in ("ideas", "watch_outs"):
            for b in tf.get(key, []):
                nums = cited(b); used |= nums
                short = (b[:70] + "...") if len(b) > 70 else b
                if not nums:
                    errors.append(f"[Team fit {key}] has no source marker: {short}")
                for n in nums - set(sources):
                    errors.append(f"[Team fit {key}] cites [{n}], which is not in the Sources list.")
        used |= cited(tf.get("notice", ""))
    for n in sorted(set(sources) - used):
        warnings.append(f"Source [{n}] is listed but never cited.")
    return errors, warnings


def build(spec, out_path):
    org = (spec.get("org") or "").strip()
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)   # US Letter
    for side in ("left_margin", "right_margin"):
        setattr(sec, side, Inches(0.75))
    sec.top_margin = Inches(0.6)
    sec.bottom_margin = Inches(0.6)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(BODY_PT)

    # Header block
    p = doc.add_paragraph()
    r = p.add_run(f"{spec['partner']}: partner briefing")
    r.bold = True
    r.font.size = Pt(TITLE_PT)
    r.font.color.rgb = NAVY
    set_spacing(p, 0, 0)

    for key in ("subtitle", "id_line"):
        if spec.get(key):
            p = doc.add_paragraph()
            r = p.add_run(spec[key])
            r.font.size = Pt(BODY_PT)
            set_spacing(p, 0, 0)

    p = doc.add_paragraph()
    meta = f"Prepared {spec.get('prepared', '')}"
    if spec.get("prepared_for"):
        meta += f" | {spec['prepared_for']}"
    meta += " | INTERNAL: do not share with the partner"
    r = p.add_run(meta)
    r.italic = True
    r.font.size = Pt(BODY_PT - 1)
    r.font.color.rgb = GREY
    set_spacing(p, 0, 4)
    bottom_border(p)

    # Sections
    for s in spec["sections"]:
        h = doc.add_paragraph()
        hr = h.add_run(s["heading"])
        hr.bold = True
        hr.font.size = Pt(HEAD_PT)
        hr.font.color.rgb = NAVY
        set_spacing(h, 5, 1)
        h.paragraph_format.keep_with_next = True
        for b in s.get("bullets", []):
            bp = doc.add_paragraph(style="List Bullet")
            set_spacing(bp, 0, 0, 1.0)
            text = b
            if b.startswith("INTERNAL:"):
                shade(bp)
            add_runs_with_markers(bp, text, BODY_PT)
        for para in s.get("paragraphs", []):
            pp = doc.add_paragraph()
            set_spacing(pp, 0, 1)
            add_runs_with_markers(pp, para, BODY_PT)

    # Optional page 2: team fit (INTERNAL)
    tf = spec.get("team_fit")
    if tf:
        brk = doc.add_paragraph()
        brk.add_run().add_break(WD_BREAK.PAGE)
        set_spacing(brk, 0, 0)
        h = doc.add_paragraph()
        hr = h.add_run("Team fit: ideas for discussion")
        hr.bold = True
        hr.font.size = Pt(HEAD_PT + 1)
        hr.font.color.rgb = NAVY
        set_spacing(h, 0, 1)
        note = doc.add_paragraph()
        meta = "INTERNAL. Suggestions for staff to consider, not recommendations."
        if tf.get("notice"):
            meta += f" Judged against: {tf['notice']}."
        if tf.get("capabilities_date"):
            meta += (f" {org} capabilities" if org else " Capabilities") + f" file last updated {tf['capabilities_date']}."
        add_runs_with_markers(note, meta, BODY_PT - 1)
        for r in note.runs:
            r.italic = True
        shade(note)
        set_spacing(note, 0, 4)
        rows = tf.get("table", [])
        if rows:
            t = doc.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = "Table Grid"
            for i, row in enumerate(rows):
                for j, val in enumerate(row):
                    cell = t.cell(i, j)
                    cell.text = ""
                    para = cell.paragraphs[0]
                    add_runs_with_markers(para, str(val), BODY_PT - 1)
                    if i == 0 or j == 0:
                        for r in para.runs:
                            r.bold = True
        for key, label in (("ideas", "Ideas to discuss"), ("watch_outs", "Watch-outs")):
            if tf.get(key):
                hh = doc.add_paragraph()
                hhr = hh.add_run(label)
                hhr.bold = True
                hhr.font.size = Pt(HEAD_PT)
                hhr.font.color.rgb = NAVY
                set_spacing(hh, 6, 1)
                for b in tf[key]:
                    bp = doc.add_paragraph(style="List Bullet")
                    set_spacing(bp, 0, 0, 1.0)
                    add_runs_with_markers(bp, b, BODY_PT)

    # Sources on their own page
    brk = doc.add_paragraph()
    brk.add_run().add_break(WD_BREAK.PAGE)
    set_spacing(brk, 0, 0)
    h = doc.add_paragraph()
    hr = h.add_run("Sources")
    hr.bold = True
    hr.font.size = Pt(HEAD_PT)
    hr.font.color.rgb = NAVY
    set_spacing(h, 0, 2)
    legend = doc.add_paragraph()
    lr = legend.add_run("Labels: Gov = government record; Self = the partner's own materials; "
                        f"Third = third-party site; Internal = {org or 'our own'} email or files (do not share).")
    lr.italic = True
    lr.font.size = Pt(BODY_PT - 1)
    set_spacing(legend, 0, 3)
    for src in spec.get("sources", []):
        sp = doc.add_paragraph()
        set_spacing(sp, 0, 1)
        txt = f"[{src['n']}] ({src.get('label', '')}) {src['text']}"
        if src.get("url"):
            txt += f" {src['url']}"
        rr = sp.add_run(txt)
        rr.font.size = Pt(BODY_PT - 1)

    doc.save(out_path)


def body_pages(docx_path):
    """Convert to PDF and return (total_pages, Sources page, Team fit page)."""
    try:
        from pypdf import PdfReader
    except ImportError:
        return None, None, None
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, docx_path],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        pdf = os.path.join(tmp, os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")
        if not os.path.exists(pdf):
            return None, None, None
        reader = PdfReader(pdf)
        sources_page = team_page = None
        for i, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            if team_page is None and "Team fit: ideas for discussion" in text:
                team_page = i
            if sources_page is None and re.search(r"^\s*Sources\s*$", text, re.M):
                sources_page = i
        return len(reader.pages), sources_page, team_page


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: build_briefing.py briefing.json output.docx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    errors, warnings = check_spec(spec)
    if errors:
        print(json.dumps({"built": False, "errors": errors, "warnings": warnings}, indent=1))
        sys.exit(1)
    build(spec, sys.argv[2])
    total, src_page, team_page = body_pages(sys.argv[2])
    first_break = team_page or src_page
    result = {"docx": sys.argv[2], "total_pages": total,
              "body_pages": (first_break - 1) if first_break else None, "warnings": warnings}
    if team_page and src_page:
        result["team_fit_pages"] = src_page - team_page
        if result["team_fit_pages"] > 1:
            result["warning_team_fit"] = "Team fit runs past one page: cut words and rebuild (do not shrink the font)."
    if result["body_pages"] and result["body_pages"] > 1:
        result["warning"] = "Briefing body runs past one page: cut words and rebuild (do not shrink the font)."
    print(json.dumps(result))
