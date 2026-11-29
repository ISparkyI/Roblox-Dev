# Swamp Hydra (World 2, Zone 16 boss) — R15 set. The arms are snake NECKS with heads on the hands, raised in a cobra
# S-curve (shoulder up, elbow + wrist curl forward); the middle head is the real head.
# Idle: the three heads sway out of phase, look around in different directions, hiss (jaws thrust).
# Walk: heavy crawl-step, body rolls, necks bob. Attack: the heads BITE IN TURN - left (0.3), middle (0.45), right (0.6).
# Throw (= ACID BREATH, spray kind): all three heads rear back (0-0.8), then lunge forward and sweep the acid cone for 2 s.
# Spawn: rises from the swamp, necks unfurling. Death: the necks droop one by one, the body slumps forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
def necks(rs=(-165,24,0),re=(40,0,0),rw=(50,0,0),ls=(-165,-24,0),le=(40,0,0),lw=(50,0,0)):
    return dict(RShoulder=rs,RElbow=re,RWrist=rw,LShoulder=ls,LElbow=le,LWrist=lw)
BASE=P(Root=(8,0,0),Waist=(4,0,0),Neck=(-10,0,0),RHip=(-14,10,0),RKnee=(22,0,0),RAnkle=(-8,-10,0),LHip=(-14,-10,0),LKnee=(22,0,0),LAnkle=(-8,10,0),**necks())
s1=mod(BASE,**necks(rs=(-160,34,10),rw=(40,0,20),ls=(-170,-18,0),lw=(60,0,-10)),Neck=(-4,0,18))
s2=mod(BASE,**necks(rs=(-170,18,-10),rw=(60,0,-20),ls=(-158,-34,-10),lw=(40,0,20)),Neck=(-16,0,-18))
hiss=mod(BASE,**necks(re=(30,0,0),rw=(30,0,0),le=(30,0,0),lw=(30,0,0)),Neck=(-26,0,0),Waist=(-6,0,0))
IDLE=anim(4.4,True,[(0,BASE),(1.0,s1),(2.0,s2),(2.6,BASE),(2.9,hiss),(3.1,BASE),(3.3,hiss),(3.6,BASE),(4.4,BASE)])
T=1.2
L,root=legs(T,hipA=26,hipB=20,kneeLift=56,spread=12,bob=0.22,z0=-0.2)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(14,0,10)),(T*0.5,(14,0,-10)),(T,(14,0,10))],Waist=[(0,(6,0,-8)),(T*0.5,(6,0,8)),(T,(6,0,-8))],
      Neck=[(0,(-16,0,-8)),(T*0.25,(-4,0,0)),(T*0.5,(-16,0,8)),(T*0.75,(-4,0,0)),(T,(-16,0,-8))],
      RShoulder=[(0,(-160,24,0)),(T*0.5,(-170,24,0)),(T,(-160,24,0))],RElbow=const((40,0,0),T),RWrist=[(0,(50,0,0)),(T*0.5,(36,0,0)),(T,(50,0,0))],
      LShoulder=[(0,(-170,-24,0)),(T*0.5,(-160,-24,0)),(T,(-170,-24,0))],LElbow=const((40,0,0),T),LWrist=[(0,(36,0,0)),(T*0.5,(50,0,0)),(T,(36,0,0))]),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
coilL=mod(BASE,LShoulder=(-175,-20,0),LElbow=(60,0,0),LWrist=(30,0,0))
biteL=mod(BASE,LShoulder=(-110,-6,0),LElbow=(-4,0,0),LWrist=(10,0,0),Root=(14,0,-8))
biteM=mod(biteL,LShoulder=(-150,-24,0),LElbow=(30,0,0),LWrist=(40,0,0),Neck=(26,0,0),Waist=(14,0,0),Root=(18,0,0))
biteR=mod(biteM,Neck=(-10,0,0),RShoulder=(-110,6,0),RElbow=(-4,0,0),RWrist=(10,0,0),Root=(14,0,8))
ATTACK=anim(0.9,False,[(0,BASE),(0.18,coilL),(0.3,biteL),(0.45,biteM),(0.6,biteR),(0.72,biteR),(0.9,BASE)],
            root=[(0,(0,0,0)),(0.3,(0,-0.4,-0.1)),(0.45,(0,-0.8,-0.2)),(0.6,(0,-0.5,-0.1)),(0.9,(0,0,0))])
rear=mod(BASE,**necks(rs=(-185,30,0),re=(70,0,0),rw=(20,0,0),ls=(-185,-30,0),le=(70,0,0),lw=(20,0,0)),Neck=(-40,0,0),Root=(-10,0,0),Waist=(-12,0,0))
breath=mod(BASE,**necks(rs=(-120,14,0),re=(10,0,0),rw=(20,0,0),ls=(-120,-14,0),le=(10,0,0),lw=(20,0,0)),Neck=(10,0,0),Root=(14,0,0),Waist=(10,0,0))
bl=mod(breath,Root=(14,0,24),Waist=(10,0,12)); br=mod(breath,Root=(14,0,-24),Waist=(10,0,-12))
THROW=anim(3.3,False,[(0,BASE),(0.6,rear),(0.8,rear),(0.9,breath),(1.4,bl),(2.0,br),(2.5,bl),(2.85,breath),(3.3,BASE)],
           root=[(0,(0,0,0)),(0.8,(0,0.4,0)),(0.9,(0,-0.4,-0.1)),(2.85,(0,-0.4,-0.1)),(3.3,(0,0,0))])
jolt=mod(BASE,Root=(-8,0,6),Neck=(-30,0,10),**necks(rs=(-175,40,0),ls=(-175,-40,0)))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.25,0)),(0.45,(0,0,0))])
furl=mod(BASE,**necks(rs=(-60,10,0),re=(-60,0,0),rw=(-40,0,0),ls=(-60,-10,0),le=(-60,0,0),lw=(-40,0,0)),Neck=(30,0,0))
SPAWN=anim(2.2,False,[(0,furl),(0.9,mod(furl,Root=(20,0,0))),(1.5,rear),(1.8,hiss),(2.2,BASE)],root=[(0,(0,0,-4.2)),(0.9,(0,0,-1.8)),(1.5,(0,0,0)),(2.2,(0,0,0))])
d1=mod(BASE,LShoulder=(-40,-20,0),LElbow=(-10,0,0),LWrist=(-20,0,0))
d2=mod(d1,RShoulder=(-40,20,0),RElbow=(-10,0,0),RWrist=(-20,0,0))
d3=mod(d2,Neck=(40,0,0),Root=(20,0,0),Waist=(14,0,0))
slump=P(Root=(70,0,8),Waist=(10,0,0),Neck=(30,0,20),RShoulder=(-160,40,0),RElbow=(-10,0,0),RWrist=(0,0,0),LShoulder=(-150,-40,0),LElbow=(-10,0,0),LWrist=(0,0,0),
        RHip=(-40,14,0),RKnee=(60,0,0),RAnkle=(20,-8,0),LHip=(-40,-14,0),LKnee=(60,0,0),LAnkle=(20,8,0))
DEATH=anim(2.2,False,[(0,BASE),(0.4,d1),(0.8,d2),(1.1,d3),(1.6,slump),(1.72,mod(slump,Root=(66,0,8))),(1.85,slump),(2.2,slump)],
           root=[(0,(0,0,0)),(1.1,(0,0,-0.2)),(1.6,(0,-1.8,-1.4)),(1.72,(0,-1.8,-1.3)),(1.85,(0,-1.8,-1.4)),(2.2,(0,-1.8,-1.4))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
