"""Blender 3D film engine: sets, props, characters and scene types driven by a JSON plan.
Run: blender -b --python engine3d.py -- plan.json outdir [start end]"""
import bpy, sys, json, math, random, os
argv = sys.argv[sys.argv.index("--") + 1:]
PLAN = json.load(open(argv[0])); OUT = argv[1]
COLS = json.load(open(OUT + "/colors.json")) if os.path.exists(OUT + "/colors.json") else {}
FPS = PLAN["fps"]; SCN = PLAN["scenes"]; SET = PLAN.get("set", "garden")
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS
HIDE = (0, 0, -30)

def mat(name, col, rough=0.5, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m

def furmat(name, col, rough=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt_ = m.node_tree; b = nt_.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    try: b.inputs["Sheen Weight"].default_value = 0.6; b.inputs["Sheen Tint"].default_value = (1, 1, 1, 1)
    except Exception: pass
    nz = nt_.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 180; nz.inputs["Detail"].default_value = 6
    bp = nt_.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; bp.inputs["Distance"].default_value = 0.02
    nt_.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt_.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m
def groundmat(name, c1, c2, scale=6.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt_ = m.node_tree; b = nt_.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.9
    nz = nt_.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 8
    ramp = nt_.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color = (*c1, 1); ramp.color_ramp.elements[1].color = (*c2, 1)
    nt_.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt_.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
    nz2 = nt_.nodes.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 300; bp = nt_.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.3
    nt_.links.new(nz2.outputs["Fac"], bp.inputs["Height"]); nt_.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

def fin(o, m, parent=None, smooth=True):
    if m: o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o
def sph(loc, r, m, s=(1, 1, 1), parent=None, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2); o = bpy.context.object; o.scale = s; return fin(o, m, parent)
def cone(loc, r, d, m, rot=(0, 0, 0), parent=None, r2=0.0, v=32):
    bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=d, location=loc, rotation=rot, vertices=v); return fin(bpy.context.object, m, parent)
def cyl(loc, r, d, m, rot=(0, 0, 0), parent=None, v=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=v); return fin(bpy.context.object, m, parent)
def cube(loc, s, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = s; return fin(o, m, parent, smooth=False)
def torus(loc, r1, r2, m, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=r1, minor_radius=r2, location=loc, rotation=rot); return fin(bpy.context.object, m, parent)
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); sc.collection.objects.link(o); o.location = loc
    if parent: o.parent = parent
    return o

COL = {"cat": (0.95, 0.5, 0.15), "dog": (0.62, 0.38, 0.2), "rabbit": (0.97, 0.88, 0.9), "bear": (0.36, 0.2, 0.1), "pig": (1.0, 0.6, 0.65), "duck": (1.0, 0.8, 0.15)}
WHITE = mat("white", (1, 1, 1), 0.08); BLACK = mat("black", (0.005, 0.005, 0.01), 0.03); PINK = mat("pink", (1, 0.45, 0.55), 0.4); MOUTH = mat("mouth", (0.35, 0.05, 0.08), 0.5)
def character(kind, name):
    root = empty(name); body = empty(name + "_body", parent=root)
    c = COL[kind]; M = furmat(name + "_fur", c, 0.6); L = furmat(name + "_light", tuple(min(1, v * 0.4 + 0.6) for v in c), 0.65)
    sph((0, 0, 0.62), 0.55, M, (1, 0.9, 1.08), body); sph((0, -0.3, 0.58), 0.36, L, (1, 0.55, 1.05), body)
    feet_m = mat(name + "_feet", (1, 0.5, 0.1)) if kind == "duck" else L
    for s in (-1, 1): sph((s * 0.28, -0.1, 0.1), 0.18, feet_m, (1, 1.3, 0.6), body)
    paws = {}
    for s in (-1, 1): paws[s] = sph((s * 0.5, -0.15, 0.75), 0.15, M, (1, 1, 1.2), body)
    head = empty(name + "_head", (0, 0, 1.25), body)
    sph((0, 0, 0.3), 0.52, M, parent=head)
    if kind == "cat":
        for s in (-1, 1): cone((s * 0.3, 0, 0.75), 0.17, 0.38, M, (0, s * -0.4, 0), head); cone((s * 0.3, -0.05, 0.74), 0.09, 0.22, PINK, (0, s * -0.4, 0), head)
    elif kind == "dog":
        for s in (-1, 1): sph((s * 0.5, 0.0, 0.2), 0.16, mat(name + "_ear%d" % s, tuple(v * 0.6 for v in c)), (0.7, 0.5, 1.6), head)
        sph((0, -0.42, 0.12), 0.24, L, (1.1, 0.9, 0.8), head)
    elif kind == "rabbit":
        for s in (-1, 1): sph((s * 0.2, 0, 1.0), 0.13, M, (0.8, 0.5, 3.0), head); sph((s * 0.2, -0.05, 1.0), 0.07, PINK, (0.8, 0.5, 3.0), head)
    elif kind == "bear":
        for s in (-1, 1): sph((s * 0.38, 0, 0.72), 0.15, M, (1, 0.7, 1), head)
        sph((0, -0.42, 0.12), 0.22, L, (1.1, 0.9, 0.8), head)
    elif kind == "pig":
        for s in (-1, 1): cone((s * 0.3, 0, 0.72), 0.15, 0.25, M, (0.3, s * -0.5, 0), head)
        cyl((0, -0.5, 0.18), 0.17, 0.12, mat(name + "_snout", tuple(v * 0.85 for v in c)), (1.5708, 0, 0), head)
    elif kind == "duck":
        for k in range(3): sph((0.06 * (k - 1), 0, 0.85), 0.06, M, (0.6, 0.6, 1.8), head)
    eyes = empty(name + "_eyes", (0, 0, 0.42), head)
    for s in (-1, 1):
        sph((s * 0.19, -0.43, 0), 0.13, WHITE, (1, 0.6, 1.15), eyes); sph((s * 0.19, -0.51, 0.0), 0.065, BLACK, (1, 0.6, 1.2), eyes)
        sph((s * 0.19 - 0.025, -0.555, 0.04), 0.022, WHITE, parent=eyes, seg=12)
    if kind == "duck": sph((0, -0.52, 0.17), 0.2, mat(name + "_bill", (1, 0.55, 0.1)), (1.3, 0.9, 0.45), head)
    else: sph((0, -0.55 if kind in ("dog", "bear") else -0.5, 0.24 if kind in ("dog", "bear") else 0.22), 0.065, BLACK if kind in ("dog", "bear") else PINK, parent=head)
    mouth = sph((0, -0.47, 0.06), 0.09, MOUTH, (1.2, 0.4, 0.35), head)
    for s in (-1, 1): sph((s * 0.3, -0.44, 0.1), 0.06, mat(name + "_cheek%d" % s, (1, 0.55, 0.6), 0.8), (1, 0.4, 0.7), head)
    tail = empty(name + "_tail", (0, 0.45, 0.35), body)
    n = 2 if kind in ("rabbit", "bear", "duck") else 6
    for k in range(n): sph((0, 0.1 * k, 0.12 * k + 0.02 * k * k), 0.11 - k * 0.008 if n > 2 else 0.16, M, parent=tail, seg=16)
    return dict(root=root, body=body, head=head, eyes=eyes, mouth=mouth, tail=tail, paws=paws, kind=kind)

# ---------------- sets ----------------
night = SET == "night" or PLAN.get("night", False)
random.seed(4)
def tree(x, y, s=1.0, leafm=None):
    cyl((x, y, 1.2 * s), 0.18 * s, 2.4 * s, mat("trunk%.1f" % x, (0.42, 0.26, 0.12), 0.8))
    for dx, dy, dz, r in ((0, 0, 2.9, 1.0), (-0.6, 0.2, 2.5, 0.7), (0.6, -0.1, 2.5, 0.75), (0.1, 0.3, 3.4, 0.7)): sph((x + dx * s, y + dy * s, dz * s), r * s, leafm)
def pine(x, y, s, m):
    cyl((x, y, 0.4 * s), 0.12 * s, 0.8 * s, mat("ptrunk", (0.4, 0.25, 0.12)))
    for k in range(3): cone((x, y, (1.0 + k * 0.7) * s), (1.0 - k * 0.25) * s, 1.2 * s, m)
SKY = (0.45, 0.72, 1.0)
if SET in ("garden", "night"):
    gcol = (0.16, 0.45, 0.1)
    bpy.ops.mesh.primitive_plane_add(size=80); fin(bpy.context.object, groundmat("ground", (0.10, 0.33, 0.06), (0.22, 0.52, 0.12)), smooth=False)
    for x, y, r in ((-14, 22, 9), (2, 26, 11), (16, 20, 8), (-28, 30, 12), (30, 30, 12)): sph((x, y, -r * 0.55), r, mat("hill%d" % x, (0.2, 0.5, 0.16), 0.9), (1.4, 1, 1))
    lm = mat("leaf", (0.1, 0.4, 0.1), 0.7)
    tree(3.4, 2.4, 1.0, lm); tree(-4.5, 4.5, 1.2, lm); tree(6.5, 6, 1.3, lm); tree(-8, 8, 1.4, lm)
    for k in range(50):
        x, y = random.uniform(-9, 9), random.uniform(-1, 8)
        if abs(x) < 2.8 and y < 2: continue
        cyl((x, y, 0.12), 0.015, 0.24, lm, v=8); sph((x, y, 0.27), 0.07, mat("fl%d" % k, random.choice([(1, 0.3, 0.4), (1, 0.85, 0.2), (0.7, 0.4, 1), (1, 1, 1)]), 0.5), seg=12)
    fm = mat("fence", (0.92, 0.82, 0.65), 0.7)
    for k in range(-12, 13): cube((k * 0.7, 9, 0.6), (0.12, 0.05, 0.6), fm)
    cube((0, 9, 0.8), (8.6, 0.04, 0.05), fm)
    bm = mat("bush", (0.08, 0.35, 0.08), 0.8)
    for bx, by in ((-3.4, 1.2), (2.4, 0.4)):
        for dx, dy, dz, r in ((0, 0, 0.35, 0.55), (-0.45, 0.1, 0.3, 0.42), (0.45, 0.05, 0.3, 0.45), (0, 0.2, 0.7, 0.4)): sph((bx + dx, by + dy, dz), r, bm)
elif SET == "beach":
    SKY = (0.4, 0.75, 1.0)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, -10, 0)); fin(bpy.context.object, groundmat("sand", (0.68, 0.5, 0.28), (0.82, 0.64, 0.4), 10), smooth=False)
    bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 130, 0.02)); SEA = fin(bpy.context.object, mat("sea", (0.05, 0.4, 0.75), 0.15), smooth=False)
    foam = mat("foam", (1, 1, 1), 0.3)
    WAVES = [cube((0, 30.2 + k * 0.01, 0.03), (40, 0.2, 0.02), foam) for k in range(1)]
    for x in (-5.5, 6.0):
        for k in range(8): cyl((x + k * 0.06, 3 + k * 0.02, 0.25 + k * 0.5), 0.2 - k * 0.01, 0.5, mat("palm", (0.55, 0.38, 0.2), 0.8))
        for a in range(6): sph((x + 0.4 + 1.1 * math.cos(a), 3.2 + 1.1 * math.sin(a) * 0.6, 4.1 - 0.2 * (a % 2)), 0.7, mat("palmleaf", (0.1, 0.5, 0.15), 0.7), (1.6, 0.45, 0.12))
    for k in range(14): sph((random.uniform(-8, 8), random.uniform(-2, 6), 0.03), random.uniform(0.05, 0.12), mat("shell%d" % k, random.choice([(1, 0.8, 0.8), (1, 1, 0.9), (0.9, 0.7, 0.5)]), 0.4), (1, 1, 0.4), seg=12)
