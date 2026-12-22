import bpy,math,numpy as np
import yeux as YX
from persos import *
import env
from env import Env,aim
class Scene:
    def __init__(s,ech=12):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.S=S=bpy.context.scene; YX.TOUS.clear(); s.M=Char(MEHDI); s.R=Char(RAYAN); s.E=Env()
        w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.10,.09,.30,1); b.inputs[1].default_value=.85
        L=lambda *a:env.light(*a); s.key=L('key',(0,0,9),(0,0,0),1,(1,.86,.66),5); s.r1=L('r1',(0,0,9),(0,0,0),1,(.12,1,.55),4); s.r2=L('r2',(0,0,9),(0,0,0),1,(1,.12,.62),4); s.sun=L('sun',(-40,58,60),(0,0,0),150000,(1,.88,.7),18); s.sun2=L('sun2',(40,-58,60),(0,0,0),110000,(.55,.6,1),18)
        for l in(s.key,s.r1,s.r2,s.sun,s.sun2): l.visible_camera=False; l.visible_glossy=l is s.key
        c=bpy.data.cameras.new('c'); s.cam=bpy.data.objects.new('c',c); S.collection.objects.link(s.cam); S.camera=s.cam; c.clip_end=1000; c.sensor_fit='VERTICAL'; c.sensor_height=24
        r=S.render; r.engine='CYCLES'; y=S.cycles; y.samples=ech; y.use_denoising=True; y.max_bounces=3; y.diffuse_bounces=1; y.glossy_bounces=1; y.transparent_max_bounces=6; y.caustics_reflective=False; y.caustics_refractive=False; y.use_adaptive_sampling=True; y.adaptive_threshold=.06
        r.film_transparent=True; r.use_persistent_data=True; S.view_settings.view_transform='Standard'; v=S.view_layers[0]; v.use_pass_z=v.use_pass_normal=v.use_pass_object_index=v.use_pass_diffuse_color=v.use_pass_emit=True; a_=v.aovs.add(); a_.name='cou'; a_.type='VALUE'
        r.image_settings.media_type='MULTI_LAYER_IMAGE'; r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'
    def lights(s,c,f,k=1.,flip=1):
        f=np.array([*f,0],float); f/=np.linalg.norm(f); r=np.array([f[1],-f[0],0])*flip; c=np.array(c,float); aim(s.key,c-f*8+r*-7+[0,0,7],c); s.key.data.energy=2600*k; aim(s.r1,c+f*6+r*7+[0,0,3.5],c); s.r1.data.energy=4200*k; aim(s.r2,c+f*6-r*7+[0,0,2.5],c); s.r2.data.energy=3400*k
    def camera(s,l,to,lens=30,roll=0): aim(s.cam,l,to,roll); s.cam.data.lens=lens
    def ball(s,p,rot=(0,0,0)): s.E.ball.matrix_world=Matrix.Translation(p)@Matrix.Rotation(rot[0],4,'X')@Matrix.Rotation(rot[2],4,'Z')
    def render(s,path,w=720,h=1280,bord=None):
        r=s.S.render; r.resolution_x=w; r.resolution_y=h; r.filepath=path; r.use_border=bool(bord); r.use_crop_to_border=False
        if bord: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=bord
        YX.camera(s.cam); bpy.ops.render.render(write_still=True); return dict(cam=np.array(s.cam.matrix_world),lens=s.cam.data.lens)
