exec(open('/home/claude/mobs16/common.py').read())
reset()
# Swamp Hydra (World 2, Zone 16 boss): a scaly swamp beast whose head AND both arms are snake necks with heads.
# Middle head on the R15 Head; the two side heads sit on the hands, modelled pointing DOWN along the arm (snout = -Z,
# eyes on the rest-front -Y side) so they face forward / down when the arms (necks) are raised.
SC, SC2, SC3, BELLY = mat('SHScale', '#3A6A48'), mat('SHScale2', '#24442E'), mat('SHScale3', '#4E8A5A'), mat('SHBelly', '#C8C888')
FRILL, EYE, MOUTH, TEETH, DRIP, CLAW = mat('SHFrill', '#7A3A8A'), mat('SHEye', '#FFD23A', 2.8), mat('SHMouth', '#8A2A3A'), mat('SHTeeth', '#E8E0C8'), mat('SHDrip', '#9AE04A', 1.6), mat('SHClaw', '#2A2418')
MOSS = mat('SZMoss', '#3E6A2A')
t = Obj('Torso')
t.box(SC, (0, 0, 3.05), (2.2, 1.4, 2.1))
t.box(BELLY, (0, -0.71, 2.9), (1.3, 0.04, 1.8))
for z in (3.6, 3.2, 2.8, 2.4): t.box(SC3, (0, -0.735, z), (1.2, 0.03, 0.06))
for i, z in enumerate((3.9, 3.4, 2.9, 2.4)):                               # back spines
    t.box(SC2, (0, 0.82, z), (0.16, 0.4, 0.4), rot=(-30, 0, 0), taper=(0.3, 0.3))
    t.box(FRILL, (0, 0.76, z - 0.2), (0.04, 0.3, 0.4))
for x, y, z in ((-0.7, -0.705, 3.6), (0.8, -0.705, 2.4), (0.75, 0.705, 3.3), (-0.6, 0.705, 2.5)):
    t.box(SC2, (x, y, z), (0.3, 0.04, 0.3))
t.box(MOSS, (-0.7, 0, 4.08), (0.6, 1.0, 0.1)).box(MOSS, (0.75, 0.2, 4.08), (0.5, 0.8, 0.1))
t.box(SC2, (0, 0, 2.1), (2.24, 1.44, 0.2))
t.build()
# middle head (on a short thick neck)
h = Obj('Head', bevel=0.06)
h.box(SC, (0, 0, 4.5), (1.0, 1.0, 0.8))                                    # neck
h.box(BELLY, (0, -0.52, 4.5), (0.6, 0.04, 0.7))
h.box(SC, (0, -0.35, 5.25), (1.3, 1.7, 0.75))                               # skull, long snout forward
h.box(SC3, (0, -0.35, 5.64), (0.9, 1.4, 0.06))
h.box(SC2, (0, -0.45, 4.78), (1.1, 1.4, 0.2))                               # lower jaw
h.box(MOUTH, (0, -1.21, 4.98), (1.0, 0.04, 0.32))                          # open maw front
for x in (-0.36, -0.12, 0.12, 0.36): h.box(TEETH, (x, -1.22, 5.08), (0.1, 0.03, 0.14))
for x in (-0.25, 0.25): h.box(TEETH, (x, -1.22, 4.88), (0.1, 0.03, 0.12))
for sx in (-1, 1):
    h.box(SC2, (0.66 * sx, -0.75, 5.42), (0.04, 0.4, 0.24)).box(EYE, (0.68 * sx, -0.75, 5.42), (0.03, 0.22, 0.12))
    h.box(FRILL, (0.75 * sx, 0.35, 5.3), (0.5, 0.06, 0.8), rot=(0, 0, 20 * sx))    # frills
h.box(DRIP, (0.3, -1.22, 4.68), (0.1, 0.03, 0.3))
h.build()
def neckarm(name, sx):
    a = Obj(name, bevel=0.05); x = 1.5 * sx
    a.box(SC, (x, 0, 3.4), (1.0, 1.0, 1.4))                                 # shoulder root
    a.box(SC2, (x, 0, 3.0), (1.04, 1.04, 0.14))
    a.box(SC, (x, 0, 2.3), (0.86, 0.86, 1.3))                               # neck
    a.box(BELLY, (x, 0.44, 2.4), (0.5, 0.04, 1.6))                          # throat (rest-back = underside when raised)
    a.box(SC2, (x, -0.44, 2.6), (0.2, 0.04, 1.2))                           # dorsal stripe
    a.box(FRILL, (x + 0.45 * sx, 0, 2.4), (0.04, 0.4, 1.0))
    # snake head on the hand, snout down
    a.box(SC, (x, 0, 1.25), (1.0, 1.0, 0.9))
    a.box(SC, (x, -0.12, 0.55), (0.86, 0.66, 0.6))                          # upper jaw/snout (rest-front side)
    a.box(SC2, (x, 0.3, 0.6), (0.8, 0.36, 0.5))                             # lower jaw (rest-back side)
    a.box(MOUTH, (x, 0.08, 0.32), (0.7, 0.2, 0.06))
    for dx in (-0.25, 0, 0.25): a.box(TEETH, (x + dx, -0.06, 0.29), (0.08, 0.08, 0.06))
    for ex in (-0.3, 0.3): a.box(EYE, (x + ex, -0.52, 1.0), (0.18, 0.03, 0.12))
    a.box(SC3, (x, -0.51, 1.3), (0.6, 0.03, 0.3))
    if sx > 0: a.box(DRIP, (x - 0.2, 0.2, 0.15), (0.08, 0.08, 0.3))
    a.build()
neckarm('RightArm', 1); neckarm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.58 * sx
    l.box(SC, (x, 0, 1.2), (1.14, 1.2, 1.6))
    l.box(SC2, (x + 0.58 * sx, 0, 1.4), (0.04, 0.6, 0.6))
    l.box(BELLY, (x, -0.61, 1.0), (0.6, 0.04, 0.6))
    l.box(SC2, (x, -0.1, 0.22), (1.2, 1.4, 0.44))
    for dx in (-0.35, 0, 0.35): l.box(CLAW, (x + dx, -0.86, 0.12), (0.16, 0.2, 0.2), taper=(0.6, 0.6))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs16/out_models/myw_swamphydra.glb')
print(render_preview('/home/claude/mobs16/out_models/sh.png', center=(0, -0.5, 3.3), dist=14))
