exec(open('/home/claude/mobs14/common.py').read())
reset()
# Crystal Miner (World 2, Zone 14 Crystal Caves): zombie miner overgrown with amethyst - yellow hard hat with a lamp,
# dusty overalls over a striped shirt, purple crystals bursting out of the shoulder and the back, pickaxe in the right hand.
SKIN, SKIN2 = mat('Z14Skin', '#9AA0B4'), mat('Z14Skin2', '#7A8094')
OVER, OVER2, SHIRT, SHIRT2 = mat('CMOveralls', '#3A4A6A'), mat('CMOveralls2', '#2A3654'), mat('CMShirt', '#C8B8A0'), mat('CMShirt2', '#8A7A64')
HAT, HAT2, LAMP = mat('CMHat', '#E8B83A'), mat('CMHat2', '#B8882A'), mat('CMLamp', '#FFF2B0', 3.0)
BOOT, CRY, CRY2 = mat('CMBoot', '#3A2A1E'), mat('CMCrystal', '#A85CFF', 1.2), mat('CMCrystal2', '#E0B8FF', 1.5)
WOOD, IRON, DARK, EYE, TEETH, MOUTH, DUST = mat('CMWood', '#7A5230'), mat('CMIron', '#8A929E'), mat('Z14Dark', '#121420'), mat('CMEye', '#C890FF', 2.5), mat('Z14Teeth', '#DCD6C4'), mat('Z14Mouth', '#26141A'), mat('CMDust', '#B8B0C0')
def crystal(o, c, s, rot):
    o.box(CRY, c, (s * 0.5, s * 0.5, s * 1.4), rot=rot, taper=(0.25, 0.25))
t = Obj('Torso')
t.box(SHIRT, (0, 0, 3.05), (2.0, 1.08, 2.1))
for z in (3.7, 3.3, 2.9, 2.5): t.box(SHIRT2, (0, -0.545, z), (1.96, 0.03, 0.14))       # stripes
t.box(OVER, (0, 0, 2.55), (2.06, 1.12, 1.1))                                             # overall bib + waist
t.box(OVER, (0, -0.56, 3.25), (1.1, 0.04, 0.9))
for x in (-0.7, 0.7): t.box(OVER2, (x, 0, 3.55), (0.26, 1.14, 1.1))                     # straps
t.box(IRON, (-0.5, -0.585, 3.6), (0.16, 0.03, 0.16)).box(IRON, (0.5, -0.585, 3.6), (0.16, 0.03, 0.16))
t.box(DUST, (0.4, -0.585, 2.6), (0.3, 0.03, 0.25))
crystal(t, (0.5, 0.65, 3.6), 0.9, (-35, 20, 0)); crystal(t, (-0.2, 0.62, 3.2), 0.7, (-40, -15, 0)); crystal(t, (0.1, 0.7, 2.7), 0.6, (-50, 5, 0))
t.box(CRY2, (0.35, 0.56, 3.0), (0.3, 0.04, 0.3))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.56, 1.44, 1.54))
h.box(SKIN2, (0, -0.78, 4.74), (0.24, 0.14, 0.3))
for x in (-0.36, 0.36): h.box(DARK, (x, -0.73, 4.95), (0.42, 0.04, 0.3)).box(EYE, (x, -0.755, 4.95), (0.18, 0.03, 0.14))
h.box(MOUTH, (0, -0.73, 4.42), (0.8, 0.04, 0.2))
for x in (-0.25, 0.25): h.box(TEETH, (x, -0.745, 4.46), (0.12, 0.03, 0.1))
crystal(h, (-0.6, -0.55, 4.45), 0.45, (0, -30, 25))                                     # crystal through the cheek
h.build()
c = Obj('Hat')     # hard hat + lamp
c.box(HAT, (0, 0, 5.72), (1.7, 1.6, 0.36)).box(HAT, (0, 0, 6.0), (1.3, 1.2, 0.3))
c.box(HAT2, (0, -0.12, 5.56), (1.86, 1.84, 0.1))
c.box(HAT2, (0, 0, 6.17), (0.24, 1.24, 0.08))
c.box(IRON, (0, -0.82, 5.8), (0.42, 0.06, 0.34)).box(LAMP, (0, -0.86, 5.8), (0.3, 0.03, 0.24))
c.build()
def arm(name, sx, cry):
    a = Obj(name); x = 1.47 * sx
    a.box(SHIRT, (x, 0, 3.3), (1.06, 1.06, 1.6))
    for z in (3.8, 3.4, 3.0): a.box(SHIRT2, (x, 0, z), (1.08, 1.08, 0.12))
    a.box(SKIN, (x, 0, 1.75), (0.92, 0.92, 1.5))
    a.box(SKIN2, (x, 0, 1.1), (0.88, 0.88, 0.25))
    for dx in (-0.28, 0, 0.28): a.box(SKIN2, (x + dx, -0.14, 0.88), (0.2, 0.5, 0.25))
    if cry:
        crystal(a, (x + 0.3 * sx, 0.1, 4.35), 0.8, (10, 25 * sx, 0)); crystal(a, (x - 0.1 * sx, 0.3, 4.25), 0.55, (-20, -15 * sx, 0))
        crystal(a, (x + 0.47 * sx, 0, 2.2), 0.4, (0, 70 * sx, 0))
    a.build()
arm('RightArm', 1, False); arm('LeftArm', -1, True)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(OVER, (x, 0, 1.15), (1.04, 1.1, 1.7))
    l.box(OVER2, (x, -0.56, 1.3), (0.5, 0.04, 0.4))
    l.box(DUST, (x, -0.565, 0.75), (0.6, 0.03, 0.2))
    l.box(BOOT, (x, -0.08, 0.22), (1.1, 1.32, 0.44)).box(IRON, (x, -0.75, 0.32), (0.8, 0.04, 0.16))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
# pickaxe in the RIGHT hand (blender +X before the mirror), head forward
p = Obj('Pickaxe', bevel=0.02)
X, Z = 1.47, 1.05
p.box(WOOD, (X, -1.25, Z), (0.18, 2.5, 0.18))                              # handle straight forward out of the fist
p.box(IRON, (X, -2.45, Z), (0.26, 0.34, 0.34))                             # head socket
p.box(IRON, (X, -2.45, Z + 0.62), (0.2, 0.26, 0.9), taper=(0.3, 0.4))      # pick up
p.box(IRON, (X, -2.45, Z - 0.62), (0.2, 0.26, 0.9), rot=(180, 0, 0), taper=(0.3, 0.4))   # pick down
p.box(CRY2, (X, -2.45, Z + 1.0), (0.12, 0.12, 0.2))
p.build()
if '--export' in sys.argv: export('/home/claude/mobs14/out_models/myw_crystalminer.glb')
print(render_preview('/home/claude/mobs14/out_models/cm.png', center=(0, -0.5, 3.4), dist=13))
