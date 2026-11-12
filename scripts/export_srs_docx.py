"""Export the canonical UTF-8 SRS to Word, with real tables and a context image.

Install the optional documentation tools: pip install -e './backend[docs]'.
The Markdown remains the only source of truth; do not edit the generated DOCX.
"""

from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]


def clean(text: str) -> str:
    return text.replace("**", "").replace("`", "").strip()


def context_picture(source: str, output: Path) -> None:
    labels = {key: label.strip("()") for key, label in re.findall(r"\b([A-Z][A-Z0-9]*)\[([^\]]+)\]", source)}
    positions = {
        "U": (280, 120), "W": (700, 120), "API": (1120, 120), "OPS": (1800, 120),
        "DB": (240, 500), "FS": (640, 500), "P": (1040, 500),
        "A": (1440, 500), "E": (1840, 500), "LLM": (1440, 900), "MON": (1840, 900),
    }
    assert set(labels) == set(positions), "Context diagram changed; update its layout before exporting"
    edges = re.findall(r"^\s*(\w+)(?:\[[^\]]*\])?\s*-->\s*(\w+)", source, re.MULTILINE)
    image = Image.new("RGB", (2100, 1080), "white")
    draw = ImageDraw.Draw(image)
    font = None
    for font_path in ("DejaVuSans.ttf", "C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"):
        try:
            font = ImageFont.truetype(font_path, 25)
            break
        except OSError:
            continue
    if font is None:
        raise RuntimeError("Install a Unicode font (DejaVu Sans, Segoe UI or Arial) before export")
    for first, second in edges:
        x1, y1 = positions[first]
        x2, y2 = positions[second]
        dx, dy = x2 - x1, y2 - y1
        divisor = max(abs(dx) / 160, abs(dy) / 68)
        start = (x1 + dx / divisor, y1 + dy / divisor)
        end = (x2 - dx / divisor, y2 - dy / divisor)
        points = [start, end]
        if (first, second) == ("API", "MON"):
            points = [(1120, 188), (1230, 270), (1230, 740), (1840, 740), (1840, 832)]
        elif (first, second) == ("OPS", "MON"):
            points = [(1960, 120), (2050, 120), (2050, 900), (2000, 900)]
        draw.line(points, fill="#697c94", width=4)
        end = points[-1]
        angle = math.atan2(end[1] - points[-2][1], end[0] - points[-2][0])
        draw.polygon([end, (end[0] - 16 * math.cos(angle - .4), end[1] - 16 * math.sin(angle - .4)), (end[0] - 16 * math.cos(angle + .4), end[1] - 16 * math.sin(angle + .4))], fill="#697c94")
    for key, label in labels.items():
        x, y = positions[key]
        draw.rounded_rectangle((x - 160, y - 68, x + 160, y + 68), radius=12, fill="#edf2f8", outline="#2d4f76", width=3)
        words = label.split()
        lines: list[str] = []
        current = ""
        for word in words:
            candidate = f"{current} {word}".strip()
            if draw.textlength(candidate, font=font) > 285 and current:
                lines.append(current)
                current = word
            else:
                current = candidate
        lines.append(current)
        draw.multiline_text((x, y), "\n".join(lines), fill="#182d46", font=font, anchor="mm", align="center", spacing=5)
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output)


def main() -> None:
    content = (ROOT / "docs/SRS_CV_IA.md").read_text(encoding="utf-8")
    document = Document()
    section = document.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin = section.bottom_margin = Cm(1.6)
    section.left_margin = section.right_margin = Cm(1.5)
    normal = document.styles["Normal"]
    normal.font.name, normal.font.size = "Calibri", Pt(10)
    normal.paragraph_format.space_after = Pt(5)
    section.header.paragraphs[0].text = "CV IA · SRS 1.2 · Propuesta pendiente de aprobación"
    footer = section.footer.paragraphs[0]
    footer.add_run("SRS-CV-IA-001 · Página ")
    page = OxmlElement("w:fldSimple")
    page.set(qn("w:instr"), "PAGE")
    footer._p.append(page)
    document.core_properties.title = "CV IA — SRS 1.2"
    document.core_properties.subject = "Exportación derivada de docs/SRS_CV_IA.md"
    document.core_properties.author = "Proyecto CV IA"
    document.core_properties.comments = "Source SHA-256: " + hashlib.sha256(content.encode("utf-8")).hexdigest()
    lines = content.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            language = line[3:].strip()
            block: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].startswith("```"):
                block.append(lines[index])
                index += 1
            if language == "mermaid":
                picture = ROOT / "docs/figures/contexto-srs-v1.2.png"
                context_picture("\n".join(block), picture)
                document.add_picture(str(picture), width=Cm(18))
            else:
                paragraph = document.add_paragraph("\n".join(block))
                for run in paragraph.runs:
                    run.font.name, run.font.size = "Consolas", Pt(9)
        elif line.startswith("|"):
            rows: list[list[str]] = []
            while index < len(lines) and lines[index].startswith("|"):
                row = [clean(cell) for cell in lines[index].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"[: -]+", cell) for cell in row):
                    rows.append(row)
                index += 1
            table = document.add_table(rows=0, cols=len(rows[0]))
            table.style = "Table Grid"
            for row_number, row in enumerate(rows):
                assert len(row) == len(rows[0]), "Malformed Markdown table"
                cells = table.add_row().cells
                for cell, text in zip(cells, row, strict=True):
                    cell.text = text
                    for paragraph in cell.paragraphs:
                        for run in paragraph.runs:
                            run.font.size, run.bold = Pt(9), row_number == 0
                if row_number == 0:
                    header = OxmlElement("w:tblHeader")
                    table.rows[0]._tr.get_or_add_trPr().append(header)
            document.add_paragraph()
            continue
        elif match := re.match(r"^(#{1,6})\s+(.*)", line):
            document.add_heading(clean(match[2]), level=len(match[1]))
        elif line.strip():
            document.add_paragraph(clean(line.lstrip("> ")))
        index += 1
    output = ROOT / "docs/SRS_CV_IA_v1.2.docx"
    document.save(output)
    with ZipFile(output) as archive:
        xml = archive.read("word/document.xml").decode("utf-8")
        assert "RF-088" in xml and "CP-58" in xml and "RNF-036" in xml
        assert "\ufffd" not in xml and "<w:tbl>" in xml and "<w:drawing>" in xml
    print(f"Exported {output.name}: tables, headings, context image and requirement IDs verified")


if __name__ == "__main__":
    main()
