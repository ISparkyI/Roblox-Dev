import sys, math; sys.path.insert(0, '/home/claude/mobs2/build')
from lib import *
reset()
# Rift Walker (World 2, Zone 11 boss): hooded rift mage - long dark-violet robe, navy-lined cape, a glowing RIFT in the chest,
# crystal shards on the shoulders, cyan eyes inside the hood. In game x1.5.
SKIN, SKIN2 = mat('RWSkin', '#8E86AA'), mat('RWSkin2', '#6C6488')
ROBE, ROBE2, TRIM = mat('RWRobe', '#2A1E44'), mat('RWRobe2', '#1C1430'), mat('RWTrim', '#C9A44A')
LINING, HOOD = mat('RWLining', '#1E2E66'), mat('RWHood', '#22183A')
RIFT, CORE, CRYS = mat('RWRift', '#B44CFF', 2.5), mat('RWCore', '#F0DCFF', 3.0), mat('RWCrystal', '#8A5CFF', 1.2)
DARK, EYE, BOOT = mat('RWDark', '#0C0814'), mat('RWEye', '#6CF0FF', 3.0), mat('RWBoot', '#16121E')
def crack(o, m, pts, y, w=0.11):
    for (a1, z1), (a2, z2) in zip(pts, pts[1:]):
        L = math.hypot(a2 - a1, z2 - z1) + w * 0.9
        o.box(m, ((a1 + a2) / 2, y, (z1 + z2) / 2), (w, 0.03, L), rot=(0, math.degrees(math.atan2(a2 - a1, z2 - z1)), 0))
t = Obj('Torso')
t.box(ROBE, (0, 0, 3.05), (2.04, 1.1, 2.1))
t.box(TRIM, (0, -0.565, 3.05), (0.2, 0.03, 2.1))                       # gold seam
t.box(TRIM, (0, 0, 2.08), (2.08, 1.14, 0.18))                          # belt
t.box(CORE, (0, -0.59, 2.08), (0.34, 0.04, 0.26))                      # buckle gem
# the RIFT: a diamond opening in the chest with a white-hot core + cracks spreading out
t.box(DARK, (0, -0.57, 3.35), (0.62, 0.03, 0.62), rot=(0, 45, 0))
t.box(RIFT, (0, -0.585, 3.35), (0.46, 0.03, 0.46), rot=(0, 45, 0))
t.box(CORE, (0, -0.6, 3.35), (0.22, 0.03, 0.22), rot=(0, 45, 0))
crack(t, RIFT, [(0.32, 3.55), (0.6, 3.8), (0.75, 3.7)], -0.575, w=0.08)
crack(t, RIFT, [(-0.32, 3.15), (-0.55, 2.85), (-0.8, 2.9)], -0.575, w=0.08)
# robe skirt (below the waist: goes with LowerTorso)
t.box(ROBE, (0, 0, 1.55), (2.14, 1.18, 0.9))
t.box(ROBE2, (0, 0.02, 1.05), (2.2, 1.22, 0.2))
t.box(TRIM, (0, -0.62, 1.55), (0.2, 0.03, 0.9))
t.build()
k = Obj('Cape', bevel=0.02)      # rigid cape on the back (UpperTorso extra), navy lining shows on the inside
k.box(ROBE2, (0, 0.72, 2.75), (2.3, 0.14, 2.7))
k.box(LINING, (0, 0.635, 2.8), (2.1, 0.04, 2.5))
k.box(TRIM, (0, 0.8, 1.42), (2.32, 0.08, 0.12))
# rift sigil on the back of the cape: a ring of 4 glowing bars + core
for (x, z, a) in ((0, 3.35, 90), (0, 2.45, 90), (-0.45, 2.9, 0), (0.45, 2.9, 0)): k.box(RIFT, (x, 0.805, z), (0.1, 0.03, 0.62), rot=(0, a, 0))
k.box(CORE, (0, 0.805, 2.9), (0.2, 0.03, 0.2), rot=(0, 45, 0))
for x in (-1.0, 1.0): k.box(TRIM, (x, -0.3, 4.02), (0.3, 0.22, 0.3))   # clasps
k.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.5, 1.4, 1.5))
h.box(DARK, (0, -0.71, 4.86), (1.2, 0.03, 1.0))                        # shadow of the hood over the face
for x in (-0.32, 0.32): h.box(EYE, (x, -0.735, 4.98), (0.26, 0.03, 0.12))
h.box(SKIN2, (0, -0.735, 4.42), (0.7, 0.03, 0.1))
h.build()
c = Obj('Hat')     # hood with a pointed tip + gold rim
c.box(HOOD, (0, 0.08, 5.72), (1.76, 1.62, 0.24))
c.box(HOOD, (-0.82, 0.08, 4.95), (0.14, 1.62, 1.6)).box(HOOD, (0.82, 0.08, 4.95), (0.14, 1.62, 1.6))
c.box(HOOD, (0, 0.82, 4.95), (1.76, 0.14, 1.6))
c.box(HOOD, (0, 0.35, 6.02), (1.2, 1.0, 0.4), taper=(0.4, 0.4))
c.box(TRIM, (0, -0.74, 5.62), (1.78, 0.08, 0.12))
c.box(TRIM, (-0.84, -0.74, 4.95), (0.12, 0.08, 1.45)).box(TRIM, (0.84, -0.74, 4.95), (0.12, 0.08, 1.45))
c.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(ROBE, (x, 0, 3.2), (1.06, 1.06, 1.8))
    a.box(ROBE, (x, 0, 2.05), (1.16, 1.16, 0.6)).box(TRIM, (x, 0, 1.78), (1.2, 1.2, 0.1))     # wide cuff
    a.box(SKIN, (x, 0, 1.38), (0.86, 0.86, 0.7))
    for dx in (-0.28, 0, 0.28): a.box(SKIN2, (x + dx, -0.14, 0.92), (0.2, 0.5, 0.34))     # claws
    a.box(RIFT, (x, -0.44, 1.45), (0.5, 0.03, 0.08))                                     # glowing knuckles
    # shoulder pauldron with crystal shards
    a.box(ROBE2, (x + 0.05 * sx, 0, 4.12), (1.2, 1.2, 0.26))
    a.box(CRYS, (x + 0.2 * sx, -0.15, 4.5), (0.26, 0.26, 0.6), rot=(10, 18 * sx, 0), taper=(0.3, 0.3))
    a.box(CRYS, (x - 0.15 * sx, 0.25, 4.42), (0.2, 0.2, 0.42), rot=(-12, -14 * sx, 0), taper=(0.3, 0.3))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(ROBE2, (x, 0, 1.2), (1.0, 1.04, 1.6))
    l.box(BOOT, (x, -0.08, 0.28), (1.08, 1.3, 0.56))
    l.box(TRIM, (x, -0.74, 0.5), (0.5, 0.04, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs11/out_models/myw_riftwalker.glb')
print(render_preview('/home/claude/mobs11/out_models/rw.png', center=(0, 0, 3.3), dist=12))
