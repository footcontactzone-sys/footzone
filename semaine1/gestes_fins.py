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
    F=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(nz-1) for i in range(nx-1)]; m_=B.mat(nom,'#000000',rough=1.,spec=.0); b_=m_.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value=(*B.lin(col),1); b_.inputs['Emission Strength'].default_value=emit; B.obj(nom,V,F,m_,idx)          # couleur presque plate : les lumières roses et bleues ne brouillent pas le logo
    P=[(x,z) for z in(z0+.28,z1-.28) for x in np.linspace(x0+.3,x1-.3,7)]; t=np.linspace(0,2*np.pi,13); B.tubes([(np.c_[x+.11*np.cos(t),np.full(13,y-.26),z+.11*np.sin(t)],.035) for x,z in P],B.mat(nom+'oeil','#e8edf5',rough=.3,spec=.8),nom+'oeil',idx+1,6)
    return [(x0,y-.15,z1),(x1,y-.15,z1),(x1,y-.15,z0),(x0,y-.15,z0)]
def poche_glace():
    """vessie à glace : poche ronde en tissu bleu clair, plissée autour d'un bouchon blanc. Centre du dessous en (0,0,0), axe z"""
    nt,nr=96,26; a=np.linspace(0,2*np.pi,nt+1)[:-1]; V=[]; prof=[(0,-.30),(.35,-.33),(.72,-.27),(.98,-.08),(1.02,.10),(.92,.27),(.70,.40),(.46,.50),(.33,.58)]; s_=np.linspace(0,len(prof)-1,nr); R_=np.interp(s_,range(len(prof)),[p[0] for p in prof]); Z_=np.interp(s_,range(len(prof)),[p[1] for p in prof])
    from scipy.ndimage import gaussian_filter1d as gf; R_[1:]=gf(R_,1.2)[1:]; Z_=gf(Z_,1.2)
    for r,z,q in zip(R_,Z_,np.linspace(0,1,nr)): pl=max(0,q-.45)/.55; k=1+.085*pl*np.cos(13*a); V+=[(r*k_*np.cos(t),r*k_*np.sin(t),z+.03*pl*np.cos(13*t)) for t,k_ in zip(a,k)]
    F=[(j*nt+i,j*nt+(i+1)%nt,(j+1)*nt+(i+1)%nt,(j+1)*nt+i) for j in range(nr-1) for i in range(nt)]; o=B.obj('glace',V,F,B.mat('glace','#3d9fe6',rough=.55,emit=.05),98)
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
    outils.banc(XB,YB_,0.); g=poche_glace(); q=bache('bachebleue',XB-4.0,XB+7.5,8.3,13.0,59.85,'#1b55cf'); return dict(glace=g,coins=q)
