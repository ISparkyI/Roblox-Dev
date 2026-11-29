exec(open('/home/claude/mobs14/common.py').read())
reset()
# Shard Thrower (World 2, Zone 14): lean zombie whose forearms have turned into CRYSTAL BLADES - ragged dark cloak,
# crystal shards growing out of the head like a crown, glowing violet eyes, a loose shard in the right hand (thrown).
SKIN, SKIN2 = mat('Z14Skin', '#9AA0B4'), mat('Z14Skin2', '#7A8094')
CLOAK, CLOAK2, BELT = mat('STCloak', '#2E2840'), mat('STCloak2', '#1E1A2C'), mat('STBelt', '#5A4A3A')
CRY, CRY2, CRY3 = mat('STCrystal', '#8A4CFF', 1.2), mat('STCrystal2', '#D8A8FF', 1.6), mat('STCrystal3', '#5A2AB0')
PANTS, BOOT, DARK, EYE, MOUTH = mat('STPants', '#3A3448'), mat('STBoot', '#1E1A24'), mat('Z14Dark', '#121420'), mat('STEye', '#C890FF', 3.0), mat('Z14Mouth', '#26141A')
t = Obj('Torso')
t.box(CLOAK, (0, 0, 3.05), (1.86, 1.0, 2.1))
t.box(CLOAK2, (0, -0.52, 3.2), (0.5, 0.04, 1.7))
t.box(BELT, (0, 0, 2.2), (1.9, 1.04, 0.2))
for x, w in ((-0.75, 0.3), (-0.3, 0.26), (0.25, 0.32), (0.7, 0.24)): t.box(CLOAK2, (x, 0, 1.95), (w, 1.02, 0.36))   # ragged hem
for (x, z, s) in ((0.45, 3.6, 0.5), (-0.4, 3.3, 0.4)): t.box(CRY, (x, 0.55, z), (s * 0.5, s * 0.5, s * 1.3), rot=(-40, 0, 0), taper=(0.25, 0.25))
t.box(CRY2, (0, -0.545, 3.75), (0.24, 0.03, 0.24), rot=(0, 45, 0))     # crystal brooch
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.44, 1.38, 1.44))
for x in (-0.33, 0.33): h.box(DARK, (x, -0.7, 4.95), (0.4, 0.04, 0.26)).box(EYE, (x, -0.725, 4.95), (0.22, 0.03, 0.12))
h.box(SKIN2, (0, -0.73, 4.7), (0.2, 0.12, 0.22))
h.box(MOUTH, (0, -0.7, 4.42), (0.66, 0.04, 0.14))
h.build()
c = Obj('Hat')     # crystal crown
for (x, y, s, rx, ry) in ((0, 0, 0.9, 0, 0), (-0.45, 0.1, 0.65, 0, -20), (0.45, 0.1, 0.65, 0, 20), (-0.2, 0.45, 0.55, -25, -10), (0.25, 0.45, 0.6, -25, 10)):
    c.box(CRY if s > 0.6 else CRY3, (x, y, 5.6 + s * 0.6), (s * 0.45, s * 0.45, s * 1.4), rot=(rx, ry, 0), taper=(0.2, 0.2))
c.box(CRY2, (0, -0.1, 5.65), (0.3, 0.3, 0.2))
c.box(SKIN2, (0, 0, 5.57), (1.4, 1.34, 0.08))
c.build()
def arm(name, sx):
    a = Obj(name); x = 1.4 * sx
    a.box(CLOAK, (x, 0, 3.4), (0.94, 0.94, 1.4))
    a.box(CLOAK2, (x, 0, 2.7), (0.98, 0.98, 0.16))
    a.box(SKIN, (x, 0, 2.35), (0.8, 0.8, 0.6))
    # forearm turned into a crystal blade (from the elbow down, ends in a point)
    a.box(CRY, (x, 0, 1.6), (0.8, 0.8, 0.9))
    a.box(CRY3, (x, 0, 2.05), (0.86, 0.86, 0.14))
    a.box(CRY, (x, -0.05, 0.75), (0.7, 0.7, 0.8), taper=(0.15, 0.15), rot=(180, 0, 0))
    a.box(CRY2, (x + 0.42 * sx, 0, 1.7), (0.03, 0.3, 0.6))
    a.box(CRY3, (x - 0.1 * sx, -0.42, 1.8), (0.2, 0.03, 0.5))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.5 * sx
    l.box(PANTS, (x, 0, 1.15), (0.96, 1.02, 1.7))
    l.box(BOOT, (x, -0.08, 0.22), (1.02, 1.24, 0.44))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
# the shard he throws: held in front of the right blade
s = Obj('Shard', bevel=0.01)
s.box(CRY2, (1.4, -0.75, 1.0), (0.42, 0.42, 1.5), rot=(70, 0, 0), taper=(0.2, 0.2))
s.build()
if '--export' in sys.argv: export('/home/claude/mobs14/out_models/myw_shardthrower.glb')
print(render_preview('/home/claude/mobs14/out_models/st.png', center=(0, 0, 3.4), dist=12.5))
