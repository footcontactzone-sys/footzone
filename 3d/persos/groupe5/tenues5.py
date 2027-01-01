"""Tenues et objets des seconds rôles : claquettes-chaussettes, veste d'intérieur, costume trop grand, maillot trop grand, tablier, torchon, téléphone, carnet, stylo, carton. Aucun logo."""
from commun5 import *
import kevin          # sifflet et petit ventre (déjà validés)
def retire(s,*noms):
    for q in [q for q in s.skinned if q['o'].name.split('.')[0] in [s.n+k for k in noms] and not (q['o'].name.split('.')[0]==s.n+'bas' and q['kind']=='legs')]:          # « bas » : la bande du sweat, jamais le pantalon
        s.skinned.remove(q); B.bpy.data.objects.remove(q['o'])
def boite(p,c,h,r=.012): return B.box(p,c,h,r)
def tenir(s,sd,main,nom,V,F,mat,idx): s.hand[sd].append((main,B.obj(s.n+nom,V,F,mat,s.I+idx)))
def pave(c,h,pas=.012,r=.012): c,h=A(*c),A(*h); q=B.grid(tuple(c-h-.04),tuple(c+h+.04),pas); return B.mesh(B.box(q[0],tuple(c),tuple(h),r),q[1],pas)
@AC.acc
def claquettes(s,sem='#2a2d38',bride='#2a2d38',chaussette='#f3f3f0'):
    """claquettes : semelle épaisse, large bride unie ; chaussettes blanches dedans"""
    for sd in(-1,1):
        L=[]
        for o,v in s.foot[sd]:
            nm=o.name.split('.')[0][len(s.n):]
            if nm in('lacets','trait','cramp'): B.bpy.data.objects.remove(o); continue
            if nm=='shoe': o.data.materials[0]=B.mat(s.n+'chaussette',chaussette,rough=.95,tissu='cotes',k=.5)
            if nm=='sole': o.data.materials[0]=B.mat(s.n+'semelle',sem,rough=.75); v=v.copy(); v[:,0]*=1.10; v[:,1]=-.18+(v[:,1]+.18)*1.05
            L.append((o,v))
        p,lo,h=B.grid((-.60,-1.35,-.45),(.60,.62,.40),.022); x,y,z=p[...,0],p[...,1],p[...,2]; q=np.stack([x-sd*.05*B.ss1(0,-1.2,y),y,z],-1); u=B.su(B.ell(q,(0,.20,-.10),(.25,.34,.34)),B.ell(q,(0,-.58,-.235),(.275,.56,.19)),.28); u=B.su(u,B.ell(q,(sd*-.05,-.25,-.08),(.20,.40,.20)),.12); d=np.maximum(np.maximum(u-.062,-(u-.012)),np.maximum(np.abs(y+.58+.10*np.abs(x))-.235,-.34-z)); o=B.obj(s.n+'bride',*B.mesh(d,lo,h),B.mat(s.n+'bride',bride,rough=.6),s.I+9); L.append((o,B.getv(o).astype(float))); s.foot[sd]=L
def nuque(s):
    """tissu du haut sur la nuque, là où le bas du cou perçait"""
    q=np.linspace(-.62,.62,40); C=[np.c_[q,yb-c_*q**2,np.full(40,zb)-e_*q**2] for zb,yb,c_,e_ in((8.40,.42,.5,.0),(8.55,.45,.6,.02),(8.56,.50,.62,.02),(8.40,.535,.62,.05),(8.22,.590,.60,.08),(8.06,.630,.60,.10),(7.92,.600,.60,.14))]
    s.lie(B.obj(s.n+'nuque',np.vstack(C),B.grid_faces(7,40),B.bpy.data.materials[s.n+'top'],s.I+4),'chest')
@AC.acc
def sans_capuche(s,col=None,blanc=False):
    """haut ras du cou (ou col de chemise blanche) à la place de la capuche"""
    retire(s,'capuche','cord'); nuque(s); q=np.linspace(0,2*np.pi,65); ey=.07-.41*np.cos(q); s.lie(B.tubes([(np.c_[.435*np.sin(q),ey,8.42+.15*(ey-.07)/.40],.070)],B.mat(s.n+'rasc',col or s.c['top'],rough=.9,tissu='cotes'),s.n+'rasc',s.I+5),'chest')
def veste_libre(s,o,N,M,r=(.60,.52)):
    """le bas de la veste passe par-dessus les cuisses quand un genou se lève, il ne les traverse plus"""
    base=s.pose
    def poser(P,peau=True):
        base(P,peau); v=B.getv(o).astype(float); v0=v.copy(); k=getattr(s,'k',1.); C=[(np.array(s.world['h',sd],float),np.array(s.world['k',sd],float)) for sd in(-1,1)]; d=np.zeros((N,M,3)); bas=B.ss1(0,.25,np.linspace(0,1,N))[:,None]
        for _ in range(26):
            v=v0+d.reshape(-1,3); q=np.zeros_like(v)
            for a,b in C:
                u=b-a; t=np.clip((v-a)@u/(u@u),-.05,1.1); w=v-a-np.outer(t,u); l=np.linalg.norm(w,axis=1)+1e-6; R_=(r[0]+(r[1]-r[0])*np.clip(t,0,1)); q+=w/l[:,None]*np.clip(R_-l,0,.12)[:,None]
            d+=q.reshape(N,M,3)*bas[...,None]; e=np.pad(d,((1,1),(1,1),(0,0)),mode='edge'); d=.5*d+.5*(e[:-2,1:-1]+e[2:,1:-1]+e[1:-1,:-2]+e[1:-1,2:])/4; d*=bas[...,None]**.15
        B.setv(o,v0+d.reshape(-1,3)); o.data.update()
    s.pose=poser
def PHI(surf,u1,f1,dans):
    """angle, autour du bras, du creux du coude"""
    a=np.linspace(0,2*np.pi,181); Q=surf(np.full(181,1.8),a); return float(a[int(np.argmax(Q@dans))])
