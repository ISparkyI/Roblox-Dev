# Cyber Punk (World 2, Zone 12) — R15 set. Punk swagger, CYBER RIGHT ARM.
# Idle: head-bangs to music only he hears, rolls the shoulders, clenches the cyber fist (wrist whirrs round), sneers aside.
# Walk: cocky swagger - big shoulder roll, torso twist, bouncy steps, cyber arm swinging heavy.
# Attack: cocks the cyber arm far back, BIG HOOK across at 0.32 with a hop in. Spawn: pops up, cracks the neck, punches
# fist into palm. Death: knocked back, staggers, falls on the back.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
BASE=P(Root=(4,0,0),Waist=(4,0,0),Neck=(-8,0,0),
       RShoulder=(-8,10,0),RElbow=(-24,0,0),RWrist=(0,0,0),LShoulder=(-6,-10,0),LElbow=(-20,0,0),LWrist=(0,0,0),
       RHip=(-4,6,0),RKnee=(8,0,0),RAnkle=(-4,-6,0),LHip=(0,-8,0),LKnee=(6,0,0),LAnkle=(-6,8,0))
# ---------------- IDLE 3.6 s ----------------
nod_d=mod(BASE,Neck=(18,0,0),Waist=(10,0,0)); nod_u=mod(BASE,Neck=(-18,0,0),Waist=(0,0,0))
roll=mod(BASE,RShoulder=(-20,24,0),LShoulder=(-20,-24,0),Neck=(-4,0,0))
flex=mod(BASE,RShoulder=(-60,30,20),RElbow=(-100,0,0),RWrist=(0,0,0),Neck=(4,0,20))
flex2=mod(flex,RWrist=(0,180,0)); flex3=mod(flex,RWrist=(0,359,0))
sneer=mod(BASE,Neck=(-10,10,-40),Waist=(4,0,-10))
IDLE=anim(3.6,True,[(0,BASE),(0.2,nod_d),(0.4,nod_u),(0.6,nod_d),(0.8,nod_u),(1.0,nod_d),(1.2,BASE),(1.45,roll),(1.7,BASE),
                    (1.95,flex),(2.25,flex2),(2.55,flex3),(2.7,flex),(2.95,BASE),(3.15,sneer),(3.4,sneer),(3.6,BASE)],
          root=[(0,(0,0,-0.02)),(0.2,(0,0,-0.12)),(0.4,(0,0,-0.02)),(0.6,(0,0,-0.12)),(0.8,(0,0,-0.02)),(1.0,(0,0,-0.12)),(1.2,(0,0,-0.02)),(3.6,(0,0,-0.02))],
          shift={'Neck':0.04,'LShoulder':0.06})
# ---------------- WALK 0.85 s: swagger ----------------
T=0.85
L,root=legs(T,hipA=28,hipB=24,kneeLift=62,spread=8,bob=0.22,z0=-0.03)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(4,0,14)),(T*0.5,(4,0,-14)),(T,(4,0,14))],
      Waist=[(0,(2,6,-12)),(T*0.5,(2,-6,12)),(T,(2,6,-12))],
      Neck=[(0,(-10,-4,-6)),(T*0.25,(-4,0,0)),(T*0.5,(-10,4,6)),(T*0.75,(-4,0,0)),(T,(-10,-4,-6))],
      RShoulder=[(0,(26,14,0)),(T*0.5,(-34,14,0)),(T,(26,14,0))],RElbow=[(0,(-14,0,0)),(T*0.5,(-46,0,0)),(T,(-14,0,0))],RWrist=const((0,0,0),T),
      LShoulder=[(0,(-30,-16,0)),(T*0.5,(24,-16,0)),(T,(-30,-16,0))],LElbow=[(0,(-40,0,0)),(T*0.5,(-14,0,0)),(T,(-40,0,0))],LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2,'RShoulder':0.04,'LShoulder':0.04,'Neck':0.05}}
# ---------------- ATTACK 0.6 s: cock back, HOOK at 0.32 ----------------
cock=P(Root=(0,0,30),Waist=(-4,0,24),Neck=(-10,0,-30),RShoulder=(20,70,10),RElbow=(-100,0,0),RWrist=(0,0,0),LShoulder=(-50,-20,0),LElbow=(-80,0,0),
       RHip=(-10,6,0),RKnee=(24,0,0),RAnkle=(-10,-6,0),LHip=(-20,-8,0),LKnee=(20,0,0),LAnkle=(0,8,0))
