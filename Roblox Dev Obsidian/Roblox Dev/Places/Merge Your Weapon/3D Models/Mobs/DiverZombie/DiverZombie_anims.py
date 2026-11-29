# Diver Zombie (World 2, Zone 18) — R15 set. Brass helmet, lead boots, pipe wrench (modelled forward through the fist).
# Idle: drifts in place as if underwater - slow bob, arms float up and sink, helmet tilts. Walk: heavy lead-boot plod -
# low feet, each step lands with a stomp. Attack: wrench raised overhead, brought down at 0.45. Spawn: sinks down from
# above and lands with a thud. Death: topples backwards slowly.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(4,0,0),Waist=(2,0,0),Neck=(-4,0,0),RShoulder=(-20,14,0),RElbow=(-30,0,0),RWrist=(0,0,0),LShoulder=(-16,-14,0),LElbow=(-24,0,0),LWrist=(0,0,0),
       RHip=(-6,8,0),RKnee=(10,0,0),RAnkle=(-4,-8,0),LHip=(-6,-8,0),LKnee=(10,0,0),LAnkle=(-4,8,0))
f1=mod(BASE,RShoulder=(-50,40,0),RElbow=(-20,0,0),LShoulder=(-44,-44,0),LElbow=(-16,0,0),Neck=(-10,0,8),Waist=(-2,0,4))
f2=mod(BASE,RShoulder=(-30,30,0),LShoulder=(-60,-36,0),Neck=(2,0,-8),Waist=(4,0,-4))
IDLE=anim(4.4,True,[(0,BASE),(1.1,f1),(2.2,BASE),(3.3,f2),(4.4,BASE)],root=[(0,(0,0,0)),(1.1,(0,0,0)),(4.4,(0,0,0))])
T=1.3
L,root=legs(T,hipA=22,hipB=16,kneeLift=34,spread=8,bob=0.3,z0=-0.06)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(10,0,8)),(T*0.5,(10,0,-8)),(T,(10,0,8))],Waist=[(0,(4,0,-6)),(T*0.5,(4,0,6)),(T,(4,0,-6))],Neck=const((-6,0,0),T),
      RShoulder=[(0,(-10,16,0)),(T*0.5,(-34,16,0)),(T,(-10,16,0))],RElbow=const((-30,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=[(0,(-34,-16,0)),(T*0.5,(-10,-16,0)),(T,(-34,-16,0))],LElbow=const((-24,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
up=mod(BASE,RShoulder=(-170,-6,0),RElbow=(-30,0,0),RWrist=(20,0,0),LShoulder=(-60,-20,0),Root=(-10,0,0),Waist=(-10,0,0),Neck=(-16,0,0))
hit_=mod(BASE,RShoulder=(-64,-10,0),RElbow=(-4,0,0),RWrist=(70,0,0),LShoulder=(-30,-20,0),Root=(22,0,0),Waist=(14,0,0),Neck=(4,0,0),RHip=(-40,8,0),RKnee=(44,0,0))
ATTACK=anim(0.85,False,[(0,BASE),(0.32,up),(0.45,hit_),(0.6,hit_),(0.85,BASE)],root=[(0,(0,0,0)),(0.32,(0,0.3,0.05)),(0.45,(0,-0.8,-0.3)),(0.6,(0,-0.8,-0.3)),(0.85,(0,0,0))])
jolt=mod(BASE,Root=(-8,0,6),Waist=(-6,0,0),Neck=(-20,0,10))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.3,0)),(0.45,(0,0,0))])
land=mod(BASE,Root=(20,0,0),RHip=(-60,8,0),RKnee=(80,0,0),RAnkle=(-20,-8,0),LHip=(-60,-8,0),LKnee=(80,0,0),LAnkle=(-20,8,0),RShoulder=(-50,40,0),LShoulder=(-50,-40,0))
SPAWN=anim(1.9,False,[(0,f1),(0.9,f1),(1.05,land),(1.4,land),(1.9,BASE)],root=[(0,(0,0,5)),(0.5,(0,0,2.5)),(0.9,(0,0,0.2)),(1.05,(0,0,-0.6)),(1.4,(0,0,-0.6)),(1.9,(0,0,0))])
st=mod(BASE,Root=(-12,0,0),Neck=(-30,0,10),RShoulder=(-60,50,0),LShoulder=(-60,-50,0))
back_=P(Root=(-86,0,-6),Waist=(-4,0,0),Neck=(20,0,10),RShoulder=(-160,40,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-150,-40,0),LElbow=(-20,0,0),
        RHip=(-24,10,0),RKnee=(40,0,0),RAnkle=(20,-8,0),LHip=(-10,-10,0),LKnee=(14,0,0),LAnkle=(20,8,0))
DEATH=anim(2.0,False,[(0,BASE),(0.2,st),(0.6,st),(1.5,back_),(1.65,mod(back_,Root=(-82,0,-6))),(1.8,back_),(2.0,back_)],
           root=[(0,(0,0,0)),(0.2,(0,0.3,0)),(0.6,(0,0.6,0)),(1.5,(0,2.4,-1.75)),(1.65,(0,2.4,-1.62)),(1.8,(0,2.4,-1.75)),(2.0,(0,2.4,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