def manches_veste(s,mt,chemise):
    """manches de veste en tissu souple (26/12) : une seule surface de l'épaule au poignet, coude arrondi, trois plis qui partent du creux du coude, bout ourlé et fermé sur un poignet de chemise. Reposées à chaque pose."""
    base=s.pose; q=objet(s,'top'); n,I=s.n,s.I; g=s.c.get('carrure',{}).get('br',1.); M={}; NA=48; ph=np.linspace(0,2*np.pi,NA,endpoint=False)
    BV=((3.05,.302),(3.17,.308),(3.215,.305),(3.222,.290),(3.19,.268),(3.08,.252)); BC=((3.04,.246),(3.20,.246),(3.335,.245),(3.355,.232),(3.342,.205),(3.27,.120)); F_=lambda k:[(i*NA+j,i*NA+(j+1)%NA,(i+1)*NA+(j+1)%NA,(i+1)*NA+j) for i in range(k-1) for j in range(NA)]; mc=B.mat(n+'colch',chemise,rough=.8); O={}
    for sd in(-1,1):
        O[sd]=(B.obj(n+'ourlet%d'%sd,np.zeros((len(BV)*NA,3)),F_(len(BV)),mt,I+4,rest=np.stack([np.r_[np.cos(a)*.3,np.sin(a)*.3,5.-t] for t,_ in BV for a in ph])),B.obj(n+'poignet%d'%sd,np.zeros((len(BC)*NA,3)),F_(len(BC)),mc,I+5))
        pl_=B.obj(n+'plis%d'%sd,np.zeros((3*16*6,3)),[(k*96+i*6+j,k*96+i*6+(j+1)%6,k*96+(i+1)*6+(j+1)%6,k*96+(i+1)*6+j) for k in range(3) for i in range(15) for j in range(6)],B.mat(n+'plis','#3a3d56',rough=.95),I+4); O[sd]+=(pl_,)
        for o in O[sd]: s.lie(o,'chest')
    RT=([.4,.8,1.2,1.8,2.4,2.8,3.05,3.3],[.405,.388,.372,.350,.326,.310,.302,.302])
    def poser(P,peau=True):
        base(P,peau)
        if 'tissu_' not in q: return
        X=B.getv(q['o']).astype(float)
        for sd in(-1,1):
            if sd not in M: S,E0=s.J['s',sd],s.J['e',sd]; u=B.unit(E0-S); f0=A(0,-1,0); f0=B.unit(f0-u*(f0@u)); h0=np.cross(u,f0); v=q['v']; t,a=q['tissu_'][3][sd],q['tissu_'][2][sd]; m=np.where((a>.5)&(t>.45))[0]; r=v[m]-S-np.outer(t[m],u); M[sd]=(m,t[m],np.arctan2(r@h0,r@f0),(B.ss1(.50,1.0,t)*B.ss1(.7,1.,a))[m][:,None],u,f0,S,E0)
            m,t,phi,w,u,f0,S,E0=M[sd]; U,F=[np.array(s.B[k,sd],float) for k in('up','fore')]; Sp=U[:3,:3]@S+U[:3,3]; E=U[:3,:3]@E0+U[:3,3]; u1,u2=B.unit(U[:3,:3]@u),B.unit(F[:3,:3]@u); f1,f2=U[:3,:3]@f0,F[:3,:3]@f0; f1=B.unit(f1-u1*(f1@u1)); f2=B.unit(f2-u2*(f2@u2)); h=np.cross(u1,u2); l=np.linalg.norm(h); an=float(np.arctan2(l,u1@u2)); h=h/l if l>1e-5 else np.cross(u1,f1)
            rot=lambda x,ax,th:x*np.cos(th)[:,None]+np.cross(ax,x)*np.sin(th)[:,None]+ax*(x@ax if np.ndim(ax)==1 else (x*ax).sum(1))[:,None]*(1-np.cos(th))[:,None]
            fe=rot(f1[None],h,np.array([an]))[0]; tau=float(np.arctan2(np.cross(fe,f2)@u2,fe@f2)); L=float(np.clip(.56*np.tan(min(an,2.3)/2),.10,.80)); dans=B.unit(u2-u1) if an>.05 else -f1; pl=float(B.ss1(.20,1.45,an))
            def surf(t,phi,r=None):
                b=np.clip((t-(1.8-L))/(2*L),0,1)[:,None]; c=np.where(b<=0,Sp+np.outer(t,u1),np.where(b>=1,E+np.outer(t-1.8,u2),E-u1*L*(1-b)**2+u2*L*b**2)); al=an*B.ss1(0,1,b[:,0]); al=np.arctan2(b[:,0]*np.sin(an),(1-b[:,0])+b[:,0]*np.cos(an)); T=rot(np.repeat(u1[None],len(t),0),h,al); f=rot(np.repeat(f1[None],len(t),0),h,al); f=rot(f,T,tau*B.ss1(1.6,3.0,t)); e=np.cross(T,f); d=f*np.cos(phi)[:,None]+e*np.sin(phi)[:,None]; nd=dans-T*(T@dans)[:,None]; nd/=np.linalg.norm(nd,axis=1)[:,None]+1e-9; ci=(d*nd).sum(1)
                if r is None:
                    r=np.interp(t,*RT)*g; k=np.zeros_like(t)
                    for s0,pe,am in((-.30,-.24,.050),(-.01,.03,.062),(.29,.27,.050)):          # trois plis : creux net au pli du coude, ils s'ouvrent en éventail et s'effacent vers le dehors
                        x=t-1.8-s0-pe*(1-ci); wi=B.ss1(-.50,.35,ci); k+=wi*am*(-np.exp(-(x/.050)**2)+.55*np.exp(-((np.abs(x)-.125)/.065)**2))
                    r=r+pl*k+pl*.030*B.ss1(.1,1.,-ci)*np.exp(-((t-1.8)/.30)**2)-pl*.05*B.ss1(0,1,ci)*np.exp(-((t-1.8)/.45)**2)+.016*np.maximum(0,-d[:,2])*np.exp(-((t-2.45)/.45)**2)+.007*np.sin(3*phi+t*4.1)*B.ss1(.9,1.4,t)
                    x=t-2.86-.10*np.sin(phi+.8); r+=.020*B.ss1(-.6,.6,np.sin(phi+2.2))*(-np.exp(-(x/.045)**2)+.6*np.exp(-((np.abs(x)-.11)/.06)**2))          # petit pli au-dessus du poignet
                return c+d*r[:,None]
            Y=surf(np.minimum(t,3.10),phi); fin=t>3.10
            if fin.any(): Y[fin]=surf(np.full(fin.sum(),3.10),phi[fin],np.full(fin.sum(),.27*g))
            X[m]=X[m]*(1-w)+Y*w
            o=O[sd][2]; G_=[]          # le creux des trois plis est aussi dessiné : un trait de tissu foncé, épais au pli du coude, qui s'affine
            for j,(s0,pe,am,lg) in enumerate(((-.30,-.24,.050,1.65),(-.01,.03,.062,2.0),(.29,.27,.050,1.5))):
                p0=PHI(surf,u1,f1,dans); a_=np.linspace(-lg*(.75 if j!=1 else 1.),lg*(1. if j!=1 else .8),16)+p0; ci=np.cos(a_-p0); t_=1.8+s0+pe*(1-ci); Q=surf(t_,a_); C0=surf(t_,a_,np.full(16,1e-4)); Q=Q+(Q-C0)/np.linalg.norm(Q-C0,axis=1)[:,None]*.016; T_=np.gradient(Q,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]+1e-9; e1=np.cross(T_,A(.31,.77,.55)); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(T_,e1); w_=np.sin(np.linspace(.12,1.,16)*np.pi)**.8*.040*pl; G_.append((Q[:,None]+w_[:,None,None]*(e1[:,None]*np.cos(np.arange(6)*np.pi/3)[None,:,None]+e2[:,None]*np.sin(np.arange(6)*np.pi/3)[None,:,None])).reshape(-1,3))
            V_=np.vstack(G_); n0=len(o.data.vertices); B.setv(o,V_) if n0==len(V_) else print('plis',n0,len(V_)); o.data.update()
            for o,BB in zip(O[sd],(BV,BC)): tt=np.repeat([b for b,_ in BB],NA); rr=np.repeat([r for _,r in BB],NA)*(g if BB is BV else 1.); B.setv(o,surf(tt,np.tile(ph,len(BB)),rr)); o.data.update()
        B.setv(q['o'],X); q['o'].data.update()
    s.pose=poser
