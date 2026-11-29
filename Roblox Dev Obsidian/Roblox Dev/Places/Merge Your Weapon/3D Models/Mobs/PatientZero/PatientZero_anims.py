# Patient Zero (World 2, Zone 20 FINAL boss) — R15 set. Hospital gown, cables in the spine, cracks that glow from phase 2.
# Idle: unnaturally still, then the head twitches and the neck cracks; slow heavy breaths. Walk: dragging stalker gait,
# head low, arms limp. Attack: PUNCH COMBO - right hook (0.25), left uppercut (0.45). Throw (slam / dash / wave): both fists
# raised overhead (0-0.5), SLAMS the ground at ~0.6 (also used as the dash wind-up and the shockwave). Roar: phase change -
# arches back, arms wide, screams to the sky. Float: phase 3 levitation idle - legs hanging, arms spread, head back, drifting.
# Spawn: wakes on the table - rises from lying flat. Death: overloads - convulses, kneels, falls forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw','Roar'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-4,0,0),RShoulder=(-14,12,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-14,-12,0),LElbow=(-20,0,0),LWrist=(0,0,0),
       RHip=(-6,8,0),RKnee=(12,0,0),RAnkle=(-6,-8,0),LHip=(-6,-8,0),LKnee=(12,0,0),LAnkle=(-6,8,0))
