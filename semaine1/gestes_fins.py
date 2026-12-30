# ------------------------------------------------------------------ LES FINS DANS LA SCÈNE (30/12, demande de Kilyan) : pas de fond sombre, logo et FOOTZONE.APP sur un objet du décor
# e_banc (le daron), t_part (le tribunal), c_cintre (le concours). Les supports (bâche, panneau…) sont vides en 3D : le vrai logo est posé dessus au montage (fins.py)
import hashlib; VERS=hashlib.md5(open(ICI_S+'/gestes_fins.py','rb').read()).hexdigest()          # le fichier a changé : on reconstruit
if 'FINS' not in globals(): FINS={}
CONT={}
def fins(cle,fait=None):
    """montre les objets d'une fin et cache ceux des autres ; construits une seule fois"""
    if fait and (*FINS.get(cle,()),0,0,0)[2]!=VERS: [bpy.data.objects.remove(o) for o in FINS.pop(cle,(0,[],0))[1]]; av=set(bpy.data.objects); r=fait(); FINS[cle]=(r,[o for o in bpy.data.objects if o not in av],VERS)
    for k,(r,L,*_v) in FINS.items():
        for o in L: o.hide_render=k!=cle
    return FINS[cle][0] if cle in FINS else None
def bache(nom,x0,x1,z0,z1,y,col,emit=.85,idx=126,pli=.10):
    """bâche tendue sur le grillage, un peu ondulée, avec des œillets et des attaches ; rend ses quatre coins"""
    nx,nz=61,17; X=np.linspace(x0,x1,nx); Z=np.linspace(z0,z1,nz); u=(X-x0)/(x1-x0); V=[]; 
    for j,z in enumerate(Z):
        v=j/(nz-1); fl=.16*np.sin(np.pi*u*4)**2*(1-v) if 0 else 0*u; V+=[(x,y-.10-pli*(np.sin(9*a*np.pi+2*v)*.5+.5)*(.35+.65*np.sin(np.pi*v)),z-.10*np.sin(np.pi*a*5)**2*(v>.99)) for x,a in zip(X,u)]
    F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)]; m_=B.mat(nom,'#0a1c45',rough=.95,spec=.05); b_=m_.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value=(*B.lin(col),1); b_.inputs['Emission Strength'].default_value=emit; B.obj(nom,V,F,m_,idx)          # couleur presque plate : les lumières roses et bleues ne brouillent pas le logo
    P=[(x,z) for z in(z0+.28,z1-.28) for x in np.linspace(x0+.3,x1-.3,7)]; t=np.linspace(0,2*np.pi,13); B.tubes([(np.c_[x+.11*np.cos(t),np.full(13,y-.26),z+.11*np.sin(t)],.035) for x,z in P],B.mat(nom+'oeil','#e8edf5',rough=.3,spec=.8),nom+'oeil',idx+1,6)
    return [(x0,y-.15,z1),(x1,y-.15,z1),(x1,y-.15,z0),(x0,y-.15,z0)]