@AC.acc
def costume(s,chemise='#f1f1f4'):
    """veste de costume trop grande : épaules larges, pan long, manches qui mangent les mains ; pantalon qui tombe sur les baskets"""
    retire(s,'capuche','cord','bas','cuff','chev','bande'); n,I=s.n,s.I; mt=B.bpy.data.materials[n+'top']; mp=B.bpy.data.materials[n+'pan']; V=[]; N,M=16,96
    d_,lo,h_=s.dtop; ZH=6.62; c0=A(0,.03,ZH); R_=np.linspace(.2,1.5,260); TH=np.linspace(0,2*np.pi,M); r0=[]
    for th in TH: f_=B.map_coordinates(d_,((c0+np.outer(R_,A(np.sin(th),-np.cos(th),0))-lo)/h_).T,order=1,mode='nearest'); r0.append(min(float(R_[int(np.argmax(f_>0))]),1.10))
    r0=B.gaussian_filter1d(np.array(r0),2.,mode='wrap') if hasattr(B,'gaussian_filter1d') else np.convolve(np.pad(r0,3,mode='wrap'),np.ones(7)/7,'valid')
    for i,t in enumerate(np.linspace(0,1,N)):                                       # le bas de la veste part de la poitrine et tombe droit : ni bosse, ni taille serrée
        z=ZH-2.52*t; g=.20*float(B.ss1(.28,1.,t)); th=g+TH*(1-2*g/(2*np.pi)); e=1/np.sqrt((np.sin(th)/(1.10+.03*t))**2+(np.cos(th)/(.80+.03*t))**2); k=float(B.ss1(0,.75,t)); r=(r0+.022)*(1-k)+e*k+.012*np.sin(th*6+1)*t; V.append(np.c_[np.sin(th)*r,.03-np.cos(th)*r,np.full(M,z)-.10*np.exp(-((np.minimum(th,2*np.pi-th)-g)/.35)**2)*t])
    q=objet(s,'top'); v=q['v']; m=(np.abs(v[:,0])<1.16)|(v[:,2]<6.3)&(np.abs(v[:,0])<1.62);          # seulement le buste : avant, le bas des manches était écrasé aussi (cassure au coude)
    k=.80+.20*B.ss1(6.15,ZH+.02,v[:,2]); v[m,0]*=k[m]; v[m,1]=.03+(v[m,1]-.03)*k[m]          # le sweat dessous est rentré
    Vp,Fp=np.vstack(V),B.grid_faces(N,M); op=B.obj(n+'pans',Vp,Fp,mt,I+4); B.patron(op,Vp,Fp,[(lambda C:np.ones(len(C),bool),A(0,.03,0),A(0,0,1),1.08,.74)]); s.lie(op,'top')          # même tissu que le haut
    for sd in(-1,1):
        s.bague(A(sd*.52,.05,.24),A(sd*.52,.05,1.50),(.335,.375),mp,'basp%d'%sd,I+6,('sh',sd),.060); s.bague(A(sd*.52,.04,.52),A(sd*.52,.04,.80),(.375,.415),mp,'pli%d'%sd,I+6,('sh',sd),.055)
    veste_libre(s,op,N,M); manches_veste(s,mt,chemise)
    mc=B.mat(n+'colch',chemise,rough=.8); q=np.linspace(.03,2*np.pi-.03,60); C=[]   # col de chemise : pied de col près du cou, puis deux pans rabattus qui finissent en pointe
    for z,r1,r2,yc in((8.02,.47,.42,.05),(8.24,.435,.405,.07),(8.44,.415,.395,.085)): C.append(np.c_[np.sin(q)*r1,yc-np.cos(q)*r2,np.full(60,z)-.13*(1+np.cos(q))/2*(z>8.1)])
    C=[np.c_[c_[:,0],np.minimum(c_[:,1],.40),c_[:,2]] for c_ in C]          # derrière, le pied de col reste sous la veste
    s.lie(B.obj(n+'pied_col',np.vstack(C),B.grid_faces(3,60),mc,I+5),'chest')
    K_,R=26,12; u,b=np.meshgrid(np.linspace(0,1,K_),np.linspace(0,1,R))
    for sd in(-1,1):                                                                # pan rabattu : bord du haut le long du cou, bord intérieur en biais, pointe nette, bord du bas qui remonte vers l'épaule
        x1,z1=.045+.375*u,8.285+.19*u**1.4; x2,z2=.285+.255*u,7.83+.50*u**1.1; x=x1+(x2-x1)*b; z=z1+(z2-z1)*b
        Yt=np.array([float(AC.touche(s,s.dtop,A(sd*a,0,c),A(0,-1,0))[1]) for a,c in zip(x.ravel(),z.ravel())]).reshape(R,K_); Yc=.07-np.sqrt(np.clip(.425**2-x**2,0,None)); Y=np.minimum(Yt,Yc)-.030-.028*np.sin(np.clip(b*1.25,0,1)*np.pi); O_=Y.copy()
        for _ in range(8): p_=np.pad(Y,1,mode='reflect',reflect_type='odd'); Y=np.minimum((p_[:-2,1:-1]+p_[2:,1:-1]+p_[1:-1,:-2]+p_[1:-1,2:])/4,np.minimum(Yt,Yc)-.014)
        s.lie(B.obj(n+'pointe%d'%sd,np.stack([sd*x,Y,z],-1).reshape(-1,3),B.grid_faces(R,K_),mc,I+7),'chest')
    nuque(s)          # col de la veste derrière
    y=lambda z:float(AC.touche(s,s.dtop,A(0,0,z),A(0,-1,0))[1]); y0=y(7.80)          # cravate : le noeud part du col, bien fermé, puis elle descend sur la chemise
    zz=np.linspace(8.42,6.62,30); w=np.interp(zz,[6.62,6.78,7.7,8.06,8.10,8.36,8.42],[.02,.160,.092,.062,.085,.135,.120]); P=[]
    for z,a in zip(zz,w): yy=(y(z) if z<7.80 else min(y(z) if z<8.16 else 0.,np.interp(z,[7.80,8.10,8.28,8.42],[y0,-.440,-.375,-.265])))-.040-.050*float(B.ss1(8.02,8.12,z)); P+=[(-a,yy+.020,z),(-a*.45,yy-.020,z),(a*.45,yy-.020,z),(a,yy+.020,z)]
    s.lie(B.obj(n+'cravate',np.array(P),B.grid_faces(30,4),B.mat(n+'cravate','#c9302f',rough=.45,spec=.5),I+7),'top')
