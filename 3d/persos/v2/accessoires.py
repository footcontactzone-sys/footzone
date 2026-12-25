"""Accessoires : numéros, chasubles, lunettes, veste zippée… attachés au squelette de la base."""
import numpy as np,math,os
B=None; ICI=os.path.dirname(os.path.abspath(__file__)); TOUS={}
def init(b): global B; B=b
def acc(f): TOUS[f.__name__]=f; return f
A=lambda *a:np.array(a,float)
def chiffre(n,col):
    from PIL import Image,ImageDraw,ImageFont
    p='/tmp/num_%s_%s.png'%(n,col.strip('#')); f=ImageFont.truetype(ICI+'/../../polices/Anton-Regular.ttf',400); b=f.getbbox(str(n)); im=Image.new('RGBA',(b[2]-b[0]+40,b[3]-b[1]+40),tuple(int(col[i:i+2],16) for i in(1,3,5))+(0,)); ImageDraw.Draw(im).text((20-b[0],20-b[1]),str(n),font=f,fill=col); im.save(p); return p,im.size[0]/im.size[1]
def champ(s,D,P):
    d,lo,h=D; return B.map_coordinates(d,((np.asarray(P,float)-lo)/h).T,order=1,mode='nearest')
def touche(s,D,O,u,L=2.):
    """premier point du tissu en venant de loin vers O"""
    t=np.linspace(L,0,360); v=champ(s,D,O+np.outer(t,u)); return O+u*t[int(np.argmax(v<0))]
def colle(s,img,cx,cz,w,hh,dos=False,k=15):
    V=[];UV=[]; sg=1 if dos else -1
    for j in range(k):
        for i in range(k): V.append((cx+(i/(k-1)-.5)*w*(-1 if dos else 1),0,cz+(j/(k-1)-.5)*hh)); UV.append((i/(k-1),j/(k-1)))
    V=np.array(V); Y=np.array([touche(s,s.dtop,A(a,.0,b),A(0,sg,0))[1] for a,_,b in V]).reshape(k,k); m_=Y.mean(); Y=np.clip(Y,m_-.09,m_+.09); G=Y.copy()
    for _ in range(6): G[1:-1,1:-1]=(G[:-2,1:-1]+G[2:,1:-1]+G[1:-1,:-2]+G[1:-1,2:])/4
    Y=np.maximum(Y,G) if dos else np.minimum(Y,G); V[:,1]=Y.ravel()+sg*.030; m=B.mat(s.n+'dec',rough=.6); nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=B.bpy.data.images.load(img); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha'])
    o=B.obj(s.n+'dec',V,B.grid_faces(k,k),m,s.I+4); uv=o.data.uv_layers.new(name='u')
    for l in o.data.loops: uv.data[l.index].uv=UV[l.vertex_index]
    s.lie(o,'chest')
@acc
def numero(s,n,col='#ffffff'):
    p,r=chiffre(n,col); colle(s,p,0,7.02,.80*r,.80); colle(s,p,0,7.0,1.22*r,1.22,True)
@acc
def col_zip(s,col,fermeture='#f1f5f9',bas=False):
    """veste de survêt : col droit, fermeture éclair, sans capuche ni logo"""
    n,I=s.n,s.I
    for nom in('capuche','cord'):
        for q in [q for q in s.skinned if q['o'].name.split('.')[0]==n+nom]: s.skinned.remove(q); B.bpy.data.objects.remove(q['o'])
    V=[];M=72; th=np.linspace(.13,2*math.pi-.13,M)                                 # ouvert devant
    for z,r1,r2,yc in(((7.66,.50,.47,.06),) if bas else ())+((7.92,.50,.39 if bas else .34,.05 if bas else .02),(8.18,.50,.40,.05),(8.42,.475,.445,.085),(8.62,.465,.44,.095),(8.665,.445,.42,.095),(8.60,.42,.395,.09),(8.2,.42,.38,.08)): V.append(np.c_[np.sin(th)*r1,yc-np.cos(th)*r2,z+.10*(1-np.cos(th))/2*(z>8.3)])
    s.lie(B.obj(n+'colz',np.vstack(V),B.grid_faces(8 if bas else 7,M),B.mat(n+'colz',col,rough=.85,tissu='cotes',k=.8),I+5),'chest')
    z=np.linspace(8.02,5.58,40); y=np.array([touche(s,s.dtop,A(0,0,q),A(0,-1,0))[1] for q in z])-.012; m=B.mat(n+'zip',fermeture,rough=.4); P=np.c_[0*z,y,z]; P=np.vstack([[[0,-.36,8.56],[0,-.42,8.30],[0,y[0]-.0,8.12]],P]); s.lie(B.tubes([(P,.036)],m,n+'zip',I),'top')
    s.lie(B.tubes([(A(0,-.375,8.46)+np.outer(np.linspace(0,1,5),[0,-.05,-.20]),np.array([.03,.045,.045,.05,.04]))],m,n+'tirette',I),'chest')
