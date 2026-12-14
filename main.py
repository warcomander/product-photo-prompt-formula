"""Write the product photo prompt formula entry to /output/entry.txt.

Rebuild after round 2 (rank 2647 of 6369): every photographic decision is
its own pre-filled bracket slot -- product, angle, background, surface,
lighting, lens, style -- so a seller changes only [PRODUCT]. Defaults now
match marketplace spec: product fills 85% of a square sRGB frame on an
RGB(255,255,255) sweep, 5500K reflection-diffused lighting, 100mm f/8.
The filled example resolves the same slots on a matte black steel bottle.
102 words, under the 120 limit.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = """FORMULA (change only [PRODUCT]; rest pre-filled): Packshot of [PRODUCT: name/material], centered, 85% of square sRGB frame, crop-safe. [ANGLE: eye-level three-quarter, label to camera]. [BACKGROUND: seamless RGB(255,255,255) sweep]. [SURFACE: matte white, soft contact shadow]. [LIGHTING: 5500K softbox 45° left, fill right, rim behind, reflections diffused, no hotspots]. [LENS: 100mm f/8, focus on label, edge-to-edge sharp, true color]. [STYLE: photorealistic catalog, no props/hands/text/watermark].
EXAMPLE: Matte black 350ml steel bottle, centered, 85% of square frame; three-quarter, label to camera; RGB white sweep, matte surface, soft shadow; 5500K softbox left, fill right, rim behind, no hotspots; 100mm f/8, label sharp, true color; catalog photo, nothing else."""


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
