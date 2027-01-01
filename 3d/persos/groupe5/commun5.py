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
def sans_encre(o,k=.42):
    """poils sans aucun trait d'encre entre eux : couleur pure, comme les yeux"""
    q=o.data.color_attributes['Col']; c=np.empty(4*len(o.data.vertices),np.float32); q.data.foreach_get('color',c); c[3::4]=0; q.data.foreach_set('color',c); nt=o.data.materials[0].node_tree; b=nt.nodes['Principled BSDF']; w=nt.nodes.new('ShaderNodeVertexColor'); w.layer_name='Col'; nt.links.new(w.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=k; [nt.links.remove(l) for l in list(b.inputs['Base Color'].links)]; b.inputs['Base Color'].default_value=(.02,.018,.016,1); return o
def meme_encre(o,ch):
    """quelques cheveux fins sur un crâne nu : même zone d'encre que la peau, donc aucun trait entre eux"""
    h=B.bpy.data.objects.get(ch.n+'head'); o.pass_index=h.pass_index if h else o.pass_index
    v=B.getv(o).astype(float); N=v-A(0,.05,-.05); N/=np.linalg.norm(N,axis=1)[:,None]; me=o.data; me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set_from_vertices(N.tolist()); return o          # éclairés comme le crâne : aucun relief à souligner
def peau_moustache(o):
    """moustache sans trait à l'intérieur ni entre les pointes et la lèvre : même éclairage que la peau autour"""
    v=B.getv(o).astype(float); N=np.c_[v[:,0]*1.6,np.full(len(v),-1.),(v[:,2]+.62)*.6]; N/=np.linalg.norm(N,axis=1)[:,None]; me=o.data; me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.normals_split_custom_set_from_vertices(N.tolist()); return o
def moustache(s,rng,T,nb=520,larg=.27,z0=-.585,tombe=.55,l=(.07,.11),w=(.006,.010),vol=.012,creux=.012,encre=True,bande=1.):
    """moustache en vrais poils, qui suit la lèvre du haut"""
    from scipy.spatial import cKDTree; v=s.v0; m=np.where((v[:,1]<-.55)&(np.abs(v[:,0])<.42)&(v[:,2]<-.36)&(v[:,2]>-.86))[0]; t_=cKDTree(v[m][:,[0,2]]); M=[]
    while len(M)<nb:
        x=rng.uniform(-larg,larg); a=abs(x)
        if a<creux: continue
        z=z0-tombe*a**1.5+rng.uniform(-.045,.030)*(1-.7*a/larg)*bande; q=v[m][t_.query([x,z],k=4)[1]].mean(0); D=unit(A(np.sign(x)*(.35 if encre else .0)+x*2.6,-.10,-1.)+rng.normal(0,.12,3)); ll=rng.uniform(*l)*(1-.25*a/larg); u=np.linspace(0,1,6); X=q+A(0,-.006,0)+np.outer(u*ll,D)+np.outer(np.sin(u*2.6)*vol*rng.uniform(.5,1.4),A(0,-1,0)); r=rng.uniform(*w); M.append((X,r*.6*(1.05-u),r*(1.05-u),A(0,-1,0),T[rng.integers(len(T))]*rng.uniform(.8,1.2)))
    if not encre: return suit_la_levre(s,(peau_moustache if s.ch.n.startswith('daron') else (lambda o:o))(sans_encre(teintees(M,s.ch.n+'poils',s.ch.I+1,rough=.55,spec=.25,M=4,fin=True))),len(M))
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
def dessin_nez(s,z=-.29,w=1.,force=1.):
    """petit nez bien lisible : trait doux sous le bout, deux narines, léger reflet dessus"""
    def fn(nt,x,y,zz,v):
        ax=x.abs(); av=(y*-1).sup(.86,.04); return [((zz-(z-.050)-x*x*4.5).abs().inf(.0095,.010)*ax.inf(.070*w,.02)*av,(1-.50*force,1-.68*force,1-.68*force)),(((ax-.075*w)*(ax-.075*w)*1.0+(zz-z+.036)*(zz-z+.036)*2.4).inf(.00052*w,.00022)*av,(1-.62*force,1-.78*force,1-.78*force)),((x*x+(zz-z-.03)*(zz-z-.03)).inf(.0016,.0016)*av,(1.16,1.18,1.20)),(((ax-.125*w).abs().inf(.008,.012))*(zz-z).abs().inf(.045,.02)*av,(1-.25*force,1-.36*force,1-.36*force))]
    peau_visage(s,fn)
@AC.acc
def nez_relief(s,z=-.33,w=1.,haut=.30,force=1.,bout=1.,cote=1,narines=1.):
    """le nez se lit de face et de loin : ombre simple d'un côté de l'arête, bout rond éclairé, aile du nez, narines, petite ombre dessous. z : hauteur du bout ; w : largeur ; haut : longueur de l'ombre vers les yeux"""
    def fn(nt,x,y,zz,v):
        ax=x.abs(); av=(y*-1).sup(.78,.07); X=x*cote; h=zz-z; F=lambda a,b,c:(1-a*force,1-b*force,1-c*force)
        t=((h*-1+haut)/(haut+.05)).max(0.).min(1.)                                # 0 en haut de l'arête, 1 au bout
        larg=t*(.105*w)+.034; om=(X-larg*.22).sup(0.,.018)*(X-larg-.018).inf(0.,.024)*(h-haut).inf(0.,.05)*h.sup(-.050,.018)*(t*.6+.4)
        aile=lambda q:((((q-.090*w)*(q-.090*w)+(h+.010)*(h+.010)*1.15).max(0.).op('POWER',.5)-.052*w).abs().inf(.0085,.009))*(q-.098*w).sup(0.,.02)*h.sup(-.050,.02)*h.inf(.045,.02)
        dess=(h+.074+x*x*2.2).abs().inf(.024,.020)*ax.inf(.115*w,.03); lig=(h+.055-x*x*3.2).abs().inf(.0095,.009)*ax.inf(.062*w,.022)
        nar=((ax-.062*w)*(ax-.062*w)+(h+.040-ax*.16)*(h+.040-ax*.16)*2.6).inf(.00060*w*narines,.00030)
        ref=((x+cote*.018)*(x+cote*.018)+(h-.030)*(h-.030)).inf(.0022*bout,.0022)
        return [(om*av,F(.52,.62,.60)),((1-om)*(x+cote*.012).abs().inf(.020,.020)*(h-haut*.8).inf(0.,.06)*h.sup(.03,.03)*av,(1+.12*force,1+.13*force,1+.14*force)),(dess*av,F(.20,.28,.28)),(aile(ax)*av,F(.52,.66,.64)),(lig*av,F(.46,.62,.60)),(nar*av,F(.62,.76,.74)),(ref*av,(1+.20*force,1+.22*force,1+.24*force))]
    peau_visage(s,fn)
@AC.acc
def dessin_oreille(s,r=.0085):
    """contour et creux de l'oreille, visibles de trois quarts"""
    from scipy.spatial import cKDTree
    v=s.face.v0; oq=s.c.get('oreille',1.); L={1:[],-1:[]}; I=s.I; c=tuple(B.lin(s.c['skin'])*np.array([.36,.24,.22]))
    for sd in(-1,1):
        m=v[v[:,0]*sd>.80]; t_=cKDTree(m[:,1:])
        def px(y,z): return np.array([sorted(m[i][:,0]*sd)[-1] for i in t_.query(np.c_[y,z],k=5)[1]])
        t=np.linspace(-.7,3.9,30); y,z=.085+.185*oq*np.cos(t)*.86,-.045+.250*oq*np.sin(t); L[sd].append((np.c_[sd*(px(y,z)+.006),y,z],r*np.clip(np.sin(np.linspace(0,1,30)*np.pi)*2.2,.2,1))); u=np.linspace(0,1,14); y,z=.075+oq*(.045+.055*np.sin(u*3)),-.06+oq*(.12-.26*u); L[sd].append((np.c_[sd*(px(y,z)+.006),y,z],r*.85*np.clip(np.sin(u*np.pi)*2.2,.2,1)))
        V=[];Fa=[];k=0
        for P,q in L[sd]: w=B.sweep(P,q,None,6,(0,.3,1)); V.append(w); Fa+=[tuple(i+k for i in g) for g in B.tube_faces(len(P),6)]; k+=len(w)
        V=np.vstack(V); s.face.parts.append(B.obj(s.n+'oreil%d'%sd,V,Fa,B.mat(s.n+'oreil',vcol=True,rough=.8),I+1,np.c_[np.tile(c,(len(V),1)),np.zeros(len(V))])); s.face.parts[-1]['cote']=sd
@AC.acc
def oreille_douce(s,force=1.):
    """creux de l'oreille en ombre douce peinte, sans aucun trait"""
    oq=s.c.get('oreille',1.)
    def fn(nt,x,y,z,v): ax=x.abs().sup(.86,.05); return [((((y-.10)*(y-.10)*(1/(.115*oq)**2)+(z+.02)*(z+.02)*(1/(.165*oq)**2))).inf(.75,.45)*ax,(1-.24*force,1-.33*force,1-.32*force))]
    peau_visage(s,fn)
@AC.acc
def boucles(s,col='#f0bd3c',r=(.046,.046,.066)):
    """boucles d'oreilles en goutte, accrochées au lobe"""
    f=s.face; oq=f.q['oreille']; q=B.grid((-.12,-.12,-.12),(.12,.12,.12),.010); v,F=B.mesh(B.ell(q[0],(0,0,0),r),q[1],.010); C=lin(col)[None]*(.75+.65*np.clip(v[:,2:3]/r[2]*.5+.5,0,1))
    for sd in(-1,1): f.parts.append(B.obj(s.n+'boucles%d'%sd,v+A(sd*(.965+.055*oq),.030,-.06-.235*oq-.105),F,B.mat(s.n+'boucles',vcol=True,rough=.25,spec=.9),s.I+1,np.c_[C,np.zeros(len(v))])); f.parts[-1]['cote']=sd
@AC.acc
def oreille_propre(s):
    """ni cheveux ni barbe peints sur l'oreille"""
    f=s.face; v=f.v0; x,y,z=v.T; oq=s.c.get('oreille',1.); d=np.minimum.reduce([(( (x-sd*(.96+.03*oq))/(.15*oq))**2+((y-.08)/(.26*oq))**2+((z+.05)/(.345*oq))**2) for sd in(-1,1)]); t=np.sqrt(np.clip(1-((y-.06)/1.03)**2-((z-.12)/1.05)**2,0,1))*.95; m=B.ss1(1.15,.95,d)*B.ss1(-.02,.03,np.abs(x)-t); a=f.head.data.color_attributes['Col']; c=np.empty(4*len(v),np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4); c[:,:3]=c[:,:3]*(1-m[:,None])+s.sk*m[:,None]; a.data.foreach_set('color',c.ravel())
def deux_mains(p,bal):
    """pose des deux mains qui tiennent un ballon devant soi, vues de face : paumes sur les côtés, doigts qui reviennent devant. Même contact calculé que mouvements/ballon_main.py. bal = (x, y, z du centre dans le repère du corps, rayon réel)"""
    import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); from mouvements import ballon_main as BM; C=A(*bal[:3]); cr=BM.creux(p); P={}
    for sd,c in((-1,'l'),(1,'r')):
        a=unit(A(-sd*.93,.16,.30)); d=A(-sd*.34,-.86,.30); d=unit(d-a*(d@a)); Y,Z=-a,-d; X=np.cross(Y,Z); W=C-X*cr[0]*sd-Y*(cr[1]-.012)-Z*cr[2]; T=W-p.J['s',sd]; pol=A(sd*1.,.55,-.45); l1,l2=1.80,1.50; D=np.linalg.norm(T); u=T/D; b=(l1*l1-l2*l2+D*D)/(2*D); h=math.sqrt(max(0,l1*l1-b*b)); E=u*b+unit(pol-u*(pol@u))*h; f=unit(T-E); P.update({'hand'+c:tuple(T),'elb'+c:tuple(pol),'handd'+c:tuple(-f*.55+d),'handx'+c:tuple(a),'main'+c:'relax'})
    return P