hook=P(Root=(14,0,-34),Waist=(10,0,-30),Neck=(-14,0,26),RShoulder=(-90,10,-60),RElbow=(-70,0,0),RWrist=(0,0,0),LShoulder=(-10,-30,0),LElbow=(-50,0,0),
       RHip=(-36,6,0),RKnee=(34,0,0),RAnkle=(4,-6,0),LHip=(14,-8,0),LKnee=(18,0,0),LAnkle=(-24,8,0))
ATTACK=anim(0.6,False,[(0,BASE),(0.2,cock),(0.32,hook),(0.4,mod(hook,Root=(16,0,-40),RShoulder=(-86,10,-72))),(0.6,BASE)],
            root=[(0,(0,0,-0.02)),(0.2,(0,0.2,-0.16)),(0.32,(0,-0.6,-0.06)),(0.4,(0,-0.65,-0.1)),(0.6,(0,0,-0.02))])
# ---------------- HIT 0.4 s ----------------
jolt=mod(BASE,Root=(-12,0,10),Waist=(-12,0,8),Neck=(-30,0,-14),RShoulder=(-30,30,0),LShoulder=(-30,-30,0))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,mod(BASE,Root=(10,0,0))),(0.4,BASE)],root=[(0,(0,0,-0.02)),(0.06,(0,0.3,-0.02)),(0.4,(0,0,-0.02))])
# ---------------- SPAWN 1.8 s: pops up, cracks the neck, fist into palm ----------------
low=P(Root=(40,0,0),Waist=(30,0,0),Neck=(-30,0,0),RShoulder=(-30,10,0),RElbow=(-60,0,0),LShoulder=(-30,-10,0),LElbow=(-60,0,0),
      RHip=(-100,6,0),RKnee=(120,0,0),RAnkle=(-20,-6,0),LHip=(-90,-8,0),LKnee=(124,0,0),LAnkle=(-34,8,0))
crk1=mod(BASE,Neck=(-6,30,30)); crk2=mod(BASE,Neck=(-6,-30,-30))
palm=mod(BASE,RShoulder=(-70,0,40),RElbow=(-80,0,0),LShoulder=(-60,0,-40),LElbow=(-90,0,0),Neck=(4,0,0),Waist=(8,0,0))
palm2=mod(palm,RShoulder=(-74,0,46))
SPAWN=anim(1.8,False,[(0,low),(0.35,mod(low,Root=(30,0,0))),(0.55,BASE),(0.8,crk1),(0.95,crk2),(1.1,BASE),(1.3,palm),(1.38,palm2),(1.46,palm),(1.54,palm2),(1.8,BASE)],
           root=[(0,(0,0,-1.3)),(0.35,(0,0,-1.0)),(0.55,(0,0,0.15)),(0.65,(0,0,-0.02)),(1.8,(0,0,-0.02))])
# ---------------- DEATH 1.5 s: knocked back, staggers, falls on the back ----------------
st1=mod(BASE,Root=(-20,0,10),Waist=(-16,0,0),Neck=(-30,0,0),RShoulder=(-60,40,0),LShoulder=(-50,-40,0),RHip=(-20,6,0),RKnee=(20,0,0))
st2=mod(st1,Root=(-30,0,-10),LHip=(-30,-8,0),LKnee=(30,0,0))
back_=P(Root=(-86,0,-6),Waist=(-4,0,0),Neck=(26,0,14),RShoulder=(-160,40,0),RElbow=(-20,0,0),LShoulder=(-14,-30,0),LElbow=(-20,0,0),
        RHip=(-24,10,0),RKnee=(40,0,0),RAnkle=(20,-8,0),LHip=(-10,-10,0),LKnee=(14,0,0),LAnkle=(20,8,0))
DEATH=anim(1.5,False,[(0,BASE),(0.12,st1),(0.4,st2),(0.6,st1),(1.05,back_),(1.15,mod(back_,Root=(-82,0,-6))),(1.27,back_),(1.5,back_)],
           root=[(0,(0,0,-0.02)),(0.12,(0,0.5,0)),(0.4,(0,0.9,-0.05)),(0.6,(0,1.2,-0.1)),(1.05,(0,2.6,-1.75)),(1.15,(0,2.6,-1.62)),(1.27,(0,2.6,-1.75)),(1.5,(0,2.6,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
