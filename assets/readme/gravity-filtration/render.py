"""Regenerate the four README panels with Python 3.9+: python render.py.

Use the original PNGs and the two embedded fonts and licence notices already
shipped with the principles cards. Only the layout and prompt card are drawn here.
"""
import base64
from copy import deepcopy
import json
from pathlib import Path
import struct
import textwrap
from xml.etree import ElementTree as ET


ROOT = Path(__file__).resolve().parent
SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG[1:-1])


def element(parent, tag, **attributes):
    return ET.SubElement(parent, SVG + tag, {
        key.replace("_", "-"): str(value) for key, value in attributes.items()
    })


def render(step, settings, colors, fonts, mobile):
    width = settings["width"]
    card_width = settings["prompt_width"]
    lines = textwrap.wrap(step["prompt"], width=settings["line_length"],
                          break_on_hyphens=False, break_long_words=False)
    card_height = 55 + 23 * len(lines) + 10
    result = step.get("mobile_detail", step["result"]) if mobile else step["result"]
    data = (ROOT.parent / "comparisons" / result).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"Expected PNG artwork: {result}")
    source_width, source_height = struct.unpack(">II", data[16:24])

    gap = settings["gap"]
    column_x = 0 if mobile else card_width + gap
    max_width = width - column_x - 12
    scale = max_width / source_width
    if not mobile:
        scale = min(scale, step["desktop_result_height"] / source_height)
    art_width, art_height = round(source_width * scale, 2), round(source_height * scale, 2)
    height = (card_height + gap + art_height + 12 if mobile
              else max(card_height, art_height + 12))
    art_x = round(column_x + (width - column_x - art_width) / 2, 2)
    art_y = card_height + gap + 6 if mobile else round((height - art_height) / 2, 2)
    card_y = 0 if mobile else round((height - card_height) / 2, 2)

    root = ET.Element(SVG + "svg", {
        "width": str(width), "height": str(height), "viewBox": f"0 0 {width} {height}",
        "role": "img", "aria-labelledby": "title desc", "lang": "en"
    })
    element(root, "title", id="title").text = "Gravity filtration: " + step["title"]
    element(root, "desc", id="desc").text = step["description"]
    notices = fonts.findtext(SVG + "metadata")
    element(root, "metadata").text = "\n".join(line.rstrip() for line in notices.splitlines())
    root.append(deepcopy(fonts.find(SVG + "defs")))

    card = element(root, "g", transform=f"translate(0 {card_y})")
    element(card, "rect", x=0.5, y=0.5, width=card_width-1, height=card_height-1,
            rx=7, fill=colors["paper"], stroke=colors["stroke"])
    element(card, "text", x=17, y=29, font_family="Comic Neue, sans-serif",
            font_size=20, font_weight=700, fill=colors["sage"]).text = "Prompt"
    element(card, "path", d="M17 37 Q41 38.6 67 36.6", fill="none",
            stroke=colors["stroke"], stroke_width=1.3, stroke_linecap="round")
    body = element(card, "text", font_family="Lato, Arial, sans-serif", font_size=16.5,
                   fill=colors["ink"])
    for index, line in enumerate(lines):
        span = element(body, "tspan", x=17, y=64+index*23)
        span.text = line
        if index+1 < len(lines):
            span.tail = " "

    element(root, "rect", x=art_x-5.5, y=art_y-5.5, width=art_width+11,
            height=art_height+11, rx=6, fill="#FFFEFA", stroke="#C6C6BD")
    element(root, "image", x=art_x, y=art_y, width=art_width, height=art_height,
            preserveAspectRatio="xMidYMid meet",
            href="data:image/png;base64," + base64.b64encode(data).decode("ascii"))
    suffix = "-stack" if mobile else ""
    ET.ElementTree(root).write(ROOT / (step["name"] + suffix + ".svg"),
                               encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    config = json.loads((ROOT / "figure.json").read_text(encoding="utf-8"))
    fonts = ET.parse(ROOT.parent / "principles" / "01-scientific-clarity-en-light.svg").getroot()
    for step in config["steps"]:
        for mode, settings in config["canvas"].items():
            render(step, settings, config["palette"], fonts, mode == "mobile")