@AC.acc
def bandes_droites(s):
    """les bandes du buste restent droites et continues, même quand le tissu se resserre sous un bras écarté"""
    base=s.pose; M={}
    def poser(P,peau=True):
        base(P,peau); q=objet(s,'top'); o=q['o']; at=o.data.attributes['rest'].data; n=len(o.data.vertices); v=B.getv(o).astype(float)
        if 'R' not in M: R=np.empty(3*n,np.float32); at.foreach_get('vector',R); M['R']=R.reshape(-1,3).copy()
        R=M['R'].copy(); Z=[(v@np.linalg.inv(np.array(s.B[k],float))[:3,:3].T+np.linalg.inv(np.array(s.B[k],float))[:3,3])[:,2] for k in('pelvis','belly','chest')]; W3=q['tissu_'][1]; z=sum(W3[:,i]*Z[i] for i in range(3)); a=np.maximum(q['tissu_'][2][1],q['tissu_'][2][-1]); k=B.ss1(.35,.10,a)*B.ss1(7.7,7.3,R[:,2]); R[:,2]=R[:,2]*(1-k)+z*k; at.foreach_set('vector',R.astype(np.float32).ravel()); o.data.update()
    s.pose=poser
@AC.acc
def col_ferme(s,col,avance=0.):
    """bande de col derrière la fermeture : on ne voit plus la peau entre les deux moitiés, et de profil la fermeture ne flotte plus"""
    z=np.linspace(8.62,7.86,12); y=np.interp(z,[7.86,8.02,8.12,8.30,8.56],[float(AC.touche(s,s.dtop,A(0,0,q),A(0,-1,0))[1])+.01 for q in(7.86,8.02,8.12)]+[-.40-avance,-.34-avance])
    P=[(a,yy+o,q) for q,yy in zip(z,y) for a,o in((-.10,.11),(-.075,.018),(.075,.018),(.10,.11))]; s.lie(B.obj(s.n+'colf',np.array(P),B.grid_faces(12,4),B.mat(s.n+'colf',col,rough=.9),s.I+5),'chest')
    if avance:
        for nom in('zip','tirette'):
            v=objet(s,nom)['v']; v[:,1]-=avance*B.ss1(7.98,8.22,v[:,2])
