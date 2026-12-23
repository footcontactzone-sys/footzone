"""City blindé : un vrai match, 6 contre 6, et ceux qui attendent. python3 match.py brouillon|plan|final SORTIE.jpg
Repère : x à droite, y vers le fond ; terrain x -34..34, y -52..52. Équipe orange (chasubles) : défend le but du fond, attaque vers la caméra."""
from outils import *; import city,chemin
from course2 import Coureur
BALLE=(1.25,-11.7)
vers=lambda x,y,q=BALLE:float(np.arctan2(q[0]-x,-(q[1]-y)))
# joueurs : perso, x, y, équipe, action, (cap de course, instant)
JOUEURS=[('jordan',0.2,-9.5,'orange','ballon',None),('ines',-5.0,4.5,'orange','appel',(.30,3.)),('enzo',12.6,12.5,'orange','appel',(-.25,8.)),('rayan',1.1,34.5,'orange','marche',None),('karim',-7.4,38.5,'orange','trot',(.40,5.)),('theo',-.9,50.0,'orange','gardien',None),
    ('moussa',4.0,-13.5,'sans','defend',None),('lucas',-4.0,14.5,'sans','suit',(.25,9.)),('yanis',13.2,21.5,'sans','suit',(-.30,2.)),('ancien',6.6,16.5,'sans','attend',None),('mehdi',10.6,30.5,'sans','trot',(-.35,11.)),('kevin',0.,-50.,'sans','gardien',None)]
# hors du terrain, de chaque côté du but du fond, devant le grillage : perso, x, y, cap, pose, teinte du maillot
ATTENTE=[('karim',-21.4,55.4,.35,'assis',.18),('enzo',-18.9,55.8,.10,'assis',.62),('jordan',-16.6,56.8,1.20,'parle',.60),('kevin',-14.0,56.9,-1.15,'ecoute',None),('moussa',-11.7,55.6,.05,'croises',.62),('lucas',-9.5,56.8,-.05,'heure',.72),
    ('jordan',-4.2,58.9,.10,'adosse',.30),('ines',26.8,56.6,1.20,'parle',.35),('ancien',28.9,56.8,-1.15,'ecoute',.38),('mehdi',30.9,55.6,-.45,'ballon',.62)]