elif SET == "snow":
    SKY = (0.7, 0.82, 0.95)
    bpy.ops.mesh.primitive_plane_add(size=80); fin(bpy.context.object, groundmat("snow", (0.8, 0.85, 0.94), (0.93, 0.95, 1.0), 4), smooth=False)
    for x, y, r in ((-14, 22, 9), (2, 26, 11), (16, 20, 8)): sph((x, y, -r * 0.55), r, mat("shill%d" % x, (0.9, 0.93, 1.0), 0.7), (1.4, 1, 1))
    pm = mat("pine", (0.08, 0.32, 0.15), 0.8)
    for x, y, s in ((-4.5, 3, 1.3), (4.5, 3.5, 1.5), (-7, 7, 1.8), (7.5, 8, 2.0), (0.5, 9, 1.6)): pine(x, y, s, pm)
    FLAKES = [sph((random.uniform(-6, 6), random.uniform(-3, 5), random.uniform(0, 6)), 0.035, mat("flake", (1, 1, 1), 0.3, emit=0.6), seg=8) for _ in range(90)]
    FL0 = [f.location.copy() for f in FLAKES]
if night:
    MOON = sph((-6, 30, 14), 1.6, mat("moon", (1, 0.95, 0.75), 0.5, emit=4.0))
    random.seed(8)
    for k in range(80):
        a = random.uniform(-1.2, 1.2); e = random.uniform(0.15, 0.7); r = 60
        sph((r * math.sin(a), r * math.cos(a) * math.cos(e), r * math.sin(e)), 0.12, mat("sk%d" % (k % 3), (1, 1, 0.9), 0.5, emit=6.0), seg=8)