import outils
JONG=.50          # une touche toutes les 0,5 s : le ballon monte à 30 cm, il ne cache jamais son visage
def e_banc():
    """fin du daron : assis sur le banc, la poche de glace sur le genou ; à côté, le petit frère jongle"""
    enseigne(0); F_=fins('banc',decor_banc); x,y=XB-2.40,YB_-.25
    pr=doux((T_-.22)/.30)*(1-doux((T_-1.12)/.42)); tr_=pr*math.sin(2*math.pi*6*T_); so_=doux((T_-1.15)/.35)*(1-doux((T_-1.50)/.30))          # il appuie sur la glace, ça pince (visage crispé, il tremble un peu), puis il relève la tête et souffle ; à la fin, exactement la pose de l'image validée
    K=dict(yaw=.22,hip=(0,-.10,HB),hipr=(-.16,0,0),chest=(.16+.10*pr,.0,-.02-.03*pr),head=(-.12+.24*pr-.10*so_,.05-.07*pr,-.10+.05*pr+.03*tr_),epaules=.10*pr,footl=(-.95,-2.75,0,0,-.30),footr=(1.05,-4.15,0,.0,.22),kneel=(-.30,-.5,1.),kneer=(.20,-.35,1.),mainr='genou',handdr=(-.9,-5.2,-6.6),handxr=(.117,.534,-.837),elbr=(1,.55,.1),mainl='genou',handdl=(.9,-5.6,-6.2),handxl=(-.117,.534,-.837),elbl=(-1,.55,.1),vers=dict(r=(('k',1),(GR[0]-.02*pr,GR[1],GR[2]-.15*pr)),l=(('k',-1),GL)))
    def prep(p,P):
        q=dict(P); V=q.pop('vers'); p.pose(dict(q,face={}),False); n=A(*p.world['k',1]); h=A(*p.world['h',1]); a=A(*p.world['a',1]); u=(n-h)/np.linalg.norm(n-h); w=(n-a)/np.linalg.norm(n-a); up=u*.30+w*.55+A(UPX,-TIL,.9); up/=np.linalg.norm(up); X=np.cross(up,A(0,1,0)); X/=np.linalg.norm(X); Y=np.cross(up,X); M=np.eye(4); M[:3,0],M[:3,1],M[:3,2]=X,Y,up; M[:3,:3]*=KG; M[:3,0]*=1+.07*pr; M[:3,1]*=1+.07*pr; M[:3,2]*=1-.15*pr; M[:3,3]=n+up*DG*(1-.10*pr)+A(.16,0,0); 
        for o in F_['glace']: o.matrix_world=Matrix(M.tolist())
        return P
    met2('daron',K,['AIE',(.22,.45,PINCE),(1.15,1.45,'AIE')],x,y,prep=prep); G['banc']=VC.objets([o for o in bpy.data.objects if o.name.split('.')[0] in('banc',)])
    # Karim, assis à côté, se moque de lui
    so=.022*math.sin(2*math.pi*4.2*T_)*(.35+.65*doux((T_-.45)/.3)); met2('karim',dict(yaw=-.30,hip=(0,-.05,HB-.12),hipr=(-.20,0,0),chest=(.02+so,.02,.10),head=(-.04+.05*pr+.6*so,.10-.03*pr,-.34-.10*pr),epaules=.05+abs(so)*3.2,regard=(-.8,-.10),footl=(-.40,-2.75,0,0,-.05),footr=(1.15,-2.55,0,0,.30),kneel=(-.30,-.5,1.),kneer=(.35,-.5,1.),mainl='genou',handdl=(.9,-5.6,-6.2),handxl=(-.117,.534,-.837),elbl=(-1.2,.30,.2),mainr='genou',handdr=(-.9,-5.2,-6.6),handxr=(.117,.534,-.837),elbr=(1,.55,.1),vers=dict(l=(('k',-1),GL),r=(('k',1),(.0,-.30,.75)))),[RETIENT,(1.42,1.62,R1.RI)],XB+2.15,YB_-.15,prep=lambda p,P:(MP.ajoute(p,'genou',(-1,1)),P)[1],clins=(.12,),ph=.6)
    # le petit frère jongle du pied droit
    u=(T_/JONG+.083)%1.; H_=u*JONG; vz=83*JONG/2; z=vz*H_-41.5*H_*H_; f_=lambda u:max(0.,1-min(u,1-u)/.55); yq=-.98; X0,Y0=XB+5.75,YB_-3.2
    def pf(u): fr=doux(f_(u)); return dict(yaw=yq,hip=(-.20,.16,-.10-.05*fr),hipr=(.0,-.04,-.05),chest=(.10,.05,.10),head=(.16+.05*fr,.0,.18),footl=(-.42,.18,0,0,-.10),footr=(.45,-1.05-1.35*fr,.15+1.15*fr,-.05,.06),handl=(-1.35,-.55,-1.75),elbl=(-.6,.9,-.3),mainl='ouverte',handdl=(-.55,-.45,-.45),handxl=(0,-.1,-1),handr=(1.20,.30,-1.95),elbr=(.6,.8,-.3),mainr='ouverte',handdr=(.55,-.25,-.55),handxr=(0,-.1,-1))
    p=P_('petit_frere')
    if 'jong' not in CONT and hasattr(p,'world'):          # le ballon part juste au-dessus du bout du pied levé
        V=points_pied(p,1,dict(pf(0.),loc=(X0,Y0,0.))); f0=tourne_(yq,0,-1,0); a_=V@f0; bo=V[a_>a_.max()-.40]; c0=bo.mean(0); d2=((V[:,:2]-c0[:2])**2).sum(1); CONT['jong']=(c0[0],c0[1],float((V[:,2]+np.sqrt(np.maximum(0,.66**2-d2)))[d2<.66**2].max()))
    met2('petit_frere',pf(u),R1.RI,X0,Y0,clins=(1.6,3.4),ph=.4); bouche_trous('petit_frere',{25:None,48:.3}); c0=CONT.get('jong',(0,-900,0)); ballon(c0[0],c0[1],c0[2]+z,rot=(-T_*5.,.2,.6))
    lum(XB+1,YB_-4,6); cx=XB+1.80; return dict(ombres_sol=ombres(ombres_debout('daron',1.4)+ombres_debout('karim',1.4)+ombres_debout('petit_frere',1.4)[:1]),cam=(cx,YB_-32.5,7.8),to=(cx,YB_,7.3),lens=33,trait=.34,bouge=['daron','petit_frere','ballon','karim'])