@acc
def bandes_manches(s,col):
    """un seul liseré par manche"""
    V=[]; J=s.J
    for sd in(-1,1):
        S,E,W=J['s',sd],J['e',sd],J['w',sd]; u=B.unit(E-S); e=B.unit(A(sd,0,.65)); e=B.unit(e-u*(e@u)); f=np.cross(u,e); V=[]
        for t in np.linspace(.80,2.72,46): c=S+u*t; V+=[touche(s,s.dtop,c,B.unit(e+f*a),.9)+e*.040 for a in(-.20,-.07,.07,.20)]
        s.lie(B.obj(s.n+'lisere',V,B.grid_faces(46,4),B.mat(s.n+'lisere',col,rough=.8),s.I+7),'bras')
@acc
def poches(s,col,fer):
    import tenues,moteur; tenues.B=moteur.B; tenues.poches(s,col,fer)
@acc
def peau_col(s):
    """peau visible dans l'ouverture du col en V"""
    p,lo,h=B.grid((-.6,-.7,7.4),(.6,.3,8.5),.04); d=B.su(B.ell(p,(0,.02,7.40),(1.0,.52,.92)),B.cone(p,(0,.03,7.6),(0,.07,8.4),.36,.20),.3); v,f=B.mesh(np.maximum(d,np.maximum(np.abs(p[...,0])-.45,p[...,2]-8.35)),lo,h); s.lie(B.obj(s.n+'peaucol',v,f,s.mskin,s.I+1,np.c_[np.tile(s.sk,(len(v),1)),np.ones(len(v))]),'chest')
@acc
def chasubles(s,cols,sd=1):
    """chasubles d'entraînement : deux sur l'épaule, une poignée dans la main"""
    for j,col in enumerate(cols[:2]):
        N,M=44,11; xc=sd*(.70+.03*j); w=.62-.04*j; zc=7.55; V=[]; bon=None; rng=np.random.default_rng(7+j)
        for i in range(N):
            u=i/(N-1); 
            for k in range(M):
                a=(k/(M-1)-.5); x=xc+sd*a*w*(1+.10*math.sin(u*9+j)); l=u*3.05-1.05-.16*j
                if l<0: O,d=A(x,.05,zc+l),A(0,-1,0)
                elif l<1.15: q=l/1.15*math.pi; O,d=A(x,.05,zc),A(0,-math.cos(q),math.sin(q))
                else: O,d=A(x,.05,zc-(l-1.15)),A(0,1,0)
                p_=touche(s,s.dtop,O,d); r_=float((p_-O)@d); r_=(bon or .45) if r_>1.6 else r_; bon=r_; p_=O+d*r_          # à côté du corps : le tissu pend droit (avant, il partait à l'horizontale)
                V.append(p_+d*(.045+.055*(1-j)+.035*(1+math.sin(a*17+u*3+j*2))))
        V=np.array(V); V=np.vstack([V,V]); n_=N*M; F=B.grid_faces(N,M); c0=A(xc,.05,zc); q=V[n_:]-c0; q[:,0]*=0; V[n_:]-=q/np.linalg.norm(q,axis=1)[:,None]*.045; F2=[tuple(i+n_ for i in f[::-1]) for f in F]; bo=[i*M for i in range(N)]; br=[i*M+M-1 for i in range(N)]; hh=list(range(M)); hb=list(range((N-1)*M,N*M))
        for L in(bo,br,hh,hb): F2+=[(a,b,b+n_,a+n_) for a,b in zip(L[:-1],L[1:])]
        s.lie(B.obj(s.n+'chasuble',V,F+F2,B.mat(s.n+'chas%d'%j,col,rough=.8,tissu='mesh'),s.I+(7 if j else 5)),'chest')
    for j,col in enumerate(cols):                                                  # la poignée : tissu plissé qui pend du poing
        N,M=26,40; V=[]; th=np.linspace(0,2*math.pi,M,endpoint=False); c=A((j-1)*.11,.02+.05*(j%2),0); L=1.55+.22*((j*2)%3)
        for t in np.linspace(0,1,N): r=.075+.21*float(B.ss1(0,.75,t)); q=1+.20*np.sin(th*6+j*2)*t+.10*np.sin(th*3+t*4+j); V.append(np.c_[c[0]*(1+1.2*t)+np.cos(th)*r*q*1.1,c[1]+np.sin(th)*r*.62*q,np.full(M,-.40-t*L)+.05*np.sin(th*2+j)*t])
        o=B.obj(s.n+'poignee',np.vstack(V),B.tube_faces(N,M),B.mat(s.n+'poi%d'%j,col,rough=.8,tissu='mesh'),s.I+(5,7,6)[j]); s.hand[-sd].append(('poing',o))
