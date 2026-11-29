# Rift Zombie (World 2, Zone 11) — R15 set. Space rifts tear through its body: it GLITCHES - poses snap in 1-2 frames,
# hold, snap back (no smooth drunk sway). Speed 11 like the farmer.
# Idle: stares at its cracked left forearm, a glitch tears the head sideways, arm stutters, shoulders hiccup.
# Walk: heavy limp (left leg drags), half-way a glitch-stutter: torso + head snap aside for 2 frames and back.
# Attack: both fists up over the head, DOUBLE HAMMER down at 0.30 with a small hop in. Spawn: crawls out of a rift,
# snaps upright in jerks. Death: glitches harder and harder, freezes, falls face down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit'}

BASE=P(Root=(6,0,0),Waist=(8,0,0),Neck=(-12,0,0),
       RShoulder=(-14,6,0),RElbow=(-22,0,0),RWrist=(0,0,0),LShoulder=(-6,-8,0),LElbow=(-14,0,0),LWrist=(0,0,0),
       RHip=(-4,4,0),RKnee=(10,0,0),RAnkle=(-6,-4,0),LHip=(2,-6,0),LKnee=(8,0,0),LAnkle=(-10,6,0))

def snap(t, pose, hold, back, at_back):
    """a glitch: jump to `pose` in one frame, hold it, jump back"""
    return [(t, back), (t + 0.034, pose), (t + 0.034 + hold, pose), (t + 0.068 + hold, at_back)]

# ---------------- IDLE 3.4 s ----------------
look=mod(BASE,LShoulder=(-60,-10,-30),LElbow=(-70,0,0),LWrist=(0,0,40),Neck=(8,0,22),Waist=(10,0,8))
look2=mod(look,LWrist=(0,0,-20),Neck=(10,0,18))
tear=mod(BASE,Neck=(-8,26,-46),Waist=(6,10,-10),RShoulder=(-20,24,0),LShoulder=(-10,-22,0))
hic=mod(BASE,Root=(2,0,0),Waist=(-4,0,0),RShoulder=(-24,14,0),LShoulder=(-16,-16,0),Neck=(-22,0,0))
stut=mod(BASE,RShoulder=(-50,10,20),RElbow=(-60,0,0))
poses=[(0,BASE),(0.35,look),(0.9,look2),(1.15,look),(1.45,BASE)]
poses+=snap(1.6,tear,0.18,BASE,BASE)[1:]
poses+=[(2.15,BASE)]+snap(2.2,stut,0.07,BASE,BASE)[1:]+snap(2.42,stut,0.05,BASE,BASE)[1:]
poses+=[(2.75,BASE),(2.9,hic),(3.05,BASE),(3.4,BASE)]
IDLE=anim(3.4,True,poses,root=[(0,(0,0,-0.04)),(1.6,(0,0,-0.04)),(1.634,(0.12,0,-0.08)),(1.85,(0.12,0,-0.08)),(1.884,(0,0,-0.04)),(2.9,(0,0,-0.1)),(3.05,(0,0,-0.04)),(3.4,(0,0,-0.04))],
          shift={'Neck':0.04,'LElbow':0.03})

