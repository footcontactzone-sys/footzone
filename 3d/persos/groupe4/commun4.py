"""Outils du groupe 4 : bord des cheveux jamais droit (golfes aux tempes, petites irrégularités), pour éviter l'effet casque ou bonnet."""
from commun3 import *
def bord(F,golfe=.10,pic=.0,onde=.016,c=.56,l=.17):
    """e(x,y,z) : hauteur au-dessus du bord des cheveux ; golfe = creux aux tempes, pic = pointe au milieu du front"""
    def e(x,y,z):
        x,y,z=[np.asarray(q,float) for q in(x,y,z)]; ax=np.abs(x); dv=B.ss1(-.22,-.50,y); return z-np.interp(y,F[0],F[1])-dv*(golfe*np.exp(-((ax-c)/l)**2)-pic*np.exp(-(x/.14)**2)+onde*(np.sin(9*x+1)+.6*np.sin(23*x+.5)+.4*np.sin(47*x)))
    return e
def dessous4(s,n,I,e,hexa,h=.03,fin=.22):
    q=B.grid((-1.2,-1.25,-1.0),(1.2,1.4,1.6),.032); Q=q[0]; k=np.float32(e(Q[...,0],Q[...,1],Q[...,2])); return B.obj(n+'cap',*B.mesh(np.maximum(B.ell(Q,K.C0,K.R*1.002)-h*B.ss1(-.02,fin,k),-k),q[1],.032),B.mat(n+'racines',hexa,rough=.7,spec=.2),I+2)
def barbe_fine(s,c,rng,cols,nb,l=(.045,.080),w=(.005,.009),seuil=.80,haut=-.90):
    """poils fins couchés vers le bas, le long de la mâchoire"""
    from scipy.spatial import cKDTree; v=s.v0; q=B.BARBE(v[:,0],v[:,1],v[:,2],c,s.HM); ok=np.where((q>seuil)&((v[:,2]<haut)|(np.abs(v[:,0])>.42))&(v[:,1]<-.02)&(np.abs(v[:,0])<.86)&(v[:,2]>-1.29)&((v[:,2]<-1.08)|(np.abs(v[:,0])>.34)))[0]; t_=cKDTree(v); M=[]
    for a in ok[rng.permutation(len(ok))[:nb]]:
        p=v[a]; nb_=v[t_.query(p,k=14)[1]]; N=np.linalg.svd(nb_-nb_.mean(0))[2][2]; N=N if N@(p-A(0,-.2,-.6))>0 else -N; D=A(-.10*np.sign(p[0])*(abs(p[0])>.2),-.25,-1.)+rng.normal(0,.14,3); D=unit(D-N*(D@N)*.92); u=np.linspace(0,1,5); X=p-N*.010+np.outer(u*rng.uniform(*l),D)+np.outer(np.sin(u*2.4)*.005,N); r=rng.uniform(*w); M.append((X,r*.6*(1.05-u),r*(1.05-u),N,cols[a%len(cols)]))
    return M
