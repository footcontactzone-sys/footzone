"""Moteur de mouvement FootZone 3D : appuis verrouillés au sol, foulée, contre-rotation, ballon poussé par le pied, tissus en retard.
Repère du terrain : f = vers l'avant de l'attaquant (monde -Y), g = vers sa gauche (monde +X). Temps en images à 12/s."""
from persos import *
from scipy.interpolate import PchipInterpolator
RB=.64                                                                   # rayon du ballon
def piste(K):
    """courbe douce par points clés [(t, valeur|tuple)], constante aux bouts"""
    t=[k[0] for k in K]; v=np.array([np.atleast_1d(np.asarray(k[1],float)) for k in K]); p=PchipInterpolator(t,v,axis=0) if len(t)>1 else None
    def ev(x): x=min(max(x,t[0]),t[-1]); r=p(x) if p is not None else v[0]; return float(r[0]) if v.shape[1]==1 else r
    return ev
def visage(K):
    def ev(x):
        for (a,ea,*_),(b,eb,*_) in zip(K,K[1:]):
            if a<=x<b: return melange(ea,eb,float(ss1(b-1.6,b-.05,x)))
        return K[-1][1] if x>=K[-1][0] else K[0][1]
    return ev
class Acteur:
    """plan = dict(cap, pf, pg, appuis={-1:[...],1:[...]}, ...) ; appui = dict(on,off,f,g,cap)"""
    def __init__(s,ch,O,plan): s.ch,s.O,s.p=ch,np.array([*O,0.]),plan; s.sol=ch.sol; s.tr={k:piste(v) for k,v in plan['pistes'].items()}; s.vis=visage(plan['visage']); s.ap=plan['appuis']; s.vols=plan.get('vols',{}); s.lourd=plan.get('lourd',1.); s.H0=plan.get('H0',-.30)
    def W(s,f,g,z=0.): return s.O+A(g,-f,z)
    def T(s,k,t,d=0.): return s.tr[k](t) if k in s.tr else d
    def bassin(s,t): return s.T('pf',t),s.T('pg',t)
    def cap(s,t): return s.T('cap',t)
    # --- hauteur du bassin : on s'enfonce à l'appui, on pousse, on flotte
    def haut(s,t):
        if not hasattr(s,'_h'):
            E=[]; L=s.lourd; al=sorted([(a['on'],a['off']) for sd in s.ap for a in s.ap[sd]])
            for i,(a,b) in enumerate(al):
                E+=[(a,-.06*L),(a+.38*(b-a),-.34*L),(b,.04)]
                if i+1<len(al) and al[i+1][0]>b+.5: E.append(((b+al[i+1][0])/2,.26/L**1.6))
            E=sorted(E); K=[]
            for e in E:
                if K and e[0]-K[-1][0]<.35: K[-1]=((K[-1][0]+e[0])/2,min(K[-1][1],e[1])); continue
                K.append(e)
            s._h=piste(K)
        return s.H0+s._h(t)*(1-s.T('calme',t,0.))+s.T('dz',t,0.)
    # --- pieds
    def pied(s,sd,t):
        """-> cheville monde (3), tangage, cap, appui 0/1"""
        L=s.ap[sd]
        for a in L:
            if a['on']<=t<=a['off']: return (*s.pose_sol(sd,a,t),1)
        prev=[a for a in L if a['off']<t]; nxt=[a for a in L if a['on']>t]
        if not prev: a=nxt[0]; return (*s.pose_sol(sd,a,a['on']),0)
        if not nxt: a=prev[-1]; return (*s.pose_sol(sd,a,a['off']),0)
        a,b=prev[-1],nxt[0]; key=(sd,a['off'])
        if not hasattr(s,'_v'): s._v={}
        if key not in s._v:
            t0,t1=a['off'],b['on']; A0,p0,c0=s.pose_sol(sd,a,t0); A1,p1,c1=s.pose_sol(sd,b,t1); W=b.get('vol')
            if W is None:                                                # vol de course, repère du bassin
                D=t1-t0; k=b.get('ampl',1.); R=[]
                for u,rf,rg,z,pi in((.20,-2.30,.36,1.25,1.25),(.44,-.95,.34,1.95,1.02),(.66,.95,.32,1.45,.40),(.86,1.98,.33,.62,.16)):
                    tt=t0+u*D; pf,pg=s.bassin(tt); c=s.cap(tt); fr=A(-math.sin(c),-math.cos(c)); fw=(math.sin(c),-math.cos(c)); lt=(math.cos(c),math.sin(c)); P=s.W(pf,pg)[:2]+np.array(fw)*rf*k+np.array(lt)*rg*sd; R.append((tt,P[0],P[1],z*(.55+.45*k)*b.get('hz',1.)+s.sol,pi,c))
            else: R=[(tt,*s.W(f,g)[:2],z+s.sol,pi,c) for tt,f,g,z,pi,c in W]
            R=[(t0,*A0,p0,c0)]+R+[(t1,*A1,p1,c1)]; s._v[key]=(PchipInterpolator([r[0] for r in R],np.array([r[1:4] for r in R])),PchipInterpolator([r[0] for r in R],np.array([r[4:] for r in R])))
        q,r=s._v[key]; pi,c=r(t); return np.asarray(q(t)),float(pi),float(c),0
    def pose_sol(s,sd,a,t):
        """pied verrouillé : attaque talon, plat, puis bascule sur l'avant du pied (qui reste au même endroit)"""
        pf,pg=s.bassin(t); c=a.get('cap',0.); fw=A(math.sin(c),-math.cos(c)); base=s.W(a['f'],a['g'],s.sol); P=s.W(pf,pg); r=float((P-base)[:2]@fw[:2]) if 'dir' not in a else float((P-base)[:2]@A(*a['dir'])); D=a['off']-a['on']; u=(t-a['on'])/D
        pi=.92*float(ss1(.75,2.35,r))*float(ss1(.35,1.,u)); pi=max(pi,a.get('talon',0.)*float(ss1(a.get('talon0',.5),1.,u))); pi-=a.get('att',.14)*max(0,1-u/.28)
        piv=A(0,-.50,-s.sol) if pi>0 else A(0,.44,-s.sol); R=np.array((Matrix.Rotation(c,3,'Z')@Matrix.Rotation(pi,3,'X'))); Rz=np.array(Matrix.Rotation(c,3,'Z')); return base+Rz@piv-R@piv,pi,c
    # --- corps entier
    def P(s,t):
        pf,pg=s.bassin(t); c=s.cap(t); fw=A(math.sin(c),-math.cos(c),0); lt=A(math.cos(c),math.sin(c),0); ft={sd:s.pied(sd,t) for sd in(-1,1)}; B=s.W(pf,pg)
        rel={sd:float((ft[sd][0]-B)@fw) for sd in ft}; S=float(np.clip((rel[-1]-rel[1])/s.p.get('ecartement',4.2),-1,1)); k=s.T('course',t,1.)            # S>0 : pied droit devant
        app=(ft[-1][3]-ft[1][3])*k; sway=sum(float((ft[sd][0]-B)@lt)*ft[sd][3] for sd in ft)/max(1,ft[-1][3]+ft[1][3])*.22*k
        lean=s.T('buste',t,.26); cote=s.T('cote',t,0.); tw=s.T('torsion',t,0.); hz=.22*S*k+s.T('hanche',t,0.); cz=-.52*S*k+tw
        q=dict(yaw=c,hipr=(lean*.52,.055*app+cote*.45,hz),chest=(lean*.60+s.T('dos',t,0.),-.05*app+cote*.65,cz))
        ha=s.haut(t); loc=B+lt*sway; tot=hz+cz; reg,inc=s.T('regard',t,0.),s.T('menton',t,-.02)
        q['head']=(-(lean*1.12)*.78-inc,-cote*.75,reg-tot*.92)
        # portée des jambes : le bassin descend si le pied au sol serait trop loin
        for sd in(-1,1):
            an=ft[sd][0]; H=loc+lt*sd*.46*math.cos(hz)+fw*(-sd*.46*math.sin(hz)); d=np.hypot(*(an-H)[:2]); m=(L_CUI+L_TIB)*(s.p.get('tendu',.985) if ft[sd][3] else .998)
            if d<m: ha=min(ha,an[2]+math.sqrt(m*m-d*d)-5.38)
        q['loc']=tuple(loc); q['hip']=(0,0,ha); inv=lambda w:(float((w-loc)@lt),float(-(w-loc)@fw),float(w[2]))
        for sd in(-1,1):
            n='l' if sd<0 else 'r'; an,pi,cp,ap=ft[sd]; x,y,z=inv(an); te=max(pi,0.) if ap else float(np.clip(.25*pi-.22,-.3,.2)); cs,sn=math.cos(pi),math.sin(pi); hz_=lambda Y,Z:z+Y*sn+Z*cs      # hauteur monde d'un point du pied
            if not ap: te=te+(max(pi,te)-te)*float(ss1(.55,.05,hz_(-.50,-s.sol)))                                # près du sol, les orteils restent à plat
            bt=lambda Y,Z:(-.50+(Y+.50)*math.cos(te)+(Z+.33)*math.sin(te),-.33-(Y+.50)*math.sin(te)+(Z+.33)*math.cos(te)); z+=max(0,.012-min(hz_(.50,-s.sol),hz_(-.50,-s.sol),hz_(*bt(-1.12,-s.sol+.03)))) if not ap else 0
            q['foot'+n]=(x,y,z-s.sol,pi,cp-c); q['toe'+n]=te
            q['knee'+n]=s.T('genou'+n,t,A(sd*.16,-1,.10)); a=(-S if sd<0 else S)*s.T('bras',t,1.); a=float(np.clip(a*1.12,-1,1)); a=math.copysign(abs(a)**.85,a)
            Bk,Md,Fr=[A(sd*.34,1.02,-2.12),A(sd*.40,-.62,-2.30),A(-sd*.02,-1.62,-.38)],[A(sd*.25,1,-.05),A(sd*.45,1,-.35),A(sd*.55,.6,-1)],[A(0,-.75,-.75),A(0,-1,-.15),A(0,-.70,.75)]; ba=s.p.get('bras_avant')
            if ba: Bk[2],Md[2],Fr[2]=[A(sd*q[0],*q[1:]) for q in ba]                       # bras de devant : (poignet, coude, sens de la main)
            bz=s.p.get('bras'); fk=(bz or {}).get('articule')
            if bz and not fk: Bk,Md,Fr=[[A(sd*q[0],*q[1:]) for q in (bz['main'][i],bz['coude'][i],bz['sens'][i])] for i in range(3)]; Bk,Md,Fr=[Bk[0],Md[0],Fr[0]],[Bk[1],Md[1],Fr[1]],[Bk[2],Md[2],Fr[2]]          # bras du trot (mouvements/trot.py)
            qd=lambda b,m,f:m+a*(f-b)/2+a*a*((f+b)/2-m); h,e,hd=qd(Bk[0],Bk[1],Bk[2]),qd(*Md),qd(*Fr)
            if fk:                                                                     # bras qui balance depuis l'épaule, coude plié : longueurs exactes, la main suit
                a0=(-S if sd<0 else S); th,fl,de,din=[fk[k_](a0) for k_ in('epaule','coude','ecarte','rentre')]; u_=unit(A(sd*de,math.sin(th),-math.cos(th))); v_=unit(A(-sd*din,math.sin(th-fl),-math.cos(th-fl))); E_=u_*L_BRAS; h=E_+v_*L_AV; e=E_-h*float(E_@h)/float(h@h); hd=v_
            if 'main'+n in s.p.get('libre',{}):
                w=s.T('libre'+n,t,0.); m=s.tr['main'+n](t); h=h*(1-w)+m*w; e=e*(1-w)+s.T('coude'+n,t,A(sd*.5,1,-.3))*w; hd=hd*(1-w)+unit(m-A(0,0,-1.6))*w
            q['hand'+n],q['elb'+n],q['handd'+n]=h,e,hd; q['main'+n]=s.p.get('mains',lambda t:'poing')(t)
        q['face']=dict(s.vis(t)); g=s.T('yeux',t,None) if 'yeux' in s.tr else None
        if g is not None: q['face'].update(gx=float(g[0]),gz=float(g[1]))
        return q
    # --- retards des tissus et des cheveux (ressorts amortis, 240 pas/s)
    def ancres(s):
        ch=s.ch; J=ch.J; w=lambda b,p:np.array(ch.B[b]@Vector(p)); d={'capuche':w('chest',(0,.95,7.95)),'cord':w('chest',(0,-.75,7.1)),'ourlet':w('pelvis',(0,-.1,5.1)),'cheveux':np.array(ch.HD@Vector((0,.1,1.35 if ch.c['type']=='sweat' else .1)))}
        if 'longueurs' in ch.c: d['longueurs']=np.array(ch.HD@Vector((0,.45,-.35)))
        if any('bidon_' in q for q in ch.skinned): d['bidon']=w('chest',(0,-.9,6.4))
        for sd in(-1,1): d['manche',sd]=w(('up',sd),J['s',sd]+(J['e',sd]-J['s',sd])*(.65 if ch.c['type']!='sweat' else 1.)); d['jambe',sd]=w(('th',sd) if ch.c['type']!='sweat' else ('sh',sd),(sd*.5,0,3.55) if ch.c['type']!='sweat' else (sd*.5,0,1.7))
        return d
    REG=dict(longueurs=(10.,1.,.6,.20),          # locks, tresses longues, queue : suivent en douceur et s'arrêtent vite (amorti plein, aucun rebond)
        bidon=(15.,.30,1.2,.10),capuche=(13,.42,1.8,.30),cord=(10.5,.24,2.2,.42),ourlet=(12,.40,2.0,.24),cheveux=(17,.40,1.6,.085),manche=(15,.45,1.8,.13),jambe=(14,.45,1.7,.15))
    def simule(s,t0,t1,cles):
        """-> {t: {nom: décalage monde}}"""
        X=V=None; out={}; dt=1/240; n=int(round((t1-t0)/12/dt)); An=[]; ts=t0+np.arange(n+1)*dt*12
        for t in ts[::4]: s.ch.pose(s.P(float(t)),peau=False); An.append(s.ancres())
        N=list(An[0]); Q=PchipInterpolator(ts[::4],np.array([[a[k] for k in N] for a in An]),axis=0); x=Q(ts[0]).copy(); v=np.zeros_like(x); RG=dict(Acteur.REG,**(getattr(s,'p',None) or {}).get('tissus',{})); C=np.array([RG[k if isinstance(k,str) else k[0]] for k in N]); w0,ze,air,mx=C[:,:1],C[:,1:2],C[:,2:3],C[:,3:4]; pa=x.copy(); lim=ts[ts.searchsorted(cles)] if False else None; j=0
        for i,t in enumerate(ts):
            a=Q(t); va=(a-pa)/dt if i else np.zeros_like(a); pa=a
            if i==0: v=va
            acc=w0*w0*(a-x)-2*ze*w0*(v-va)-air*v; v=v+acc*dt; x=x+v*dt
            while j<len(cles) and cles[j]<=t+1e-6: o=x-a; L=np.linalg.norm(o,axis=1,keepdims=True); o=o/np.maximum(L,1e-9)*mx*np.tanh(L/mx); out[cles[j]]={k:o[m] for m,k in enumerate(N)}; h_=N.index('cheveux'); vt=va[h_]; vif=float(ss1(17.,25.,math.hypot(vt[0],vt[1],2.2*vt[2]))); out[cles[j]]['cheveux']=o[h_]*vif*.24; j+=1          # cheveux courts : fixés au crâne ; à peine les pointes en sprint ou en saut
        return out
