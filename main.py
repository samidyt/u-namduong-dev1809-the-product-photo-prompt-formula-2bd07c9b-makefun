import os

ENTRY = """FORMULA (swap brackets only): Studio e-commerce photo of [PRODUCT] in [COLOR/MATERIAL], centered, filling 70% of frame, on [SURFACE] against [BACKGROUND: white/seamless], [ANGLE: eye-level/45deg/flat-lay], [LENS: 50mm/85mm/macro, f/8], [LIGHTING: softbox/window/ring, side], [STYLE: minimal/luxury/playful]; photorealistic, sharp focus, true color, soft shadow, no hands, text, props or clutter, square crop.
EXAMPLE: Studio e-commerce photo of 30ml serum bottle in amber glass, black dropper cap, centered, filling 70% of frame, on wet stone slab against warm beige seamless backdrop, eye-level three-quarter, 85mm, f/8, diffused softbox from left, minimal premium style; photorealistic, sharp focus, true color, soft shadow, no hands, text, props or clutter, square crop."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
