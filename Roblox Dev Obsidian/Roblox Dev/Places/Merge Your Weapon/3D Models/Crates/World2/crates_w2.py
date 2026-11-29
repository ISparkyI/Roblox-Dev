# World 2 crates (zones 11-20). Same footprint as the World 1 crates (W 2.0, D 1.5, body H 1.12, lid on top, front = -Y),
# so CratePopController / the Hinge attribute work the same. Usage: python3 crates.py <zone> [--export]
import sys, math, json
sys.path.insert(0, '/home/claude/mobs2/build')
from lib import *
import lib
Z = int([a for a in sys.argv[1:] if a.isdigit()][0])
reset()
INFO = {}
def M(name, hx, emit=0.0):
    INFO[name] = (hx.lstrip('#').upper(), emit > 0)
    return mat(name, hx, emit)
ROWS = []
_build = lib.Obj.build
def build(self, coll=None):
    for m in self.mats: ROWS.append((self.name, m.name.replace('MYW_', '')))
    return _build(self, coll)
lib.Obj.build = build
W, D, H = 2.0, 1.5, 1.12
F = -D / 2          # front face y
def frame(b, body, edge, band=None):
    b.box(body, (0, 0, H / 2), (W, D, H))
    for sx in (-1, 1):
        for sy in (-1, 1): b.box(edge, (sx * (W / 2 - 0.02), sy * (D / 2 - 0.02), H / 2), (0.18, 0.18, H + 0.06))
    b.box(edge, (0, 0, 0.1), (W + 0.04, D + 0.04, 0.16))
    if band:
        b.box(band, (0, F - 0.015, 0.3), (W - 0.3, 0.03, 0.06)).box(band, (0, -F + 0.015, 0.3), (W - 0.3, 0.03, 0.06))
        for sx in (-1, 1): b.box(band, (sx * (W / 2 + 0.015), 0, 0.3), (0.03, D - 0.3, 0.06))
def lidbase(L, top, edge, h=0.26):
    L.box(top, (0, 0, H + h / 2), (W + 0.06, D + 0.06, h)).box(edge, (0, 0, H + 0.03), (W + 0.1, D + 0.1, 0.08))
    L.box(edge, (0, F - 0.05, H + 0.08), (0.34, 0.06, 0.2))
def inner(b, m): b.box(m, (0, 0, H - 0.01), (W - 0.24, D - 0.24, 0.04))

b = Obj('Body'); L = Obj('Lid')
if Z == 11:   # RIFT: dark rune stone with purple rift cracks, a floating rift shard on the lid
    BODY, EDGE, GLOW, GLOW2, IN = M('C11Stone', '#2E2A44'), M('C11Iron', '#4A4266'), M('C11Rift', '#B45AFF', 2.4), M('C11Core', '#F0D8FF', 2.6), M('C11Dark', '#16141E')
    frame(b, BODY, EDGE, GLOW)
    for pts in ([(-0.7, 0.95), (-0.45, 0.7), (-0.55, 0.45), (-0.3, 0.25)], [(0.2, 0.9), (0.45, 0.65), (0.35, 0.4), (0.6, 0.2)]):
        for (x1, z1), (x2, z2) in zip(pts, pts[1:]):
            Lg = math.hypot(x2 - x1, z2 - z1) + 0.05; a = math.degrees(math.atan2(-(z2 - z1), x2 - x1))
            b.box(GLOW, ((x1 + x2) / 2, F - 0.02, (z1 + z2) / 2), (Lg, 0.03, 0.06), rot=(0, a, 0))
    b.box(EDGE, (0, F - 0.035, 0.62), (0.44, 0.05, 0.44), rot=(0, 45, 0)).box(GLOW2, (0, F - 0.07, 0.62), (0.16, 0.03, 0.16), rot=(0, 45, 0))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(GLOW, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.33), (0.6, 0.6, 0.14))
    L.box(GLOW, (0, 0, H + 0.62), (0.26, 0.26, 0.5), rot=(0, 0, 45), taper=(0.2, 0.2)).box(GLOW2, (0, 0, H + 0.42), (0.14, 0.14, 0.08), rot=(0, 0, 45))
