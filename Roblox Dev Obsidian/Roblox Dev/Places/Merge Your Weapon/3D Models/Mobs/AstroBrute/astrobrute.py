exec(open('/home/claude/mobs15/common.py').read())
reset()
# Astronaut Brute (World 2, Zone 15 boss): huge heavy-duty EVA suit, cream armour plates with yellow/black hazard
# stripes, gold mirrored visor (one crack, green glow inside), massive JETPACK with two nozzles (orange glow).
SUIT, PLATE, PLATE2, HAZ, HAZ2 = mat('ABSuit', '#E6E2D6'), mat('ABPlate', '#C9C0A6'), mat('ABPlate2', '#9C947C'), mat('ABHazard', '#F2C21A'), mat('ABHazard2', '#1E1E22')
VIS, VIS2, CRK, EYE = mat('ABVisor', '#C8901E'), mat('ABVisor2', '#F4D27A'), mat('ABCrack', '#5A3A0E'), mat('ABEye', '#B8FF4A', 2.5)
GLOVE, BOOT, JET, JET2, NOZ, FIRE, RED = mat('ABGlove', '#7A7E88'), mat('ABBoot', '#4A4E58'), mat('ABJet', '#5E626C'), mat('ABJet2', '#3A3D45'), mat('ABNozzle', '#26282E'), mat('ABFire', '#FF8A2A', 3.0), mat('ABRed', '#FF3A2A', 2.0)
t = Obj('Torso')
t.box(SUIT, (0, 0, 3.05), (2.5, 1.4, 2.1))
t.box(PLATE, (0, -0.71, 3.45), (2.0, 0.08, 1.1))                     # chest armour
for i in range(5): t.box(HAZ if i % 2 == 0 else HAZ2, (-0.72 + i * 0.36, -0.77, 3.05), (0.36, 0.04, 0.22))
t.box(RED, (0.6, -0.77, 3.75), (0.18, 0.04, 0.18)).box(HAZ, (-0.6, -0.77, 3.75), (0.3, 0.04, 0.12))
t.box(PLATE2, (0, 0, 2.3), (2.54, 1.44, 0.3))                        # heavy belt
t.box(PLATE, (0, -0.74, 2.3), (0.6, 0.06, 0.36))
t.box(PLATE2, (0, 0, 4.05), (1.7, 1.5, 0.16))
# jetpack
t.box(JET, (0, 1.15, 3.2), (2.0, 0.9, 1.9))
t.box(JET2, (0, 1.61, 3.3), (1.6, 0.04, 1.4))
t.box(HAZ, (0, 1.64, 3.85), (1.2, 0.03, 0.14))
for sx in (-1, 1):
    t.box(JET2, (0.62 * sx, 1.2, 2.05), (0.62, 0.62, 0.5), taper=(0.75, 0.75))   # nozzle
    t.box(NOZ, (0.62 * sx, 1.2, 1.79), (0.44, 0.44, 0.04))
    t.box(FIRE, (0.62 * sx, 1.2, 1.76), (0.3, 0.3, 0.03))
    t.box(JET, (1.1 * sx, 1.1, 3.6), (0.24, 0.5, 0.9))                            # side fins
t.build()
h = Obj('Head', bevel=0.09)
h.box(SUIT, (0, 0, 4.95), (1.9, 1.8, 1.62))
h.box(PLATE, (0, 0.1, 5.79), (1.3, 1.3, 0.1))
h.box(VIS, (0, -0.91, 4.98), (1.5, 0.04, 0.98))
h.box(VIS2, (-0.45, -0.935, 5.25), (0.4, 0.025, 0.14)).box(VIS2, (-0.55, -0.935, 5.07), (0.18, 0.025, 0.08))
h.box(EYE, (0.4, -0.94, 4.95), (0.16, 0.02, 0.12))
vcrack(h, CRK, [(0.15, 5.3), (0.32, 5.1), (0.3, 4.85), (0.5, 4.65)], -0.94)
for sx in (-1, 1): h.box(PLATE2, (0.97 * sx, -0.1, 5.0), (0.06, 0.6, 0.6)).box(RED if sx > 0 else HAZ, (1.01 * sx, -0.1, 5.0), (0.03, 0.24, 0.24))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.86 * sx
    a.box(SUIT, (x, 0, 3.3), (1.24, 1.24, 1.6))
    a.box(PLATE, (x + 0.05 * sx, 0, 3.9), (1.44, 1.44, 0.5))                       # shoulder pauldron
    a.box(HAZ, (x + 0.06 * sx, -0.73, 3.9), (0.6, 0.03, 0.14))
    a.box(PLATE2, (x, 0, 2.55), (1.28, 1.28, 0.26))
    a.box(SUIT, (x, 0, 1.85), (1.18, 1.18, 1.3))
    a.box(PLATE, (x, -0.6, 1.9), (0.8, 0.04, 0.8))
    a.box(GLOVE, (x, 0, 0.9), (1.26, 1.26, 0.7))
    for dx in (-0.36, 0, 0.36): a.box(GLOVE, (x + dx, -0.24, 0.5), (0.27, 0.6, 0.3))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.64 * sx
    l.box(SUIT, (x, 0, 1.15), (1.22, 1.3, 1.7))
    l.box(PLATE, (x, -0.66, 1.0), (0.8, 0.05, 0.5))
    l.box(HAZ, (x, -0.69, 1.0), (0.5, 0.03, 0.1))
    l.box(BOOT, (x, -0.1, 0.27), (1.32, 1.58, 0.54))
    l.box(PLATE2, (x, -0.1, 0.03), (1.34, 1.6, 0.06))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs15/out_models/myw_astrobrute.glb')
print(render_preview('/home/claude/mobs15/out_models/ab.png', center=(0, -0.3, 3.3), dist=15))
