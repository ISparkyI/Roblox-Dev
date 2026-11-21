# Rift Walker (World 2, Zone 11 boss) — R15 set. Tall hooded rift mage, slow and heavy (speed 9), x1.5 in game.
# Idle: upright, slow breath, the right hand "weaves" the rift in the air (palm circles), the left clenches; head turns slowly.
# Walk: measured wide stride, chest out, arms a little away from the body, a slow sway.
# Attack: arms THROWN WIDE (chest rift opens) 0-0.3, then BOTH PALMS SHOVE forward at 0.42 with a lunge (lunge 4).
# Spawn: rises from the rift kneeling, stands, spreads the arms, head back. Death: drops to the knees, folds forward, face down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}

BASE=P(Root=(0,0,0),Waist=(-2,0,0),Neck=(-6,0,0),
       RShoulder=(-10,14,0),RElbow=(-26,0,0),RWrist=(0,0,0),LShoulder=(-10,-14,0),LElbow=(-26,0,0),LWrist=(0,0,0),
       RHip=(-2,4,0),RKnee=(4,0,0),RAnkle=(-2,-4,0),LHip=(-2,-4,0),LKnee=(4,0,0),LAnkle=(-2,4,0))

# ---------------- IDLE 4.0 s ----------------
w1=mod(BASE,RShoulder=(-50,20,30),RElbow=(-60,0,0),RWrist=(0,0,0),Neck=(-2,0,14),LElbow=(-40,0,0))
w2=mod(w1,RShoulder=(-62,30,20),RWrist=(0,40,0))
w3=mod(w1,RShoulder=(-46,10,40),RWrist=(0,-30,30))
look=mod(BASE,Neck=(-8,0,-34),Waist=(-2,0,-8),LShoulder=(-14,-20,0))
IDLE=anim(4.0,True,[(0,BASE),(0.6,w1),(1.0,w2),(1.4,w3),(1.8,w2),(2.2,w1),(2.6,BASE),(3.0,look),(3.5,look),(4.0,BASE)],
          root=[(0,(0,0,0)),(1.0,(0,0,0.06)),(2.0,(0,0,0)),(3.0,(0,0,0.06)),(4.0,(0,0,0))],shift={'Neck':0.1,'RWrist':0.08,'LElbow':0.15})

# ---------------- WALK 1.2 s ----------------
T=1.2
L,root=legs(T,hipA=30,hipB=26,kneeLift=60,spread=6,bob=0.14,z0=-0.02)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(2,0,8)),(T*0.5,(2,0,-8)),(T,(2,0,8))],
      Waist=[(0,(-4,0,-6)),(T*0.5,(-4,0,6)),(T,(-4,0,-6))],
      Neck=[(0,(-8,0,-4)),(T*0.5,(-8,0,4)),(T,(-8,0,-4))],
      RShoulder=[(0,(20,22,0)),(T*0.5,(-26,22,0)),(T,(20,22,0))],RElbow=[(0,(-20,0,0)),(T*0.5,(-40,0,0)),(T,(-20,0,0))],RWrist=const((0,0,0),T),
      LShoulder=[(0,(-26,-22,0)),(T*0.5,(20,-22,0)),(T,(-26,-22,0))],LElbow=[(0,(-40,0,0)),(T*0.5,(-20,0,0)),(T,(-40,0,0))],LWrist=const((0,0,0),T)),
      'root':root,'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2,'Waist':0.06,'RShoulder':0.06,'LShoulder':0.06,'Neck':0.08}}

# ---------------- ATTACK 0.8 s: arms wide (rift opens), PALM SHOVE at 0.42 + lunge ----------------
wide=P(Root=(-16,0,0),Waist=(-18,0,0),Neck=(-30,0,0),RShoulder=(-30,90,0),RElbow=(-10,0,0),RWrist=(0,0,0),LShoulder=(-30,-90,0),LElbow=(-10,0,0),LWrist=(0,0,0),
       RHip=(-10,6,0),RKnee=(16,0,0),RAnkle=(-6,-6,0),LHip=(6,-6,0),LKnee=(18,0,0),LAnkle=(-24,6,0))
