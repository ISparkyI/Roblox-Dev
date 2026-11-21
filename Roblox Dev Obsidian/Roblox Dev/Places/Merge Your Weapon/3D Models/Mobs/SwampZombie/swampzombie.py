exec(open('/home/claude/mobs16/common.py').read())
reset()
# Swamp Zombie (World 2, Zone 16 Toxic Swamp): slimy green-brown zombie in rotten mud-soaked rags, moss hanging off
# the shoulders and arms, a lily pad with a pink flower stuck on the head, glowing toxic slime dripping, yellow eyes.
SKIN, SKIN2, MUD, MUD2 = mat('Z16Skin', '#5E7A3A'), mat('Z16Skin2', '#45592A'), mat('SZMud', '#4A3A24'), mat('SZMud2', '#6A5232')
MOSS, MOSS2, PAD, FLW = mat('SZMoss', '#3E6A2A'), mat('SZMoss2', '#5A8A34'), mat('SZPad', '#4E8A3A'), mat('SZFlower', '#E88AB8')
SLIME, EYE, MOUTH, TEETH, DARK = mat('SZSlime', '#9AE04A', 1.5), mat('SZEye', '#E8E04A', 2.5), mat('Z16Mouth', '#1E1A10'), mat('Z16Teeth', '#C8C09A'), mat('Z16Dark', '#18200E')
t = Obj('Torso')
t.box(MUD, (0, 0, 3.05), (2.0, 1.06, 2.1))
t.box(SKIN, (0.35, -0.545, 3.45), (0.9, 0.04, 0.85))                   # ripped shirt -> skin
t.box(SKIN2, (0.4, -0.56, 3.3), (0.3, 0.03, 0.12)).box(SKIN2, (0.4, -0.56, 3.55), (0.3, 0.03, 0.12))   # ribs
t.box(MUD2, (-0.5, -0.545, 2.6), (0.7, 0.04, 0.6))
t.box(MUD2, (0, 0, 2.15), (2.04, 1.1, 0.2))                            # rope belt
for x, z, h in ((-0.75, 3.9, 0.9), (0.85, 3.85, 0.7), (-0.2, 3.95, 0.5)):                       # moss over the shoulders
    t.box(MOSS, (x, -0.56, z - h / 2 + 0.1), (0.36, 0.05, h))
    t.box(MOSS, (x, 0.56, z - h / 2), (0.36, 0.05, h + 0.2))
t.box(MOSS2, (0, 0, 4.07), (1.7, 1.1, 0.1))
t.box(SLIME, (-0.3, -0.565, 3.0), (0.14, 0.03, 0.5)).box(SLIME, (0.75, -0.565, 2.45), (0.12, 0.03, 0.4))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.5, 1.42, 1.5))
h.box(SKIN2, (0.3, -0.72, 5.2), (0.5, 0.03, 0.3))
for x in (-0.33, 0.36): h.box(DARK, (x, -0.72, 4.95), (0.4, 0.04, 0.3)).box(EYE, (x, -0.745, 4.95), (0.18, 0.03, 0.14))
h.box(MOUTH, (0.05, -0.72, 4.42), (0.86, 0.04, 0.3))
for x in (-0.3, -0.05, 0.25): h.box(TEETH, (x, -0.735, 4.53), (0.12, 0.03, 0.1))
h.box(SLIME, (-0.2, -0.735, 4.25), (0.12, 0.03, 0.3))                  # drool
h.box(MOSS, (0, 0, 5.62), (1.54, 1.46, 0.06))
h.box(PAD, (0.15, 0.05, 5.7), (1.9, 1.7, 0.07), rot=(7, -6, 0))
h.box(FLW, (-0.3, 0.25, 5.88), (0.5, 0.5, 0.3), rot=(0, 0, 45)).box(FLW, (-0.3, 0.25, 5.98), (0.3, 0.3, 0.22))
h.box(EYE, (-0.3, 0.25, 6.12), (0.12, 0.12, 0.08))
h.box(MOSS2, (-0.76, 0.1, 5.3), (0.04, 0.8, 0.6))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(MUD, (x, 0, 3.4), (1.04, 1.04, 1.4))
    a.box(SKIN, (x, 0, 2.0), (0.94, 0.94, 1.9))
    a.box(SKIN2, (x, 0, 1.15), (0.9, 0.9, 0.24))
    for dx in (-0.28, 0, 0.28): a.box(SKIN2, (x + dx, -0.16, 0.9), (0.2, 0.52, 0.3))
    a.box(MOSS, (x + 0.53 * sx, 0, 3.3), (0.04, 0.5, 1.3))                  # moss strands down the arm
    a.box(MOSS2, (x, -0.53, 2.75), (0.4, 0.04, 0.8))
    if sx > 0: a.box(SLIME, (x, -0.49, 1.7), (0.14, 0.03, 0.6))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(MUD, (x, 0, 1.25), (1.02, 1.06, 1.5))
    l.box(MUD2, (x, 0, 0.62), (1.06, 1.1, 0.24))                         # rolled-up trouser
    l.box(SKIN, (x, 0, 0.3), (0.98, 1.02, 0.44))
    l.box(SKIN2, (x, -0.3, 0.12), (1.0, 0.7, 0.24))                       # bare feet
    l.box(MOSS, (x + 0.52 * sx, 0, 1.5), (0.04, 0.4, 0.7))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs16/out_models/myw_swampzombie.glb')
print(render_preview('/home/claude/mobs16/out_models/sz.png', center=(0, -0.5, 3.4), dist=13))
