exec(open('/home/claude/mobs19/common.py').read())
reset()
# Acid Spitter (World 2, Zone 19): a hunched hive worker with a huge BLOATED glowing acid sac for a belly (lime, with dark
# ribs over it), dark purple chitin with pale plates, a wide head with a big drooling mouth and a frill, stubby arms.
CH, CH2, PL, SAC, SAC2, RIB = mat('ASChitin', '#3A2A4A'), mat('ASChitin2', '#24182E'), mat('ASPlate', '#8A6AA8'), mat('ASSac', '#B8FF3A', 1.8), mat('ASSac2', '#E8FF9A', 2.4), mat('ASRib', '#1E1426')
EYE, MOUTH, DRIP, FRILL = mat('ASEye', '#FFB83A', 2.4), mat('ASMouth', '#5A1A2A'), mat('ASDrip', '#B8FF3A', 2.0), mat('ASFrill', '#6A3A8A')
t = Obj('Torso')
t.box(CH, (0, 0.1, 3.3), (1.9, 1.0, 1.6))
t.box(PL, (0, 0.62, 3.4), (1.5, 0.06, 1.3))                                 # back plate
t.box(PL, (0, 0.62, 2.7), (1.2, 0.06, 0.5))
t.box(SAC, (0, -0.35, 2.5), (2.0, 1.6, 1.6))                                # bloated sac (front)
t.box(SAC2, (0.3, -1.16, 2.65), (0.6, 0.03, 0.5))                           # glowing highlight
for z in (3.1, 2.6, 2.1): t.box(RIB, (0, -1.16, z), (1.7, 0.04, 0.12))       # ribs over the sac
t.box(RIB, (0, -0.35, 1.68), (1.6, 1.4, 0.06))
t.box(CH2, (0, 0, 3.95), (1.5, 0.9, 0.2))
t.build()
h = Obj('Head')
h.box(CH, (0, -0.2, 4.7), (1.7, 1.3, 1.1))
h.box(FRILL, (0, 0.5, 5.2), (2.1, 0.1, 0.9))                                # frill behind the head
for sx in (-1, 1): h.box(FRILL, (1.0 * sx, 0.4, 4.9), (0.1, 0.4, 0.8))
h.box(MOUTH, (0, -0.86, 4.45), (1.2, 0.04, 0.4))
for x in (-0.4, -0.15, 0.15, 0.4): h.box(PL, (x, -0.875, 4.6), (0.1, 0.03, 0.14))
h.box(DRIP, (0.2, -0.87, 4.1), (0.12, 0.04, 0.4)).box(DRIP, (-0.35, -0.87, 4.17), (0.1, 0.04, 0.25))
for sx in (-1, 1): h.box(EYE, (0.5 * sx, -0.86, 5.0), (0.24, 0.04, 0.18)).box(EYE, (0.75 * sx, -0.7, 5.12), (0.16, 0.1, 0.12))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.4 * sx
    a.box(CH, (x, 0, 3.5), (0.9, 0.9, 1.0))
    a.box(PL, (x + 0.46 * sx, 0, 3.6), (0.04, 0.6, 0.6))
    a.box(CH2, (x, 0, 2.5), (0.72, 0.72, 1.0))
    a.box(CH, (x, 0, 1.7), (0.7, 0.7, 0.8))
    for dx in (-0.2, 0.2): a.box(PL, (x + dx, -0.2, 1.05), (0.18, 0.5, 0.5), rot=(-20, 0, 0))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.55 * sx
    l.box(CH, (x, 0, 1.3), (0.9, 0.95, 1.2))
    l.box(CH2, (x, 0, 0.55), (0.8, 0.85, 0.5))
    l.box(PL, (x, -0.5, 1.2), (0.5, 0.04, 0.6))
    l.box(CH2, (x, -0.2, 0.15), (1.0, 1.2, 0.3))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs19/out_models/myw_acidspitter.glb')
print(render_preview('/home/claude/mobs19/out_models/as.png', center=(0, -0.4, 3.2), dist=13))
