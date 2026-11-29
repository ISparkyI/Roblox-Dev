import sys, math; sys.path.insert(0, '/home/claude/mobs2/build')
from lib import *
def crack(o, m, pts, y, w=0.11, axis='y'):
    for (a1, z1), (a2, z2) in zip(pts, pts[1:]):
        L = math.hypot(a2 - a1, z2 - z1) + w * 0.9
        ang = math.degrees(math.atan2(a2 - a1, z2 - z1))
        if axis == 'y': o.box(m, ((a1 + a2) / 2, y, (z1 + z2) / 2), (w, 0.03, L), rot=(0, ang, 0))
        else: o.box(m, (y, (a1 + a2) / 2, (z1 + z2) / 2), (0.03, w, L), rot=(-ang, 0, 0))
