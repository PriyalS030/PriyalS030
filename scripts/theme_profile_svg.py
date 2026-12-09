import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NAMESPACE = "http://www.w3.org/2000/svg"
GRID_TOP = "rgb(239, 239, 239)"
COLOR_MAP = {
    "#ffffff": "#03040a",
    "#00000f": "#070b13",
    "#111133": "#79c0ff",
    "gray": "#8b949e",
    GRID_TOP: "#0a1422",
    "rgb(200, 200, 200)": "#12243a",
    "rgb(167, 167, 167)": "#1c4268",
    "rgb(216, 232, 135)": "#b3e2ff",
    "rgb(181, 194, 113)": "#79c0ff",
    "rgb(151, 162, 95)": "#477fae",
    "rgb(29, 106, 35)": "#79c0ff",
    "rgb(24, 89, 29)": "#4c8fc4",
    "rgb(20, 74, 25)": "#315f89",
    "rgb(71, 160, 66)": "#79c0ff",
    "rgb(59, 134, 55)": "#4c8fc4",
    "rgb(50, 112, 46)": "#315f89",
    "#DA5B0B": "#79c0ff",
    "#f1e05a": "#4c8fc4",
    "#444444": "#8b949e",
    "#47a042": "#79c0ff",
}


def apply_profile_colors(source: Path, destination: Path) -> None:
    ET.register_namespace("", SVG_NAMESPACE)
    tree = ET.parse(source)

    for element in tree.getroot().iter():
        fill = element.get("fill")
        if fill in COLOR_MAP:
            element.set("fill", COLOR_MAP[fill])

        stroke = element.get("stroke")
        if stroke == "#ffffff":
            element.set("stroke", "#79c0ff")
        elif stroke in COLOR_MAP:
            element.set("stroke", COLOR_MAP[stroke])

        style = element.get("style")
        if style:
            for original, themed in COLOR_MAP.items():
                style = style.replace(original, themed)
            element.set("style", style)

        if element.tag == f"{{{SVG_NAMESPACE}}}style" and element.text:
            for original, themed in COLOR_MAP.items():
                element.text = element.text.replace(original, themed)

        if fill == GRID_TOP:
            element.set("stroke", "#355f8c")
            element.set("stroke-width", "0.7")
            element.set("stroke-opacity", "0.7")

    tree.write(destination, encoding="utf-8", xml_declaration=False)


def main() -> None:
    parser = argparse.ArgumentParser(description="Theme the generated 3D contribution SVG.")
    parser.add_argument("source", type=Path, help="Generated SVG to recolor")
    parser.add_argument("destination", type=Path, nargs="?", help="Output path; defaults to source")
    arguments = parser.parse_args()
    apply_profile_colors(arguments.source, arguments.destination or arguments.source)


if __name__ == "__main__":
    main()