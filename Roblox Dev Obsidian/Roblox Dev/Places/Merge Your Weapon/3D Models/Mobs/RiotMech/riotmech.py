exec(open('/home/claude/mobs12/common.py').read())
reset()
# Riot Mech (World 2, Zone 12 boss, x1.4 in game): police riot robot - navy and white armour plates, helmet head with a
# glowing visor, RED / BLUE siren lights on the shoulders, POLICE on the chest, big riot SHIELD on the left arm.
NAVY, NAVY2, WHITE = mat('RMNavy', '#1E2E5A'), mat('RMNavy2', '#14204A'), mat('RMWhite', '#E6EAF0')
STEEL, DARK, JOINT = mat('RMSteel', '#8A929E'), mat('RMDark', '#0E1220'), mat('RMJoint', '#3A404C')
VISOR, RED, BLUE = mat('RMVisor', '#4AE8FF', 2.5), mat('RMSirenRed', '#FF2A3A', 3.0), mat('RMSirenBlue', '#2A6CFF', 3.0)
GOLD, SHIELD, SHIELD2 = mat('RMBadge', '#E8C04A', 1.0), mat('RMShield', '#9AC8E8'), mat('RMShieldRim', '#2A3442')
t = Obj('Torso')
t.box(NAVY, (0, 0, 3.05), (2.04, 1.12, 2.1))
t.box(WHITE, (0, -0.58, 3.45), (1.7, 0.06, 0.9))                       # chest plate
t.box(NAVY2, (0, -0.615, 3.45), (1.3, 0.03, 0.34))                     # band "POLICE" (dark band + badge)
t.box(GOLD, (0, -0.635, 3.45), (0.3, 0.03, 0.26), rot=(0, 45, 0))
t.box(JOINT, (0, -0.58, 2.6), (1.4, 0.06, 0.5))                        # abdomen vents
for x in (-0.4, 0, 0.4): t.box(DARK, (x, -0.615, 2.6), (0.22, 0.03, 0.34))
t.box(WHITE, (0, 0.6, 3.2), (1.6, 0.08, 1.4))                          # back plate
t.box(NAVY2, (0, 0, 2.06), (2.1, 1.16, 0.24))                          # belt
t.box(STEEL, (0.7, -0.6, 2.06), (0.3, 0.06, 0.2)).box(STEEL, (-0.7, -0.6, 2.06), (0.3, 0.06, 0.2))
t.build()
h = Obj('Head')   # helmet
h.box(WHITE, (0, 0, 4.85), (1.52, 1.44, 1.48))
h.box(DARK, (0, -0.73, 4.95), (1.26, 0.03, 0.5))
h.box(VISOR, (0, -0.755, 4.95), (1.1, 0.03, 0.22))
h.box(NAVY, (0, -0.73, 4.42), (1.0, 0.04, 0.32))                       # jaw guard
for x in (-0.3, 0, 0.3): h.box(DARK, (x, -0.755, 4.42), (0.14, 0.03, 0.2))
h.box(NAVY, (0.77, 0, 4.85), (0.04, 0.9, 0.9)).box(NAVY, (-0.77, 0, 4.85), (0.04, 0.9, 0.9))   # ear pods
h.build()
c = Obj('Hat')    # helmet crest + antenna
c.box(NAVY, (0, 0.05, 5.67), (1.4, 1.3, 0.18))
c.box(NAVY2, (0, 0.05, 5.82), (0.3, 1.2, 0.14))
c.box(STEEL, (-0.5, 0.45, 6.05), (0.06, 0.06, 0.6)).box(RED, (-0.5, 0.45, 6.38), (0.14, 0.14, 0.14))
c.build()
def arm(name, sx, siren):
    a = Obj(name); x = 1.5 * sx
    a.box(JOINT, (x, 0, 3.2), (1.0, 1.0, 1.8))
    a.box(NAVY, (x, 0, 3.4), (1.08, 1.08, 1.2))
    # pauldron + siren light on top
    a.box(WHITE, (x + 0.05 * sx, 0, 4.12), (1.24, 1.24, 0.3))
    a.box(STEEL, (x + 0.05 * sx, 0, 4.33), (0.6, 0.4, 0.12)).box(siren, (x + 0.05 * sx, 0, 4.5), (0.5, 0.32, 0.24))
    a.box(NAVY, (x, 0, 2.05), (1.06, 1.06, 1.0)).box(WHITE, (x, -0.545, 2.1), (0.7, 0.04, 0.7))   # forearm plate
    a.box(JOINT, (x, 0, 1.3), (0.94, 0.94, 0.5))
    a.box(STEEL, (x, 0, 0.92), (0.96, 0.96, 0.32))                                                  # fist
    a.build()
arm('RightArm', 1, RED); arm('LeftArm', -1, BLUE)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(JOINT, (x, 0, 1.2), (0.96, 1.0, 1.6))
    l.box(NAVY, (x, 0, 1.55), (1.04, 1.08, 0.8)).box(WHITE, (x, -0.56, 1.0), (0.66, 0.06, 0.5))     # thigh + knee plate
    l.box(NAVY2, (x, -0.1, 0.3), (1.12, 1.36, 0.6)).box(STEEL, (x, -0.79, 0.15), (0.9, 0.04, 0.2))  # heavy boot
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
# riot shield on the LEFT forearm (anatomical left = blender -X before the mirror), facing forward
s = Obj('Shield', bevel=0.02)
X = -1.5
s.box(SHIELD, (X, -0.95, 2.2), (1.5, 0.12, 2.6))
s.box(SHIELD2, (X, -0.95, 3.52), (1.56, 0.16, 0.1)).box(SHIELD2, (X, -0.95, 0.88), (1.56, 0.16, 0.1))
s.box(SHIELD2, (X - 0.78, -0.95, 2.2), (0.1, 0.16, 2.7)).box(SHIELD2, (X + 0.78, -0.95, 2.2), (0.1, 0.16, 2.7))
s.box(WHITE, (X, -1.02, 2.75), (1.1, 0.03, 0.26)).box(BLUE, (X, -1.035, 2.75), (0.8, 0.02, 0.12))
s.box(SHIELD2, (X, -0.75, 2.1), (0.3, 0.3, 0.3))                       # grip
s.build()
if '--export' in sys.argv: export('/home/claude/mobs12/out_models/myw_riotmech.glb')
print(render_preview('/home/claude/mobs12/out_models/rm.png', center=(0, 0, 3.3), dist=12.5))
