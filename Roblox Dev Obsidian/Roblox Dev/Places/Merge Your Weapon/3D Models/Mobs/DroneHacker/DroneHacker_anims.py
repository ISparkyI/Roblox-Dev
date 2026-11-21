# Drone Hacker (World 2, Zone 12) — R15 set. Skinny hacker, eyes on the wrist screen; his DRONE (on the right shoulder)
# is the ranged attack (MobClient throwDynamite kind "drone": the drone flies to me, beeps, explodes).
# Idle: types on the wrist holo-screen, swipes, glances up, cracks the knuckles. Walk: hunched quick steps, left wrist up
# reading the screen. Throw (1.0): types fast, then POINTS at me at 0.55 = the drone launches. Attack: backhand swipe.
# Spawn: hacks his way up - rises with the arm up, screen lights, looks around. Death: screen sparks, drops to the knees, face down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
READ=dict(LShoulder=(-50,-6,-34),LElbow=(-80,0,0),LWrist=(0,0,30))
BASE=P(Root=(8,0,0),Waist=(10,0,0),Neck=(4,0,10),**READ,RShoulder=(-10,8,0),RElbow=(-24,0,0),RWrist=(0,0,0),
       RHip=(-4,4,0),RKnee=(10,0,0),RAnkle=(-6,-4,0),LHip=(2,-6,0),LKnee=(8,0,0),LAnkle=(-10,6,0))
# ---------------- IDLE 3.4 s ----------------
type1=mod(BASE,RShoulder=(-50,10,40),RElbow=(-90,0,0),RWrist=(10,0,0))
type2=mod(type1,RElbow=(-84,0,0),RWrist=(20,0,0))
swipe=mod(type1,RShoulder=(-46,24,20),RWrist=(0,0,-30))
up=mod(BASE,Neck=(-16,0,-20),Waist=(4,0,-6))
knuck=mod(BASE,RShoulder=(-50,0,40),RElbow=(-90,0,0),LShoulder=(-50,0,-40),LElbow=(-90,0,0),LWrist=(0,0,0),Neck=(-4,0,0))
IDLE=anim(3.4,True,[(0,BASE),(0.25,type1),(0.35,type2),(0.45,type1),(0.55,type2),(0.65,type1),(0.75,type2),(0.95,swipe),(1.15,type1),(1.35,BASE),
                    (1.6,up),(1.9,up),(2.15,BASE),(2.45,knuck),(2.55,mod(knuck,RShoulder=(-54,0,46))),(2.65,knuck),(2.95,BASE),(3.4,BASE)],
          root=[(0,(0,0,-0.04)),(3.4,(0,0,-0.04))],shift={'Neck':0.05,'RWrist':0.03})
# ---------------- WALK 0.8 s ----------------
T=0.8
L,root=legs(T,hipA=26,hipB=22,kneeLift=60,spread=4,bob=0.16,z0=-0.05)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(14,0,4)),(T*0.5,(14,0,-4)),(T,(14,0,4))],Waist=[(0,(10,0,-4)),(T*0.5,(10,0,4)),(T,(10,0,-4))],
      Neck=[(0,(6,0,8)),(T*0.25,(10,0,8)),(T*0.5,(6,0,8)),(T*0.75,(10,0,8)),(T,(6,0,8))],
      LShoulder=[(0,(-50,-6,-34)),(T*0.5,(-46,-6,-34)),(T,(-50,-6,-34))],LElbow=const((-80,0,0),T),LWrist=const((0,0,30),T),
      RShoulder=[(0,(20,8,0)),(T*0.5,(-26,8,0)),(T,(20,8,0))],RElbow=[(0,(-16,0,0)),(T*0.5,(-40,0,0)),(T,(-16,0,0))],RWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2,'RShoulder':0.04}}
# ---------------- THROW 1.0 s: types fast, POINTS at 0.55 (drone launches) ----------------
point=P(Root=(4,0,0),Waist=(0,0,0),Neck=(-14,0,0),RShoulder=(-90,10,0),RElbow=(-6,0,0),RWrist=(0,0,0),**READ,
        RHip=(-24,4,0),RKnee=(20,0,0),RAnkle=(4,-4,0),LHip=(10,-6,0),LKnee=(10,0,0),LAnkle=(-16,6,0))
