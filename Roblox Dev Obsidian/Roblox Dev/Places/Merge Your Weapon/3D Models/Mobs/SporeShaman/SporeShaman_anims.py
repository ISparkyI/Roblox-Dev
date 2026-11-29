# Spore Shaman (World 2, Zone 16) — R15 set. Staff (spore pod on top) in the right hand, held upright.
# Idle: mutters - head bobs, shakes the staff in small jolts, the free hand waves in circles over the pod.
# Walk: waddles side to side, leaning on the staff. Throw (= SPORE BURST): lifts the staff high with both hands,
# chants (0-0.7), SLAMS its foot into the ground at ~0.75 - mushrooms burst up under the player. Attack: staff swing at 0.36.
# Spawn: rises from the bog holding the staff aloft. Death: staggers, falls backwards, staff drops.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(10,0,0),Waist=(6,0,0),Neck=(-6,0,0),RShoulder=(-24,14,0),RElbow=(-50,0,0),RWrist=(50,0,0),LShoulder=(-20,-14,0),LElbow=(-30,0,0),LWrist=(0,0,0),
       RHip=(-10,8,0),RKnee=(16,0,0),RAnkle=(-6,-8,0),LHip=(-6,-8,0),LKnee=(12,0,0),LAnkle=(-6,8,0))
m1=mod(BASE,Neck=(4,0,10),RShoulder=(-30,14,0)); m2=mod(BASE,Neck=(-12,0,-10),RShoulder=(-20,14,0))
wave=mod(BASE,LShoulder=(-110,-10,30),LElbow=(-40,0,0),Neck=(-14,0,20)); wave2=mod(wave,LShoulder=(-100,10,40),LElbow=(-60,0,0))
IDLE=anim(4.0,True,[(0,BASE),(0.3,m1),(0.6,m2),(0.9,m1),(1.2,BASE),(1.8,wave),(2.2,wave2),(2.6,wave),(3.0,wave2),(3.5,BASE),(4.0,BASE)])
T=1.0
L,root=legs(T,hipA=26,hipB=20,kneeLift=60,spread=10,bob=0.12,z0=-0.06)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(12,0,10)),(T*0.5,(12,0,-10)),(T,(12,0,10))],Waist=[(0,(6,-10,0)),(T*0.5,(6,10,0)),(T,(6,-10,0))],Neck=[(0,(-8,8,0)),(T*0.5,(-8,-8,0)),(T,(-8,8,0))],
      RShoulder=[(0,(-40,14,0)),(T*0.5,(-20,14,0)),(T,(-40,14,0))],RElbow=const((-50,0,0),T),RWrist=const((50,0,0),T),
      LShoulder=[(0,(-10,-14,0)),(T*0.5,(-30,-14,0)),(T,(-10,-14,0))],LElbow=const((-30,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
raise_=mod(BASE,RShoulder=(-170,10,0),RElbow=(-10,0,0),RWrist=(170,0,0),LShoulder=(-160,-10,0),LElbow=(-20,0,0),Root=(-3,0,0),Waist=(-6,0,0),Neck=(-18,0,0),
           RHip=(-34,8,0),RKnee=(60,0,0),RAnkle=(-16,-8,0))
chant=mod(raise_,RShoulder=(-176,4,0),Neck=(-22,0,10))
slam=mod(BASE,RShoulder=(-70,10,0),RElbow=(-10,0,0),RWrist=(30,0,0),LShoulder=(-60,-10,0),LElbow=(-20,0,0),Root=(14,0,0),Waist=(10,0,0),Neck=(-4,0,0),
         RHip=(-30,8,0),RKnee=(30,0,0),RAnkle=(0,-8,0))
THROW=anim(1.4,False,[(0,BASE),(0.35,raise_),(0.55,chant),(0.68,raise_),(0.76,slam),(1.0,slam),(1.4,BASE)],
           root=[(0,(0,0,0)),(0.35,(0,0.2,0)),(0.68,(0,0.2,0.05)),(0.76,(0,-0.5,-0.3)),(1.0,(0,-0.5,-0.3)),(1.4,(0,0,0))])
wind=mod(BASE,Root=(0,0,30),Waist=(-4,0,30),RShoulder=(-80,60,0),RElbow=(-20,0,0),RWrist=(60,0,0),Neck=(-6,0,-20))
swing=mod(BASE,Root=(16,0,-30),Waist=(12,0,-30),RShoulder=(-80,-20,-40),RElbow=(-10,0,0),RWrist=(80,0,0),Neck=(-10,0,24),RHip=(-24,8,0),RKnee=(24,0,0))
ATTACK=anim(0.65,False,[(0,BASE),(0.22,wind),(0.36,swing),(0.45,swing),(0.65,BASE)],root=[(0,(0,0,0)),(0.22,(0,0.2,0)),(0.36,(0,-0.6,-0.1)),(0.65,(0,0,0))])
jolt=mod(BASE,Root=(-10,0,8),Waist=(-8,0,0),Neck=(-26,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
SPAWN=anim(2.0,False,[(0,raise_),(0.9,chant),(1.3,raise_),(1.6,BASE),(2.0,BASE)],root=[(0,(0,0,-3.6)),(0.9,(0,0,-1.6)),(1.3,(0,0,0)),(2.0,(0,0,0))])
st=mod(BASE,Root=(-12,0,0),Neck=(-30,0,10),RShoulder=(-40,60,0),LShoulder=(-60,-50,0))
back_=P(Root=(-86,0,-6),Waist=(-4,0,0),Neck=(26,0,14),RShoulder=(-20,60,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-160,-40,0),LElbow=(-20,0,0),
        RHip=(-24,10,0),RKnee=(40,0,0),RAnkle=(20,-8,0),LHip=(-10,-10,0),LKnee=(14,0,0),LAnkle=(20,8,0))
DEATH=anim(1.6,False,[(0,BASE),(0.15,st),(0.5,mod(st,Neck=(-20,0,-20))),(1.1,back_),(1.2,mod(back_,Root=(-82,0,-6))),(1.32,back_),(1.6,back_)],
           root=[(0,(0,0,0)),(0.15,(0,0.4,0)),(0.5,(0,0.8,-0.05)),(1.1,(0,2.4,-1.75)),(1.2,(0,2.4,-1.62)),(1.32,(0,2.4,-1.75)),(1.6,(0,2.4,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
