exec(open('/home/claude/mobs17/common.py').read())
reset()
# Storm Knight (World 2, Zone 17 boss): heavy dark-navy plate with gold trim and glowing cyan lightning cracks, horned
# great-helm with a glowing visor slit, long navy cape with a lightning emblem; a huge storm sword (steel blade with a
# glowing cyan core) in the right hand, modelled horizontal through the fist with the tip forward.
PL, PL2, PL3, GOLD = mat('SKPlate', '#1E2A4A'), mat('SKPlate2', '#2E3E66'), mat('SKPlate3', '#121A30'), mat('SKGold', '#E8C040')
CAPE, CAPE2, BOLT, BOLT2, STEEL, HORN = mat('SKCape', '#14203A'), mat('SKCape2', '#0E1628'), mat('SKBolt', '#7AD8FF', 2.6), mat('SKBolt2', '#E8FAFF', 3.0), mat('SKSteel', '#C8D4E8'), mat('SKHorn', '#D8D0B8')
t = Obj('Torso')
t.box(PL, (0, 0, 3.05), (2.3, 1.3, 2.1))
t.box(PL2, (0, -0.66, 3.5), (1.8, 0.06, 1.0))
t.box(GOLD, (0, -0.7, 3.98), (1.6, 0.04, 0.1)).box(GOLD, (0, -0.7, 3.0), (1.4, 0.04, 0.1))
crack_pts = [(-0.5, 3.85), (-0.2, 3.55), (-0.35, 3.3), (0.0, 3.1)]
vcrack(t, BOLT, crack_pts, -0.7, w=0.08)
vcrack(t, BOLT, [(0.5, 3.8), (0.3, 3.5), (0.55, 3.25)], -0.7, w=0.07)
t.box(PL3, (0, 0, 2.3), (2.34, 1.34, 0.3)).box(GOLD, (0, -0.68, 2.3), (0.44, 0.03, 0.3))
t.box(BOLT, (0, -0.695, 2.3), (0.16, 0.02, 0.16))
for x in (-0.65, 0, 0.65): t.box(PL2, (x, -0.66, 1.98), (0.56, 0.05, 0.5))
t.box(CAPE, (0, 0.7, 2.7), (2.2, 0.08, 2.6))                                    # cape
t.box(CAPE2, (0, 0.75, 2.7), (2.0, 0.02, 2.4))
vcrack(t, BOLT, [(-0.2, 3.6), (0.15, 3.0), (-0.15, 2.9), (0.2, 2.2)], 0.765, w=0.12)   # lightning emblem (back)
t.box(GOLD, (0, 0.7, 4.0), (2.0, 0.12, 0.14))
t.build()
h = Obj('Head', bevel=0.05)
h.box(PL, (0, 0, 4.9), (1.6, 1.6, 1.7))
h.box(PL3, (0, -0.81, 4.98), (1.1, 0.04, 0.24))
h.box(BOLT, (0, -0.83, 4.98), (0.9, 0.03, 0.1))
h.box(PL2, (0, -0.81, 4.55), (0.8, 0.04, 0.5))
for x in (-0.2, 0, 0.2): h.box(PL3, (x, -0.835, 4.55), (0.06, 0.03, 0.4))
h.box(GOLD, (0, 0, 5.5), (1.64, 1.64, 0.1))
h.box(PL2, (0, 0, 5.82), (1.2, 1.2, 0.3))
for sx in (-1, 1):
    h.box(HORN, (0.98 * sx, 0, 5.62), (0.56, 0.32, 0.32))
    h.box(HORN, (1.15 * sx, 0, 6.06), (0.26, 0.26, 0.6), taper=(0.4, 0.4))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.62 * sx
    a.box(PL2, (x + 0.08 * sx, 0, 3.8), (1.4, 1.4, 0.8))                             # big pauldron
    a.box(GOLD, (x + 0.08 * sx, 0, 3.38), (1.42, 1.42, 0.06))
    vcrack(a, BOLT, [(x - 0.3 * sx, 4.05), (x, 3.85), (x + 0.2 * sx, 3.95)], -0.71, w=0.06)
    a.box(PL3, (x, 0, 2.9), (1.0, 1.0, 1.0))
    a.box(PL, (x, 0, 1.75), (1.08, 1.08, 1.4))
    a.box(GOLD, (x, 0, 2.45), (1.1, 1.1, 0.08))
    a.box(PL2, (x, 0, 0.95), (1.1, 1.1, 0.64))
    for dx in (-0.32, 0, 0.32): a.box(PL2, (x + dx, -0.22, 0.58), (0.24, 0.54, 0.28))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.56 * sx
    l.box(PL3, (x, 0, 1.3), (1.06, 1.12, 1.5))
    l.box(PL, (x, -0.04, 1.4), (1.12, 1.1, 0.8))
    l.box(PL2, (x, -0.6, 0.95), (0.56, 0.06, 0.36))
    l.box(BOLT, (x, -0.635, 0.95), (0.2, 0.02, 0.12))
    l.box(PL, (x, -0.08, 0.27), (1.16, 1.42, 0.54))
    l.box(GOLD, (x, -0.79, 0.42), (0.6, 0.03, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
s = Obj('Sword', bevel=0.02)
X, Z = 1.62, 0.95
s.box(PL3, (X, 0.15, Z), (0.22, 0.9, 0.22))                                   # grip (through the fist)
s.box(GOLD, (X, 0.7, Z), (0.34, 0.24, 0.34))                                  # pommel
s.box(GOLD, (X, -0.42, Z), (0.3, 0.2, 1.3))                                   # crossguard
s.box(BOLT, (X, -0.42, Z), (0.32, 0.12, 0.3))
s.box(STEEL, (X, -2.3, Z), (0.14, 3.6, 0.62))                                 # blade
s.box(BOLT, (X, -2.2, Z), (0.18, 3.2, 0.14))                                  # glowing core
s.box(STEEL, (X, -4.25, Z), (0.13, 0.36, 0.46), taper=(1, 0.2))               # tip
s.build()
if '--export' in sys.argv: export('/home/claude/mobs17/out_models/myw_stormknight.glb')
print(render_preview('/home/claude/mobs17/out_models/sk.png', center=(0, -1.0, 3.4), dist=16))
