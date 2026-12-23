import bpy,sys,time,math
bpy.ops.wm.read_factory_settings(use_empty=True)
from chars import *
t=time.time(); a=Char(MEHDI); b=Char(RAYAN); print('build',time.time()-t)
a.pose(dict(loc=(-1.9,0,0),brow=.12)); b.pose(dict(loc=(1.9,0,0)))
S=bpy.context.scene; w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.3,.45,1)
def light(loc,to,e,col,size=4):
    l=bpy.data.lights.new('l','AREA'); l.energy=e; l.color=col; l.size=size; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
light((-6,-9,13),(0,0,6),2500,(1,.92,.8)); light((7,5,9),(0,0,6),2500,(.3,.6,1)); light((-7,5,8),(0,0,6),1800,(1,.2,.7))
c=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',c); S.collection.objects.link(co); S.camera=co
S.render.engine='CYCLES'; S.cycles.samples=16; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'
def cam(l,to,f): co.location=l; co.rotation_euler=(Vector(to)-Vector(l)).to_track_quat('-Z','Y').to_euler(); c.lens=f
for n,l,to,f,r in (('full',(0,-24,6),(0,0,5),50,(900,1000)),('face',(-3.6,-7,8.9),(-1.9,0,8.6),50,(700,700)),('face2',(.4,-7,8.9),(1.9,0,8.6),50,(700,700))):
    cam(l,to,f); S.render.resolution_x,S.render.resolution_y=r; S.render.filepath='/tmp/%s.png'%n; t=time.time(); bpy.ops.render.render(write_still=True); print(n,time.time()-t)
