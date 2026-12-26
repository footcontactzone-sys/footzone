"""Smartphone 3D, seul ou tenu à une main. L'écran montre une VRAIE capture de l'appli (objets/captures/), collée nette après le style : jamais redessinée, jamais tramée.
t=Telephone(s, capture)            crée le téléphone (repère : largeur x, hauteur z, écran vers -y ; 1 unité = 17,6 cm)
t.poser(M)                         M : matrice 4x4 numpy
t.main(peau, manche)               ajoute une main gauche qui le tient, vue côté écran, avec l'avant-bras
t.coller(im, rendu, cc, L, H)      colle la capture dans l'image finale"""
import os,cv2,numpy as np,bpy
from mathutils import Matrix
ICI=os.path.dirname(os.path.abspath(__file__)); L_,H_,EP=.436,.900,.050; EL,EH=.402,.402*992/480; R=.066
def arrondi(l,h,r,n=12):
    P=[]
    for cx,cz,a in((l/2-r,h/2-r,0),(-l/2+r,h/2-r,90),(-l/2+r,-h/2+r,180),(l/2-r,-h/2+r,270)): t=np.radians(np.linspace(a,a+90,n)); P.append(np.c_[cx+r*np.cos(t),cz+r*np.sin(t)])
    return np.vstack(P)
