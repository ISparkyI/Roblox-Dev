exec(open('/home/claude/mobs13/common.py').read())
reset()
# Sand Crawler (World 2, Zone 13 Alien Desert): alien zombie bug that runs on all fours - sandy chitin armour plates
# on the back, wide flat head with 4 lime eyes and side mandibles, clawed hands and feet.
CHIT, CHIT2, CHIT3 = mat('SCChitin', '#D8B46A'), mat('SCChitin2', '#A8823E'), mat('SCChitin3', '#6E5228')
BELLY, EYE, MAW, FANG = mat('SCBelly', '#E8D2A0'), mat('SCEye', '#B4FF3A', 2.5), mat('SCMaw', '#3A1E1A'), mat('SCFang', '#F0E6C8')
CLAW, SPOT = mat('SCClaw', '#2A2018'), mat('SCSpot', '#8A6A30')
t = Obj('Torso')
t.box(BELLY, (0, 0, 3.05), (1.96, 1.04, 2.1))
t.box(CHIT, (0, 0.12, 3.05), (2.04, 0.9, 2.12))
for i, z in enumerate((3.75, 3.2, 2.65, 2.1)):          # overlapping back plates
    t.box(CHIT2 if i % 2 else CHIT, (0, 0.6, z), (2.0 - i * 0.1, 0.24, 0.62), rot=(-12, 0, 0))
for z in (3.5, 2.9, 2.35): t.box(SPOT, (0.55, 0.735, z), (0.22, 0.03, 0.22)).box(SPOT, (-0.55, 0.735, z), (0.22, 0.03, 0.22))
for z in (3.6, 3.0, 2.4): t.box(CHIT3, (0, -0.535, z), (1.4, 0.04, 0.14))   # belly segments
t.box(CHIT2, (0, 0.8, 1.9), (0.5, 0.4, 0.5), taper=(0.3, 0.3), rot=(40, 0, 0))   # tail spike
t.build()
h = Obj('Head')
h.box(CHIT, (0, -0.1, 4.75), (1.9, 1.6, 1.3))
h.box(CHIT2, (0, 0.1, 5.42), (1.7, 1.3, 0.12))
for x, z, s in ((-0.5, 5.0, 0.26), (0.5, 5.0, 0.26), (-0.25, 4.78, 0.18), (0.25, 4.78, 0.18)):
    h.box(CLAW, (x, -0.905, z), (s + 0.08, 0.03, s + 0.06)).box(EYE, (x, -0.925, z), (s, 0.03, s))
h.box(MAW, (0, -0.905, 4.38), (1.0, 0.04, 0.32))
for x in (-0.36, -0.12, 0.12, 0.36): h.box(FANG, (x, -0.92, 4.45), (0.1, 0.03, 0.16))
for sx in (-1, 1):   # mandibles on both sides of the mouth
    h.box(CHIT3, (0.85 * sx, -0.95, 4.3), (0.22, 0.6, 0.22), rot=(0, 0, 25 * sx))
    h.box(FANG, (0.7 * sx, -1.25, 4.25), (0.14, 0.3, 0.14), rot=(0, 0, -40 * sx))
h.build()
c = Obj('Hat')      # head crest ridges
for x in (-0.45, 0, 0.45): c.box(CHIT3, (x, 0.2, 5.6), (0.16, 1.0, 0.26), rot=(-20, 0, 0))
c.build()
def limb(name, x, top, arm):
    a = Obj(name)
    w = 0.92 if arm else 1.0
    lo = 1.6 if arm else 0.9             # chitin from here up, claw / foot below
    a.box(CHIT, (x, 0, (top + lo) / 2), (w, w, top - lo))
    a.box(CHIT2, (x, 0, top - 0.25), (w + 0.08, w + 0.08, 0.36))
    a.box(CHIT3, (x, 0, lo + 0.08), (w + 0.04, w + 0.04, 0.16))
    a.box(BELLY, (x, 0, lo / 2 + (0.35 if arm else 0)), (w - 0.06, w - 0.06, lo - (0.7 if arm else 0)))
    for dx in (-0.28, 0, 0.28): a.box(CLAW, (x + dx, -0.25, 0.62 if arm else 0.08), (0.18, 0.62, 0.22), taper=(0.4, 0.4))
    a.build()
limb('RightArm', 1.47, 4.1, True); limb('LeftArm', -1.47, 4.1, True)
limb('RightLeg', 0.52, 2.0, False); limb('LeftLeg', -0.52, 2.0, False)
if '--export' in sys.argv: export('/home/claude/mobs13/out_models/myw_sandcrawler.glb')
print(render_preview('/home/claude/mobs13/out_models/sc.png', center=(0, 0, 3.2), dist=12.5))
