exec(open('/home/claude/mobs20/common.py').read())
reset()
# Patient Zero (World 2, Zone 20 FINAL boss): the first infected - gaunt pale-grey body in a torn pale-green hospital gown,
# bald stitched head, one eye glowing red, dark veins, hospital wristband, black CORE CABLES plugged into his back and
# spine (glowing red connectors), red tumours. Phase-2 CRACKS (PZCrack, bright orange-red) are modelled everywhere but
# hidden until the boss reaches 60 % HP.
SKIN, SKIN2, VEIN, GOWN, GOWN2, STITCH = mat('PZSkin', '#B8B0A8'), mat('PZSkin2', '#8E867E'), mat('PZVein', '#4A2A3A'), mat('PZGown', '#A8C8C0'), mat('PZGown2', '#7EA49A'), mat('PZStitch', '#2A1E1E')
EYE, EYE2, CABLE, PLUG, TUM, BAND, CRACK = mat('PZEye', '#FF2A2A', 3.0), mat('PZEye2', '#E8E0D0'), mat('PZCable', '#141418'), mat('PZPlug', '#FF3A2A', 2.4), mat('PZTumor', '#E8323A', 1.6), mat('PZBand', '#F0F0F0'), mat('PZCrack', '#FF7A2A', 3.2)
t = Obj('Torso')
t.box(GOWN, (0, 0, 3.0), (2.0, 1.04, 2.1))
t.box(GOWN2, (0, -0.53, 3.1), (0.06, 0.04, 1.9))
for z in (3.6, 3.0): t.box(GOWN2, (0.15, -0.53, z), (0.3, 0.03, 0.06))
t.box(SKIN, (-0.3, -0.53, 3.75), (0.9, 0.04, 0.5))                           # gown slipping off the shoulder
t.box(VEIN, (-0.45, -0.55, 3.75), (0.06, 0.02, 0.4))
t.box(SKIN2, (0.55, -0.53, 2.5), (0.5, 0.04, 0.5)).box(TUM, (0.55, -0.55, 2.5), (0.26, 0.03, 0.26))
t.box(GOWN2, (0, 0, 2.05), (2.04, 1.08, 0.12))
t.box(SKIN, (0, 0.53, 3.2), (0.9, 0.04, 1.6))                                # open back of the gown
for z in (3.8, 3.4, 3.0, 2.6): t.box(PLUG, (0, 0.56, z), (0.24, 0.06, 0.18))  # spine sockets
for i, z in enumerate((3.8, 3.4, 3.0, 2.6)):                                    # short torn cables plugged into the spine
    sx = -1 if i % 2 == 0 else 1
    t.box(CABLE, (0.06 * sx, 0.86, z), (0.13, 0.56, 0.13))
    t.box(CABLE, (0.12 * sx, 1.1, z - 0.3), (0.13, 0.13, 0.55), rot=(-18, 0, 10 * sx))
    t.box(PLUG, (0.16 * sx, 1.2, z - 0.6), (0.17, 0.17, 0.1))
for x, z in ((-0.5, 3.4), (0.4, 3.7), (0.2, 2.7), (-0.3, 2.4), (0.6, 3.0)):  # phase-2 cracks
    t.box(CRACK, (x, -0.545, z), (0.5, 0.03, 0.07), rot=(0, 35 if x > 0 else -35, 0))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.4, 1.38, 1.5))
h.box(SKIN2, (0, 0, 5.6), (1.2, 1.1, 0.08))
for z in (5.62,): h.box(STITCH, (0.1, -0.2, z), (0.06, 0.9, 0.02))
for y in (-0.5, -0.25, 0.0, 0.25): h.box(STITCH, (0.1, y, 5.635), (0.3, 0.04, 0.02))
h.box(STITCH, (-0.34, -0.705, 4.95), (0.36, 0.04, 0.28)).box(EYE2, (-0.34, -0.72, 4.95), (0.14, 0.03, 0.12))   # dull eye
h.box(STITCH, (0.34, -0.705, 4.95), (0.38, 0.04, 0.3)).box(EYE, (0.34, -0.725, 4.95), (0.18, 0.03, 0.14))       # glowing eye
h.box(STITCH, (0, -0.705, 4.42), (0.7, 0.04, 0.16))
h.box(VEIN, (0.55, -0.705, 5.25), (0.06, 0.03, 0.4)).box(VEIN, (-0.6, -0.705, 4.6), (0.05, 0.03, 0.3))
h.box(PLUG, (0, 0.7, 4.9), (0.3, 0.04, 0.3))                                 # socket at the back of the skull
h.box(CRACK, (0.25, -0.705, 5.3), (0.4, 0.03, 0.06), rot=(0, 30, 0)).box(CRACK, (-0.4, -0.705, 4.65), (0.35, 0.03, 0.06), rot=(0, -40, 0))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.42 * sx
    a.box(GOWN, (x, 0, 3.55), (1.0, 1.0, 1.1))                                # short gown sleeve
    a.box(SKIN, (x, 0, 2.2), (0.84, 0.84, 1.8))
    a.box(VEIN, (x, -0.43, 2.2), (0.06, 0.02, 1.2)).box(VEIN, (x + 0.43 * sx, 0, 1.8), (0.02, 0.06, 0.8))
    a.box(SKIN2, (x, 0, 1.0), (0.86, 0.86, 0.6))
    for dx in (-0.26, 0, 0.26): a.box(SKIN2, (x + dx, -0.16, 0.6), (0.18, 0.5, 0.36))
    if sx > 0: a.box(BAND, (x, 0, 1.42), (0.9, 0.9, 0.12))                    # hospital wristband
    else: a.box(TUM, (x - 0.43, 0, 2.6), (0.04, 0.4, 0.4))
    a.box(CRACK, (x, -0.43, 2.6), (0.3, 0.02, 0.07), rot=(0, 30 * sx, 0)).box(CRACK, (x + 0.43 * sx, 0, 1.9), (0.02, 0.3, 0.07))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.5 * sx
    l.box(GOWN, (x, 0, 1.7), (1.0, 0.98, 0.7))                                 # gown hem
    l.box(SKIN, (x, 0, 0.95), (0.84, 0.88, 1.2))
    l.box(VEIN, (x, -0.45, 1.0), (0.05, 0.02, 0.7))
    l.box(SKIN2, (x, -0.1, 0.18), (0.9, 1.1, 0.36))
    l.box(CRACK, (x, -0.45, 0.8), (0.25, 0.02, 0.06), rot=(0, 40 * sx, 0))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs20/out_models/myw_patientzero.glb')
print(render_preview('/home/claude/mobs20/out_models/pz.png', center=(0, 0, 3.3), dist=14))
