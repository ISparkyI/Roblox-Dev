exec(open('/home/claude/mobs20/common.py').read())
reset()
# Bio Engineer (World 2, Zone 20): zombie scientist in a yellow biohazard suit with black seams, a big round helmet with a
# CRACKED visor (pale face and a red eye behind it), an air tank on the back, a tablet in the left hand and a SYRINGE GUN in
# the right (modelled along the arm, barrel down from the fist, with a glowing green vial).
SUIT, SUIT2, SEAM, VIS, CRK, SKIN, EYE = mat('BESuit', '#E8C83A'), mat('BESuit2', '#B8961E'), mat('BESeam', '#1E1E22'), mat('BEVisor', '#3A5A6A'), mat('BECrack', '#D8F0FF'), mat('Z20Skin', '#9AA88A'), mat('BEEye', '#FF4A4A', 2.6)
TANK, GLOVE, BOOT, GUN, VIAL, NEEDLE, TAB, SCR, HAZ = mat('BETank', '#C8CCD4'), mat('BEGlove', '#2A2A30'), mat('BEBoot', '#2A2A30'), mat('BEGun', '#4A5058'), mat('BEVial', '#7CFF3A', 2.2), mat('BENeedle', '#E0E8F0'), mat('BETablet', '#2A2E36'), mat('BEScreen', '#5AE8FF', 2.0), mat('BEHazard', '#141414')
t = Obj('Torso')
t.box(SUIT, (0, 0, 3.0), (2.0, 1.1, 2.1))
t.box(SEAM, (0, -0.565, 3.0), (0.08, 0.03, 2.0))
t.box(HAZ, (0.5, -0.57, 3.5), (0.4, 0.03, 0.4), rot=(0, 45, 0))             # biohazard badge
t.box(SUIT, (0.5, -0.585, 3.5), (0.16, 0.02, 0.16))
t.box(SUIT2, (0, 0, 2.2), (2.04, 1.14, 0.24))
t.box(TANK, (0, 0.85, 3.2), (1.0, 0.6, 1.6))
t.box(SEAM, (0, 0.85, 4.05), (0.4, 0.3, 0.12))
t.cyl(SEAM, (0.45, 0.6, 4.1), 0.08, 0.6, axis='Y')
t.build()
h = Obj('Head', bevel=0.08)
h.box(SUIT, (0, 0, 4.95), (1.7, 1.7, 1.66))
h.box(VIS, (0, -0.86, 4.98), (1.3, 0.04, 0.9))
h.box(SKIN, (0.15, -0.88, 4.9), (0.7, 0.03, 0.6))                            # face behind the broken visor
h.box(EYE, (0.3, -0.9, 5.05), (0.16, 0.02, 0.12)).box(SEAM, (-0.05, -0.9, 5.05), (0.16, 0.02, 0.1))
vcrack(h, CRK, [(-0.5, 5.3), (-0.2, 5.05), (-0.35, 4.8), (-0.1, 4.6)], -0.885)
vcrack(h, CRK, [(-0.2, 5.05), (0.15, 5.3)], -0.885)
h.box(SUIT2, (0, -0.85, 5.48), (1.4, 0.06, 0.1))
h.build()
def arm(name, sx):
    a = Obj(name); x = 1.47 * sx
    a.box(SUIT, (x, 0, 3.3), (1.08, 1.08, 1.6))
    a.box(SEAM, (x, 0, 2.55), (1.1, 1.1, 0.06))
    a.box(SUIT, (x, 0, 1.9), (1.02, 1.02, 1.2))
    a.box(GLOVE, (x, 0, 1.0), (1.06, 1.06, 0.7))
    for dx in (-0.3, 0, 0.3): a.box(GLOVE, (x + dx, -0.2, 0.6), (0.22, 0.5, 0.26))
    a.build()
arm('RightArm', 1); arm('LeftArm', -1)
def leg(name, sx):
    l = Obj(name); x = 0.52 * sx
    l.box(SUIT, (x, 0, 1.3), (1.04, 1.1, 1.5))
    l.box(SEAM, (x, -0.56, 1.0), (0.5, 0.03, 0.06))
    l.box(BOOT, (x, -0.06, 0.3), (1.1, 1.26, 0.6))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
g = Obj('Syringe', bevel=0.02)
X, Y = 1.47, -0.05
g.box(GUN, (X, Y, -0.1), (0.36, 0.44, 1.8))                                  # body z 0.8 .. -1.0
g.box(VIAL, (X + 0.24, Y, -0.2), (0.14, 0.3, 0.9))                           # glowing vial on the side
g.box(GUN, (X, Y + 0.05, 1.25), (0.26, 0.4, 0.6))                            # grip-stock behind the fist
g.box(NEEDLE, (X, Y, -1.3), (0.12, 0.12, 0.6))
g.box(NEEDLE, (X, Y, -1.75), (0.04, 0.04, 0.4))
g.build()
tb = Obj('Tablet', bevel=0.02)
tb.box(TAB, (-1.47, -0.5, 0.95), (0.12, 0.9, 1.2))
tb.box(SCR, (-1.535, -0.5, 0.97), (0.02, 0.76, 1.0))
tb.build()
if '--export' in sys.argv: export('/home/claude/mobs20/out_models/myw_bioengineer.glb')
print(render_preview('/home/claude/mobs20/out_models/be.png', center=(0, -0.5, 3.4), dist=14))
