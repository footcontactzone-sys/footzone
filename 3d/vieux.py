"""outils de décor (matières simples, tubes)"""
import bpy,numpy as np,math
from mathutils import Matrix,Vector
from sdf import *
rng=np.random.default_rng(5)
def lin(h):
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in (0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def mat(name,col=None,rough=.6,emit=0,vcol=False,spec=.3,noise=0,metal=0,img=None):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    if col is not None: b.inputs['Base Color'].default_value=(*lin(col),1)
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Metallic'].default_value=metal
    if vcol:
        a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Col'; nt.links.new(a.outputs[0],b.inputs['Base Color'])
    if emit: b.inputs['Emission Color'].default_value=(*lin(col),1); b.inputs['Emission Strength'].default_value=emit
    if noise:
        t=nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise; u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; u.inputs['Distance'].default_value=.05
        co=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(co.outputs['Object'],t.inputs['Vector']); nt.links.new(t.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def obj(name,v,f,m,idx=1,col=None,coll=None):
    me=bpy.data.meshes.new(name); me.from_pydata(np.asarray(v).tolist(),[],np.asarray(f).tolist()); me.shade_smooth(); me.materials.append(m)
    if col is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((len(v),4),np.float32); c[:,:3]=col; a.data.foreach_set('color',c.ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.pass_index=idx; return o
def tube(paths,r,m,name,idx,res=3):
    """paths : liste de (pts Nx3, rayons N ou float)"""
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True
    for pts,rad in paths:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); rad=np.broadcast_to(rad,len(pts))
        for p,q,w in zip(s.points,pts,rad): p.co=(*q,1); p.radius=w
        s.use_smooth=True
    c.materials.append(m); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); o.pass_index=idx; return o