base=lambda **k:dict(dict(footl=(-.60,.06,0,0,-.22),footr=(.60,.06,0,0,.22),handl=(-.58,-.12,-3.08),handr=(.58,-.12,-3.08)),**k)
def pose(p,R,nom,x,y,cap,act,cr):
    yb=vers(x,y); e='neutre'; k=p.k
    if act in('appel','suit','trot'):                                             # en mouvement : foulée validée, corps dans le sens de la course, tête vers le ballon
        P=R.P(1.+cr[1]); cap=cr[0]; P=dict(P,loc=(x,y,P['loc'][2]),yaw=cap); P.pop('lag',None); e={'appel':'surprise','suit':'effort','trot':'concentration'}[act]
        if act=='appel': c='l' if x<0 else 'r'; g=-1 if x<0 else 1; P.update({'hand'+c:(g*.75,-.55,2.55),'elb'+c:(g,.4,-.2),'main'+c:'ouverte','handd'+c:(g*.1,-.1,1.),'handx'+c:(0,-1,0)})
    elif act=='ballon': P=base(yaw=yb*.75,hip=(0,0,-.55),chest=(.24,0,.05),footl=(-.62,.75,0,0,-.35),footr=(.42,-.82,.34,.18,.10),handl=(-1.75,-.35,-1.75),handr=(1.65,.25,-1.95),elbl=(-.3,1,-.3),elbr=(.3,1,-.3)); e='joie'
    elif act=='defend': P=base(yaw=vers(x,y,JOUEURS[0][1:3]),hip=(0,.15,-1.05),chest=(.34,0,0),footl=(-1.25,.25,0,0,-.35),footr=(1.15,-.45,0,0,.30),handl=(-1.85,-.75,-1.45),handr=(1.85,-.75,-1.45),elbl=(-.3,1,-.5),elbr=(.3,1,-.5),mainl='ouverte',mainr='ouverte'); e='concentration'
    elif act=='attend': P=base(yaw=yb,hip=(0,.1,-.45),chest=(.20,0,0),footl=(-.90,.15,0,0,-.25),footr=(.90,-.20,0,0,.25),handl=(-1.05,-.95,-2.05),handr=(1.05,-.95,-2.05),elbl=(-.6,1,-.2),elbr=(.6,1,-.2)); e='concentration'
    elif act=='marche': P=base(yaw=yb*.8,chest=(.04,0,.06),footl=(-.38,.95,.18,.42,-.08),footr=(.38,-.85,0,-.12,.08),handl=(-.55,-.85,-2.85),handr=(.55,.60,-2.95)); e='neutre'
    elif act=='gardien': P=base(yaw=yb,hip=(0,.2,-1.0),chest=(.36,0,0),footl=(-1.20,.05,0,0,-.25),footr=(1.20,.05,0,0,.25),handl=(-1.35,-1.35,-1.75),handr=(1.35,-1.35,-1.75),elbl=(-1,.5,-.2),elbr=(1,.5,-.2),mainl='ouverte',mainr='ouverte',handdl=(0,-.5,-.6),handdr=(0,-.5,-.6)); e='concentration'
    elif act=='assis': P=base(yaw=cap,hip=(0,.35,-4.72),hipr=(-.28,0,0),chest=(.50,0,0),footl=(-.62,-2.75,0,0,-.25),footr=(.66,-2.55,0,0,.25),kneel=(-.30,-.25,1.),kneer=(.30,-.25,1.),handl=(.10,-1.75,-1.35),handr=(-.05,-1.80,-1.25),elbl=(-1,.1,-.4),elbr=(1,.1,-.4))
    elif act=='croises': P=base(yaw=cap,chest=(-.03,0,0),handr=(-.42,-.78,-1.42),handl=(.46,-.92,-1.22),elbr=(1,.15,-.45),elbl=(-1,.15,-.45),handdr=(-1,-.05,.10),handdl=(1,-.05,.15),footl=(-.75,.06,0,0,-.25),footr=(.75,.06,0,0,.25)); e='blase'
    elif act=='heure': P=base(yaw=cap,handl=(.42,-1.15,-1.05),elbl=(-1,.1,-.5),handdl=(1.,-.15,.10),handxl=(0,.35,-1),mainl='poing',handr=(.95,.05,-2.35),elbr=(1,.7,-.1)); e='enerve'
    elif act=='ballon2': P=base(yaw=cap,**chemin.BRAS_BALLON)
    elif act=='parle': P=base(yaw=cap,chest=(.05,0,.05),handr=(.70,-1.35,-1.25),elbr=(1,.4,-.5),mainr='ouverte',handdr=(.35,-.8,.45),handxr=(-.6,-.1,.8)); e='joie'
    elif act=='ecoute': P=base(yaw=cap,handl=(-.30,-.28,-2.15),elbl=(-1,.55,-.1),handr=(.30,-.28,-2.15) if nom!='kevin' else (.58,-.12,-3.08),elbr=(1,.55,-.1),mainl='poing',mainr='poing'); e='content'
    elif act=='adosse': P=base(yaw=cap,chest=(-.10,0,0),footl=(-.55,-.55,0,0,-.2),footr=(.50,.30,1.7,.9,.15),handl=(-.42,-.62,-1.42),handr=(.40,-.76,-1.62),elbl=(-1,.15,-.45),elbr=(1,.15,-.45),handdl=(1,-.05,.1),handdr=(-1,-.05,.1)); e='blase'
    P=dict(P); P.setdefault('loc',(x,y,0)); y0=P['yaw']
    if act in('parle','ecoute'): P['head']=(.05,.04,0)
    elif act=='heure': P['head']=(.42,0,.12)
    else:                                                                          # tous les regards vont au ballon
        d=(yb-y0+np.pi)%(2*np.pi)-np.pi; D=np.hypot(BALLE[0]-x,BALLE[1]-y); ch=np.array(P.get('chest',(0,0,0)),float); t=np.clip(d*.35,-.45,.45); ch[2]=ch[2]*.4+t; P['chest']=tuple(ch); P['head']=(np.clip(np.arctan2(7.5,D)*.8-ch[0]*.8,-.35,.50),0,float(np.clip(d-ch[2],-1.05,1.05)))
    P['face']=p.expr(e if e in B.EXPR or nom=='ines' and e in('surprise','content') else 'neutre'); return P
