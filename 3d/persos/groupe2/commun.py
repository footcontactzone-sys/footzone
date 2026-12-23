"""Outils du groupe 2. Chaque perso a son fichier (enzo.py, kevin.py…) : fiche PERSO + sa coiffure, sa tenue, ses accessoires.
Il se branche sur le moteur validé (../v2/moteur.py, ../../yeux.py) sans le modifier. Charger un perso : filles/garcons.py, perso('enzo')."""
import numpy as np,math
import coiffures as K,accessoires as AC,tenues as TE
from coiffures import flux,effile,dirs,sur,nor,unit,ligne,ruban,boucle
B=K.B; A=lambda *a:np.array(a,float); lin=lambda h:B.lin(h)
def teintees(L,nom,idx,rough=.45,spec=.5,M=8,fin=False):
    """mèches plates avec leur couleur : L = [(points, épaisseur, largeur, normale, couleur (n,3) ou (3,))]"""
    V=[];F=[];C=[];k=0
    for P,r1,r2,ref,co in L:
        v=B.sweep(P,r1,r2,M,ref) if np.ndim(ref)==1 else ruban(P,r1,r2,M,ref); V.append(v); F+=[tuple(i+k for i in q) for q in B.tube_faces(len(P),M)]; k+=len(v); C.append(np.repeat(np.broadcast_to(co,(len(P),3)),M,0))
    return B.obj(nom,np.vstack(V),F,B.mat(nom,vcol=True,rough=rough,spec=spec),idx,np.vstack(C) if not fin else np.c_[np.vstack(C),np.full(k,.90)])          # fin : cheveux fins, presque pas d'encre entre les mèches
def degrade(n,a,b,t0,t1): return np.asarray(a)[None]*(1-B.ss1(t0,t1,np.linspace(0,1,n)))[:,None]+np.asarray(b)[None]*B.ss1(t0,t1,np.linspace(0,1,n))[:,None]
def sourcils(s,hexa,n):
    """sourcils d'une autre couleur que les cheveux"""
    m=B.mat(n+'sourcils',hexa,rough=.5,spec=.4)
    for o in s.brow.values(): o.data.materials[0]=m
def objet(s,nom): return next(q for q in s.skinned if q['o'].name.split('.')[0]==s.n+nom)
def boucle_oreille(s,col='#facc15',sd=1,r=.034):
    q=B.grid((-.1,-.1,-.1),(.1,.1,.1),.012); v,f=B.mesh(B.ell(q[0],(0,0,0),(r,r,r)),q[1],.012); f_=s.face; o=s.c.get('oreille',1.); f_.parts.append(B.obj(s.n+'clou',v+A(sd*(1.035+.05*(o-1)),-.02,-.05-.27*o),f,B.mat(s.n+'clou',col,rough=.2,spec=.8),s.I+7))
AC.TOUS['boucle_oreille']=boucle_oreille
def peau_visage(s,fn):
    """détails de peau calculés au pixel, seulement sur la tête : fn(nt, x, y, z, vecteur) -> [(masque, facteur de couleur)]"""
    o=s.face.head; m=o.data.materials[0].copy(); o.data.materials[0]=m; nt=m.node_tree; N,L=nt.nodes.new,nt.links.new; b=nt.nodes['Principled BSDF']; src=b.inputs['Base Color'].links[0].from_socket; a=N('ShaderNodeAttribute'); a.attribute_name='rest'; sp=N('ShaderNodeSeparateXYZ'); L(a.outputs['Vector'],sp.inputs[0]); x,y,z=[TE.V(nt,q) for q in sp.outputs]; cur=src
    for mk,col in fn(nt,x,y,z,a.outputs['Vector']):
        n=N('ShaderNodeMix'); n.data_type='RGBA'; n.blend_type='MULTIPLY'; g=lambda S,k,t:[q for q in S if q.name==k and q.type==t][0]; L(mk.o,g(n.inputs,'Factor','VALUE')); L(cur,g(n.inputs,'A','RGBA')); g(n.inputs,'B','RGBA').default_value=(*col,1); cur=[q for q in n.outputs if q.type=='RGBA'][0]
    L(cur,b.inputs['Base Color'])
def bruit(nt,v,ech,det=2.,etire=(1,1,1)):
    N,L=nt.nodes.new,nt.links.new; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=etire; L(v,mp.inputs[0]); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=ech; n.inputs['Detail'].default_value=det; L(mp.outputs[0],n.inputs['Vector']); return TE.V(nt,n.outputs[0])
def dessous(s,n,I,F,hexa,h=.03,fin=.22,cotes=0.):
    """couche de racines sous les mèches : aucun trou visible entre elles"""
    q=B.grid((-1.2,-1.25,-1.0),(1.2,1.4,1.6),.032); Q=q[0]; e=Q[...,2]-np.interp(Q[...,1],F[0],F[1]).astype(np.float32)-cotes*B.ss1(.55,.95,np.abs(Q[...,0])); return B.obj(n+'cap',*B.mesh(np.maximum(B.ell(Q,K.C0,K.R*1.002)-h*B.ss1(-.02,fin,e),-e),q[1],.032),B.mat(n+'racines',hexa,rough=.7,spec=.2),I+2)
def sous_manche(s,k=.80):
    """la peau du bras s'affine sous la manche : elle ne traverse jamais le maillot, même bras plié"""
    v=objet(s,'bras')['v']
    for sd in(-1,1): S,E_=s.J['s',sd],s.J['e',sd]; u=B.unit(E_-S); t=(v-S)@u; m=v[:,0]*sd>0; q=v-S-np.outer(t,u); v[m]-=(q*((1-k)*B.ss1(.95,.55,t))[:,None])[m]
AC.TOUS['sous_manche']=sous_manche
def sous_short(s,k=.80):
    """la peau de la cuisse s'affine sous le short : elle ne perce plus l'ourlet quand le genou se plie"""
    v=objet(s,'jambes')['v']; z=v[:,2].copy()
    for sd in(-1,1): H,G=s.J['h',sd],s.J['k',sd]; m=v[:,0]*sd>0; c=np.stack([np.interp(z[m],[G[2],H[2]],[G[i],H[i]]) for i in(0,1)],1); v[m,:2]=c+(v[m,:2]-c)*(1-(1-k)*B.ss1(3.42,3.75,z[m]))[:,None]
AC.TOUS['sous_short']=sous_short
def doublure(s):
    """l'intérieur du maillot prend la couleur du bord de l'ourlet : plus de taches si la doublure dépasse un peu en pleine course"""
    q=objet(s,'top'); at=q['o'].data.attributes['rest'].data; R=np.empty(3*len(q['v']),np.float32); at.foreach_get('vector',R); R=R.reshape(-1,3); d=R-np.float32([0,.03,0]); d[:,2]=0; d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; dot=(q['n']*d).sum(1); from scipy.spatial import cKDTree; zone=(R[:,2]<5.75)&(np.abs(R[:,0])<1.3); e=np.where(zone&(dot>.55))[0]; loin,_=cKDTree(R[e]).query(R,k=3); i=np.where(zone&(dot<.30)&((loin.mean(1)>.075)|(R[:,2]<5.065)))[0]          # la face visible garde sa bande, même dans le creux d'un pli (c'était le cran de Moussa)
    print('doublure',len(i),'gardes',int((zone&(dot<.30)).sum()-len(i))) if 0 else None; R[i,2]=5.02; at.foreach_set('vector',R.ravel())
AC.TOUS['doublure']=doublure
