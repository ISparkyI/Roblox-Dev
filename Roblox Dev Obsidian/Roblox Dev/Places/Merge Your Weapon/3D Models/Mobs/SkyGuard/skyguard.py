exec(open('/home/claude/mobs17/common.py').read())
reset()
# Sky Guard (World 2, Zone 17 Sky Fortress): undead knight in white plate with gold trim and a blue cape, closed helmet
# with a T-visor (glowing blue eyes) and a blue plume; long spear with a gold-and-steel head held in the right hand.
# The spear is modelled horizontal through the fist (tip forward) - it stands vertical when the forearm is raised.
PL, PL2, GOLD, CAPE, CAPE2 = mat('SGPlate', '#E8ECF2'), mat('SGPlate2', '#B8C0CC'), mat('SGGold', '#E8C040'), mat('SGCape', '#2A5AC8'), mat('SGCape2', '#1E3E8A')
DARK, EYE, CHAIN, WOOD, STEEL = mat('SGDark', '#1A2030'), mat('SGEye', '#7AD8FF', 2.8), mat('SGChain', '#7A828E'), mat('SGWood', '#6A4A2A'), mat('SGSteel', '#D8E0EA')
t = Obj('Torso')
t.box(CHAIN, (0, 0, 3.0), (1.96, 1.06, 2.1))
t.box(PL, (0, -0.06, 3.45), (2.04, 1.0, 1.2))                          # breastplate
t.box(PL2, (0, -0.57, 3.45), (0.24, 0.04, 1.0))                        # ridge
t.box(GOLD, (0, -0.58, 3.7), (0.8, 0.03, 0.12)).box(GOLD, (0, -0.58, 3.25), (0.5, 0.03, 0.1))
t.box(CAPE, (0, -0.585, 3.48), (0.36, 0.03, 0.36), rot=(0, 45, 0))       # blue gem / emblem
t.box(PL2, (0, 0, 2.3), (2.06, 1.1, 0.3))                               # belt plates
t.box(GOLD, (0, -0.56, 2.3), (0.36, 0.03, 0.24))
for x in (-0.6, 0, 0.6): t.box(PL, (x, -0.56, 2.0), (0.5, 0.04, 0.5))     # tassets
t.box(CAPE, (0, 0.58, 2.85), (1.9, 0.06, 2.3))                          # cape
t.box(CAPE2, (0, 0.615, 2.85), (0.12, 0.02, 2.2))
t.box(GOLD, (0, 0.6, 4.0), (1.6, 0.1, 0.12))
t.build()
h = Obj('Head')
h.box(PL, (0, 0, 4.85), (1.5, 1.5, 1.56))
h.box(DARK, (0, -0.76, 5.0), (0.9, 0.04, 0.2)).box(DARK, (0, -0.76, 4.7), (0.2, 0.04, 0.5))   # T visor
for x in (-0.25, 0.25): h.box(EYE, (x, -0.775, 5.0), (0.18, 0.03, 0.1))
h.box(GOLD, (0, 0, 5.4), (1.54, 1.54, 0.1))
h.box(PL2, (0, -0.1, 5.68), (0.16, 1.4, 0.2))                           # crest
h.box(CAPE, (0, 0.25, 5.95), (0.18, 1.0, 0.4))                           # plume
h.box(CAPE2, (0, 0.85, 5.6), (0.16, 0.3, 0.5))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(PL, (x + 0.05 * sx, 0, 3.75), (1.2, 1.2, 0.7))                   # pauldron
    a.box(GOLD, (x + 0.05 * sx, 0, 3.42), (1.22, 1.22, 0.06))
    a.box(CHAIN, (x, 0, 3.0), (0.96, 0.96, 1.2))
    a.box(PL, (x, 0, 1.75), (1.0, 1.0, 1.4))                                # vambrace
    a.box(PL2, (x, 0, 2.45), (1.04, 1.04, 0.14))
    a.box(PL2, (x, 0, 0.95), (1.02, 1.02, 0.6))                              # gauntlet
    for dx in (-0.3, 0, 0.3): a.box(PL2, (x + dx, -0.2, 0.6), (0.22, 0.5, 0.26))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(CHAIN, (x, 0, 1.3), (0.98, 1.02, 1.5))
    l.box(PL, (x, -0.04, 1.4), (1.04, 1.0, 0.8))                             # cuisse
    l.box(PL2, (x, -0.55, 0.95), (0.5, 0.06, 0.34))                          # knee cop
    l.box(PL, (x, -0.06, 0.25), (1.1, 1.3, 0.5))                             # sabaton
    l.box(GOLD, (x, -0.72, 0.4), (0.6, 0.03, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
s = Obj('Spear', bevel=0.02)
X, Z = 1.47, 0.95
s.box(WOOD, (X, -0.6, Z), (0.16, 4.6, 0.16))                               # shaft y +1.7 .. -2.9
s.box(GOLD, (X, -2.95, Z), (0.3, 0.2, 0.3))
s.box(STEEL, (X, -3.55, Z), (0.1, 1.0, 0.4), taper=(1, 1))
s.box(STEEL, (X, -3.6, Z), (0.08, 1.1, 0.3), taper=(0.2, 0.2))
s.box(CAPE, (X, -2.75, Z - 0.25), (0.04, 0.3, 0.4))                         # pennant
s.box(GOLD, (X, 1.72, Z), (0.22, 0.14, 0.22))
s.build()
if '--export' in sys.argv: export('/home/claude/mobs17/out_models/myw_skyguard.glb')
print(render_preview('/home/claude/mobs17/out_models/sg.png', center=(0, -0.8, 3.4), dist=15))
