"""Run 'python compose.py' to assemble the approved SVGs with Python 3.9+.

The two exports retain the original cards as nested vector viewports. Only their
positions and document-local IDs change. The cards share embedded fonts and notices.
"""
from pathlib import Path
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parent
NS = "http://www.w3.org/2000/svg"
SVG = "{" + NS + "}"
ET.register_namespace("", NS)

CARDS = (
    "01-scientific-clarity-en-light.svg",
    "02-aesthetic-restraint-en-light.svg",
    "03-flexible-creation-en-light.svg",
    "04-reproducible-output-en-light.svg",
)


def compose(filename, columns):
    cards = [ET.parse(ROOT / name).getroot() for name in CARDS]
    first = cards[0]
    w, h = int(first.attrib["width"]), int(first.attrib["height"])
    row_gap = 4  # Match the spacing of the approved two-column proof.
    rows = (len(cards) + columns - 1) // columns
    width, height = columns * w, rows * h + (rows - 1) * row_gap
    sheet = ET.Element(SVG + "svg", {
        "width": str(width), "height": str(height), "viewBox": f"0 0 {width} {height}",
        "lang": "en", "role": "img", "aria-labelledby": "title", "aria-describedby": "desc",
    })
    ET.SubElement(sheet, SVG + "title", id="title").text = "Four principles of ParaInk"
    ET.SubElement(sheet, SVG + "desc", id="desc").text = (
        "Matching markers link two static spring loads to a schematic load–extension line. "
        "A pen and tangent handles trace a leaf. Four sketches show ways to create or revise a figure. "
        "A Python renderer and JSON configuration yield an editable SVG."
    )

    for tag in ("defs", "metadata"):
        common = first.find(SVG + tag)
        for card in cards:
            child = card.find(SVG + tag)
            if ET.tostring(child) != ET.tostring(common):
                raise ValueError(f"Cards no longer share their {tag}.")
            card.remove(child)
        sheet.append(common)
    ET.SubElement(sheet, SVG + "rect", width="100%", height="100%",
                  fill=first.find(SVG + "rect").attrib["fill"])

    for index, card in enumerate(cards):
        if card.get("viewBox") != f"0 0 {w} {h}" or (card.get("width"), card.get("height")) != (str(w), str(h)):
            raise ValueError(f"Unexpected viewport in {CARDS[index]}")
        prefix = f"card-{index + 1}-"
        for node in card.iter():
            if "id" in node.attrib:
                node.set("id", prefix + node.attrib["id"])
            for attr in ("aria-labelledby", "aria-describedby"):
                if attr in node.attrib:
                    node.set(attr, " ".join(prefix + ref for ref in node.attrib[attr].split()))
        row, column = divmod(index, columns)
        card.set("x", str(column * w))
        card.set("y", str(row * (h + row_gap)))
        sheet.append(card)

    with (ROOT / filename).open("w", encoding="utf-8", newline="\n") as output:
        ET.ElementTree(sheet).write(output, encoding="unicode", xml_declaration=True)


if __name__ == "__main__":
    compose("principles-grid.svg", columns=2)
    compose("principles-stack.svg", columns=1)
