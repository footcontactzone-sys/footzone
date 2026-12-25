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
@AC.acc
def sans_capuche(s,col=None,blanc=False):
    """haut ras du cou (ou col de chemise blanche) à la place de la capuche"""
    retire(s,'capuche','cord'); q=np.linspace(0,2*np.pi,65); ey=.07-.41*np.cos(q); s.lie(B.tubes([(np.c_[.435*np.sin(q),ey,8.42+.15*(ey-.07)/.40],.070)],B.mat(s.n+'rasc',col or s.c['top'],rough=.9,tissu='cotes'),s.n+'rasc',s.I+5),'chest')
@AC.acc
def costume(s,chemise='#f1f1f4'):
    """veste de costume trop grande : épaules larges, pan long, manches qui mangent les mains ; pantalon qui tombe sur les baskets"""
    retire(s,'capuche','cord','bas','cuff','chev','bande'); n,I=s.n,s.I; mt=B.bpy.data.materials[n+'top']; mp=B.bpy.data.materials[n+'pan']; V=[]; N,M=12,80
    for i,t in enumerate(np.linspace(0,1,N)):
        z=6.35-2.25*t; g=.05+.17*t; th=np.linspace(g,2*np.pi-g,M); r=1.00+.12*t+.018*np.sin(th*6+1)*t; V.append(np.c_[np.sin(th)*r,.03-np.cos(th)*(.735+.075*t+.016*np.sin(th*5)*t),np.full(M,z)-.10*np.exp(-((np.minimum(th,2*np.pi-th)-g)/.35)**2)*t])
    s.lie(B.obj(n+'pans',np.vstack(V),B.grid_faces(N,M),mt,I+4),'top')
    for sd in(-1,1):
        W=s.J['w',sd]; u=B.unit(W-s.J['e',sd]); s.bague(W-u*.62,W+u*.44,(.315,.315),mt,'manchel%d'%sd,I+4,('fore',sd),.035); s.bague(A(sd*.52,.05,.24),A(sd*.52,.05,1.50),(.335,.375),mp,'basp%d'%sd,I+6,('sh',sd),.060); s.bague(A(sd*.52,.04,.52),A(sd*.52,.04,.80),(.375,.415),mp,'pli%d'%sd,I+6,('sh',sd),.055)
    q=np.linspace(.20,2*np.pi-.20,60); C=[]                                         # col de chemise
    for z,r1,r2,yc in((8.05,.50,.40,.05),(8.36,.480,.44,.085),(8.60,.455,.43,.095),(8.63,.44,.415,.095),(8.45,.52,.50,.08),(8.30,.56,.53,.07)): C.append(np.c_[np.sin(q)*r1,yc-np.cos(q)*r2,np.full(60,z)-.10*(1+np.cos(q))/2*(z>8.2)])
    s.lie(B.obj(n+'colch',np.vstack(C),B.grid_faces(6,60),B.mat(n+'colch',chemise,rough=.8),I+5),'chest')
    y=lambda z:float(AC.touche(s,s.dtop,A(0,0,z),A(0,-1,0))[1])                     # cravate mal serrée
    zz=np.linspace(8.02,6.62,22); w=np.interp(zz,[6.62,6.78,7.7,7.95,8.02],[.02,.155,.085,.11,.13]); P=[];
    for z,a in zip(zz,w): yy=min(y(z),-.40)-.035; P+=[(-a,yy,z),(-a*.4,yy-.022,z),(a*.4,yy-.022,z),(a,yy,z)]
    s.lie(B.obj(n+'cravate',np.array(P)+A(.03,0,0),B.grid_faces(22,4),B.mat(n+'cravate','#c9302f',rough=.45,spec=.5),I+7),'top')