def chasuble(p):
    """chasuble orange sans manches, par-dessus la tenue, posée sur la pose du moment"""
    q=next(q for q in p.skinned if q['o'].name.split('.')[0]==p.n+'top'); V=B.getv(q['o']).astype(float); me=q['o'].data; ix=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',ix); F=ix.reshape(-1,4); fn=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]); N=np.stack([np.bincount(F.ravel(),np.repeat(fn[:,k],4),len(V)) for k in range(3)],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
    v=q['v']; a=q['tissu_'][2]; am=np.maximum(a[1],a[-1]); r=v-A(0,.03,0); r[:,2]=0; r/=np.linalg.norm(r,axis=1)[:,None]+1e-9; col=np.hypot(v[:,0]/.62,(v[:,1]-.05)/.56); ok=(am<.42)&(v[:,2]>5.42)&((v[:,2]<7.9)&((q['n']*r).sum(1)>.1)|(v[:,2]>=7.9)&(q['n'][:,2]>.05)&(col>1.)); sw=p.c['type']=='sweat'; f=F[ok[F].all(1)]; u,inv=np.unique(f,return_inverse=True); f=inv.reshape(-1,4); P=V[u]+N[u]*(.085 if sw else .060)
    from scipy.sparse import coo_matrix,diags; i=np.r_[f[:,0],f[:,1],f[:,2],f[:,3]]; j=np.r_[f[:,1],f[:,2],f[:,3],f[:,0]]; G=coo_matrix((np.ones(2*len(i)),(np.r_[i,j],np.r_[j,i])),(len(u),)*2).tocsr(); G.data[:]=1; G=diags(1/np.asarray(G.sum(1)).ravel())@G; bord=np.zeros(len(u),bool); e=np.sort(np.c_[i,j],1); w,c=np.unique(e,axis=0,return_counts=True); bord[w[c==1].ravel()]=True
    S=P.copy()
    for _ in range(12): S=np.where(bord[:,None],S,.5*S+.5*(G@S))
    P=P+N[u]*np.maximum(0,((S-P)*N[u]).sum(1))[:,None]+N[u]*.012; o=B.obj(p.n+'chasub',P,f,B.mat(p.n+'chasub','#ff5a00',rough=.75,tissu='mesh'),p.I+7,rest=v[u]); m=o.modifiers.new('ep','SOLIDIFY'); m.thickness=.03; m.offset=1; o.matrix_world=q['o'].matrix_world; return o
def montre(p,sd=-1):
    W=p.J['w',sd]; u=B.unit(W-p.J['e',sd]); n0=len(p.skinned); p.bague(W-u*.42,W-u*.26,(.215,.215),B.mat(p.n+'montre','#10131f',rough=.4),'montre',p.I+7,('fore',sd),.04)
def fige(p,teinte):
    for o in p.tout():
        if o.hide_render: continue
        c=o.copy(); c.data=o.data.copy(); bpy.context.scene.collection.objects.link(c); leger(c,.22)
        if o.name.split('.')[0].endswith(('top','bas','col')) and teinte is not None:
            for i,m in enumerate(c.data.materials):
                m=m.copy(); c.data.materials[i]=m; nt=m.node_tree; b=nt.nodes.get('Principled BSDF'); e=b.inputs['Base Color']; h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=teinte
                if e.links: nt.links.new(e.links[0].from_socket,h.inputs['Color'])
                else: h.inputs['Color'].default_value=e.default_value
                nt.links.new(h.outputs[0],e)
def leger(o,k):
    """perso loin de la caméra : moins de polygones (il fait 200 pixels de haut)"""
    if o.type!='MESH': return
    for m in list(o.modifiers):
        if m.type=='SUBSURF': o.modifiers.remove(m)
    if len(o.data.vertices)<1500: return
    m=o.modifiers.new('leger','DECIMATE'); m.ratio=k; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); vieux=o.data; o.modifiers.clear(); o.data=me
    if vieux.users==0: bpy.data.meshes.remove(vieux)
