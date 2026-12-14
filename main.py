"""Write the product photo prompt formula entry to /output/entry.txt.

Rebuild after round 1 (rank 1874 of 5521): every photographic decision is
now its own bracket slot with a locked default -- angle, background,
surface, lighting, lens and style -- plus 5500K daylight, crop-safe 75%
framing and reflection-free lighting. The filled example resolves the
same slots on an amber glass serum bottle. 94 words, under the 120 limit.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = """FORMULA: Packshot of [PRODUCT: material/color/finish], centered, 75% of 1:1 frame, crop-safe. Angle: [ANGLE: eye-level three-quarter, label front]. Background: [BACKGROUND: seamless pure-white sweep], [SURFACE: matte white], soft shadow. Lighting: [LIGHTING: 5500K softbox 45° front-left, fill right, rim behind, reflection-free]. Lens: [LENS: 100mm f/8, deep focus, tack-sharp label/texture, true color]. Style: [STYLE: photorealistic premium catalog, no props/hands/text/watermark/distortion].
EXAMPLE: Amber glass serum bottle, white label, 75% of 1:1 crop-safe frame, three-quarter, label front; pure-white sweep, matte surface, soft shadow; 5500K softbox 45° left, fill right, rim behind; 100mm f/8, label tack-sharp, true color; premium catalog, nothing else."""


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