class Telephone:
    def __init__(s,B,capture='carte-lyon.png',idx=96):
        s.B=B; s.cap=cv2.imread(capture if os.path.isabs(capture) else ICI+'/captures/'+capture); s.O=[]; add=lambda o:(s.O.append(o),o)[1]
        n=48; V=[];F=[]                                                             # coque aux bords adoucis
        for y,k in((-EP/2,.012),(-EP/2+.006,.004),(-EP/2+.014,0),(EP/2-.016,0),(EP/2-.006,.005),(EP/2,.016)): Q=arrondi(L_-2*k,H_-2*k,R-k); V+=[(x,y,z) for x,z in Q]
        for i in range(5): F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
        F+=[tuple(range(n))[::-1],tuple(range(5*n,6*n))]; o=add(B.obj('tel',V,F,B.mat('tel','#56627f',rough=.45,spec=.4),idx)); s.plat(o)
        Q=arrondi(L_-.018,H_-.018,R-.009); o=add(B.obj('verre',[(x,-EP/2-.0016,z) for x,z in Q],[tuple(range(n))[::-1]],B.mat('verre','#05070c',rough=.15,spec=.5),idx)); s.plat(o)
        Q=arrondi(EL,EH,R-.020); o=add(B.obj('ecran',[(x,-EP/2-.0032,z) for x,z in Q],[tuple(range(n))[::-1]],B.mat('ecran','#141a2c',emit=1.),98)); s.plat(o)
        for x,z,h in((L_/2,.16,.11),(-L_/2,.20,.06),(-L_/2,.10,.075)): p,lo,g=B.grid((x-.03,-.03,z-h),(x+.03,.03,z+h),.004); v,f=B.mesh(B.box(p,(x,0,z),(.0045,.009,h/2),.004),lo,g); add(B.obj('bouton',v,f,s.O[0].data.materials[0],idx))
        p,lo,g=B.grid((-.21,.0,.18),(.05,.07,.45),.006); v,f=B.mesh(B.box(p,(-.115,.026,.335),(.072,.012,.072),.022),lo,g); add(B.obj('bloc',v,f,B.mat('bloc','#1b2032',rough=.3),idx))
        for x,z in((-.147,.367),(-.083,.303)): t=np.linspace(0,2*np.pi,25)[:-1]; add(B.obj('optique',[(x+.027*np.cos(a),.0395,z+.027*np.sin(a)) for a in t],[tuple(range(24))],B.mat('optique','#070a12',rough=.1,spec=.9),idx+3))
        s.poser(np.eye(4))
    def plat(s,o):
        for q in o.data.polygons: q.use_smooth=len(q.vertices)<5
    def poser(s,M): s.M=np.array(M,float); [setattr(o,'matrix_world',Matrix(s.M.tolist())) for o in s.O]
    def main(s,peau='#bd8354',manche='#16803c',poignet='#0d4d25',I=10,bras=True,sd=1):
        """main gauche (sd=1) : paume derrière, pouce sur le bord, quatre doigts qui reviennent de l'autre côté"""
        B=s.B; A=lambda *a:np.array(a,float); su=B.su; cone=B.cone; h=.0036; p,lo,h=B.grid((-.42,-.14,-1.0),(.40,.34,.24),h)
        d=B.box(p,(-.035,.120,-.20),(.160,.045,.180),.055); d=su(d,B.ell(p,(.095,.125,-.310),(.100,.070,.17)),.08); d=su(d,cone(p,(-.03,.140,-.36),(-.03,.170,-.66),.130,.106),.12); d=su(d,cone(p,(-.03,.170,-.66),(-.05,.19,-1.2),.106,.122),.06)
        doigts=[]; bouts=[]
        for z,r,dx,dz in((.052,.98,.000,.016),(-.042,1.02,.004,.006),(-.137,.98,.000,-.004),(-.226,.88,-.008,-.012)):          # quatre doigts fins : ils s'arrêtent au bord du téléphone
            a=A(.055,.118,z*.85-.045); b=A(.205,.112,z+dz*.3); c=A(.268+dx,.046,z+dz); e=A(.273+dx,-.024,z+dz*1.3); f=A(.241+dx*.5,-.060,z+dz*1.5); g=su(su(cone(p,a,b,.050*r,.046*r),cone(p,b,c,.046*r,.0425*r),.03),cone(p,c,e,.0425*r,.0395*r),.025); g=su(g,cone(p,e,f,.0385*r,.0290*r),.018); doigts.append(g); bouts.append((e,f,r)); d=su(d,cone(p,a,b,.050*r,.046*r),.05)
        m=doigts[0]
        for g in doigts[1:]: m=su(m,g,.004)
        d=su(d,m,.020)
        # pouce : base large dans la paume, articulation, légère courbure, bout plus fin posé sur le bord
        T=np.array([A(-.085,.130,-.470),A(-.165,.108,-.365),A(-.222,.074,-.255),A(-.252,.034,-.150),A(-.257,-.006,-.055),A(-.243,-.034,.022)]); RP=[.092,.071,.059,.0505,.0440,.0330]; po=9.+0*d
        from scipy.interpolate import PchipInterpolator as PI; w_=np.linspace(0,5,16); X=np.stack([PI(np.arange(6),T[:,q])(w_) for q in range(3)],1); Y=PI(np.arange(6),RP)(w_)          # une seule courbe douce, de plus en plus fine
        for q in range(15): po=np.minimum(po,cone(p,X[q],X[q+1],Y[q],Y[q+1])) if q else cone(p,X[0],X[1],Y[0],Y[1])
        d=su(d,B.ell(p,(-.110,.118,-.390),(.095,.070,.150)),.09); d=su(d,po,.060); bouts.append((T[3],T[5],1.12)); PLI=(T[3]+T[4])/2-A(0,0,.020)
        tel=B.box(p,(0,0,0),(L_/2-.004,EP/2-.003,H_/2),.02); d=np.maximum(d,-tel)                    # la peau épouse le téléphone, sans le traverser
        # ongles : la peau est aplatie puis creusée d'un cheveu ; l'ongle est une couleur de la peau, pas un objet posé dessus
        O=[]
        for k,(e,f,r) in enumerate(bouts):
            u=(f-e)/np.linalg.norm(f-e); n=A(.55,-.83,0) if k<4 else A(-.62,-.72,.30); n=n-u*(n@u); n/=np.linalg.norm(n); w=np.cross(n,u); la,lo_=.0200*r,.0235*r; ray=.0290*r if k<4 else .0355; c=f+u*(.0085 if k<4 else -.004)*r+n*(ray*.93); q=p-np.float32(c); U,W,N=q@np.float32(u),q@np.float32(w),q@np.float32(n); pl=(np.abs(W/la)**3+np.abs(U/lo_)**3)**(1/3); d=np.where((pl<1.5)&(np.abs(N)<.03),B.smax(d,(N+.35*W**2/la)+.0016*B.ss1(1.06,.94,pl)-.0060*B.ss1(1.0,1.5,pl),.004),d); O.append((c,u,w,n,la,lo_))
        v,f=B.mesh(d,lo,h); ix=((v-lo)/h).T; from scipy.ndimage import map_coordinates as mc; Q=np.sort(np.stack([mc(g,ix,order=1) for g in doigts]),0); pl=B.ss1(.020,.004,Q[1]-Q[0])*B.ss1(.04,.010,Q[0]); co=np.tile(B.lin(peau),(len(v),1)); co=co*(1-.55*pl)[:,None]
        for c,u,w,n,la,lo_ in O:
            q=v-c; U,W,N=q@u,q@w,q@n; e=(np.abs(W/la)**3+np.abs(U/lo_)**3)**(1/3); pres=np.abs(N)<.022; on=(B.ss1(1.02,.90,e)*pres)[:,None]; bo=(np.exp(-((e-1.05)/.085)**2)*(np.abs(N)<.014)*np.clip(1.1-.35*(U/lo_),.6,1.3))[:,None]; lu=(np.exp(-((U-lo_*.80)/(.22*lo_))**2)*pres)[:,None]*on; co=co*(1-on)+(co*A(1.22,1.10,1.10)+A(.085,.055,.055))*on; co=co*(1-np.clip(.62*bo,0,.8))+lu*.07
        dq=v-PLI; dir_=(T[4]-T[3])/np.linalg.norm(T[4]-T[3]); s_=dq@dir_; pp=(np.exp(-((s_-.10*(dq[:,0]+.03)**2*30)/.0055)**2)+.7*np.exp(-((s_+.017)/.0050)**2))*(np.linalg.norm(dq,axis=1)<.075)*B.ss1(.05,.0,v[:,1])*B.ss1(.0,.030,.030-np.abs(dq[:,0]+.004)); co=co*(1-.52*np.clip(pp,0,1))[:,None]          # petit pli à l'articulation
        co=np.c_[co,1-B.ss1(.3,.8,pl)]
        v[:,0]*=sd; f=[q[::-1] for q in f] if sd<0 else f; mp=B.mat('mainp',vcol=True,rough=.5,spec=.35); s.O.append(B.obj('mainp',v,f,mp,I+1,co))
        if bras:
            for nom,a,b,r1,r2,c_,ti,k in(('poignetp',A(-.036,.180,-.70),A(-.044,.19,-.92),.160,.168,poignet,'cotes',5),('manchep',A(-.044,.19,-.88),A(-.25,.42,-3.3),.205,.34,manche,'molleton',4)):
                lo_,hi_=np.minimum(a,b)-.45,np.maximum(a,b)+.45; p,lo,h=B.grid(tuple(lo_),tuple(hi_),.03 if k==4 else .015); u=(b-a)/np.linalg.norm(b-a); t=(p-np.float32(a))@np.float32(u); d=cone(p,a,b,r1,r2); d=d-(.035*np.exp(-((t-.25)/.3)**2)*B.pli(7*t+B.warp(p)*1.3) if k==4 else 0); d=np.maximum(d,-t); d=np.maximum(d,t-np.linalg.norm(b-a)) if k==5 else d; v,f=B.mesh(d,lo,h); v[:,0]*=sd; f=[q[::-1] for q in f] if sd<0 else f; o=B.obj(nom,v,f,B.mat(nom,c_,rough=.9,**(dict(tissu=ti) if k==4 else {})),I+k); B.patron(o,v,f,[(lambda C:np.ones(len(C),bool),a*A(sd,1,1),u*A(sd,1,1),.25,.25)]); s.O.append(o)
        s.poser(s.M)
    def main_fine(s,peau='#dda07c',manche='#e8dcc4',poignet='#7c4a21',I=10,th=.25,bout=.168,z0=-.02,bras=True):
        """main gauche, refaite le 26/12 (doigts fins et longs, phalanges visibles, un seul petit bout dépasse à droite, pouce naturel sur le bord gauche) : même dessin que la main au repos (mains_poses.py)
        th : penchant des doigts (radians) ; bout : où se trouve la 2e articulation du majeur (le bord du téléphone est à .218)"""
        import mains_poses as MP; B=s.B; A=lambda *a:np.array(a,float); c,q=np.cos(th),np.sin(th); R_=np.stack([A(-q,0,c),A(0,1,0),A(-c,0,-q)],1); W=A(bout-.745*c,.128,z0-.745*q); ver=lambda P:R_.T@(A(*P)-W)
        T0=A(.120,-.040,-.150); T3=ver((-.186,-.066,z0+.235)); G=dict(MP.poses()['tel'],p=(T0,ver((-.305,.052,z0+.010)),ver((-.262,-.022,z0+.130)),T3),np=R_.T@A(-.35,-.90,.10)); boite=lambda x:B.box(np.tensordot(x,R_.T,1)+np.float32(W),(0,0,0),(L_/2-.004,EP/2-.003,H_/2),.02)
        v,f,(k,pl),a=MP.gauche(G,.0070,boite,.84); v=v@R_.T+W; co=np.c_[np.asarray(B.lin(peau))[:3]*k+pl,a]; s.O.append(B.obj('mainp',v,f,B.mat('mainp',vcol=True,rough=.5,spec=.30),I+1,co))
        if bras:
            f_=A(c,0,q); a0=W-f_*.02; u0=(-f_*.45+A(-.10,.12,-.85)); u0/=np.linalg.norm(u0)
            for nom,a,b,r1,r2,c_,ti,k in(('poignetp',a0+u0*.10,a0+u0*.34,.168,.178,poignet,'cotes',5),('manchep',a0+u0*.30,a0+u0*2.6,.215,.33,manche,'molleton',4)):
                lo_,hi_=np.minimum(a,b)-.45,np.maximum(a,b)+.45; p,lo,h=B.grid(tuple(lo_),tuple(hi_),.03 if k==4 else .015); u=(b-a)/np.linalg.norm(b-a); t=(p-np.float32(a))@np.float32(u); d=B.cone(p,a,b,r1,r2); d=d-(.035*np.exp(-((t-.25)/.3)**2)*B.pli(7*t+B.warp(p)*1.3) if k==4 else 0); d=np.maximum(d,-t); d=np.maximum(d,t-np.linalg.norm(b-a)) if k==5 else d; v,f=B.mesh(d,lo,h); o=B.obj(nom,v,f,B.mat(nom,c_,rough=.9,**(dict(tissu=ti) if k==4 else {})),I+k); B.patron(o,v,f,[(lambda C:np.ones(len(C),bool),a,u,.25,.25)]); s.O.append(o)
        s.poser(s.M)
    def coller(s,im,rendu,cc,L,H,reflet=.10):
        """im : image finale (float 0-1, RVB) ; rendu : passe Object Index"""
        c=cc['cam']; f=cc['lens']/24*H; P=np.array([(x,-EP/2-.0032,z,1) for x,z in((-EL/2,EH/2),(EL/2,EH/2),(EL/2,-EH/2),(-EL/2,-EH/2))])@s.M.T; q=(P[:,:3]-c[:3,3])@c[:3,:3]; X=np.float32(np.c_[L/2+q[:,0]/-q[:,2]*f,H/2-q[:,1]/-q[:,2]*f]); h,w=s.cap.shape[:2]; G=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),X); src=np.float32(s.cap[...,::-1])/255; src=cv2.resize(src,(w*3,h*3),interpolation=cv2.INTER_CUBIC); G=G@np.diag([1/3,1/3,1.]); k=max(1.,3*w/np.linalg.norm(X[1]-X[0])); src=cv2.GaussianBlur(src,(0,0),max(.3,.42*k)) if k>1.2 else src
        e=cv2.warpPerspective(src,G,(L,H),flags=cv2.INTER_LINEAR); m=cv2.GaussianBlur(cv2.resize((np.round(rendu)==98).astype(np.float32),(L,H),interpolation=cv2.INTER_LINEAR),(0,0),1.); m=B_st(.35,.65,m)[...,None]; return im*(1-m)+np.clip(e,0,1)*m
def B_st(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
