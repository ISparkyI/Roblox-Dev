exec(open('/home/claude/mobs12/common.py').read())
reset()
# Cyber Punk (World 2, Zone 12 Neon City): zombie punk - pink neon mohawk, black studded leather jacket, CYBER RIGHT ARM
# (steel with teal glow lines), red cyber-eye, ripped jeans, boots.
SKIN, SKIN2 = mat('Z12Skin', '#8EA89C'), mat('Z12Skin2', '#6E887C')
LEATH, LEATH2, STUD = mat('CPLeather', '#1C1C24'), mat('CPLeather2', '#2C2C38'), mat('CPStud', '#C9CED6')
TEE, JEANS, JEANS2, BOOT = mat('CPTee', '#E83A8A'), mat('CPJeans', '#3A5A8A'), mat('CPJeans2', '#5A7AA8'), mat('CPBoot', '#141418')
STEEL, STEEL2, GLOW = mat('CPSteel', '#8A929E'), mat('CPSteel2', '#4A505C'), mat('CPGlow', '#3AF0E0', 2.5)
HAWK, HAWK2, CEYE = mat('CPHawk', '#FF3AA8', 2.0), mat('CPHawk2', '#B42A78'), mat('CPCyberEye', '#FF2A2A', 3.0)
DARK, EYE, TEETH, MOUTH = mat('Z12Dark', '#101418'), mat('CPEye', '#E8F04A', 2.0), mat('Z12Teeth', '#DCD6C4'), mat('Z12Mouth', '#26141A')
t = Obj('Torso')
t.box(TEE, (0, 0, 3.05), (2.0, 1.08, 2.1))
t.box(LEATH, (-0.7, 0, 3.08), (0.64, 1.16, 2.06)).box(LEATH, (0.7, 0, 3.08), (0.64, 1.16, 2.06))
t.box(LEATH, (0, 0.06, 3.08), (2.08, 1.06, 2.06))
t.box(LEATH2, (-0.62, -0.6, 3.78), (0.5, 0.04, 0.5), rot=(0, 20, 0)).box(LEATH2, (0.62, -0.6, 3.78), (0.5, 0.04, 0.5), rot=(0, -20, 0))
for z in (3.6, 3.2, 2.8, 2.4): t.box(STUD, (-0.72, -0.6, z), (0.1, 0.04, 0.1)).box(STUD, (0.72, -0.6, z), (0.1, 0.04, 0.1))
for x in (-0.6, -0.2, 0.2, 0.6): t.box(STUD, (x, 0.6, 3.85), (0.12, 0.04, 0.12))      # studs across the back
t.box(HAWK, (0, 0.6, 3.1), (0.5, 0.03, 0.5), rot=(0, 45, 0))                          # neon patch on the back
t.box(BOOT, (0, 0, 2.08), (2.04, 1.1, 0.2))                                           # belt
t.box(STUD, (0, -0.57, 2.08), (0.3, 0.04, 0.16))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.56, 1.44, 1.54))
h.box(SKIN2, (0, -0.78, 4.74), (0.24, 0.14, 0.3))
h.box(DARK, (-0.36, -0.73, 4.98), (0.42, 0.04, 0.32)).box(EYE, (-0.36, -0.755, 4.98), (0.18, 0.03, 0.14))
h.box(STEEL2, (0.36, -0.735, 4.98), (0.5, 0.05, 0.42)).box(CEYE, (0.36, -0.765, 4.98), (0.22, 0.03, 0.22))   # cyber eye
h.box(STEEL2, (0.785, 0, 4.95), (0.04, 0.5, 0.3))                                    # implant on the temple
h.box(MOUTH, (0, -0.73, 4.42), (0.84, 0.04, 0.22))
for x in (-0.25, 0.05, 0.28): h.box(TEETH, (x, -0.745, 4.47), (0.12, 0.03, 0.1))
h.box(STUD, (-0.785, 0, 4.85), (0.04, 0.12, 0.12)).box(STUD, (-0.785, 0, 4.65), (0.04, 0.12, 0.12))   # ear rings
h.build()
c = Obj('Hat')     # shaved sides + tall pink MOHAWK spikes
c.box(SKIN2, (0, 0.04, 5.65), (1.58, 1.46, 0.16))
for i, y in enumerate((-0.55, -0.2, 0.15, 0.5)):
    c.box(HAWK, (0, y, 6.05 + (0.15 if i in (1, 2) else 0)), (0.3, 0.3, 0.85 + (0.3 if i in (1, 2) else 0)), rot=(-14 + i * 9, 0, 0), taper=(0.3, 0.5))
c.box(HAWK2, (0, 0.0, 5.78), (0.36, 1.3, 0.12))
c.build()
def arm(name, sx, cyber):
    a = Obj(name); x = 1.47 * sx
    a.box(LEATH, (x, 0, 3.35), (1.06, 1.06, 1.5)).box(STUD, (x, 0, 4.1), (0.8, 0.8, 0.06))
    if cyber:   # steel cyber arm from the elbow: plates, glow lines, piston, claw fingers
        a.box(STEEL, (x, 0, 2.0), (0.92, 0.92, 1.3))
        a.box(STEEL2, (x, 0, 2.55), (1.0, 1.0, 0.2)).box(STEEL2, (x, 0, 1.45), (0.98, 0.98, 0.16))
        a.box(GLOW, (x, -0.475, 2.0), (0.1, 0.03, 0.9)).box(GLOW, (x - 0.475 * sx, 0, 2.0), (0.03, 0.1, 0.9))
        a.box(STEEL2, (x, 0, 1.12), (0.9, 0.9, 0.5))
        for dx in (-0.28, 0, 0.28): a.box(STEEL, (x + dx, -0.14, 0.8), (0.2, 0.5, 0.3))
        a.box(GLOW, (x, -0.46, 1.15), (0.6, 0.03, 0.08))
    else:
        a.box(LEATH, (x, 0, 2.15), (1.04, 1.04, 0.95))
        a.box(SKIN, (x, 0, 1.2), (0.9, 0.9, 0.95))
        for dx in (-0.28, 0, 0.28): a.box(SKIN2, (x + dx, -0.14, 0.85), (0.2, 0.5, 0.3))
    a.build()
arm('RightArm', 1, True); arm('LeftArm', -1, False)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(JEANS, (x, 0, 1.15), (1.04, 1.1, 1.7))
    l.box(SKIN, (x + 0.1 * sx, -0.56, 1.25), (0.42, 0.04, 0.26))          # rip at the knee
    l.box(JEANS2, (x + 0.1 * sx, -0.565, 1.43), (0.48, 0.04, 0.08))
    l.box(BOOT, (x, -0.08, 0.25), (1.1, 1.32, 0.5)).box(STUD, (x, -0.75, 0.42), (0.6, 0.04, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs12/out_models/myw_cyberpunk.glb')
print(render_preview('/home/claude/mobs12/out_models/cp.png', center=(0, 0, 3.4), dist=12.5))
