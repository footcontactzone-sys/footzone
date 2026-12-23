"""Outils du groupe 3 : ceux du groupe 2, plus les boucles en vraies mèches et les visages de femmes (../filles/visage.py, clé « visage » de la fiche)."""
from commun import *
def boucle_fine(L,P,r,tours,ph,nb,w,cols,rng,pas=.30,serre=.25):
    """une boucle = nb mèches fines côte à côte qui tournent ensemble autour de la ligne P (jamais un gros boudin)"""
    n=int(11*tours)+8; u=np.linspace(0,1,len(P)); s=np.linspace(0,1,n); Q=np.stack([np.interp(s,u,np.asarray(P)[:,i]) for i in range(3)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; a=np.cross(T,[.31,.2,.93]); a/=np.linalg.norm(a,axis=1)[:,None]+1e-9; b=np.cross(T,a); sg=1 if rng.uniform()<.6 else -1
    for j in range(nb):
        th=sg*(s**.95)*tours*2*math.pi+ph+(j-(nb-1)/2)*pas; rr=r*(1+.10*rng.normal())*np.clip(s*3.2+.12,0,1)*(1-serre*s); X=Q+a*(np.cos(th)*rr)[:,None]+b*(np.sin(th)*rr)[:,None]; N=X-Q; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; m=n-int(rng.integers(0,3)); ww=w*rng.uniform(.75,1.25)*np.clip(s*7+.4,0,1)*np.clip((1-s)*5+.12,0,1)
        L.append((X[:m],ww[:m]*.62,ww[:m],N[:m],(cols[rng.integers(len(cols))]*rng.uniform(.75,1.25))[None]*(1+.35*np.sin(th)[:m,None]*.6)))
def racines(F,onde=.02,op=.95):
    """bord des cheveux peint sur la peau : F = (y, hauteur), irrégulier, fondu doux"""
    def f(x,y,z):
        ph=np.arctan2(x,-y); e=z-np.interp(y,F[0],F[1])-onde*(np.sin(17*ph+.6)+.7*np.sin(41*ph+1.9)+.5*np.sin(83*ph)); return op*(.55*B.ss1(-.02,.05,e)+.45*B.ss1(.0,.16,e))
    return f
def ourlet(x,y,z):
    """bas de la manche courte, jusque sous le bras (TE.manche s'arrête trop tôt : le bord était déchiré)"""
    return x.abs().sup(1.28,.01)*z.sup(6.15)
def manche_entiere(x,y,z): return TE.manche(x,y,z).max((x.abs()+(z-7.86)*.65).sup(.32,.012)*z.inf(6.42))     # manche longue, de l'épaule au poignet
# ------------------------------------------------------------------ accessoires du groupe 3
def couleur(o,C):
    """couleur par sommet, bord d'encre gardé"""
    a=o.data.color_attributes['Col']; c=np.empty(4*len(o.data.vertices),np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,:3]=C(c[:,:3]); a.data.foreach_set('color',c.ravel())
def normales(o): n=np.empty(3*len(o.data.vertices),np.float32); o.data.vertices.foreach_get('normal',n); return n.reshape(-1,3).astype(float)
@AC.acc
def gants_gardien(s,dos='#ff5a4d',paume='#dfe5ee',bord='#10151c'):
    """gants de gardien : mousse épaisse, paume claire, dos coloré, large manchette serrée au poignet"""
    m=B.mat(s.n+'gant',vcol=True,rough=.75,spec=.15); a,b,c_=lin(dos),lin(paume),lin(bord)
    for sd in(-1,1):
        for nom,o in s.hand[sd]:
            v=B.getv(o).astype(float); n=normales(o); bout=B.ss1(-.15,-.40,v[:,2]); w=v+n*(.050+.024*bout)[:,None]; w[:,2]=np.where(w[:,2]>-.02,w[:,2],w[:,2]*1.14); B.setv(o,w); o.data.materials[0]=m; o.pass_index=s.I+7
            k=B.ss1(-.01,-.06,v[:,1])[:,None]; bande=(np.abs(v[:,2]+.36)<.055)[:,None]*(1-k); jo=(np.min([np.abs(v[:,0]-x_) for x_ in(-.115,0.,.115)],axis=0)<.016)&(v[:,2]<-.50)&(v[:,2]>-.92) if nom!='poing' else np.zeros(len(v),bool); jo=jo[:,None]; couleur(o,lambda c:((a*(1-k)+b*k)*(1-bande)+c_*bande)*(1-.75*jo))          # jo : couture entre les doigts
        J=s.J; u=B.unit(J['w',sd]-J['e',sd]); s.bague(J['w',sd]-u*.36,J['w',sd]+u*.06,(.200,.200),B.mat(s.n+'manchette',bord,rough=.7,tissu='cotes'),'gantm',s.I+5,('fore',sd),.045); s.bague(J['w',sd]-u*.23,J['w',sd]-u*.13,(.222,.222),B.mat(s.n+'scratch',dos,rough=.6),'gants',s.I+7,('fore',sd),.040)
@AC.acc
def sous_maillot(s,col='#10151c'):
    """maillot de compression à manches longues sous le maillot"""
    q=objet(s,'bras'); v=q['v']; k=np.zeros(len(v)); c=lin(col)
    for sd in(-1,1): S,E=s.J['s',sd],s.J['e',sd]; u=B.unit(E-S); k=np.maximum(k,(v[:,0]*sd>0)*((v-S)@u<3.34))
    couleur(q['o'],lambda C:C*(1-k[:,None])+c*k[:,None])
@AC.acc
def brassard_cap(s,col='#ffd21f',lis='#ffffff',sd=1):
    """brassard de capitaine, sans lettre ni logo"""
    S,E=s.J['s',sd],s.J['e',sd]; u=B.unit(E-S)                                     # nom en « lisere » : cousu sur la manche dans toutes les poses (bras.fin)
    for a,b,c_,nm,ep,k in((.56,.94,col,'brassardlisere',.034,7),(.575,.615,lis,'b1lisere',.050,5),(.885,.925,lis,'b2lisere',.050,5)): s.bague(S+u*a,S+u*b,(.50,.50),B.mat(s.n+nm,c_,rough=.7),nm,s.I+k,('up',sd),.0); s.skinned[-1]['ep']=ep
@AC.acc
def sac_sport(s,corps='#2b3038',cote='#ff8a1f',sd=-1):
    """sac de sport tenu à la main : corps rond, deux bouts de couleur, anses, fermeture ; aucun logo"""
    L=1.12; M=40; t=np.linspace(-1,1,31); V=[]; z0=-1.62; O=[]
    for q in t:
        g=np.clip((1-abs(q)**9),0,1)**.35 if abs(q)<1 else .0; mou=.03*math.sin(q*7+1); a=np.arange(M)/M*2*np.pi; y=.40*g*np.sign(np.cos(a))*np.abs(np.cos(a))**.82; z=.46*g*np.sign(np.sin(a))*np.abs(np.sin(a))**.82; z=np.maximum(z,-.40)+mou*(np.sin(a)>0)-.05*np.cos(q*1.6)*(np.sin(a)>.3); V.append(np.c_[np.full(M,q*L),y,z0+z])
    m=B.mat(s.n+'sac',corps,rough=.8,tissu='molleton'); F=B.tube_faces(31,M); O.append(B.obj(s.n+'sacs',np.vstack(V),F,m,s.I+7)); mb=B.mat(s.n+'sacb',cote,rough=.75); W=np.array(V)
    for i0,i1 in((3,7),(23,27)): X=W[i0:i1+1].copy(); c=np.array([0,0,z0]); X[:,:,1:]=(X[:,:,1:]-c[1:])*1.035+c[1:]; O.append(B.obj(s.n+'sacbande',X.reshape(-1,3),B.tube_faces(i1-i0+1,M)[:-2],mb,s.I+5))
    zp=np.array([W[i][M//4] for i in range(4,27)])+A(0,0,.012); O.append(B.tubes([(zp,.020)],B.mat(s.n+'sacz','#e5e7eb',rough=.4),s.n+'sacz',s.I+7))
    for y in(-.30,.30):                                                          # deux anses qui se rejoignent dans la main
        q=np.linspace(0,1,24); x=-.52+1.04*q; h=np.sin(q*np.pi)**.55; P=np.c_[x*(1-.55*h),y*(1-.86*h),z0+.30+(1.62-.30-.40)*h]; O.append(B.tubes([(P,.036)],mb,s.n+'anse',s.I+5,8))
    for o in O: s.hand[sd].append(('poing',o))
def ras_naturel(s,n,I,F,fonce,clair,h=.026,golfe=.095):
    """cheveux très courts : grain dans la matière, bord qui s'éclaircit poil par poil, golfes aux tempes (coupe de Nassim)"""
    o=dessous(s,n,I,F,fonce,h,.70); o.pass_index=I+1          # même couche que la peau : aucun trait noir au bord, juste la couleur
    v=B.getv(o).astype(float); x,y,z=v.T; ax=np.abs(x); e=z-np.interp(y,F[0],F[1])-golfe*B.ss1(.34,.60,ax)*B.ss1(.92,.70,ax)*(y<-.35)-.030*np.exp(-(x/.20)**2)*(y<-.5)+.020*np.sin(9*x+1)*(y<-.5)          # golfes aux tempes, front jamais tout droit
    at=o.data.attributes.new('bord','FLOAT','POINT'); at.data.foreach_set('value',np.float32(e)); m=o.data.materials[0]; nt=m.node_tree; N,L=nt.nodes.new,nt.links.new; tc=N('ShaderNodeTexCoord'); V=lambda e_,et,d=3.:bruit(nt,tc.outputs['Object'],e_,d,et); a,b,f=V(34,(1.5,.45,1.2)),V(9,(1,1,1)),V(60,(1.3,.6,1.2),2.); r=N('ShaderNodeValToRGB'); L((a*.75+b*.25).o,r.inputs[0])          # grain des cheveux courts, couchés vers l'avant
    for q,p_,h in zip((r.color_ramp.elements[0],r.color_ramp.elements[1]),(.36,.66),(fonce,clair)): q.position=p_; q.color=(*lin(h),1)
    P=nt.nodes['Principled BSDF']; L(r.outputs[0],P.inputs['Base Color']); q=N('ShaderNodeAttribute'); q.attribute_name='bord'; sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'],sp.inputs[0]); k=(TE.V(nt,q.outputs['Fac'])/.13+(f-.5)*2.4).sup(.55,.30).max(TE.V(nt,sp.outputs[1]).sup(-.46,.05)); w=N('ShaderNodeMix'); w.data_type='RGBA'; g=lambda S,n_,t_:[z_ for z_ in S if z_.name==n_ and z_.type==t_][0]; L(k.o,g(w.inputs,'Factor','VALUE')); g(w.inputs,'A','RGBA').default_value=(*s.sk,1); L(r.outputs[0],g(w.inputs,'B','RGBA')); L([z_ for z_ in w.outputs if z_.type=='RGBA'][0],P.inputs['Base Color']); return [o]          # au bord, les cheveux s'éclaircissent poil par poil
