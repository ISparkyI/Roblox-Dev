# Sky Guard (World 2, Zone 17) — R15 set. Spear modelled horizontal through the right fist: forearm raised to -90 total
# = spear vertical (guard), total 0 (shoulder + elbow + wrist) = spear level forward (thrust).
# Idle: stands on watch, spear upright, turns the head left/right, taps the spear butt on the floor.
# Walk: parade march - stiff straight legs, left arm swings, the spear stays upright. Attack: drops the spear level at
# the hip and THRUSTS forward with a long lunge at 0.4. Spawn: kneels, rises and salutes. Death: drops the spear, falls back.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(2,0,0),Waist=(0,0,0),Neck=(-2,0,0),RShoulder=(-20,10,0),RElbow=(-70,0,0),RWrist=(0,0,0),LShoulder=(-6,-8,0),LElbow=(-10,0,0),LWrist=(0,0,0),
       RHip=(-4,4,0),RKnee=(6,0,0),RAnkle=(-2,-4,0),LHip=(-4,-4,0),LKnee=(6,0,0),LAnkle=(-2,4,0))
lookL=mod(BASE,Neck=(-2,0,40)); lookR=mod(BASE,Neck=(-2,0,-40))
tap=mod(BASE,RShoulder=(-28,10,0),RElbow=(-62,0,0)); tap2=mod(BASE,RShoulder=(-14,10,0),RElbow=(-76,0,0))
IDLE=anim(4.6,True,[(0,BASE),(0.9,BASE),(1.3,lookL),(2.0,lookL),(2.4,lookR),(3.0,lookR),(3.4,BASE),(3.7,tap),(3.85,tap2),(4.0,tap),(4.15,BASE),(4.6,BASE)])
T=0.9
L,root=legs(T,hipA=30,hipB=22,kneeLift=30,spread=4,bob=0.1,z0=-0.02)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=const((4,0,0),T),Waist=[(0,(0,0,-4)),(T*0.5,(0,0,4)),(T,(0,0,-4))],Neck=const((-2,0,0),T),
      RShoulder=[(0,(-24,10,0)),(T*0.5,(-16,10,0)),(T,(-24,10,0))],RElbow=[(0,(-66,0,0)),(T*0.5,(-74,0,0)),(T,(-66,0,0))],RWrist=const((0,0,0),T),
      LShoulder=[(0,(30,-8,0)),(T*0.5,(-40,-8,0)),(T,(30,-8,0))],LElbow=const((-14,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
level=mod(BASE,RShoulder=(-10,30,0),RElbow=(-70,0,0),RWrist=(80,0,0),LShoulder=(-50,14,0),LElbow=(-60,0,0),Root=(-6,0,-20),Waist=(-4,0,-14),Neck=(-4,0,20),
          RHip=(-10,6,0),RKnee=(30,0,0),LHip=(-30,-6,0),LKnee=(30,0,0))
thrust=mod(BASE,RShoulder=(-84,4,0),RElbow=(-4,0,0),RWrist=(88,0,0),LShoulder=(-80,10,0),LElbow=(-20,0,0),Root=(18,0,10),Waist=(10,0,6),Neck=(-14,0,-10),
           RHip=(-50,6,0),RKnee=(50,0,0),RAnkle=(-10,-4,0),LHip=(10,-6,0),LKnee=(10,0,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.28,level),(0.4,thrust),(0.55,thrust),(0.8,BASE)],root=[(0,(0,0,0)),(0.28,(0,0.4,0)),(0.4,(0,-1.4,-0.3)),(0.55,(0,-1.4,-0.3)),(0.8,(0,0,0))])
jolt=mod(BASE,Root=(-10,0,6),Waist=(-6,0,0),Neck=(-24,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
kneel=mod(BASE,Root=(10,0,0),RHip=(-90,4,0),RKnee=(90,0,0),RAnkle=(0,-4,0),LHip=(10,-4,0),LKnee=(100,0,0),LAnkle=(-20,4,0),Neck=(20,0,0),LShoulder=(-30,-10,0))
salute=mod(BASE,LShoulder=(-130,10,0),LElbow=(-110,0,0),Neck=(-6,0,0))
SPAWN=anim(2.0,False,[(0,kneel),(0.8,kneel),(1.3,BASE),(1.55,salute),(1.8,salute),(2.0,BASE)],root=[(0,(0,0,-0.95)),(0.8,(0,0,-0.95)),(1.3,(0,0,0)),(2.0,(0,0,0))])
st=mod(BASE,Root=(-12,0,0),Neck=(-30,0,10),RShoulder=(-10,40,0),RElbow=(-10,0,0),LShoulder=(-60,-50,0))
back_=P(Root=(-86,0,-6),Waist=(-4,0,0),Neck=(26,0,14),RShoulder=(-20,60,0),RElbow=(-10,0,0),RWrist=(0,0,0),LShoulder=(-160,-40,0),LElbow=(-20,0,0),
        RHip=(-24,10,0),RKnee=(40,0,0),RAnkle=(20,-8,0),LHip=(-10,-10,0),LKnee=(14,0,0),LAnkle=(20,8,0))
DEATH=anim(1.6,False,[(0,BASE),(0.15,st),(0.5,mod(st,Neck=(-20,0,-20))),(1.1,back_),(1.2,mod(back_,Root=(-82,0,-6))),(1.32,back_),(1.6,back_)],
           root=[(0,(0,0,0)),(0.15,(0,0.4,0)),(0.5,(0,0.8,-0.05)),(1.1,(0,2.4,-1.75)),(1.2,(0,2.4,-1.62)),(1.32,(0,2.4,-1.75)),(1.6,(0,2.4,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
