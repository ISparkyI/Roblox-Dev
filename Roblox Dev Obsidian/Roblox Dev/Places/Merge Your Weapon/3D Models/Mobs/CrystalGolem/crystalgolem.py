exec(open('/home/claude/mobs14/common.py').read())
reset()
# Crystal Golem (World 2, Zone 14 boss, x1.6): a walking boulder of dark cave rock with amethyst clusters growing out of
# the back, shoulders and fists, a glowing violet CORE in the chest seen through cracks, heavy slab fists.
ROCK, ROCK2, ROCK3 = mat('CGRock', '#4A4258'), mat('CGRock2', '#5E5470'), mat('CGRock3', '#322C3E')
CRY, CRY2, CRY3 = mat('CGCrystal', '#A85CFF', 1.2), mat('CGCrystal2', '#E0B8FF', 1.6), mat('CGCrystal3', '#6A30C8')
CORE, CRACK, EYE = mat('CGCore', '#F0D0FF', 3.0), mat('CGCrack', '#B46CFF', 2.5), mat('CGEye', '#E8C0FF', 3.0)
def cluster(o, c, s, rx=0, ry=0):
    o.box(CRY, c, (s * 0.5, s * 0.5, s * 1.4), rot=(rx, ry, 0), taper=(0.2, 0.2))
    o.box(CRY3, (c[0] + s * 0.3, c[1], c[2] - s * 0.15), (s * 0.35, s * 0.35, s * 0.9), rot=(rx, ry + 30, 20), taper=(0.2, 0.2))
t = Obj('Torso')
t.box(ROCK, (0, 0, 3.05), (2.06, 1.2, 2.1))
t.box(ROCK2, (-0.4, -0.62, 3.55), (0.9, 0.06, 0.7), rot=(0, 8, 0)).box(ROCK3, (0.5, -0.62, 2.55), (0.8, 0.06, 0.6), rot=(0, -6, 0))
t.box(ROCK3, (0, -0.63, 3.15), (0.9, 0.04, 0.9))                         # chest opening
t.box(CORE, (0, -0.65, 3.15), (0.5, 0.04, 0.5), rot=(0, 45, 0))
for (a, l) in ((30, 0.6), (-35, 0.5), (110, 0.55), (-120, 0.5)):
    import math as _m
    t.box(CRACK, (0.45 * _m.sin(_m.radians(a)), -0.635, 3.15 + 0.45 * _m.cos(_m.radians(a))), (0.07, 0.03, l), rot=(0, a, 0))
cluster(t, (0.3, 0.7, 3.7), 1.0, -35, 10); cluster(t, (-0.45, 0.68, 3.25), 0.8, -40, -20); cluster(t, (0.1, 0.7, 2.6), 0.7, -55, 0)
t.build()
h = Obj('Head')     # small rough head sunk between the shoulders
h.box(ROCK2, (0, -0.1, 4.6), (1.3, 1.2, 1.0))
h.box(ROCK3, (0, -0.71, 4.75), (1.0, 0.03, 0.26))
for x in (-0.28, 0.28): h.box(EYE, (x, -0.725, 4.75), (0.22, 0.03, 0.12))
h.box(ROCK3, (0, -0.71, 4.35), (0.6, 0.03, 0.12))
h.build()
c = Obj('Hat')
cluster(c, (0.2, 0.0, 5.3), 0.6, 0, 15); cluster(c, (-0.3, 0.2, 5.25), 0.45, -10, -20)
c.build()
def arm(name, sx):
    a = Obj(name); x = 1.55 * sx
    a.box(ROCK, (x, 0, 3.3), (1.1, 1.1, 1.6))
    a.box(ROCK2, (x + 0.1 * sx, 0, 4.05), (1.3, 1.3, 0.5))                 # boulder shoulder
    cluster(a, (x + 0.3 * sx, 0.1, 4.6), 0.8, 0, 25 * sx)
    a.box(ROCK3, (x, 0, 2.2), (1.0, 1.0, 0.6))
    a.box(ROCK, (x, 0, 1.3), (1.3, 1.3, 1.2))                               # huge slab fist
    a.box(CRACK, (x, -0.655, 1.35), (0.7, 0.03, 0.08))
    cluster(a, (x, -0.4, 1.0), 0.5, 160, 0)                                  # crystal knuckle spikes pointing down/forward
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.55 * sx
    l.box(ROCK, (x, 0, 1.2), (1.1, 1.15, 1.6))
    l.box(ROCK2, (x, -0.05, 0.25), (1.2, 1.4, 0.5))
    l.box(CRACK, (x, -0.585, 1.3), (0.06, 0.03, 0.5))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs14/out_models/myw_crystalgolem.glb')
print(render_preview('/home/claude/mobs14/out_models/cg.png', center=(0, 0, 3.2), dist=12.5))