@acc
def lunettes(s,col='#1b1f2a',forme='rond',ep=.020,verre=None):
    """monture posée sur le nez et les oreilles ; suit la tête"""
    n,I,f=s.n,s.I,s.face; ec=f.ec; L=[]; th=np.linspace(0,2*math.pi,49); rx,rz,p_=dict(rond=(.245,.235,2.4),panto=(.262,.232,2.7)).get(forme,(.30,.20,3.4)); yb=float(f.S(ec,.0)[0])-.105; yn=min(yb,float(f.S(0,.06)[0])-.03)
    cx=lambda t,r:np.sign(np.cos(t))*np.abs(np.cos(t))**(2/p_)*r; cz=lambda t,r:np.sign(np.sin(t))*np.abs(np.sin(t))**(2/p_)*r
    BR=[]
    for sd in(-1,1):
        x=sd*(ec+.012)+cx(th,rx); L.append((np.c_[x,yb+.30*np.maximum(np.abs(x)-.18,0)**2,-.03+cz(th,rz)*(1.-.10*(forme=='panto')*(np.sin(th)<0)*0)+0],ep)); xo=sd*(ec+.012+rx); BR.append((np.array([[xo,yb+.30*max(abs(xo)-.18,0)**2,.05],[sd*.90,yb+.30,.075],[sd*1.0,-.45,.085],[sd*1.045,.0,.09],[sd*1.02,.12,.06]]),ep*.95))
    q=np.linspace(-1,1,9); xi=ec+.012-rx; L.append((np.c_[q*xi,yb+(yn-yb)*(1-q*q),.03+.035*(1-q*q)],ep)); _tubes(f,n+'lunettes',L,B.mat(n+'lun',vcol=True,rough=.35,spec=.6),I,col)          # même famille que la peau : pas de contour d'encre, la monture reste fine
    for sd,b_ in zip((-1,1),BR): _tubes(f,n+'branche',[b_],B.mat(n+'lun',vcol=True,rough=.35,spec=.6),I,col); f.parts[-1]['cote']=sd          # branche cachée quand elle passe derrière le visage
def _tubes(f,nom,L,mat,I,col):
    V=[];Fa=[];k=0
    for P,r in L: v=B.sweep(P,r,None,8,(0,0,1)); V.append(v); Fa+=[tuple(i+k for i in g) for g in B.tube_faces(len(P),8)]; k+=len(v)
    V=np.vstack(V); f.parts.append(B.obj(nom,V,Fa,mat,I,np.c_[np.tile(B.lin(col),(len(V),1)),np.zeros(len(V))]))                  # même famille que la peau : pas de contour d'encre, la monture reste fine
# ----------------------------------------------------------------- groupes 2 à 4 : volumes pour les silhouettes
def tete(s,o): s.face.parts.append(o); return o
@acc
def casquette(s,col):
    q=B.grid((-1.3,-2.1,.0),(1.3,1.4,1.6),.04); p=q[0]; z=p[...,2]; d=np.maximum(B.ell(p,(0,.06,.14),(1.03,1.10,1.12)),.42-z); v=np.maximum(B.ell(p,(0,-.80,.40),(.78,1.0,.16)),-B.ell(p,(0,-.80,.28),(.90,1.05,.16))); tete(s,B.obj(s.n+'casq',*B.mesh(B.su(d,np.maximum(v,p[...,1]+.55),.05),q[1],.04),B.mat(s.n+'casq',col),s.I+3))