PINCE=dict(bi=-.13,bo=.04,ba=-.45,lu=.62,ls=.35,ll=.46,fur=1,nas=1,mw=.27,mo=.15,ol=1.2,cl=.0,cr=.0,teeth=2,grin=.8,jaw=.35)          # yeux serrés, dents serrées
RETIENT=dict(bi=.06,bo=.02,ba=.35,lu=.24,ll=.36,mw=.242,cl=.104,cr=.110,grin=.55,nas=.35)          # bouche fermée, coins qui montent, yeux plissés : il se retient de rire
HB=-2.6; KG=.94; DG=.62; GR=(.50,-1.20,1.20); GL=(.0,-.30,.75); TIL=1.05; UPX=-.42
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
def ombres(L):
    """ombres de contact, douces, posées au sol : (x, y, demi-largeur, demi-profondeur, angle) dans le monde. Un perso assis ou debout ne flotte plus. Dessinées au moment du style (trait.py), donc sans grain"""
    return [tuple(float(v) for v in o) for o in L]
def ombres_debout(c,k=1.):
    """sous chaque pied : plus petite quand le pied est levé"""
    p=P_(c); L=[]
    if isinstance(p,Faux): return L
    for sd in(-1,1): f=np.array(p.world['f',sd])[:3,:3]@A(0,-1,0) if ('f',sd) in p.world else A(0,-1,0); a=A(*p.world['a',sd]); g=max(.35,1-.55*max(0.,a[2]-.75)); L.append((a[0]+f[0]*.35,a[1]+f[1]*.35,.95*k*g,.60*k*g,math.atan2(f[1],f[0])))
    return L
def decor_part():
    av=set(bpy.data.objects); q=banderole('banderole',col='#6a24d6',**TIFO); M=Matrix.Rotation(VUE_A[2],4,'Z'); M.translation=(VUE_A[0],VUE_A[1],0)
    for o in bpy.data.objects:
        if o not in av: o.matrix_world=M
    return dict(coins=q)
def chemin_arbitre(t,v,x1=2.6,y1=.4,t1=1.917,c1=.62,c0=-.15):
    """il arrive de derrière, contourne Enzo par la droite (jamais au-dessus de ses jambes) et finit exactement à la place de l'image validée"""
    h=lambda u:c0+(c1-c0)*doux((u-1.25)/.66); x,y=x1,y1; n=60; d=(t1-t)/n
    for i in range(n): c=h(t1-(i+.5)*d); x-=math.sin(c)*v*d; y+=math.cos(c)*v*d
    return x,y,h(t)
