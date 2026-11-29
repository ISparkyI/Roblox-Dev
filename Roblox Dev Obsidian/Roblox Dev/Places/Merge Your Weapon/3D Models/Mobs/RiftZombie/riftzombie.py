import sys; sys.path.insert(0, '/home/claude/mobs2/build')
from lib import *
reset()
# Rift Zombie (World 2, Zone 11 Portal Ruins): grey-lilac zombie torn by space rifts - violet glowing cracks on the body
SKIN, SKIN2 = mat('Z11Skin', '#9C94B4'), mat('Z11Skin2', '#7C7494')
JACK, JACK2, SHIRT = mat('RZJacket', '#2E3450'), mat('RZJacket2', '#20243A'), mat('RZShirt', '#5C6680')
PANTS, SHOE, BELT = mat('RZPants', '#3C344C'), mat('RZShoe', '#18161E'), mat('RZBelt', '#4A3A2A')
RIFT, RIFT2 = mat('RZRift', '#B44CFF', 2.5), mat('RZRiftCore', '#E8C8FF', 2.0)
DARK, EYE, TEETH, MOUTH, HAIR = mat('Z11Dark', '#120E1C'), mat('RZEye', '#D27CFF', 2.5), mat('Z11Teeth', '#DCD6C4'), mat('Z11Mouth', '#26142A'), mat('RZHair', '#2A2436')
import math
def crack(o, m, pts, y, w=0.11, axis='y'):
    # connected zig-zag of glowing segments on a face (pts in (a, z): a = x on front/back faces, y on side faces)
    for (a1, z1), (a2, z2) in zip(pts, pts[1:]):
        L = math.hypot(a2 - a1, z2 - z1) + w * 0.9
        ang = math.degrees(math.atan2(a2 - a1, z2 - z1))
        if axis == 'y': o.box(m, ((a1 + a2) / 2, y, (z1 + z2) / 2), (w, 0.03, L), rot=(0, ang, 0))
        else: o.box(m, (y, (a1 + a2) / 2, (z1 + z2) / 2), (0.03, w, L), rot=(-ang, 0, 0))
t = Obj('Torso')
t.box(SHIRT, (0, 0, 3.05), (2.0, 1.08, 2.1))
t.box(JACK, (-0.68, 0, 3.08), (0.68, 1.16, 2.06)).box(JACK, (0.68, 0, 3.08), (0.68, 1.16, 2.06))     # open jacket
t.box(JACK, (0, 0.06, 3.08), (2.08, 1.06, 2.06))
t.box(JACK2, (-0.66, -0.6, 3.75), (0.5, 0.04, 0.5), rot=(0, 18, 0)).box(JACK2, (0.66, -0.6, 3.75), (0.5, 0.04, 0.5), rot=(0, -18, 0))  # lapels
for x, w in ((-0.9, 0.28), (-0.55, 0.22), (0.62, 0.3), (0.95, 0.2)): t.box(JACK2, (x, -0.02, 1.98), (w, 1.14, 0.22))  # ragged hem
t.box(BELT, (0, 0, 2.08), (2.04, 1.1, 0.2))
# rift cracks: one big zig-zag across the chest (bright core in the middle), one over the back
crack(t, RIFT, [(-0.35, 3.85), (-0.05, 3.5), (-0.25, 3.15), (0.15, 2.85), (-0.05, 2.5), (0.2, 2.25)], -0.555)
crack(t, RIFT, [(-0.25, 3.15), (-0.55, 2.95)], -0.555, w=0.08)
t.box(RIFT2, (-0.25, -0.575, 3.15), (0.16, 0.03, 0.16))
crack(t, RIFT, [(0.6, 3.9), (0.3, 3.45), (0.55, 3.0), (0.2, 2.6)], 0.575)
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.56, 1.44, 1.54))
h.box(SKIN2, (0, -0.78, 4.74), (0.24, 0.14, 0.3))
for x in (-0.36, 0.36): h.box(DARK, (x, -0.73, 4.98), (0.42, 0.04, 0.32)).box(EYE, (x, -0.755, 4.98), (0.18, 0.03, 0.14))
h.box(MOUTH, (0.05, -0.73, 4.42), (0.86, 0.04, 0.22))
for x in (-0.28, 0.0, 0.3): h.box(TEETH, (x, -0.745, 4.47), (0.12, 0.03, 0.1))
# crack from the jaw up the left cheek, around the eye to the forehead + over the side
crack(h, RIFT, [(0.62, 4.25), (0.7, 4.55), (0.62, 4.75), (0.7, 5.25), (0.5, 5.5)], -0.735, w=0.09)
crack(h, RIFT, [(0.3, 4.4), (0.0, 4.6)], 0.725, w=0.08, axis='x') if False else None
crack(h, RIFT, [(-0.4, 4.5), (-0.1, 4.75), (-0.3, 5.1)], 0.785, w=0.08, axis='x')
h.build()
c = Obj('Hat')     # messy hair
c.box(HAIR, (0, 0.06, 5.67), (1.6, 1.5, 0.22))
for (x, y, a) in ((-0.5, -0.4, 12), (0.1, -0.5, -10), (0.55, -0.3, 18), (-0.2, 0.3, -14), (0.4, 0.45, 8)):
    c.box(HAIR, (x, y, 5.86), (0.42, 0.42, 0.26), rot=(a, a / 2, 0))
c.build()
def arm(name, sx, torn):
    a = Obj(name); x = 1.47 * sx
    a.box(JACK, (x, 0, 3.35), (1.06, 1.06, 1.5)).box(JACK2, (x, 0, 2.62), (1.1, 1.1, 0.18))
    if torn:   # sleeve ripped off at the elbow: bare cracked forearm
        a.box(SKIN, (x, 0, 1.95), (0.92, 0.92, 1.2))
        crack(a, RIFT, [(x - 0.2, 2.45), (x + 0.15, 2.15), (x - 0.1, 1.85), (x + 0.2, 1.5)], -0.475, w=0.09)
        crack(a, RIFT, [(-0.3, 2.4), (0.1, 2.0), (-0.15, 1.6)], x - 0.475 * sx, w=0.09, axis='x')
    else:
        a.box(JACK, (x, 0, 2.15), (1.04, 1.04, 0.95)).box(SKIN, (x, 0, 1.62), (0.92, 0.92, 0.3))
    a.box(SKIN, (x, 0, 1.25), (0.9, 0.9, 0.45))
    for dx in (-0.28, 0, 0.28): a.box(SKIN2, (x + dx, -0.14, 0.92), (0.2, 0.5, 0.3))
    a.build()
arm('RightArm', 1, False); arm('LeftArm', -1, True)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(PANTS, (x, 0, 1.15), (1.04, 1.1, 1.7))
    l.box(JACK2, (x + 0.1 * sx, -0.56, 1.3), (0.4, 0.04, 0.3))       # patch / tear
    l.box(SHOE, (x, -0.08, 0.2), (1.08, 1.3, 0.4))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs11/out_models/myw_riftzombie.glb')
print(render_preview('/home/claude/mobs11/out_models/rz.png', center=(0, 0, 3.2), dist=12))