@AC.acc
def trop_grand(s,manche=.50,bas=.62,larg=1.):
    """maillot de grand sur de petites épaules : le tissu est reposé, à chaque pose, sur une vraie forme simple. Il part du col, tombe sur l'épaule ronde, la manche s'arrête près du coude, le bas couvre le short. Aucune pointe."""
    base=s.pose; M={}; cq=objet(s,'col'); cv=cq['v']; cv[:,0]*=.78; cv[:,1]=.080+(cv[:,1]-.080)*.78          # col ajusté : on ne voit plus l'intérieur du maillot
    def forme_(p,c):
        """distance à la surface du maillot (repère du perso posé)"""
        l=p@c['Ci'][:3,:3].T+c['Ci'][:3,3]; b=p@c['Pi'][:3,:3].T+c['Pi'][:3,3]; w=B.ss1(6.0,7.2,l[:,2])[:,None]; q=l*w+b*(1-w); x,y,z=q.T; zi=z-.375*np.clip(y-.07,-.45,.45)*B.ss1(7.75,8.15,z)          # l'encolure est plus haute derrière que devant
        a=np.interp(zi,[3.6,4.6,5.4,6.4,7.4,7.9,8.2,8.36,8.5],[1.26,1.20,1.04,.88,.75,.60,.475,.355,.320])*larg; e=np.interp(zi,[3.6,4.6,5.4,6.4,7.4,7.9,8.2,8.36,8.5],[.92,.88,.78,.67,.56,.48,.430,.345,.315])*larg; y=y-np.interp(z,[7.6,8.2],[0,.045]); th=np.arctan2(y-.03,x); k=1+.030*np.sin(th*5+1.1)*B.ss1(6.3,4.6,z)+.016*np.sin(th*9+z*1.3)*B.ss1(6.0,4.6,z); d=(np.sqrt((x/(a*k))**2+((y-.03)/(e*k))**2)-1)*np.minimum(a,e)*.95
        for sd in(-1,1): d=B.su(d,cone_(p,c['cou',sd],c['ep',sd],.245,.255),.30); d=B.su(d,cone_(p,c['ep',sd],c['fin',sd],.300,.405)+c['pli'](p,sd),.26)
        return d
    def cone_(p,a,b,ra,rb): ba=b-a; t=np.clip((p-a)@ba/(ba@ba),0,1.25); return np.linalg.norm(p-a-np.outer(t,ba),axis=1)-(ra+(rb-ra)*np.minimum(t,1.1))
    def reperes(Bn):
        c=dict(Ci=np.linalg.inv(Bn['chest']),Pi=np.linalg.inv(Bn['pelvis'])); C=np.array(Bn['chest'],float); g=lambda M_,v:M_[:3,:3]@np.asarray(v,float)+M_[:3,3]
        for sd in(-1,1):
            U=np.array(Bn['up',sd],float); S,E=g(U,s.J['s',sd]),g(U,s.J['e',sd]); u=B.unit(E-S); c['S',sd],c['u',sd]=S,u; c['cou',sd]=g(C,(sd*.30,.09,8.04)); c['ep',sd]=S+C[:3,:3]@A(-sd*.04,0,-.10)+u*.04; c['fin',sd]=S+u*(1.12+manche)+A(0,0,-.05)
        def pli(p,sd): t=(p-c['S',sd])@c['u',sd]; return -.022*np.sin(t*9.5+p[:,1]*2.5+sd)*B.ss1(.25,.6,t)*B.ss1(1.7,1.3,t)
        c['pli']=pli; return c
    def grad(f,p,e=.004): d=f(p); return d,np.stack([f(p+e*j)-d for j in np.eye(3)],1)/e
    def poser(P,peau=True):
        base(P,peau); Bn={k:np.array(v,float) for k,v in s.B.items()}; c=reperes(Bn); q=objet(s,'top'); o=q['o']; v=B.getv(o).astype(float)
        if 'G' not in M:
            import bras; r=q.get('repos_',q['v']); I_={k:np.eye(4) for k in Bn}; c0=reperes(I_); d0_,N0=grad(lambda p:forme_(p,c0),np.asarray(r,float)); N0/=np.linalg.norm(N0,axis=1)[:,None]+1e-9; M['G']=bras.voisins(o,len(r),np.arange(len(r))); dv=((q['n']*N0).sum(1)<.12)*1.
            from scipy.spatial import cKDTree; bas_=r[:,2]<6.0; Pj=np.asarray(r)-N0*d0_[:,None]; k_=cKDTree(Pj); D_,I2=k_.query(Pj,k=24,distance_upper_bound=.12); I2=np.where(np.isfinite(D_),I2,np.arange(len(r))[:,None]); dv=np.where(bas_,np.maximum(dv,(d0_[I2].max(1)-d0_>.045)*1.),dv); M['int']=dv          # doublure : il y a un autre tissu juste devant elle
            for _ in range(2): dv=M['G']@dv
            M['doub']=np.clip(dv,0,1); ti=q['tissu_']; M['a']={sd:ti[2][sd] for sd in(-1,1)}; M['t']={sd:ti[3][sd] for sd in(-1,1)}; ray=np.hypot(r[:,0]/.50,(r[:,1]-.07)/.48); M['w']=np.ones((len(r),1)); M['z']=B.ss1(6.7,5.0,r[:,2])*(1-np.maximum(M['a'][1],M['a'][-1]))
        for sd in(-1,1): v+=np.outer(M['a'][sd]*B.ss1(.10,1.05,M['t'][sd])*manche,c['u',sd])
        v+=np.outer(M['z']*bas,Bn['pelvis'][:3,:3]@A(0,0,-1.)); G=M['G']; w=M['w']; off=-.060*M['doub']; f=lambda p:forme_(p,c)-off; b0=v.copy()
        for i in range(60):
            d,N=grad(f,v); n2=(N*N).sum(1); v=v-w*N*(np.clip(d,-.10,.10)/np.maximum(n2,.25))[:,None]
            if i<54: D=G@v-v; N/=np.sqrt(n2)[:,None]+1e-9; D-=N*(D*N).sum(1)[:,None]; v=v+.7*w*D
        Ci,Cc=c['Ci'],np.array(Bn['chest'],float); l=v@Ci[:3,:3].T+Ci[:3,3]; b_=.375*np.clip(l[:,1]-.07,-.45,.45)*B.ss1(7.75,8.15,l[:,2]); zi=l[:,2]-b_; l[:,2]+=.16*B.ss1(8.05,8.36,zi)*B.ss1(-.05,.28,l[:,1])*(np.hypot(l[:,0],l[:,1])<.62); zi=l[:,2]-b_; hz=zi-8.29-.19*B.ss1(-.05,.28,l[:,1]); mz=(hz>0)&(np.hypot(l[:,0],l[:,1])<.62); l[mz,2]-=(hz-.035*np.tanh(hz/.05))[mz]; mz=l[:,2]>7.8; v[mz]=l[mz]@Cc[:3,:3].T+Cc[:3,3]          # le tissu s'arrête sous le col : on ne le voit plus à l'intérieur
        B.setv(o,v)
        for q_ in s.skinned:                                                       # numéro : posé sur le nouveau tissu
            if q_['o'].name.split('.')[0]==s.n+'dec':
                x=B.getv(q_['o']).astype(float); fd=lambda p:forme_(p,c)-.050
                for _ in range(26): d,N=grad(fd,x); x=x-N*(np.clip(d,-.1,.1)/np.maximum((N*N).sum(1),.25))[:,None]
                B.setv(q_['o'],x)
        if 'net' not in M:                                                         # doublure retirée : elle perçait le tissu à l'ourlet et aux manches
            import bmesh; M['net']=1; bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); D=M['int']*(M['w'][:,0]>.5); F=[f_ for f_ in bm.faces if np.mean([D[k.index] for k in f_.verts])>.2]; bmesh.ops.delete(bm,geom=F,context='FACES_ONLY'); bo=[e for e in bm.edges if len(e.link_faces)==1]; n0=len(bm.faces); r_=bmesh.ops.holes_fill(bm,edges=bo,sides=70); nf=r_['faces']; [setattr(f_,'smooth',True) for f_ in nf]; print('TROUS bouchés',s.n,len(nf),flush=True); bmesh.ops.triangulate(bm,faces=nf) if nf else None; bmesh.ops.recalc_face_normals(bm,faces=bm.faces) if 0 else None; bm.to_mesh(o.data); bm.free()          # petits trous sous la manche rebouchés : on voyait l'intérieur du maillot en rouge foncé (1/01/2027)
        o.data.update()
    s.pose=poser
