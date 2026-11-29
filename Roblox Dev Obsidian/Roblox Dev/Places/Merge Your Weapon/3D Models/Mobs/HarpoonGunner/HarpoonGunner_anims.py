# Harpoon Gunner (World 2, Zone 18) — R15 set. Harpoon gun modelled along the arm (barrel down from the fist):
# total forearm angle -90 = pointing forward. Idle: reloads - left hand pushes a new harpoon into the muzzle, works the
# lever, then rests. Walk: sea-legs - sways side to side like on a rolling deck. Throw (burst kind, 1 harpoon): shoulders
# the gun, holds the aim (red line 0-0.7), FIRES at ~0.72 with a heavy kick back. Attack: gun-butt bash.
# Spawn: climbs up out of the water. Death: falls forward, the gun clatters away.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-6,0,0),RShoulder=(-36,10,0),RElbow=(-40,0,0),RWrist=(0,0,0),LShoulder=(-30,-10,0),LElbow=(-50,0,0),LWrist=(0,0,0),
       RHip=(-8,8,0),RKnee=(14,0,0),RAnkle=(-6,-8,0),LHip=(-6,-8,0),LKnee=(12,0,0),LAnkle=(-6,8,0))
reload=mod(BASE,RShoulder=(-40,0,0),RElbow=(-50,0,0),LShoulder=(-80,30,0),LElbow=(-40,0,0),Neck=(-20,0,-14))
push=mod(reload,LShoulder=(-70,30,0),LElbow=(-20,0,0))
lever=mod(BASE,LShoulder=(-50,10,0),LElbow=(-90,0,0),Neck=(-14,0,-10))
IDLE=anim(4.6,True,[(0,BASE),(0.6,reload),(0.9,push),(1.1,reload),(1.4,push),(1.7,lever),(1.9,mod(lever,LElbow=(-60,0,0))),(2.1,lever),(2.6,BASE),(4.6,BASE)])
T=1.0
L,root=legs(T,hipA=24,hipB=20,kneeLift=50,spread=14,bob=0.12,z0=-0.06)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(8,0,12)),(T*0.5,(8,0,-12)),(T,(8,0,12))],Waist=[(0,(4,-10,0)),(T*0.5,(4,10,0)),(T,(4,-10,0))],Neck=[(0,(-8,10,0)),(T*0.5,(-8,-10,0)),(T,(-8,10,0))],
      RShoulder=const((-40,14,0),T),RElbow=const((-40,0,0),T),RWrist=const((0,0,0),T),
      LShoulder=[(0,(-10,-30,0)),(T*0.5,(-30,-30,0)),(T,(-10,-30,0))],LElbow=const((-40,0,0),T),LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
aim=mod(BASE,Root=(4,0,-14),Waist=(4,0,-12),Neck=(0,0,22),RShoulder=(-86,0,0),RElbow=(-6,0,0),LShoulder=(-90,24,0),LElbow=(-20,0,0),
        RHip=(-16,10,0),RKnee=(24,0,0),LHip=(-2,-14,0),LKnee=(12,0,0))
kick=mod(aim,Root=(-12,0,-14),Waist=(-12,0,-12),RShoulder=(-104,0,0),RElbow=(-16,0,0),LShoulder=(-104,24,0),Neck=(-18,0,22))
THROW=anim(1.5,False,[(0,BASE),(0.25,aim),(0.7,aim),(0.74,kick),(1.0,mod(aim,RShoulder=(-92,0,0))),(1.2,aim),(1.5,BASE)],
           root=[(0,(0,0,0)),(0.25,(0,0,-0.15)),(0.7,(0,0,-0.15)),(0.74,(0,0.6,-0.1)),(1.0,(0,0.3,-0.15)),(1.5,(0,0,0))])
pull=mod(BASE,Root=(-6,0,20),Waist=(-6,0,24),RShoulder=(-30,30,0),RElbow=(-100,0,0),Neck=(-8,0,-10))
jab=mod(BASE,Root=(22,0,-20),Waist=(18,0,-26),RShoulder=(-40,-20,0),RElbow=(-80,0,0),LShoulder=(-80,20,0),Neck=(-14,0,20),RHip=(-30,8,0),RKnee=(30,0,0))
ATTACK=anim(0.6,False,[(0,BASE),(0.22,pull),(0.34,jab),(0.42,jab),(0.6,BASE)],root=[(0,(0,0,0)),(0.22,(0,0.2,0)),(0.34,(0,-0.7,-0.15)),(0.6,(0,0,0))])
jolt=mod(BASE,Root=(-12,0,8),Waist=(-10,0,0),Neck=(-26,0,10))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
climb=mod(BASE,Root=(30,0,0),RShoulder=(-160,20,0),RElbow=(-30,0,0),LShoulder=(-150,-20,0),LElbow=(-40,0,0),Neck=(-30,0,0),
          RHip=(-80,8,0),RKnee=(100,0,0),LHip=(-30,-8,0),LKnee=(60,0,0))
SPAWN=anim(1.8,False,[(0,climb),(0.8,mod(climb,Root=(20,0,0))),(1.3,BASE),(1.8,BASE)],root=[(0,(0,0,-3.4)),(0.8,(0,0,-1.4)),(1.3,(0,0,0)),(1.8,(0,0,0))])
st=mod(BASE,Root=(14,0,0),Neck=(-10,0,10),RShoulder=(-20,50,0),RElbow=(-10,0,0),LShoulder=(-60,-50,0))
face=P(Root=(84,0,4),Waist=(4,0,0),Neck=(-30,0,10),RShoulder=(-60,40,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-150,-30,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(1.6,False,[(0,BASE),(0.15,jolt),(0.5,st),(1.1,face),(1.22,mod(face,Root=(80,0,4))),(1.35,face),(1.6,face)],
           root=[(0,(0,0,0)),(0.15,(0,0.3,0)),(0.5,(0,-0.3,-0.1)),(1.1,(0,-2.4,-1.6)),(1.22,(0,-2.4,-1.48)),(1.35,(0,-2.4,-1.6)),(1.6,(0,-2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
