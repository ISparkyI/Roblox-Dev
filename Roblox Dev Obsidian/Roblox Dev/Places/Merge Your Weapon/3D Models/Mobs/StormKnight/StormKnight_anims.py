# Storm Knight (World 2, Zone 17 boss) — R15 set. Great sword modelled horizontal through the right fist (tip forward):
# total forearm angle (shoulder + elbow + wrist) +90 = point down, -90 = point up, 0 = level forward.
# Idle: the sword planted point-down in front, both hands on the pommel, breathes, turns the head slowly.
# Walk: determined stride, sword held low forward-down, cape sways. Attack: two-handed OVERHEAD chop at 0.45.
# Throw (= STORM CALL): raises the sword to the sky (0-0.9), then drives it into the ground at ~0.95 - lightning strikes.
# Spawn: lands in a crouch with the sword planted, rises. Death: drops to one knee on the sword, then falls forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-6,0,0),RShoulder=(-30,10,0),RElbow=(-40,0,0),RWrist=(100,0,0),LShoulder=(-14,-10,0),LElbow=(-20,0,0),LWrist=(0,0,0),
       RHip=(-10,10,0),RKnee=(18,0,0),RAnkle=(-8,-10,0),LHip=(-8,-10,0),LKnee=(14,0,0),LAnkle=(-6,10,0))
plant=mod(BASE,RShoulder=(-46,-14,0),RElbow=(-44,0,0),RWrist=(180,0,0),LShoulder=(-50,14,0),LElbow=(-40,0,0),Root=(2,0,0),Waist=(0,0,0))
breath=mod(plant,Waist=(-3,0,0),Neck=(-10,0,0))
lookL=mod(plant,Neck=(-6,0,30)); lookR=mod(plant,Neck=(-6,0,-30))
IDLE=anim(5.0,True,[(0,plant),(1.0,breath),(2.0,plant),(2.6,lookL),(3.4,lookR),(4.2,plant),(5.0,plant)])
T=1.0
L,root=legs(T,hipA=28,hipB=22,kneeLift=56,spread=8,bob=0.16,z0=-0.08)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(10,0,6)),(T*0.5,(10,0,-6)),(T,(10,0,6))],Waist=[(0,(4,0,-8)),(T*0.5,(4,0,8)),(T,(4,0,-8))],Neck=const((-8,0,0),T),
      RShoulder=[(0,(-36,10,0)),(T*0.5,(-26,10,0)),(T,(-36,10,0))],RElbow=const((-40,0,0),T),RWrist=const((100,0,0),T),
      LShoulder=[(0,(-40,-10,0)),(T*0.5,(20,-10,0)),(T,(-40,-10,0))],LElbow=const((-24,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
up=mod(BASE,RShoulder=(-170,-4,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-165,4,0),LElbow=(-24,0,0),Root=(-10,0,0),Waist=(-12,0,0),Neck=(-26,0,0),
       RHip=(-20,10,0),RKnee=(30,0,0))
chop=mod(BASE,RShoulder=(-62,-12,0),RElbow=(-2,0,0),RWrist=(84,0,0),LShoulder=(-62,12,0),LElbow=(-6,0,0),Root=(26,0,0),Waist=(18,0,0),Neck=(-6,0,0),
         RHip=(-50,10,0),RKnee=(60,0,0),LHip=(0,-10,0),LKnee=(20,0,0))
ATTACK=anim(0.95,False,[(0,BASE),(0.32,up),(0.45,chop),(0.62,chop),(0.95,BASE)],root=[(0,(0,0,0)),(0.32,(0,0.3,0.1)),(0.45,(0,-1.0,-0.45)),(0.62,(0,-1.0,-0.45)),(0.95,(0,0,0))])
sky=mod(BASE,RShoulder=(-172,10,0),RElbow=(0,0,0),RWrist=(82,0,0),LShoulder=(-40,-40,0),LElbow=(-30,0,0),Root=(-8,0,0),Waist=(-10,0,0),Neck=(-40,0,0))
sky2=mod(sky,RShoulder=(-176,6,0),Neck=(-44,0,6))
drive=mod(BASE,RShoulder=(-50,-14,0),RElbow=(-40,0,0),RWrist=(180,0,0),LShoulder=(-56,14,0),LElbow=(-40,0,0),Root=(30,0,0),Waist=(12,0,0),Neck=(-20,0,0),
          RHip=(-80,10,0),RKnee=(100,0,0),RAnkle=(-20,-10,0),LHip=(10,-10,0),LKnee=(90,0,0),LAnkle=(-10,10,0))
THROW=anim(1.9,False,[(0,BASE),(0.4,sky),(0.65,sky2),(0.88,sky),(0.96,drive),(1.4,drive),(1.9,BASE)],
           root=[(0,(0,0,0)),(0.4,(0,0.2,0.1)),(0.88,(0,0.2,0.1)),(0.96,(0,-0.4,-0.9)),(1.4,(0,-0.4,-0.9)),(1.9,(0,0,0))])
jolt=mod(BASE,Root=(-8,0,6),Waist=(-8,0,0),Neck=(-22,0,10))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.25,0)),(0.45,(0,0,0))])
SPAWN=anim(2.0,False,[(0,drive),(0.9,drive),(1.4,plant),(2.0,plant)],root=[(0,(0,0,-0.9)),(0.9,(0,0,-0.9)),(1.4,(0,0,0)),(2.0,(0,0,0))])
kneel=mod(plant,Root=(10,0,0),RHip=(-90,10,0),RKnee=(90,0,0),RAnkle=(0,-10,0),LHip=(10,-10,0),LKnee=(100,0,0),LAnkle=(-20,10,0),Neck=(16,0,0))
face=P(Root=(84,0,4),Waist=(4,0,0),Neck=(-30,0,10),RShoulder=(-150,40,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-20,-30,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(2.4,False,[(0,BASE),(0.2,jolt),(0.7,kneel),(1.3,kneel),(1.8,face),(1.92,mod(face,Root=(80,0,4))),(2.05,face),(2.4,face)],
           root=[(0,(0,0,0)),(0.2,(0,0.3,0)),(0.7,(0,0,-0.95)),(1.3,(0,0,-0.95)),(1.8,(0,-2.4,-1.6)),(1.92,(0,-2.4,-1.48)),(2.05,(0,-2.4,-1.6)),(2.4,(0,-2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