@AC.acc
def tablier(s,col='#b8342b',lis='#f3e3c4',nom_=None):
    """tablier de cuisine : bavette, grande poche, cordons au cou et à la taille ; aucun nom, aucun logo"""
    n,I=s.n,s.I; Z=np.linspace(7.55,3.05,46); M=33; V=[]; yp=None
    def pt(x,z):
        L=[]
        for D in(s.dtop,s.dbas):
            d,lo,h=D
            if lo[2]<z<lo[2]+h*(d.shape[2]-1): q=np.linspace(-1.2,.35,260); f=B.map_coordinates(d,[np.full(260,(x-lo[0])/h),(q-lo[1])/h,np.full(260,(z-lo[2])/h)],order=1,mode='nearest'); L.append(q[int(np.argmax(f<0))] if (f<0).any() else .2)
        return min(L) if L else .2
    for z in Z:
        w=np.interp(z,[3.05,5.4,6.35,6.55,7.55],[1.02,1.02,.92,.60,.44]); x=np.linspace(-w,w,M); y=np.array([pt(a,z) for a in x])-.055; y=B.ndimage.gaussian_filter1d(y,1.2) if hasattr(B,'ndimage') else np.convolve(np.pad(y,2,mode='edge'),[.1,.2,.4,.2,.1],'valid')
        if yp is not None and z<5.6: y=np.minimum(y,yp+.004)                      # le tissu pend droit, il ne rentre pas entre les jambes
        yp=y; V.append(np.c_[x,y-(.012*np.sin(x*7+1)*float(B.ss1(5.4,3.6,z))),np.full(M,z)])
    G=np.array(V); m=B.mat(n+'tablier',col,rough=.85,tissu='molleton'); s.lie(B.obj(n+'tablier',G.reshape(-1,3),B.grid_faces(len(Z),M),m,I+7),'top'); ml=B.mat(n+'tablis',lis,rough=.8); T=[(G[:,0]+A(0,-.012,0),.022),(G[:,-1]+A(0,-.012,0),.022),(G[0]+A(0,-.012,0),.022),(G[-1]+A(0,-.012,0),.022)]
    j=lambda z:int(np.argmin(np.abs(Z-z))); a,b=j(5.55),j(4.45); T+=[(G[a,8:25]+A(0,-.03,0),.020),(G[b,8:25]+A(0,-.03,0),.020),(G[a:b+1,8]+A(0,-.03,0),.020),(G[a:b+1,24]+A(0,-.03,0),.020),(G[a:b+1,16]+A(0,-.03,0),.014)]
    s.lie(B.tubes(T,ml,n+'tablis',I+5),'top'); C=[]
    for sd in(-1,1): X=np.linspace(0,1,14); P=[G[0,16+sd*14]+A(0,0,0)]; P+=[AC.touche(s,s.dtop,A(sd*(.40+.02*t),0,7.6+.75*t),A(0,-1,0))+A(0,-.035,0) for t in X[1:]]; C.append((np.array(P),.034))
    for sd in(-1,1):
        z=6.38; th=np.linspace(0,1,16); c=A(0,.03,z); d_,lo,h_=s.dtop; R_=np.linspace(.25,1.6,220); P=[]
        for t in th: u_=A(sd*math.sin(1.25+t*1.87),-math.cos(1.25+t*1.87),0); f_=B.map_coordinates(d_,((c+np.outer(R_,u_)-lo)/h_).T,order=1,mode='nearest'); P.append(c+u_*(min(float(R_[int(np.argmax(f_>0))]),1.02)+.035))          # du dedans vers le dehors : la taille, jamais la manche
        C.append((np.array(P),.034))
    s.lie(B.tubes(C[:2],ml,n+'cordons',I+5),'top'); w0=C[2][0][-1]; w1=C[3][0][-1]; ct=(w0+w1)/2+A(0,.035,0); t=np.linspace(0,2*np.pi,25); N_=[(np.stack([ct+A(sd*(.16-.16*math.cos(a)),.02,.085*math.sin(a)*(1 if a<np.pi else 1.25)-.05*(1-math.cos(a))/2) for a in t]),.030) for sd in(-1,1)]+[(np.stack([ct+A(sd*(.02+.10*q),.03,-.42*q) for q in np.linspace(0,1,8)]),.028) for sd in(-1,1)]+[(np.stack([ct+A(x_,.035,0) for x_ in(-.04,0,.04)]),.050)]
    s.lie(B.tubes([(p_,.042) for p_,_ in C[2:]]+N_,B.mat(n+'cordt',col,rough=.85),n+'cordt',I+6),'top')          # cordon de taille de la couleur du tablier, noué derrière
