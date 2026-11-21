exec(open('/home/claude/mobs13/common.py').read())
reset()
# Sand Worm (World 2, Zone 13 boss, x1.5): a giant desert worm bursting out of a sand mound - ringed body (the "torso"),
# a huge round MAW with rings of teeth (the "head"), 2 feeler tentacles (the "arms"), the sand mound with rocks = the
# "legs" (they stay still in every animation: the worm slides on with its mound).
RING, RING2, RING3 = mat('SWRing', '#C8A060'), mat('SWRing2', '#A07A40'), mat('SWRing3', '#E0C080')
MAW, GUM, TOOTH, THROAT = mat('SWMaw', '#3A1418'), mat('SWGum', '#E85A7A'), mat('SWTooth', '#F4EEDA'), mat('SWThroat', '#FF8A3A', 1.5)
SAND, SAND2, ROCK, EYE = mat('SWSand', '#E8C8A0'), mat('SWSand2', '#D4AE86'), mat('SWRock', '#8A5A6A'), mat('SWEye', '#B4FF3A', 2.5)
TENT, TENT2 = mat('SWTentacle', '#B8905A'), mat('SWTentTip', '#E85A7A')
t = Obj('Torso')
for i, z in enumerate((1.95, 2.35, 2.75, 3.15, 3.55, 3.9)):    # ring segments, alternating
    w = 1.9 - abs(i - 2.5) * 0.06
    t.box(RING if i % 2 == 0 else RING2, (0, 0, z), (w, w * 0.62, 0.42))
t.box(RING3, (0, -0.56, 2.9), (1.2, 0.06, 1.9))                 # pale belly strip
for z in (2.15, 2.55, 2.95, 3.35, 3.75): t.box(RING2, (0, -0.6, z), (1.0, 0.04, 0.06))
for z in (2.4, 3.2): t.box(ROCK, (0.75, 0.56, z), (0.3, 0.06, 0.2)).box(ROCK, (-0.6, 0.56, z + 0.3), (0.26, 0.06, 0.18))   # spines
t.build()
h = Obj('Head')       # the maw: big rounded head, open mouth with 2 rings of teeth, glowing throat, 4 small eyes on top
h.box(RING, (0, 0, 4.95), (2.0, 1.7, 1.7))
h.box(MAW, (0, -0.86, 4.85), (1.5, 0.04, 1.3))
h.box(GUM, (0, -0.87, 4.85), (1.3, 0.04, 1.1))
h.box(THROAT, (0, -0.88, 4.85), (0.6, 0.04, 0.5))
for (x, z) in ((-0.55, 5.35), (-0.2, 5.4), (0.2, 5.4), (0.55, 5.35), (-0.55, 4.35), (-0.2, 4.3), (0.2, 4.3), (0.55, 4.35), (-0.6, 4.85), (0.6, 4.85)):
    h.box(TOOTH, (x, -0.9, z), (0.12, 0.05, 0.2), taper=(0.3, 1.0), rot=(0, 0, 180 if z < 4.85 else 0))
for (x, z) in ((-0.3, 5.1), (0.3, 5.1), (-0.3, 4.6), (0.3, 4.6)): h.box(TOOTH, (x, -0.9, z), (0.09, 0.05, 0.14))
for x in (-0.6, -0.25, 0.25, 0.6): h.box(EYE, (x, -0.45, 5.81), (0.16, 0.16, 0.03))
h.box(RING2, (0, 0, 5.84), (1.7, 1.4, 0.04))
h.build()
c = Obj('Hat')        # head ridge plates
for y in (-0.3, 0.1, 0.5): c.box(RING2, (0, y, 5.95), (1.6, 0.3, 0.2), rot=(-15, 0, 0))
c.build()
def arm(name, sx):     # feeler tentacle along the body side
    a = Obj(name); x = 1.25 * sx
    a.box(TENT, (x, -0.1, 3.4), (0.5, 0.5, 1.4))
    a.box(RING2, (x, -0.1, 2.95), (0.54, 0.54, 0.12))
    a.box(TENT, (x, -0.15, 2.35), (0.44, 0.44, 1.1))
    a.box(RING2, (x, -0.15, 1.98), (0.48, 0.48, 0.1))
    a.box(TENT, (x, -0.2, 1.55), (0.36, 0.36, 0.8))
    a.box(TENT2, (x, -0.2, 1.05), (0.3, 0.3, 0.3), taper=(0.3, 0.3), rot=(180, 0, 0))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):     # half of the sand mound (with stones)
    l = Obj(name); x = 0.62 * sx
    l.box(SAND, (x, 0, 0.55), (1.3, 2.4, 1.1))
    l.box(SAND2, (x + 0.1 * sx, 0, 1.3), (1.1, 1.8, 0.5), taper=(0.7, 0.7))
    l.box(SAND2, (x + 0.35 * sx, -0.4, 0.2), (1.0, 1.6, 0.4))
    l.box(ROCK, (x + 0.5 * sx, -1.0, 0.35), (0.5, 0.45, 0.4), rot=(0, 20, 30))
    l.box(ROCK, (x + 0.2 * sx, 1.1, 0.5), (0.4, 0.4, 0.5), rot=(15, 0, 20))
    l.box(RING2, (x - 0.1 * sx, 0, 1.6), (0.9, 1.2, 0.3))          # worm base sinking into the sand
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs13/out_models/myw_sandworm.glb')
print(render_preview('/home/claude/mobs13/out_models/sw.png', center=(0, 0, 3.2), dist=12.5))