def poche_glace():
    """vessie à glace : poche ronde en tissu bleu clair, plissée autour d'un bouchon blanc. Centre du dessous en (0,0,0), axe z"""
    nt,nr=96,26; a=np.linspace(0,2*np.pi,nt+1)[:-1]; V=[]; prof=[(0,-.30),(.35,-.33),(.72,-.27),(.98,-.08),(1.02,.10),(.92,.27),(.70,.40),(.46,.50),(.33,.58)]; s_=np.linspace(0,len(prof)-1,nr); R_=np.interp(s_,range(len(prof)),[p[0] for p in prof]); Z_=np.interp(s_,range(len(prof)),[p[1] for p in prof])
    from scipy.ndimage import gaussian_filter1d as gf; R_[1:]=gf(R_,1.2)[1:]; Z_=gf(Z_,1.2)
    for r,z,q in zip(R_,Z_,np.linspace(0,1,nr)): pl=max(0,q-.45)/.55; k=1+.085*pl*np.cos(13*a); V+=[(r*k_*np.cos(t),r*k_*np.sin(t),z+.03*pl*np.cos(13*t)) for t,k_ in zip(a,k)]
    F=[(j*nt+i,j*nt+(i+1)%nt,(j+1)*nt+(i+1)%nt,(j+1)*nt+i) for j in range(nr-1) for i in range(nt)]; o=B.obj('glace',V,F,B.mat('glace','#3d9fe6',rough=.55,emit=.05),123)
    t=np.linspace(0,2*np.pi,41)[:-1]; W=[]; L=[(.36,.52),(.40,.56),(.40,.74),(.34,.80),(.0,.81)]; [W.extend([(r*(1+.05*np.cos(14*x))*np.cos(x) if 0<i<3 else r*np.cos(x),r*(1+.05*np.cos(14*x))*np.sin(x) if 0<i<3 else r*np.sin(x),z) for x in t]) for i,(r,z) in enumerate(L)]
    c=B.obj('glacebou',W,[(j*40+i,j*40+(i+1)%40,(j+1)*40+(i+1)%40,(j+1)*40+i) for j in range(4) for i in range(40)],B.mat('glacebou','#f4f7fb',rough=.4,emit=.10),98)
    T_f=[]; f0=math.radians(68); C_=np.c_[R_,Z_]; i0=int(np.argmax(R_)); arc=np.r_[0,np.cumsum(np.hypot(*np.diff(C_[i0:],axis=0).T))]          # un flocon blanc imprimé sur le dessus : on comprend tout de suite que c'est de la glace
    def su_(dx,dz): q=.30+dz; r=np.interp(q,arc,R_[i0:]); z=np.interp(q,arc,Z_[i0:]); a_=f0-dx/max(r,.3); return ((r+.028)*np.cos(a_),(r+.028)*np.sin(a_),z+.022)
    for i in range(6):
        c_,s_i=math.cos(i*math.pi/3+.52),math.sin(i*math.pi/3+.52); L_=np.linspace(0,.28,9); T_f.append((np.array([su_(l*c_,l*s_i) for l in L_]),.028))
        for g in(-1,1): d_,e_=math.cos(i*math.pi/3+.52+g*.8),math.sin(i*math.pi/3+.52+g*.8); T_f.append((np.array([su_(.15*c_+l*d_,.15*s_i+l*e_) for l in np.linspace(0,.10,5)]),.022))
    return o,c,B.tubes(T_f,B.mat('flocon','#ffffff',rough=.6,emit=.5),'flocon',98,6)
XB,YB_=17.2,56.6          # le banc, contre le grillage du fond (loin du but, devant le mur tagué)
def decor_banc():
    outils.banc(XB,YB_,0.); g=poche_glace(); q=bache('bachebleue',XB-4.6,XB+6.9,8.35,12.95,59.85,'#1b55cf'); return dict(glace=g,coins=q)