wide2=mod(wide,RShoulder=(-36,96,0),LShoulder=(-36,-96,0),Waist=(-22,0,0))
shove=P(Root=(18,0,0),Waist=(14,0,0),Neck=(-20,0,0),RShoulder=(-90,20,0),RElbow=(-6,0,0),RWrist=(-40,0,0),LShoulder=(-90,-20,0),LElbow=(-6,0,0),LWrist=(-40,0,0),
        RHip=(-46,6,0),RKnee=(40,0,0),RAnkle=(6,-6,0),LHip=(18,-6,0),LKnee=(24,0,0),LAnkle=(-30,6,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.22,wide),(0.34,wide2),(0.42,shove),(0.52,mod(shove,RElbow=(-12,0,0),LElbow=(-12,0,0))),(0.8,BASE)],
            root=[(0,(0,0,0)),(0.22,(0,0.3,0.0)),(0.34,(0,0.35,0.0)),(0.42,(0,-1.0,-0.3)),(0.52,(0,-1.0,-0.3)),(0.8,(0,0,0))])

# ---------------- HIT 0.45 s ----------------
jolt=mod(BASE,Root=(-8,0,0),Waist=(-12,4,8),Neck=(-24,-6,12),RShoulder=(-30,34,0),LShoulder=(-24,-30,0))
HIT=anim(0.45,False,[(0,BASE),(0.07,jolt),(0.22,mod(BASE,Root=(6,0,0))),(0.45,BASE)],root=[(0,(0,0,0)),(0.07,(0,0.25,0)),(0.45,(0,0,0))])

# ---------------- SPAWN 2.0 s: kneeling in the rift -> stands -> arms spread, head back (roar) ----------------
kneel=P(Root=(30,0,0),Waist=(30,0,0),Neck=(-10,0,0),RShoulder=(-20,10,0),RElbow=(-60,0,0),LShoulder=(-20,-10,0),LElbow=(-60,0,0),
        RHip=(-100,4,0),RKnee=(100,0,0),RAnkle=(0,-4,0),LHip=(-20,-4,0),LKnee=(110,0,0),LAnkle=(-10,4,0))
roar=P(Root=(-8,0,0),Waist=(-20,0,0),Neck=(30,0,0),RShoulder=(-60,80,0),RElbow=(-14,0,0),LShoulder=(-60,-80,0),LElbow=(-14,0,0),
       RHip=(-4,6,0),RKnee=(6,0,0),RAnkle=(-2,-6,0),LHip=(-4,-6,0),LKnee=(6,0,0),LAnkle=(-2,6,0))
SPAWN=anim(2.0,False,[(0,kneel),(0.5,kneel),(0.95,mod(BASE,Root=(10,0,0))),(1.25,roar),(1.6,roar),(2.0,BASE)],
           root=[(0,(0,0,-1.6)),(0.5,(0,0,-1.0)),(0.95,(0,0,0)),(2.0,(0,0,0))])

# ---------------- DEATH 2.0 s: knees, folds, face down ----------------
knees=P(Root=(10,0,0),Waist=(20,0,0),Neck=(-20,0,0),RShoulder=(-30,20,0),RElbow=(-40,0,0),LShoulder=(-30,-20,0),LElbow=(-40,0,0),
        RHip=(-90,4,0),RKnee=(90,0,0),RAnkle=(0,-4,0),LHip=(-90,-4,0),LKnee=(90,0,0),LAnkle=(0,4,0))
grab=mod(knees,RShoulder=(-60,0,40),RElbow=(-110,0,0),LShoulder=(-60,0,-40),LElbow=(-110,0,0),Neck=(10,0,0),Waist=(-10,0,0))
face=P(Root=(86,0,0),Waist=(4,0,0),Neck=(-40,0,0),RShoulder=(-170,20,0),RElbow=(-10,0,0),LShoulder=(-170,-20,0),LElbow=(-10,0,0),
       RHip=(4,6,0),RKnee=(10,0,0),RAnkle=(30,-6,0),LHip=(4,-6,0),LKnee=(10,0,0),LAnkle=(30,6,0))
DEATH=anim(2.0,False,[(0,BASE),(0.25,mod(BASE,Root=(-10,0,0),Neck=(20,0,0),Waist=(-14,0,0))),(0.4,grab),(0.75,grab),(1.0,knees),(1.55,face),(1.65,mod(face,Root=(82,0,0))),(1.78,face),(2.0,face)],
           root=[(0,(0,0,0)),(0.4,(0,0,-1.25)),(1.0,(0,0,-1.25)),(1.55,(0,-1.2,-1.78)),(1.65,(0,-1.2,-1.66)),(1.78,(0,-1.2,-1.78)),(2.0,(0,-1.2,-1.78))])

ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
