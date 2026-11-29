# Sand Crawler (World 2, Zone 13) — R15 set, ON ALL FOURS: torso pitched 80 forward (Root X 80), arms and legs turned
# forward 80 so all four limbs stand on the ground (GROUND clamp keeps the feet planted), head lifted to look ahead.
# Idle: sniffs the sand (head dips, jerks up), shifts weight, mandible clack (head twitches), back plates heave.
# Walk: fast bug scuttle - diagonal pairs (R arm + L leg), body wiggles side to side.
# Throw (LEAP, kind "leap"): sinks back on the hind legs, then springs forward fully stretched (flight), lands crouched.
# Attack: rears the front up, BITE forward at 0.3. Spawn: digs out of the sand head first. Death: flips on the back, legs twitch.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Walk','Attack','Hit','Throw'}
BASE=P(Root=(80,0,0),Waist=(4,0,0),Neck=(-74,0,0),
       RShoulder=(-82,8,0),RElbow=(-22,0,0),RWrist=(20,0,0),LShoulder=(-82,-8,0),LElbow=(-22,0,0),LWrist=(20,0,0),
       RHip=(-78,8,0),RKnee=(10,0,0),RAnkle=(-6,-8,0),LHip=(-78,-8,0),LKnee=(10,0,0),LAnkle=(-6,8,0))
# ---------------- IDLE 3.2 s ----------------
sniff=mod(BASE,Neck=(-40,0,0),Waist=(10,0,0),RShoulder=(-74,8,0),LShoulder=(-74,-8,0))
up=mod(BASE,Neck=(-90,0,0),Waist=(-4,0,0))
clack=mod(BASE,Neck=(-70,10,10)); clack2=mod(BASE,Neck=(-70,-10,-10))
shiftL=mod(BASE,Root=(80,6,8),Waist=(4,0,-8)); shiftR=mod(BASE,Root=(80,-6,-8),Waist=(4,0,8))
IDLE=anim(3.2,True,[(0,BASE),(0.3,sniff),(0.55,sniff),(0.65,mod(sniff,Neck=(-34,0,0))),(0.75,sniff),(0.9,up),(1.05,BASE),(1.3,shiftL),(1.7,shiftR),(2.0,BASE),
                    (2.2,clack),(2.27,clack2),(2.34,clack),(2.41,clack2),(2.5,BASE),(3.2,BASE)],
          root=[(0,(0,0,0)),(1.0,(0,0,0.06)),(2.0,(0,0,0)),(3.2,(0,0,0))],shift={'Neck':0.03})
# ---------------- WALK 0.6 s: scuttle ----------------
T=0.6
k=lambda f: f*T
def leg(base, sw, lift):
    # foot planted moving back (0 -> 0.5), lifted forward (0.5 -> 1)
    return [(0,(base-sw,0,0)),(k(0.5),(base+sw,0,0)),(k(0.75),(base,0,0)),(T,(base-sw,0,0))]
def knee(b,lift): return [(0,(b,0,0)),(k(0.5),(b,0,0)),(k(0.72),(b+lift,0,0)),(T,(b,0,0))]
def side(ks,y): return [(t,(v[0],y,v[2])) for t,v in ks]
WALK={'len':T,'loop':True,'keys':dict(
      Root=[(0,(80,0,10)),(k(0.5),(80,0,-10)),(T,(80,0,10))],Waist=[(0,(4,0,-10)),(k(0.5),(4,0,10)),(T,(4,0,-10))],
      Neck=[(0,(-74,0,-8)),(k(0.5),(-74,0,8)),(T,(-74,0,-8))],
      RShoulder=side(leg(-82,22,0),8),RElbow=knee(-22,-40),RWrist=const((20,0,0),T),
      LShoulder=side(leg(-82,22,0),-8),LElbow=knee(-22,-40),LWrist=const((20,0,0),T),
      RHip=side(leg(-78,22,0),8),RKnee=knee(10,50),RAnkle=const((-6,-8,0),T),
      LHip=side(leg(-78,22,0),-8),LKnee=knee(10,50),LAnkle=const((-6,8,0),T)),
      'root':[(0,(0,0,0)),(k(0.25),(0,0,0.08)),(k(0.5),(0,0,0)),(k(0.75),(0,0,0.08)),(T,(0,0,0))],
      'shift':{'LShoulder':T/2,'LElbow':T/2,'RHip':T/2,'RKnee':T/2}}