@acc
def chips(s,col,sd=1): q=B.grid((-.8,-.6,-2.),(.8,.6,.1),.04); p=q[0]; z=p[...,2]; s.hand[sd].append(('relax',B.obj(s.n+'chips',*B.mesh(np.maximum(B.box(p,(0,-.12,-1.12),(.58,.24,.72),.16),0*z-9),q[1],.04),B.mat(s.n+'chips',col),s.I+7)))
@acc
def genouillere(s,col,sd=1): K=s.J['k',sd]; s.bague(K+A(0,-.03,.36),K+A(0,-.03,-.36),(.33,.33),B.mat(s.n+'gen',col,tissu='cotes'),'gen',s.I+7,'legs',.05)
@acc
def gants(s,col):
    m=B.mat(s.n+'gant',col)
    for sd in(-1,1):
        for _,o in s.hand[sd]: o.data.materials[0]=m; B.setv(o,B.getv(o)*A(1.42,1.6,1.25))
@acc
def sac(s,col): q=B.grid((-1.2,.2,5.4),(1.2,2.0,8.6),.05); p=q[0]; s.lie(B.obj(s.n+'sac',*B.mesh(B.su(B.box(p,(0,.98,7.0),(.80,.44,1.05),.35),B.box(p,(0,1.42,6.6),(.55,.16,.5),.14),.08),q[1],.05),B.mat(s.n+'sac',col),s.I+5),'chest')
@acc
def besace(s,col): q=B.grid((.5,-.9,3.6),(2.0,1.0,5.6),.05); s.lie(B.obj(s.n+'bes',*B.mesh(B.box(q[0],(1.22,.05,4.75),(.24,.62,.46),.12),q[1],.05),B.mat(s.n+'bes',col),s.I+7),'pelvis')
@acc
def hijab(s,col):
    q=B.grid((-1.6,-1.6,-2.6),(1.6,1.7,1.4),.045); p=q[0]; h=B.head_sdf(p,s.face.HM) if hasattr(s.face,'HM') else B.head_sdf(p); d=B.su(h-.09,B.ell(p,(0,.10,.10),(1.05,1.14,1.14)),.1); d=B.su(d,B.cone(p,(0,.12,-.9),(0,.10,-2.1),.80,1.10),.40); d=B.ss(d,B.ell(p,(0,-1.25,-.28),(.76,.85,.93)),.05); tete(s,B.obj(s.n+'hij',*B.mesh(np.maximum(d,-2.35-p[...,2]),q[1],.045),B.mat(s.n+'hij',col),s.I+3))
@acc
def brassard(s,col,sd=1): S=s.J['s',sd]; u=B.unit(s.J['e',sd]-S); s.bague(S+u*.72,S+u*1.06,(.47,.47),B.mat(s.n+'bras_',col),'brassard',s.I+7,('up',sd),.05)
@acc
def prothese(s,col='#2b3442',sd=1):
    """lame de course à la place du tibia et du pied"""
    K=s.J['k',sd]
    for q in s.skinned:
        if q['o'].name.split('.')[0][len(s.n):] in('jambes','chauss'):
            o=q['o']; me=o.data; bm=B.bpy; import bmesh; b=bmesh.new(); b.from_mesh(me); b.verts.ensure_lookup_table(); X=[v for v in b.verts if v.co.x*sd>0 and v.co.z<K[2]-.45]; ix={v.index for v in X}; g=np.array([i not in ix for i in range(len(b.verts))]); bmesh.ops.delete(b,geom=X,context='VERTS'); b.to_mesh(me); b.free()
            for k in('v','n','W'): q[k]=q[k][g]
            q['plis']=tuple((j,a[g],c[g]) for j,a,c in q['plis'])
    z0=K[2]; x=K[0]; P=np.array([(x,-.02,z0-.35),(x,.0,z0-.9),(x,.16,z0-1.35),(x,.34,z0-1.8),(x,.30,z0-2.25),(x,.0,z0-2.62),(x,-.4,z0-2.80),(x,-.75,z0-2.76)]); t=np.linspace(0,1,8); u=np.linspace(0,1,30); P=np.stack([np.interp(u,t,P[:,i]) for i in range(3)],1)
    for _ in range(4): P[1:-1]=(P[:-2]+2*P[1:-1]+P[2:])/4
    s.lie(B.obj(s.n+'lame',B.sweep(P,.05,.20,12,(0,-1,.3)),B.tube_faces(30,12),B.mat(s.n+'lame',col,rough=.3),s.I+8),('sh',sd)); s.lie(B.tubes([(np.array([(x,-.04,z0+.10),(x,-.03,z0-.2),(x,-.02,z0-.55),(x,0,z0-.80)]),np.array([.36,.34,.28,.14]))],B.mat(s.n+'emb',col,rough=.4),s.n+'emb',s.I+9,24),('sh',sd))
    for o,_ in s.foot[sd]: B.bpy.data.objects.remove(o)
    s.foot[sd]=[]
