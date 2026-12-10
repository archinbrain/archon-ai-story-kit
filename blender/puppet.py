"""A tiny 2D cutout puppet for Blender. One world unit = 100 picture pixels. Bigger layer = closer to the camera."""
import math
from pathlib import Path
import bpy
PARTS = Path(__file__).resolve().parent / "parts"

def setup(width=1920, height=1080, fps=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    names = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    s.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in names else "BLENDER_EEVEE_NEXT"
    s.render.resolution_x, s.render.resolution_y, s.render.fps = width, height, fps
    s.view_settings.view_transform = "Standard"; s.render.image_settings.file_format = "PNG"
    c = bpy.data.cameras.new("cam"); c.type = "ORTHO"; c.ortho_scale = width / 100; c.clip_end = 200
    o = bpy.data.objects.new("cam", c); o.location = (0, -50, 0); o.rotation_euler = (math.pi / 2, 0, 0)
    s.collection.objects.link(o); s.camera = o; return s, o

def _material(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; m.surface_render_method = "BLENDED"
    n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(str(PARTS / f"{name}.png"), check_existing=True); t.extension = "CLIP"
    e, clear, mix, out = (n.new(x) for x in ("ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeOutputMaterial"))
    l.new(t.outputs["Color"], e.inputs["Color"]); l.new(t.outputs["Alpha"], mix.inputs[0])
    l.new(clear.outputs[0], mix.inputs[1]); l.new(e.outputs[0], mix.inputs[2]); l.new(mix.outputs[0], out.inputs[0]); return m

def joint(x=0, z=0, layer=0, parent=None):
    o = bpy.data.objects.new("joint", None); o.location = (x, -layer, z); o.parent = parent
    bpy.context.scene.collection.objects.link(o); return o

def card(name, w, h, x=0, z=0, layer=0, pivot=(.5, .5), parent=None):
    """A picture on a flat card. pivot is where it turns: (0, 0) top left, (1, 1) bottom right."""
    x0, x1, top, low = -w * pivot[0], w * (1 - pivot[0]), h * pivot[1], -h * (1 - pivot[1])
    me = bpy.data.meshes.new(name); me.from_pydata([(x0, 0, low), (x1, 0, low), (x1, 0, top), (x0, 0, top)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    me.materials.append(_material(name)); o = bpy.data.objects.new(name, me); o.location = (x, -layer, z); o.parent = parent
    bpy.context.scene.collection.objects.link(o); return o

def turn(o, deg): o.rotation_euler.y = math.radians(deg)

class Puppet:
    def __init__(self, x=0, z=0, scale=1, layer=5):
        self.root = joint(x, z, layer); self.root.scale = (scale, 1, scale)
        self.hips = joint(0, 2.6, 0, self.root)
        self.legs = [card("leg", .8, 3, sx * .55, .3, .02, (.5, .08), self.hips) for sx in (-1, 1)]
        self.arms = []
        for sx in (-1, 1):
            shoulder = joint(sx * 1.2, 2.75, 0, self.hips); elbow = joint(0, -1.1, 0, shoulder)
            for j, lay in ((shoulder, .03), (elbow, .12)): card("arm", .65, 1.6, 0, .15, lay, (.5, .1), j)
            card("hand", .7, .7, 0, -1.35, .16, parent=elbow); self.arms.append((shoulder, elbow))
        card("body", 2.6, 3.4, 0, 1.5, .06, parent=self.hips)
        self.neck = joint(0, 3.0, 0, self.hips); card("head", 4, 4, 0, 1.55, .3, parent=self.neck)
        self.eyes = [card("dot", .36, .46, sx * .62, 1.35, .33, parent=self.neck) for sx in (-1, 1)]
        self.mouth = card("dot", .6, .6, 0, .42, .33, parent=self.neck); self.talk(0)
    def at(self, x): self.root.location.x = x
    def pose(self, left=(10, 0), right=(10, 0), head=0, bob=0):
        """left/right are screen sides: (shoulder, elbow) degrees, lifting outwards."""
        self.hips.location.z = 2.6 + bob; turn(self.neck, head)
        for (a, b), (sh, el), sx in zip((left, right), self.arms, (1, -1)): turn(sh, sx * a); turn(el, sx * b)
    def walk(self, phase):
        s = math.sin(phase)
        turn(self.legs[0], 18 * s); turn(self.legs[1], -18 * s)
        self.pose((10 + 18 * s, 8), (10 - 18 * s, 8), head=1.5 * s, bob=-.12 * abs(s))
    def stand(self): [turn(l, 0) for l in self.legs]
    def blink(self, shut): [setattr(e, "scale", (1, 1, .12 if shut else 1)) for e in self.eyes]
    def talk(self, open_): self.mouth.scale = (1 - .2 * open_, 1, .16 + .7 * open_)