elif Z == 12:  # NEON: black hard case with magenta + cyan neon strips and a hologram screen
    BODY, EDGE, PINK, CYAN, SCR, IN = M('C12Case', '#1C1C28'), M('C12Trim', '#3A3A50'), M('C12Pink', '#FF3AD8', 2.4), M('C12Cyan', '#3AF0FF', 2.2), M('C12Screen', '#14304A'), M('C12Dark', '#0E0E16')
    frame(b, BODY, EDGE, PINK)
    b.box(EDGE, (-0.3, F - 0.03, 0.66), (0.8, 0.06, 0.48)).box(SCR, (-0.3, F - 0.065, 0.66), (0.66, 0.03, 0.36))
    for i, w in enumerate((0.5, 0.36, 0.44)): b.box(CYAN, (-0.3 - (0.5 - w) / 2, F - 0.085, 0.76 - i * 0.1), (w, 0.02, 0.04))
    b.box(CYAN, (0.6, F - 0.03, 0.66), (0.08, 0.06, 0.5)).box(PINK, (0.75, F - 0.03, 0.66), (0.08, 0.06, 0.5))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(CYAN, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.36), (0.9, 0.16, 0.2)).box(EDGE, (-0.4, 0, H + 0.3), (0.12, 0.16, 0.1)).box(EDGE, (0.4, 0, H + 0.3), (0.12, 0.16, 0.1))
    L.box(CYAN, (0, 0.45, H + 0.275), (1.4, 0.1, 0.03)).box(PINK, (0, -0.45, H + 0.275), (1.4, 0.1, 0.03))
elif Z == 13:  # DUNE: alien sandstone chest with teal glyphs, a glowing orb in a claw on the lid
    BODY, EDGE, GLY, ORB, IN = M('C13Sand', '#E8B890'), M('C13Rock', '#B07A5A'), M('C13Glyph', '#3AE8C8', 2.0), M('C13Orb', '#9AFFE8', 2.6), M('C13Dark', '#5A3A2A')
    frame(b, BODY, EDGE, None)
    b.box(EDGE, (0, 0, H - 0.08), (W + 0.04, D + 0.04, 0.12))
    for x in (-0.6, -0.2, 0.2, 0.6):
        b.box(GLY, (x, F - 0.015, 0.7), (0.06, 0.03, 0.34)).box(GLY, (x + 0.07, F - 0.015, 0.82), (0.14, 0.03, 0.06))
    b.box(GLY, (0, F - 0.015, 0.35), (1.4, 0.03, 0.05))
    inner(b, IN)
    lidbase(L, BODY, EDGE, 0.24); L.box(GLY, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.31), (0.5, 0.5, 0.12))
    for a in (0, 120, 240):
        r = math.radians(a); L.box(EDGE, (0.2 * math.cos(r), 0.2 * math.sin(r), H + 0.5), (0.08, 0.08, 0.34), rot=(0, 0, a))
    L.box(ORB, (0, 0, H + 0.53), (0.26, 0.26, 0.26))
elif Z == 14:  # CRYSTAL: dark iron-bound rock box, purple crystals bursting out of the lid
    BODY, EDGE, CRY, CRY2, IN = M('C14Rock', '#3E3A4E'), M('C14Iron', '#5C5870'), M('C14Crystal', '#A85CFF', 2.0), M('C14Shine', '#E0B8FF', 2.4), M('C14Dark', '#1E1A26')
    frame(b, BODY, EDGE, None)
    for z in (0.35, 0.85): b.box(EDGE, (0, 0, z), (W + 0.05, D + 0.05, 0.1))
    b.box(CRY, (-0.55, F - 0.06, 0.6), (0.2, 0.12, 0.34), rot=(0, 20, 0), taper=(0.3, 0.5)).box(CRY2, (0.5, F - 0.06, 0.6), (0.16, 0.12, 0.28), rot=(0, -15, 0), taper=(0.3, 0.5))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(CRY2, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    for (x, y, h, ry, rx, m) in ((0, 0, 0.62, 0, 0, CRY), (-0.35, 0.15, 0.42, -25, 10, CRY), (0.32, -0.1, 0.46, 22, -8, CRY2), (0.1, 0.35, 0.34, 10, 20, CRY2), (-0.15, -0.3, 0.3, -12, -22, CRY)):
        L.box(m, (x, y, H + 0.26 + h / 2), (0.2, 0.2, h), rot=(rx, ry, 45), taper=(0.25, 0.25))
elif Z == 15:  # MOON: white space cargo container, orange stripes, blue status light, vent grille
    BODY, EDGE, ORG, BLUE, VENT, IN = M('C15Hull', '#DCE0E6'), M('C15Frame', '#8A9098'), M('C15Orange', '#FF8A2A'), M('C15Light', '#5AB8FF', 2.4), M('C15Vent', '#2A2E36'), M('C15Dark', '#3A3E46')
    frame(b, BODY, EDGE, None)
    for x in (-0.55, 0.55): b.box(ORG, (x, F - 0.015, 0.6), (0.3, 0.03, H - 0.3))
    b.box(VENT, (0, F - 0.02, 0.62), (0.5, 0.04, 0.4))
    for z in (0.5, 0.58, 0.66, 0.74): b.box(EDGE, (0, F - 0.045, z), (0.44, 0.02, 0.03))
    b.box(BLUE, (0, F - 0.035, 0.95), (0.18, 0.05, 0.06))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(BLUE, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.32), (1.2, 0.8, 0.12)).box(ORG, (0, 0, H + 0.39), (0.4, 0.4, 0.04)).cyl(BLUE, (0.45, 0.25, H + 0.42), 0.07, 0.14)
