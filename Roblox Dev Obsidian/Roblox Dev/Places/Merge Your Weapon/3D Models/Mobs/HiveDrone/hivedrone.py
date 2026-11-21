exec(open('/home/claude/mobs19/common.py').read())
reset()
# Hive Drone (World 2, Zone 19 Alien Hive): zombified insect soldier - glossy black chitin with hot-pink stripes, huge
# glowing magenta compound eyes, mandibles, translucent veined wings on the back, a striped abdomen with a STINGER
# hanging behind, thin jointed limbs ending in hooked claws.
CH, CH2, PINK, PINK2, EYE = mat('HDChitin', '#1E1A22'), mat('HDChitin2', '#3A3044'), mat('HDPink', '#E85AA8'), mat('HDPink2', '#A83A7A'), mat('HDEye', '#FF5AD8', 2.6)
WING, WING2, STING, MAND = mat('HDWing', '#C8B8E8'), mat('HDWing2', '#8A78B8'), mat('HDSting', '#F0E0F0'), mat('HDMandible', '#5A4A62')
t = Obj('Torso')
t.box(CH, (0, 0, 3.15), (1.8, 1.0, 1.9))                                  # thorax
for z in (3.7, 3.25, 2.8): t.box(PINK, (0, -0.51, z), (1.5, 0.04, 0.14))
t.box(CH2, (0, 0, 2.2), (1.3, 0.9, 0.3))                                   # waist (narrow)
t.box(CH, (0, 0.9, 2.3), (1.3, 1.4, 1.1), rot=(-25, 0, 0))                  # abdomen hanging behind
for i, z in enumerate((2.6, 2.3, 2.0)): t.box(PINK, (0, 0.95 + i * 0.12, z), (1.34, 1.2 - i * 0.2, 0.12), rot=(-25, 0, 0))
t.box(STING, (0, 1.75, 1.75), (0.2, 0.7, 0.2), rot=(-40, 0, 0), taper=(0.2, 0.2))   # stinger
for sx in (-1, 1):                                                          # wings
    t.box(WING, (0.55 * sx, 0.62, 3.9), (1.2, 0.04, 2.0), rot=(0, 25 * sx, 0))
    t.box(WING2, (0.55 * sx, 0.645, 3.9), (0.06, 0.02, 1.8), rot=(0, 25 * sx, 0))
t.build()
h = Obj('Head')
h.box(CH, (0, -0.1, 4.75), (1.3, 1.3, 1.2))
for sx in (-1, 1):
    h.box(EYE, (0.45 * sx, -0.73, 4.95), (0.5, 0.2, 0.6))                    # compound eyes, bulging
    h.box(MAND, (0.25 * sx, -0.85, 4.2), (0.18, 0.5, 0.16), rot=(0, 0, 20 * sx)) # mandibles
    h.box(CH2, (0.3 * sx, -0.2, 5.55), (0.08, 0.08, 0.7), rot=(25, 0, 15 * sx))   # antennae
    h.box(PINK, (0.42 * sx, -0.35, 5.9), (0.12, 0.12, 0.12))
h.box(PINK2, (0, -0.76, 4.5), (0.4, 0.04, 0.2))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.3 * sx
    a.box(CH, (x, 0, 3.55), (0.8, 0.8, 0.9))
    a.box(CH2, (x, 0, 2.75), (0.6, 0.6, 1.2))
    a.box(PINK, (x, 0, 2.3), (0.64, 0.64, 0.1))
    a.box(CH, (x, 0, 1.75), (0.56, 0.56, 1.2))
    a.box(CH2, (x, -0.2, 0.95), (0.4, 0.8, 0.5), rot=(-25, 0, 0))            # hooked claw
    a.box(PINK2, (x, -0.55, 0.75), (0.16, 0.3, 0.3), rot=(-50, 0, 0))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.48 * sx
    l.box(CH, (x, 0, 1.45), (0.74, 0.8, 1.1))
    l.box(CH2, (x, 0, 0.75), (0.56, 0.6, 0.9))
    l.box(PINK, (x, 0, 0.98), (0.6, 0.64, 0.1))
    l.box(CH, (x, -0.2, 0.15), (0.7, 1.0, 0.3))
    l.box(CH2, (x, -0.72, 0.12), (0.24, 0.24, 0.2))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
if '--export' in sys.argv: export('/home/claude/mobs19/out_models/myw_hivedrone.glb')
print(render_preview('/home/claude/mobs19/out_models/hd.png', center=(0, 0, 3.2), dist=13))
