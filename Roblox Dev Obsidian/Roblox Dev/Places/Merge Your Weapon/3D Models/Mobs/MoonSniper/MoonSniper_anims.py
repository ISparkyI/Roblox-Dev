# Moon Sniper (World 2, Zone 15) — R15 set. Laser rifle in the right hand, left hand on the fore-grip when aiming.
# Idle: raises the rifle to the shoulder, scans left and right through the scope, lowers it. Walk: crouched run,
# rifle held across the chest. Throw (burst kind = the SNIPE): shoulders the rifle, holds still aiming (red line),
# fires at ~0.75 with a hard recoil kick. Attack: rifle-butt jab. Spawn: rises kneeling, racks the rifle. Death: drops the rifle, falls on the side.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(8,0,0),Waist=(4,0,-10),Neck=(-8,0,10),RShoulder=(-50,10,0),RElbow=(-50,0,0),RWrist=(0,0,0),LShoulder=(-56,-10,-36),LElbow=(-34,0,0),LWrist=(0,0,0),
       RHip=(-8,8,0),RKnee=(14,0,0),RAnkle=(-6,-8,0),LHip=(-4,-8,0),LKnee=(10,0,0),LAnkle=(-6,8,0))
aim=mod(BASE,Root=(6,0,-16),Waist=(4,0,-14),Neck=(0,0,24),RShoulder=(-86,0,10),RElbow=(-8,0,0),LShoulder=(-88,0,-50),LElbow=(-8,0,0),
        RHip=(-14,10,0),RKnee=(20,0,0),LHip=(-2,-14,0),LKnee=(12,0,0))
aimL=mod(aim,Root=(6,0,4),Waist=(4,0,6)); aimR=mod(aim,Root=(6,0,-36),Waist=(4,0,-30))
IDLE=anim(4.6,True,[(0,BASE),(0.6,aim),(1.5,aimL),(2.5,aimR),(3.3,aim),(3.9,BASE),(4.6,BASE)])
T=0.72
L,root=legs(T,hipA=34,hipB=26,kneeLift=76,spread=6,bob=0.16,z0=-0.25)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=const((24,0,-6),T),Waist=[(0,(8,0,-12)),(T*0.5,(8,0,-8)),(T,(8,0,-12))],Neck=const((-24,0,8),T),
      RShoulder=const((-56,14,0),T),RElbow=const((-60,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=const((-60,-6,-40),T),LElbow=const((-36,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
kick=mod(aim,Root=(-6,0,-16),Waist=(-8,0,-14),RShoulder=(-98,0,10),RElbow=(-14,0,0),LShoulder=(-100,0,-50),Neck=(-14,0,24))
THROW=anim(1.4,False,[(0,BASE),(0.25,aim),(0.72,aim),(0.76,kick),(0.95,mod(aim,RShoulder=(-92,0,10))),(1.15,aim),(1.4,BASE)],
           root=[(0,(0,0,0)),(0.25,(0,0,-0.15)),(0.72,(0,0,-0.15)),(0.76,(0,0.35,-0.1)),(1.0,(0,0,-0.15)),(1.4,(0,0,0))])
pull=mod(BASE,Root=(-6,0,20),Waist=(-6,0,24),RShoulder=(-40,30,0),RElbow=(-100,0,0),LShoulder=(-80,-10,-20),Neck=(-8,0,-10))
jab=mod(BASE,Root=(22,0,-20),Waist=(18,0,-26),RShoulder=(-30,0,-30),RElbow=(-90,0,0),LShoulder=(-100,-10,-40),LElbow=(-30,0,0),Neck=(-14,0,20),RHip=(-30,8,0),RKnee=(30,0,0))
ATTACK=anim(0.6,False,[(0,BASE),(0.22,pull),(0.34,jab),(0.42,jab),(0.6,BASE)],root=[(0,(0,0,0)),(0.22,(0,0.2,0)),(0.34,(0,-0.7,-0.15)),(0.6,(0,0,0))])
jolt=mod(BASE,Root=(-12,0,8),Waist=(-10,0,0),Neck=(-26,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
kneel=P(Root=(10,0,0),Waist=(6,0,-10),Neck=(-10,0,10),RShoulder=(-50,10,0),RElbow=(-50,0,0),LShoulder=(-70,-10,-40),LElbow=(-60,0,0),
        RHip=(-90,8,0),RKnee=(90,0,0),RAnkle=(0,-8,0),LHip=(10,-8,0),LKnee=(100,0,0),LAnkle=(-20,8,0))
rack=mod(kneel,LShoulder=(-60,-30,-20),LElbow=(-110,0,0))
SPAWN=anim(1.7,False,[(0,mod(kneel,Root=(40,0,0))),(0.5,kneel),(0.8,rack),(1.0,kneel),(1.3,aim),(1.7,BASE)],root=[(0,(0,0,-1.6)),(0.5,(0,0,-0.95)),(1.0,(0,0,-0.95)),(1.3,(0,0,-0.15)),(1.7,(0,0,0))])
st=mod(BASE,Root=(-10,0,0),Neck=(-26,0,0),RShoulder=(-20,30,0),RElbow=(-10,0,0),LShoulder=(-20,-30,0),LElbow=(-10,0,0))
side=P(Root=(-8,-84,0),Waist=(0,0,0),Neck=(0,-20,0),RShoulder=(-40,60,0),RElbow=(-30,0,0),LShoulder=(-20,-10,0),LElbow=(-20,0,0),
       RHip=(-20,6,0),RKnee=(40,0,0),RAnkle=(0,0,0),LHip=(-30,-6,0),LKnee=(50,0,0),LAnkle=(0,0,0))
DEATH=anim(1.5,False,[(0,BASE),(0.15,st),(0.55,mod(st,Root=(20,0,0),RHip=(-40,8,0),RKnee=(60,0,0),LHip=(-40,-8,0),LKnee=(60,0,0))),(1.1,side),(1.2,mod(side,Root=(-8,-80,0))),(1.32,side),(1.5,side)],
           root=[(0,(0,0,0)),(0.15,(0,0.2,0)),(0.55,(0,0,-0.6)),(1.1,(1.6,0,-1.8)),(1.2,(1.6,0,-1.7)),(1.32,(1.6,0,-1.8)),(1.5,(1.6,0,-1.8))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