THROW=anim(1.0,False,[(0,BASE),(0.12,type1),(0.18,type2),(0.24,type1),(0.3,type2),(0.36,type1),(0.42,type2),(0.55,point),(0.75,point),(1.0,BASE)],
           root=[(0,(0,0,-0.04)),(0.55,(0,-0.2,-0.08)),(0.75,(0,-0.2,-0.08)),(1.0,(0,0,-0.04))])
# ---------------- ATTACK 0.5 s: backhand swipe with the wrist computer at 0.34 ----------------
cock=mod(BASE,Root=(4,0,-24),Waist=(4,0,-20),LShoulder=(-60,-60,40),LElbow=(-90,0,0),Neck=(0,0,20))
slap=mod(BASE,Root=(12,0,30),Waist=(10,0,26),LShoulder=(-80,-30,-60),LElbow=(-20,0,0),Neck=(-10,0,-20),RHip=(-24,4,0),RKnee=(26,0,0))
ATTACK=anim(0.5,False,[(0,BASE),(0.2,cock),(0.34,slap),(0.4,slap),(0.5,BASE)],root=[(0,(0,0,-0.04)),(0.34,(0,-0.4,-0.1)),(0.5,(0,0,-0.04))])
# ---------------- HIT 0.4 s ----------------
jolt=mod(BASE,Root=(-10,0,-8),Waist=(-12,0,0),Neck=(-30,0,10),RShoulder=(-40,40,0))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,mod(BASE,Root=(14,0,0))),(0.4,BASE)],root=[(0,(0,0,-0.04)),(0.06,(0,0.3,-0.04)),(0.4,(0,0,-0.04))])
# ---------------- SPAWN 1.7 s ----------------
low=P(Root=(50,0,0),Waist=(20,0,0),Neck=(-30,0,0),RShoulder=(-150,10,0),RElbow=(-10,0,0),LShoulder=(-40,-10,0),LElbow=(-60,0,0),
      RHip=(-100,4,0),RKnee=(120,0,0),RAnkle=(-20,-4,0),LHip=(-90,-4,0),LKnee=(124,0,0),LAnkle=(-34,4,0))
look1=mod(BASE,Neck=(-10,0,40)); look2=mod(BASE,Neck=(-10,0,-40))
SPAWN=anim(1.7,False,[(0,low),(0.5,mod(low,Root=(30,0,0))),(0.85,mod(BASE,RShoulder=(-140,10,0))),(1.05,BASE),(1.2,look1),(1.4,look2),(1.7,BASE)],
           root=[(0,(0,0,-1.3)),(0.5,(0,0,-0.9)),(0.85,(0,0,-0.04)),(1.7,(0,0,-0.04))])
# ---------------- DEATH 1.6 s: screen sparks, knees, face down ----------------
spark1=mod(BASE,LShoulder=(-70,-40,-20),LElbow=(-40,0,0),Neck=(-20,0,30),Waist=(-6,0,0))
spark2=mod(spark1,LShoulder=(-60,-60,-10),Neck=(-10,0,-20))
knees=P(Root=(10,0,0),Waist=(24,0,0),Neck=(10,0,0),RShoulder=(-10,10,0),RElbow=(-30,0,0),LShoulder=(-10,-10,0),LElbow=(-30,0,0),
        RHip=(-90,4,0),RKnee=(90,0,0),RAnkle=(0,-4,0),LHip=(-90,-4,0),LKnee=(90,0,0),LAnkle=(0,4,0))
face=P(Root=(86,0,0),Waist=(4,0,0),Neck=(-40,0,20),RShoulder=(-20,10,0),RElbow=(-10,0,0),LShoulder=(-170,-20,0),LElbow=(-10,0,0),
       RHip=(4,6,0),RKnee=(10,0,0),RAnkle=(30,-6,0),LHip=(4,-6,0),LKnee=(10,0,0),LAnkle=(30,6,0))
DEATH=anim(1.6,False,[(0,BASE),(0.1,spark1),(0.2,spark2),(0.3,spark1),(0.4,spark2),(0.75,knees),(1.2,face),(1.3,mod(face,Root=(82,0,0))),(1.42,face),(1.6,face)],
           root=[(0,(0,0,-0.04)),(0.4,(0,0,-0.04)),(0.75,(0,0,-1.25)),(1.2,(0,-1.3,-1.78)),(1.3,(0,-1.3,-1.66)),(1.42,(0,-1.3,-1.78)),(1.6,(0,-1.3,-1.78))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
