"""Draw a simple original character, "Pip", as separate puppet parts. Swap these PNGs for your own art.
  pip install pillow
  python make_parts.py"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
OUT = Path(__file__).resolve().parent / "parts"; OUT.mkdir(exist_ok=True)
if any(OUT.glob("*.png")) and "--force" not in sys.argv:
    sys.exit(f"{OUT} already has pictures, maybe yours. Nothing was changed. Add --force to redraw Pip over them.")
S = 4; INK, SKIN, HAIR, TEAL, PANTS = (30, 24, 20), (244, 214, 178), (70, 44, 34), (30, 140, 130), (52, 60, 84)
def part(name, w, h, draw):
    im = Image.new("RGBA", (w * S, h * S)); draw(ImageDraw.Draw(im)); im.resize((w, h), Image.LANCZOS).save(OUT / f"{name}.png")
def box(*a): return [v * S for v in a]
def head(d):
    d.ellipse(box(20, 10, 380, 350), fill=HAIR, outline=INK, width=8 * S); d.ellipse(box(40, 70, 360, 390), fill=SKIN, outline=INK, width=8 * S)
    d.pieslice(box(36, 40, 364, 330), 180, 360, fill=HAIR, outline=INK, width=8 * S)
def limb(col): return lambda d: d.rounded_rectangle(box(6, 6, 94, 394), radius=44 * S, fill=col, outline=INK, width=8 * S)
part("head", 400, 400, head)
part("body", 300, 400, lambda d: d.rounded_rectangle(box(10, 10, 290, 390), radius=70 * S, fill=TEAL, outline=INK, width=8 * S))
part("arm", 100, 400, limb(TEAL)); part("leg", 100, 400, limb(PANTS)); part("dot", 100, 100, lambda d: d.ellipse(box(2, 2, 98, 98), fill=INK))
part("hand", 100, 100, lambda d: d.ellipse(box(4, 4, 96, 96), fill=SKIN, outline=INK, width=8 * S))
def scene(d):
    d.rectangle(box(0, 0, 1920, 1080), fill=(18, 62, 70)); d.ellipse(box(1380, 110, 1620, 350), fill=(255, 214, 92))
    d.polygon(box(0, 780, 420, 520, 800, 760, 1240, 480, 1920, 800, 1920, 1080, 0, 1080), fill=(24, 92, 92)); d.rectangle(box(0, 830, 1920, 1080), fill=(38, 128, 104))
S = 1; part("background", 1920, 1080, scene); print("Saved parts in", OUT)
