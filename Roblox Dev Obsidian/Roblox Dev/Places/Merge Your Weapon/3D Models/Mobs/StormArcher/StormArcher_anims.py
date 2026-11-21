# Storm Archer (World 2, Zone 17) — R15 set. Lightning bow in the LEFT hand, modelled along Y in the fist: left forearm
# at -90 total = bow vertical in front. Idle: lifts the bow, plucks the string twice with the right hand, lowers it, rolls
# the neck. Walk: light jog, bow low. Throw (burst kind = 3-arrow volley): raises the bow, draws to the cheek and holds
# (red line, 0-0.7), looses at ~0.72 and twice more while the burst lasts, then relaxes. Attack: swings the bow like a club.
# Spawn: crouched, rises and nocks. Death: staggers, falls on the side.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-4,0,0),RShoulder=(-14,12,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-30,-10,0),LElbow=(-30,0,0),LWrist=(0,0,0),
       RHip=(-8,8,0),RKnee=(14,0,0),RAnkle=(-6,-8,0),LHip=(-6,-8,0),LKnee=(12,0,0),LAnkle=(-6,8,0))
lift=mod(BASE,LShoulder=(-80,-6,0),LElbow=(-10,0,0),RShoulder=(-60,-30,0),RElbow=(-60,0,0),Neck=(-6,0,14))
pluck=mod(lift,RElbow=(-74,0,0),RShoulder=(-56,-26,0))
roll=mod(BASE,Neck=(-14,0,-24))
IDLE=anim(4.2,True,[(0,BASE),(0.6,lift),(0.9,pluck),(1.0,lift),(1.15,pluck),(1.25,lift),(1.8,BASE),(2.6,roll),(3.2,BASE),(4.2,BASE)])
T=0.62
L,root=legs(T,hipA=34,hipB=26,kneeLift=80,spread=4,bob=0.16,z0=-0.1)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=const((16,0,0),T),Waist=[(0,(6,0,-8)),(T*0.5,(6,0,8)),(T,(6,0,-8))],Neck=const((-12,0,0),T),
      RShoulder=[(0,(30,12,0)),(T*0.5,(-40,12,0)),(T,(30,12,0))],RElbow=const((-40,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=[(0,(-40,-10,0)),(T*0.5,(10,-10,0)),(T,(-40,-10,0))],LElbow=const((-40,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
draw=mod(BASE,Root=(0,0,30),Waist=(0,0,20),Neck=(-4,0,-36),LShoulder=(-88,0,0),LElbow=(-2,0,0),RShoulder=(-76,-40,0),RElbow=(-92,0,0),
         RHip=(-10,14,0),LHip=(-14,-14,0),LKnee=(16,0,0))
loose=mod(draw,RShoulder=(-70,40,0),RElbow=(-60,0,0))
THROW=anim(1.5,False,[(0,BASE),(0.3,draw),(0.7,draw),(0.74,loose),(0.88,draw),(0.92,loose),(1.06,draw),(1.1,loose),(1.5,BASE)])
wind=mod(BASE,Root=(0,0,-30),Waist=(0,0,-24),LShoulder=(-80,-60,0),LElbow=(-10,0,0),Neck=(-6,0,20))
bash=mod(BASE,Root=(16,0,30),Waist=(10,0,26),LShoulder=(-80,20,0),LElbow=(-10,0,0),Neck=(-10,0,-20),LHip=(-30,-8,0),LKnee=(30,0,0))
ATTACK=anim(0.6,False,[(0,BASE),(0.2,wind),(0.34,bash),(0.42,bash),(0.6,BASE)],root=[(0,(0,0,0)),(0.2,(0,0.2,0)),(0.34,(0,-0.6,-0.1)),(0.6,(0,0,0))])
jolt=mod(BASE,Root=(-10,0,8),Waist=(-8,0,0),Neck=(-26,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
crouch=mod(BASE,Root=(30,0,0),RHip=(-90,8,0),RKnee=(110,0,0),RAnkle=(-20,-8,0),LHip=(-80,-8,0),LKnee=(110,0,0),LAnkle=(-30,8,0),Neck=(-20,0,0))
SPAWN=anim(1.8,False,[(0,crouch),(0.7,crouch),(1.1,BASE),(1.4,draw),(1.8,BASE)],root=[(0,(0,0,-1.2)),(0.7,(0,0,-1.2)),(1.1,(0,0,0)),(1.8,(0,0,0))])
st=mod(BASE,Root=(-10,0,0),Neck=(-26,0,0),RShoulder=(-20,30,0),LShoulder=(-20,-30,0))
side=P(Root=(-8,-84,0),Waist=(0,0,0),Neck=(0,-20,0),RShoulder=(-40,60,0),RElbow=(-30,0,0),LShoulder=(-20,-10,0),LElbow=(-20,0,0),
       RHip=(-20,6,0),RKnee=(40,0,0),RAnkle=(0,0,0),LHip=(-30,-6,0),LKnee=(50,0,0),LAnkle=(0,0,0))
DEATH=anim(1.5,False,[(0,BASE),(0.15,st),(0.55,mod(st,Root=(20,0,0),RHip=(-40,8,0),RKnee=(60,0,0),LHip=(-40,-8,0),LKnee=(60,0,0))),(1.1,side),(1.2,mod(side,Root=(-8,-80,0))),(1.32,side),(1.5,side)],
           root=[(0,(0,0,0)),(0.15,(0,0.2,0)),(0.55,(0,0,-0.6)),(1.1,(1.6,0,-1.8)),(1.2,(1.6,0,-1.7)),(1.32,(1.6,0,-1.8)),(1.5,(1.6,0,-1.8))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
