import bpy, bmesh, math, sys, os
from mathutils import Vector
args=dict(a.split('=') for a in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
RES=int(args.get('w',432)); SAMP=int(args.get('s',32)); OUT=args.get('o','/home/claude/b3d/test.png')
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def hexc(h,a=1):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]
    return tuple(((v/12.92) if v<=0.04045 else ((v+0.055)/1.055)**2.4) for v in c)+(a,)
G={'sand':'#D6C6A8','lichen':'#A9A68A','terracotta':'#BF6D47','umber':'#6A4A32','moss':'#3F4A33','peat':'#2A211B'}
def mat_card(name,col,logo=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; n=nt.nodes; l=nt.links
    p=n['Principled BSDF']; p.inputs['Base Color'].default_value=hexc(col); p.inputs['Roughness'].default_value=0.82
    p.inputs['Specular IOR Level'].default_value=0.25
    if 'Sheen Weight' in p.inputs: p.inputs['Sheen Weight'].default_value=0.25
    noise=n.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value=900; noise.inputs['Detail'].default_value=8
    bump=n.new('ShaderNodeBump'); bump.inputs['Strength'].default_value=0.12; bump.inputs['Distance'].default_value=0.0002
    l.new(noise.outputs['Fac'],bump.inputs['Height'])
    if logo:
        tc=n.new('ShaderNodeTexCoord'); im=n.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(logo); im.image.colorspace_settings.name='Non-Color'
        l.new(tc.outputs['UV'],im.inputs['Vector'])
        b2=n.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=1.0; b2.inputs['Distance'].default_value=0.0022
        l.new(im.outputs['Color'],b2.inputs['Height']); l.new(bump.outputs['Normal'],b2.inputs['Normal']); l.new(b2.outputs['Normal'],p.inputs['Normal'])
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'
        mx.inputs[6].default_value=hexc(col); mx.inputs[7].default_value=(0.86,0.86,0.86,1)
        l.new(im.outputs['Color'],mx.inputs[0]); l.new(mx.outputs[2],p.inputs['Base Color'])
    else:
        l.new(bump.outputs['Normal'],p.inputs['Normal'])
    return m
def cuboid(name,w,d,h,z0,mat,bevel=0.0012):
    me=bpy.data.meshes.new(name); bm=bmesh.new()
    x0,x1,y0,y1,z1=-w/2,w/2,-d/2,d/2,z0+h
    V=[bm.verts.new(v) for v in [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]]
    faces=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]
    uvl=bm.loops.layers.uv.new()
    for fi,f in enumerate(faces):
        F=bm.faces.new([V[i] for i in f])
        for li,lp in enumerate(F.loops): lp[uvl].uv=[(0,0),(1,0),(1,1),(0,1)][li]
    bm.to_mesh(me); bm.free()
    ob=bpy.data.objects.new(name,me); sc.collection.objects.link(ob); ob.data.materials.append(mat)
    md=ob.modifiers.new('bev','BEVEL'); md.width=bevel; md.segments=3; md.limit_method='ANGLE'
    for p in me.polygons: p.use_smooth=True
    return ob
LOGO={'short':'/home/claude/b3d/logo-short.png','tall':'/home/claude/b3d/logo-tall.png'}
def box(col,kind,x,y,rot=0,base=0):
    H=0.11 if kind=='short' else 0.19; LID=0.038; W=0.1
    body=cuboid('body',W,W,H-LID,base,mat_card('c'+col+kind,G[col],LOGO[kind]))
    lid=cuboid('lid',W+0.0016,W+0.0016,LID,base+H-LID,mat_card('l'+col,G[col]),0.0016)
    for o in (body,lid): o.location=(x,y,0); o.rotation_euler=(0,0,math.radians(rot))
    return base+H