br=mod(BASE,Waist=(-2,0,0),Neck=(-10,0,0)); tw=mod(BASE,Neck=(-4,10,38)); tw2=mod(BASE,Neck=(10,-10,-30))
IDLE=anim(4.4,True,[(0,BASE),(0.9,br),(1.8,BASE),(2.2,BASE),(2.26,tw),(2.6,tw),(2.66,tw2),(3.0,tw2),(3.3,BASE),(4.4,BASE)])
T=1.3
L,root=legs(T,hipA=22,hipB=18,kneeLift=40,spread=8,bob=0.1,z0=-0.04)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(12,0,8)),(T*0.5,(12,0,-8)),(T,(12,0,8))],Waist=[(0,(6,0,-4)),(T*0.5,(6,0,4)),(T,(6,0,-4))],Neck=[(0,(10,6,10)),(T*0.5,(10,-6,-6)),(T,(10,6,10))],
      RShoulder=[(0,(-4,10,0)),(T*0.5,(-20,10,0)),(T,(-4,10,0))],RElbow=const((-14,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=[(0,(-20,-10,0)),(T*0.5,(-4,-10,0)),(T,(-20,-10,0))],LElbow=const((-14,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
hkU=mod(BASE,RShoulder=(-70,60,0),RElbow=(-90,0,0),Root=(2,0,20),Waist=(0,0,18))
hk=mod(BASE,RShoulder=(-90,-20,0),RElbow=(-30,0,0),Root=(18,0,-20),Waist=(10,0,-20),Neck=(-6,0,20),RHip=(-30,8,0),RKnee=(30,0,0))
upW=mod(hk,LShoulder=(-10,-20,0),LElbow=(-110,0,0),Root=(14,0,-6))
up=mod(BASE,LShoulder=(-160,0,0),LElbow=(-60,0,0),RShoulder=(-30,30,0),RElbow=(-60,0,0),Root=(-8,0,14),Waist=(-10,0,12),Neck=(-30,0,-10))
ATTACK=anim(0.85,False,[(0,BASE),(0.14,hkU),(0.25,hk),(0.33,upW),(0.45,up),(0.56,up),(0.85,BASE)],
           root=[(0,(0,0,0)),(0.25,(0,-0.7,-0.1)),(0.33,(0,-0.6,-0.25)),(0.45,(0,-0.9,0.15)),(0.85,(0,0,0))])
rais=mod(BASE,RShoulder=(-175,20,0),RElbow=(-20,0,0),LShoulder=(-175,-20,0),LElbow=(-20,0,0),Root=(-10,0,0),Waist=(-10,0,0),Neck=(-30,0,0))
slam=mod(BASE,RShoulder=(-70,10,0),RElbow=(-10,0,0),LShoulder=(-70,-10,0),LElbow=(-10,0,0),Root=(40,0,0),Waist=(20,0,0),Neck=(-10,0,0),
         RHip=(-50,8,0),RKnee=(70,0,0),LHip=(-30,-8,0),LKnee=(50,0,0))
THROW=anim(1.2,False,[(0,BASE),(0.4,rais),(0.5,mod(rais,Root=(-14,0,0))),(0.6,slam),(0.85,slam),(1.2,BASE)],
           root=[(0,(0,0,0)),(0.4,(0,0.2,0.15)),(0.5,(0,0.3,0.2)),(0.6,(0,-0.6,-0.7)),(0.85,(0,-0.6,-0.7)),(1.2,(0,0,0))])
roar=mod(BASE,RShoulder=(-75,80,0),RElbow=(-30,0,0),LShoulder=(-75,-80,0),LElbow=(-30,0,0),Root=(-12,0,0),Waist=(-16,0,0),Neck=(-50,0,0),
         RHip=(-10,14,0),LHip=(-10,-14,0))
ROAR=anim(1.6,False,[(0,BASE),(0.3,mod(BASE,Root=(30,0,0),RShoulder=(-30,30,0),LShoulder=(-30,-30,0),Neck=(10,0,0))),(0.55,roar),(0.65,mod(roar,Neck=(-56,0,6))),(0.75,mod(roar,Neck=(-50,0,-6))),(0.85,mod(roar,Neck=(-56,0,6))),(1.2,roar),(1.6,BASE)],
         root=[(0,(0,0,0)),(0.3,(0,0,-0.4)),(0.55,(0,0.2,0.1)),(1.2,(0,0.2,0.1)),(1.6,(0,0,0))])
fl=P(Root=(-6,0,0),Waist=(-6,0,0),Neck=(-24,0,0),RShoulder=(-60,70,0),RElbow=(-20,0,0),RWrist=(20,0,0),LShoulder=(-60,-70,0),LElbow=(-20,0,0),LWrist=(20,0,0),
     RHip=(-10,6,0),RKnee=(20,0,0),RAnkle=(40,-6,0),LHip=(-4,-6,0),LKnee=(26,0,0),LAnkle=(40,6,0))
fl2=mod(fl,RShoulder=(-70,74,0),LShoulder=(-70,-74,0),Neck=(-30,0,0),RHip=(-4,6,0),LHip=(-12,-6,0))
FLOAT=anim(3.0,True,[(0,fl),(1.5,fl2),(3.0,fl)],root=[(0,(0,0,0)),(0.75,(0,0,0.3)),(1.5,(0,0,0)),(2.25,(0,0,-0.2)),(3.0,(0,0,0))])
jolt=mod(BASE,Root=(-8,0,8),Waist=(-8,0,0),Neck=(-26,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.25,0)),(0.4,(0,0,0))])
lie=P(Root=(-90,0,0),Neck=(0,0,0),RShoulder=(0,10,0),LShoulder=(0,-10,0),RHip=(0,6,0),LHip=(0,-6,0))
sit=P(Root=(-10,0,0),Waist=(10,0,0),Neck=(10,0,0),RShoulder=(-20,20,0),RElbow=(-40,0,0),LShoulder=(-20,-20,0),LElbow=(-40,0,0),RHip=(-90,8,0),RKnee=(90,0,0),LHip=(-90,-8,0),LKnee=(90,0,0))
SPAWN=anim(2.6,False,[(0,lie),(0.6,lie),(0.66,mod(lie,Neck=(0,0,30))),(0.8,lie),(1.4,sit),(1.6,mod(sit,Neck=(10,0,30))),(2.1,roar),(2.6,BASE)],
           root=[(0,(0,0.6,-2.6)),(0.8,(0,0.6,-2.6)),(1.4,(0,0,-1.6)),(2.1,(0,0,0)),(2.6,(0,0,0))])
kneel=mod(BASE,Root=(20,0,0),Neck=(-40,0,10),RShoulder=(-100,60,0),LShoulder=(-100,-60,0),RHip=(-90,8,0),RKnee=(90,0,0),LHip=(0,-8,0),LKnee=(90,0,0),LAnkle=(30,8,0))
face=P(Root=(84,0,4),Waist=(4,0,0),Neck=(-30,0,10),RShoulder=(-150,40,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-140,-40,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(2.6,False,[(0,BASE),(0.1,jolt),(0.2,roar),(0.3,jolt),(0.4,roar),(0.5,jolt),(1.1,kneel),(1.5,mod(kneel,Neck=(-60,0,0))),(2.0,face),(2.12,mod(face,Root=(80,0,4))),(2.25,face),(2.6,face)],
           root=[(0,(0,0,0)),(0.5,(0,0.2,0)),(1.1,(0,0,-1.1)),(1.5,(0,0,-1.1)),(2.0,(0,-2.4,-1.6)),(2.12,(0,-2.4,-1.48)),(2.25,(0,-2.4,-1.6)),(2.6,(0,-2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Roar',ROAR,2),('Float',FLOAT,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