# ---------------- props ----------------
P = {}
def prop_root(name): e = empty("prop_" + name, HIDE); P[name] = e; return e
e = prop_root("balloon"); sph((0, 0, 0), 0.35, mat("balloon", (0.9, 0.08, 0.12), 0.15), (1, 1, 1.18), e); cone((0, 0, -0.43), 0.06, 0.08, mat("knot", (0.7, 0.05, 0.08)), parent=e); cyl((0, 0, -1.05), 0.008, 1.2, BLACK, parent=e)
e = prop_root("ball"); sph((0, 0, 0.25), 0.25, mat("ballw", tuple(COLS.get("ball", (1, 1, 1))), 0.3), parent=e); torus((0, 0, 0.25), 0.25, 0.04, mat("ballr", (0.9, 0.1, 0.1), 0.3), parent=e); torus((0, 0, 0.25), 0.25, 0.04, mat("ballb", (0.1, 0.3, 0.9), 0.3), (1.5708, 0, 0), e)
e = prop_root("cake"); cyl((0, 0, 0.2), 0.4, 0.4, mat("cakeb", (0.98, 0.9, 0.75), 0.6), parent=e); cyl((0, 0, 0.42), 0.41, 0.06, mat("cakei", (1, 0.55, 0.7), 0.4), parent=e)
for k in range(3): cyl((0.15 * (k - 1), 0, 0.6), 0.025, 0.3, mat("candle", (0.5, 0.8, 1), 0.5), parent=e); sph((0.15 * (k - 1), 0, 0.8), 0.04, mat("flame", (1, 0.7, 0.2), 0.5, emit=8), (1, 1, 1.6), e, 10)
sph((0, 0, 0.48), 0.06, mat("cherry", (0.9, 0.05, 0.1), 0.2), parent=e)
e = prop_root("gift"); cube((0, 0, 0.25), (0.5, 0.5, 0.5), mat("giftb", (0.2, 0.55, 0.95), 0.4), e); cube((0, 0, 0.25), (0.1, 0.52, 0.52), mat("ribbon", (1, 0.85, 0.2), 0.3), e); cube((0, 0, 0.25), (0.52, 0.1, 0.52), mat("ribbon2", (1, 0.85, 0.2), 0.3), e); torus((0, 0, 0.55), 0.1, 0.03, mat("bow", (1, 0.85, 0.2)), (0, 1.57, 0), e)
e = prop_root("umbrella"); cone((0, 0, 0.0), 1.2, 0.45, mat("umb", tuple(COLS.get("umbrella", (0.85, 0.04, 0.06))), 0.4), parent=e, v=8); cyl((0, 0, -0.8), 0.03, 1.6, BLACK, parent=e)
e = prop_root("star"); bpy.ops.mesh.primitive_ico_sphere_add(radius=0.25, subdivisions=1); fin(bpy.context.object, mat("bigstar", (1, 0.85, 0.2), 0.3, emit=5), e, smooth=False)
e = prop_root("flower"); cyl((0, 0, 0.3), 0.03, 0.6, mat("stem", (0.1, 0.5, 0.15)), parent=e)
for a in range(6): sph((0.13 * math.cos(a), 0.13 * math.sin(a) * 0.3, 0.65 + 0.13 * math.sin(a)), 0.09, mat("petal", tuple(COLS.get("petal", (1, 0.4, 0.6))), 0.4), (1, 0.4, 1), e, 12)
sph((0, -0.02, 0.65), 0.07, mat("fcenter", (1, 0.85, 0.2)), parent=e, seg=12)
e = prop_root("pot"); cone((0, 0, 0.2), 0.3, 0.4, mat("potm", (0.75, 0.35, 0.18), 0.7), parent=e, r2=0.22); cyl((0, 0, 0.38), 0.22, 0.04, mat("soil", (0.3, 0.18, 0.08)), parent=e)
e = prop_root("lantern")
for k in range(5): e2 = empty("lan%d" % k, HIDE); P["lantern%d" % k] = e2; sph((0, 0, 0), 0.25, mat("lanm%d" % k, [(1, 0.3, 0.2), (1, 0.7, 0.1), (0.9, 0.3, 0.7), (0.3, 0.7, 1), (0.5, 1, 0.4)][k], 0.4, emit=4.0), (1, 1, 1.3), e2); cyl((0, 0, 0.4), 0.005, 0.5, BLACK, parent=e2)
e = prop_root("castle"); sm = mat("sandc", (0.9, 0.75, 0.45), 0.9)
cube((0, 0, 0.25), (1.0, 0.7, 0.5), sm, e)
for dx in (-0.5, 0.5): cyl((dx, 0, 0.55), 0.18, 0.6, sm, parent=e); cone((dx, 0, 0.95), 0.2, 0.25, mat("flagr", (0.95, 0.2, 0.2)), parent=e)
cyl((0, 0, 0.7), 0.22, 0.4, sm, parent=e); cone((0, 0, 1.0), 0.24, 0.3, sm, parent=e)
e = prop_root("snowman"); sw = mat("snowm", (1, 1, 1), 0.6)
sph((0, 0, 0.5), 0.5, sw, parent=e); sph((0, 0, 1.25), 0.38, sw, parent=e); sph((0, 0, 1.85), 0.28, sw, parent=e)
cone((0, -0.32, 1.85), 0.05, 0.3, mat("carrot", (1, 0.5, 0.1)), (1.57, 0, 0), e); sph((-0.1, -0.24, 1.95), 0.035, BLACK, parent=e); sph((0.1, -0.24, 1.95), 0.035, BLACK, parent=e)
e = prop_root("hat"); cyl((0, 0, 0.05), 0.35, 0.05, mat("hatm", (0.85, 0.15, 0.2), 0.5), parent=e); cyl((0, 0, 0.25), 0.22, 0.4, mat("hatm2", (0.85, 0.15, 0.2), 0.5), parent=e)
e = prop_root("scarf"); torus((0, 0, 0), 0.32, 0.08, mat("scarfm", (0.2, 0.5, 1), 0.6), parent=e)
e = prop_root("shell"); sph((0, 0, 0.1), 0.25, mat("shellm", (1, 0.75, 0.7), 0.3), (1, 0.8, 0.5), e)
for k in range(5): cyl((-0.16 + k * 0.08, -0.02, 0.15), 0.012, 0.3, mat("shelll", (0.9, 0.55, 0.5)), (0.3, 0, 0), e, 8)
e = prop_root("book"); cube((0, 0, 0.03), (0.6, 0.45, 0.06), mat("bookc", (0.2, 0.4, 0.9), 0.5), e); cube((0, 0, 0.065), (0.56, 0.42, 0.02), WHITE, e)
e = prop_root("blocks")
for k in range(6): e2 = empty("blk%d" % k, HIDE); P["blk%d" % k] = e2; cube((0, 0, 0.2), (0.4, 0.4, 0.4), mat("blkm%d" % k, [(0.95, 0.25, 0.25), (0.2, 0.5, 0.95), (1, 0.8, 0.1), (0.2, 0.75, 0.3), (0.8, 0.4, 0.9), (1, 0.55, 0.15)][k], 0.4), e2)
e = prop_root("sprout"); SPROUT = e; cyl((0, 0, 0.5), 0.04, 1.0, mat("sstem", (0.15, 0.55, 0.2)), parent=e)
for s in (-1, 1): sph((s * 0.18, 0, 0.6), 0.15, mat("sleaf", (0.2, 0.65, 0.25)), (1.3, 0.3, 0.6), e, 16)
SPFL = empty("sprout_fl", (0, 0, 1.05), e)
for a in range(6): sph((0.18 * math.cos(a), 0, 0.18 * math.sin(a)), 0.12, mat("spet", (1, 0.75, 0.2), 0.4), (1, 0.4, 1), SPFL, 12)
sph((0, -0.03, 0), 0.1, mat("spc", (0.6, 0.3, 0.1)), parent=SPFL, seg=12)
FX = dict(stars=[], hearts=[], notes=[], drops=[], zz=[])
for k in range(5):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=0.07, subdivisions=1); FX["stars"].append(fin(bpy.context.object, mat("st%d" % k, (1, 0.85, 0.2), 0.3, emit=3.0), smooth=False))
for k in range(3): FX["hearts"].append(sph(HIDE, 0.09, mat("hr%d" % k, (1, 0.2, 0.35), 0.3, emit=1.5), seg=12))
for k in range(4): FX["notes"].append(sph(HIDE, 0.08, mat("nt%d" % k, (0.5, 0.3, 1.0), 0.3, emit=1.5), (1, 0.6, 1), seg=12))
for k in range(60): FX["drops"].append(cyl(HIDE, 0.012, 0.25, mat("rain", (0.6, 0.8, 1), 0.1), v=6))
for k in range(3): FX["zz"].append(sph(HIDE, 0.07, mat("zz%d" % k, (0.6, 0.6, 1), 0.3, emit=1.0), seg=10))