def candle(glaze,size,x,y,z,cam):
    path=f'/home/claude/packshot/cut/k-{glaze}-{size}.png'
    img=bpy.data.images.load(path); iw,ih=img.size
    h=0.092 if size=='hour' else 0.165; w=h*iw/ih
    bpy.ops.mesh.primitive_plane_add(size=1); pl=bpy.context.object
    pl.scale=(w,h,1); pl.rotation_euler=(math.radians(90),0,0)
    d=Vector((cam[0]-x,cam[1]-y,0)); pl.rotation_euler[2]=math.atan2(d.y,d.x)-math.pi/2
    pl.location=(x,y,z+h/2-0.002)
    m=bpy.data.materials.new('cand'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links
    for nd in list(n): n.remove(nd)
    t=n.new('ShaderNodeTexImage'); t.image=img; t.interpolation='Cubic'
    em=n.new('ShaderNodeEmission'); em.inputs['Strength'].default_value=float(args.get('cs',1.0))
    tr=n.new('ShaderNodeBsdfTransparent'); mx=n.new('ShaderNodeMixShader'); out=n.new('ShaderNodeOutputMaterial')
    l.new(t.outputs['Color'],em.inputs['Color']); l.new(t.outputs['Alpha'],mx.inputs['Fac']); l.new(tr.outputs[0],mx.inputs[1]); l.new(em.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],out.inputs['Surface'])
    pl.data.materials.append(m)
    bpy.ops.mesh.primitive_circle_add(vertices=48,radius=w*0.42,fill_type='NGON',location=(x,y,z+0.0004)); dk=bpy.context.object
    dm=bpy.data.materials.new('ao'); dm.use_nodes=True; dn=dm.node_tree.nodes; dl=dm.node_tree.links
    for q in list(dn): dn.remove(q)
    gr=dn.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'; mp=dn.new('ShaderNodeMapping'); tc=dn.new('ShaderNodeTexCoord')
    mp.inputs['Scale'].default_value=(1/(w*0.42),1/(w*0.42),1)
    dl.new(tc.outputs['Object'],mp.inputs['Vector']); dl.new(mp.outputs['Vector'],gr.inputs['Vector'])
    cr=dn.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=(0,0,0,1); cr.color_ramp.elements[1].position=0.55; cr.color_ramp.elements[1].color=(1,1,1,1)
    dl.new(gr.outputs['Fac'],cr.inputs['Fac'])
    mv=dn.new('ShaderNodeMath'); mv.operation='MULTIPLY'; mv.inputs[1].default_value=float(args.get('ao',0.55)); dl.new(cr.outputs['Color'],mv.inputs[0])
    tr2=dn.new('ShaderNodeBsdfTransparent'); bl=dn.new('ShaderNodeBsdfDiffuse'); bl.inputs['Color'].default_value=(0.02,0.015,0.01,1)
    m2=dn.new('ShaderNodeMixShader'); o2=dn.new('ShaderNodeOutputMaterial')
    dl.new(mv.outputs[0],m2.inputs['Fac']); dl.new(tr2.outputs[0],m2.inputs[1]); dl.new(bl.outputs[0],m2.inputs[2]); dl.new(m2.outputs[0],o2.inputs['Surface'])
    dk.data.materials.append(dm); dk.visible_shadow=False
# studio sweep
bgm=bpy.data.materials.new('bg'); bgm.use_nodes=True; bp=bgm.node_tree.nodes['Principled BSDF']; bp.inputs['Base Color'].default_value=hexc(args.get('bg','#CFC8C0')); bp.inputs['Roughness'].default_value=1
fm=bpy.data.materials.new('fl'); fm.use_nodes=True; fp=fm.node_tree.nodes['Principled BSDF']; fp.inputs['Base Color'].default_value=hexc(args.get('fl','#A79F95')); fp.inputs['Roughness'].default_value=1
bpy.ops.mesh.primitive_plane_add(size=6,location=(0,1.5,0)); fl=bpy.context.object; fl.data.materials.append(fm)
bpy.ops.mesh.primitive_plane_add(size=6,location=(0,0.55,1.5),rotation=(math.radians(90),0,0)); wl=bpy.context.object; wl.data.materials.append(bgm)
CAM=(0.0,-0.78,0.36)
# arrangement: back row of tall boxes, front row of short boxes, a candle on each
back=[('moss',-0.16),('terracotta',-0.054),('sand',0.054),('peat',0.16)]
front=[('umber',-0.212),('sand',-0.106),('terracotta',0.0),('moss',0.106),('lichen',0.212)]
bc=['umber','lichen','peat','terracotta']; bs=['watch','hour','watch','hour']
fc=['sand','terracotta','umber','peat','moss']; fs=['hour','hour','watch','hour','hour']
import random; random.seed(3)
for i,(k,x) in enumerate(back):
    top=box(k,'tall',x,0.115,0); candle(bc[i],bs[i],x,0.115,top,CAM)
for i,(k,x) in enumerate(front):
    top=box(k,'short',x,0.0,0); candle(fc[i],fs[i],x,0.0,top,CAM)
# lights
def area(loc,size,energy,rot):
    bpy.ops.object.light_add(type='AREA',location=loc,rotation=rot); L=bpy.context.object; L.data.size=size; L.data.energy=energy; return L
area((-0.95,-0.3,0.62),float(args.get('ks',0.3)),float(args.get('ke',40)),(math.radians(60),0,math.radians(-72)))
area((0.9,-0.5,0.45),1.2,float(args.get('fe',5)),(math.radians(70),0,math.radians(60)))
area((0.0,0.2,1.2),1.0,float(args.get('te',3)),(0,0,0))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs['Color'].default_value=(0.6,0.58,0.56,1); w.node_tree.nodes['Background'].inputs['Strength'].default_value=float(args.get('amb',0.08))
# camera
bpy.ops.object.camera_add(location=CAM); cam=bpy.context.object; sc.camera=cam
tgt=Vector((0.0,0.05,float(args.get('tz',0.165)))); d=tgt-cam.location; cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
cam.data.lens=float(args.get('lens',85)); cam.data.sensor_fit='VERTICAL'
cam.data.dof.use_dof=True; cam.data.dof.focus_distance=(tgt-cam.location).length; cam.data.dof.aperture_fstop=8
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=SAMP; sc.cycles.use_denoising=True
sc.render.resolution_x=RES; sc.render.resolution_y=int(RES*1.25); sc.render.film_transparent=False
sc.view_settings.view_transform=args.get('vt','Standard'); sc.view_settings.exposure=float(args.get('ev',0))
sc.render.filepath=OUT; sc.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
