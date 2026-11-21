exec(open('/home/claude/mobs20/common.py').read())
reset()
# Core Mutant (World 2, Zone 20 Zombie Core): test subject in a torn white lab coat with a black number patch "07",
# sickly grey-green skin bursting with RED glowing tumours (shoulder, head, back), the left arm swollen and red-veined.
COAT, COAT2, SKIN, SKIN2, TUM, TUM2 = mat('CMCoat', '#E8E8E0'), mat('CMCoat2', '#B8B8B0'), mat('Z20Skin', '#9AA88A'), mat('Z20Skin2', '#76846A'), mat('CMTumor', '#FF3A3A', 2.2), mat('CMTumor2', '#C8242A')
PATCH, NUM, DARK, EYE, PANTS, MOUTH = mat('CMPatch', '#1A1A1E'), mat('CMNum', '#E8E8E0'), mat('Z20Dark', '#141814'), mat('CMEye', '#FF4A4A', 2.6), mat('CMPants', '#5A6070'), mat('Z20Mouth', '#2A1414')
t = Obj('Torso')
t.box(COAT, (0, 0, 3.0), (2.0, 1.06, 2.1))
t.box(COAT2, (0, -0.545, 3.0), (0.08, 0.04, 2.0))
t.box(SKIN, (0.0, -0.545, 3.75), (0.6, 0.04, 0.5))                         # open collar
t.box(PATCH, (-0.5, -0.555, 3.45), (0.55, 0.04, 0.4))
t.box(NUM, (-0.62, -0.58, 3.45), (0.1, 0.02, 0.26)).box(NUM, (-0.42, -0.58, 3.45), (0.16, 0.02, 0.26))
t.box(SKIN2, (0.5, -0.545, 2.6), (0.5, 0.04, 0.6))                          # rip
t.box(TUM, (0.55, -0.57, 2.65), (0.28, 0.06, 0.28))
t.box(TUM2, (0.2, 0.58, 3.4), (0.7, 0.2, 0.6)).box(TUM, (0.2, 0.68, 3.5), (0.36, 0.06, 0.3))    # back tumour
t.box(COAT, (0, 0, 2.2), (2.04, 1.1, 0.3))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.44, 1.4, 1.44))
h.box(TUM2, (0.45, -0.1, 5.55), (0.6, 0.8, 0.4)).box(TUM, (0.5, -0.4, 5.6), (0.3, 0.04, 0.24))   # head growth
for x in (-0.32, 0.34): h.box(DARK, (x, -0.71, 4.95), (0.38, 0.04, 0.3)).box(EYE, (x, -0.735, 4.95), (0.16, 0.03, 0.12))
h.box(MOUTH, (0, -0.71, 4.45), (0.8, 0.04, 0.24))
h.box(SKIN2, (-0.45, -0.715, 5.3), (0.3, 0.03, 0.12))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    big = sx < 0
    a.box(COAT, (x, 0, 3.4), (1.06, 1.06, 1.4))
    if big:
        a.box(SKIN2, (x - 0.05, 0, 2.1), (1.2, 1.2, 1.9))                      # swollen arm, coat sleeve torn off
        a.box(TUM, (x - 0.62, 0, 2.4), (0.04, 0.5, 0.5)).box(TUM, (x - 0.1, -0.62, 1.9), (0.4, 0.04, 0.4))
        a.box(TUM2, (x, 0, 2.75), (1.24, 1.24, 0.12))
        a.box(SKIN2, (x - 0.05, 0, 0.95), (1.26, 1.26, 0.7))
        for dx in (-0.36, 0, 0.36): a.box(DARK, (x - 0.05 + dx, -0.25, 0.55), (0.26, 0.6, 0.3))
    else:
        a.box(COAT, (x, 0, 2.3), (1.0, 1.0, 0.8))
        a.box(SKIN, (x, 0, 1.55), (0.9, 0.9, 1.0))
        a.box(SKIN2, (x, 0, 1.05), (0.86, 0.86, 0.24))
        for dx in (-0.27, 0, 0.27): a.box(SKIN2, (x + dx, -0.16, 0.85), (0.2, 0.48, 0.24))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(PANTS, (x, 0, 1.15), (1.02, 1.06, 1.7))
    l.box(COAT, (x, 0, 1.75), (1.06, 1.1, 0.5))                                 # coat hem
    l.box(SKIN2, (x, -0.06, 0.2), (1.06, 1.2, 0.4))                             # bare feet
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs20/out_models/myw_coremutant.glb')
print(render_preview('/home/claude/mobs20/out_models/cm.png', center=(0, -0.5, 3.3), dist=13))
