exec(open('/home/claude/mobs18/common.py').read())
reset()
# Harpoon Gunner (World 2, Zone 18): zombie sailor in a yellow oilskin raincoat and sou'wester hat, grey scruffy beard,
# rubber boots, rope coil over the shoulder; a heavy HARPOON GUN in the right hand, modelled along the arm (barrel down
# from the fist) so it points forward when the arm is raised.
COAT, COAT2, SKIN, SKIN2, BEARD = mat('HGCoat', '#E8C020'), mat('HGCoat2', '#B8961A'), mat('Z18Skin', '#6A8A5A'), mat('Z18Skin2', '#4E6A42'), mat('HGBeard', '#8A8A8A')
DARK, EYE, BOOT, ROPE, WOOD, IRON, TIP = mat('HGDark', '#1A1E14'), mat('HGEye', '#E8F06A', 2.4), mat('HGBoot', '#1E1E22'), mat('HGRope', '#C8B890'), mat('HGWood', '#6A4A2A'), mat('HGIron', '#5A6068'), mat('HGTip', '#C8D0DA')
t = Obj('Torso')
t.box(COAT, (0, 0, 3.0), (2.0, 1.1, 2.1))
t.box(COAT2, (0, -0.565, 3.0), (0.1, 0.04, 2.0))                            # coat seam
for z in (3.6, 3.1, 2.6): t.box(COAT2, (0.18, -0.57, z), (0.14, 0.04, 0.14))  # toggles
t.box(COAT2, (0, 0, 2.15), (2.04, 1.14, 0.2))
t.box(ROPE, (0, 0, 3.0), (2.06, 1.16, 0.16), rot=(0, 35, 0))                # rope across the chest
t.box(ROPE, (-0.65, 0.65, 3.4), (0.7, 0.2, 0.7))                             # coil on the back
t.box(COAT2, (0, 0, 4.0), (1.7, 1.2, 0.16))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.82), (1.44, 1.4, 1.44))
for x in (-0.33, 0.33): h.box(DARK, (x, -0.71, 4.95), (0.38, 0.04, 0.28)).box(EYE, (x, -0.735, 4.95), (0.16, 0.03, 0.12))
h.box(BEARD, (0, -0.6, 4.35), (1.3, 0.3, 0.6))                                # beard
h.box(BEARD, (0, -0.74, 4.55), (0.9, 0.04, 0.24))
h.box(DARK, (0, -0.77, 4.62), (0.5, 0.03, 0.1))
h.box(SKIN2, (0.4, -0.72, 5.25), (0.3, 0.03, 0.2))
h.box(COAT, (0, 0.15, 5.65), (1.6, 1.7, 0.3))                                 # sou'wester
h.box(COAT, (0, 0.55, 5.5), (2.0, 1.3, 0.1))                                  # long back brim
h.box(COAT2, (0, -0.85, 5.5), (1.7, 0.4, 0.08))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(COAT, (x, 0, 3.3), (1.08, 1.08, 1.6))
    a.box(COAT, (x, 0, 1.95), (1.02, 1.02, 1.1))
    a.box(COAT2, (x, 0, 1.45), (1.12, 1.12, 0.2))                               # wide cuff
    a.box(SKIN, (x, 0, 0.95), (0.9, 0.9, 0.7))
    for dx in (-0.27, 0, 0.27): a.box(SKIN2, (x + dx, -0.16, 0.62), (0.2, 0.48, 0.24))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(COAT2, (x, 0, 1.37), (1.02, 1.06, 1.3))
    l.box(BOOT, (x, -0.05, 0.42), (1.1, 1.24, 0.84))
    l.box(BOOT, (x, -0.05, 0.9), (1.16, 1.3, 0.14))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
g = Obj('Harpoon', bevel=0.02)
X, Y = 1.47, -0.05
g.box(WOOD, (X, Y + 0.05, 1.3), (0.28, 0.5, 0.9))                            # stock behind the fist
g.box(IRON, (X, Y, -0.2), (0.34, 0.4, 2.2))                                  # body
g.box(IRON, (X, Y - 0.2, 0.3), (0.12, 0.2, 0.5))                             # sight
g.box(WOOD, (X, Y, -1.45), (0.12, 0.12, 0.6))                                # harpoon shaft sticking out
g.box(TIP, (X, Y, -1.95), (0.3, 0.12, 0.5), taper=(0.15, 0.6))               # barbed tip
g.box(ROPE, (X + 0.2, Y, -0.6), (0.06, 0.2, 0.6))
g.build()
if '--export' in sys.argv: export('/home/claude/mobs18/out_models/myw_harpoongunner.glb')
print(render_preview('/home/claude/mobs18/out_models/hg.png', center=(0, -0.5, 3.4), dist=14))
