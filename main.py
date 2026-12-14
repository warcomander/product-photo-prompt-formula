import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = """FORMULA (change only [PRODUCT]; rest pre-filled): Packshot of [PRODUCT: name/material], centered, 85% of square sRGB frame. [ANGLE: eye-level three-quarter, label to camera]. [BACKGROUND: seamless RGB(255,255,255) sweep+surface, soft contact shadow]. [LIGHTING: 5500K softbox 45° left, fill right, rim behind, reflections diffused, no hotspots]. [LENS: 100mm f/8, focus on label, edge-to-edge sharp, true color]. [STYLE: photorealistic catalog, no props/hands/text/watermark/duplicates].
EXAMPLE: Matte black 350ml steel bottle, centered, 85% of square frame; three-quarter, label to camera; RGB white sweep, soft shadow; 5500K softbox left, fill right, rim behind, no hotspots; 100mm f/8, label sharp, true color; catalog photo, nothing else."""


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
