exec(open('/home/claude/mobs18/common.py').read())
reset()
# Diver Zombie (World 2, Zone 18 Deep Sea Station): old brass diving helmet with a round front porthole (rotting green
# face inside) and side portholes, canvas diving suit, chest weights, lead boots, air hose; big pipe wrench in the right hand.
BRASS, BRASS2, GLASS, SKIN, EYE = mat('DZBrass', '#C88A3A'), mat('DZBrass2', '#8A5A22'), mat('DZGlass', '#4A8A9A'), mat('Z18Skin', '#6A8A5A'), mat('DZEye', '#D8FF8A', 2.4)
SUIT, SUIT2, LEAD, HOSE, GLOVE, STEEL, RUST = mat('DZSuit', '#8A7A5A'), mat('DZSuit2', '#6A5A40'), mat('DZLead', '#4A4A50'), mat('DZHose', '#2A2A2A'), mat('DZGlove', '#3A2E22'), mat('DZSteel', '#9AA2AE'), mat('DZRust', '#8A4A2A')
t = Obj('Torso')
t.box(SUIT, (0, 0, 3.0), (2.0, 1.1, 2.1))
t.box(BRASS, (0, 0, 3.95), (2.1, 1.3, 0.3))                              # brass corselet (breastplate collar)
for x in (-0.7, -0.25, 0.25, 0.7): t.box(BRASS2, (x, -0.66, 3.95), (0.12, 0.04, 0.12))   # bolts
t.box(LEAD, (0, -0.6, 3.3), (1.2, 0.12, 0.7))                             # chest weight
t.box(SUIT2, (0, 0, 2.3), (2.04, 1.14, 0.24))                             # belt
t.box(STEEL, (0.6, -0.6, 2.3), (0.3, 0.06, 0.3))
t.box(RUST, (-0.5, -0.565, 2.8), (0.5, 0.03, 0.4))
t.box(LEAD, (0, 0.6, 3.3), (1.2, 0.12, 0.7))                              # back weight
t.cyl(HOSE, (0.45, 0.72, 3.0), 0.12, 1.6, axis='Z')                      # air hose down the back
t.build()
h = Obj('Head', bevel=0.08)
h.box(BRASS, (0, 0, 4.95), (1.8, 1.8, 1.7))
h.box(BRASS2, (0, 0, 5.82), (1.0, 1.0, 0.12))
h.box(BRASS2, (0, -0.91, 4.95), (1.1, 0.04, 1.0))                         # porthole rim
h.box(GLASS, (0, -0.935, 4.95), (0.86, 0.03, 0.78))
h.box(SKIN, (0, -0.95, 4.92), (0.6, 0.02, 0.5))                            # face behind the glass
for x in (-0.15, 0.15): h.box(EYE, (x, -0.965, 5.02), (0.12, 0.02, 0.1))
for x in (-0.3, 0, 0.3): h.box(BRASS2, (x, -0.97, 4.95), (0.05, 0.03, 0.86))  # grill bars
for sx in (-1, 1):
    h.box(BRASS2, (0.91 * sx, -0.1, 5.0), (0.04, 0.6, 0.6)).box(GLASS, (0.935 * sx, -0.1, 5.0), (0.03, 0.42, 0.42))
h.box(BRASS2, (0.3, 0.92, 5.0), (0.3, 0.04, 0.3))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(SUIT, (x, 0, 3.3), (1.1, 1.1, 1.6))
    a.box(SUIT2, (x, 0, 2.5), (1.14, 1.14, 0.2))
    a.box(SUIT, (x, 0, 1.85), (1.04, 1.04, 1.3))
    a.box(SUIT2, (x, 0, 1.3), (1.1, 1.1, 0.16))
    a.box(GLOVE, (x, 0, 0.92), (1.06, 1.06, 0.64))
    for dx in (-0.3, 0, 0.3): a.box(GLOVE, (x + dx, -0.2, 0.55), (0.22, 0.5, 0.26))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(SUIT, (x, 0, 1.25), (1.06, 1.12, 1.6))
    l.box(SUIT2, (x, -0.57, 0.95), (0.6, 0.04, 0.4))
    l.box(LEAD, (x, -0.1, 0.3), (1.18, 1.44, 0.6))                            # lead boots
    l.box(BRASS, (x, -0.83, 0.42), (0.6, 0.03, 0.2))
    l.box(LEAD, (x, -0.1, 0.04), (1.22, 1.48, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
w = Obj('Wrench', bevel=0.02)
X, Z = 1.47, 0.95
w.box(STEEL, (X, -1.2, Z), (0.22, 2.4, 0.22))                              # handle forward
w.box(RUST, (X, -0.6, Z), (0.26, 0.6, 0.26))
w.box(STEEL, (X, -2.55, Z + 0.15), (0.3, 0.5, 0.75))                         # jaw block
w.box(STEEL, (X, -2.9, Z + 0.4), (0.3, 0.3, 0.26)).box(STEEL, (X, -2.9, Z - 0.1), (0.3, 0.3, 0.22))
w.build()
if '--export' in sys.argv: export('/home/claude/mobs18/out_models/myw_diverzombie.glb')
print(render_preview('/home/claude/mobs18/out_models/dz.png', center=(0, -0.6, 3.4), dist=14))
