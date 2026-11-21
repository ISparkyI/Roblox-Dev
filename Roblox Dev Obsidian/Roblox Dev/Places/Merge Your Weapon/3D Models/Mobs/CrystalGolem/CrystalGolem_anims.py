# Crystal Golem (World 2, Zone 14 boss, x1.6) — R15 set. Huge rock golem with amethyst clusters; heavy, slow, weighty.
# Idle: deep "breathing" (shoulders rise / fall), rolls the shoulders with a grind, pounds a fist into the other palm.
# Walk: slow heavy stomp, arms swinging like pendulums, the body leans into each step.
# Attack: a crushing HAYMAKER punch at 0.42. Slam (kind "slam"): both fists high over the head, SLAMS the ground at 0.6
# (crystal spikes burst out in a ring). Spawn: assembles - rises from a crouch, the head lifts, fists clench.
# Death: the core flickers out - sags, knees, falls forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Slam'}
BASE=P(Root=(6,0,0),Waist=(6,0,0),Neck=(-6,0,0),RShoulder=(-10,16,0),RElbow=(-24,0,0),RWrist=(0,0,0),LShoulder=(-10,-16,0),LElbow=(-24,0,0),LWrist=(0,0,0),
       RHip=(-6,8,0),RKnee=(12,0,0),RAnkle=(-6,-8,0),LHip=(-6,-8,0),LKnee=(12,0,0),LAnkle=(-6,8,0))
br=mod(BASE,Waist=(0,0,0),RShoulder=(-14,22,0),LShoulder=(-14,-22,0),Neck=(-10,0,0))
roll=mod(BASE,RShoulder=(-20,30,0),LShoulder=(-4,-10,0),Neck=(-6,0,-16),Waist=(6,0,-10)); roll2=mod(BASE,RShoulder=(-4,10,0),LShoulder=(-20,-30,0),Neck=(-6,0,16),Waist=(6,0,10))
pound=mod(BASE,RShoulder=(-60,0,40),RElbow=(-90,0,0),LShoulder=(-50,0,-40),LElbow=(-90,0,0)); pound2=mod(pound,RShoulder=(-80,0,40),RElbow=(-110,0,0))
IDLE=anim(4.4,True,[(0,BASE),(0.7,br),(1.4,BASE),(1.8,roll),(2.2,roll2),(2.6,BASE),(2.9,pound),(3.05,pound2),(3.15,pound),(3.3,pound2),(3.4,pound),(3.8,BASE),(4.4,BASE)],
          root=[(0,(0,0,-0.05)),(0.7,(0,0,0.05)),(1.4,(0,0,-0.05)),(3.15,(0,0,-0.12)),(3.4,(0,0,-0.12)),(4.4,(0,0,-0.05))],shift={'Neck':0.1,'RShoulder':0.06,'LShoulder':0.1})
T=1.3
L,root=legs(T,hipA=24,hipB=22,kneeLift=46,spread=10,bob=0.22,z0=-0.04)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(8,0,10)),(T*0.5,(8,0,-10)),(T,(8,0,10))],Waist=[(0,(6,6,-8)),(T*0.5,(6,-6,8)),(T,(6,6,-8))],Neck=[(0,(-8,0,8)),(T*0.5,(-8,0,-8)),(T,(-8,0,8))],
      RShoulder=[(0,(24,18,0)),(T*0.5,(-30,18,0)),(T,(24,18,0))],RElbow=[(0,(-20,0,0)),(T*0.5,(-40,0,0)),(T,(-20,0,0))],RWrist=const((0,0,0),T),
      LShoulder=[(0,(-30,-18,0)),(T*0.5,(24,-18,0)),(T,(-30,-18,0))],LElbow=[(0,(-40,0,0)),(T*0.5,(-20,0,0)),(T,(-40,0,0))],LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2,'RShoulder':0.1,'LShoulder':0.1,'Neck':0.1}}
cock=mod(BASE,Root=(0,0,34),Waist=(-4,0,28),RShoulder=(20,70,0),RElbow=(-100,0,0),LShoulder=(-60,-20,0),LElbow=(-70,0,0),Neck=(-6,0,-30))
punch=mod(BASE,Root=(16,0,-30),Waist=(12,0,-26),RShoulder=(-95,10,-20),RElbow=(-10,0,0),LShoulder=(10,-20,0),Neck=(-10,0,24),RHip=(-34,8,0),RKnee=(30,0,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.3,cock),(0.42,punch),(0.55,punch),(0.8,BASE)],root=[(0,(0,0,-0.05)),(0.3,(0,0.3,-0.1)),(0.42,(0,-0.8,-0.15)),(0.55,(0,-0.8,-0.15)),(0.8,(0,0,-0.05))])
lift=mod(BASE,Root=(-10,0,0),Waist=(-16,0,0),Neck=(-20,0,0),RShoulder=(-175,-10,0),RElbow=(-40,0,0),LShoulder=(-175,10,0),LElbow=(-40,0,0),
         RHip=(-10,8,0),RKnee=(20,0,0),LHip=(-10,-8,0),LKnee=(20,0,0))