H = character(PLAN["H"], "hero"); F = character(PLAN["F"], "friend")

# ---------------- light / world / render ----------------
bpy.ops.object.light_add(type='SUN', location=(4, -4, 8)); SUN = bpy.context.object; SUN.data.energy = 0.25 if night else (1.15 if SET == 'beach' else (1.5 if SET == 'snow' else 2.3)); SUN.rotation_euler = (0.75, 0.25, 0.7); SUN.data.angle = 0.2
if night: SUN.data.color = (0.6, 0.7, 1.0)
bpy.ops.object.light_add(type='AREA', location=(-3, -5, 4)); FILL = bpy.context.object; FILL.data.energy = 60 if night else (70 if SET in ('beach', 'snow') else 120); FILL.data.size = 6; FILL.rotation_euler = (1.0, 0, -0.5)
if night: FILL.data.color = (0.7, 0.75, 1.0)
bpy.ops.object.camera_add(location=(0, -7, 2)); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 45; cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 1.4
tgt = empty("target", (0, 0, 1.1)); con = cam.constraints.new("TRACK_TO"); con.target = tgt; con.track_axis = "TRACK_NEGATIVE_Z"; con.up_axis = "UP_Y"; cam.data.dof.focus_object = tgt
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree; bgn = nt.nodes["Background"]
bgn.inputs[0].default_value = ((0.02, 0.03, 0.09, 1) if night else (*SKY, 1)); bgn.inputs[1].default_value = 1.0
sc.render.engine = 'BLENDER_EEVEE'; ee = sc.eevee
ee.taa_render_samples = PLAN.get("samples", 12); ee.use_gtao = True; ee.gtao_distance = 0.6; ee.use_bloom = True; ee.bloom_intensity = 0.05 if not night else 0.12; ee.use_soft_shadows = True; ee.shadow_cascade_size = '1024'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'; sc.view_settings.exposure = -0.1
sc.render.resolution_x, sc.render.resolution_y = PLAN["w"], PLAN["h"]
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92; sc.render.filepath = OUT + "/f_"; sc.render.use_overwrite = False