@AC.acc
def torchon(s,col='#f4efe4',raies='#3f6ea8',sd=-1):
    """torchon plié sur l'épaule, deux raies de couleur"""
    AC.chasubles(s,[col],sd); s.hand[-sd]=[(k,o) for k,o in s.hand[-sd] if 'poignee' not in o.name]; q=[q for q in s.skinned if 'chasuble' in q['o'].name][-1]; v=q['v']; xc=sd*.70; v[:,0]=xc+(v[:,0]-xc)*.80; m=B.mat(s.n+'torchon',vcol=True,rough=.9); o=q['o']; o.data.materials[0]=m; o.pass_index=s.I+5; C=np.tile(lin(col),(len(v),1)); z=v[:,2]
    for a in(6.70,6.86): C[np.abs(z-a)<.050]=lin(raies)
    at=o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.c_[C,np.zeros(len(C))].astype(np.float32).ravel())
@AC.acc
def tel_main(s,sd=1,main='demi',col='#050609'):
    """vrai smartphone noir dans la main, écran vers la personne : cadre métal, dos noir brillant, bloc de trois caméras et flash au dos, sans logo (demande de Kilyan, 29/12)"""
    def rond(cx,cz,r,y0,y1,n=22):
        a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.r_[np.c_[cx+r*np.cos(a),np.full(n,y0),cz+r*np.sin(a)],np.c_[cx+r*np.cos(a),np.full(n,y1),cz+r*np.sin(a)],[(cx,y0,cz),(cx,y1,cz)]]; F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(2*n,(i+1)%n,i,i) for i in range(n)]+[(2*n+1,n+i,n+(i+1)%n,n+(i+1)%n) for i in range(n)]; return V,F
    cx,y,cz=sd*.02,-.185,-.90; mt=lambda n,c,**k:B.mat(s.n+n,c,**k)
    v,f=pave((cx,y,cz),(.232,.020,.458),.013,.03); tenir(s,sd,main,'telcadre',v,f,mt('telcadre','#9aa1ad',rough=.25,spec=.9),7)          # tranche en métal
    v,f=pave((cx,y,cz),(.219,.030,.445),.013,.02); tenir(s,sd,main,'tel',v,f,mt('tel',col,rough=.75,spec=.06),6)                          # dos noir brillant
    x0,z0=cx-sd*.095,cz-.315; v,f=pave((x0,y+.034,z0),(.112,.016,.112),.009,.03); tenir(s,sd,main,'telcam',v,f,mt('telcam','#14161c',rough=.7,spec=.08),5)          # bloc des caméras
    P_=[(x0-.050,z0-.050),(x0-.050,z0+.050),(x0+.052,z0)]
    for j,(a,b) in enumerate(P_):
        v,f=rond(a,b,.042,y+.040,y+.060); tenir(s,sd,main,'telbag%d'%j,v,f,mt('telbag','#b9c0cc',rough=.2,spec=.9),7); v,f=rond(a,b,.030,y+.050,y+.066); tenir(s,sd,main,'telobj%d'%j,v,f,mt('telobj','#05070c',rough=.1,spec=.9),6)
    v,f=rond(x0+.055,z0-.075,.014,y+.045,y+.056,10); tenir(s,sd,main,'telflash',v,f,mt('telflash','#fff3c4',emit=.8),5)
    v,f=pave((cx,-.220,cz),(.205,.004,.425),.008,.002); tenir(s,sd,main,'ecran',v,f,mt('ecran','#cfe3ff',emit=1.1),5)
@AC.acc
def carnet(s,sd=-1,main='demi',col='#27406b'):
    """petit carnet à spirale ouvert sur la main"""
    v,f=pave((0,-.20,-.62),(.330,.022,.430),.014,.02); tenir(s,sd,main,'carnet',v,f,B.mat(s.n+'carnet',col,rough=.6),7); v,f=pave((0,-.235,-.62),(.305,.016,.405),.012,.01); tenir(s,sd,main,'pages',v,f,B.mat(s.n+'pages','#f7f4ea',rough=.9),5); L=[]
    for x in np.linspace(-.26,.26,9): t=np.linspace(0,2*np.pi,15); L.append((np.c_[np.full(15,x),-.21+.050*np.cos(t),-1.045+.050*np.sin(t)],.010))
    s.hand[sd].append((main,B.tubes(L,B.mat(s.n+'spirale','#c9ced8',rough=.25,spec=.9),s.n+'spirale',s.I+9,6)))
@AC.acc
def stylo(s,sd=1,main='poing'):
    """tenu comme pour écrire : pincé entre le pouce et l'index, il repose dans le creux de la main"""
    P0=A(-sd*.125,-.315,-.570); d=B.unit(A(sd*.12,-.62,-.78)); t=np.array([-.26,-.24,.0,.46,.54,.64]); s.hand[sd].append((main,B.tubes([(P0+np.outer(t,d),np.array([.024,.034,.036,.034,.020,.006]))],B.mat(s.n+'stylo','#d8412f',rough=.3,spec=.7),s.n+'stylo',s.I+7,10)))
@AC.acc
def carton(s,sd=1,main='poing',col='#e3262f'):
    v,f=pave((-sd*.03,-.30,-.86),(.235,.014,.335),.011,.012); tenir(s,sd,main,'carton',v,f,B.mat(s.n+'carton',col,rough=.5),7)
# ------------------------------------------------------------------ dessins des vêtements
def haut_daronne(x,y,z):
    """veste d'intérieur matelassée : losanges piqués, petites fleurs"""
    a=((x+z)/.46).frac(); b=((x-z)/.46).frac(); l=((a-.5).abs().sup(.462,.018)).max((b-.5).abs().sup(.462,.018)); f=((a-.5)*(a-.5)+(b-.5)*(b-.5)).inf(.010,.006); g=((a-.5)*(a-.5)+(b-.5)*(b-.5)).inf(.0022,.0015); c=1-manche_entiere(x,y,z); return [(l*(c*.65+.35),'#7a3350'),(c*f,'#f0c9b8'),(c*g,'#e2a13a')]
