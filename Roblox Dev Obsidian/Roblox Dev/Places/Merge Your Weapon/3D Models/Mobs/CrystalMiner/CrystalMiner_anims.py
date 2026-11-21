# Crystal Miner (World 2, Zone 14) — R15 set. Tired zombie miner, amethyst growing out of him, PICKAXE in the right hand
# (handle straight forward out of the fist, pick head vertical).
# Idle: rests the pick on the ground, scratches the crystal on his shoulder, wipes the brow, idle tap-tap of the pick.
# Walk: plodding with the pickaxe swinging low, head down. Attack: big OVERHEAD pick strike at 0.48.
# Spawn: hacks his way out of the crystal floor. Death: the crystals take over - stiffens, cracks, falls forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(8,0,0),Waist=(8,0,0),Neck=(-10,0,0),RShoulder=(-14,10,0),RElbow=(-30,0,0),RWrist=(40,0,0),
       LShoulder=(-4,-10,0),LElbow=(-20,0,0),LWrist=(0,0,0),RHip=(-4,6,0),RKnee=(10,0,0),RAnkle=(-6,-6,0),LHip=(0,-6,0),LKnee=(8,0,0),LAnkle=(-8,6,0))
rest=mod(BASE,RShoulder=(-10,10,0),RElbow=(-10,0,0),RWrist=(70,0,0),Waist=(14,0,0))
scratch=mod(BASE,LShoulder=(-110,10,-60),LElbow=(-120,0,0),Neck=(-6,0,30))
scratch2=mod(scratch,LElbow=(-110,0,0))
wipe=mod(BASE,LShoulder=(-120,-10,-30),LElbow=(-130,0,0),Neck=(-20,0,0),Waist=(0,0,0))
tap=mod(BASE,RShoulder=(-30,10,0),RElbow=(-50,0,0),RWrist=(60,0,0)); tap2=mod(tap,RShoulder=(-18,10,0),RWrist=(80,0,0))
IDLE=anim(3.8,True,[(0,BASE),(0.4,rest),(0.9,rest),(1.15,scratch),(1.25,scratch2),(1.35,scratch),(1.45,scratch2),(1.55,scratch),(1.8,BASE),(2.1,wipe),(2.4,wipe),(2.65,BASE),
                    (2.9,tap),(3.05,tap2),(3.2,tap),(3.35,tap2),(3.6,BASE),(3.8,BASE)],root=[(0,(0,0,-0.04)),(3.8,(0,0,-0.04))],shift={'Neck':0.05})
T=1.0
L,root=legs(T,hipA=26,hipB=22,kneeLift=60,spread=6,bob=0.2,z0=-0.06)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(12,0,6)),(T*0.5,(12,0,-6)),(T,(12,0,6))],Waist=[(0,(10,0,-6)),(T*0.5,(10,0,6)),(T,(10,0,-6))],
      Neck=[(0,(-4,0,0)),(T*0.25,(2,0,0)),(T*0.5,(-4,0,0)),(T*0.75,(2,0,0)),(T,(-4,0,0))],
      RShoulder=[(0,(10,10,0)),(T*0.5,(-30,10,0)),(T,(10,10,0))],RElbow=[(0,(-20,0,0)),(T*0.5,(-40,0,0)),(T,(-20,0,0))],RWrist=[(0,(50,0,0)),(T*0.5,(30,0,0)),(T,(50,0,0))],
      LShoulder=[(0,(-24,-10,0)),(T*0.5,(16,-10,0)),(T,(-24,-10,0))],LElbow=[(0,(-30,0,0)),(T*0.5,(-14,0,0)),(T,(-30,0,0))],LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2,'RShoulder':0.06,'RWrist':0.1}}
up=P(Root=(-6,0,0),Waist=(-14,0,0),Neck=(-20,0,0),RShoulder=(-175,0,0),RElbow=(-70,0,0),RWrist=(20,0,0),LShoulder=(-120,-10,0),LElbow=(-60,0,0),
     RHip=(-14,6,0),RKnee=(20,0,0),RAnkle=(-6,-6,0),LHip=(6,-6,0),LKnee=(16,0,0),LAnkle=(-20,6,0))
