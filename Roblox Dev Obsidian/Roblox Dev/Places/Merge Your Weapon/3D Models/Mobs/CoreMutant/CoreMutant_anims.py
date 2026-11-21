# Core Mutant (World 2, Zone 20) — R15 set. Lab test subject, swollen LEFT arm. Idle: violent twitches - head snaps sideways,
# the big arm spasms, shoulders jerk, then shivers. Walk: fast clumsy lurch, leaning to the heavy left side, big arm swinging
# low, small arm flailing. Attack: FLURRY - right claw swipe (0.22), then the swollen arm crashes down overhead (0.42).
# Spawn: thrashes up from a convulsing crouch. Death: seizes, spins on the heavy arm and drops.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(12,0,-6),Waist=(6,0,-4),Neck=(-14,0,8),RShoulder=(-30,18,0),RElbow=(-50,0,0),RWrist=(10,0,0),LShoulder=(-10,-10,0),LElbow=(-20,0,0),LWrist=(0,0,0),
       RHip=(-14,10,0),RKnee=(22,0,0),RAnkle=(-8,-10,0),LHip=(-10,-10,0),LKnee=(18,0,0),LAnkle=(-8,10,0))
j1=mod(BASE,Neck=(-10,30,34),RShoulder=(-50,30,0),Root=(14,0,-10))
j2=mod(BASE,Neck=(-30,-20,-20),LShoulder=(-40,-30,0),LElbow=(-60,0,0),Waist=(10,0,8))
sh=mod(BASE,Neck=(-14,6,12)); sh2=mod(BASE,Neck=(-14,-6,4))
IDLE=anim(3.6,True,[(0,BASE),(0.08,j1),(0.3,j1),(0.4,BASE),(1.2,BASE),(1.27,j2),(1.5,j2),(1.65,BASE),(2.2,sh),(2.3,sh2),(2.4,sh),(2.5,sh2),(2.6,BASE),(3.6,BASE)])
T=0.72
L,root=legs(T,hipA=30,hipB=26,kneeLift=70,spread=10,bob=0.22,z0=-0.08)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(20,0,-12)),(T*0.5,(20,0,-4)),(T,(20,0,-12))],Waist=[(0,(6,-14,-6)),(T*0.5,(6,14,-6)),(T,(6,-14,-6))],
      Neck=[(0,(-24,12,14)),(T*0.25,(-30,0,18)),(T*0.5,(-24,-10,10)),(T,(-24,12,14))],
      RShoulder=[(0,(-70,30,0)),(T*0.5,(10,40,0)),(T,(-70,30,0))],RElbow=[(0,(-80,0,0)),(T*0.5,(-30,0,0)),(T,(-80,0,0))],RWrist=const((10,0,0),T),
      LShoulder=[(0,(20,-14,0)),(T*0.5,(-40,-14,0)),(T,(20,-14,0))],LElbow=const((-14,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
wR=mod(BASE,RShoulder=(-110,60,0),RElbow=(-40,0,0),Root=(4,0,16),Waist=(0,0,14))
sR=mod(BASE,RShoulder=(-70,-30,0),RElbow=(-20,0,0),Root=(20,0,-18),Waist=(10,0,-16),Neck=(-10,0,20))
up=mod(BASE,LShoulder=(-170,-10,0),LElbow=(-30,0,0),RShoulder=(-40,40,0),Root=(-6,0,-10),Waist=(-10,0,-8),Neck=(-30,0,0))
smash=mod(BASE,LShoulder=(-70,0,0),LElbow=(-10,0,0),RShoulder=(-20,40,0),Root=(34,0,8),Waist=(16,0,6),Neck=(-6,0,0),RHip=(-40,10,0),RKnee=(50,0,0))
ATTACK=anim(0.85,False,[(0,BASE),(0.12,wR),(0.22,sR),(0.3,up),(0.42,smash),(0.55,smash),(0.85,BASE)],
           root=[(0,(0,0,0)),(0.22,(0,-0.4,-0.05)),(0.3,(0,-0.2,0.1)),(0.42,(0,-0.8,-0.35)),(0.55,(0,-0.8,-0.35)),(0.85,(0,0,0))])
jolt=mod(BASE,Root=(-6,0,8),Waist=(-10,0,0),Neck=(-40,20,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
cr=mod(BASE,Root=(50,0,0),Neck=(-40,0,0),RShoulder=(-60,20,0),RElbow=(-90,0,0),LShoulder=(-60,-10,0),LElbow=(-40,0,0),
       RHip=(-90,10,0),RKnee=(110,0,0),RAnkle=(-20,-10,0),LHip=(-90,-10,0),LKnee=(110,0,0),LAnkle=(-20,10,0))
SPAWN=anim(1.8,False,[(0,cr),(0.3,mod(cr,Neck=(-20,30,30))),(0.5,mod(cr,Neck=(-50,-30,-20))),(0.8,cr),(1.3,j1),(1.8,BASE)],
           root=[(0,(0,0,-1.3)),(0.8,(0,0,-1.3)),(1.3,(0,0,0)),(1.8,(0,0,0))])
face=P(Root=(84,0,20),Waist=(4,0,0),Neck=(-30,0,20),RShoulder=(-150,40,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-60,-40,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(1.7,False,[(0,BASE),(0.1,j1),(0.25,j2),(0.4,j1),(0.6,mod(jolt,Root=(10,0,30))),(1.15,face),(1.27,mod(face,Root=(80,0,20))),(1.4,face),(1.7,face)],
           root=[(0,(0,0,0)),(0.6,(0,-0.2,-0.2)),(1.15,(0,-2.4,-1.6)),(1.27,(0,-2.4,-1.48)),(1.4,(0,-2.4,-1.6)),(1.7,(0,-2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
