# Spitter Alien (World 2, Zone 13) — R15 set. Tall thin alien, stilted and swaying; the ACID SAC on the throat swells.
# Idle: sways like a reed, the head tilts with curiosity (bird-like snaps), throat pulses (head bobs forward), claws flex.
# Walk: long stilted steps, knees high, arms dangling loose. Throw (spit, kind "acid"): head back, chest out, SPITS forward
# at 0.55. Attack: claw swipe. Spawn: unfolds upward. Death: chokes on the acid, folds, face down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(4,0,0),Waist=(6,0,0),Neck=(-10,0,0),
       RShoulder=(-4,10,0),RElbow=(-18,0,0),RWrist=(10,0,0),LShoulder=(-4,-10,0),LElbow=(-18,0,0),LWrist=(10,0,0),
       RHip=(-2,4,0),RKnee=(6,0,0),RAnkle=(-4,-4,0),LHip=(-2,-4,0),LKnee=(6,0,0),LAnkle=(-4,4,0))
tilt1=mod(BASE,Neck=(-10,24,20)); tilt2=mod(BASE,Neck=(-10,-24,-20))
pulse=mod(BASE,Neck=(6,0,0),Waist=(10,0,0)); flex=mod(BASE,RWrist=(40,0,0),LWrist=(40,0,0),RElbow=(-40,0,0),LElbow=(-40,0,0))
IDLE=anim(3.6,True,[(0,BASE),(0.4,mod(BASE,Root=(4,0,8),Waist=(6,6,0))),(0.8,mod(BASE,Root=(4,0,-8),Waist=(6,-6,0))),(1.2,BASE),
                    (1.3,tilt1),(1.6,tilt1),(1.65,tilt2),(1.95,tilt2),(2.0,BASE),(2.3,pulse),(2.45,BASE),(2.6,pulse),(2.75,BASE),(3.0,flex),(3.3,BASE),(3.6,BASE)],
          root=[(0,(0,0,0)),(3.6,(0,0,0))],shift={'Neck':0.05})
T=1.0
L,root=legs(T,hipA=36,hipB=26,kneeLift=84,spread=4,bob=0.2,z0=0)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(6,0,6)),(T*0.5,(6,0,-6)),(T,(6,0,6))],Waist=[(0,(6,0,-6)),(T*0.5,(6,0,6)),(T,(6,0,-6))],
      Neck=[(0,(-14,0,0)),(T*0.25,(-6,0,0)),(T*0.5,(-14,0,0)),(T*0.75,(-6,0,0)),(T,(-14,0,0))],
      RShoulder=[(0,(16,12,0)),(T*0.5,(-20,12,0)),(T,(16,12,0))],RElbow=[(0,(-10,0,0)),(T*0.5,(-30,0,0)),(T,(-10,0,0))],RWrist=const((10,0,0),T),
      LShoulder=[(0,(-20,-12,0)),(T*0.5,(16,-12,0)),(T,(-20,-12,0))],LElbow=[(0,(-30,0,0)),(T*0.5,(-10,0,0)),(T,(-30,0,0))],LWrist=const((10,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2,'RShoulder':0.08,'LShoulder':0.08,'RElbow':0.1,'LElbow':0.1}}
back=mod(BASE,Root=(-6,0,0),Waist=(-20,0,0),Neck=(-40,0,0),RShoulder=(10,30,0),LShoulder=(10,-30,0))
spit=mod(BASE,Root=(14,0,0),Waist=(20,0,0),Neck=(10,0,0),RShoulder=(-30,30,0),LShoulder=(-30,-30,0),RHip=(-20,4,0),RKnee=(20,0,0))
THROW=anim(1.1,False,[(0,BASE),(0.3,back),(0.45,mod(back,Neck=(-48,0,0))),(0.55,spit),(0.75,spit),(1.1,BASE)],root=[(0,(0,0,0)),(0.55,(0,-0.3,-0.1)),(1.1,(0,0,0))])
cock=mod(BASE,Root=(4,0,-20),Waist=(4,0,-20),RShoulder=(-60,60,0),RElbow=(-30,0,0))
swipe=mod(BASE,Root=(14,0,26),Waist=(12,0,22),RShoulder=(-80,0,-60),RElbow=(-10,0,0),Neck=(-14,0,-20))
ATTACK=anim(0.55,False,[(0,BASE),(0.2,cock),(0.32,swipe),(0.4,swipe),(0.55,BASE)],root=[(0,(0,0,0)),(0.32,(0,-0.5,-0.1)),(0.55,(0,0,0))])
jolt=mod(BASE,Root=(-10,0,8),Waist=(-12,0,0),Neck=(-30,10,10),RShoulder=(-30,30,0),LShoulder=(-30,-30,0))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
fold=P(Root=(50,0,0),Waist=(40,0,0),Neck=(-20,0,0),RShoulder=(-20,10,0),RElbow=(-90,0,0),LShoulder=(-20,-10,0),LElbow=(-90,0,0),
       RHip=(-100,4,0),RKnee=(120,0,0),RAnkle=(-20,-4,0),LHip=(-90,-4,0),LKnee=(124,0,0),LAnkle=(-34,4,0))
SPAWN=anim(1.8,False,[(0,fold),(0.6,mod(fold,Root=(30,0,0),Waist=(20,0,0))),(1.1,mod(BASE,RShoulder=(-60,40,0),LShoulder=(-60,-40,0),Neck=(-40,0,0))),(1.4,tilt1),(1.8,BASE)],
           root=[(0,(0,0,-1.3)),(0.6,(0,0,-0.8)),(1.1,(0,0,0)),(1.8,(0,0,0))])
choke=mod(BASE,RShoulder=(-80,0,40),RElbow=(-110,0,0),LShoulder=(-80,0,-40),LElbow=(-110,0,0),Neck=(-30,0,0),Waist=(-6,0,0))
knees=P(Root=(10,0,0),Waist=(30,0,0),Neck=(10,0,0),RShoulder=(-10,10,0),RElbow=(-30,0,0),LShoulder=(-10,-10,0),LElbow=(-30,0,0),
        RHip=(-90,4,0),RKnee=(90,0,0),RAnkle=(0,-4,0),LHip=(-90,-4,0),LKnee=(90,0,0),LAnkle=(0,4,0))
face=P(Root=(86,0,0),Waist=(4,0,0),Neck=(-40,0,20),RShoulder=(-170,20,0),RElbow=(-10,0,0),LShoulder=(-20,-10,0),LElbow=(-10,0,0),
       RHip=(4,6,0),RKnee=(10,0,0),RAnkle=(30,-6,0),LHip=(4,-6,0),LKnee=(10,0,0),LAnkle=(30,6,0))
DEATH=anim(1.8,False,[(0,BASE),(0.2,choke),(0.35,mod(choke,Neck=(-20,10,0))),(0.5,choke),(0.9,knees),(1.35,face),(1.45,mod(face,Root=(82,0,0))),(1.57,face),(1.8,face)],
           root=[(0,(0,0,0)),(0.5,(0,0,0)),(0.9,(0,0,-1.25)),(1.35,(0,-1.3,-1.78)),(1.45,(0,-1.3,-1.66)),(1.57,(0,-1.3,-1.78)),(1.8,(0,-1.3,-1.78))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