down=P(Root=(26,0,0),Waist=(22,0,0),Neck=(-30,0,0),RShoulder=(-60,0,0),RElbow=(-10,0,0),RWrist=(40,0,0),LShoulder=(-40,-10,0),LElbow=(-20,0,0),
       RHip=(-40,6,0),RKnee=(40,0,0),RAnkle=(4,-6,0),LHip=(10,-6,0),LKnee=(30,0,0),LAnkle=(-30,6,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.36,up),(0.48,down),(0.58,mod(down,Root=(28,0,0))),(0.8,BASE)],root=[(0,(0,0,-0.04)),(0.36,(0,0.2,0)),(0.48,(0,-0.5,-0.3)),(0.58,(0,-0.5,-0.32)),(0.8,(0,0,-0.04))])
jolt=mod(BASE,Root=(-10,0,8),Waist=(-12,0,0),Neck=(-30,0,10),LShoulder=(-30,-30,0))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,-0.04)),(0.06,(0,0.3,-0.04)),(0.4,(0,0,-0.04))])
low=P(Root=(40,0,0),Waist=(30,0,0),Neck=(-30,0,0),RShoulder=(-100,10,0),RElbow=(-40,0,0),RWrist=(40,0,0),LShoulder=(-40,-10,0),LElbow=(-60,0,0),
      RHip=(-100,6,0),RKnee=(120,0,0),RAnkle=(-20,-6,0),LHip=(-90,-6,0),LKnee=(124,0,0),LAnkle=(-34,6,0))
hack=mod(low,RShoulder=(-160,10,0),RElbow=(-60,0,0)); hack2=mod(low,RShoulder=(-40,10,0),RElbow=(-10,0,0))
SPAWN=anim(1.9,False,[(0,low),(0.25,hack),(0.4,hack2),(0.65,hack),(0.8,hack2),(1.2,BASE),(1.4,mod(BASE,Neck=(-20,0,30))),(1.6,mod(BASE,Neck=(-20,0,-30))),(1.9,BASE)],
           root=[(0,(0,0,-1.3)),(0.8,(0,0,-0.9)),(1.2,(0,0,-0.04)),(1.9,(0,0,-0.04))])
stiff=P(Root=(4,0,0),Waist=(-6,0,0),Neck=(-30,0,0),RShoulder=(-30,30,0),RElbow=(-10,0,0),RWrist=(40,0,0),LShoulder=(-30,-30,0),LElbow=(-10,0,0),
        RHip=(-4,6,0),RKnee=(4,0,0),RAnkle=(0,-6,0),LHip=(-4,-6,0),LKnee=(4,0,0),LAnkle=(0,6,0))
crack=mod(stiff,Neck=(-20,10,20),Waist=(0,6,10)); crack2=mod(stiff,Neck=(-36,-10,-20),Waist=(-8,-6,-10))
face=P(Root=(86,0,0),Waist=(4,0,0),Neck=(-40,0,20),RShoulder=(-170,20,0),RElbow=(-10,0,0),RWrist=(40,0,0),LShoulder=(-20,-10,0),LElbow=(-10,0,0),
       RHip=(4,6,0),RKnee=(10,0,0),RAnkle=(30,-6,0),LHip=(4,-6,0),LKnee=(10,0,0),LAnkle=(30,6,0))
DEATH=anim(1.7,False,[(0,BASE),(0.25,stiff),(0.35,crack),(0.45,stiff),(0.55,crack2),(0.7,stiff),(1.2,face),(1.3,mod(face,Root=(82,0,0))),(1.42,face),(1.7,face)],
           root=[(0,(0,0,-0.04)),(0.7,(0,0,0.02)),(1.2,(0,-1.4,-1.78)),(1.3,(0,-1.4,-1.66)),(1.42,(0,-1.4,-1.78)),(1.7,(0,-1.4,-1.78))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
