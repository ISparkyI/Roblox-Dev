# Swamp Zombie (World 2, Zone 16) — R15 set. Bog-soaked, heavy and slimy.
# Idle: slumped, sways, head lolls and twitches, shakes slime off the right hand. Walk: wading through mud - knees lifted
# high, slow heavy plants, arms hanging forward. Attack: both arms reach out and GRAB/clamp together at 0.42, pulling in.
# Spawn: rises out of the bog. Death: buckles and sinks forward into the mud.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(14,0,0),Waist=(10,0,4),Neck=(-4,0,-10),RShoulder=(-30,10,0),RElbow=(-20,0,0),RWrist=(10,0,0),LShoulder=(-24,-10,0),LElbow=(-24,0,0),LWrist=(10,0,0),
       RHip=(-12,8,0),RKnee=(20,0,0),RAnkle=(-8,-8,0),LHip=(-8,-8,0),LKnee=(16,0,0),LAnkle=(-8,8,0))
loll=mod(BASE,Neck=(10,0,20),Waist=(10,0,-6)); shake=mod(BASE,RShoulder=(-46,30,0),RElbow=(-60,0,0),RWrist=(30,0,0)); shake2=mod(shake,RWrist=(-20,0,0),RElbow=(-50,0,0))
IDLE=anim(4.2,True,[(0,BASE),(0.8,loll),(1.3,mod(loll,Neck=(14,0,26))),(1.6,BASE),(2.3,shake),(2.45,shake2),(2.6,shake),(2.75,shake2),(2.9,shake),(3.4,BASE),(4.2,BASE)])
T=1.4
L,root=legs(T,hipA=40,hipB=18,kneeLift=90,spread=8,bob=0.28,z0=-0.25)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(20,0,8)),(T*0.5,(20,0,-8)),(T,(20,0,8))],Waist=[(0,(8,0,-8)),(T*0.5,(8,0,8)),(T,(8,0,-8))],Neck=[(0,(-14,0,10)),(T*0.5,(-14,0,-10)),(T,(-14,0,10))],
      RShoulder=[(0,(-60,10,0)),(T*0.5,(-40,10,0)),(T,(-60,10,0))],RElbow=const((-20,0,0),T),RWrist=const((10,0,0),T),
      LShoulder=[(0,(-40,-10,0)),(T*0.5,(-60,-10,0)),(T,(-40,-10,0))],LElbow=const((-20,0,0),T),LWrist=const((10,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
reach=mod(BASE,RShoulder=(-100,50,0),RElbow=(-10,0,0),LShoulder=(-100,-50,0),LElbow=(-10,0,0),Root=(-6,0,0),Waist=(-6,0,0),Neck=(-20,0,0))
grab=mod(BASE,RShoulder=(-90,-10,0),RElbow=(-30,0,0),LShoulder=(-90,10,0),LElbow=(-30,0,0),Root=(24,0,0),Waist=(16,0,0),Neck=(-10,0,0),RHip=(-34,8,0),RKnee=(36,0,0))
pull=mod(grab,Root=(6,0,0),RShoulder=(-60,-10,0),LShoulder=(-60,10,0),RElbow=(-70,0,0),LElbow=(-70,0,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.28,reach),(0.42,grab),(0.56,pull),(0.8,BASE)],root=[(0,(0,0,0)),(0.28,(0,0.2,0)),(0.42,(0,-0.8,-0.15)),(0.56,(0,-0.3,-0.1)),(0.8,(0,0,0))])
jolt=mod(BASE,Root=(-6,0,8),Waist=(-8,0,0),Neck=(-24,0,14))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.3,0)),(0.45,(0,0,0))])
up=mod(BASE,RShoulder=(-170,20,0),RElbow=(-20,0,0),LShoulder=(-150,-20,0),LElbow=(-30,0,0),Neck=(-40,0,0),Root=(0,0,0))
SPAWN=anim(2.0,False,[(0,up),(0.7,mod(up,Neck=(-20,0,10))),(1.2,mod(BASE,Root=(30,0,0),RShoulder=(-80,30,0),LShoulder=(-80,-30,0))),(1.6,BASE),(2.0,BASE)],
            root=[(0,(0,0,-3.6)),(0.7,(0,0,-2.4)),(1.2,(0,0,-0.6)),(1.6,(0,0,0)),(2.0,(0,0,0))])
kneel=mod(BASE,Root=(30,0,6),RHip=(-80,8,0),RKnee=(100,0,0),LHip=(-70,-8,0),LKnee=(110,0,0),Neck=(-10,0,20),RShoulder=(-60,40,0),LShoulder=(-50,-30,0))
face=P(Root=(84,0,6),Waist=(4,0,0),Neck=(-30,0,20),RShoulder=(-150,40,0),RElbow=(-20,0,0),LShoulder=(-30,-30,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(2.2,False,[(0,BASE),(0.2,jolt),(0.7,kneel),(1.3,face),(1.42,mod(face,Root=(80,0,6))),(1.55,face),(2.2,face)],
           root=[(0,(0,0,0)),(0.2,(0,0.3,0)),(0.7,(0,0,-0.9)),(1.3,(0,-2.2,-1.6)),(1.42,(0,-2.2,-1.5)),(1.55,(0,-2.2,-1.6)),(2.2,(0,-2.2,-2.3))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
