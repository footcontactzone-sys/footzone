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
        B=s.B; A=lambda *a:np.array(a,float); su=B.su; cone=B.cone; h=.011; p,lo,h=B.grid((-.44,-.17,-1.05),(.44,.36,.42),h)
        d=B.box(p,(-.035,.125,-.20),(.165,.050,.190),.060); d=su(d,B.ell(p,(-.140,.120,-.300),(.115,.085,.165)),.08); d=su(d,B.ell(p,(.095,.130,-.310),(.100,.075,.17)),.08); d=su(d,cone(p,(-.03,.145,-.36),(-.03,.175,-.66),.135,.108),.12); d=su(d,cone(p,(-.03,.175,-.66),(-.05,.20,-1.2),.108,.125),.06)
        doigts=[]
        for i,(z,l,dz) in enumerate(((.075,1.02,.020),(-.045,1.06,.008),(-.163,1.02,-.004),(-.272,.93,-.014))):
            a=A(.055,.120,z*.80-.05); b=A(.205,.108,z+dz*.3); c=A(.262*l**.2,.030,z+dz); e=A(.262-.014*(l<1),-.034,z+dz*1.4); f=A(.214-.010*(l<1),-.056,z+dz*1.6); g=su(su(su(cone(p,a,b,.054,.049),cone(p,b,c,.049,.044),.03),cone(p,c,e,.044,.040),.03),cone(p,e,f,.040,.032),.03); doigts.append(g); d=su(d,cone(p,a,b,.060,.054),.05)
        m=doigts[0]
        for g in doigts[1:]: m=su(m,g,.005)
        d=su(d,m,.022); T=[A(-.150,.105,-.330),A(-.262,.045,-.175),A(-.274,-.022,-.030),A(-.224,-.058,.080)]; po=su(su(cone(p,T[0],T[1],.082,.064),cone(p,T[1],T[2],.064,.056),.04),cone(p,T[2],T[3],.052,.038),.04); d=su(d,po,.045)
        tel=B.box(p,(0,0,0),(L_/2-.004,EP/2-.003,H_/2),.02); d=np.maximum(d,-tel)                    # la peau épouse le téléphone, sans le traverser
        v,f=B.mesh(d,lo,h); ix=((v-lo)/h).T; from scipy.ndimage import map_coordinates as mc; Q=np.sort(np.stack([mc(g,ix,order=1) for g in doigts]),0); pl=B.ss1(.030,.006,Q[1]-Q[0])*B.ss1(.05,.012,Q[0]); co=np.tile(B.lin(peau),(len(v),1)); co=np.c_[co*(1-.6*pl)[:,None],1-B.ss1(.3,.8,pl)]
        v[:,0]*=sd; f=[q[::-1] for q in f] if sd<0 else f; mp=B.mat('mainp',vcol=True,rough=.5,spec=.35); s.O.append(B.obj('mainp',v,f,mp,I+1,co))
        on=B.mat('ongle','#dfa27c',rough=.35,spec=.5)                              # ongles
        for i,(z,l,dz) in enumerate(((.075,1.02,.020),(-.045,1.06,.008),(-.163,1.02,-.004),(-.272,.93,-.014))):
            x0=.240-.012*(l<1); p,lo,h=B.grid((x0-.05,-.13,z+dz*1.5-.04),(x0+.05,.0,z+dz*1.5+.04),.004); v,f=B.mesh(B.ell(p,(x0,-.083,z+dz*1.5),(.027,.009,.021)),lo,h); v[:,0]*=sd; f=[q[::-1] for q in f] if sd<0 else f; s.O.append(B.obj('ongle',v,f,on,I+1))
        if bras:
            for nom,a,b,r1,r2,c_,ti,k in(('poignetp',A(-.036,.180,-.70),A(-.044,.19,-.92),.160,.168,poignet,'cotes',5),('manchep',A(-.044,.19,-.88),A(-.25,.42,-3.3),.205,.34,manche,'molleton',4)):
                lo_,hi_=np.minimum(a,b)-.45,np.maximum(a,b)+.45; p,lo,h=B.grid(tuple(lo_),tuple(hi_),.03 if k==4 else .015); u=(b-a)/np.linalg.norm(b-a); t=(p-np.float32(a))@np.float32(u); d=cone(p,a,b,r1,r2); d=d-(.035*np.exp(-((t-.25)/.3)**2)*B.pli(7*t+B.warp(p)*1.3) if k==4 else 0); d=np.maximum(d,-t); d=np.maximum(d,t-np.linalg.norm(b-a)) if k==5 else d; v,f=B.mesh(d,lo,h); v[:,0]*=sd; f=[q[::-1] for q in f] if sd<0 else f; o=B.obj(nom,v,f,B.mat(nom,c_,rough=.9,**(dict(tissu=ti) if k==4 else {})),I+k); B.patron(o,v,f,[(lambda C:np.ones(len(C),bool),a*A(sd,1,1),u*A(sd,1,1),.25,.25)]); s.O.append(o)
        s.poser(s.M)
    def coller(s,im,rendu,cc,L,H,reflet=.10):
        """im : image finale (float 0-1, RVB) ; rendu : passe Object Index"""
        c=cc['cam']; f=cc['lens']/24*H; P=np.array([(x,-EP/2-.0032,z,1) for x,z in((-EL/2,EH/2),(EL/2,EH/2),(EL/2,-EH/2),(-EL/2,-EH/2))])@s.M.T; q=(P[:,:3]-c[:3,3])@c[:3,:3]; X=np.float32(np.c_[L/2+q[:,0]/-q[:,2]*f,H/2-q[:,1]/-q[:,2]*f]); h,w=s.cap.shape[:2]; G=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),X); src=np.float32(s.cap[...,::-1])/255; src=cv2.resize(src,(w*3,h*3),interpolation=cv2.INTER_CUBIC); G=G@np.diag([1/3,1/3,1.]); k=max(1.,3*w/np.linalg.norm(X[1]-X[0])); src=cv2.GaussianBlur(src,(0,0),max(.3,.42*k)) if k>1.2 else src
        e=cv2.warpPerspective(src,G,(L,H),flags=cv2.INTER_LINEAR); m=cv2.GaussianBlur(cv2.resize((np.round(rendu)==98).astype(np.float32),(L,H),interpolation=cv2.INTER_LINEAR),(0,0),1.); m=B_st(.35,.65,m)[...,None]; return im*(1-m)+np.clip(e,0,1)*m
def B_st(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