def pan_daronne(x,y,z):
    """pantalon d'intérieur gris lavande à petits pois"""
    a=(x/.34).frac()-.5; b=(z/.34).frac()-.5; return [((a*a+b*b).inf(.012,.006),'#d9d3e6')]
def haut_daron(x,y,z):
    """vieux survêtement : empiècement crème délavé, une bande bordeaux"""
    m=manche_entiere(x,y,z).max(x.abs().sup(1.42)); t=1-m; b=TE.bout(x,y,z); q=z+y*.06; return [(t*q.sup(6.52),'#e6dac0'),(t*(q-6.46).abs().inf(.085),'#8c2f36'),(t*(q-6.28).abs().inf(.030),'#e6dac0'),(m*b.inf(1.55),'#e6dac0'),(m*(b-1.61).abs().inf(.085),'#8c2f36'),(m*(b-1.79).abs().inf(.030),'#e6dac0')]          # manche : bandes qui font le tour du bras
def pan_daron(x,y,z):
    c=x.abs().sup(.50); yy=(z-2.92).max(0.)*.0202-(2.92-z).max(0.)*-.056-.17; d=y-yy; return [(c*d.abs().inf(.10),'#e6dac0'),(c*d.abs().inf(.030),'#8c2f36')]
def haut_recruteur(x,y,z):
    """costume : chemise dans l'ouverture, revers, boutons, pochette"""
    av=y.inf(-.05,.02); ax=x.abs(); v=(z-6.42)*.33; e=ax-v; o=z.sup(6.42); lar=.27; rev=o*e.sup(0.)*e.inf(lar)*z.inf(8.3); cr=(z-7.60-(ax-v)*.35).abs().inf(.016)*rev*(ax-v).sup(.10); bt=lambda c:((x-.02)*(x-.02)+(z-c)*(z-c)).inf(.0030,.0008); r=((x/.21).frac()-.5).abs().inf(.020,.012)*ax.inf(2.50,.25); return [(r,'#8a8fa8'),(av*rev,'#7d829b'),(av*o*(e-lar).abs().inf(.016)*z.inf(8.0),'#3c4054'),(av*cr,'#3c4054'),(av*o*e.inf(0.),'#f1f1f4'),(av*o*e.abs().inf(.014),'#3c4054'),(av*(1-o)*x.abs().inf(.016),'#3c4054'),(av*bt(6.25),'#262938'),(av*bt(5.88),'#262938')]
def pan_recruteur(x,y,z): return [(((x/.21).frac()-.5).abs().inf(.020,.012),'#8a8fa8'),((x.abs()-.50).abs().inf(.018)*y.inf(0.),'#555a72')]
def haut_frere(x,y,z):
    """maillot de grand : larges rayures verticales marine, bande claire au bas"""
    b=TE.bout(x,y,z); m=x.abs().sup(1.14)*z.sup(6.4)*b.sup(.36); return [((1-m)*((x/.62+.25).frac()-.5).abs().inf(.115,.012),'#17324f'),(x.abs().sup(1.03)*z.sup(6.9)*(b-.40).abs().inf(.022),'#17324f'),(m*b.sup(.94),'#17324f'),(z.inf(5.16),'#17324f'),((z-5.23).abs().inf(.022),'#ffe9b8')]
def haut_arbitre(x,y,z):
    """maillot d'arbitre : épaules et manches noires, deux poches poitrine"""
    m=TE.manche(x,y,z); av=y.inf(-.05,.02); q=z+x.abs()*.10; d=(x.abs()-.46); pc=d.abs().inf(.215)*(z-7.02).abs().inf(.25); pi=d.abs().inf(.188)*(z-7.02).abs().inf(.223); return [((1-m)*q.sup(7.72),'#17171c'),((1-m)*(q-7.66).abs().inf(.022),'#ffffff'),(m,'#17171c'),(m*TE.bout(x,y,z).sup(.93),'#ffd21f'),(av*pc*(1-pi),'#17171c'),(av*d.abs().inf(.20)*(z-7.19).abs().inf(.022),'#17171c'),(z.inf(5.11),'#17171c')]
def bas_arbitre(x,y,z): return [(z.sup(1.84),'#ffd21f'),((z-1.72).abs().inf(.030),'#ffd21f')]
TE.T.update(daronne=dict(haut=haut_daronne,pan=pan_daronne),daron=dict(haut=haut_daron,pan=pan_daron),recruteur=dict(haut=haut_recruteur,pan=pan_recruteur),petit_frere=dict(haut=haut_frere,short=TE.short('#ff7a3d','#ff7a3d','#ffe9b8'),ch=TE.chausse('#17324f','#ffe9b8')),arbitre=dict(haut=haut_arbitre,short=TE.short('#17171c','#2a2a32','#ffd21f'),ch=bas_arbitre))
@AC.acc
def main_genou(s,seuil=1.0):
    """vraie main posée sur le genou, doigts longs et séparés (28/12). Position « genou » ; une main « ouverte » qui arrive sur le genou la prend toute seule, les plans déjà écrits n'ont rien à changer"""
    import mains_poses as MP; MP.ajoute(s,'genou'); base=s.pose
    def pose(P,peau=True):
        base(P,peau)
        for sd,k in((-1,'l'),(1,'r')):
            if P.get('main'+k)!='ouverte' or not getattr(s,'on',True): continue
            H={n:o for n,o in s.hand[sd]}; w=np.array(H['genou'].matrix_world)[:3,3]; d=min(np.linalg.norm(w-np.asarray(s.world['k',c],float)) for c in(-1,1))/getattr(s,'k',1.); g=d<seuil
            H['genou'].hide_render=not g; H['ouverte'].hide_render=bool(g)
    s.pose=pose
