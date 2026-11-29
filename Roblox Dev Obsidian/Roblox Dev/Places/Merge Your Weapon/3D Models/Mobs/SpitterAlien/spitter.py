exec(open('/home/claude/mobs13/common.py').read())
reset()
# Spitter Alien (World 2, Zone 13): tall skinny alien zombie - lime skin with dark spots, long cranium crest, huge black
# eyes, a swollen glowing ACID SAC on the throat, thin limbs with long 3-finger claws, bony shoulder spurs.
SKIN, SKIN2, SPOT = mat('SASkin', '#9AC85A'), mat('SASkin2', '#7AA83E'), mat('SASpot', '#4E7A2A')
SAC, SAC2, EYE, SHINE = mat('SASac', '#C8FF3A', 2.0), mat('SASac2', '#8ACC2A'), mat('SAEye', '#0E0E14'), mat('SAShine', '#E8FFE8', 1.5)
BONE, CLAW, MAW, RAG = mat('SABone', '#E0D6B8'), mat('SAClaw', '#2A2E1E'), mat('SAMaw', '#3A1E2A'), mat('SARag', '#6A5A7A')
t = Obj('Torso')
t.box(SKIN, (0, 0, 3.05), (1.7, 0.9, 2.1))
t.box(SKIN2, (0, -0.455, 3.0), (1.1, 0.04, 1.6))                 # ribbed chest
for z in (3.6, 3.25, 2.9, 2.55): t.box(BONE, (0, -0.48, z), (1.2, 0.04, 0.1))
for (x, z) in ((0.55, 3.7), (-0.5, 2.6), (0.35, 2.3), (-0.6, 3.4)): t.box(SPOT, (x, 0.455, z), (0.26, 0.03, 0.26))
t.box(RAG, (0, 0, 2.15), (1.76, 0.96, 0.3))                       # torn loincloth band
t.box(RAG, (0.3, -0.48, 1.85), (0.5, 0.04, 0.5)).box(RAG, (-0.35, -0.48, 1.9), (0.4, 0.04, 0.4))
for x in (-0.3, 0.3): t.box(BONE, (x, 0.5, 3.7), (0.16, 0.2, 0.5), rot=(-25, 0, 0))   # spine spurs
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.95), (1.3, 1.3, 1.3))
h.box(SAC, (0, -0.3, 4.3), (1.1, 0.9, 0.55))                     # swollen glowing throat sac
h.box(SAC2, (0, -0.76, 4.3), (0.7, 0.04, 0.3))
for x in (-0.33, 0.33): h.box(EYE, (x, -0.66, 5.1), (0.46, 0.04, 0.36), rot=(0, 15 if x > 0 else -15, 0)).box(SHINE, (x - 0.08, -0.685, 5.18), (0.1, 0.02, 0.08))
h.box(MAW, (0, -0.66, 4.68), (0.5, 0.04, 0.14))
h.box(SPOT, (0.66, 0.1, 5.2), (0.03, 0.3, 0.3)).box(SPOT, (-0.66, -0.2, 4.9), (0.03, 0.26, 0.26))
h.build()
c = Obj('Hat')     # long swept-back cranium crest
c.box(SKIN2, (0, 0.2, 5.75), (1.1, 1.3, 0.3))
c.box(SKIN2, (0, 0.6, 6.15), (0.8, 0.9, 0.6), rot=(-30, 0, 0), taper=(0.5, 0.6))
c.box(SPOT, (0, 0.85, 6.35), (0.3, 0.3, 0.3), rot=(-30, 0, 0))
c.build()
def arm(name, sx):
    a = Obj(name); x = 1.3 * sx
    a.box(SKIN, (x, 0, 2.8), (0.7, 0.7, 2.6))
    a.box(BONE, (x + 0.1 * sx, 0, 4.15), (0.5, 0.5, 0.3), taper=(0.3, 0.3))          # shoulder spur
    a.box(SKIN2, (x, 0, 2.95), (0.76, 0.76, 0.14))
    a.box(SPOT, (x, -0.36, 3.4), (0.2, 0.03, 0.2))
    a.box(SKIN2, (x, 0, 1.3), (0.62, 0.62, 0.4))
    for dx in (-0.2, 0, 0.2): a.box(CLAW, (x + dx, -0.12, 0.75), (0.12, 0.3, 0.7), taper=(0.5, 0.5), rot=(-10, 0, 0))   # long claws
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.45 * sx
    l.box(SKIN, (x, 0, 1.15), (0.74, 0.8, 1.7))
    l.box(SKIN2, (x, 0, 1.0), (0.8, 0.86, 0.16))
    l.box(SKIN2, (x, -0.15, 0.2), (0.84, 1.1, 0.4))
    for dx in (-0.25, 0.25): l.box(CLAW, (x + dx, -0.72, 0.1), (0.14, 0.3, 0.16))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs13/out_models/myw_spitter.glb')
print(render_preview('/home/claude/mobs13/out_models/sp.png', center=(0, 0, 3.4), dist=12.5))
