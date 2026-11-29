# Sand Worm (World 2, Zone 13 boss, x1.5) — R15 set. The "legs" are the sand mound: they never bend (the worm slides on
# with its mound); the body (Root + Waist) and the maw (Neck) do all the moving, the feeler tentacles (arms) wave.
# Idle: slow serpentine sway, the maw opens (head back) and snaps shut, tentacles feel the air.
# Walk: the body undulates side to side and forward / back, the mound shudders. Attack: rears back, the maw SLAMS down at 0.45.
# Throw (boulder, kind "boulder"): coils back, then lunges forward spitting a sand boulder at 0.6. Spawn: bursts up out of the
# sand twisting, roars. Death: writhes, then collapses forward over the mound (legs kept upright).
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
MOUND=dict(RHip=(0,0,0),RKnee=(0,0,0),RAnkle=(0,0,0),LHip=(0,0,0),LKnee=(0,0,0),LAnkle=(0,0,0))
def BODY(r=(0,0,0),w=(0,0,0),n=(0,0,0),ra=(0,20,0),la=(0,-20,0),re=(-10,0,0),le=(-10,0,0)):
    # the mound stays put: Root rotation is cancelled on the hips
    d=dict(Root=r,Waist=w,Neck=n,RShoulder=ra,LShoulder=la,RElbow=re,LElbow=le,RWrist=(0,0,0),LWrist=(0,0,0))
    d.update(RHip=(-r[0],-r[1],-r[2]),LHip=(-r[0],-r[1],-r[2]),RKnee=(0,0,0),LKnee=(0,0,0),RAnkle=(0,0,0),LAnkle=(0,0,0))
    return d
BASE=BODY()
s1=BODY(r=(0,0,8),w=(4,8,6),n=(-4,-8,-6),ra=(-30,30,0),la=(10,-20,0)); s2=BODY(r=(0,0,-8),w=(4,-8,-6),n=(-4,8,6),ra=(10,20,0),la=(-30,-30,0))
gape=BODY(w=(-6,0,0),n=(-30,0,0),ra=(-40,40,0),la=(-40,-40,0)); snap=BODY(w=(8,0,0),n=(14,0,0))
IDLE=anim(4.0,True,[(0,BASE),(0.8,s1),(1.6,s2),(2.2,BASE),(2.6,gape),(2.85,gape),(2.95,snap),(3.2,BASE),(4.0,BASE)],root=[(0,(0,0,0)),(4.0,(0,0,0))],
          shift={'Neck':0.15,'Waist':0.08,'RShoulder':0.2,'LShoulder':0.3,'RElbow':0.25,'LElbow':0.35})
T=1.2
u1=BODY(r=(6,0,10),w=(-4,10,8),n=(4,-10,-8),ra=(-20,30,0),la=(10,-20,0)); u2=BODY(r=(-4,0,-10),w=(6,-10,-8),n=(-6,10,8),ra=(10,20,0),la=(-20,-30,0))
WALK=anim(T,True,[(0,u1),(T*0.5,u2),(T,u1)],root=[(0,(0,0,0)),(T*0.25,(0,0,0.12)),(T*0.5,(0,0,0)),(T*0.75,(0,0,0.12)),(T,(0,0,0))],shift={'Neck':0.1,'Waist':0.05})
rear=BODY(r=(-16,0,0),w=(-20,0,0),n=(-36,0,0),ra=(-60,50,0),la=(-60,-50,0))
slam=BODY(r=(24,0,0),w=(30,0,0),n=(30,0,0),ra=(-20,30,0),la=(-20,-30,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.3,rear),(0.45,slam),(0.58,slam),(0.8,BASE)],root=[(0,(0,0,0)),(0.3,(0,0.4,0)),(0.45,(0,-1.2,0)),(0.58,(0,-1.2,0)),(0.8,(0,0,0))])
coil=BODY(r=(-20,0,0),w=(-24,0,10),n=(-40,0,0),ra=(-70,40,0),la=(-70,-40,0))
spit=BODY(r=(18,0,0),w=(22,0,0),n=(-10,0,0),ra=(0,30,0),la=(0,-30,0))
THROW=anim(1.2,False,[(0,BASE),(0.45,coil),(0.55,mod(coil,Neck=(-46,0,0))),(0.6,spit),(0.85,spit),(1.2,BASE)],root=[(0,(0,0,0)),(0.6,(0,-0.6,0)),(0.85,(0,-0.6,0)),(1.2,(0,0,0))])
jolt=BODY(r=(-8,0,6),w=(-10,0,10),n=(-20,10,0))
HIT=anim(0.45,False,[(0,BASE),(0.07,jolt),(0.22,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.07,(0,0.25,0)),(0.45,(0,0,0))])
tw1=BODY(r=(0,0,30),w=(-10,0,30),n=(-30,0,20),ra=(-120,60,0),la=(-120,-60,0)); tw2=BODY(r=(0,0,-30),w=(-10,0,-30),n=(-30,0,-20),ra=(-120,60,0),la=(-120,-60,0))
roar=BODY(r=(-10,0,0),w=(-20,0,0),n=(-45,0,0),ra=(-90,70,0),la=(-90,-70,0))
SPAWN=anim(2.0,False,[(0,tw1),(0.4,tw2),(0.8,tw1),(1.1,roar),(1.4,mod(roar,Neck=(-50,0,0))),(1.6,roar),(2.0,BASE)],root=[(0,(0,0,-3.0)),(0.4,(0,0,-1.8)),(0.8,(0,0,-0.6)),(1.1,(0,0,0)),(2.0,(0,0,0))])
w1=BODY(r=(-6,0,20),w=(-10,10,24),n=(-30,0,30)); w2=BODY(r=(-6,0,-20),w=(-10,-10,-24),n=(-30,0,-30))
flop=BODY(r=(70,0,0),w=(20,0,0),n=(10,0,0),ra=(-10,40,0),la=(-10,-40,0))
DEATH=anim(2.2,False,[(0,BASE),(0.2,w1),(0.45,w2),(0.7,w1),(0.95,w2),(1.15,BASE),(1.7,flop),(1.8,mod(flop,Root=(66,0,0),RHip=(-66,0,0),LHip=(-66,0,0))),(1.92,flop),(2.2,flop)],
           root=[(0,(0,0,0)),(1.15,(0,0,0)),(1.7,(0,0,0)),(2.2,(0,0,0))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