# ---------------- animation ----------------
def ease(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)
def lerp(a, b, u): return tuple(x + (y - x) * u for x, y in zip(a, b))
STARTS = []; acc = 0.0
for s in SCN: STARTS.append(acc); acc += s["dur"]
TOTAL = acc
OFF = (12, 3, 0)
def pose(C, t, loc, bounce=0.0, talk=False, mood="happy", wave=0.0, look=(0, 0), squash=1.0, spin=0.0, both=False, roll=0.0):
    C["root"].location = loc; C["root"].rotation_euler = (0, roll, spin)
    b = abs(math.sin(t * 6)) * bounce
    C["body"].location = (0, 0, b); C["body"].scale = (1 / math.sqrt(squash), 1 / math.sqrt(squash), squash)
    C["head"].rotation_euler = (look[1] + 0.05 * math.sin(t * 1.7) - (0.25 if mood == "sad" else 0), 0.08 * math.sin(t * 1.3), look[0])
    if mood == "laugh": b += 0.05 * abs(math.sin(t * 16)); C["body"].location = (0, 0, b)
    blink = 0.1 if (t % 3.1) < 0.12 or mood in ("joy", "sleep", "laugh") else 1.0
    if mood == "dizzy": blink = 0.5
    C["eyes"].scale = (1, 1, blink)
    C["mouth"].scale = (1.2, 0.4, 0.35 + (0.5 * abs(math.sin(t * 14)) if talk else (0.3 if mood == "joy" else (0.45 + 0.2 * abs(math.sin(t * 16)) if mood == "laugh" else (0.55 if mood == "shock" else (0.05 if mood == "sad" else 0.0))))))
    C["tail"].rotation_euler = (0.2, 0, (0.15 if mood == "sad" else 0.6) * math.sin(t * 4))
    for s, p in C["paws"].items():
        if (s == 1 or both) and wave > 0: p.location = (s * 0.55, -0.15, 0.75 + 0.55 * wave); p.rotation_euler = (0, 0.4 * math.sin(t * 10) * wave, 0)
        else: p.location = (s * 0.5, -0.15, 0.75); p.rotation_euler = (0, 0, 0)
