# Kraken (World 2, Zone 18 boss) — R15 set. Tentacle arms (no wrist bend needed), octopus head with face tentacles.
# Idle: the arm tentacles writhe out of phase (curl in / out / sideways), the mantle sways and the head bobs.
# Walk: glides - short sliding steps, the body undulates, tentacles trail and ripple. Attack: both tentacles rear up and
# WHIP down together at 0.45. Throw (curse kind = tentacles from the floor): raises both tentacles high, then slams them
# into the ground at ~0.6 - tentacles burst up from the circles. Spawn: rises from the deep, tentacles unfurling.
# Death: the tentacles go limp one by one, it slumps forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-6,0,0),RShoulder=(-30,24,0),RElbow=(-40,0,0),RWrist=(-30,0,0),LShoulder=(-30,-24,0),LElbow=(-40,0,0),LWrist=(-30,0,0),
       RHip=(-10,10,0),RKnee=(18,0,0),RAnkle=(-8,-10,0),LHip=(-10,-10,0),LKnee=(18,0,0),LAnkle=(-8,10,0))
w1=mod(BASE,RShoulder=(-60,50,0),RElbow=(-70,0,0),RWrist=(-50,0,0),LShoulder=(-10,-10,0),LElbow=(-20,0,0),LWrist=(-60,0,0),Neck=(-2,0,10),Waist=(2,0,6))
w2=mod(BASE,RShoulder=(-10,10,0),RElbow=(-20,0,0),RWrist=(-60,0,0),LShoulder=(-60,-50,0),LElbow=(-70,0,0),LWrist=(-50,0,0),Neck=(-10,0,-10),Waist=(6,0,-6))
IDLE=anim(3.6,True,[(0,BASE),(0.9,w1),(1.8,BASE),(2.7,w2),(3.6,BASE)])
T=1.2
L,root=legs(T,hipA=18,hipB=14,kneeLift=30,spread=12,bob=0.1,z0=-0.06)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(12,0,8)),(T*0.5,(12,0,-8)),(T,(12,0,8))],Waist=[(0,(2,0,-10)),(T*0.25,(8,0,0)),(T*0.5,(2,0,10)),(T*0.75,(8,0,0)),(T,(2,0,-10))],
      Neck=[(0,(-10,0,6)),(T*0.5,(-10,0,-6)),(T,(-10,0,6))],
      RShoulder=[(0,(20,30,0)),(T*0.5,(-20,30,0)),(T,(20,30,0))],RElbow=[(0,(-30,0,0)),(T*0.5,(-60,0,0)),(T,(-30,0,0))],RWrist=[(0,(-60,0,0)),(T*0.5,(-20,0,0)),(T,(-60,0,0))],
      LShoulder=[(0,(-20,-30,0)),(T*0.5,(20,-30,0)),(T,(-20,-30,0))],LElbow=[(0,(-60,0,0)),(T*0.5,(-30,0,0)),(T,(-60,0,0))],LWrist=[(0,(-20,0,0)),(T*0.5,(-60,0,0)),(T,(-20,0,0))]),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
rear=mod(BASE,RShoulder=(-175,20,0),RElbow=(-40,0,0),RWrist=(-40,0,0),LShoulder=(-175,-20,0),LElbow=(-40,0,0),LWrist=(-40,0,0),Root=(-12,0,0),Waist=(-12,0,0),Neck=(-20,0,0))
whip=mod(BASE,RShoulder=(-80,6,0),RElbow=(10,0,0),RWrist=(20,0,0),LShoulder=(-80,-6,0),LElbow=(10,0,0),LWrist=(20,0,0),Root=(24,0,0),Waist=(18,0,0),Neck=(10,0,0),
         RHip=(-40,10,0),RKnee=(40,0,0))
ATTACK=anim(0.9,False,[(0,BASE),(0.32,rear),(0.45,whip),(0.6,whip),(0.9,BASE)],root=[(0,(0,0,0)),(0.32,(0,0.3,0.1)),(0.45,(0,-1.0,-0.4)),(0.6,(0,-1.0,-0.4)),(0.9,(0,0,0))])
slam=mod(BASE,RShoulder=(-40,30,0),RElbow=(0,0,0),RWrist=(0,0,0),LShoulder=(-40,-30,0),LElbow=(0,0,0),LWrist=(0,0,0),Root=(30,0,0),Waist=(16,0,0),Neck=(10,0,0),
         RHip=(-60,10,0),RKnee=(80,0,0),RAnkle=(-20,-10,0),LHip=(-60,-10,0),LKnee=(80,0,0),LAnkle=(-20,10,0))
THROW=anim(1.5,False,[(0,BASE),(0.4,rear),(0.55,mod(rear,RShoulder=(-180,24,0),LShoulder=(-180,-24,0))),(0.62,slam),(1.0,slam),(1.5,BASE)],
           root=[(0,(0,0,0)),(0.4,(0,0.3,0.2)),(0.62,(0,-0.6,-0.9)),(1.0,(0,-0.6,-0.9)),(1.5,(0,0,0))])
jolt=mod(BASE,Root=(-10,0,6),Waist=(-8,0,0),Neck=(-24,0,10),RShoulder=(-60,50,0),LShoulder=(-60,-50,0))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.3,0)),(0.45,(0,0,0))])
SPAWN=anim(2.2,False,[(0,rear),(1.0,mod(rear,Neck=(-30,0,10))),(1.5,w1),(1.8,w2),(2.2,BASE)],root=[(0,(0,0,-4.2)),(1.0,(0,0,-1.6)),(1.5,(0,0,0)),(2.2,(0,0,0))])
d1=mod(BASE,RShoulder=(0,10,0),RElbow=(0,0,0),RWrist=(0,0,0))
d2=mod(d1,LShoulder=(0,-10,0),LElbow=(0,0,0),LWrist=(0,0,0),Neck=(30,0,0))
slump=P(Root=(70,0,8),Waist=(10,0,0),Neck=(30,0,20),RShoulder=(-150,40,0),RElbow=(0,0,0),RWrist=(0,0,0),LShoulder=(-140,-40,0),LElbow=(0,0,0),LWrist=(0,0,0),
        RHip=(-40,14,0),RKnee=(60,0,0),RAnkle=(20,-8,0),LHip=(-40,-14,0),LKnee=(60,0,0),LAnkle=(20,8,0))
DEATH=anim(2.2,False,[(0,BASE),(0.4,d1),(0.8,d2),(1.5,slump),(1.62,mod(slump,Root=(66,0,8))),(1.75,slump),(2.2,slump)],
           root=[(0,(0,0,0)),(0.8,(0,0,-0.2)),(1.5,(0,-1.8,-1.4)),(1.62,(0,-1.8,-1.3)),(1.75,(0,-1.8,-1.4)),(2.2,(0,-1.8,-1.4))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
