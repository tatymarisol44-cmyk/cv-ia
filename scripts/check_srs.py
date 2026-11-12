"""Validate canonical SRS structure and bidirectional requirement/acceptance coverage."""

from __future__ import annotations

import argparse
import hashlib
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = re.compile(r"\b(RNF|RF)-(\d{3})(?:[–-](?:(?:RNF|RF)-)?(\d{3}))?")
STORY_CASES = {
    1: [52], 2: [52, 58], 3: [52], 4: [52], 5: [2, 3, 19, 20, 51], 6: [52],
    101: [2, 14, 19, 20, 28, 32, 50, 55], 102: [1, 3, 4], 103: [1, 3, 19],
    104: [1, 34], 105: [1, 19, 34], 106: [4], 107: [21, 22, 25],
    108: [24, 25, 27], 109: [2, 20], 110: [28, 29, 30, 31, 32],
    111: [50], 112: [35, 44, 45, 57], 113: [14, 32, 55, 56],
    201: [5], 202: [5, 36], 203: [7, 36], 204: [5, 6, 56], 205: [5],
    206: [14, 53], 207: [23, 58], 208: [23, 58], 209: [24], 210: [26, 47, 58],
    301: [7, 8], 302: [8], 303: [8], 304: [8, 58], 305: [27],
    401: [39], 402: [39], 403: [9], 404: [9], 405: [9],
    501: [13, 48, 49], 502: [10, 54], 503: [10], 504: [11], 505: [18, 40],
    506: [12, 54], 507: [48, 49, 54],
    601: [15], 602: [37, 53], 603: [41, 53], 604: [3, 4], 605: [8, 37], 606: [46],
    701: [42, 43, 51], 702: [55], 703: [13, 44, 45, 49], 704: [16, 56],
    705: [18, 51, 53], 706: [52], 707: [55, 56],
}


def references(value: str) -> set[str]:
    result: set[str] = set()
    for prefix, first, last in REFERENCE.findall(value):
        result.update(f"{prefix}-{number:03d}" for number in range(int(first), int(last or first) + 1))
    return result


def inspect_document() -> tuple[dict[str, list[str]], list[tuple[str, str, str]]]:
    path = ROOT / "docs/SRS_CV_IA.md"
    data = path.read_bytes()
    assert not data.startswith(b"\xef\xbb\xbf"), "Canonical Markdown must be UTF-8 without BOM"
    content = "\n".join(data.decode("utf-8", errors="strict").splitlines()) + "\n"
    assert "\ufffd" not in content, "Replacement characters found"
    assert "<table" not in content.lower(), "Use GFM tables"
    assert "```mermaid\nflowchart" in content, "Missing fenced Mermaid diagram"
    assert content.count("```") % 2 == 0, "Unbalanced code fences"
    rows = [line.split("|")[1:-1] for line in content.splitlines() if line.startswith("|")]
    requirements = [row for row in rows if re.fullmatch(r"\s*(RF|RNF)-\d{3}\s*", row[0])]
    cases = [row for row in rows if re.fullmatch(r"\s*CP-\d{2}\s*", row[0])]
    identifiers = [row[0].strip() for row in requirements + cases]
    assert all(count == 1 for count in Counter(identifiers).values()), "Duplicate definition ID"
    defined = {row[0].strip() for row in requirements}
    mapping: dict[str, list[str]] = {identifier: [] for identifier in sorted(defined)}
    for row in cases:
        assert len(row) == 3, f"Malformed CP row {row[0]}"
        for identifier in references(row[-1]):
            assert identifier in defined, f"Undefined requirement {identifier} in {row[0]}"
            mapping[identifier].append(row[0].strip())
    uncovered = [identifier for identifier, values in mapping.items() if not values]
    assert not uncovered, f"No acceptance case: {', '.join(uncovered)}"
    for row in requirements:
        if row[0].strip().startswith("RF-") and row[1].strip() == "M":
            assert "deberá" in row[3] and "podrá" not in row[3], f"Ambiguous Must: {row[0]}"
    details = [(row[0].strip(), row[1].strip(), row[2].strip()) for row in requirements]
    return mapping, details