elif Z == 16:  # SWAMP: rotten mossy plank chest, dripping toxic slime, red mushrooms
    BODY, EDGE, MOSS, SLIME, CAP, IN = M('C16Wood', '#5A4630'), M('C16Band', '#3A3020'), M('C16Moss', '#4A7A2A'), M('C16Slime', '#9AFF3A', 2.0), M('C16Shroom', '#D84A3A'), M('C16Dark', '#241C12')
    frame(b, BODY, EDGE, None)
    for z in (0.32, 0.62, 0.92): b.box(EDGE, (0, F - 0.012, z), (W - 0.2, 0.025, 0.04))
    b.box(MOSS, (-0.5, F - 0.03, 0.18), (0.6, 0.06, 0.22)).box(MOSS, (0.7, F - 0.03, 0.95), (0.4, 0.06, 0.18))
    for x, l in ((-0.2, 0.42), (0.25, 0.28), (0.55, 0.5)): b.box(SLIME, (x, F - 0.04, H - 0.06 - l / 2), (0.1, 0.05, l))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(SLIME, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(MOSS, (-0.3, 0.1, H + 0.29), (0.9, 0.7, 0.06))
    for x, y, r in ((0.55, 0.2, 0.16), (0.7, -0.15, 0.11), (-0.55, -0.3, 0.13)):
        L.cyl(EDGE, (x, y, H + 0.34), r * 0.35, 0.18).cyl(CAP, (x, y, H + 0.46), r, 0.09)
    L.box(SLIME, (0, F - 0.06, H + 0.2), (1.0, 0.04, 0.05))
elif Z == 17:  # STORM: white marble chest with gold trim and a glowing lightning-bolt emblem
    BODY, EDGE, GOLD, BOLT, IN = M('C17Marble', '#ECEEF4'), M('C17Stone', '#B8BCC8'), M('C17Gold', '#E8C04A'), M('C17Bolt', '#7AD8FF', 2.6), M('C17Blue', '#2A3A6A')
    frame(b, BODY, GOLD, None)
    b.box(GOLD, (0, 0, H - 0.07), (W + 0.04, D + 0.04, 0.08))
    b.box(IN, (0, F - 0.025, 0.62), (0.6, 0.05, 0.6), rot=(0, 45, 0))
    for (x1, z1), (x2, z2) in zip([(0.1, 0.9), (-0.1, 0.62), (0.1, 0.62), (-0.1, 0.34)], [(-0.1, 0.62), (0.1, 0.62), (-0.1, 0.34), (-0.1, 0.34)]):
        if (x1, z1) == (x2, z2): continue
        Lg = math.hypot(x2 - x1, z2 - z1) + 0.07; a = math.degrees(math.atan2(-(z2 - z1), x2 - x1))
        b.box(BOLT, ((x1 + x2) / 2, F - 0.06, (z1 + z2) / 2), (Lg, 0.03, 0.08), rot=(0, a, 0))
    inner(b, EDGE)
    lidbase(L, BODY, GOLD); L.box(BOLT, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.33), (1.4, 0.9, 0.14), taper=(0.8, 0.7)).box(GOLD, (0, 0, H + 0.42), (0.5, 0.5, 0.06)).box(BOLT, (0, 0, H + 0.47), (0.2, 0.2, 0.04), rot=(0, 0, 45))
