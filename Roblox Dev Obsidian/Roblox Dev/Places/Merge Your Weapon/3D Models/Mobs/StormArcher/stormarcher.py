exec(open('/home/claude/mobs17/common.py').read())
reset()
# Storm Archer (World 2, Zone 17): light silver scale armour over a navy tunic, silver hood-helmet with a dark face
# opening and glowing cyan eyes, a quiver of lightning arrows on the back; a LIGHTNING BOW in the left hand.
# The bow is modelled lying along Y in the fist with the tips curling up (+Z) - when the arm is raised forward the bow
# stands vertical with the tips curling back towards the archer.
SIL, SIL2, NAVY, NAVY2 = mat('SASilver', '#C8CED8'), mat('SASilver2', '#8A929E'), mat('SANavy', '#2A3450'), mat('SANavy2', '#1C2238')
DARK, EYE, LEATH, BOLT, BOLT2 = mat('SADark', '#141824'), mat('SAEye', '#7AD8FF', 2.8), mat('SALeather', '#5A4630'), mat('SABolt', '#7AD8FF', 2.6), mat('SABolt2', '#E8FAFF', 3.0)
t = Obj('Torso')
t.box(NAVY, (0, 0, 3.0), (1.96, 1.04, 2.1))
t.box(SIL, (0, -0.04, 3.53), (2.0, 1.0, 1.0))
for z in (3.85, 3.55, 3.25): t.box(SIL2, (0, -0.545, z), (1.6, 0.03, 0.06))
t.box(LEATH, (0, 0, 2.3), (2.02, 1.08, 0.2)).box(SIL, (0, -0.55, 2.3), (0.3, 0.03, 0.22))
t.box(LEATH, (0.3, -0.55, 3.0), (0.16, 0.03, 2.0), rot=(0, 40, 0))       # quiver strap
t.box(LEATH, (-0.3, 0.75, 3.35), (0.45, 0.45, 1.5), rot=(0, -20, 0))     # quiver
for dx in (-0.12, 0.08, 0.25): t.box(BOLT, (-0.3 + dx, 0.75, 4.25 + abs(dx)), (0.08, 0.08, 0.5))
t.box(BOLT2, (-0.22, 0.75, 4.55), (0.06, 0.06, 0.1))
t.build()
h = Obj('Head')
h.box(SIL, (0, 0, 4.85), (1.5, 1.5, 1.5))
h.box(DARK, (0, -0.76, 4.8), (1.0, 0.04, 0.9))
for x in (-0.25, 0.25): h.box(EYE, (x, -0.775, 4.95), (0.2, 0.03, 0.1))
h.box(SIL2, (0, 0, 5.6), (1.2, 1.2, 0.08))
h.box(SIL2, (0, -0.78, 5.35), (1.1, 0.06, 0.1))
h.box(NAVY, (0, 0.6, 4.4), (1.3, 0.5, 0.6))                              # hood fold at the neck
h.box(BOLT, (0, -0.1, 5.7), (0.1, 1.0, 0.14))                            # lightning crest
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(SIL, (x, 0, 3.7), (1.08, 1.08, 0.8))
    a.box(NAVY, (x, 0, 2.9), (0.94, 0.94, 1.0))
    a.box(LEATH, (x, 0, 1.75), (0.96, 0.96, 1.5))                             # bracer
    a.box(SIL2, (x, 0, 2.2), (0.98, 0.98, 0.1))
    a.box(SIL2, (x, 0, 0.95), (0.94, 0.94, 0.6))
    for dx in (-0.28, 0, 0.28): a.box(SIL2, (x + dx, -0.18, 0.6), (0.2, 0.48, 0.24))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(NAVY, (x, 0, 1.3), (0.98, 1.02, 1.5))
    l.box(SIL, (x, -0.52, 1.0), (0.6, 0.06, 0.4))
    l.box(LEATH, (x, -0.06, 0.25), (1.06, 1.26, 0.5))
    l.box(SIL2, (x, -0.06, 0.5), (1.08, 1.28, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
b = Obj('Bow', bevel=0.02)
X, Z = -1.47, 0.95
b.box(SIL2, (X, 0, Z), (0.2, 0.5, 0.2))                                       # grip
for sy in (-1, 1):
    b.box(BOLT, (X, 0.75 * sy, Z + 0.08), (0.12, 1.1, 0.14), rot=(-10 * sy, 0, 0))
    b.box(BOLT, (X, 1.55 * sy, Z + 0.4), (0.1, 0.7, 0.12), rot=(-35 * sy, 0, 0))
    b.box(BOLT2, (X, 1.82 * sy, Z + 0.62), (0.12, 0.14, 0.14))
b.box(BOLT2, (X, 0, Z + 0.66), (0.03, 3.6, 0.03))                              # string
b.build()
if '--export' in sys.argv: export('/home/claude/mobs17/out_models/myw_stormarcher.glb')
print(render_preview('/home/claude/mobs17/out_models/sa.png', center=(0, -0.5, 3.4), dist=14))
