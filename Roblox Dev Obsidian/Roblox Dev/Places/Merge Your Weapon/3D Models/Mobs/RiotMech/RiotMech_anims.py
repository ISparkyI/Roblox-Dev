# Riot Mech (World 2, Zone 12 boss, x1.4) — R15 set. Heavy police robot: ROBOTIC motion = moves in hard steps (snap,
# hold, snap), the shield on the left forearm is held low in front (forearm tilt <= 25 deg so the shield stays upright).
# Idle: scans the area - head snaps left / centre / right, servo-hiss settle, taps the shield with the fist.
# Walk: heavy stomp march, torso dead steady, shield arm still. Attack: pulls the shield back, SHIELD BASH forward at 0.5
# with a lunge. Spawn: powers on - slumped, jolts upright in 3 steps, head scan. Death: glitch jerks, knees, face down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}
SH=dict(LShoulder=(-20,-8,0),LElbow=(-10,0,0),LWrist=(0,0,0))
BASE=P(Root=(0,0,0),Waist=(0,0,0),Neck=(0,0,0),**SH,RShoulder=(-6,12,0),RElbow=(-20,0,0),RWrist=(0,0,0),
       RHip=(-2,6,0),RKnee=(6,0,0),RAnkle=(-4,-6,0),LHip=(-2,-6,0),LKnee=(6,0,0),LAnkle=(-4,6,0))
def step(t, a, b, hold=0.0):
    return [(t, a), (t + 0.06, b)] if not hold else [(t, a), (t + 0.06, b), (t + 0.06 + hold, b)]
L1=mod(BASE,Neck=(0,0,40)); R1=mod(BASE,Neck=(0,0,-40)); C1=BASE
tap=mod(BASE,RShoulder=(-50,0,50),RElbow=(-70,0,0)); tap2=mod(tap,RShoulder=(-46,0,58))
# ---------------- IDLE 4.0 s ----------------
IDLE=anim(4.0,True,[(0,BASE),(0.4,BASE),(0.46,L1),(0.9,L1),(0.96,C1),(1.3,C1),(1.36,R1),(1.8,R1),(1.86,C1),(2.2,mod(BASE,Root=(0,0,0))),
                    (2.4,tap),(2.5,tap2),(2.6,tap),(2.7,tap2),(2.9,BASE),(4.0,BASE)],
          root=[(0,(0,0,0)),(2.0,(0,0,-0.05)),(2.2,(0,0,0)),(4.0,(0,0,0))])
# ---------------- WALK 1.2 s: heavy stomps ----------------
T=1.2
L,root=legs(T,hipA=24,hipB=22,kneeLift=50,spread=8,bob=0.12,z0=-0.02)
WALK={'len':T,'loop':True,'keys':dict(L,
      Root=[(0,(2,0,4)),(T*0.5,(2,0,-4)),(T,(2,0,4))],Waist=const((0,0,0),T),Neck=const((0,0,0),T),
      LShoulder=[(0,(-22,-8,0)),(T*0.5,(-16,-8,0)),(T,(-22,-8,0))],LElbow=const((-10,0,0),T),LWrist=const((0,0,0),T),
      RShoulder=[(0,(18,12,0)),(T*0.5,(-22,12,0)),(T,(18,12,0))],RElbow=[(0,(-16,0,0)),(T*0.5,(-34,0,0)),(T,(-16,0,0))],RWrist=const((0,0,0),T)),
      'root':[(0,(0,0,-0.02)),(T*0.1,(0,0,-0.2)),(T*0.2,(0,0,-0.02)),(T*0.5,(0,0,-0.02)),(T*0.6,(0,0,-0.2)),(T*0.7,(0,0,-0.02)),(T,(0,0,-0.02))],
      'shift':{'LHip':T/2,'LKnee':T/2,'LAnkle':T/2}}
# ---------------- ATTACK 0.8 s: shield back, BASH at 0.5 ----------------
back=P(Root=(-6,0,-20),Waist=(-6,0,-16),Neck=(0,0,16),LShoulder=(10,-20,0),LElbow=(-10,0,0),LWrist=(0,0,0),RShoulder=(-20,20,0),RElbow=(-40,0,0),
       RHip=(-10,6,0),RKnee=(20,0,0),RAnkle=(-10,-6,0),LHip=(6,-6,0),LKnee=(20,0,0),LAnkle=(-24,6,0))