import outils
JONG=.50          # une touche toutes les 0,5 s : le ballon monte à 30 cm, il ne cache jamais son visage
def e_banc():
    """fin du daron : assis sur le banc, la poche de glace sur le genou ; à côté, le petit frère jongle"""
    enseigne(0); F_=fins('banc',decor_banc); x,y=XB-2.15,YB_-.25; K=dict(yaw=.22,hip=(0,-.10,HB),hipr=(-.16,0,0),chest=tj((.16,.0,-.02),(1.3,1.7,(.10,.0,-.10))),head=tj((-.02,.05,-.10),(1.3,1.7,(-.02,.04,-.42)),(3.0,3.5,(-.02,.06,-.10))),footl=(-.95,-2.75,0,0,-.30),footr=(1.05,-4.15,0,.0,.22),kneel=(-.30,-.5,1.),kneer=(.20,-.35,1.),mainr='genou',handdr=(-.9,-5.2,-6.6),handxr=(.117,.534,-.837),elbr=(1,.55,.1),mainl='genou',handdl=(.9,-5.6,-6.2),handxl=(-.117,.534,-.837),elbl=(-1,.55,.1),vers=dict(r=(('k',1),GR),l=(('k',-1),GL)))
    def prep(p,P):
        q=dict(P); V=q.pop('vers'); p.pose(dict(q,face={}),False); n=A(*p.world['k',1]); h=A(*p.world['h',1]); a=A(*p.world['a',1]); u=(n-h)/np.linalg.norm(n-h); w=(n-a)/np.linalg.norm(n-a); up=u*.35+w+A(-.35,-TIL,.9); up/=np.linalg.norm(up); X=np.cross(up,A(0,1,0)); X/=np.linalg.norm(X); Y=np.cross(up,X); M=np.eye(4); M[:3,0],M[:3,1],M[:3,2]=X,Y,up; M[:3,:3]*=KG; M[:3,3]=n+up*DG; 
        for o in F_['glace']: o.matrix_world=Matrix(M.tolist())
        return P
    met2('daron',K,['AIE',(3.1,3.5,'AIE')],x,y,prep=prep,clins=(.9,2.6)); G['banc']=VC.objets([o for o in bpy.data.objects if o.name.split('.')[0] in('banc',)])
    # Karim, assis à côté, se moque de lui
    so=.03*bat(.2,1.4,3.6)+.03*bat(2.2,3.6,3.6); met2('karim',dict(yaw=-.30,hip=(0,-.05,HB-.05),hipr=(-.20,0,0),chest=(.02+so,.02,.10),head=(-.04+so,.10,-.34),epaules=abs(so)*1.6,footl=(-.62,-2.95,0,0,-.05),footr=(1.05,-2.55,0,0,.30),kneel=(-.10,-.5,1.),kneer=(.35,-.5,1.),mainl='genou',handdl=(.9,-5.6,-6.2),handxl=(-.117,.534,-.837),elbl=(-1,.55,.1),mainr='genou',handdr=(-.9,-5.2,-6.6),handxr=(.117,.534,-.837),elbr=(1,.55,.1),vers=dict(l=(('k',-1),GL),r=(('k',1),(.0,-.30,.75)))),R1.RI,XB+2.05,YB_-.15,prep=lambda p,P:(MP.ajoute(p,'genou',(-1,1)),P)[1],clins=(1.2,2.9),ph=.6)
    # le petit frère jongle du pied droit
    u=(T_/JONG+.5)%1.; H_=u*JONG; vz=83*JONG/2; z=vz*H_-41.5*H_*H_; f_=lambda u:max(0.,1-min(u,1-u)/.34); yq=-.42; X0,Y0=XB+4.95,YB_-3.5
    def pf(u): fr=doux(f_(u)); return dict(yaw=yq,hip=(-.24,.14,-.10-.05*fr),hipr=(.0,-.04,-.05),chest=(.12,.05,.05),head=(.20+.05*fr,.0,-.05),footl=(-.42,.18,0,0,-.22),footr=(.58,-.95-1.45*fr,.12+1.08*fr,-.10,.10),handl=(-1.75,-.45,-1.55),elbl=(-.5,.9,-.4),mainl='ouverte',handdl=(-.8,-.35,-.25),handxl=(0,-.1,-1),handr=(1.25,.10,-1.95),elbr=(.5,.9,-.4),mainr='ouverte',handdr=(.8,-.35,-.25),handxr=(0,-.1,-1))
    p=P_('petit_frere')
    if 'jong' not in CONT and hasattr(p,'world'):          # le ballon part juste au-dessus du bout du pied levé
        V=points_pied(p,1,dict(pf(0.),loc=(X0,Y0,0.))); f0=tourne_(yq,0,-1,0); a_=V@f0; bo=V[a_>a_.max()-.40]; c0=bo.mean(0); d2=((V[:,:2]-c0[:2])**2).sum(1); CONT['jong']=(c0[0],c0[1],float((V[:,2]+np.sqrt(np.maximum(0,.66**2-d2)))[d2<.66**2].max()))
    met2('petit_frere',pf(u),R1.RI,X0,Y0,clins=(1.6,3.4),ph=.4); c0=CONT.get('jong',(0,-900,0)); ballon(c0[0],c0[1],c0[2]+z,rot=(-T_*5.,.2,.6))
    lum(XB+1,YB_-4,6); cx=XB+1.20; return dict(cam=(cx,YB_-29.5,7.6),to=(cx,YB_,7.15),lens=33,trait=.34,bouge=['daron','petit_frere','ballon','karim'])
