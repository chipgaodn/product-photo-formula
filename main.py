"""The Product Photo Prompt Formula entry.

Writes one reusable AI image prompt formula (template + filled example)
to /output/entry.txt. Deterministic: same text on every run.
"""

import os

TEXT = (
    "Template: Studio e-commerce photo of [PRODUCT], "
    "[MATERIAL/COLOR/KEY DETAIL], centered, square 1:1, product fills 80% "
    "of frame, 45° three-quarter hero angle, "
    "85mm lens, f/8, tack-sharp, large softbox key upper-left, white fill "
    "card right, thin rim light behind, seamless [BACKGROUND: pure "
    "white/pastel] backdrop, soft contact shadow, faint reflection, "
    "true-to-life color, clean minimal catalog style, ultra-detailed. "
    "Negative: no hands, text, logo, watermark, props, distortion, blur. "
    "Example: Studio e-commerce photo of a matte sage ceramic mug, "
    "speckled glaze, centered, 45° three-quarter hero angle, 85mm, f/8, "
    "softbox key upper-left, seamless warm-white backdrop, soft contact "
    "shadow, true color, minimal catalog style."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
