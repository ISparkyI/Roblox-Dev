# Astronaut Zombie (World 2, Zone 15) — R15 set. Moon-gravity zombie in an EVA suit.
# Idle: floats - arms drift up slowly as in zero-g, body sways, helmet lolls. Walk: MOON HOPS - both feet push off,
# airy bounces, arms paddle. Attack: grabs forward and HEADBUTTS with the helmet at 0.42.
# Spawn: drifts down from above and lands softly. Death: tips backwards in slow motion and floats down.
exec(open('/home/claude/r15/animlib.py').read())
GROUND={'Idle','Attack','Hit'}
BASE=P(Root=(6,0,0),Waist=(4,0,0),Neck=(-6,0,8),RShoulder=(-30,18,0),RElbow=(-30,0,0),RWrist=(0,0,0),LShoulder=(-36,-14,0),LElbow=(-36,0,0),LWrist=(0,0,0),
       RHip=(-6,6,0),RKnee=(10,0,0),RAnkle=(-4,-6,0),LHip=(-4,-6,0),LKnee=(8,0,0),LAnkle=(-4,6,0))
f1=mod(BASE,RShoulder=(-70,40,0),RElbow=(-20,0,0),LShoulder=(-60,-36,0),LElbow=(-24,0,0),Neck=(-14,0,-10),Root=(2,0,4),Waist=(0,0,4))
f2=mod(BASE,RShoulder=(-50,34,10),RElbow=(-34,0,0),LShoulder=(-80,-40,0),LElbow=(-16,0,0),Neck=(4,0,14),Root=(4,0,-4),Waist=(2,0,-4))
IDLE=anim(4.0,True,[(0,BASE),(1.0,f1),(2.0,mod(BASE,Neck=(8,0,-8))),(3.0,f2),(4.0,BASE)],root=[(0,(0,0,0)),(1.0,(0,0,0)),(4.0,(0,0,0))])
T=1.1
k=lambda f:f*T
push=(-30,6,0); tuck=(-50,6,0)
WALK={'len':T,'loop':True,'keys':{
  'Root':[(0,(14,0,0)),(k(0.25),(4,0,0)),(k(0.5),(14,0,0)),(k(0.75),(4,0,0)),(T,(14,0,0))],
  'Waist':[(0,(6,0,6)),(k(0.5),(6,0,-6)),(T,(6,0,6))],
  'Neck':[(0,(-10,0,0)),(k(0.25),(4,0,0)),(k(0.5),(-10,0,0)),(k(0.75),(4,0,0)),(T,(-10,0,0))],
  'RShoulder':[(0,(-20,30,0)),(k(0.25),(-80,46,0)),(k(0.5),(-20,30,0)),(k(0.75),(-80,46,0)),(T,(-20,30,0))],
  'LShoulder':[(0,(-20,-30,0)),(k(0.25),(-80,-46,0)),(k(0.5),(-20,-30,0)),(k(0.75),(-80,-46,0)),(T,(-20,-30,0))],
  'RElbow':const((-30,0,0),T),'LElbow':const((-30,0,0),T),'RWrist':const((0,0,0),T),'LWrist':const((0,0,0),T),
  'RHip':[(0,(-26,6,0)),(k(0.25),(-40,6,0)),(k(0.5),(14,6,0)),(k(0.75),(-10,6,0)),(T,(-26,6,0))],
  'RKnee':[(0,(10,0,0)),(k(0.25),(50,0,0)),(k(0.5),(14,0,0)),(k(0.75),(40,0,0)),(T,(10,0,0))],
  'RAnkle':[(0,(-6,-6,0)),(k(0.25),(10,-6,0)),(k(0.5),(14,-6,0)),(k(0.75),(0,-6,0)),(T,(-6,-6,0))],
  'LHip':[(0,(14,-6,0)),(k(0.25),(-10,-6,0)),(k(0.5),(-26,-6,0)),(k(0.75),(-40,-6,0)),(T,(14,-6,0))],
  'LKnee':[(0,(14,0,0)),(k(0.25),(40,0,0)),(k(0.5),(10,0,0)),(k(0.75),(50,0,0)),(T,(14,0,0))],
  'LAnkle':[(0,(14,6,0)),(k(0.25),(0,6,0)),(k(0.5),(-6,6,0)),(k(0.75),(10,6,0)),(T,(14,6,0))]},
  'root':[(0,(0,0,-0.2)),(k(0.25),(0,0,0.5)),(k(0.5),(0,0,-0.2)),(k(0.75),(0,0,0.5)),(T,(0,0,-0.2))],'shift':{}}
