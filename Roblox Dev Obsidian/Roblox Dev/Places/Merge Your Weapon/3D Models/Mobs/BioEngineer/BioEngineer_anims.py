# Bio Engineer (World 2, Zone 20) — R15 set. Syringe gun along the right arm (barrel down from the fist: forearm total -90 =
# forward), tablet in the left hand. Idle: studies the tablet - lifts it, taps the screen with the gun hand's finger, tilts
# the helmet, checks the vial. Walk: careful, upright, deliberate steps, tablet held at chest. Throw (burst kind, dart x3):
# raises the gun and aims (0-0.55), three trigger kicks, tablet arm braced. Attack: tablet slam. Spawn: steps out of a
# decon crouch. Death: drops the tablet, clutches the helmet, falls back.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(2,0,0),Waist=(2,0,0),Neck=(-6,0,0),RShoulder=(-30,10,0),RElbow=(-46,0,0),RWrist=(0,0,0),LShoulder=(-40,-10,0),LElbow=(-70,0,0),LWrist=(0,0,0),
       RHip=(-6,8,0),RKnee=(10,0,0),RAnkle=(-4,-8,0),LHip=(-6,-8,0),LKnee=(10,0,0),LAnkle=(-4,8,0))
read=mod(BASE,LShoulder=(-60,10,0),LElbow=(-80,0,0),Neck=(16,0,-8))
tap=mod(read,RShoulder=(-46,-24,0),RElbow=(-30,0,0)); tap2=mod(tap,RElbow=(-38,0,0))
vial=mod(BASE,RShoulder=(-40,30,0),RElbow=(-80,0,0),Neck=(10,0,-30))
IDLE=anim(5.2,True,[(0,BASE),(0.6,read),(1.0,tap),(1.15,tap2),(1.3,tap),(1.45,tap2),(1.7,read),(2.4,mod(read,Neck=(16,10,10))),(3.0,BASE),(3.6,vial),(4.2,vial),(4.7,BASE),(5.2,BASE)])
T=1.15
L,root=legs(T,hipA=20,hipB=18,kneeLift=44,spread=6,bob=0.1,z0=-0.03)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(4,0,4)),(T*0.5,(4,0,-4)),(T,(4,0,4))],Waist=const((2,0,0),T),Neck=[(0,(-4,6,0)),(T*0.5,(-4,-6,0)),(T,(-4,6,0))],
      RShoulder=[(0,(-20,10,0)),(T*0.5,(-44,10,0)),(T,(-20,10,0))],RElbow=const((-40,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=const((-50,-6,0),T),LElbow=const((-76,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
aim=mod(BASE,Root=(4,0,-12),Waist=(2,0,-10),Neck=(0,0,20),RShoulder=(-84,0,0),RElbow=(-6,0,0),LShoulder=(-30,-20,0),LElbow=(-90,0,0),
        RHip=(-14,10,0),RKnee=(20,0,0),LHip=(0,-12,0))
k=lambda a: mod(a,RShoulder=(-98,0,0),RElbow=(-14,0,0),Root=(-2,0,-12))
THROW=anim(1.6,False,[(0,BASE),(0.3,aim),(0.55,aim),(0.6,k(aim)),(0.72,aim),(0.85,k(aim)),(0.97,aim),(1.1,k(aim)),(1.25,aim),(1.6,BASE)],
           root=[(0,(0,0,0)),(0.3,(0,0,-0.1)),(1.25,(0,0,-0.1)),(1.6,(0,0,0))])
lift=mod(BASE,LShoulder=(-160,-20,0),LElbow=(-40,0,0),Root=(-6,0,8),Neck=(-20,0,0))
slam=mod(BASE,LShoulder=(-60,0,0),LElbow=(-10,0,0),Root=(24,0,-10),Waist=(12,0,-8),RHip=(-30,8,0),RKnee=(30,0,0))
ATTACK=anim(0.7,False,[(0,BASE),(0.22,lift),(0.36,slam),(0.45,slam),(0.7,BASE)],root=[(0,(0,0,0)),(0.22,(0,0.2,0)),(0.36,(0,-0.7,-0.2)),(0.7,(0,0,0))])
jolt=mod(BASE,Root=(-10,0,6),Waist=(-8,0,0),Neck=(-24,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
cr=mod(BASE,Root=(30,0,0),Neck=(-20,0,0),RShoulder=(-50,20,0),LShoulder=(-60,-20,0),RHip=(-80,8,0),RKnee=(100,0,0),RAnkle=(-20,-8,0),LHip=(-80,-8,0),LKnee=(100,0,0),LAnkle=(-20,8,0))
SPAWN=anim(1.8,False,[(0,cr),(0.7,cr),(1.2,read),(1.8,BASE)],root=[(0,(0,0,-1.1)),(0.7,(0,0,-1.1)),(1.2,(0,0,0)),(1.8,(0,0,0))])
clutch=mod(BASE,RShoulder=(-150,-10,0),RElbow=(-110,0,0),LShoulder=(-150,10,0),LElbow=(-110,0,0),Neck=(-30,0,10),Root=(-10,0,0))
back=P(Root=(-84,0,-4),Waist=(-4,0,0),Neck=(20,0,10),RShoulder=(-150,50,0),RElbow=(-10,0,0),RWrist=(0,0,0),LShoulder=(-160,-50,0),LElbow=(-10,0,0),
       RHip=(-20,10,0),RKnee=(30,0,0),RAnkle=(-10,-8,0),LHip=(-10,-10,0),LKnee=(20,0,0),LAnkle=(-10,8,0))
DEATH=anim(1.8,False,[(0,BASE),(0.15,jolt),(0.55,clutch),(0.9,mod(clutch,Root=(-20,0,10))),(1.3,back),(1.42,mod(back,Root=(-80,0,-4))),(1.55,back),(1.8,back)],
           root=[(0,(0,0,0)),(0.15,(0,0.3,0)),(0.9,(0,0.4,-0.1)),(1.3,(0,2.4,-1.6)),(1.42,(0,2.4,-1.48)),(1.55,(0,2.4,-1.6)),(1.8,(0,2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
