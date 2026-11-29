exec(open('/home/claude/mobs18/common.py').read())
reset()
# Kraken (World 2, Zone 18 boss): a humanoid octopus - bulbous mantle head with big yellow eyes (horizontal pupils) and
# glowing cyan spots, a torso crusted with barnacles and seaweed; TENTACLES instead of arms (long, curling at the tips,
# pale suckers on the inside) and two clusters of tentacles instead of legs.
SK, SK2, SK3, SUCK, EYE, PUP, GLOW, BARN, WEED = mat('KRSkin', '#A83A5A'), mat('KRSkin2', '#7A2A44'), mat('KRSkin3', '#C85A78'), mat('KRSucker', '#F0B8C0'), mat('KREye', '#FFD84A', 2.0), mat('KRPupil', '#141014'), mat('KRGlow', '#5AE8FF', 2.6), mat('KRBarnacle', '#C8C0A8'), mat('KRWeed', '#3E6A3A')
t = Obj('Torso')
t.box(SK, (0, 0, 3.05), (2.2, 1.3, 2.1))
t.box(SK3, (0, -0.66, 3.1), (1.4, 0.04, 1.6))
for x, z in ((-0.5, 3.6), (0.3, 3.3), (-0.2, 2.8), (0.6, 2.5)): t.box(GLOW, (x, -0.685, z), (0.14, 0.02, 0.14))
for x, y, z in ((0.85, -0.66, 3.7), (-0.8, -0.66, 2.6), (0.7, 0.66, 3.0), (-0.6, 0.66, 3.6)):
    t.box(BARN, (x, y, z), (0.32, 0.12, 0.26)).box(SK2, (x, y * 1.07, z), (0.12, 0.04, 0.1))
t.box(WEED, (-0.9, -0.67, 3.3), (0.2, 0.03, 1.2)).box(WEED, (0.95, 0.67, 2.7), (0.2, 0.03, 1.0))
t.box(SK2, (0, 0, 2.15), (2.24, 1.34, 0.3))
t.build()
h = Obj('Head', bevel=0.1)
h.box(SK, (0, 0.05, 4.95), (2.0, 2.0, 1.6))                                   # mantle, swept back
h.box(SK, (0, 0.35, 6.05), (1.8, 1.9, 1.0))
h.box(SK3, (0, 0.7, 6.75), (1.3, 1.5, 0.6))
h.box(SK3, (0, 1.05, 7.2), (0.8, 0.9, 0.4))
h.box(SK2, (0, 0.6, 6.12), (1.84, 0.1, 0.9))                                  # ridge band
for x, z in ((-0.55, 5.6), (0.5, 5.75), (0.1, 6.2), (-0.3, 6.5), (0.6, 6.4)):
    h.box(GLOW, (x, -0.97 + (z - 5.6) * 0.3, z), (0.15, 0.04, 0.15))          # glowing spots on the front of the mantle
for x, y, z in ((0.92, 0.5, 6.0), (-0.92, 0.2, 5.4), (0.6, 1.0, 6.9)): h.box(GLOW, (x, y, z), (0.04, 0.14, 0.14))
for sx in (-1, 1):
    h.box(EYE, (0.62 * sx, -0.97, 5.05), (0.58, 0.08, 0.5)).box(PUP, (0.62 * sx, -1.02, 5.05), (0.42, 0.03, 0.1))
    h.box(SK2, (0.62 * sx, -0.96, 5.38), (0.66, 0.08, 0.14))                     # heavy brow
# face tentacles hanging over the chest (a 'beard' of 5)
for i, x in enumerate((-0.6, -0.3, 0.0, 0.3, 0.6)):
    L = 1.0 + (0.4 if i == 2 else 0.2 if i in (1, 3) else 0.0)
    h.box(SK, (x, -0.92, 4.3 - L / 2), (0.24, 0.28, L))
    h.box(SK3, (x + (0.06 if x >= 0 else -0.06), -1.02, 4.25 - L), (0.2, 0.36, 0.22))  # curled tip
    h.box(SUCK, (x, -1.065, 4.0 - L / 2), (0.12, 0.02, 0.12))
h.build()
def tent(name, sx):
    a = Obj(name, bevel=0.05); x = 1.5 * sx
    a.box(SK, (x, 0, 3.5), (1.1, 1.1, 1.3))                                     # shoulder
    segs = ((2.6, 0.96, 0.0), (1.85, 0.84, 0.1), (1.2, 0.72, -0.08), (0.65, 0.6, 0.1))
    for z, w, off in segs: a.box(SK, (x + off * sx, off, z), (w, w, 0.8))       # wavy, tapering
    a.box(SK, (x + 0.1 * sx, -0.25, 0.2), (0.46, 0.8, 0.32))                     # curl forward at the tip
    a.box(SK3, (x, 0.44, 2.4), (0.56, 0.06, 2.6))                              # pale inside
    for z in (3.0, 2.5, 2.0, 1.5, 1.05, 0.7): a.box(SUCK, (x, 0.48, z), (0.22, 0.04, 0.22))
    a.box(SK2, (x + 0.56 * sx, 0, 3.0), (0.04, 0.4, 1.0))
    a.box(GLOW, (x + 0.49 * sx, 0, 2.6), (0.03, 0.12, 0.12)).box(GLOW, (x + 0.37 * sx, 0, 1.2), (0.03, 0.1, 0.1))
    a.build()
tent('RightArm', 1); tent('LeftArm', -1)
def legs(name, sx):
    l = Obj(name, bevel=0.05); x = 0.58 * sx
    l.box(SK, (x, 0, 1.3), (1.16, 1.2, 1.4))
    l.box(SK2, (x, 0, 0.65), (1.1, 1.14, 0.3))
    for dx, dy in ((-0.3, -0.35), (0.32, 0.3), (0.35 * sx, -0.45)):            # three tentacles per leg, splayed
        l.box(SK, (x + dx, dy, 0.36), (0.46, 0.46, 0.5))
        l.box(SK3, (x + dx * 1.7, dy * 1.9, 0.11), (0.38, 0.5, 0.22))
        l.box(SUCK, (x + dx * 1.7, dy * 1.9, 0.235), (0.16, 0.2, 0.03))
    l.box(SK2, (x, -0.62, 1.4), (0.5, 0.04, 0.6))
    l.build()
legs('RightLeg', 1); legs('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs18/out_models/myw_kraken.glb')
print(render_preview('/home/claude/mobs18/out_models/kr.png', center=(0, -0.4, 3.5), dist=15))
