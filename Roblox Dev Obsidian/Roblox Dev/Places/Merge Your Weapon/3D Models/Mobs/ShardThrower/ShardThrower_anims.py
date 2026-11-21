# Shard Thrower (World 2, Zone 14) — R15 set. Lean stalker with CRYSTAL BLADES for forearms, a loose shard in the right hand.
# Idle: grinds the two blades together (cross / uncross), tilts the crystal crown, rolls a shoulder.
# Walk: low stalking crouch, blades held out wide. Throw (axe throw): winds the right arm back over the shoulder,
# HURLS the shard at 0.55. Attack: double X-slash with both blades at 0.32. Spawn: rises with the blades crossed before the face.
# Death: the blades crack, staggers back, falls on the back.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(10,0,0),Waist=(8,0,0),Neck=(-14,0,0),RShoulder=(-30,24,0),RElbow=(-40,0,0),RWrist=(0,0,0),LShoulder=(-30,-24,0),LElbow=(-40,0,0),LWrist=(0,0,0),
       RHip=(-14,8,0),RKnee=(24,0,0),RAnkle=(-10,-8,0),LHip=(-6,-8,0),LKnee=(20,0,0),LAnkle=(-14,8,0))
cross=mod(BASE,RShoulder=(-60,0,40),RElbow=(-60,0,0),LShoulder=(-60,0,-40),LElbow=(-60,0,0))
cross2=mod(cross,RShoulder=(-64,0,30),LShoulder=(-56,0,-50))
tilt=mod(BASE,Neck=(-10,20,24)); roll=mod(BASE,RShoulder=(-40,40,0),Neck=(-14,0,-14))
IDLE=anim(3.4,True,[(0,BASE),(0.3,cross),(0.45,cross2),(0.6,cross),(0.75,cross2),(0.9,cross),(1.2,BASE),(1.5,tilt),(1.9,tilt),(2.2,BASE),(2.5,roll),(2.8,BASE),(3.4,BASE)],
          root=[(0,(0,0,-0.12)),(3.4,(0,0,-0.12))],shift={'Neck':0.05})
T=0.9
L,root=legs(T,hipA=30,hipB=24,kneeLift=66,spread=8,bob=0.14,z0=-0.2)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(18,0,6)),(T*0.5,(18,0,-6)),(T,(18,0,6))],Waist=[(0,(10,0,-8)),(T*0.5,(10,0,8)),(T,(10,0,-8))],Neck=const((-20,0,0),T),
      RShoulder=[(0,(-20,40,0)),(T*0.5,(-40,40,0)),(T,(-20,40,0))],RElbow=const((-40,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=[(0,(-40,-40,0)),(T*0.5,(-20,-40,0)),(T,(-40,-40,0))],LElbow=const((-40,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
wind=mod(BASE,Root=(0,0,-30),Waist=(-10,0,-24),RShoulder=(-160,40,0),RElbow=(-90,0,0),LShoulder=(-60,-30,0),Neck=(-10,0,30),
         LHip=(-24,-8,0),LKnee=(24,0,0))
hurl=mod(BASE,Root=(20,0,24),Waist=(16,0,20),RShoulder=(-60,0,-20),RElbow=(-6,0,0),LShoulder=(10,-30,0),Neck=(-16,0,-20),RHip=(-30,8,0),RKnee=(30,0,0))
THROW=anim(1.0,False,[(0,BASE),(0.4,wind),(0.48,mod(wind,RShoulder=(-170,40,0))),(0.55,hurl),(0.7,hurl),(1.0,BASE)],root=[(0,(0,0,-0.12)),(0.55,(0,-0.5,-0.15)),(1.0,(0,0,-0.12))])
open_=mod(BASE,RShoulder=(-140,60,0),RElbow=(-20,0,0),LShoulder=(-140,-60,0),LElbow=(-20,0,0),Root=(-4,0,0),Neck=(-30,0,0))
xs=mod(BASE,RShoulder=(-70,0,50),RElbow=(-10,0,0),LShoulder=(-70,0,-50),LElbow=(-10,0,0),Root=(20,0,0),Waist=(16,0,0))
ATTACK=anim(0.55,False,[(0,BASE),(0.2,open_),(0.32,xs),(0.4,xs),(0.55,BASE)],root=[(0,(0,0,-0.12)),(0.2,(0,0.2,0)),(0.32,(0,-0.6,-0.2)),(0.55,(0,0,-0.12))])
jolt=mod(BASE,Root=(-10,0,8),Waist=(-12,0,0),Neck=(-30,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,-0.12)),(0.06,(0,0.3,-0.12)),(0.4,(0,0,-0.12))])
low=P(Root=(40,0,0),Waist=(30,0,0),Neck=(-30,0,0),RShoulder=(-80,0,40),RElbow=(-80,0,0),LShoulder=(-80,0,-40),LElbow=(-80,0,0),
      RHip=(-100,6,0),RKnee=(120,0,0),RAnkle=(-20,-6,0),LHip=(-90,-6,0),LKnee=(124,0,0),LAnkle=(-34,6,0))
SPAWN=anim(1.7,False,[(0,low),(0.6,mod(low,Root=(30,0,0))),(1.0,cross),(1.3,cross2),(1.7,BASE)],root=[(0,(0,0,-1.3)),(0.6,(0,0,-0.8)),(1.0,(0,0,-0.12)),(1.7,(0,0,-0.12))])
st=mod(BASE,Root=(-16,0,0),Waist=(-14,0,0),Neck=(-30,0,10),RShoulder=(-60,50,0),LShoulder=(-60,-50,0))
back_=P(Root=(-86,0,-6),Waist=(-4,0,0),Neck=(26,0,14),RShoulder=(-160,40,0),RElbow=(-20,0,0),LShoulder=(-14,-30,0),LElbow=(-20,0,0),
        RHip=(-24,10,0),RKnee=(40,0,0),RAnkle=(20,-8,0),LHip=(-10,-10,0),LKnee=(14,0,0),LAnkle=(20,8,0))
DEATH=anim(1.5,False,[(0,BASE),(0.15,st),(0.35,mod(st,Neck=(-20,-10,-20))),(0.55,st),(1.05,back_),(1.15,mod(back_,Root=(-82,0,-6))),(1.27,back_),(1.5,back_)],
           root=[(0,(0,0,-0.12)),(0.15,(0,0.4,0)),(0.55,(0,0.9,-0.05)),(1.05,(0,2.4,-1.75)),(1.15,(0,2.4,-1.62)),(1.27,(0,2.4,-1.75)),(1.5,(0,2.4,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
