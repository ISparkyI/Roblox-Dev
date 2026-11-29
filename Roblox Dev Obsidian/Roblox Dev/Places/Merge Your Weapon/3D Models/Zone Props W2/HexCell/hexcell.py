import bpy, bmesh, math, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
def M(name,hexc):
    m=bpy.data.materials.new(name); m.use_nodes=True
    c=tuple(int(hexc[i:i+2],16)/255 for i in (0,2,4)); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*[x**2.2 for x in c],1); return m
WAX,IN,HON=M('HexWax','c9903e'),M('HexInner','6a3e1e'),M('HexHoney','b6ff3a')
R,D=1.5,1.6          # outer circumradius, depth (front at y=-D/2, opening towards -Y = Roblox +Z)
RI,DI=1.18,1.05      # cavity
def prism(r,d,y0):   # pointy-top hexagon in XZ, from y0 to y0+d
    bm=bmesh.new(); vs=[]
    for yy in (y0,y0+d):
        vs.append([bm.verts.new((r*math.cos(math.radians(90+60*k)),yy,r*math.sin(math.radians(90+60*k)))) for k in range(6)])
    bm.faces.new(vs[0][::-1]); bm.faces.new(vs[1])
    for k in range(6): bm.faces.new((vs[0][k],vs[0][(k+1)%6],vs[1][(k+1)%6],vs[1][k]))
    return bm
# cell: outer prism, front face inset + pushed in = the cavity
bm=prism(R,D,-D/2); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
front=[f for f in bm.faces if f.calc_center_median().y<-D/2+1e-4][0]
res=bmesh.ops.inset_region(bm,faces=[front],thickness=R-RI,depth=0)
ex=bmesh.ops.extrude_face_region(bm,geom=[front])
nv=[e for e in ex['geom'] if isinstance(e,bmesh.types.BMVert)]
bmesh.ops.translate(bm,verts=nv,vec=(0,DI,0))
if front.is_valid: bmesh.ops.delete(bm,geom=[front],context='FACES')

bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
me=bpy.data.meshes.new('Cell'); bm.to_mesh(me); bm.free()
cell=bpy.data.objects.new('Cell',me); bpy.context.scene.collection.objects.link(cell)
cell.data.materials.append(WAX); cell.data.materials.append(IN)
bm=bmesh.new(); bm.from_mesh(cell.data)
for f in bm.faces:
    c=f.calc_center_median(); rr=math.hypot(c.x,c.z)
    if rr<RI+0.01 and c.y>-D/2+0.01: f.material_index=1
bm.to_mesh(cell.data); bm.free()
bpy.context.view_layer.objects.active=cell; bv=cell.modifiers.new('bv','BEVEL'); bv.width=0.05; bv.segments=2; bv.limit_method='ANGLE'
bpy.ops.object.modifier_apply(modifier='bv')
# honey fill: lower part of the cavity (bulging surface), its own object
me3=bpy.data.meshes.new('Honey'); bm=prism(RI-0.03,0.55,-D/2+DI-0.55+0.0)
for v in bm.verts:
    if abs(v.co.y-(-D/2+DI-0.55))<1e-4: pass
bm.to_mesh(me3); hon=bpy.data.objects.new('Honey',me3); bpy.context.scene.collection.objects.link(hon); hon.data.materials.append(HON)
bv=hon.modifiers.new('bv','BEVEL'); bv.width=0.08; bv.segments=3; bpy.context.view_layer.objects.active=hon; bpy.ops.object.modifier_apply(modifier='bv')
for o in (cell,hon):
    o.select_set(True)
bpy.ops.export_scene.gltf(filepath='/home/claude/z19/myw_hexcell.glb',export_format='GLB',use_selection=True,export_apply=True,export_yup=True)
# preview
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); bpy.context.scene.collection.objects.link(cam); bpy.context.scene.camera=cam
cam.location=(2.0,-5,2.4); cam.rotation_euler=(Vector((0,0,0))-cam.location).to_track_quat('-Z','Y').to_euler()
s=bpy.data.lights.new('s','SUN'); s.energy=3; so=bpy.data.objects.new('s',s); bpy.context.scene.collection.objects.link(so); so.rotation_euler=(math.radians(50),0,math.radians(30))
sc=bpy.context.scene
try: sc.render.engine='BLENDER_EEVEE_NEXT'
except Exception: sc.render.engine='BLENDER_EEVEE'
sc.render.resolution_x=sc.render.resolution_y=500; sc.render.filepath='/tmp/hex.png'; bpy.ops.render.render(write_still=True)