def t_part():
    """fin du tribunal : l'arbitre en a marre, il s'en va avec un geste de la main ; Enzo, toujours par terre, réclame son penalty"""
    enseigne(0); fins('part',decor_part); TR[:]=VUE_A
    q,d,z=marcheur('arbitre',T_); v=.6167*12*K_(P_('arbitre'))[0]; x,y,cap=chemin_arbitre(T_,v); q['yaw']=q.get('yaw',0.)+cap; h=q.get('head',(0,0,0)); q['head']=(h[0]+.06,h[1]-.10,h[2]+.42)          # il regarde ailleurs, devant lui
    w_=max(0.,T_-.92); b_=doux((T_-.52)/.40); r_=.24*math.sin(2*math.pi*1.55*w_)*math.exp(-1.5*w_)*(1-doux((T_-1.60)/.28))          # la main part de l'épaule et balaie vers Enzo, paume vers le bas : « laisse tomber »
    mel=lambda u_,w_:tuple(float(i+(j-i)*b_) for i,j in zip(u_,w_)); bal=dict(h=mel((.55,-.75,.35),(2.70,.22,-.80+r_)),e=mel((1.,.3,-.6),(.10,.80,-.55)),d=mel((-.10,-.35,1.),(.78,.05,-.62+.9*r_)),x=mel((-.6,-.7,.0),(-.62,-.12,-.78)),m='ouverte')
    met3('arbitre',q,['blase'],x,y,z=z,L=(bal,),R=(dict(h=(.40,-1.38,-1.62),e=(.9,.7,-.2),d=(-.12,-.85,-.15),x=(-.95,.05,-.1),m='poing'),),clins=(FIN_A-.55,))
    lv=doux((T_-.12)/.42); a=.15*lv*math.sin(2*math.pi*1.55*(T_-1.92)); me=lambda u_,w_:tuple(float(i+(j-i)*lv) for i,j in zip(u_,w_)); P=dict(ENZ,hip=(0,.35,EH),yaw=.62,chest=(.16-.05*(1-lv),.0,-.06+.05*a),head=(-.10+.10*(1-lv),.05,.10+.3*a));          # il lève le bras, puis le secoue : « et mon penalty ? » ; à 1,92 s, la pose de l'image validée
    met3('enzo',P,[R1.CRI],-2.36,.8,L=(dict(h=EM,e=(1,.6,.1),d=(.80,-.55,-.04),x=(-.05,-.10,-1),m='ouverte'),),R=(dict(h=me((.85,-1.75,-.95),(.48,-1.35,1.14+a)),e=me((1.,.5,-.4),(.8,.1,-.5)),d=me((-.10,-.90,-.15),(.15+.5*a,-.55,.85)),x=me((-.5,-.2,-.8),(-.3,-.8,-.5)),m='ouverte'),)); lum(0,0,7); e=P_('enzo'); OS_=[]
    if not isinstance(e,Faux): h_=(A(*e.world['h',-1])+A(*e.world['h',1]))/2; t_=.62+VUE_A[2]; r_=np.array([[math.cos(t_),-math.sin(t_)],[math.sin(t_),math.cos(t_)]]); m_=h_[:2]+r_@A(-3.05,.25); OS_=ombres([(h_[0]-.2,h_[1]-.35,3.9,3.0,t_),(h_[0],h_[1]-.2,3.0,2.2,t_),(m_[0],m_[1]-.1,1.35,1.15,t_)]+ombres_debout('enzo',1.45)+ombres_debout('arbitre',1.55))
    return dict(ombres_sol=OS_,cam=(-.1,-27.2,8.4),to=(-.1,0.,6.55),lens=33,trait=.34,bouge=['arbitre','enzo'])