# ---------------- WALK 1.0 s: limp - R leg strides, L leg drags stiff; glitch-stutter at 0.55 ----------------
T=1.0
k=lambda f: f*T
RH=[(0,(-30,5,0)),(k(0.12),(-22,5,0)),(k(0.32),(2,5,0)),(k(0.5),(22,5,0)),(k(0.66),(4,5,0)),(k(0.84),(-32,5,0)),(T,(-30,5,0))]
RK=[(0,(8,0,0)),(k(0.12),(30,0,0)),(k(0.32),(14,0,0)),(k(0.5),(24,0,0)),(k(0.66),(70,0,0)),(k(0.84),(24,0,0)),(T,(8,0,0))]
RA=[(0,(-12,-5,0)),(k(0.12),(6,-5,0)),(k(0.32),(0,-5,0)),(k(0.5),(20,-5,0)),(k(0.66),(8,-5,0)),(k(0.84),(-10,-5,0)),(T,(-12,-5,0))]
# dragging leg: small swing, almost straight, toe scrapes
LH=[(0,(16,-8,4)),(k(0.25),(6,-8,4)),(k(0.5),(-16,-8,4)),(k(0.7),(-10,-8,4)),(T,(16,-8,4))]
LK=[(0,(6,0,0)),(k(0.5),(4,0,0)),(k(0.62),(22,0,0)),(k(0.8),(8,0,0)),(T,(6,0,0))]
LA=[(0,(10,8,0)),(k(0.5),(-6,8,0)),(k(0.62),(18,8,0)),(T,(10,8,0))]
glA=(22,-4,-14); glN=(-30,-20,40)
WALK={'len':T,'loop':True,'keys':dict(RHip=RH,RKnee=RK,RAnkle=RA,LHip=LH,LKnee=LK,LAnkle=LA,
      Root=[(0,(14,-4,-8)),(k(0.25),(12,-8,-4)),(k(0.5),(14,4,8)),(k(0.55),(14,4,8)),(k(0.584),glA),(k(0.65),glA),(k(0.684),(14,4,8)),(k(0.75),(12,2,4)),(T,(14,-4,-8))],
      Waist=[(0,(8,0,-8)),(k(0.5),(8,0,8)),(T,(8,0,-8))],
      Neck=[(0,(-22,6,6)),(k(0.25),(-14,10,0)),(k(0.5),(-22,6,-6)),(k(0.55),(-22,6,-6)),(k(0.584),glN),(k(0.65),glN),(k(0.684),(-22,6,-6)),(T,(-22,6,6))],
      RShoulder=[(0,(18,10,0)),(k(0.5),(-34,10,0)),(T,(18,10,0))],RElbow=[(0,(-16,0,0)),(k(0.5),(-38,0,0)),(T,(-16,0,0))],RWrist=const((0,0,0),T),
      LShoulder=[(0,(-40,-14,0)),(k(0.25),(-46,-12,0)),(k(0.5),(-38,-14,0)),(k(0.584),(-80,-30,0)),(k(0.65),(-80,-30,0)),(k(0.684),(-38,-14,0)),(T,(-40,-14,0))],
      LElbow=[(0,(-30,0,0)),(k(0.5),(-24,0,0)),(T,(-30,0,0))],LWrist=const((0,0,0),T)),
      'root':[(0,(0,0,-0.06)),(k(0.12),(0,0,-0.26)),(k(0.35),(0,0,0.02)),(k(0.5),(0,0,-0.06)),(k(0.62),(0,0,-0.16)),(k(0.85),(0,0,-0.02)),(T,(0,0,-0.06))],
      'shift':{'Waist':0.04,'RShoulder':0.05}}

# ---------------- ATTACK 0.6 s: fists up, DOUBLE HAMMER at 0.30, hop in ----------------
up=P(Root=(-10,0,0),Waist=(-14,0,0),Neck=(-30,0,0),RShoulder=(-170,-10,0),RElbow=(-40,0,0),RWrist=(0,0,0),LShoulder=(-170,10,0),LElbow=(-40,0,0),LWrist=(0,0,0),
     RHip=(-14,4,0),RKnee=(24,0,0),RAnkle=(-10,-4,0),LHip=(6,-4,0),LKnee=(20,0,0),LAnkle=(-24,4,0))
smash=P(Root=(26,0,0),Waist=(20,0,0),Neck=(-30,0,0),RShoulder=(-70,-6,0),RElbow=(-10,0,0),RWrist=(10,0,0),LShoulder=(-70,6,0),LElbow=(-10,0,0),LWrist=(10,0,0),
        RHip=(-40,4,0),RKnee=(40,0,0),RAnkle=(4,-4,0),LHip=(10,-4,0),LKnee=(30,0,0),LAnkle=(-30,4,0))
ATTACK=anim(0.6,False,[(0,BASE),(0.18,up),(0.24,mod(up,RShoulder=(-180,-10,0),LShoulder=(-180,10,0))),(0.3,smash),(0.36,mod(smash,Root=(30,0,0),Neck=(-20,0,0))),(0.6,BASE)],
            root=[(0,(0,0,-0.04)),(0.18,(0,0.15,0.0)),(0.3,(0,-0.6,-0.32)),(0.36,(0,-0.6,-0.36)),(0.6,(0,0,-0.04))])