def points_pied(ch,sd,P):
    """sommets monde de la chaussure pour une pose"""
    ch.pose(P,peau=False); M=ch.world['f',sd]; te=P.get('toe'+('l' if sd<0 else 'r'),0.); R=[]
    for o,v in ch.foot[sd][:2]:
        q=v[::3]; w=ss1(-.42,-.62,q[:,1]); a=te*w; yy,zz=q[:,1]+.50,q[:,2]+.33; R.append(np.c_[q[:,0],-.50+yy*np.cos(a)+zz*np.sin(a),-.33-yy*np.sin(a)+zz*np.cos(a)])
    q=np.vstack(R); return q@M[:3,:3].T+M[:3,3]
def ballon_au_contact(V,p0,d):
    """centre du ballon (z=RB) le long de p0+s*d (plan du sol), posé tout juste contre le pied"""
    d=unit(A(d[0],d[1],0)); f=lambda s:np.linalg.norm(V-(A(p0[0],p0[1],RB)+d*s),axis=1).min()-RB
    S=np.linspace(4,-2,121); k=next((i for i,s in enumerate(S) if f(s)<=0),None)
    if k is None: return A(p0[0],p0[1],RB),False
    a,b=S[k],S[k-1]
    for _ in range(30): m=(a+b)/2; a,b=(m,b) if f(m)<=-.012 else (a,m)
    return A(p0[0],p0[1],RB)+d*b,True
class Ballon:
    """segments entre deux touches : roule en ralentissant, tourne sur lui-même sans patiner"""
    def __init__(s,T): s.T=T                                              # [(t, position, frein)] ; frein : 0 vitesse constante .. 1 s'arrête au bout
    def pos(s,t):
        T=s.T
        if t<=T[0][0]: return T[0][1]
        for (a,p,k),(b,q,_) in zip(T,T[1:]):
            if t<=b: u=(t-a)/(b-a); return p+(q-p)*(u*(1+k)-k*u*u)
        return T[-1][1]
    def rot(s,t,t0=0.,n=30):
        M=Matrix.Rotation(.6,3,'X')@Matrix.Rotation(.3,3,'Y'); N=max(1,int((t-t0)*n/12*4)); L=np.linspace(t0,t,N+1); p=s.pos(t0)
        for a in L[1:]:
            q=s.pos(float(a)); d=q-p; l=np.linalg.norm(d[:2]); p=q
            if l>1e-6: M=Matrix.Rotation(l/RB,3,Vector((-d[1]/l,d[0]/l,0)))@M
        return M
    def mat(s,t): return Matrix.Translation(s.pos(t))@s.rot(t).to_4x4()