def wear_pos(C):
    r = C["root"].location; b = C["body"].location.z
    return (r.x, r.y - 0.02, r.z + b + WEAR[0]), (r.x, r.y, r.z + b + WEAR[1])
WEAR = (1.02, 1.72)
def paw_world(C, s=1):
    r = C["root"].location; b = C["body"].location; up = 0.55 if C["paws"][s].location.z > 0.9 else 0
    return (r.x + s * 0.55, r.y - 0.25, r.z + b.z + 0.75 + up)
def fx_stars(c, t, on=True, r=0.6):
    for k, s in enumerate(FX["stars"]):
        a = t * 4 + k * 1.256; s.location = (c[0] + r * math.cos(a), c[1] + r * 0.4 * math.sin(a), c[2] + 0.1 * math.sin(t * 6 + k)) if on else HIDE; s.rotation_euler = (t * 3, t * 2, 0)
def fx_rise(lst, c, t, on=True, spread=0.5, h=1.2):
    for k, o in enumerate(lst): o.location = (c[0] - spread + k * spread * 2 / max(1, len(lst) - 1), c[1] - 0.3, c[2] + ((t * 0.6 + k * 0.33) % 1.0) * h) if on else HIDE
def fx_rain(t, on=True):
    for k, o in enumerate(FX["drops"]):
        x = ((k * 37) % 100) / 100 * 10 - 5; y = ((k * 53) % 100) / 100 * 5 - 2; z = 6 - ((t * 7 + k * 0.17) % 6)
        o.location = (x, y, z) if on else HIDE
def cam_to(p0, p1, l0, l1, u): cam.location = lerp(p0, p1, ease(u)); tgt.location = lerp(l0, l1, ease(u))
def hide_all():
    for k, o in P.items(): o.location = HIDE
    for lst in FX.values():
        for o in lst: o.location = HIDE

