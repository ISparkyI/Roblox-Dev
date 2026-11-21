# Zone 18 props: giant clam, treasure chest, sunken ship. python3 props.py <clam|chest|ship> [--export]
import sys, math
sys.path.insert(0,'/home/claude/mobs2/build')
from lib import *
import lib
from mathutils import Matrix, Vector
WHICH=[a for a in sys.argv[1:] if not a.startswith('-')][0]
reset()
def boxm(o,m,M,s):
    mi=o._mi(m); res=bmesh.ops.create_cube(o.bm,size=1.0)
    for v in res['verts']: v.co=M@Vector((v.co.x*s[0],v.co.y*s[1],v.co.z*s[2]))
    for f in {f for v in res['verts'] for f in v.link_faces}: f.material_index=mi
def T(x,y,z): return Matrix.Translation((x,y,z))
def RX(a): return Matrix.Rotation(math.radians(a),4,'X')
def RY(a): return Matrix.Rotation(math.radians(a),4,'Y')
def RZ(a): return Matrix.Rotation(math.radians(a),4,'Z')
def cylm(o,m,M,r,h,seg=12):
    mi=o._mi(m); res=bmesh.ops.create_cone(o.bm,cap_ends=True,segments=seg,radius1=r,radius2=r,depth=h)
    for v in res['verts']: v.co=M@v.co
    for f in {f for v in res['verts'] for f in v.link_faces}: f.material_index=mi
INFO={}
def MM(n,h,e=0.0):
    INFO[n]=(h.upper(),e>0); return mat(n,'#'+h,e)
ROWS=[]
_b=lib.Obj.build
def build(self,coll=None):
    for m in self.mats: ROWS.append((self.name,m.name.replace('MYW_','')))
    return _b(self,coll)
lib.Obj.build=build
if WHICH=='clam':
    S1,S2,S3,FL=MM('ClamShell','c9a4d8'),MM('ClamShell2','e8c6f2'),MM('ClamRim','9a72b8'),MM('ClamFlesh','ff9cc8')
    H=Vector((0,2.6,0.4))
    for half,(name,lift) in enumerate((('ShellBottom',0),('ShellTop',-58))):
        o=Obj(name,bevel=0.06)
        for i in range(11):
            a=-70+14*i; L=4.3+(0.35 if i%2 else 0)+(0.2 if i==5 else 0)
            h=0.55+0.02*i+0.3*half
            Mrib=T(*H)@RX(lift)@RZ(a)@T(0,-L/2,0.0 if half==0 else 0.25)
            boxm(o,S1 if i%2==0 else S2,Mrib,(1.05+0.01*i,L,h))
            boxm(o,S3,T(*H)@RX(lift)@RZ(a)@T(0,-L+0.12,0.0 if half==0 else 0.25),(1.12+0.01*i,0.3,h+0.08))   # dark scalloped rim
        boxm(o,S3,T(*H)@RX(lift)@T(0,0,0.1+0.25*half),(2.2,1.0,0.9+0.1*half))     # hinge knuckle
        o.build()
    o=Obj('Flesh',bevel=0.0)
    cylm(o,FL,T(0,-0.6,0.62)@Matrix.Diagonal((1.0,0.8,0.28,1)),2.3,1.0,seg=20)
    o.build()
    if '--export' in sys.argv: export('/home/claude/z18/myw_clam.glb')
    print(render_preview('/home/claude/z18/clam.png',center=(0,0,1.2),dist=13))