# ---------------- HIT 0.4 s: glitch jolt ----------------
jolt=mod(BASE,Root=(-10,8,10),Waist=(-14,-10,12),Neck=(-34,16,-26),RShoulder=(-40,34,0),LShoulder=(-30,-34,0))
HIT=anim(0.4,False,[(0,BASE),(0.034,jolt),(0.12,jolt),(0.154,mod(BASE,Root=(14,0,0))),(0.4,BASE)],
         root=[(0,(0,0,-0.04)),(0.034,(0.15,0.3,-0.04)),(0.12,(0.15,0.3,-0.04)),(0.154,(0,0.05,-0.1)),(0.4,(0,0,-0.04))])

# ---------------- SPAWN 1.7 s: crawls out of the rift, snaps upright in 3 jerks, head cracks ----------------
crawl=P(Root=(60,0,0),Waist=(20,0,0),Neck=(-40,0,0),RShoulder=(-110,10,0),RElbow=(-20,0,0),LShoulder=(-80,-10,0),LElbow=(-40,0,0),
        RHip=(-90,4,0),RKnee=(120,0,0),RAnkle=(-30,-4,0),LHip=(-80,-4,0),LKnee=(124,0,0),LAnkle=(-44,4,0))
j1=mod(crawl,Root=(40,0,0),RShoulder=(-60,10,0),LShoulder=(-50,-10,0),RHip=(-60,4,0),RKnee=(90,0,0),LHip=(-50,-4,0),LKnee=(90,0,0))
j2=mod(BASE,Root=(24,0,0),Waist=(20,0,0),Neck=(-30,0,0),RHip=(-30,4,0),RKnee=(40,0,0),LHip=(-24,-4,0),LKnee=(40,0,0))
crk=mod(BASE,Neck=(-10,0,40)); crk2=mod(BASE,Neck=(-10,0,-40))
SPAWN=anim(1.7,False,[(0,crawl),(0.35,mod(crawl,RShoulder=(-130,10,0))),(0.5,crawl),(0.534,j1),(0.7,j1),(0.734,j2),(0.9,j2),(0.934,BASE),
                      (1.1,BASE),(1.134,crk),(1.25,crk),(1.284,crk2),(1.4,crk2),(1.434,BASE),(1.7,BASE)],
           root=[(0,(0,0,-1.4)),(0.5,(0,0,-1.1)),(0.534,(0,0,-0.8)),(0.7,(0,0,-0.8)),(0.734,(0,0,-0.4)),(0.9,(0,0,-0.4)),(0.934,(0,0,-0.04)),(1.7,(0,0,-0.04))])

# ---------------- DEATH 1.6 s: glitches harder, freezes, falls face down ----------------
g1=mod(BASE,Neck=(-20,20,40),Waist=(4,10,-16),RShoulder=(-60,30,0),LShoulder=(-20,-40,0))
g2=mod(BASE,Neck=(-30,-20,-40),Waist=(12,-10,16),RShoulder=(-20,40,0),LShoulder=(-70,-30,0))
frz=P(Root=(4,0,0),Waist=(-6,0,0),Neck=(-30,0,0),RShoulder=(-30,40,0),RElbow=(-10,0,0),LShoulder=(-30,-40,0),LElbow=(-10,0,0),
      RHip=(-4,6,0),RKnee=(4,0,0),RAnkle=(0,-6,0),LHip=(-4,-6,0),LKnee=(4,0,0),LAnkle=(0,6,0))
face=P(Root=(86,0,6),Waist=(4,0,0),Neck=(-40,0,20),RShoulder=(-170,20,0),RElbow=(-10,0,0),LShoulder=(-20,-10,0),LElbow=(-10,0,0),
       RHip=(6,8,0),RKnee=(20,0,0),RAnkle=(30,-6,0),LHip=(-4,-8,0),LKnee=(30,0,0),LAnkle=(30,6,0))
seq=[(0,BASE)]
tt=0.0
for i,g in enumerate([g1,g2,g1,g2,g1,g2]):
    tt+=0.12-i*0.012; seq+=[(tt,g),(tt+0.034,g)]
seq+=[(0.75,frz),(0.9,frz),(1.25,face),(1.34,mod(face,Root=(82,0,6),RKnee=(32,0,0))),(1.45,face),(1.6,face)]
DEATH=anim(1.6,False,seq,root=[(0,(0,0,-0.04)),(0.75,(0,0,0.04)),(0.9,(0,0,0.04)),(1.25,(0,-1.4,-1.78)),(1.34,(0,-1.4,-1.66)),(1.45,(0,-1.4,-1.78)),(1.6,(0,-1.4,-1.78))])

ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
