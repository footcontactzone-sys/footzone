"""Copie de ../3d/sourcils.py pour « 1 degré » seulement : poils plus fins et plus nombreux, tête du sourcil arrondie.
SOURCILS à vrais poils et plis couleur de peau (1/01/2027, Kilyan : « plus fins, avec des poils visibles et un bout arrondi, pas des rectangles »).
    import sourcils; sourcils.poser(p,B)                     après chaque pose d'un perso vu de près ; givre=0 à 1 : poils blanchis par le froid, petits cristaux
    sourcils.plis(p)                                         plis du sourire et du front : fins, de la couleur de la peau
Rien ne change pour un perso tant qu'on ne l'appelle pas."""
import numpy as np,bpy
A=lambda *v:np.array(v,float)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def _v(o): v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3).astype(float)
def _pose(o,v): o.data.vertices.foreach_set('co',np.float32(v).ravel()); o.data.update()
def poser(p,B,givre=0.,larg=.036,long_=.92,n=430,dens=1.,clair=1.,dz=0.,seed=3):
    """remplace le tube du sourcil par une bande fine aux deux bouts arrondis, couverte de poils couchés vers la tempe"""
    f=p.face; hc=np.asarray(B.lin(p.c.get('hc','#21150f')),float); sk=np.asarray(B.lin(p.c.get('skin','#c08a5e')),float); V=[];F=[];K=[];nv=0; g=np.random.default_rng(seed); w_=long_; LV=[]
    def tube(P,r,col,M=5):
        nonlocal nv
        v=B.sweep(P,r,None,M); V.append(v); F.extend([tuple(i+nv for i in q) for q in B.tube_faces(len(P),M)]); K.append(np.repeat(np.atleast_2d(col) if np.ndim(col)>1 else np.tile(col,(len(P),1)),M,0)); nv+=len(v)
    for sd in(-1,1):
        o=f.brow[sd]; q=_v(o).reshape(11,8,3); C=q.mean(1); u0=np.linspace(0,1,11); U=lambda u,k:np.interp(np.clip(u*w_,0,1),u0,C[:,k]); _pose(o,np.repeat(C[:,None],8,1).reshape(-1,3)*0+C[5]+A(0,.3,0))          # l'ancien tube disparaît dans la tête
        haut=lambda u:larg*np.sqrt(np.clip(1-((.20-np.minimum(u,.20))/.20)**2,0,1))*(1-.74*ss(.45,1.,u))+.0015; pt=lambda u,v,of:np.stack([U(u,0),f.S(U(u,0),U(u,2)+dz+v,of),U(u,2)+dz+v],-1)
        u=np.linspace(.0,1.,26); b=[]          # dessous : une bande mince et douce
        for s_ in(-1,0,1): P=pt(u,s_*haut(u)*.52,.001); tube(P,np.maximum(haut(u)*.42,.0015),hc*1.25*clair+sk*.10,6)
        for i in range(int(n*dens)):
            a=float(g.uniform(-.03,.97)); v=float(g.uniform(-1,1)); h=float(haut(np.clip(a,.012,1))); L=(.105 if a<.6 else .085)*float(g.uniform(.72,1.12))*(1 if a<.80 else .75)*(1-.42*float(ss(.16,.0,a))); x0=float(U(max(a,0.),0)); z0=float(U(max(a,0.),2))+dz+v*h*.85; e=.01; tx,tz=U(min(1,a+.05),0)-U(max(0,a-.05),0),U(min(1,a+.05),2)-U(max(0,a-.05),2); t0=np.arctan2(tz,abs(tx)+1e-6)          # sens du sourcil
            k=float(ss(.34,.02,a)); th=t0+np.radians(k*(46-22*abs(v)*(v>0)+8*g.normal())+(1-k)*((-15 if v>0 else 17)*abs(v)+6*g.normal())); s=np.linspace(0,1,6); th_=th-np.radians(16)*s*(1 if v>-.2 else -.5); X=x0+sd*np.cumsum(np.cos(th_)*L/6)-sd*L*.30*np.cos(th); Z=z0+np.cumsum(np.sin(th_)*L/6)-L*.35*np.sin(th); of=.006+.009*float(g.uniform()); P=np.stack([X,f.S(X,Z,of*np.sin(np.pi*np.clip(s*.8+.15,0,1))),Z],1); r=.0043*float(g.uniform(.75,1.15))*np.array([.55,1,1,.85,.55,.18])
            c=np.tile(hc*float(g.uniform(.55,1.9))*clair,(6,1)); 
            if g.uniform()<givre*.55: m=ss(.15,.75,s)[:,None]*float(g.uniform(.7,1)); c=c*(1-m)+A(.86,.94,1.)*m; r=r*(1+.22*m[:,0])
            tube(P,r,c)
        for i in range(int(150*givre)):          # cristaux de givre accrochés aux poils
            a=float(g.uniform(0,1)); h=float(haut(np.clip(a,.02,1))); z=float(U(a,2))+dz+h*float(g.normal(.25,.65)); x=float(U(a,0))+.01*g.normal(); r=float(g.uniform(.003,.0075)); y=float(f.S(x,z,.020)[0]); d=g.normal(0,1,3); d/=np.linalg.norm(d); tube(np.array([A(x,y,z)-d*r,A(x,y,z),A(x,y,z)+d*r]),np.array([.15*r,r*.8,.15*r]),A(.88,.95,1.),5)
    me=bpy.data.meshes.new('poils'); me.from_pydata(np.vstack(V).tolist(),[],F); me.shade_smooth(); W_=np.vstack(V); e_=.004; x_,z_=W_[:,0],W_[:,2]; N_=np.stack([(f.S(x_+e_,z_,0.)-f.S(x_-e_,z_,0.))/(2*e_),-np.ones(len(W_)),(f.S(x_,z_+e_,0.)-f.S(x_,z_-e_,0.))/(2*e_)],1); N_/=np.linalg.norm(N_,axis=1)[:,None]; me.normals_split_custom_set_from_vertices(N_.tolist()); nm='poils_m_'+p.c.get('cle','x'); m=bpy.data.materials.get(nm) or B.mat(nm,vcol=True,rough=1.,spec=0.); me.materials.append(m); a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); c=np.ones((nv,4),np.float32); c[:,:3]=np.vstack(K); a.data.foreach_set('color',c.ravel()); R=me.attributes.new('rest','FLOAT_VECTOR','POINT'); R.data.foreach_set('vector',np.float32(np.vstack(V)).ravel())
    o=getattr(f,'poils_o',None)
    if o is None or o.name not in bpy.data.objects: o=bpy.data.objects.new('poils_'+p.c.get('cle','x'),me); bpy.context.scene.collection.objects.link(o); f.poils_o=o; f.parts.append(o)
    else: old=o.data; o.data=me; bpy.data.meshes.remove(old)
    o.pass_index=f.head.pass_index; o.hide_render=False; b=f.brow[1]; o.parent=None; o.matrix_world=b.matrix_world.copy(); return o          # même numéro que la peau : pas de contour noir autour du sourcil
def plis(p,fin=.60,ton=.60):
    """plis du sourire, du front et entre les sourcils : plus fins, un ton sous la peau (plus de trait foncé)"""
    f=p.face; sk=np.asarray(p.c.get('skin_lin') if 'skin_lin' in p.c else __import__('persos').lin(p.c.get('skin','#c08a5e')),float)
    for o in list(f.nas)+list(f.fro)+list(f.fur):
        v=_v(o); q=v.reshape(-1,6,3); c=q.mean(1,keepdims=True); _pose(o,(c+(q-c)*fin).reshape(-1,3)); m=o.data.materials[0].node_tree.nodes['Principled BSDF']; m.inputs['Base Color'].default_value=(*(sk*A(1.,.90,.86)*ton),1)