elif WHICH=='chest':
    WD,WD2,IR,GD,GD2,RB,SP,EM=MM('ChestWood','7a5232'),MM('ChestWood2','5a3a22'),MM('ChestIron','3a3a46'),MM('ChestGold','ffcc4d'),MM('ChestGold2','e8a82a'),MM('ChestRuby','ff3a4a',1.5),MM('ChestSapphire','3a9aff',1.5),MM('ChestEmerald','3ae87a',1.5)
    W,D,Hh=3.8,2.4,2.0
    b=Obj('Body',bevel=0.04)
    boxm(b,WD,T(0,0,Hh/2),(W,D,Hh))
    for z in (0.62,1.32):
        for s in (-1,1): boxm(b,WD2,T(0,s*(D/2+0.02),z),(W-0.5,0.04,0.07))
    for x in (-1.25,1.25): boxm(b,IR,T(x,0,Hh/2),(0.26,D+0.1,Hh+0.06))
    boxm(b,IR,T(0,0,0.1),(W+0.08,D+0.08,0.2))
    boxm(b,GD,T(0,-D/2-0.07,Hh-0.3),(0.5,0.12,0.6)); boxm(b,IR,T(0,-D/2-0.14,Hh-0.36),(0.16,0.04,0.2))
    b.build()
    # treasure piled above the rim
    g=Obj('Treasure',bevel=0.03)
    boxm(g,GD2,T(0,0,Hh-0.05),(W-0.3,D-0.3,0.4))
    for (x,y,s,h) in ((-0.9,0.1,1.3,0.55),(0.6,-0.2,1.5,0.7),(0.1,0.4,1.1,0.85),(1.2,0.3,0.9,0.5),(-0.3,-0.4,1.0,0.6)):
        boxm(g,GD,T(x,y,Hh+h/2-0.1)@RZ(x*30),(s,s*0.8,h))
    import random; random.seed(4)
    for i in range(14):
        x=random.uniform(-1.6,1.6); y=random.uniform(-0.9,0.9)
        cylm(g,GD if i%3 else GD2,T(x,y,Hh+0.62+random.uniform(-0.1,0.25))@RX(random.uniform(-25,25))@RY(random.uniform(-25,25)),0.24,0.06,seg=10)
    for (x,y,z,m) in ((-1.1,-0.5,Hh+0.55,RB),(0.9,-0.6,Hh+0.75,SP),(0.2,0.1,Hh+0.95,EM),(1.5,0.5,Hh+0.5,RB)):
        boxm(g,m,T(x,y,z)@RX(35)@RY(45),(0.32,0.32,0.32))
    g.build()
    # curved lid (half cylinder of 6 planks) opened ~105 deg around the back hinge
    l=Obj('Lid',bevel=0.03)
    hinge=Vector((0,D/2,Hh))
    def lidM(M): return T(*hinge)@RX(-105)@T(*(-hinge))@M
    for k in range(6):
        a=math.radians(15+k*30); y=-math.cos(a)*D/2; z=Hh+math.sin(a)*D/2
        boxm(l,WD if k%2==0 else WD2,lidM(T(0,y,z)@RX(math.degrees(a)-90)),(W,0.66,0.2))
    for x in (-1.25,1.25):
        for k in range(6):
            a=math.radians(15+k*30); y=-math.cos(a)*(D/2+0.07); z=Hh+math.sin(a)*(D/2+0.07)
            boxm(l,IR,lidM(T(x,y,z)@RX(math.degrees(a)-90)),(0.28,0.68,0.1))
    for s in (-1,1): boxm(l,WD2,lidM(T(s*(W/2-0.05),0,Hh+0.5)),(0.12,D-0.1,1.0))
    l.build()
    if '--export' in sys.argv: export('/home/claude/z18/myw_chest.glb')
    print(render_preview('/home/claude/z18/chest.png',center=(0,0,1.6),dist=10))