HB=-2.6; KG=1.12; DG=.86; GR=(.34,-.30,1.92); GL=(.0,-.30,.75); TIL=.55
# ------------------------------------------------------------------ « Le tribunal du city » : l'arbitre s'en va, Enzo réclame toujours ; derrière, les gars tiennent une banderole
from mouvements import marche_ballon as MBA
def marcheur(c,t):
    """marche normale validée (sans ballon) : pose au temps t (secondes) et distance parcourue"""
    if isinstance(P_(c),Faux): return {},0.,0.          # décor vide
    k=(c,'marche')
    if k not in DR: DR[k]=MBA.acteur()(P_(c),(0.,0.))
    q=dict(DR[k].P(t*12.)); q.pop('lag',None); l=q.pop('loc'); return q,-l[1]*K_(P_(c))[0],l[2]
def banderole(nom,x0,x1,z0,z1,y,col):
    """banderole de supporters : deux hampes, le tissu entre les deux, un peu creusé ; rend ses quatre coins"""
    nx,nz=61,21; V=[]
    for j in range(nz):
        v=j/(nz-1)
        for i in range(nx): u=i/(nx-1); V.append((x0+(x1-x0)*u,y-.22*math.sin(3*math.pi*u+1.2*v)*(1-abs(2*u-1)**6),z0+(z1-z0)*v-.16*math.sin(math.pi*u)*(1 if v>.5 else .6)))
    m_=B.mat(nom,'#160a33',rough=.95,spec=.05); b_=m_.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value=(*B.lin(col),1); b_.inputs['Emission Strength'].default_value=.85; B.obj(nom,V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)],m_,126)
    tube([([(x,y+.05,3.),(x,y+.05,z1+.9)],.17) for x in(x0,x1)],1,B.mat(nom+'hampe','#e9d9b0',rough=.7),nom+'hampe',127,2); return [(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0)]
TIFO=dict(x0=-11.2,x1=4.6,z0=9.7,z1=15.6,y=29.)
def decor_part():
    av=set(bpy.data.objects); q=banderole('banderole',col='#6a24d6',**TIFO); M=Matrix.Rotation(VUE_A[2],4,'Z'); M.translation=(VUE_A[0],VUE_A[1],0)
    for o in bpy.data.objects:
        if o not in av: o.matrix_world=M
    return dict(coins=q)
def t_part():
    """fin du tribunal : l'arbitre en a marre, il s'en va avec un geste de la main ; Enzo, toujours par terre, réclame son penalty"""
    enseigne(0); fins('part',decor_part); TR[:]=VUE_A
    q,d,z=marcheur('arbitre',T_); cap=.36; xf,yf=2.85,-2.8; D=FIN_A-T_; v=.6167*12*K_(P_('arbitre'))[0]; x,y=xf-math.sin(cap)*v*D,yf+math.cos(cap)*v*D; q['yaw']=q.get('yaw',0.)+cap; h=q.get('head',(0,0,0)); q['head']=(h[0]+.10,h[1]+.05,h[2]-.30); w=.10*bat(FIN_A-1.1,FIN_A+.2,2.2)
    met3('arbitre',q,['SERIEUX' if 0 else 'blase'],x,y,z=z,L=(dict(h=(1.05,-.30+w,.70+w),e=(1.,.35,-.7),d=(.25,.10+w,1),x=(-.55,.80,0),m='ouverte'),),R=None,clins=())
    a=.14*bat(.0,FIN_A+1,2.6); P=dict(ENZ,yaw=.62,chest=(.16,.0,-.06),head=(-.10,.05,.10+.3*a)); met3('enzo',P,[R1.CRI],-2.95,.8,L=(POS,),R=(dict(h=(.60,-1.35,1.10+a),e=(.8,.1,-.5),d=(.15,-.55,.85),x=(-.3,-.8,-.5),m='ouverte'),)); lum(0,0,7)
    return dict(cam=(-.1,-27.2,8.4),to=(-.1,0.,6.55),lens=33,trait=.34,bouge=['arbitre','enzo'])
FIN_A=2.2