smash=mod(BASE,Root=(34,0,0),Waist=(30,0,0),Neck=(-30,0,0),RShoulder=(-80,-6,0),RElbow=(0,0,0),LShoulder=(-80,6,0),LElbow=(0,0,0),
          RHip=(-50,8,0),RKnee=(70,0,0),RAnkle=(-20,-8,0),LHip=(-50,-8,0),LKnee=(70,0,0),LAnkle=(-20,8,0))
SLAM=anim(1.2,False,[(0,BASE),(0.45,lift),(0.52,mod(lift,RShoulder=(-180,-10,0),LShoulder=(-180,10,0))),(0.6,smash),(0.85,smash),(1.2,BASE)],
          root=[(0,(0,0,-0.05)),(0.45,(0,0.2,0.1)),(0.6,(0,-0.6,-0.6)),(0.85,(0,-0.6,-0.6)),(1.2,(0,0,-0.05))])
jolt=mod(BASE,Root=(-8,0,6),Waist=(-10,0,0),Neck=(-20,0,10))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,-0.05)),(0.08,(0,0.25,-0.05)),(0.45,(0,0,-0.05))])
crouch=P(Root=(40,0,0),Waist=(30,0,0),Neck=(30,0,0),RShoulder=(-20,20,0),RElbow=(-60,0,0),LShoulder=(-20,-20,0),LElbow=(-60,0,0),
         RHip=(-100,8,0),RKnee=(120,0,0),RAnkle=(-20,-8,0),LHip=(-90,-8,0),LKnee=(124,0,0),LAnkle=(-34,8,0))
clench=mod(BASE,RShoulder=(-60,40,0),RElbow=(-110,0,0),LShoulder=(-60,-40,0),LElbow=(-110,0,0),Neck=(-20,0,0),Waist=(-6,0,0))
SPAWN=anim(2.2,False,[(0,crouch),(0.7,mod(crouch,Root=(30,0,0),Neck=(10,0,0))),(1.2,mod(BASE,Neck=(10,0,0))),(1.45,mod(BASE,Neck=(-14,0,0))),(1.7,clench),(1.9,clench),(2.2,BASE)],
           root=[(0,(0,0,-1.3)),(0.7,(0,0,-0.8)),(1.2,(0,0,-0.05)),(2.2,(0,0,-0.05))])
sag=mod(BASE,Root=(14,0,0),Waist=(20,0,0),Neck=(20,0,0),RShoulder=(0,10,0),LShoulder=(0,-10,0))
knees=P(Root=(10,0,0),Waist=(24,0,0),Neck=(20,0,0),RShoulder=(-10,16,0),RElbow=(-30,0,0),LShoulder=(-10,-16,0),LElbow=(-30,0,0),
        RHip=(-90,8,0),RKnee=(90,0,0),RAnkle=(0,-8,0),LHip=(-90,-8,0),LKnee=(90,0,0),LAnkle=(0,8,0))
face=P(Root=(86,0,0),Waist=(4,0,0),Neck=(-30,0,0),RShoulder=(-170,20,0),RElbow=(-10,0,0),LShoulder=(-170,-20,0),LElbow=(-10,0,0),
       RHip=(4,8,0),RKnee=(10,0,0),RAnkle=(30,-8,0),LHip=(4,-8,0),LKnee=(10,0,0),LAnkle=(30,8,0))
DEATH=anim(2.2,False,[(0,BASE),(0.3,sag),(0.4,BASE),(0.55,sag),(1.1,knees),(1.65,face),(1.75,mod(face,Root=(82,0,0))),(1.88,face),(2.2,face)],
           root=[(0,(0,0,-0.05)),(0.55,(0,0,-0.1)),(1.1,(0,0,-1.25)),(1.65,(0,-1.3,-1.78)),(1.75,(0,-1.3,-1.66)),(1.88,(0,-1.3,-1.78)),(2.2,(0,-1.3,-1.78))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Slam',SLAM,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