def ras_net(s,n,I,e,larg,fonce,clair,racine=.70,h=.022,nom='ras'):
    """cheveux ras : e(x,y,z) hauteur au-dessus du bord ; larg(y) largeur du fondu (petite = contour net, grande = dégradé progressif) ; racine : teinte plus foncée près du bord et par endroits"""
    q=B.grid((-1.2,-1.25,-1.0),(1.2,1.4,1.6),.028); Q=q[0]; k=np.float32(e(Q[...,0],Q[...,1],Q[...,2])); o=B.obj(n+nom,*B.mesh(np.maximum(B.ell(Q,K.C0,K.R*1.002)-h*B.ss1(-.02,.55,k),-(k+.05)),q[1],.028),B.mat(n+nom,fonce,rough=.75,spec=.15),I+1)
    v=B.getv(o).astype(float); x,y,z=v.T; ev=e(x,y,z); m=o.data.materials[0]; nt=m.node_tree; N,L=nt.nodes.new,nt.links.new
    for nm,val in(('bord',ev/larg(y)),('prof',ev)): at=o.data.attributes.new(nm,'FLOAT','POINT'); at.data.foreach_set('value',np.float32(val))
    tc=N('ShaderNodeTexCoord'); V=lambda e_,et,d=3.:bruit(nt,tc.outputs['Object'],e_,d,et); a,b,f=V(34,(1.5,.45,1.2)),V(9,(1,1,1)),V(60,(1.3,.6,1.2),2.); r=N('ShaderNodeValToRGB'); L((a*.75+b*.25).o,r.inputs[0])
    for q_,p_,c_ in zip((r.color_ramp.elements[0],r.color_ramp.elements[1]),(.36,.62),(fonce,clair)): q_.position=p_; q_.color=(*lin(c_),1)
    att=lambda nm:(lambda w:(setattr(w,'attribute_name',nm),TE.V(nt,w.outputs['Fac']))[1])(N('ShaderNodeAttribute')); g=lambda S,n_,t_:[z_ for z_ in S if z_.name==n_ and z_.type==t_][0]; out=lambda w:[z_ for z_ in w.outputs if z_.type=='RGBA'][0]
    w0=N('ShaderNodeMix'); w0.data_type='RGBA'; w0.blend_type='MULTIPLY'; L(((att('prof')*-1+.26)/.26).max(0.).min(1.).o,g(w0.inputs,'Factor','VALUE')); L(r.outputs[0],g(w0.inputs,'A','RGBA')); g(w0.inputs,'B','RGBA').default_value=(racine,racine*.90,racine*.80,1)
    k=(att('bord')+(f-.5)*1.35).sup(.5,.32); w=N('ShaderNodeMix'); w.data_type='RGBA'; L(k.o,g(w.inputs,'Factor','VALUE')); g(w.inputs,'A','RGBA').default_value=(*s.sk,1); L(out(w0),g(w.inputs,'B','RGBA')); L(out(w),nt.nodes['Principled BSDF'].inputs['Base Color']); return o
@AC.acc
def poignets(s,cols,cote=(-1,)):
    """bandes éponge au poignet, sans logo : cols = une ou deux couleurs"""
    for sd in cote:
        E,W=s.J['e',sd],s.J['w',sd]; u=B.unit(W-E)
        for j,c_ in enumerate(cols): q=.12+.11*j; s.bague(W-u*(q+.052),W-u*(q-.052),(.168,.168),B.mat(s.n+'poign%d%d'%(sd,j),c_,rough=.9),'poign%d'%j,s.I+(7 if j else 5),('fore',sd),.044)
def suit_la_levre(s,o,n_):
    """moustache en poils (n_ points par poil x 4) : elle suit la lèvre du haut dans toutes les expressions, sans jamais passer dans la bouche"""
    base=s.pose; V0=B.getv(o).astype(float).reshape(n_,-1,3); C0=V0.mean(1); R={}
    def levre(): v=B.getv(s.up).astype(float).reshape(s.NM,-1,3); return v[:,:,0].mean(1),v[:,:,2].max(1)
    def pose(E):
        if not R: base(s.expr('neutre')); R['z']=levre()
        base(E); x,z=levre(); k=(x[-1]-x[0])/(R['z'][0][-1]-R['z'][0][0]); sx=1+.12*(np.clip(k,.6,1.6)-1); dz=np.interp(C0[:,0]*sx,x,z)-np.interp(C0[:,0],*R['z']); dz=.10*np.tanh(dz/.10); X=C0[:,0]*sx; dy=s.S(X,np.clip(C0[:,2]+dz,-1.,-.44))-s.S(C0[:,0],C0[:,2]); v=V0.copy(); v[:,:,0]=X[:,None]+(V0[:,:,0]-C0[:,None,0]); v[:,:,1]+=np.minimum(dy,.05)[:,None]; v[:,:,2]+=dz[:,None]; B.setv(o,v.reshape(-1,3))
    s.pose=pose; return o