@AC.acc
def trop_grand(s,larg=.24,bas=.62,manche=1.34):
    """maillot de grand : large, descend sur les cuisses, manches jusqu'au coude"""
    for q in s.skinned:
        nm=q['o'].name.split('.')[0][len(s.n):]
        if nm not in('top','dec','col','liseB') or nm=='col': continue
        v=q['v']; t=B.ss1(7.95,6.7,v[:,2]); br=np.zeros(len(v),bool)
        for sd in(-1,1):
            S,E=s.J['s',sd],s.J['e',sd]; u=B.unit(E-S); a=(v-S)@u; m=(v[:,0]*sd>.95)&(a>.05)&(np.linalg.norm(v-S-np.outer(a,u),axis=1)<.75)&(v[:,2]>6.2) if nm=='top' else np.zeros(len(v),bool); br|=m; k=B.ss1(.05,.9,a[m]); r=v[m]-S-np.outer(a[m],u); v[m]=S+np.outer(a[m]*(1+(manche-1)*k),u)+r*(1+.24*k)[:,None]
        c=~br; v[c,0]*=(1+larg*t[c]); v[c,1]=.03+(v[c,1]-.03)*(1+larg*1.15*t[c]); v[c,2]-=bas*B.ss1(6.6,5.0,v[c,2]); q['v']=v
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
    for sd in(-1,1): z=6.38; th=np.linspace(0,1,16); P=np.array([AC.touche(s,s.dtop,A(0,.03,z),A(sd*math.sin(1.25+t*1.75),-math.cos(1.25+t*1.75),0)) for t in th]); c=A(0,.03,z); P=c+(P-c)*1.05; C.append((P,.034))
    s.lie(B.tubes(C,ml,n+'cordons',I+5),'top')
@AC.acc
def torchon(s,col='#f4efe4',raies='#3f6ea8',sd=-1):
    """torchon plié sur l'épaule, deux raies de couleur"""
    AC.chasubles(s,[col],sd); s.hand[-sd]=[(k,o) for k,o in s.hand[-sd] if 'poignee' not in o.name]; q=[q for q in s.skinned if 'chasuble' in q['o'].name][-1]; v=q['v']; xc=sd*.70; v[:,0]=xc+(v[:,0]-xc)*.80; m=B.mat(s.n+'torchon',vcol=True,rough=.9); o=q['o']; o.data.materials[0]=m; o.pass_index=s.I+5; C=np.tile(lin(col),(len(v),1)); z=v[:,2]
    for a in(6.70,6.86): C[np.abs(z-a)<.050]=lin(raies)
    at=o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.c_[C,np.zeros(len(C))].astype(np.float32).ravel())
@AC.acc
def tel_main(s,sd=1,main='demi',col='#23283a'):
    """téléphone dans la main, écran vers la personne ; dos uni, sans logo"""
    v,f=pave((sd*.02,-.185,-.90),(.225,.028,.450),.013,.03); tenir(s,sd,main,'tel',v,f,B.mat(s.n+'tel',col,rough=.35,spec=.6),7); v,f=pave((-sd*.09,-.150,-1.22),(.070,.016,.080),.009,.02); tenir(s,sd,main,'telcam',v,f,B.mat(s.n+'telcam','#0b0d14',rough=.2,spec=.8),5); v,f=pave((sd*.02,-.220,-.90),(.205,.004,.425),.008,.002); tenir(s,sd,main,'ecran',v,f,B.mat(s.n+'ecran','#cfe3ff',emit=1.1),5)
@AC.acc
def carnet(s,sd=-1,main='demi',col='#27406b'):
    """petit carnet à spirale ouvert sur la main"""
    v,f=pave((0,-.20,-.62),(.330,.022,.430),.014,.02); tenir(s,sd,main,'carnet',v,f,B.mat(s.n+'carnet',col,rough=.6),7); v,f=pave((0,-.235,-.62),(.305,.016,.405),.012,.01); tenir(s,sd,main,'pages',v,f,B.mat(s.n+'pages','#f7f4ea',rough=.9),5); L=[]
    for x in np.linspace(-.26,.26,9): t=np.linspace(0,2*np.pi,15); L.append((np.c_[np.full(15,x),-.21+.050*np.cos(t),-1.045+.050*np.sin(t)],.010))
    s.hand[sd].append((main,B.tubes(L,B.mat(s.n+'spirale','#c9ced8',rough=.25,spec=.9),s.n+'spirale',s.I+9,6)))
