# Hive Drone (World 2, Zone 19) — R15 set. Winged insect soldier with a stinger abdomen (part of the torso).
# Idle: hovers on the spot - quick tiny bobs, claws twitch, head jerks in insect tilts. Walk: LOW FLIGHT - feet off the
# ground, legs dangling, body tipped forward, fast bobbing. Attack: rears up, then DIVES forward with the stinger at 0.36.
# Spawn: drops in from above and settles. Death: spins and crashes down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Attack','Hit'}
BASE=P(Root=(10,0,0),Waist=(6,0,0),Neck=(-8,0,0),RShoulder=(-40,20,0),RElbow=(-60,0,0),RWrist=(-20,0,0),LShoulder=(-40,-20,0),LElbow=(-60,0,0),LWrist=(-20,0,0),
       RHip=(-30,8,0),RKnee=(50,0,0),RAnkle=(20,-8,0),LHip=(-24,-8,0),LKnee=(44,0,0),LAnkle=(20,8,0))
t1=mod(BASE,Neck=(-8,0,24),RElbow=(-74,0,0)); t2=mod(BASE,Neck=(-14,-20,-10),LElbow=(-74,0,0))
hov=[(0,(0,0,0.55)),(0.15,(0,0,0.7)),(0.3,(0,0,0.55)),(0.45,(0,0,0.7)),(0.6,(0,0,0.55))]
IDLE=anim(2.4,True,[(0,BASE),(0.5,t1),(0.65,t1),(0.8,BASE),(1.4,t2),(1.55,t2),(1.7,BASE),(2.4,BASE)],
          root=[(t+k*0.6,(0,0,z)) for k in range(4) for (t,(_,_,z)) in hov[:-1]]+[(2.4,(0,0,0.55))])
T=0.6
fly=mod(BASE,Root=(34,0,0),Waist=(10,0,0),Neck=(-30,0,0),RShoulder=(-20,30,0),LShoulder=(-20,-30,0),RHip=(-10,8,0),RKnee=(60,0,0),LHip=(0,-8,0),LKnee=(50,0,0))
fly2=mod(fly,RHip=(0,8,0),RKnee=(50,0,0),LHip=(-10,-8,0),LKnee=(60,0,0),RShoulder=(-30,30,0),LShoulder=(-30,-30,0))
WALK=anim(T,True,[(0,fly),(T*0.5,fly2),(T,fly)],root=[(0,(0,0,0.7)),(T*0.25,(0,0,0.9)),(T*0.5,(0,0,0.7)),(T*0.75,(0,0,0.9)),(T,(0,0,0.7))])
rear=mod(BASE,Root=(-20,0,0),Waist=(-10,0,0),Neck=(-30,0,0),RShoulder=(-140,40,0),RElbow=(-30,0,0),LShoulder=(-140,-40,0),LElbow=(-30,0,0))
dive=mod(BASE,Root=(50,0,0),Waist=(20,0,0),Neck=(-40,0,0),RShoulder=(-110,10,0),RElbow=(-10,0,0),LShoulder=(-110,-10,0),LElbow=(-10,0,0),
         RHip=(10,8,0),RKnee=(30,0,0),LHip=(20,-8,0),LKnee=(30,0,0))
ATTACK=anim(0.7,False,[(0,BASE),(0.22,rear),(0.36,dive),(0.48,dive),(0.7,BASE)],root=[(0,(0,0,0)),(0.22,(0,0.4,0.4)),(0.36,(0,-1.4,-0.2)),(0.48,(0,-1.4,-0.2)),(0.7,(0,0,0))])
jolt=mod(BASE,Root=(-14,0,10),Neck=(-30,0,14),RShoulder=(-80,50,0),LShoulder=(-80,-50,0))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.4,0)),(0.4,(0,0,0))])
SPAWN=anim(1.6,False,[(0,fly),(0.8,fly2),(1.2,BASE),(1.6,BASE)],root=[(0,(0,0,6)),(0.8,(0,0,1.6)),(1.2,(0,0,0.55)),(1.6,(0,0,0.55))])
spin=mod(BASE,Root=(-30,0,120),Neck=(20,0,0),RShoulder=(-160,60,0),LShoulder=(-160,-60,0))
back_=P(Root=(-86,0,40),Waist=(-4,0,0),Neck=(26,0,14),RShoulder=(-150,50,0),RElbow=(-60,0,0),RWrist=(0,0,0),LShoulder=(-140,-50,0),LElbow=(-60,0,0),
        RHip=(-60,10,0),RKnee=(90,0,0),RAnkle=(20,-8,0),LHip=(-50,-10,0),LKnee=(80,0,0),LAnkle=(20,8,0))
DEATH=anim(1.4,False,[(0,BASE),(0.15,jolt),(0.6,spin),(1.0,back_),(1.1,mod(back_,Root=(-82,0,40))),(1.2,back_),(1.4,back_)],
           root=[(0,(0,0,0.55)),(0.15,(0,0.3,0.8)),(0.6,(0,1.0,1.0)),(1.0,(0,2.2,-1.75)),(1.1,(0,2.2,-1.62)),(1.2,(0,2.2,-1.75)),(1.4,(0,2.2,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