def construire(s,seul=None):
    seuils={}; NUM=dict(jordan=1,moussa=2,ines=3,enzo=4,lucas=5,yanis=6,ancien=7,rayan=8,karim=6,mehdi=5,theo=2,kevin=1); s.ball((BALLE[0],BALLE[1],.64),(.4,.2,.6))
    for c,k in NUM.items():
        if seul and c not in seul: continue
        p=perso(c,k); p.k=getattr(p,'k',1.); seuils[k]=max(seuils.get(k,0),encre(c)); R=Coureur(p,c); J=next(a for a in JOUEURS if a[0]==c)
        if c=='lucas': montre(p)
        for a in [a for a in ATTENTE if a[0]==c]:
            act='ballon2' if a[4]=='ballon' else a[4]; P=pose(p,R,c,a[1],a[2],a[3],act,None); p.pose(P)
            if act=='ballon2': garde=s.E.ball.matrix_world.copy(); chemin.ballon_sous_le_bras(p,s,P); b=s.E.ball.copy(); bpy.context.scene.collection.objects.link(b); s.E.ball.matrix_world=garde
            fige(p,a[5])
        p.pose(pose(p,R,c,J[1],J[2],0.,J[4],J[5]))
        if J[3]=='orange':
            for o in p.tout():
                if 'chasuble' in o.name: o.hide_render=True
            chasuble(p)
        if J[2]>10: [leger(o,.35) for o in p.tout() if not o.hide_render]
        for o in p.tout():                                                        # libère la mémoire : la pose ne changera plus
            if o.hide_render or J[2]<-46: bpy.data.objects.remove(o)
        p.skinned.clear(); p.lisse={}; p.dtop=p.dbas=None; bpy.data.orphans_purge(do_recursive=True); print(c,flush=True)
    return seuils
def rendu(out,div=2,ech=20):
    s=scene(ech); city.lumiere(s); o=env.light('attente',(4,40,17),(4,57,5),7000,(1,.90,.74),16); o.visible_camera=False; se=construire(s); rendre(s,out,*city.CADRE,seuils=se,focus=34,petit=.6,halos=city.HALOS,div=div,vider=True)
def plan(out):
    """vue de dessus : qui est où"""
    L,H=1080,1500; X=lambda x,y:(L/2+x*13.2,H*.485-y*11.2); im=Image.new('RGB',(L,H),'#0b0e14'); d=ImageDraw.Draw(im); F=lambda z:ImageFont.truetype(ANT,z); R=lambda a,b,**k:d.rectangle([X(a[0],b[1]),X(b[0],a[1])],**k); R((-42,-60),(42,60),fill='#14523a',outline='#7c9cb8',width=4); R((-34,-52),(34,52),fill='#187a42',outline='#fff',width=4); d.line([X(-34,6),X(34,6)],fill='#fff',width=4); d.ellipse([X(-11,17),X(11,-5)],outline='#fff',width=4)
    for y,e in((52,1),(-52,-1)): R((-8.6,min(y,y+4*e)),(8.6,max(y,y+4*e)),outline='#fff',width=6)
    c=city.CADRE[0]; t=np.arctan2(5,65.5); g=[X(c[0]+np.sin(t+a)*112/np.cos(a),c[1]+np.cos(t+a)*112/np.cos(a)) for a in(-.264,.264)]; ov=Image.new('RGB',im.size,'#ffffff'); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([X(*c[:2]),*g],fill=34); im.paste(ov,(0,0),m); d=ImageDraw.Draw(im); x,y=X(*c[:2]); d.polygon([(x-16,y+20),(x+16,y+20),(x,y-8)],fill='#ffd84a')
    N=dict(jordan='JORDAN',ines='INÈS',enzo='ENZO',rayan='RAYAN',karim='KARIM',theo='THÉO',moussa='MOUSSA',lucas='LUCAS',yanis='YANIS',ancien="L'ANCIEN",mehdi='MEHDI',kevin='KÉVIN')
    for q in JOUEURS: x,y=X(q[1],q[2]); o=q[3]=='orange'; d.ellipse([x-17,y-17,x+17,y+17],fill='#ff6a00' if o else '#3b82f6',outline='#fff',width=3); d.text((x,y+(-34 if q[0] not in('moussa','kevin','ancien') else 34)),N[q[0]],font=F(25),fill='#fff',anchor='mm',stroke_width=3,stroke_fill='#0b0e14')
    for i,q in enumerate(ATTENTE): x,y=X(q[1],q[2]); d.ellipse([x-11,y-11,x+11,y+11],fill='#c9d3e6',outline='#0b0e14',width=2)
    x,y=X(*BALLE); d.ellipse([x-9,y-9,x+9,y+9],fill='#fff',outline='#000',width=3); y=H-62
    for x,c_,n in((90,'#ff6a00','ORANGE'),(300,'#3b82f6','SANS CHASUBLE'),(600,'#c9d3e6','ATTENDENT'),(850,'#ffd84a','CAMÉRA')): d.ellipse([x-14,y-14,x+14,y+14],fill=c_); d.text((x+26,y),n,font=F(30),fill='#fff',anchor='lm')
    im.save(out,quality=93)
if __name__=='__main__':
    q,out=sys.argv[1:3]
    if q=='plan': plan(out)
    elif q=='brouillon': rendu(out,3,7)
    else: rendu(out,2,20)