FIN_A=2.2; EH=-5.08; EM=(1.02,.42,-2.12)
# ------------------------------------------------------------------ Concours : le maillot sur un cintre, accroché au grillage ; tout le monde le regarde
Vide_=type('Vide__',(dict,),{}) if not type(PP).__name__=='Vide' else type(PP)
VUE_G=[-36.,8.,math.pi/2]          # le grillage du côté gauche, vu de l'intérieur : dans ce repère il est en y = 6
def decor_cintre():
    g=dict(globals()); T_=open(ICI_S+'/decor_int.py').read(); a=T_.index('def dessin(c1'); b=T_.index("def pend(L"); ANT_=D3_S+'/polices/Anton-Regular.ttf'; FA=lambda n:ImageFont.truetype(ANT_,n)
    g.update(mt=B.mat,FT=FA,extrude=outils.extrude); exec(T_[a:b],g); L=g['MAI']          # le même maillot que dans la vidéo (motif inventé, aucun logo)
    M0=Matrix.Translation((VUE_G[0],VUE_G[1],0))@Matrix.Rotation(VUE_G[2],4,'Z'); M_=M0@Matrix.Translation((CI['x'],5.55,CI['z']))@Matrix.Rotation(.05,4,'Y')@Matrix.Scale(CI['k'],4)@Matrix.Translation((-.12,0,-.50))
    for o in L: o.matrix_world=M_
    im=Image.new('RGB',(900,900),'#fde047'); d=ImageDraw.Draw(im); d.text((450,232),'MAILLOT',font=FA(208),fill='#dc2626',anchor='mm'); d.text((450,592),'À 0 €',font=FA(312),fill='#dc2626',anchor='mm'); im=np.array(im); yy,xx=np.mgrid[-1:1:900j,-1:1:900j]; rond=np.uint8(255*(np.hypot(xx,yy)<1.04)); qe=.90
    E_=[outils.extrude('etoile',[((1.18 if i%2 else .98)*math.cos(i*math.pi/18),(1.18 if i%2 else .98)*math.sin(i*math.pi/18)) for i in range(36)],0,.14,B.mat('eto','#fde047',emit=.25),173),quad('etoilef',[(-qe,-.012,-qe),(qe,-.012,-qe),(qe,-.012,qe),(-qe,-.012,qe)],texmat('eto1',np.dstack([im,rond]),em=np.uint8(im*.45),strength=.6,rough=.6,alpha=True),173)]
    for o in E_: o.matrix_world=M0@Matrix.Translation(ETO_)@Matrix.Rotation(-.10,4,'Y')@Matrix.Scale(CI['k']*.62,4)
    # le panneau de bois peint, pendu au grillage par deux ficelles, un peu de travers
    x0,x1,z0,z1=PAN; m_=B.mat('panneau','#4a0a2c',rough=.95,spec=.05); b_=m_.node_tree.nodes['Principled BSDF']; b_.inputs['Emission Color'].default_value=(*B.lin('#c4176b'),1); b_.inputs['Emission Strength'].default_value=.85
    cx,cz=(x0+x1)/2,(z0+z1)/2; MP=M0@Matrix.Translation((cx,5.60,cz))@Matrix.Rotation(PANR,4,'Y'); w,h=(x1-x0)/2,(z1-z0)/2; Q=[boxo('panneau',(0,0,0),(2*w,.16,2*h),m_,126)]; bo=B.mat('panbord','#ffd23f',rough=.7,emit=.35)
    Q+=[boxo('panbord',c,s_,bo,127) for c,s_ in(((0,-.05,h),(2*w+.24,.24,.24)),((0,-.05,-h),(2*w+.24,.24,.24)),((-w,-.05,0),(.24,.24,2*h)),((w,-.05,0),(.24,.24,2*h)))]+[tube([([(a*w*.72,0,h),(a*w*.62,.1,h+1.1)],.05)],1,B.mat('ficelle','#e9d9b0',rough=.9),'ficelle',128,1) for a in(-1,1)]
    for o in Q: o.matrix_world=MP
    l=env.light('cintre',tr_g(-3.,-6.,19.),tr_g(CI['x'],6.,CI['z']-2),LUX,(1,.95,.84),7); l.visible_camera=False; l2=env.light('cintre2',tr_g(0,-14.,15.),tr_g(0,3.,5.),LUX*1.5,(1,.93,.80),10); l2.visible_camera=False
    return dict(maillot=L)