def peau_propre(p,qui=None):
    """peau d'une seule couleur : les projecteurs vert et rose de la scène ne la tachent plus, il reste une lumière douce et l'ombre dessinée"""
    i=np.round(p['Object Index']); em=p['Emission'][...,:3].sum(-1)>.0015; C=p['Combined'].copy(); al=np.maximum(p['Diffuse Color'][...,:3],0); lu=np.float32([.2126,.7152,.0722])
    for n in range(1,9):
        if qui is not None and n not in qui: continue          # seulement les seconds rôles (1/01/2027)
        m=(i//10==n)&(i%10==1)&~em
        if m.sum()<50: continue
        l=(np.maximum(C[m][:,:3],0)@lu)/np.maximum(al[m]@lu,.004); k=np.percentile(l,60); l=np.clip(k*(l/k)**.50,k*.62,k*1.18); C[m,:3]=al[m]*l[:,None]*np.float32([1.06,.985,.91])
        t=i==n*10+4          # l'intérieur du maillot, vu au col ou sous la manche : même tissu, à l'ombre (avant : petites taches rouge foncé)
        if t.sum()>200:
            r=(np.maximum(C[t][:,:3],0)@lu)/np.maximum(al[t]@lu,.004); md=np.percentile(r,60); k_=r<.30*md
            if k_.any(): y_,x_=np.where(t); af_=al[y_[k_],x_[k_]]; C[y_[k_],x_[k_],:3]=af_*md*.55*np.minimum(1,.16/np.maximum(af_@lu,.004))[:,None]          # tissu clair ou fluo : l'intérieur du col reste sombre, pas de tache qui brille
    p['Combined']=C; return p
def style_propre(st,qui=None):
    """style des seconds rôles (et des prochains persos) : peau_propre, à utiliser avec encrage=dict(scene=…,peau='simple')"""
    u=st.st; l=u.load; u.load=lambda T:peau_propre(l(T),qui)
    if 'load' in st.__dict__: st.load=u.load
    return st
