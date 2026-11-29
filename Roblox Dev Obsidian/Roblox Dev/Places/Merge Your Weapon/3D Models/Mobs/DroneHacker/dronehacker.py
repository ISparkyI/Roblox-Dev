exec(open('/home/claude/mobs12/common.py').read())
reset()
# Drone Hacker (World 2, Zone 12): skinny zombie hacker - dark purple hoodie (hood up), green visor over the eyes,
# backpack with antenna, holo-screen on the left wrist, a QUAD DRONE hovering over the right shoulder (thrown: HandAxe).
SKIN, SKIN2 = mat('Z12Skin', '#8EA89C'), mat('Z12Skin2', '#6E887C')
HOOD, HOOD2, STRING = mat('DHHoodie', '#3A2A5A'), mat('DHHoodie2', '#2A1E44'), mat('DHString', '#C9CED6')
PANTS, SHOE, SOLE = mat('DHPants', '#2A2E38'), mat('DHShoe', '#E8ECF0'), mat('DHSole', '#3AF0E0', 1.5)
VISOR, PACK, PACK2 = mat('DHVisor', '#5AFF8A', 2.5), mat('DHPack', '#22262E'), mat('DHPack2', '#3A404C')
HOLO, LED, DRONE, DRONE2, ROTOR = mat('DHHolo', '#3AF0E0', 2.0), mat('DHLed', '#FF3A5A', 3.0), mat('DHDrone', '#2E3440'), mat('DHDrone2', '#5A6270'), mat('DHRotor', '#9AA2AE')
DARK, TEETH, MOUTH = mat('Z12Dark', '#101418'), mat('Z12Teeth', '#DCD6C4'), mat('Z12Mouth', '#26141A')
t = Obj('Torso')
t.box(HOOD, (0, 0, 3.05), (1.96, 1.06, 2.1))
t.box(HOOD2, (0, -0.545, 2.55), (1.1, 0.04, 0.6))                         # front pocket
t.box(STRING, (-0.25, -0.545, 3.6), (0.06, 0.04, 0.6)).box(STRING, (0.25, -0.545, 3.6), (0.06, 0.04, 0.6))
t.box(HOOD2, (0, 0, 2.1), (2.0, 1.1, 0.2))                                # hem
# backpack + antenna
t.box(PACK, (0, 0.78, 3.0), (1.5, 0.5, 1.6)).box(PACK2, (0, 1.04, 2.7), (1.1, 0.04, 0.6)).box(LED, (0.5, 1.045, 3.5), (0.12, 0.03, 0.12))
t.box(PACK2, (0.55, 0.8, 4.2), (0.08, 0.08, 0.9)).box(LED, (0.55, 0.8, 4.7), (0.16, 0.16, 0.16))
t.build()
h = Obj('Head')
h.box(SKIN, (0, 0, 4.85), (1.5, 1.4, 1.5))
h.box(DARK, (0, -0.71, 4.98), (1.24, 0.03, 0.42))
h.box(VISOR, (0, -0.735, 4.98), (1.14, 0.03, 0.26))                       # visor slit
h.box(SKIN2, (0, -0.76, 4.7), (0.22, 0.12, 0.24))
h.box(MOUTH, (0, -0.71, 4.4), (0.7, 0.04, 0.18))
for x in (-0.2, 0.15): h.box(TEETH, (x, -0.725, 4.44), (0.12, 0.03, 0.1))
h.build()
c = Obj('Hat')     # hood up
c.box(HOOD, (0, 0.08, 5.7), (1.74, 1.6, 0.22))
c.box(HOOD, (-0.8, 0.08, 4.9), (0.14, 1.6, 1.62)).box(HOOD, (0.8, 0.08, 4.9), (0.14, 1.6, 1.62))
c.box(HOOD, (0, 0.82, 4.9), (1.74, 0.14, 1.62))
c.box(HOOD2, (0, -0.73, 5.58), (1.76, 0.08, 0.12))
c.build()
def arm(name, sx, holo):
    a = Obj(name); x = 1.47 * sx
    a.box(HOOD, (x, 0, 2.95), (0.92, 0.92, 2.3)).box(HOOD2, (x, 0, 1.78), (0.96, 0.96, 0.16))
    a.box(SKIN, (x, 0, 1.4), (0.8, 0.8, 0.6))
    for dx in (-0.24, 0, 0.24): a.box(SKIN2, (x + dx, -0.12, 1.0), (0.18, 0.45, 0.3))
    if holo:   # wrist computer + holo screen
        a.box(PACK, (x, 0, 2.0), (1.0, 1.0, 0.36)).box(HOLO, (x, -0.52, 2.0), (0.7, 0.03, 0.26))
        a.box(HOLO, (x + 0.515 * sx, -0.1, 2.05), (0.03, 0.6, 0.26))
    a.build()
arm('RightArm', 1, False); arm('LeftArm', -1, True)
def leg(name, sx):
    l = Obj(name); x = 0.5 * sx
    l.box(PANTS, (x, 0, 1.15), (0.98, 1.02, 1.7))
    l.box(SHOE, (x, -0.1, 0.22), (1.04, 1.3, 0.4)).box(SOLE, (x, -0.1, 0.04), (1.06, 1.32, 0.08))
    l.build()
leg('RightLeg', 1); leg('LeftLeg', -1)
# the drone (over the right shoulder, anatomical right = blender +X before mirror) - welded to UpperTorso, thrown at the player
d = Obj('Drone', bevel=0.02)
X, Y, Z = 1.75, 0.3, 5.35
d.box(DRONE, (X, Y, Z), (0.9, 0.9, 0.3)).box(LED, (X, Y - 0.36, Z), (0.2, 0.03, 0.1)).box(VISOR, (X, Y, Z - 0.13), (0.3, 0.3, 0.03))
for dx in (-0.6, 0.6):
    for dy in (-0.6, 0.6):
        d.box(DRONE2, (X + dx * 0.6, Y + dy * 0.6, Z), (0.5, 0.1, 0.1), rot=(0, 0, 45 if dx * dy > 0 else -45))
        d.box(ROTOR, (X + dx, Y + dy, Z + 0.17), (0.65, 0.08, 0.03)).box(DRONE2, (X + dx, Y + dy, Z + 0.06), (0.12, 0.12, 0.14))
d.build()
if '--export' in sys.argv: export('/home/claude/mobs12/out_models/myw_dronehacker.glb')
print(render_preview('/home/claude/mobs12/out_models/dh.png', center=(0, 0, 3.4), dist=12.5))
