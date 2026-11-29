# Astronaut Brute (World 2, Zone 15 boss) — R15 set. Heavy suit with a jetpack.
# Idle: looks back over the shoulder at the jetpack and bangs it with a fist (it sputters), rolls the shoulders.
# Walk: heavy low-gravity stomps with a small hop on every step, arms swinging wide. Attack: double-fist HAMMER at 0.45.
# Throw (= JET LEAP, client moves the body): crouches 0-0.6, launches with arms swept back and knees tucked,
# drops with both fists raised, smashes down on landing (~1.5). Spawn: lands from the sky in a superhero crouch.
# Death: the jetpack sputters, staggers, falls forward face-down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-8,0,0),RShoulder=(-20,24,0),RElbow=(-34,0,0),RWrist=(0,0,0),LShoulder=(-20,-24,0),LElbow=(-34,0,0),LWrist=(0,0,0),
       RHip=(-10,10,0),RKnee=(18,0,0),RAnkle=(-8,-10,0),LHip=(-10,-10,0),LKnee=(18,0,0),LAnkle=(-8,10,0))
look=mod(BASE,Waist=(0,0,40),Neck=(0,0,50),Root=(4,0,10))
bang=mod(look,RShoulder=(-30,70,-20),RElbow=(-110,0,0))
bang2=mod(look,RShoulder=(-10,60,-30),RElbow=(-90,0,0))
roll=mod(BASE,RShoulder=(-36,34,0),LShoulder=(-36,-34,0),Neck=(-16,0,0))
IDLE=anim(4.4,True,[(0,BASE),(0.7,look),(1.0,bang),(1.15,bang2),(1.3,bang),(1.45,bang2),(1.9,look),(2.4,BASE),(3.0,roll),(3.5,BASE),(4.4,BASE)])
T=1.1
L,root=legs(T,hipA=28,hipB=22,kneeLift=60,spread=10,bob=0.3,z0=-0.18)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(10,0,8)),(T*0.5,(10,0,-8)),(T,(10,0,8))],Waist=[(0,(6,0,-10)),(T*0.5,(6,0,10)),(T,(6,0,-10))],Neck=const((-12,0,0),T),
      RShoulder=[(0,(10,34,0)),(T*0.5,(-46,34,0)),(T,(10,34,0))],RElbow=const((-30,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=[(0,(-46,-34,0)),(T*0.5,(10,-34,0)),(T,(-46,-34,0))],LElbow=const((-30,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
up=mod(BASE,RShoulder=(-170,10,20),RElbow=(-40,0,0),LShoulder=(-170,-10,-20),LElbow=(-40,0,0),Root=(-14,0,0),Waist=(-12,0,0),Neck=(-24,0,0))
down=mod(BASE,RShoulder=(-60,10,20),RElbow=(-10,0,0),LShoulder=(-60,-10,-20),LElbow=(-10,0,0),Root=(30,0,0),Waist=(26,0,0),Neck=(10,0,0),
         RHip=(-50,10,0),RKnee=(60,0,0),LHip=(-50,-10,0),LKnee=(60,0,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.3,up),(0.45,down),(0.58,down),(0.8,BASE)],root=[(0,(0,0,0)),(0.3,(0,0.3,0.1)),(0.45,(0,-0.8,-0.55)),(0.58,(0,-0.8,-0.55)),(0.8,(0,0,0))])
crouch=mod(BASE,Root=(30,0,0),Waist=(14,0,0),Neck=(-30,0,0),RShoulder=(30,40,0),RElbow=(-20,0,0),LShoulder=(30,-40,0),LElbow=(-20,0,0),
           RHip=(-80,10,0),RKnee=(110,0,0),RAnkle=(-30,-10,0),LHip=(-80,-10,0),LKnee=(110,0,0),LAnkle=(-30,10,0))
launch=mod(BASE,Root=(20,0,0),RShoulder=(50,40,0),RElbow=(-10,0,0),LShoulder=(50,-40,0),LElbow=(-10,0,0),Neck=(-30,0,0),
           RHip=(-60,10,0),RKnee=(90,0,0),LHip=(-50,-10,0),LKnee=(80,0,0))
drop=mod(up,RHip=(-30,10,0),RKnee=(40,0,0),LHip=(-30,-10,0),LKnee=(40,0,0))
smash=mod(down,RHip=(-80,10,0),RKnee=(110,0,0),RAnkle=(-30,-10,0),LHip=(-80,-10,0),LKnee=(110,0,0),LAnkle=(-30,10,0),RShoulder=(-40,10,20),LShoulder=(-40,-10,-20))
THROW=anim(2.2,False,[(0,BASE),(0.4,crouch),(0.6,crouch),(0.72,launch),(1.15,launch),(1.35,drop),(1.5,smash),(1.75,smash),(2.2,BASE)],
           root=[(0,(0,0,0)),(0.4,(0,0,-1.0)),(0.6,(0,0,-1.0)),(0.72,(0,0,0)),(1.35,(0,0,0)),(1.5,(0,-0.4,-1.0)),(1.75,(0,-0.4,-1.0)),(2.2,(0,0,0))])
jolt=mod(BASE,Root=(-8,0,6),Waist=(-8,0,0),Neck=(-20,0,10))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.25,0)),(0.45,(0,0,0))])
hero=mod(crouch,RShoulder=(-10,20,0),RElbow=(-10,0,0),LShoulder=(40,-50,0),Root=(36,0,0),Neck=(-40,0,0),RHip=(-100,10,0),RKnee=(120,0,0),LHip=(-30,-10,0),LKnee=(110,0,0),LAnkle=(20,10,0))
SPAWN=anim(2.0,False,[(0,launch),(0.6,drop),(0.75,hero),(1.3,hero),(1.6,roll),(2.0,BASE)],root=[(0,(0,0,9)),(0.6,(0,0,1.0)),(0.75,(0,0,-1.3)),(1.3,(0,0,-1.3)),(1.6,(0,0,0)),(2.0,(0,0,0))])
st=mod(BASE,Root=(-10,0,10),Waist=(-6,0,0),Neck=(-20,0,-14),RShoulder=(-50,50,0),LShoulder=(-30,-40,0))
st2=mod(BASE,Root=(20,0,-10),Neck=(-10,0,14),RHip=(-40,10,0),RKnee=(50,0,0))
face=P(Root=(84,0,4),Waist=(4,0,0),Neck=(-30,0,10),RShoulder=(-150,40,0),RElbow=(-20,0,0),LShoulder=(-20,-30,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(1.8,False,[(0,BASE),(0.2,st),(0.5,st2),(0.75,st),(1.3,face),(1.42,mod(face,Root=(80,0,4))),(1.55,face),(1.8,face)],
           root=[(0,(0,0,0)),(0.2,(0,0.3,0)),(0.5,(0,-0.2,-0.2)),(0.75,(0,0.1,-0.1)),(1.3,(0,-2.4,-1.6)),(1.42,(0,-2.4,-1.48)),(1.55,(0,-2.4,-1.6)),(1.8,(0,-2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
