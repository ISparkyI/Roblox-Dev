exec(open('/home/claude/mobs16/common.py').read())
reset()
# Spore Shaman (World 2, Zone 16): swamp witch-doctor with a bleached animal-skull mask (glowing green eyes) under
# a huge red spotted mushroom cap, a robe of bark and moss, a bone necklace; tall twisted staff topped with a glowing spore pod.
SKIN, SKIN2, CAP, SPOT, GILL = mat('Z16Skin', '#5E7A3A'), mat('Z16Skin2', '#45592A'), mat('SSCap', '#B8402A'), mat('SSSpot', '#F0E8D8'), mat('SSGill', '#E0CFA0')
SKULL, SKULL2, EYE, DARK = mat('SSSkull', '#E0D8C0'), mat('SSSkull2', '#B8AE92'), mat('SSEye', '#A8FF4A', 2.8), mat('Z16Dark', '#18200E')
ROBE, ROBE2, MOSS, BONE = mat('SSRobe', '#5A4A2E'), mat('SSRobe2', '#3E3220'), mat('SZMoss', '#3E6A2A'), mat('SSBone', '#D8CCA8')
WOOD, POD, POD2, MINI = mat('SSWood', '#4E3620'), mat('SSPod', '#C8FF5A', 2.2), mat('SSPod2', '#7AC83A', 1.2), mat('SSMini', '#D8A04A')
t = Obj('Torso')
t.box(ROBE, (0, 0, 3.05), (2.0, 1.06, 2.1))
t.box(ROBE2, (0, -0.545, 3.0), (0.5, 0.04, 2.0))                        # robe front panel
t.box(MOSS, (0, 0, 3.95), (2.06, 1.12, 0.36))                           # moss collar
for i, x in enumerate((-0.6, -0.3, 0, 0.3, 0.6)):                         # bone necklace
    t.box(BONE, (x, -0.6, 3.6 - abs(x) * 0.3), (0.12, 0.06, 0.3 if i != 2 else 0.42))
t.box(EYE, (0, -0.62, 3.25), (0.14, 0.04, 0.14))
t.box(ROBE2, (0, 0, 2.2), (2.04, 1.1, 0.18))
t.box(MOSS, (0, 0.56, 3.3), (1.5, 0.06, 1.3))                            # moss cape on the back
for x, hh in ((-0.5, 1.0), (0.1, 1.3), (0.55, 0.9)): t.box(MOSS, (x, 0.6, 2.65 - hh / 2 + 0.3), (0.3, 0.04, hh))
t.box(MINI, (0.75, -0.56, 2.45), (0.26, 0.04, 0.14))                     # pouch / dried mushroom
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.4, 1.36, 1.5))
h.box(SKULL, (0, -0.72, 4.85), (1.3, 0.12, 1.3))                        # skull mask
h.box(SKULL, (0, -0.95, 4.45), (0.7, 0.36, 0.5))                        # snout
h.box(SKULL2, (0, -1.13, 4.35), (0.5, 0.03, 0.2))
for x in (-0.15, 0.15): h.box(DARK, (x, -1.14, 4.55), (0.1, 0.02, 0.1))
for x in (-0.34, 0.34): h.box(DARK, (x, -0.79, 5.0), (0.36, 0.03, 0.34)).box(EYE, (x, -0.81, 5.0), (0.16, 0.02, 0.14))
for x in (-0.22, 0, 0.22): h.box(SKULL2, (x, -1.13, 4.2), (0.08, 0.03, 0.14))
for sx in (-1, 1): h.box(SKULL2, (0.62 * sx, -0.7, 5.55), (0.14, 0.14, 0.5), rot=(0, 25 * sx, 0), taper=(0.4, 0.4))   # horns
# the mushroom cap
h.box(GILL, (0, 0, 5.7), (2.3, 2.2, 0.12))
h.box(CAP, (0, 0, 5.95), (2.5, 2.4, 0.4))
h.box(CAP, (0, 0, 6.3), (1.8, 1.7, 0.34))
h.box(CAP, (0, 0, 6.55), (1.0, 0.95, 0.2))
for (x, y, z, s) in ((0.6, -0.4, 6.49, 0.34), (-0.5, 0.3, 6.49, 0.3), (0.1, 0.2, 6.665, 0.24), (-0.95, -0.6, 6.17, 0.28), (1.0, 0.6, 6.17, 0.26), (-0.2, -1.0, 6.17, 0.3)):
    h.box(SPOT, (x, y, z), (s, s, 0.04))
h.box(SPOT, (1.255, 0.2, 5.95), (0.03, 0.3, 0.2)).box(SPOT, (-1.255, -0.3, 5.95), (0.03, 0.26, 0.18))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(ROBE, (x, 0, 3.3), (1.04, 1.04, 1.6))
    a.box(ROBE2, (x, 0, 2.55), (1.1, 1.1, 0.3))                            # wide sleeve end
    a.box(SKIN, (x, 0, 1.75), (0.88, 0.88, 1.5))
    a.box(SKIN2, (x, 0, 1.1), (0.84, 0.84, 0.24))
    for dx in (-0.26, 0, 0.26): a.box(SKIN2, (x + dx, -0.14, 0.88), (0.18, 0.48, 0.24))
    a.box(BONE, (x, 0, 2.05), (0.9, 0.9, 0.1))                             # bone bracelet
    a.box(MOSS, (x, -0.53, 3.7), (0.5, 0.04, 0.5))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(ROBE, (x, 0, 1.25), (1.02, 1.06, 1.5))
    l.box(ROBE2, (x, 0, 0.55), (1.06, 1.1, 0.12))
    l.box(SKIN, (x, 0, 0.3), (0.96, 1.0, 0.44))
    l.box(SKIN2, (x, -0.3, 0.12), (0.98, 0.7, 0.24))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
# staff in the RIGHT hand, vertical, in front of the fist
s = Obj('Staff', bevel=0.02)
X, Y = 1.47, -0.62
s.box(WOOD, (X, Y, 1.4), (0.2, 0.2, 4.0))                                # z -0.6 .. 3.4
s.box(WOOD, (X + 0.15, Y, 3.5), (0.12, 0.12, 0.5), rot=(0, 25, 0))        # twisted prongs
s.box(WOOD, (X - 0.15, Y, 3.5), (0.12, 0.12, 0.5), rot=(0, -25, 0))
s.box(POD, (X, Y, 3.75), (0.46, 0.46, 0.56))
s.box(POD2, (X, Y, 3.75), (0.56, 0.3, 0.4))
s.box(MINI, (X + 0.12, Y - 0.12, 2.6), (0.24, 0.24, 0.1)).box(MINI, (X - 0.12, Y + 0.12, 2.3), (0.2, 0.2, 0.08))
s.box(MOSS, (X, Y, 3.05), (0.26, 0.26, 0.3))
s.build()
if '--export' in sys.argv: export('/home/claude/mobs16/out_models/myw_sporeshaman.glb')
print(render_preview('/home/claude/mobs16/out_models/ss.png', center=(0, -0.5, 3.6), dist=14))
