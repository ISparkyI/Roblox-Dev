# Hive Queen (World 2, Zone 19 boss) — R15 set. Scythe forearms, a folded upper pair of arms (part of the torso), crown crest,
# egg-laying abdomen behind. Idle: breathes slowly, scythes held half-raised, head tilts regally. Walk: stately slow stride,
# chin up. Attack: SCYTHE strikes in turn - right (0.3), left (0.45) - with a shriek (head thrown up). Throw (= EGG BARRAGE,
# eruption kind): spreads the scythes and screeches skyward (0-0.75), then bows forward hard so the abdomen flings the
# eggs over her. Spawn: unfolds from a crouch. Death: shrieks, staggers, collapses forward.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(4,0,0),Waist=(2,0,0),Neck=(-10,0,0),RShoulder=(-50,20,0),RElbow=(-70,0,0),RWrist=(20,0,0),LShoulder=(-50,-20,0),LElbow=(-70,0,0),LWrist=(20,0,0),
       RHip=(-8,8,0),RKnee=(14,0,0),RAnkle=(-6,-8,0),LHip=(-8,-8,0),LKnee=(14,0,0),LAnkle=(-6,8,0))
br=mod(BASE,Waist=(-4,0,0),Neck=(-16,0,0)); tl=mod(BASE,Neck=(-10,14,16)); tr=mod(BASE,Neck=(-10,-14,-16))
IDLE=anim(5.0,True,[(0,BASE),(1.0,br),(2.0,BASE),(2.8,tl),(3.6,tr),(4.3,BASE),(5.0,BASE)])
T=1.2
L,root=legs(T,hipA=24,hipB=20,kneeLift=50,spread=6,bob=0.12,z0=-0.04)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(2,0,6)),(T*0.5,(2,0,-6)),(T,(2,0,6))],Waist=[(0,(0,0,-6)),(T*0.5,(0,0,6)),(T,(0,0,-6))],Neck=const((-18,0,0),T),
      RShoulder=[(0,(-40,20,0)),(T*0.5,(-60,20,0)),(T,(-40,20,0))],RElbow=const((-70,0,0),T),RWrist=const((20,0,0),T),
      LShoulder=[(0,(-60,-20,0)),(T*0.5,(-40,-20,0)),(T,(-60,-20,0))],LElbow=const((-70,0,0),T),LWrist=const((20,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
rU=mod(BASE,RShoulder=(-160,30,0),RElbow=(-40,0,0),Neck=(-30,0,10),Root=(-6,0,0))
rS=mod(BASE,RShoulder=(-60,-10,0),RElbow=(-10,0,0),RWrist=(40,0,0),LShoulder=(-150,-30,0),LElbow=(-40,0,0),Root=(18,0,-14),Waist=(10,0,-10),Neck=(-10,0,-10))
lS=mod(rS,LShoulder=(-60,10,0),LElbow=(-10,0,0),LWrist=(40,0,0),RShoulder=(-80,20,0),RElbow=(-60,0,0),Root=(18,0,14),Waist=(10,0,10),Neck=(-40,0,10))
ATTACK=anim(0.95,False,[(0,BASE),(0.18,rU),(0.3,rS),(0.45,lS),(0.6,mod(lS,Neck=(-50,0,0))),(0.95,BASE)],
            root=[(0,(0,0,0)),(0.18,(0,0.2,0)),(0.3,(0,-0.6,-0.1)),(0.45,(0,-0.9,-0.15)),(0.95,(0,0,0))])
scr=mod(BASE,RShoulder=(-110,70,0),RElbow=(-20,0,0),LShoulder=(-110,-70,0),LElbow=(-20,0,0),Neck=(-50,0,0),Waist=(-12,0,0),Root=(-8,0,0))
bow=mod(BASE,Root=(30,0,0),Waist=(20,0,0),Neck=(10,0,0),RShoulder=(-30,50,0),LShoulder=(-30,-50,0),RHip=(-40,8,0),RKnee=(50,0,0),LHip=(-30,-8,0),LKnee=(40,0,0))
THROW=anim(1.8,False,[(0,BASE),(0.35,scr),(0.55,mod(scr,Neck=(-56,0,6))),(0.72,scr),(0.85,bow),(1.3,bow),(1.8,BASE)],
           root=[(0,(0,0,0)),(0.35,(0,0.2,0.1)),(0.72,(0,0.2,0.1)),(0.85,(0,-0.4,-0.4)),(1.3,(0,-0.4,-0.4)),(1.8,(0,0,0))])
jolt=mod(BASE,Root=(-8,0,6),Waist=(-6,0,0),Neck=(-30,0,10))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.3,0)),(0.45,(0,0,0))])
crouch=mod(BASE,Root=(40,0,0),Neck=(-30,0,0),RShoulder=(-20,10,0),RElbow=(-120,0,0),LShoulder=(-20,-10,0),LElbow=(-120,0,0),
           RHip=(-90,8,0),RKnee=(110,0,0),RAnkle=(-20,-8,0),LHip=(-90,-8,0),LKnee=(110,0,0),LAnkle=(-20,8,0))
SPAWN=anim(2.2,False,[(0,crouch),(0.9,crouch),(1.5,scr),(1.8,scr),(2.2,BASE)],root=[(0,(0,0,-1.3)),(0.9,(0,0,-1.3)),(1.5,(0,0,0)),(2.2,(0,0,0))])
face=P(Root=(84,0,4),Waist=(4,0,0),Neck=(-30,0,10),RShoulder=(-150,40,0),RElbow=(-20,0,0),RWrist=(0,0,0),LShoulder=(-140,-40,0),LElbow=(-20,0,0),
       RHip=(0,10,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(6,-10,0),LKnee=(20,0,0),LAnkle=(20,8,0))
DEATH=anim(2.2,False,[(0,BASE),(0.3,scr),(0.7,jolt),(1.0,mod(jolt,Root=(20,0,10))),(1.6,face),(1.72,mod(face,Root=(80,0,4))),(1.85,face),(2.2,face)],
           root=[(0,(0,0,0)),(0.3,(0,0.2,0.1)),(1.0,(0,-0.3,-0.2)),(1.6,(0,-2.4,-1.6)),(1.72,(0,-2.4,-1.48)),(1.85,(0,-2.4,-1.6)),(2.2,(0,-2.4,-1.6))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
