exec(open('/home/claude/mobs15/common.py').read())
reset()
# Astronaut Zombie (World 2, Zone 15 Moon Base): white EVA suit, orange stripes, life-support backpack,
# bulky helmet with a CRACKED visor - through the hole you see the green rotting face and a glowing eye.
SUIT, SUIT2, ORG, BLUE = mat('AZSuit', '#E8E8EC'), mat('AZSuit2', '#B4B8C2'), mat('AZOrange', '#E86A2A'), mat('AZBlue', '#2A5AB8')
VIS, VIS2, CRK = mat('AZVisor', '#16202E'), mat('AZVisor2', '#5A7A9A'), mat('AZCrack', '#C8E0F0')
SKIN, SKIN2, EYE, MOUTH = mat('Z15Skin', '#7AB85A'), mat('Z15Skin2', '#4E8A3A'), mat('AZEye', '#D8FF6A', 2.5), mat('Z15Mouth', '#2A1A12')
GLOVE, BOOT, PACK, RED, DIRT = mat('AZGlove', '#9A9EA8'), mat('AZBoot', '#62666F'), mat('AZPack', '#D2D2D8'), mat('AZRed', '#FF4A3A', 2.0), mat('AZDust', '#8E8A84')
t = Obj('Torso')
t.box(SUIT, (0, 0, 3.05), (2.0, 1.1, 2.1))
t.box(SUIT2, (0, -0.565, 3.4), (0.9, 0.06, 0.62))                     # chest control box
t.box(RED, (-0.25, -0.6, 3.5), (0.14, 0.03, 0.14)).box(BLUE, (0.05, -0.6, 3.5), (0.14, 0.03, 0.14)).box(GLOVE, (0.28, -0.6, 3.35), (0.2, 0.03, 0.26))
t.box(ORG, (0, 0, 2.3), (2.04, 1.14, 0.16))                             # waist stripe
t.box(SUIT2, (0, 0, 2.12), (2.03, 1.13, 0.2))
t.box(SKIN, (0.55, -0.565, 2.75), (0.42, 0.04, 0.36))                   # torn hole, green skin
t.box(SKIN2, (0.6, -0.575, 2.72), (0.18, 0.03, 0.14))
t.box(DIRT, (-0.6, -0.565, 2.6), (0.34, 0.035, 0.22))
t.box(SUIT2, (0, 0, 4.06), (1.44, 1.24, 0.14))                          # neck ring
t.box(PACK, (0, 0.88, 3.25), (1.62, 0.7, 1.74))                         # life-support pack
t.box(SUIT2, (0, 1.24, 3.25), (1.3, 0.04, 1.3))
t.box(RED, (0.45, 1.27, 3.7), (0.16, 0.03, 0.16)).box(BLUE, (-0.45, 1.27, 3.7), (0.16, 0.03, 0.16))
t.cyl(GLOVE, (0.62, 0.62, 3.98), 0.1, 0.5, axis='Y').cyl(GLOVE, (-0.62, 0.62, 3.98), 0.1, 0.5, axis='Y')   # hoses
t.build()
h = Obj('Head', bevel=0.08)    # helmet
h.box(SUIT, (0, 0, 4.92), (1.82, 1.72, 1.6))
h.box(SUIT2, (0, 0, 5.75), (1.0, 1.0, 0.12))
h.box(VIS, (0, -0.87, 4.95), (1.42, 0.04, 0.92))
h.box(VIS2, (-0.42, -0.895, 5.2), (0.36, 0.025, 0.12))                  # reflection
# broken hole -> face
h.box(SKIN, (0.28, -0.9, 4.88), (0.6, 0.03, 0.54))
h.box(SKIN2, (0.12, -0.915, 4.72), (0.22, 0.02, 0.14))
h.box(EYE, (0.34, -0.92, 5.0), (0.18, 0.02, 0.13))
h.box(MOUTH, (0.3, -0.92, 4.7), (0.3, 0.02, 0.08))
vcrack(h, CRK, [(-0.02, 5.12), (-0.2, 5.25), (-0.45, 5.33)], -0.895)
vcrack(h, CRK, [(-0.02, 4.7), (-0.25, 4.6), (-0.4, 4.62), (-0.6, 4.55)], -0.895)
vcrack(h, CRK, [(0.58, 5.1), (0.66, 5.3)], -0.895)
for sx in (-1, 1): h.box(GLOVE, (0.93 * sx, -0.2, 5.0), (0.06, 0.5, 0.5)).box(RED if sx > 0 else SUIT2, (0.97 * sx, -0.2, 5.0), (0.03, 0.22, 0.22))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(SUIT, (x, 0, 3.3), (1.06, 1.06, 1.6))
    a.box(ORG, (x, 0, 3.72), (1.08, 1.08, 0.14))
    if sx < 0: a.box(BLUE, (x - 0.54, 0, 3.4), (0.03, 0.5, 0.42))
    a.box(SUIT2, (x, 0, 2.55), (1.1, 1.1, 0.26))
    a.box(SUIT, (x, 0, 1.85), (1.0, 1.0, 1.3))
    a.box(ORG, (x, 0, 1.33), (1.03, 1.03, 0.12))
    a.box(GLOVE, (x, 0, 0.92), (1.04, 1.04, 0.64))
    for dx in (-0.3, 0, 0.3): a.box(GLOVE, (x + dx, -0.2, 0.55), (0.22, 0.5, 0.26))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(SUIT, (x, 0, 1.15), (1.04, 1.1, 1.7))
    l.box(SUIT2, (x, -0.565, 0.98), (0.62, 0.05, 0.4))
    l.box(ORG, (x, 0, 1.6), (1.06, 1.12, 0.12))
    if sx > 0: l.box(SKIN, (x + 0.2, -0.57, 1.35), (0.3, 0.04, 0.24))
    l.box(BOOT, (x, -0.08, 0.24), (1.12, 1.34, 0.48))
    l.box(DIRT, (x, -0.08, 0.04), (1.14, 1.36, 0.06))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs15/out_models/myw_astrozombie.glb')
print(render_preview('/home/claude/mobs15/out_models/az.png', center=(0, -0.5, 3.4), dist=13))
