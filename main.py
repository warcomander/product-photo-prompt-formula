"""Write the product photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = """FORMULA: Studio packshot of [PRODUCT: material, color, finish], centered, filling 80% of 1:1 frame. Angle: eye-level three-quarter, label facing camera. Background: seamless [BACKGROUND: warm-white] sweep, [SURFACE: pale oak], soft shadow. Lighting: softbox key 45° front-left, fill card right, thin rim behind. Lens: 100mm, f/8, deep focus, true color. Style: clean premium catalog, no props, hands, extra text or watermark.
EXAMPLE: Cobalt-blue glass olive-oil bottle, cream label, centered on pale oak against seamless warm-white, eye-level three-quarter, filling 80% of 1:1 frame; softbox key 45° front-left, fill card right, rim behind, soft shadow; 100mm f/8, label/glass sharp, true color; clean premium catalog shot, nothing else."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