else:
    HL,HL2,DK,DECK,MS,SL,BR,HO,MOSS,C1,C2=MM('ShipHull','6a4a32'),MM('ShipHull2','4e3424'),MM('ShipKeel','3a281c'),MM('ShipDeck','8a6a4c'),MM('ShipMast','5a4030'),MM('ShipSail','d8cfb4'),MM('ShipBrass','c89a3a'),MM('ShipHole','15161c'),MM('ShipMoss','4a8a5a'),MM('ShipCoral','ff7a8a'),MM('ShipCoral2','ffb86b')
    h=Obj('Hull',bevel=0.06)
    boxm(h,HL,T(0,2,2.5),(8,22,5))
    boxm(h,HL,T(0,-9,2.5)@RZ(45),(5.6,5.6,5.0))                      # pointed bow
    boxm(h,HL2,T(0,-12.1,3.6)@RX(-20),(0.6,4.5,0.6))                 # bowsprit
    boxm(h,HL,T(0,13.5,3.3),(8.4,3,6.6))                              # stern castle
    boxm(h,DK,T(0,1.5,0.35),(5,26,0.7)); boxm(h,DK,T(0,-9,0.35)@RZ(45),(3.4,3.4,0.7))
    for z in (1.3,2.5,3.7):
        for s in (-1,1): boxm(h,HL2,T(s*4.03,2,z),(0.08,21.6,0.16))
    h.build()
    d=Obj('Deck',bevel=0.03)
    boxm(d,DECK,T(0,1.5,5.1),(7.6,21.4,0.3))
    for k in range(9): boxm(d,HL2,T(0,-8+k*2.45,5.27),(7.4,0.06,0.06))
    for s in (-1,1):
        for (y0,y1) in ((-8,-2),(1,6),(8,12)): boxm(d,HL2,T(s*3.75,(y0+y1)/2,5.6),(0.25,y1-y0,0.6))
    boxm(d,HL2,T(0,13.2,7.1),(6.2,3.2,1.2))                          # cabin on the castle
    for x in (-1.6,1.6): boxm(d,HO,T(x,11.57,7.1),(0.7,0.06,0.6))
    d.build()
    p=Obj('Ports',bevel=0.0)
    for y in (-4,1,6,10):
        for s in (-1,1):
            cylm(p,BR,T(s*4.04,y,3.1)@RY(90),0.48,0.1,seg=12); cylm(p,HO,T(s*4.1,y,3.1)@RY(90),0.33,0.06,seg=12)
    for (y,z,w,hh) in ((-1.5,1.6,2.6,1.6),(4.5,1.2,1.8,1.3)): boxm(p,HO,T(4.06,y,z)@RX(12),(0.08,w,hh))   # torn holes on one side
    p.build()
    m=Obj('Mast',bevel=0.04)
    mastM=T(0,-0.5,5.2)@RY(-24)@RX(6)
    boxm(m,MS,mastM@T(0,0,4.6),(0.9,0.9,9.2))
    boxm(m,MS,mastM@T(0,0,7.0),(6.4,0.5,0.5))                       # yard
    boxm(m,MS,T(2.2,4.0,5.6)@RZ(30)@RY(84),(0.7,0.7,5.0))            # broken top lying on the deck
    m.build()
    s=Obj('Sail',bevel=0.0)
    for (x,l) in ((-2.4,3.6),(-1.0,4.6),(0.5,4.0),(1.9,2.8)):
        boxm(s,SL,mastM@T(x,0.35,7.0-l/2-0.2)@RY(4*x),(1.35,0.12,l))
    s.build()
    g=Obj('Growth',bevel=0.02)
    import random; random.seed(7)
    for i in range(10):
        y=random.uniform(-7,11); x=random.uniform(-3,3)
        boxm(g,C1 if i%2 else C2,T(x,y,5.25+0.6)@RZ(i*37),(0.45,0.45,1.2+random.random()))
    for i in range(14):
        y=random.uniform(-9,13); z=random.uniform(0.5,4.4); sd=random.choice((-1,1))
        boxm(g,MOSS,T(sd*4.06,y,z),(0.09,random.uniform(0.6,1.4),random.uniform(0.3,0.7)))
    g.build()
    # sunk: rolled onto one side, nose a bit down, buried in the sand
    R=T(0,0,-1.2)@RY(14)@RX(-4)
    for ob in bpy.data.objects:
        if ob.type=='MESH': ob.data.transform(R)
    if '--export' in sys.argv: export('/home/claude/z18/myw_ship.glb')
    print(render_preview('/home/claude/z18/ship.png',center=(0,1,3),dist=40))
import json
json.dump([[o,n,INFO[n][0],INFO[n][1]] for o,n in ROWS],open(f'/home/claude/z18/{WHICH}.json','w'))