bash=P(Root=(16,0,20),Waist=(10,0,16),Neck=(-10,0,-16),LShoulder=(-60,-10,0),LElbow=(0,0,0),LWrist=(0,0,0),RShoulder=(10,20,0),RElbow=(-30,0,0),
       RHip=(10,6,0),RKnee=(20,0,0),RAnkle=(-24,-6,0),LHip=(-44,-6,0),LKnee=(40,0,0),LAnkle=(6,6,0))
ATTACK=anim(0.8,False,[(0,BASE),(0.3,back),(0.42,back),(0.5,bash),(0.6,bash),(0.8,BASE)],
            root=[(0,(0,0,0)),(0.3,(0,0.3,-0.1)),(0.42,(0,0.3,-0.1)),(0.5,(0,-1.0,-0.2)),(0.6,(0,-1.0,-0.2)),(0.8,(0,0,0))])
# ---------------- HIT 0.45 s ----------------
jolt=mod(BASE,Root=(-8,0,6),Waist=(-8,0,0),Neck=(-14,0,20))
HIT=anim(0.45,False,[(0,BASE),(0.06,jolt),(0.2,jolt),(0.26,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.25,0)),(0.26,(0,0,0)),(0.45,(0,0,0))])
# ---------------- SPAWN 2.0 s: powers on ----------------
slump=P(Root=(30,0,0),Waist=(30,0,0),Neck=(40,0,0),LShoulder=(10,-6,0),LElbow=(-10,0,0),RShoulder=(10,6,0),RElbow=(-10,0,0),
        RHip=(-60,6,0),RKnee=(80,0,0),RAnkle=(-20,-6,0),LHip=(-60,-6,0),LKnee=(80,0,0),LAnkle=(-20,6,0))
s1=mod(slump,Root=(20,0,0),Waist=(20,0,0),Neck=(20,0,0),RHip=(-40,6,0),RKnee=(54,0,0),LHip=(-40,-6,0),LKnee=(54,0,0))
s2=mod(BASE,Root=(10,0,0),Waist=(10,0,0),Neck=(10,0,0),RHip=(-20,6,0),RKnee=(26,0,0),LHip=(-20,-6,0),LKnee=(26,0,0))
SPAWN=anim(2.0,False,[(0,slump),(0.5,slump),(0.56,s1),(0.8,s1),(0.86,s2),(1.1,s2),(1.16,BASE),(1.35,BASE),(1.41,L1),(1.6,L1),(1.66,R1),(1.85,R1),(1.91,BASE),(2.0,BASE)],
           root=[(0,(0,0,-1.1)),(0.5,(0,0,-1.1)),(0.56,(0,0,-0.7)),(0.8,(0,0,-0.7)),(0.86,(0,0,-0.35)),(1.1,(0,0,-0.35)),(1.16,(0,0,0)),(2.0,(0,0,0))])
# ---------------- DEATH 2.0 s ----------------
g1=mod(BASE,Neck=(-10,20,40),Waist=(0,10,-10),RShoulder=(-50,30,0)); g2=mod(BASE,Neck=(10,-20,-40),Waist=(0,-10,10),RShoulder=(-10,40,0))
knees=P(Root=(6,0,0),Waist=(16,0,0),Neck=(30,0,0),LShoulder=(-10,-8,0),LElbow=(-10,0,0),RShoulder=(0,12,0),RElbow=(-20,0,0),
        RHip=(-90,6,0),RKnee=(90,0,0),RAnkle=(0,-6,0),LHip=(-90,-6,0),LKnee=(90,0,0),LAnkle=(0,6,0))
face=P(Root=(86,0,0),Waist=(4,0,0),Neck=(-30,0,0),LShoulder=(-20,-10,0),LElbow=(-10,0,0),RShoulder=(-170,20,0),RElbow=(-10,0,0),
       RHip=(4,6,0),RKnee=(10,0,0),RAnkle=(30,-6,0),LHip=(4,-6,0),LKnee=(10,0,0),LAnkle=(30,6,0))
DEATH=anim(2.0,False,[(0,BASE),(0.1,g1),(0.16,g1),(0.22,g2),(0.3,g2),(0.36,g1),(0.44,g1),(0.5,g2),(0.6,BASE),(1.0,knees),(1.5,face),(1.6,mod(face,Root=(82,0,0))),(1.72,face),(2.0,face)],
           root=[(0,(0,0,0)),(0.6,(0,0,0)),(1.0,(0,0,-1.25)),(1.5,(0,-1.3,-1.78)),(1.6,(0,-1.3,-1.66)),(1.72,(0,-1.3,-1.78)),(2.0,(0,-1.3,-1.78))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