import env
def tr_g(x,y,z): c_,s_=math.cos(VUE_G[2]),math.sin(VUE_G[2]); return (VUE_G[0]+c_*x-s_*y,VUE_G[1]+s_*x+c_*y,z)
CI=dict(x=.0,z=12.05,k=2.45); ETO_=(1.95,5.0,6.55); PAN=(-3.75,3.75,12.35,14.95); PANR=.03; LUX=1700.
def c_cintre():
    """fin du concours : le maillot accroché au grillage ; tout le monde lève la tête vers lui, le petit frère essaie de l'attraper"""
    enseigne(0); F_=fins('cintre',decor_cintre); TR[:]=VUE_G; G['maillot']=VC.objets(F_['maillot'][:2]) if F_ and not isinstance(PP,Vide_) else None; (G.pop('maillot') if G.get('maillot') is None else 0); so=.02*math.sin(2*math.pi*T_/2.4)
    def reg(c,x,y,yaw,ex,ph,L=('bas',),R=('bas',),he=(-.30,.0,.0),**k): met3(c,dict(DEB,yaw=yaw,chest=(-.08+so,.0,.0),head=he,**k),[ex],x,y,L=L,R=R,clins=() if 1.55<(ph*3)%2+.4<2.1 else ((ph*3)%2+.4,),ph=ph)          # jamais les yeux fermés sur la dernière image (couverture)
    hoche=lambda f,k,p0:k*math.sin(2*math.pi*(f*T_+p0)); reg('mehdi',-3.5,4.2,1.30,'content',.2,he=(-.05+hoche(.9,.035,.1),.0,.30+hoche(.5,.03,.3)),regard=(1.1,.05)); reg('gerant',-4.82,-.55,1.10,'surprise',.45,he=(-.06+hoche(1.2,.045,.5),.0,.56),regard=(1.1,.05))
    for o in bpy.data.objects:          # ses bras pendent : la ficelle du tablier traversait la manche (trait rouge, Kilyan 30/12)
        if o.name.startswith('gerant_cordt'): o.hide_render=True
    reg('nassim',3.95,4.3,-1.30,'surprise',.85,he=(-.14+hoche(.7,.04,.7),.0,-.30+hoche(.5,.03,.0)),regard=(-1.1,.2)); reg('ibrahim',4.92,.0,-1.25,'content',.55,he=(-.04+hoche(1.3,.05,.25),.0,-.46),regard=(-1.1,.0))
    a=.14*bat(.1,3.8,2.2); reg('petit_frere',-2.0,-3.2,math.pi-.12,'content',.7,L=(dict(h=(.05,-2.25,.98+a),e=(.9,.3,-.8),d=(.30,-.45,.90),x=(.10,-.90,-.45),m='index'),),R=('bas',),he=(-.42,.0,-.06),hip=(0,-.05,.10+.3*a))          # il montre le maillot du doigt, bras tendu du côté libre : sa main reste loin de Mehdi
    lum(0,-3,8,.55); OS_=ombres(sum([ombres_debout(c,1.4) for c in('mehdi','gerant','nassim','ibrahim','petit_frere')],[])); return dict(ombres_sol=OS_,cam=tr_l(0.,-29.5,8.9),to=tr_l(0.,0.,7.9),lens=33,trait=.34,bouge=['mehdi','gerant','nassim','ibrahim','petit_frere'])
def tr_l(x,y,z): return (x,y,z)
def bouche_trous(c,tailles):
    """rebouche les petits trous du maillot sous les bras (cachés tant que les bras pendent) : même matière, couleurs reprises des points voisins"""
    p=P_(c)
    if isinstance(p,Faux) or DR.get((c,'bouche')): return
    import bmesh; o=bpy.data.objects[c+'_top']; b=bmesh.new(); b.from_mesh(o.data); vu=set(); L=[]
    for e in b.edges:
        if not e.is_boundary or e in vu: continue
        pile=[e]; vu.add(e); g=[]
        while pile:
            x=pile.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_edges:
                    if y.is_boundary and y not in vu: vu.add(y); pile.append(y)
        L.append(g)
    n=0
    for g in L:
        if len(g) not in tailles or (tailles[len(g)] is not None and np.mean([v.co.z for x in g for v in x.verts])>tailles[len(g)]+min(np.mean([v.co.z for x in h for v in x.verts]) for h in L if len(h)==len(g))): continue
        F=[]; S_={v for x in g for v in x.verts}; c0=sum((v.co for v in S_),0*g[0].verts[0].co)/len(S_); w0=min(S_,key=lambda v:-sum(1 for k in v.link_edges if k in g)*0+(v.co-c0).length)
        for x in g:
            if w0 in x.verts: continue
            l_=x.link_loops[0]; t_=(l_.link_loop_next.vert,l_.vert,w0)          # dans l'autre sens que la face voisine : même côté dehors
            if b.faces.get(t_) is None: F.append(b.faces.new(t_))
        for f in F:
            f.smooth=True; vf=[k for v in f.verts for k in v.link_faces if k not in F][0]; f.material_index=vf.material_index
            for l in f.loops:
                m=next((k for k in l.vert.link_loops if k.face not in F),None)
                if m is not None:
                    for lay in b.loops.layers.uv.values(): l[lay].uv=m[lay].uv
                    for G_c in(b.loops.layers.color,b.loops.layers.float_color,b.loops.layers.float_vector):
                        for lay in G_c.values(): l[lay]=m[lay]
        n+=len(F)
    b.to_mesh(o.data); b.free(); o.data.update(); DR[c,'bouche']=1; print('TROUS',c,n,flush=True)