def render_matrix(mapping: dict[str, list[str]], details: list[tuple[str, str, str]]) -> str:
    lines = [
        "# Trazabilidad SRS 1.2", "",
        "Generada desde `SRS_CV_IA.md` con `python scripts/check_srs.py --write`.",
        "La existencia de un CP indica una especificación, no una prueba aprobada.", "",
        "| Requisito | Prioridad | Objetivo | Casos de aceptación | Estado |",
        "| --- | --- | --- | --- | --- |",
    ]
    for identifier, priority, sprint in details:
        state = "Pendiente de evidencia" if priority != "C" else "Condicional; No aplica si no se ofrece"
        lines.append(f"| {identifier} | {priority} | {sprint} | {', '.join(mapping[identifier])} | {state} |")
    lines += ["", "Los bloqueantes por hito se definen en §9.1 del SRS.", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate the traceability matrix")
    args = parser.parse_args()
    mapping, details = inspect_document()
    expected = render_matrix(mapping, details)
    output = ROOT / "docs/TRAZABILIDAD_v1.2.md"
    if args.write:
        output.write_text(expected, encoding="utf-8")
    assert output.read_text(encoding="utf-8") == expected, "Traceability is stale; run --write"
    plan = (ROOT / "docs/PLAN_SCRUM.md").read_text(encoding="utf-8")
    stories = {int(value) for value in re.findall(r"\bUS-(\d{3})\b", plan)}
    assert stories == set(STORY_CASES), "Story coverage differs from the current plan"
    case_ids = set(re.findall(r"^\| (CP-\d{2}) \|", (ROOT / "docs/SRS_CV_IA.md").read_text(encoding="utf-8"), re.M))
    story_lines = [
        "# Historias y aceptación — revisión 1.2", "",
        "Generada con `python scripts/check_srs.py --write`. Cada US tiene CP y requisitos asociados.",
        "Todos los escenarios futuros están pendientes de evidencia; no cerrar historias por esta tabla.", "",
        "| Historia | CP | RF/RNF relacionados mediante esos CP | Estado |",
        "| --- | --- | --- | --- |",
    ]
    for number in sorted(stories):
        cp = [f"CP-{value:02d}" for value in STORY_CASES[number]]
        assert set(cp) <= case_ids, f"Unknown CP in US-{number:03d}"
        linked = [identifier for identifier, values in mapping.items() if set(cp) & set(values)]
        state = "Condicional, posterior a beta" if number == 606 else "Pendiente de aceptación y evidencia del alcance"
        story_lines.append(f"| US-{number:03d} | {', '.join(cp)} | {', '.join(linked)} | {state} |")
    story_content = "\n".join(story_lines) + "\n"
    story_path = ROOT / "docs/TRAZABILIDAD_HISTORIAS_v1.2.md"
    if args.write:
        story_path.write_text(story_content, encoding="utf-8")
    assert story_path.read_text(encoding="utf-8") == story_content, "Story matrix is stale"
    source = (ROOT / "docs/SRS_CV_IA.md").read_text(encoding="utf-8")
    digest = hashlib.sha256(source.encode("utf-8")).hexdigest()
    with ZipFile(ROOT / "docs/SRS_CV_IA_v1.2.docx") as archive:
        core = ET.fromstring(archive.read("docProps/core.xml"))
        marker = core.find("{http://purl.org/dc/elements/1.1/}description")
        assert marker is not None and marker.text == "Source SHA-256: " + digest, "Word export is stale; regenerate it"
        xml = archive.read("word/document.xml").decode("utf-8")
        assert "<w:tbl>" in xml and "<w:drawing>" in xml, "Word needs real tables and context picture"
        assert all(identifier in xml for identifier in mapping), "Requirement lost in Word export"
    print(f"SRS valid: {len(mapping)} requirements, no orphan acceptance links; UTF-8/GFM/Mermaid OK")
    print(f"Story traceability: {len(stories)} US linked to defined CP")
    print("Word export matches the canonical Markdown hash")


if __name__ == "__main__":
    main()
