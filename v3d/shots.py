import bpy,math,numpy as np
from chars import *; from env import *
FPS=12
cl=lambda x,a=0,b=1:max(a,min(b,x)); ez=lambda x:(lambda q:q*q*(3-2*q))(cl(x)); out=lambda x:1-(1-cl(x))**3; lerp=lambda a,b,k:np.array(a,float)*(1-k)+np.array(b,float)*k
def keys(t,K):
    """K=[(t,pose)], interpolation douce de tous les champs"""
    if t<=K[0][0]: return dict(K[0][1])
    for (a,A),(b,B) in zip(K,K[1:]):
        if t<b:
            k=ez((t-a)/(b-a)); r={}
            for q in set(A)|set(B):
                x,y=A.get(q),B.get(q)
                if x is None: x=y
                if y is None: y=x
                r[q]=(x if k<.5 else y) if q.startswith('fist') else (lerp(x,y,k).tolist() if np.ndim(x) else x*(1-k)+y*k)
            return r
    return dict(K[-1][1])
class Show:
    def __init__(s):
        bpy.ops.wm.read_factory_settings(use_empty=True); s.S=S=bpy.context.scene
        s.M=Char(MEHDI); s.R=Char(RAYAN); s.E=Env()
        w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.09,.30,1); w.node_tree.nodes['Background'].inputs[1].default_value=.85
        s.key=light('key',(0,0,9),(0,0,0),1,(1,.86,.66),5); s.r1=light('r1',(0,0,9),(0,0,0),1,(.12,1,.55),4); s.r2=light('r2',(0,0,9),(0,0,0),1,(1,.12,.62),4)
        s.sun=light('sun',(-40,58,60),(0,0,0),150000,(1,.88,.7),18); s.sun2=light('sun2',(40,-58,60),(0,0,0),110000,(.55,.6,1),18)
        [setattr(l,'visible_camera',False) or setattr(l,'visible_glossy',l in (s.key,)) for l in (s.key,s.r1,s.r2,s.sun,s.sun2)]; s.bl=bpy.data.lights.new('bl','POINT'); s.bl.color=(.2,1,.5); s.blo=bpy.data.objects.new('bl',s.bl); S.collection.objects.link(s.blo)
        c=bpy.data.cameras.new('c'); s.cam=bpy.data.objects.new('c',c); S.collection.objects.link(s.cam); S.camera=s.cam; c.clip_end=1000; c.sensor_fit='VERTICAL'; c.sensor_height=24
        r=S.render; r.engine='CYCLES'; cy=S.cycles; cy.samples=9; cy.use_denoising=True; cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=1; cy.transparent_max_bounces=6; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.08
        r.film_transparent=True; r.use_persistent_data=True; S.view_settings.view_transform='Raw' if 0 else 'Standard'
        v=S.view_layers[0]; v.use_pass_z=True; v.use_pass_normal=True; v.use_pass_object_index=True; v.use_pass_diffuse_color=True; v.use_pass_emit=True
        try: r.image_settings.media_type='MULTI_LAYER_IMAGE'
        except Exception as e: print(e)
        r.image_settings.file_format='OPEN_EXR_MULTILAYER'; r.image_settings.color_depth='16'
    def vis(s,ch,on):
        for l in [ch.head,[o for o,*_ in ch.skinned],ch.foot[1],ch.foot[-1]]:
            for o in l: o.hide_render=not on
        if not on:
            for sd in(-1,1):
                for o in ch.hand[sd]: o.hide_render=True
    def lights(s,c,f,k=1.,flip=1,front=(0,-1)):
        """trio : clé chaude, contre vert FootZone, contre rose — autour du point c ; f = direction caméra->sujet (2D)"""
        f=np.array([*f,0],float); f/=np.linalg.norm(f); r=np.array([f[1],-f[0],0])*flip; c=np.array(c,float)
        aim(s.key,c-f*8+r*-7+[0,0,7],c); s.key.data.energy=2600*k; aim(s.r1,c+f*6+r*7+[0,0,3.5],c); s.r1.data.energy=4200*k; aim(s.r2,c+f*6-r*7+[0,0,2.5],c); s.r2.data.energy=3400*k
    def camera(s,l,to,lens=35,roll=0): aim(s.cam,l,to,roll); s.cam.data.lens=lens*.74; s.cl=np.array(l,float)
    def ball(s,p,rot=(0,0,0),sq=None,glow=0):
        M=Matrix.Translation(p)
        if sq is not None: d,k=sq; Q=Vector(d).to_track_quat('Y','Z').to_matrix().to_4x4(); M=M@Q@Matrix.Diagonal((1/math.sqrt(k),k,1/math.sqrt(k),1))@Q.inverted()
        s.E.ball.matrix_world=M@Matrix.Rotation(rot[0],4,'X')@Matrix.Rotation(rot[2],4,'Z'); s.bl.energy=glow; s.blo.location=(p[0],p[1],p[2]+1.2); s.bp=np.array(p,float)
    def set(s,t,tp=None):
        """place tout à l'instant t ; renvoie la config de stylisation"""
        tp=t if tp is None else tp; cfg=dict(t=t,fx=None,focus=10.); E=s.E; E.setnet((0,0,0),0); s.vis(s.M,1); s.vis(s.R,1); M,R=s.M,s.R; pi=math.pi
        for o in E.back: o.hide_render=8.0<=t<9.35
        for o in E.pj: o.visible_camera=not(2.95<=t<6.75)
        ready=dict(hip=(0,.1,-.75),hipr=(.22,0,0),chest=(.12,0,0),handl=(-1.0,-1.35,-1.0),handr=(1.0,-1.35,-1.0),elbl=(-1,.4,-.4),elbr=(1,.4,-.4),handdl=(-.25,-.7,.8),handdr=(.25,-.7,.8),footl=(-1.25,0,0,0,-.25),footr=(1.25,0,0,0,.25))
        if t<1.7:   # A : Mehdi, gros plan
            cfg['shot']='A'; u=t; k=ez((u-.25)/.55); s.vis(R,0)
            M.pose(dict(loc=(0,9,0),chest=(.10-.06*k,0,.06),head=(.34-.42*k,.10-.16*k,.22-.26*k),brow=.05+.34*ez((u-.6)/.3),blink=1 if .30<u<.44 else 0,handl=(-.4,-.2,-2.6),handr=(.4,-.2,-2.6),hip=(0,0,.02*math.sin(u*4))))
            s.ball((0,0,.64)); d=8.0-1.9*out(u/1.7); s.camera((1.5-.6*u,9-d,7.55),(.05,9,8.78),42,-.10+.05*u); s.lights((0,9,8),(0,1),.62); cfg['focus']=d
        elif t<2.95: # B : Rayan dans les buts
            cfg['shot']='B'; u=t-1.7; s.vis(M,0); p=dict(ready,loc=(math.sin(u*7)*.35,GY+3.2,0),yaw=pi,head=(-.12,-.10,-.10),brow=.26-.05*math.sin(u*5)); p['fistl']=p['fistr']=1 if u<.55 else 0
            q=ez((u-.25)/.22)*(1-ez((u-.55)/.2)); p['handl']=lerp(p['handl'],(.95,-1.5,-.75),q); p['handr']=lerp(p['handr'],(-.95,-1.5,-.75),q)
            R.pose(p); s.ball((0,0,.64)); d=10.6-1.6*out(u/1.25); s.camera((-1.6+.5*u,GY+3.2+d,5.6),(0,GY+3.2,6.5),38,.09); s.lights((0,GY+3.2,7),(0,-1),.75,-1); cfg['focus']=d
        elif t<4.15: # C : ras du sol, ballon énorme
            cfg['shot']='C'; u=t-2.95; s.vis(R,0); st=ez((u-.35)/.3)-ez((u-.65)/.12); M.pose(dict(loc=(.4,8.2,0),hip=(0,0,-.12+.10*st),hipr=(.05,0,0),chest=(.06,0,.10*math.sin(u*3)),head=(.16,0,0),brow=.36,handl=(-1.0,-.35,-2.25),handr=(1.0,-.35,-2.25),elbl=(-1,.6,0),elbr=(1,.6,0),fistl=1,fistr=1,footl=(-1.1,0,0,0,-.25),footr=(1.1,-.5*st,1.3*st,.5*st,.25)))
            s.ball((0,0,.64),(0,0,.5),glow=200*ez((u-.6)/.5)); k=out(u/1.2); s.camera((1.55-.5*k,-3.3+.5*k,.55),(.0,3.0,3.1),24,-.07); s.lights((.4,8.2,6),(0,1),1.1); cfg['focus']=3.4
        elif t<5.6: # D : course
            cfg['shot']='D'; u=t-4.15; s.vis(R,0); y=17-10.6*u; ph=(tp-4.15)*2*pi*2.25
            f=lambda a,sd:(sd*.42,-1.9*math.cos(a)+.2,max(0,1.75*math.sin(a))+(.35*max(0,math.cos(a+2.6))),.9*max(0,math.sin(a+.7)) -.35*max(0,math.cos(a)),0)
            ar=lambda a,sd:(sd*.35,-1.35*math.cos(a)+.15,-1.25-.35*math.cos(a+.5))
            M.pose(dict(loc=(0,y,0),hip=(0,0,-.28+.28*abs(math.sin(ph))),hipr=(.34,0,.16*math.cos(ph)),chest=(.14,0,-.34*math.cos(ph)),head=(-.36,0,.14*math.cos(ph)),brow=.36,handl=ar(ph+pi,-1),handr=ar(ph,1),elbl=(-.5,1,-.2),elbr=(.5,1,-.2),handdl=(0,-.6,.5),handdr=(0,-.6,.5),fistl=1,fistr=1,footl=f(ph,-1),footr=f(ph+pi,1)))
            s.ball((0,0,.64),glow=160); s.camera((10.5-2.2*u,y-6.5+1.2*u,2.0),(0,y-.9,4.5),30,.10); s.lights((0,y,5.5),(-.8,.5),1.1); cfg.update(focus=11,fx='speed',dir=(1,.06))
        elif t<6.75: # E : frappe
            cfg['shot']='E'; u=t-5.6; s.vis(R,0); fr=.50; v=u if u<fr else (fr if u<fr+.34 else u-.34)
            base=dict(loc=(-.62,1.0,0),brow=.40,fistl=1,fistr=1,open=.0,grin=.8)
            K=[(0,dict(base,hip=(.1,.9,-.35),hipr=(-.12,0,-.5),chest=(-.10,.15,.55),head=(.38,0,.1),handl=(-1.6,-1.2,-.2),handr=(1.1,1.2,-1.2),elbl=(-1,.5,.3),elbr=(1,.6,.3),footl=(-.15,-.5,.25,-.2,0),footr=(1.0,3.0,1.9,1.35,.2),kneer=(.4,-1,-.3))),
               (.22,dict(base,hip=(0,.35,-.55),hipr=(-.05,0,-.62),chest=(-.06,.2,.75),head=(.45,0,.0),handl=(-1.9,-.9,.35),handr=(1.0,1.5,-.8),elbl=(-1,.5,.3),elbr=(1,.6,.3),footl=(-.15,-.35,0,0,0),footr=(1.05,2.7,2.5,1.5,.2),kneer=(.4,-1,-.3))),
               (fr,dict(base,hip=(0,.25,-.35),hipr=(-.30,0,.25),chest=(.34,.1,-.42),head=(.30,0,.1),handl=(-1.7,.6,-.1),handr=(1.2,-1.4,-.4),elbl=(-1,.5,.3),elbr=(1,.4,.3),footl=(-.35,.15,0,.0,-.15),footr=(.55,-2.45,1.0,.35,.1),kneer=(.3,-1,.8))),
               (.80,dict(base,hip=(.05,-.3,.25),hipr=(-.18,0,.5),chest=(.34,0,-.6),head=(.2,0,.1),handl=(-1.8,.9,.4),handr=(.9,-1.6,-.2),elbl=(-1,.5,.3),elbr=(1,.4,.3),footl=(-.15,-.55,.5,.7,0),footr=(.1,-3.4,3.6,-.3,0),kneer=(.4,-1,.6)))]
            M.pose(keys(v,K)); h=v-fr; bp=(-.02,-2.55-30*h,1.45+9*h) if v>=fr-1e-6 else (0,0,.64); s.ball(bp,(-h*20,0,.5),sq=((0,-1,.25),1.35) if h>0 else (((0,-1,.2),.72) if u>=fr else None),glow=450 if u>=fr else 160)
            s.camera((-5.0+1.0*u,-9.4+.8*u,1.0),(-.1,-.2,3.9),27,.12); s.lights((0,1,5),(.35,1),1.05); cfg.update(focus=8.5,fx='impact' if fr<=u<fr+.34 else ('burst' if u>=fr+.34 else None),fu=u-fr)
        elif t<8.0: # F : vol du ballon
            cfg['shot']='F'; u=(t-6.75)/1.25; q=.05+.86*u; bp=lambda q:np.array([-7.0*math.sin(q*pi)*1.0+6.4*q*q,-4-46.5*q,1.0+7.6*q**.8]); p=bp(q); s.vis(M,0)
            s.dive(ez((tp-6.75)/1.25/.62-.42/.62),p); s.ball(p,(-u*30,0,u*5),sq=(tuple(bp(q+.02)-bp(q)),1.22),glow=2600); b=bp(q-.13); g=lerp(p,(2.5,GY,5),.22); s.camera((lerp(b[:1],p[:1],.5)[0]-1.6,b[1]+2.0-1.4*u,p[2]+1.7),g,26,.16*math.sin(u*5)); s.lights((1,GY+3,5),(0,-1),1.1,-1); cfg.update(focus=6,fx='trail',trail=[bp(q-.012*j) for j in range(1,15)])
        elif t<9.35: # G : derrière le filet
            cfg['shot']='G'; u=t-8.0; s.vis(M,0); h=.17; g=(6.3,GY-4.2,8.0)
            if u<h: p=lerp((5.2,GY+6,7.4),g,u/h); am=0
            else: w=u-h; am=3.1*math.exp(-w*1.9)*abs(math.cos(w*5.2))**.7+.25; p=np.array([6.3,GY-3.1-am*.75,8.0-(0 if w<.35 else 9*(w-.35)**2)])
            s.dive(1+.25*u,p,u); E.setnet(p,am if u>=h else 0); s.ball(tuple(p),(-t*14,0,1),glow=3000*math.exp(-u*1.5)+300); s.camera((1.2+.5*u,GY-15.5,4.0),(4.3,GY+2,10.2),24,-.07); s.lights((2,GY+2,6),(0,1),1.25); cfg.update(focus=13,fx='but' if u>=h else 'speedc',fu=u-h)
        else: # H : pose héros
            cfg['shot']='H'; u=t-9.35; k=out(u/.5); M.pose(dict(loc=(0,2,0),yaw=.10,hip=(0,0,-.25+.04*math.sin(u*3)),hipr=(-.06,0,0),chest=(-.16,0,.04*math.sin(u*2)),head=(.17-.06*math.sin(u*1.5),.06,.10),brow=.10,browup=.05,open=.75*k+.12*math.sin(u*9),grin=.6,handl=lerp((-1,-1,-1.8),(-2.35,-.55,-.55+.08*math.sin(u*3)),k),handr=lerp((1,-1,-1.8),(2.35,-.55,-.55+.08*math.sin(u*3+.6)),k),elbl=(-.2,.6,-1),elbr=(.2,.6,-1),handxl=(0,-.2,-1),handxr=(0,-.2,-1),footl=(-1.15,0,0,0,-.3),footr=(1.15,-.2,0,0,.3)))
            R.pose(dict(loc=(5.2,15,0),yaw=-.35,hip=(0,0,-.3),hipr=(.12,0,0),chest=(.2,0,0),head=(.35+.05*math.sin(u*4),0,.12*math.sin(u*2.5)),brow=-.3,browup=.05,open=.6,handl=(-.15,-.55,1.25),handr=(.15,-.55,1.25),elbl=(-1,-.2,0),elbr=(1,-.2,0),handdl=(.5,.2,.9),handdr=(-.5,.2,.9),footl=(-1,0,0,0,-.2),footr=(1,0,0,0,.2)))
            s.ball((-2.3,-1.2,.64),(.3,0,.9),glow=100); a=-.30+.17*u; d=13.6-.7*out(u/3); s.camera((math.sin(a)*d,2-math.cos(a)*d,1.7),(.35,2,6.3),30,.05-.02*u); s.lights((0,2,6),(-math.sin(a),math.cos(a)),1.15); cfg.update(focus=d,fx='hero',fu=u)
        return cfg
    def dive(s,k,p,u=0):
        x=5.6*k-.4*(k>1)*(k-1); z=lerp((0,),(3.3,),math.sin(min(k,1)*math.pi/2))[0]-(2.2*u*u if u else 0); ang=-1.18*min(k,1)
        # yaw=pi : l'axe x perso est inversé -> bras vers -x perso = +x monde
        s.R.pose(dict(loc=(.3+x*.62,GY+2.6,z),yaw=math.pi,hipr=(0,ang,0),hip=(0,0,-.6*(1-min(k,1))),chest=(0,-.15*k,0),head=(-.05,.25*k,.35*k),brow=.3-.6*min(k,1),browup=.06*k,open=min(1,k)*.7,handl=lerp((-1,-1.3,-1),(-1.15,-.5,2.25),min(k,1)),handr=lerp((1,-1.3,-1),(-1.2,-.7,1.95),min(k,1)),elbl=(-1,.3,.2),elbr=(1,.3,.2),handdl=(-.3,-.1,1),handdr=(-.5,-.1,.8),footl=lerp((-1.1,0,0,0,0),(1.6,.3,2.2,.8,0),min(k,1)),footr=lerp((1.1,0,0,0,0),(3.1,.7,3.6,.9,0),min(k,1)),kneel=(.2,-1,0),kneer=(.2,-1,.2)))
    def render(s,path,w=648,h=1152):
        r=s.S.render; r.resolution_x=w; r.resolution_y=h; r.filepath=path; bpy.ops.render.render(write_still=True)
        c=s.cam; s.VP=np.array(c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=w,y=h)@c.matrix_world.inverted())