@AC.acc
def stylo(s,sd=1,main='poing'):
    P=np.array([(-sd*.26,-.42,-.30),(-sd*.10,-.30,-.46),(sd*.16,-.16,-.66)]); s.hand[sd].append((main,B.tubes([(P,np.array([.020,.034,.034]))],B.mat(s.n+'stylo','#d8412f',rough=.3,spec=.7),s.n+'stylo',s.I+7,10)))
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
    q=z+x.abs()*.18; return [(q.sup(7.36),'#e6dac0'),((q-7.30).abs().inf(.085),'#8c2f36'),((q-7.12).abs().inf(.030),'#e6dac0')]
def pan_daron(x,y,z):
    c=x.abs().sup(.50); yy=(z-2.92).max(0.)*.0202-(2.92-z).max(0.)*-.056-.17; d=y-yy; return [(c*d.abs().inf(.10),'#e6dac0'),(c*d.abs().inf(.030),'#8c2f36')]
def haut_recruteur(x,y,z):
    """costume : chemise dans l'ouverture, revers, boutons, pochette"""
    av=y.inf(-.05,.02); ax=x.abs(); v=(z-6.42)*.33; e=ax-v; o=z.sup(6.42); lar=.27; rev=o*e.sup(0.)*e.inf(lar)*z.inf(8.3); cr=(z-7.60-(ax-v)*.35).abs().inf(.016)*rev*(ax-v).sup(.10); bt=lambda c:((x-.02)*(x-.02)+(z-c)*(z-c)).inf(.0030,.0008); p=(x-.58).abs().inf(.16)*(z-7.22).abs().inf(.045); r=((x/.21).frac()-.5).abs().inf(.020,.012); return [(r,'#8a8fa8'),(av*rev,'#7d829b'),(av*o*(e-lar).abs().inf(.016)*z.inf(8.0),'#3c4054'),(av*cr,'#3c4054'),(av*o*e.inf(0.),'#f1f1f4'),(av*o*e.abs().inf(.014),'#3c4054'),(av*(1-o)*x.abs().inf(.016),'#3c4054'),(av*bt(6.25),'#262938'),(av*bt(5.88),'#262938'),(av*p,'#c9302f')]
def pan_recruteur(x,y,z): return [(((x/.21).frac()-.5).abs().inf(.020,.012),'#8a8fa8'),((x.abs()-.50).abs().inf(.018)*y.inf(0.),'#555a72')]
def haut_frere(x,y,z):
    """maillot de grand : larges rayures verticales marine, bande claire au bas"""
    m=TE.manche(x,y,z); return [((1-m)*((x/.62+.25).frac()-.5).abs().inf(.115,.012),'#17324f'),(m*TE.bout(x,y,z).sup(.90),'#17324f'),(z.inf(5.16),'#17324f'),((z-5.23).abs().inf(.022),'#ffe9b8')]
def haut_arbitre(x,y,z):
    """maillot d'arbitre : épaules et manches noires, deux poches poitrine"""
    m=TE.manche(x,y,z); av=y.inf(-.05,.02); q=z+x.abs()*.10; d=(x.abs()-.46); pc=d.abs().inf(.215)*(z-7.02).abs().inf(.25); pi=d.abs().inf(.188)*(z-7.02).abs().inf(.223); return [((1-m)*q.sup(7.72),'#17171c'),((1-m)*(q-7.66).abs().inf(.022),'#ffffff'),(m,'#17171c'),(m*TE.bout(x,y,z).sup(.93),'#ffd21f'),(av*pc*(1-pi),'#17171c'),(av*d.abs().inf(.20)*(z-7.19).abs().inf(.022),'#17171c'),(z.inf(5.11),'#17171c')]
def bas_arbitre(x,y,z): return [(z.sup(1.84),'#ffd21f'),((z-1.72).abs().inf(.030),'#ffd21f')]
TE.T.update(daronne=dict(haut=haut_daronne,pan=pan_daronne),daron=dict(haut=haut_daron,pan=pan_daron),recruteur=dict(haut=haut_recruteur,pan=pan_recruteur),petit_frere=dict(haut=haut_frere,short=TE.short('#ff7a3d','#ff7a3d','#ffe9b8'),ch=TE.chausse('#17324f','#ffe9b8')),arbitre=dict(haut=haut_arbitre,short=TE.short('#17171c','#2a2a32','#ffd21f'),ch=bas_arbitre))