elif Z == 18:  # ABYSS: copper diving chest with green patina, portholes, glowing deep-sea light
    BODY, EDGE, PAT, GLASS, GLOW, IN = M('C18Copper', '#B87333'), M('C18Brass', '#8A5A2A'), M('C18Patina', '#4A8A7A'), M('C18Porthole', '#1A3A4A'), M('C18Glow', '#3AD8FF', 2.4), M('C18Dark', '#2A1A10')
    frame(b, BODY, EDGE, GLOW)
    for x in (-0.5, 0.5):
        b.cyl(EDGE, (x, F - 0.025, 0.66), 0.24, 0.05, axis='Y', seg=12).cyl(GLASS, (x, F - 0.06, 0.66), 0.17, 0.03, axis='Y', seg=12)
        b.cyl(GLOW, (x - 0.04, F - 0.08, 0.7), 0.05, 0.02, axis='Y', seg=8)
    b.box(PAT, (0, F - 0.02, 0.2), (0.8, 0.04, 0.12)).box(PAT, (0.85, F - 0.02, 0.95), (0.2, 0.04, 0.14))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(GLOW, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.cyl(EDGE, (0, 0, H + 0.34), 0.34, 0.14, seg=12).cyl(GLOW, (0, 0, H + 0.45), 0.2, 0.08, seg=12)
    L.box(PAT, (-0.7, 0.4, H + 0.275), (0.3, 0.3, 0.03))
elif Z == 19:  # HIVE: organic chitin pod-box, hex cells, glowing pink + lime cells, egg on the lid
    BODY, EDGE, PINK, LIME, EGG, IN = M('C19Chitin', '#2E2236'), M('C19Plate', '#5A2A7A'), M('C19Pink', '#FF5AD8', 2.2), M('C19Lime', '#B8FF3A', 2.2), M('C19Egg', '#E8FF9A', 1.4), M('C19Dark', '#160E1A')
    frame(b, BODY, EDGE, PINK)
    for i, (x, z) in enumerate(((-0.55, 0.55), (-0.25, 0.72), (-0.25, 0.38), (0.05, 0.55), (0.35, 0.72), (0.35, 0.38), (0.65, 0.55))):
        b.cyl(EDGE, (x, F - 0.02, z), 0.15, 0.04, axis='Y', seg=6).cyl(LIME if i % 3 == 0 else PINK, (x, F - 0.05, z), 0.1, 0.03, axis='Y', seg=6)
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(LIME, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.31), (1.1, 0.8, 0.1), taper=(0.7, 0.7))
    L.box(EGG, (0, 0, H + 0.52), (0.36, 0.3, 0.34), taper=(0.6, 0.6)).box(LIME, (0, 0, H + 0.38), (0.4, 0.34, 0.06))
else:          # 20 CORE: black reactor case, steel frame, red glowing core window, hazard stripes
    BODY, EDGE, RED, HAZ, DARK, IN = M('C20Case', '#26262E'), M('C20Steel', '#8A9098'), M('C20Core', '#FF3A2A', 2.6), M('C20Hazard', '#F2C82A'), M('C20Black', '#141418'), M('C20Inner', '#3A3A44')
    frame(b, BODY, EDGE, RED)
    b.box(EDGE, (0, F - 0.03, 0.66), (0.62, 0.06, 0.62)).box(DARK, (0, F - 0.065, 0.66), (0.5, 0.03, 0.5)).cyl(RED, (0, F - 0.085, 0.66), 0.17, 0.03, axis='Y', seg=12)
    for sx in (-1, 1):
        for i in range(3): b.box(HAZ if i % 2 == 0 else DARK, (sx * 0.72, F - 0.015, 0.45 + i * 0.2), (0.3, 0.03, 0.12), rot=(0, 30 * sx, 0))
    inner(b, IN)
    lidbase(L, BODY, EDGE); L.box(RED, (0, F - 0.09, H + 0.08), (0.12, 0.04, 0.1))
    L.box(EDGE, (0, 0, H + 0.36), (0.9, 0.16, 0.2)).box(EDGE, (-0.4, 0, H + 0.3), (0.12, 0.16, 0.1)).box(EDGE, (0.4, 0, H + 0.3), (0.12, 0.16, 0.1))
    L.cyl(DARK, (0.55, 0.3, H + 0.31), 0.16, 0.1, seg=12).cyl(RED, (0.55, 0.3, H + 0.37), 0.1, 0.04, seg=12)
b.build(); L.build()
json.dump([[o, mn, INFO[mn][0], INFO[mn][1]] for o, mn in ROWS], open(f'/home/claude/crates2/out/crate{Z}.json', 'w'))
if '--export' in sys.argv: export(f'/home/claude/crates2/out/myw_crate_zone{Z}.glb')
print(render_preview(f'/home/claude/crates2/out/c{Z}.png', center=(0, 0, 0.9), dist=5.5))