grab=mod(BASE,RShoulder=(-110,10,0),RElbow=(-10,0,0),LShoulder=(-110,-10,0),LElbow=(-10,0,0),Root=(-14,0,0),Waist=(-10,0,0),Neck=(-30,0,0))
butt=mod(BASE,RShoulder=(-80,10,0),RElbow=(-50,0,0),LShoulder=(-80,-10,0),LElbow=(-50,0,0),Root=(24,0,0),Waist=(22,0,0),Neck=(26,0,0),RHip=(-30,6,0),RKnee=(30,0,0))
ATTACK=anim(0.75,False,[(0,BASE),(0.28,grab),(0.42,butt),(0.52,butt),(0.75,BASE)],root=[(0,(0,0,0)),(0.28,(0,0.3,0)),(0.42,(0,-0.8,-0.15)),(0.75,(0,0,0))])
jolt=mod(BASE,Root=(-12,0,6),Waist=(-10,0,0),Neck=(-24,0,10),RShoulder=(-60,50,0),LShoulder=(-60,-50,0))
HIT=anim(0.45,False,[(0,BASE),(0.08,jolt),(0.25,BASE),(0.45,BASE)],root=[(0,(0,0,0)),(0.08,(0,0.35,0)),(0.45,(0,0,0))])
fly=mod(BASE,RShoulder=(-150,50,0),RElbow=(-10,0,0),LShoulder=(-150,-50,0),LElbow=(-10,0,0),RHip=(-20,10,0),RKnee=(30,0,0),LHip=(-10,-10,0),LKnee=(20,0,0),Neck=(-20,0,0))
land=mod(BASE,Root=(20,0,0),RHip=(-60,6,0),RKnee=(80,0,0),RAnkle=(-20,-6,0),LHip=(-60,-6,0),LKnee=(80,0,0),LAnkle=(-20,6,0),RShoulder=(-60,50,0),LShoulder=(-60,-50,0))
SPAWN=anim(1.8,False,[(0,fly),(0.9,fly),(1.15,land),(1.4,land),(1.8,BASE)],root=[(0,(0,0,5)),(0.5,(0,0,2.6)),(1.0,(0,0,0.1)),(1.15,(0,0,-0.6)),(1.4,(0,0,-0.5)),(1.8,(0,0,0))])
st=mod(BASE,Root=(-14,0,0),Neck=(-30,0,0),RShoulder=(-90,40,0),LShoulder=(-90,-40,0))
back_=P(Root=(-86,0,4),Waist=(0,0,0),Neck=(20,0,10),RShoulder=(-170,50,0),RElbow=(-20,0,0),LShoulder=(-160,-50,0),LElbow=(-20,0,0),
        RHip=(-30,10,0),RKnee=(30,0,0),RAnkle=(10,-8,0),LHip=(-20,-10,0),LKnee=(20,0,0),LAnkle=(10,8,0))
DEATH=anim(2.0,False,[(0,BASE),(0.2,st),(0.5,st),(1.5,back_),(1.65,mod(back_,Root=(-82,0,4))),(1.8,back_),(2.0,back_)],
           root=[(0,(0,0,0)),(0.2,(0,0.3,0.1)),(0.5,(0,0.6,0.5)),(1.5,(0,2.4,-1.75)),(1.65,(0,2.4,-1.6)),(1.8,(0,2.4,-1.75)),(2.0,(0,2.4,-1.75))])
ALL=[('Idle',IDLE,2),('Walk',WALK,3),('Attack',ATTACK,2),('Hit',HIT,2),('Spawn',SPAWN,1),('Death',DEATH,1)]
