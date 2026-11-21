exec(open('/home/claude/mobs15/common.py').read())
reset()
# Moon Sniper (World 2, Zone 15): grey camo EVA suit with red markings, red-tinted visor with a glowing aim slit,
# radio antenna on the backpack (red blinking tip), long white-and-black LASER RIFLE with a scope in the right hand.
SUIT, SUIT2, SUIT3, RED = mat('MSSuit', '#8A8E96'), mat('MSSuit2', '#5A5E66'), mat('MSSuit3', '#6E727A'), mat('MSRed', '#C83A3A')
VIS, EYE, SKIN, GLOVE, BOOT = mat('MSVisor', '#4A1216'), mat('MSEye', '#FF3A3A', 2.8), mat('Z15Skin', '#7AB85A'), mat('MSGlove', '#3E4148'), mat('MSBoot', '#2E3036')
PACK, ANT, TIP = mat('MSPack', '#70747C'), mat('MSAntenna', '#2A2C30'), mat('MSTip', '#FF2A2A', 3.0)
GUN, GUN2, LENS, CELL = mat('MSGun', '#E2E4E8'), mat('MSGun2', '#202228'), mat('MSLens', '#FF5A4A', 2.5), mat('MSCell', '#FF3030', 2.0)
t = Obj('Torso')
t.box(SUIT, (0, 0, 3.05), (2.0, 1.1, 2.1))
t.box(SUIT3, (-0.45, -0.565, 3.5), (0.6, 0.04, 0.5)).box(SUIT3, (0.5, -0.565, 2.7), (0.5, 0.04, 0.6))     # camo blotches
t.box(SUIT2, (0, 0, 2.3), (2.04, 1.14, 0.22))                                                              # belt
t.box(RED, (0.55, -0.6, 3.55), (0.4, 0.03, 0.12))
for i in range(3): t.box(SUIT2, (-0.25 + i * 0.25, -0.59, 2.3), (0.18, 0.06, 0.3))                          # ammo cells on belt
t.box(SUIT2, (0, 0, 4.06), (1.44, 1.24, 0.14))
t.box(PACK, (0, 0.82, 3.3), (1.4, 0.6, 1.5))
t.box(SUIT2, (0, 1.13, 3.3), (1.1, 0.04, 1.1))
t.box(ANT, (0.5, 0.95, 5.0), (0.08, 0.08, 2.0))                                                           # antenna
t.box(ANT, (0.5, 0.95, 4.2), (0.2, 0.2, 0.3))
t.box(TIP, (0.5, 0.95, 6.05), (0.16, 0.16, 0.16))
t.build()
h = Obj('Head', bevel=0.08)
h.box(SUIT, (0, 0, 4.9), (1.7, 1.66, 1.56))
h.box(SUIT2, (0, 0.1, 5.7), (1.2, 1.2, 0.1))
h.box(VIS, (0, -0.84, 4.95), (1.36, 0.04, 0.8))
h.box(EYE, (0, -0.865, 5.0), (1.0, 0.025, 0.1))
h.box(SKIN, (-0.35, -0.865, 4.75), (0.26, 0.02, 0.12))           # dim face behind the glass
h.box(RED, (0, -0.4, 5.69), (0.2, 0.7, 0.06))
h.box(SUIT2, (0.88, -0.1, 5.0), (0.06, 0.5, 0.6)).box(SUIT2, (-0.88, -0.1, 5.0), (0.06, 0.5, 0.6))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(SUIT, (x, 0, 3.3), (1.06, 1.06, 1.6))
    a.box(RED if sx > 0 else SUIT3, (x, 0, 3.75), (1.08, 1.08, 0.14))
    a.box(SUIT2, (x, 0, 2.55), (1.1, 1.1, 0.24))
    a.box(SUIT, (x, 0, 1.85), (1.0, 1.0, 1.3))
    a.box(GLOVE, (x, 0, 0.92), (1.04, 1.04, 0.64))
    for dx in (-0.3, 0, 0.3): a.box(GLOVE, (x + dx, -0.2, 0.55), (0.22, 0.5, 0.26))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(SUIT, (x, 0, 1.15), (1.04, 1.1, 1.7))
    l.box(SUIT3, (x - 0.15 * sx, -0.565, 1.3), (0.5, 0.04, 0.5))
    l.box(SUIT2, (x + 0.54 * sx, 0, 1.3), (0.06, 0.6, 0.5))           # thigh pouch
    l.box(BOOT, (x, -0.08, 0.24), (1.12, 1.34, 0.48))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
# laser rifle in the RIGHT hand: modelled ALONG THE ARM (barrel down from the fist) so it points forward when the
# arm is raised; the scope is on the rest-front side (-Y) = on top when aiming
g = Obj('Rifle', bevel=0.02)
X, Y = 1.47, -0.05
g.box(GUN, (X, Y, -0.35), (0.3, 0.42, 2.6))                         # body (z 0.95 .. -1.65)
g.box(GUN2, (X, Y + 0.05, 1.45), (0.26, 0.5, 0.7))                  # stock (behind the fist)
g.box(GUN2, (X, Y, -2.15), (0.16, 0.16, 1.0))                       # barrel
g.box(GUN, (X, Y, -2.72), (0.22, 0.22, 0.24))                       # muzzle
g.box(LENS, (X, Y, -2.855), (0.12, 0.12, 0.03))
g.box(GUN2, (X, Y - 0.4, -0.3), (0.18, 0.2, 1.2))                   # scope
g.box(LENS, (X, Y - 0.4, -0.91), (0.12, 0.12, 0.02))
for i in range(3): g.box(CELL, (X + 0.16, Y, -0.1 - i * 0.4), (0.03, 0.14, 0.22))
g.build()
if '--export' in sys.argv: export('/home/claude/mobs15/out_models/myw_moonsniper.glb')
print(render_preview('/home/claude/mobs15/out_models/ms.png', center=(0, -0.8, 3.6), dist=15))
