"""Outils du groupe 5 (seconds rôles : daronne, daron, petit frère, recruteur, arbitre, gérant du snack). Même base que les groupes 1 à 4 ; en plus : l'âge (rides, cernes, cheveux gris) et des cheveux peignés génériques."""
from commun4 import *
def peigne(BO,fl,T,rng,nb=2200,l=(.20,.36),h=(.010,.09),w=(.008,.013),zmin=-.6,gris=0.,TG=(),vague=(.03,4.),j=.10,exclu=None,fin=18,garde=None):
    """cheveux peignés : BO(x,y,z) hauteur au-dessus du bord, fl(q,t,p) direction, gris = part de cheveux gris (nombre ou fonction de p)"""
    L=[]
    for i,p in dirs(nb,zmin):
        e=float(BO(*p))
        if e<rng.uniform(-.03,.05) or (exclu and exclu(p)) or (garde and rng.uniform()>garde(p)): continue
        k=float(B.ss1(0,.26,e)); hau=float(B.ss1(.30,.95,p[2])); d=rng.normal(0,j,3); ll=(l[0]+(l[1]-l[0])*(.35*k+.65*hau))*rng.uniform(.8,1.2); hh=(h[0]+(h[1]-h[0])*k*(.35+.65*hau))*rng.uniform(.75,1.2)
        P=flux(p,lambda q,t:unit(np.asarray(fl(q,t,p),float))+d,ll,lambda t:.008+hh*math.sin(min(1,t*1.2+.2)*math.pi*.72),fin,-9,(vague[0]*rng.uniform(.4,1.3),rng.uniform(.7,1.3)*vague[1],p[0]*4+rng.uniform(0,1.5)))
        g=gris(p) if callable(gris) else gris; c=TG[rng.integers(len(TG))] if len(TG) and rng.uniform()<g else T[i%len(T)]; ww=(w[0]+(w[1]-w[0])*k)*rng.uniform(.75,1.3); L.append((P,effile(fin,ww*.5,.4,.2),effile(fin,ww,.4,.22),nor(P[fin//2]),c*rng.uniform(.80,1.25)))
    return L
def moustache(s,rng,T,nb=520,larg=.27,z0=-.585,tombe=.55,l=(.07,.11),w=(.006,.010),vol=.012,creux=.012,encre=True):
    """moustache en vrais poils, qui suit la lèvre du haut"""
    from scipy.spatial import cKDTree; v=s.v0; m=np.where((v[:,1]<-.55)&(np.abs(v[:,0])<.42)&(v[:,2]<-.36)&(v[:,2]>-.86))[0]; t_=cKDTree(v[m][:,[0,2]]); M=[]
    while len(M)<nb:
        x=rng.uniform(-larg,larg); a=abs(x)
        if a<creux: continue
        z=z0-tombe*a**1.5+rng.uniform(-.045,.030)*(1-.5*a/larg); q=v[m][t_.query([x,z],k=4)[1]].mean(0); D=unit(A(np.sign(x)*(.35 if encre else .0)+x*2.6,-.10,-1.)+rng.normal(0,.12,3)); ll=rng.uniform(*l)*(1-.25*a/larg); u=np.linspace(0,1,6); X=q+A(0,-.006,0)+np.outer(u*ll,D)+np.outer(np.sin(u*2.6)*vol*rng.uniform(.5,1.4),A(0,-1,0)); r=rng.uniform(*w); M.append((X,r*.6*(1.05-u),r*(1.05-u),A(0,-1,0),T[rng.integers(len(T))]*rng.uniform(.8,1.2)))
    if not encre: o=teintees([(X,a_,b_,N,np.c_[np.tile(c,(len(X),1))]) for X,a_,b_,N,c in M],s.ch.n+'poils',s.ch.I+1,rough=.55,spec=.25,M=4,fin=True); q=o.data.color_attributes['Col']; c=np.empty(4*len(o.data.vertices),np.float32); q.data.foreach_get('color',c); c[3::4]=0; q.data.foreach_set('color',c); nt=o.data.materials[0].node_tree; b=nt.nodes['Principled BSDF']; w=nt.nodes.new('ShaderNodeVertexColor'); w.layer_name='Col'; nt.links.new(w.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.50; [nt.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value=(.02,.018,.016,1); return suit_la_levre(s,o,len(M))          # poils clairs : pas d'encre entre eux
    return suit_la_levre(s,teintees(M,s.ch.n+'poils' if hasattr(s.ch,'n') else 'poils',s.ch.I+1,rough=.55,spec=.25,M=4,fin=True),len(M))
@AC.acc
def rides(s,front=0.,oeil=0.,cerne=0.,naso=0.,couleur=(.66,.52,.50),h=.0):
    """l'âge, dessiné dans la peau : lignes du front, patte d'oie, cernes, plis du nez à la bouche (0 = rien, 1 = marqué)"""
    def fn(nt,x,y,z,v):
        ax=x.abs(); av=(y*-1).sup(.35,.12); O=[]; c=lambda f:tuple(1-(1-q)*f for q in couleur)
        if front:
            for i,z0 in enumerate((.46,.56,.66)): O.append(((z-z0-h+x*x*.10-(x*(7.+i)+i).op('SINE')*.010).abs().inf(.009,.008)*ax.inf(.40-.05*i,.12)*av,c(front)))
        if oeil:
            for p_,z0 in((.42,.030),(.02,.004),(-.42,-.030)): O.append(((z-z0-(ax-.62)*p_).abs().inf(.007,.007)*ax.sup(.63,.03)*ax.inf(.76,.05)*y.inf(-.1,.1),c(oeil)))
        if cerne: O+=[((z+.165-(ax-.37)*(ax-.37)*.9).abs().inf(.012,.022)*ax.sup(.20,.05)*ax.inf(.54,.06)*av,c(cerne)),((z+.115).abs().inf(.045,.05)*ax.sup(.20,.08)*ax.inf(.54,.08)*av,c(cerne*.45))]
        if naso: O.append(((ax-.165+(z+.42)*.42).abs().inf(.010,.016)*z.inf(-.43,.05)*z.sup(-.70,.08)*av,c(naso)))
        return O
    peau_visage(s,fn)
@AC.acc
def anneaux(s,col='#e2b03a',r=.075,z=-.36,ep=.013):
    f=s.face; t=np.linspace(0,2*np.pi,33); o=s.c.get('oreille',1.)
    for sd in(-1,1): f.parts.append(B.tubes([(np.c_[np.full(33,sd*(.985+.03*o))+.02*sd*np.sin(t),.045+np.sin(t)*r*.75,z+np.cos(t)*r],ep)],B.mat(s.n+'anneaux',col,rough=.25,spec=.9),s.n+'anneaux%d'%sd,s.I+7,8)); f.parts[-1]['cote']=sd