def update(scene, *_):
    t = scene.frame_current / FPS
    i = max(k for k in range(len(SCN)) if STARTS[k] <= t + 1e-6) if t < TOTAL else len(SCN) - 1
    S = SCN[i]; tl = t - STARTS[i]; u = tl / S["dur"]; who = None; o = S.get("o", {})
    for s0, L2, w_ in S["segs"]:
        if s0 <= tl < s0 + L2: who = w_
    th, tf = who == "H", who == "F"; k = S["type"]; hide_all()
    pr = o.get("prop"); sway = 0.1 * math.sin(t * 1.5)
    if SET == "snow":
        for f, l0 in zip(FLAKES, FL0): f.location = (l0.x + 0.2 * math.sin(t + l0.y), l0.y, (l0.z - t * 0.6) % 6)
    if PLAN.get("lanterns"):
        for j in range(5): P["lantern%d" % j].location = (-3 + j * 1.5, 1.5 + (j % 2), 2.6 + 0.15 * math.sin(t * 1.2 + j))
    mh, mf = o.get("mh", "happy"), o.get("mf", "happy")
    if k == "intro":
        pose(H, t, (-0.4, 0, 0), bounce=0.08, talk=th, wave=1.0 if u > 0.4 else 0, mood=mh); pose(F, t, OFF)
        if pr: P[pr].location = (1.4, -0.3, 0) if pr not in ("balloon", "star") else (0.2 + 0.08 * math.sin(t * 2), -0.1, 2.85)
        cam_to((2.5, -8, 2.6), (1.0, -6.2, 1.8), (0, 0, 1.4), (-0.4, 0, 1.2), u)
    elif k == "arrive":
        pose(H, t, (-0.9, 0, 0), talk=th, look=(-0.45, 0), mood=mh)
        x = 6 - 4.8 * ease(u * 1.6); pose(F, t, (x, -0.1, 0), bounce=0.12 if u < 0.6 else 0.03, talk=tf, look=(0.45, 0), mood=mf, wave=1.0 if u > 0.65 else 0)
        if pr: p = paw_world(F); P[pr].location = (p[0] - 0.2, p[1] - 0.15, p[2] - 0.1) if pr != "balloon" else (p[0], p[1], p[2] + 1.6)
        cam_to((0.5, -8.2, 2.2), (0.3, -7.2, 1.9), (1.5, 0, 1.2), (0.1, 0, 1.2), u)
    elif k == "duo":
        pose(H, t, (-0.95, 0, 0), talk=th, mood=mh, look=(-0.3 if tf else -0.15, 0), wave=o.get("wave", 0))
        pose(F, t, (0.95, 0, 0), talk=tf, mood=mf, look=(0.3 if th else 0.15, 0))
        if pr: P[pr].location = (0, -0.8, 0) if pr not in ("balloon", "star") else (0, -0.3, 2.6 + 0.1 * math.sin(t * 2))
        if mh == "sad": fx_rise(FX["drops"][:2], (-0.75, -0.3, 1.5), t, True, 0.15, -0.6)
        a = -0.25 + 0.5 * u if o.get("orbit") else 0.0
        cam.location = (6.4 * math.sin(a), -6.4 * math.cos(a), 1.8); tgt.location = (0, 0, 1.25)
    elif k == "walk":
        x = -3 + 5 * u; b = 0.1
        pose(H, t, (x, 0, 0), bounce=b, talk=th, mood=mh, spin=-0.25); pose(F, t, (x - 1.5, 0.3, 0), bounce=b, talk=tf, mood=mf, spin=-0.25)
        if pr: P[pr].location = paw_world(H) if pr != "balloon" else (x + 0.4, -0.2, 2.9)
        cam.location = (x + 0.5, -7, 2.0); tgt.location = (x - 0.5, 0, 1.2)
    elif k == "jump":
        pose(F, t, OFF if not o.get("withF") else (2.6, 0.5, 0), mood="sad" if u > 0.6 else "happy", look=(0.4, 0))
        if u < 0.25: pose(H, t, (-0.8, 0, 0), squash=1 - 0.15 * ease(u / 0.25), look=(0.2, -0.4), mood=mh)
        elif u < 0.55: v = (u - 0.25) / 0.3; pose(H, t, (-0.8 + v * 1.6, 0, math.sin(v * math.pi) * 1.7), squash=1.1, wave=1.0, look=(0, -0.5), mood="happy")
        else:
            v = min(1, (u - 0.55) / 0.1)
            if o.get("fall", True): pose(H, t, (0.8, 0, 0), mood="dizzy", talk=th, roll=1.4 * v, spin=0.3); fx_stars((0.8, -0.1, 0.9 + 0.3 * (1 - v)), t)
            else: pose(H, t, (0.8, 0, 0), mood="joy", talk=th, wave=1.0)
        if pr: P[pr].location = (0.2 + sway, -0.1, 3.0 + 1.2 * ease((u - 0.3) * 2.5)) if pr == "balloon" else (0.8, -0.1, 3.0)
        cam_to((0, -7.6, 2.4), (0.4, -7, 2.2), (0, 0, 1.6), (0.6, 0, 1.2), u)
    elif k == "give":
        pose(H, t, (-0.95, 0, 0), talk=th, wave=1.0 if u < 0.6 else 0, mood=mh, look=(-0.3, 0))
        v = ease((u - 0.15) / 0.5); pose(F, t, (0.95, 0, 0), talk=tf, mood="joy" if v >= 1 else mf, wave=1.0 if v >= 1 else 0, look=(0.3, 0))
        if pr:
            a = paw_world(H); b = (0.95 - 0.55, -0.25, 1.3); p = lerp(a, b, v); P[pr].location = (p[0], p[1], p[2] + math.sin(v * math.pi) * 0.5)
            if o.get("to") == "snowman": P[pr].location = lerp(a, (0, 1.45, 1.58), v)
            if o.get("hat2"): P["hat"].location = lerp(paw_world(F, -1), (0, 1.6, 2.1), v)
            if o.get("to") == "H":
                nk, hp = wear_pos(H); P[pr].location = lerp(paw_world(F, -1), hp if pr == "hat" else nk, v)
                if o.get("hat2"): P["hat"].location = lerp(paw_world(F, 1), hp, ease((u - 0.35) / 0.45))
        if v >= 1: fx_rise(FX["hearts"], (0, 0, 2.0), t)
        cam_to((0.8, -6.6, 1.9), (-0.3, -6.2, 1.8), (0, 0, 1.3), (0, 0, 1.35), u)
    elif k == "find":
        spot = (1.8, -0.6, 0); x = -2 + 3.2 * ease(u * 1.6)
        held = u > 0.7
        pose(H, t, (x, -0.2, 0), bounce=0.1 if u < 0.6 else 0, talk=th, mood="joy" if held else mh, wave=1.0 if held else 0, look=(0.3, 0))
        pose(F, t, OFF if not o.get("withF") else (-2.6, 0.4, 0), mood=mf, talk=tf)
        if pr: P[pr].location = paw_world(H) if held else spot
        if not held: fx_stars((spot[0], spot[1], 0.6), t, True, 0.45)
        cam_to((0.5, -7.2, 2.2), (1.0, -5.8, 1.7), (0, 0, 1.0), (1.2, 0, 1.2), u)
    elif k == "dance":
        for C, x, ph, tk, m in ((H, -0.9, 0, th, mh), (F, 0.9, 1.2, tf, mf)):
            pose(C, t + ph, (x, 0, 0.0), bounce=0.25, talk=tk, mood="joy" if not tk else m, wave=1.0, both=True, spin=0.4 * math.sin(t * 3 + ph))
        fx_rise(FX["notes"], (0, 0, 2.4), t, True, 1.2, 1.0)
        a = 0.6 * math.sin(t * 0.4); cam.location = (6.8 * math.sin(a), -6.8 * math.cos(a), 2.0); tgt.location = (0, 0, 1.2)
        if pr: P[pr].location = (0, -0.6, 0)
    elif k == "ball":
        pose(H, t, (-1.5, 0, 0), talk=th, mood=mh, look=(-0.3, 0)); pose(F, t, (1.5, 0, 0), talk=tf, mood=mf, look=(0.3, 0))
        ph = (t * 0.7) % 1; fwd = int(t * 0.7) % 2 == 0; x = -1.0 + (ph if fwd else 1 - ph) * 2.0
        P["ball"].location = (x, -0.3, math.sin(ph * math.pi) * 1.6); P["ball"].rotation_euler = (t * 5, 0, 0)
        cam_to((0, -7.6, 2.2), (0.6, -7.2, 2.0), (0, 0, 1.0), (0, 0, 1.2), u)
    elif k == "sleep":
        pose(H, t, (-0.8, 0, 0), mood="sleep", squash=0.92); pose(F, t, (0.8, 0, 0), mood="sleep", squash=0.92)
        fx_rise(FX["zz"], (-0.6, 0, 2.2), t, True, 0.3, 0.9)
        if pr: P[pr].location = (0, -0.3, 2.8 + 0.1 * math.sin(t))
        cam_to((0, -6.4, 1.6), (0, -5.6, 1.6), (0, 0, 1.1), (0, 0, 1.1), u)
    elif k == "build":
        pose(H, t, (-1.4, 0, 0), talk=th, mood=mh, wave=1.0 if (t % 1) < 0.5 else 0.3, look=(-0.3, 0)); pose(F, t, (1.4, 0, 0) if o.get("withF") else OFF, talk=tf, mood=mf, wave=0.5, look=(0.3, 0))
        what = o.get("what", "blocks"); v = ease(u * 1.3)
        if what == "blocks":
            n = min(6, int(u * 7) + 1)
            for j in range(n): P["blk%d" % j].location = ((j % 2) * 0.12 - 0.06, -0.3, j * 0.42)
        else: P[what].location = (0, -0.4, 0); P[what].scale = (max(0.05, v), max(0.05, v), max(0.05, v))
        if u > 0.85: fx_stars((0, -0.4, 1.6), t, True, 0.9)
        cam_to((1.5, -7.2, 2.6), (0.2, -6.2, 2.0), (0, 0, 1.0), (0, 0, 1.1), u)
    elif k == "plant":
        pose(H, t, (-1.2, 0, 0), talk=th, mood=mh, look=(-0.35, 0)); pose(F, t, (1.3, 0, 0) if o.get("withF") else OFF, talk=tf, mood=mf, look=(0.35, 0))
        P["pot"].location = (0, -0.5, 0); g = o.get("g0", 0) + (o.get("g1", 1) - o.get("g0", 0)) * ease(u)
        SPROUT.location = (0, -0.5, 0.38); SPROUT.scale = (max(0.05, g), max(0.05, g), max(0.05, g)); SPFL.scale = (1, 1, 1) if g > 0.9 else (0.01, 0.01, 0.01)
        if o.get("rain"): fx_rain(t)
        if g > 0.95: fx_stars((0, -0.5, 1.5), t, True, 0.5)
        cam_to((0.6, -5.8, 1.7), (0.0, -5.0, 1.5), (0, -0.4, 0.9), (0, -0.4, 0.95), u)
    elif k == "rain":
        fx_rain(t); um = o.get("umbrella", True)
        pose(H, t, (-0.5, 0, 0), talk=th, mood=mh, squash=0.95); pose(F, t, (0.55, 0, 0), talk=tf, mood=mf, squash=0.95)
        if um: P["umbrella"].location = (0, -0.1, 2.9 + 0.03 * math.sin(t * 3))
        cam_to((0, -7, 2.0), (0.4, -6.2, 1.9), (0, 0, 1.4), (0, 0, 1.6), u)
    elif k == "wish":
        pose(H, t, (-0.7, 0, 0), talk=th, mood=mh, look=(0, -0.45), wave=1.0 if u > 0.5 else 0); pose(F, t, (0.7, 0, 0), talk=tf, mood=mf, look=(0, -0.45))
        a = (t * 0.35) % 1; P["star"].location = (-6 + 12 * a, 8, 7 - 3 * a); P["star"].rotation_euler = (t, t, 0)
        cam_to((0, -6.4, 0.9), (0, -6.0, 0.8), (0, 0, 2.6), (0, 0, 2.9), u)
    elif k == "end":
        a = u * 1.2 - 0.6
        pose(H, t, (-0.8, 0, 0), bounce=0.15, talk=th, wave=1.0, mood="joy" if not th else "happy"); pose(F, t, (0.8, 0, 0), bounce=0.15, talk=tf, wave=1.0, mood="joy" if not tf else "happy")
        if pr: P[pr].location = (0, -0.4, 0) if pr not in ("balloon", "star") else (-0.25 + 0.08 * math.sin(t * 2), -0.1, 2.85)
        fx_rise(FX["hearts"], (0, 0, 2.4), t)
        cam.location = (7.2 * math.sin(a), -7.2 * math.cos(a), 2.1); tgt.location = (0, 0, 1.3)
    for key in ("castle", "snowman", "pot"):
        if o.get("keep_" + key) and P[key].location.z < -1:
            P[key].location = (o.get("keep_x", 0), -0.4 if key != "snowman" else 1.6, 0); sz = o.get("keep_scale", 1.0); P[key].scale = (1, 1, sz)
    if o.get("wear"):
        nk, hp = wear_pos(H); P["hat"].location = hp
        if o.get("wear") != "hat": P["scarf"].location = nk
    if o.get("dressed"): P["scarf"].location = (0, 1.45, 1.58); P["hat"].location = (0, 1.6, 2.1)

bpy.app.handlers.frame_change_pre.append(update)
sc.frame_start = int(argv[2]) if len(argv) > 2 else 0
sc.frame_end = int(argv[3]) if len(argv) > 3 else int(TOTAL * FPS) - 1
bpy.ops.render.render(animation=True)