# ---------------- THROW 1.4 s: LEAP (windup 0.5, flight 0.8) ----------------
coil=mod(BASE,Root=(60,0,0),Neck=(-60,0,0),RHip=(-110,8,0),RKnee=(70,0,0),LHip=(-110,-8,0),LKnee=(70,0,0),RShoulder=(-70,8,0),LShoulder=(-70,-8,0))
fly=P(Root=(70,0,0),Waist=(-6,0,0),Neck=(-80,0,0),RShoulder=(-170,20,0),RElbow=(-10,0,0),RWrist=(0,0,0),LShoulder=(-170,-20,0),LElbow=(-10,0,0),LWrist=(0,0,0),
      RHip=(10,8,0),RKnee=(10,0,0),RAnkle=(20,-8,0),LHip=(10,-8,0),LKnee=(10,0,0),LAnkle=(20,8,0))
land=mod(BASE,Root=(84,0,0),RShoulder=(-90,14,0),LShoulder=(-90,-14,0),RElbow=(-50,0,0),LElbow=(-50,0,0),RKnee=(40,0,0),LKnee=(40,0,0))
THROW=anim(1.4,False,[(0,BASE),(0.45,coil),(0.55,fly),(1.2,fly),(1.3,land),(1.4,land)],root=[(0,(0,0,0)),(0.45,(0,0.3,0)),(1.3,(0,0,0)),(1.4,(0,0,0))])
# ---------------- ATTACK 0.55 s: rear up, BITE at 0.3 ----------------
rear=mod(BASE,Root=(50,0,0),Neck=(-50,0,0),RShoulder=(-120,20,0),LShoulder=(-120,-20,0),RElbow=(-60,0,0),LElbow=(-60,0,0))
bite=mod(BASE,Root=(90,0,0),Neck=(-90,0,0),RShoulder=(-70,14,0),LShoulder=(-70,-14,0),RHip=(-70,8,0),LHip=(-70,-8,0))
ATTACK=anim(0.55,False,[(0,BASE),(0.18,rear),(0.3,bite),(0.38,bite),(0.55,BASE)],root=[(0,(0,0,0)),(0.18,(0,0.2,0)),(0.3,(0,-0.8,0)),(0.38,(0,-0.8,0)),(0.55,(0,0,0))])
# ---------------- HIT 0.4 s ----------------
jolt=mod(BASE,Root=(70,10,10),Neck=(-90,10,-20))
HIT=anim(0.4,False,[(0,BASE),(0.06,jolt),(0.2,BASE),(0.4,BASE)],root=[(0,(0,0,0)),(0.06,(0,0.3,0)),(0.4,(0,0,0))])
# ---------------- SPAWN 1.6 s: digs out head first ----------------
dig=mod(BASE,Root=(110,0,0),Neck=(-60,0,0),RShoulder=(-120,20,0),LShoulder=(-120,-20,0))
dig2=mod(dig,RShoulder=(-60,20,0),LShoulder=(-150,-20,0)); dig3=mod(dig,RShoulder=(-150,20,0),LShoulder=(-60,-20,0))
SPAWN=anim(1.6,False,[(0,dig),(0.2,dig2),(0.4,dig3),(0.6,dig2),(0.8,dig3),(1.1,BASE),(1.25,up),(1.6,BASE)],
           root=[(0,(0,-0.5,-1.6)),(0.8,(0,-0.2,-0.6)),(1.1,(0,0,0)),(1.6,(0,0,0))])
# ---------------- DEATH 1.5 s: flips on the back, legs curl and twitch ----------------
flip=P(Root=(-90,0,0),Waist=(0,0,0),Neck=(20,0,0),RShoulder=(-150,30,0),RElbow=(-90,0,0),LShoulder=(-150,-30,0),LElbow=(-90,0,0),
       RHip=(-110,14,0),RKnee=(100,0,0),RAnkle=(0,-8,0),LHip=(-110,-14,0),LKnee=(100,0,0),LAnkle=(0,8,0))
tw=mod(flip,RHip=(-120,14,0),LKnee=(110,0,0),RElbow=(-100,0,0))
DEATH=anim(1.5,False,[(0,BASE),(0.2,mod(BASE,Root=(40,0,30),Neck=(-40,0,0))),(0.6,flip),(0.8,tw),(1.0,flip),(1.15,tw),(1.3,flip),(1.5,flip)],
           root=[(0,(0,0,0)),(0.2,(0,0,0.4)),(0.6,(0,0.5,-1.4)),(1.5,(0,0.5,-1.4))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Throw',THROW,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
