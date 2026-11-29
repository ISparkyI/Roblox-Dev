# Acid Spitter (World 2, Zone 19) — R15 set. Hunched worker with a huge glowing acid sac belly.
# Idle: the belly gurgles - the body heaves in and out in uneven pulses, head bobs, claws flex. Walk: heavy waddle side to
# side under the belly. Throw (acid kind): arches far back (0-0.5), then lunges the head forward and SPITS at ~0.55.
# Attack: two-claw swipe. Spawn: crawls up out of a pit. Death: clutches the belly and collapses onto it.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(16,0,0),Waist=(4,0,0),Neck=(-20,0,0),RShoulder=(-30,24,0),RElbow=(-50,0,0),RWrist=(0,0,0),LShoulder=(-30,-24,0),LElbow=(-50,0,0),LWrist=(0,0,0),
       RHip=(-16,12,0),RKnee=(26,0,0),RAnkle=(-10,-12,0),LHip=(-16,-12,0),LKnee=(26,0,0),LAnkle=(-10,12,0))
g1=mod(BASE,Waist=(-4,0,0),Neck=(-30,0,6),Root=(12,0,0)); g2=mod(BASE,Waist=(8,0,0),Neck=(-12,0,-6),Root=(18,0,0))
flex=mod(BASE,RElbow=(-80,0,0),LElbow=(-80,0,0))
IDLE=anim(3.2,True,[(0,BASE),(0.3,g1),(0.5,g2),(0.7,g1),(1.2,BASE),(1.8,flex),(2.1,BASE),(2.6,g1),(3.2,BASE)],
          root=[(0,(0,0,-0.15)),(0.3,(0,0,-0.05)),(0.5,(0,0,-0.2)),(0.7,(0,0,-0.08)),(3.2,(0,0,-0.15))])
T=1.1
L,root=legs(T,hipA=22,hipB=18,kneeLift=44,spread=14,bob=0.12,z0=-0.2)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(18,0,14)),(T*0.5,(18,0,-14)),(T,(18,0,14))],Waist=[(0,(4,-12,0)),(T*0.5,(4,12,0)),(T,(4,-12,0))],Neck=[(0,(-24,10,0)),(T*0.5,(-24,-10,0)),(T,(-24,10,0))],
      RShoulder=const((-30,34,0),T),RElbow=const((-50,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=const((-30,-34,0),T),LElbow=const((-50,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
arch=mod(BASE,Root=(-14,0,0),Waist=(-16,0,0),Neck=(-50,0,0),RShoulder=(-10,50,0),LShoulder=(-10,-50,0),RHip=(-6,12,0),LHip=(-20,-12,0),LKnee=(30,0,0))
spit=mod(BASE,Root=(30,0,0),Waist=(20,0,0),Neck=(10,0,0),RShoulder=(-50,30,0),LShoulder=(-50,-30,0),RHip=(-40,12,0),RKnee=(40,0,0))
THROW=anim(1.1,False,[(0,BASE),(0.45,arch),(0.5,mod(arch,Neck=(-56,0,0))),(0.56,spit),(0.75,spit),(1.1,BASE)],
           root=[(0,(0,0,-0.15)),(0.45,(0,0.4,-0.05)),(0.56,(0,-0.5,-0.3)),(0.75,(0,-0.5,-0.3)),(1.1,(0,0,-0.15))])
up=mod(BASE,RShoulder=(-130,40,0),RElbow=(-20,0,0),LShoulder=(-130,-40,0),LElbow=(-20,0,0),Root=(4,0,0),Neck=(-30,0,0))
sw=mod(BASE,RShoulder=(-60,0,0),RElbow=(-10,0,0),LShoulder=(-60,0,0),LElbow=(-10,0,0),Root=(30,0,0),Waist=(14,0,0))
ATTACK=anim(0.65,False,[(0,BASE),(0.24,up),(0.36,sw),(0.45,sw),(0.65,BASE)],root=[(0,(0,0,-0.15)),(0.24,(0,0.2,0)),(0.36,(0,-0.6,-0.3)),(0.65,(0,0,-0.15))])
jolt=mod(BASE,Root=(4,0,8),Waist=(-8,0,0),Neck=(-36,0,10))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,-0.15)),(0.08,(0,0.3,-0.15)),(0.45,(0,0,-0.15))])
crawl=mod(BASE,Root=(60,0,0),RShoulder=(-150,20,0),LShoulder=(-140,-20,0),Neck=(-50,0,0),RHip=(-60,12,0),RKnee=(90,0,0),LHip=(-40,-12,0),LKnee=(80,0,0))
SPAWN=anim(1.8,False,[(0,crawl),(0.8,mod(crawl,Root=(40,0,0))),(1.3,BASE),(1.8,BASE)],root=[(0,(0,0,-3.0)),(0.8,(0,0,-1.2)),(1.3,(0,0,-0.15)),(1.8,(0,0,-0.15))])
clutch=mod(BASE,RShoulder=(-40,-20,0),RElbow=(-90,0,0),LShoulder=(-40,20,0),LElbow=(-90,0,0),Neck=(10,0,0),Root=(24,0,0))
face=P(Root=(70,0,6),Waist=(10,0,0),Neck=(-20,0,20),RShoulder=(-100,40,0),RElbow=(-40,0,0),RWrist=(0,0,0),LShoulder=(-90,-40,0),LElbow=(-40,0,0),
       RHip=(-20,12,0),RKnee=(30,0,0),RAnkle=(20,-8,0),LHip=(-10,-12,0),LKnee=(30,0,0),LAnkle=(20,8,0))
DEATH=anim(1.8,False,[(0,BASE),(0.2,jolt),(0.6,clutch),(1.2,face),(1.32,mod(face,Root=(66,0,6))),(1.45,face),(1.8,face)],
           root=[(0,(0,0,-0.15)),(0.2,(0,0.3,-0.1)),(0.6,(0,0,-0.4)),(1.2,(0,-2.0,-1.3)),(1.32,(0,-2.0,-1.2)),(1.45,(0,-2.0,-1.3)),(1.8,(0,-2.0,-1.3))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
