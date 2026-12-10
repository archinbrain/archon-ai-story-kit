"""Pip walks in, stops, waves and talks. Five seconds.
  blender -b -P demo.py              every frame
  blender -b -P demo.py -- 24        one frame a second, for a quick look"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from puppet import Puppet, card, setup
FPS, SECONDS = 24, 5
step = int(sys.argv[-1]) if "--" in sys.argv and sys.argv[-1].isdigit() else 1
out = Path(__file__).resolve().parent / ("frames" if step == 1 else "preview"); out.mkdir(exist_ok=True)
scene, cam = setup(); card("background", 19.2, 10.8); pip = Puppet(z=-4.6, scale=.85)
def ease(t, a, b): k = max(0, min(1, (t - a) / (b - a))); return k * k * (3 - 2 * k)
for f in range(0, FPS * SECONDS, step):
    t = f / FPS; drawn = int(t * 12) / 12                         # puppets move on twos, like hand-drawn animation
    pip.at(-12 + 12 * min(1, drawn / 2.2))
    if drawn < 2.2: pip.walk(drawn * 8)
    else:
        up = ease(drawn, 2.4, 2.8) * (1 - ease(drawn, 4.4, 4.8)); pip.stand()
        pip.pose(right=(10 + 95 * up, (45 + 22 * math.sin(drawn * 12)) * up), head=3 * math.sin(drawn * 2))
    pip.talk(abs(math.sin(drawn * 10)) if 2.8 < drawn < 4.2 else 0); pip.blink(t % 2.6 > 2.45)
    cam.data.ortho_scale = 19.2 - 2.6 * ease(t, 2, 5)
    scene.render.filepath = str(out / f"{f:04d}.png"); bpy.ops.render.render(write_still=True)
print("Saved frames in", out)
