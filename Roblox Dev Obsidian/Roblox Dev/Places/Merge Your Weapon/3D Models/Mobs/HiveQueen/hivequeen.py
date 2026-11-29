exec(open('/home/claude/mobs19/common.py').read())
reset()
# Hive Queen (World 2, Zone 19 boss): tall regal insect - black chitin with royal purple plates, a tall glowing magenta
# CROWN-crest, big compound eyes, a second (upper) pair of thin arms folded over the chest, a huge segmented egg-laying
# abdomen trailing behind with glowing eggs showing through, long scythe-like forearms.
CH, CH2, ROY, ROY2, GLOW, GLOW2 = mat('HQChitin', '#1A141E'), mat('HQChitin2', '#2E2236'), mat('HQRoyal', '#5A2A7A'), mat('HQRoyal2', '#7A3AA0'), mat('HQGlow', '#FF4AD8', 2.6), mat('HQGlow2', '#FFB8F0', 3.0)
EYE, PINK, EGG, BLADE = mat('HQEye', '#FF5AD8', 2.4), mat('HQPink', '#E85AA8'), mat('HQEgg', '#F0D0E8', 1.4), mat('HQBlade', '#D8C8E0')
t = Obj('Torso')
t.box(CH, (0, 0, 3.1), (2.0, 1.1, 2.0))
t.box(ROY, (0, -0.57, 3.45), (1.5, 0.06, 1.1))
t.box(GLOW, (0, -0.61, 3.45), (0.3, 0.03, 0.5))
t.box(CH2, (0, 0, 2.15), (1.5, 1.0, 0.3))
# upper arms folded over the chest
for sx in (-1, 1):
    t.box(CH2, (0.75 * sx, -0.4, 3.9), (0.4, 0.4, 0.7), rot=(0, 0, 30 * sx))
    t.box(CH2, (0.35 * sx, -0.7, 3.35), (0.9, 0.3, 0.3), rot=(0, 0, -20 * sx))
    t.box(BLADE, (0.05 * sx, -0.8, 3.15), (0.12, 0.2, 0.5))
# egg-laying abdomen behind
t.box(CH, (0, 1.4, 2.1), (1.7, 2.2, 1.4), rot=(-15, 0, 0))
t.box(ROY, (0, 2.4, 1.6), (1.3, 1.4, 1.1), rot=(-30, 0, 0))
for i, (y, z) in enumerate(((1.0, 2.75), (1.6, 2.6), (2.2, 2.3))): t.box(ROY2, (0, y, z), (1.76, 0.2, 0.2), rot=(-15, 0, 0))
for x, y, z in ((0.5, 1.4, 1.38), (-0.4, 1.9, 1.3), (0.1, 2.5, 1.0)): t.box(EGG, (x, y, z), (0.34, 0.34, 0.06))
t.box(GLOW, (0, 3.05, 1.1), (0.4, 0.3, 0.3))
for sx in (-1, 1):
    for y, z in ((1.0, 2.25), (1.65, 2.05), (2.3, 1.75)): t.box(EGG, (0.87 * sx, y, z), (0.04, 0.42, 0.42), rot=(-15, 0, 0))
t.box(GLOW, (0, 1.45, 2.83), (0.22, 1.7, 0.04), rot=(-15, 0, 0))
t.build()
h = Obj('Head')
h.box(CH, (0, -0.1, 4.75), (1.4, 1.3, 1.2))
for sx in (-1, 1):
    h.box(EYE, (0.5 * sx, -0.66, 4.9), (0.5, 0.2, 0.62))
    h.box(CH2, (0.28 * sx, -0.86, 4.2), (0.16, 0.5, 0.16), rot=(0, 0, 25 * sx))
h.box(PINK, (0, -0.76, 4.45), (0.4, 0.04, 0.2))
# crown crest
h.box(ROY, (0, 0.1, 5.5), (1.3, 1.1, 0.4))
for i, x in enumerate((-0.55, -0.27, 0, 0.27, 0.55)):
    hgt = 1.6 - abs(x) * 1.2
    h.box(ROY2, (x, 0.2, 5.7 + hgt / 2), (0.2, 0.3, hgt), taper=(0.5, 0.5))
    h.box(GLOW, (x, 0.04, 5.7 + hgt * 0.6), (0.1, 0.02, hgt * 0.5))
h.box(GLOW2, (0, 0.05, 6.65), (0.16, 0.06, 0.16))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.45 * sx
    a.box(ROY, (x, 0, 3.75), (1.0, 1.0, 0.7))
    a.box(CH, (x, 0, 3.0), (0.74, 0.74, 1.0))
    a.box(CH2, (x, 0, 1.9), (0.66, 0.66, 1.4))
    a.box(ROY2, (x, 0, 2.4), (0.7, 0.7, 0.1))
    a.box(BLADE, (x, -0.1, 0.75), (0.16, 0.5, 1.4), taper=(1, 0.2))            # scythe forearm blade
    a.box(GLOW, (x + 0.09 * sx, -0.1, 1.0), (0.02, 0.2, 0.8))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.55 * sx
    l.box(CH, (x, 0, 1.4), (0.9, 0.95, 1.2))
    l.box(ROY, (x, -0.5, 1.5), (0.6, 0.04, 0.8))
    l.box(CH2, (x, 0, 0.65), (0.7, 0.75, 0.7))
    l.box(CH, (x, -0.25, 0.15), (0.9, 1.2, 0.3))
    l.box(BLADE, (x, -0.95, 0.12), (0.2, 0.3, 0.2))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs19/out_models/myw_hivequeen.glb')
print(render_preview('/home/claude/mobs19/out_models/hq.png', center=(0, 0.3, 3.6), dist=15))
