"""Generischer Energie-Container, Kamerafahrt. Aufruf: python container.py ZIELORDNER [FRAMES] [STILLFRAME]"""
import math, sys
from pathlib import Path
import bpy

out, frames = Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 105
still = int(sys.argv[3]) if len(sys.argv) > 3 else None
bpy.ops.wm.read_factory_settings(use_empty=True)
scn = bpy.context.scene


def mat(name, rgb, rough=0.5, metal=0.0, glow=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = rough, metal
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = glow
    return m


def box(pos, size, m, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=pos)
    o = bpy.context.object
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = o.modifiers.new("b", "BEVEL")
        mod.width, mod.segments = bevel, 3
    o.data.materials.append(m)
    return o


weiss, dunkel = mat("Lack", (0.62, 0.66, 0.7), 0.4), mat("Dunkel", (0.02, 0.025, 0.03), 0.6)
amber, gruen = mat("Amber", (1, 0.38, 0.02), glow=9), mat("Gruen", (0.05, 1, 0.3), glow=12)
boden, kabel = mat("Boden", (0.018, 0.024, 0.032), 0.28), mat("Kabel", (0.01, 0.01, 0.01), 0.45)

box((0, 0, -0.05), (60, 60, 0.1), boden)
box((0, 0, 1.45), (6, 2.4, 2.5), weiss, 0.04)
box((0, 0, 0.12), (6.05, 2.45, 0.2), dunkel, 0.02)
box((0, 0, 2.72), (6.05, 2.45, 0.1), dunkel, 0.02)
for i in range(22):                                   # Sicken, linke Haelfte
    box((-2.85 + i * 0.145, -1.21, 1.45), (0.07, 0.05, 2.25), weiss, 0.015)
for x in (1.05, 2.2):                                 # Tueren mit Lueftungsgitter
    box((x, -1.215, 1.4), (1.05, 0.05, 2.2), weiss, 0.02)
    for k in range(9):
        box((x, -1.25, 1.75 + k * 0.07), (0.75, 0.03, 0.035), dunkel)
    box((x + 0.4, -1.27, 1.25), (0.05, 0.06, 0.3), dunkel, 0.01)
    box((x, -1.25, 1.5), (0.1, 0.03, 0.05), gruen)
box((0, -1.24, 2.62), (5.8, 0.03, 0.035), amber)
for k in range(4):                                    # Kabel
    c = bpy.data.curves.new("k", "CURVE")
    c.dimensions, c.bevel_depth, c.bevel_resolution = "3D", 0.045, 4
    # senkrecht aus der Tuer, auf den Boden, dann im Bogen nach rechts aus dem Bild
    x0, r0 = 2.35 - k * 0.16, 1.0 + k * 0.16
    bogen = [(x0, -1.2 - 0.5 * t, 0.06 + 0.3 * (1 - t) ** 2) for t in (i / 12 for i in range(13))]
    bogen += [(x0 + r0 * (1 - math.cos(w)), -1.7 - r0 * math.sin(w), 0.06) for w in (i / 16 * math.pi / 2 for i in range(1, 17))]
    bogen.append((25, bogen[-1][1], 0.06))
    s = c.splines.new("POLY")
    s.points.add(len(bogen) - 1)
    for p, co in zip(s.points, bogen):
        p.co = (*co, 1)
    c.materials.append(kabel)
    scn.collection.objects.link(bpy.data.objects.new("k", c))


def area(pos, rot, energy, size, rgb):
    l = bpy.data.lights.new("l", "AREA")
    l.energy, l.size, l.color = energy, size, rgb
    o = bpy.data.objects.new("l", l)
    o.location, o.rotation_euler = pos, rot
    scn.collection.objects.link(o)


area((-5, -6, 6), (math.radians(50), 0, math.radians(-40)), 700, 4, (0.75, 0.87, 1))
area((6, 3, 5), (math.radians(-55), 0, math.radians(-60)), 900, 3, (1, 0.6, 0.3))
w = scn.world = bpy.data.worlds.new("w")
w.use_nodes = True
next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs[0].default_value = (0.006, 0.009, 0.014, 1)

ziel = bpy.data.objects.new("ziel", None)
ziel.location = (0, 0, 1.5)
pivot = bpy.data.objects.new("pivot", None)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
for o in (ziel, pivot, cam):
    scn.collection.objects.link(o)
cam.parent, cam.location, cam.data.lens = pivot, (0, -15.5, 3.4), 42
tr = cam.constraints.new("TRACK_TO")
tr.target, tr.track_axis, tr.up_axis = ziel, "TRACK_NEGATIVE_Z", "UP_Y"
for f, deg in ((1, -42), (frames, 38)):
    pivot.rotation_euler.z = math.radians(deg)
    pivot.keyframe_insert("rotation_euler", index=2, frame=f)

scn.camera, scn.frame_start, scn.frame_end = cam, 1, frames
r = scn.render
r.engine, r.fps = "CYCLES", 30
r.resolution_x, r.resolution_y, r.use_persistent_data = 720, 1280, True
scn.cycles.samples, scn.cycles.use_denoising, scn.cycles.max_bounces = 12, True, 4
r.image_settings.file_format = "PNG"
r.filepath = str(out / "f_")
if still:
    scn.frame_set(still)
    r.filepath += f"{still:04d}"
    bpy.ops.render.render(write_still=True)
else:
    bpy.ops.render.render(animation=True)
