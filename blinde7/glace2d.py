"""Petite glace transparente et bleutée peinte sur l'image finie (1/01/2027) : la goutte gelée au nez, les mini glaçons au bord de la capuche. Accrochée à la tête du perso (HD) : elle suit le mouvement.
Dans le plan 3D : glace=[(perso,(x,y,z) du haut dans la tête,longueur,demi-largeur,'goutte' ou 'glacon',penche)]. Après le style : glace2d.pose(f,cc,cam,to,lens,W,H)"""
import cv2,numpy as np
A=lambda *a:np.array(a,float)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def profil(s,forme):
    if forme=='goutte': return (.20+.80*ss(.05,.62,s)**1.15)*np.sqrt(np.clip(1-(np.clip((s-.62)/.38,0,1))**2,0,1))
    return (np.clip(1-s,0,1)**.95*(1+.10*np.sin(s*15.+1))+.55*np.exp(-(s/.13)**2))*ss(1.02,.97,s)+.13*ss(1.,.9,s)*(s>.5)
def dessine(f,a,b,l,forme,q=6):
    """a, b : haut et bas en pixels ; l : demi-largeur en pixels"""
    d=b-a; L=np.hypot(*d); d=d/L; n=A(-d[1],d[0]); m=l+6; P=np.array([a-n*m,a+n*m,b-n*m,b+n*m]); x0,y0=np.int32(np.floor(P.min(0)-6)); x1,y1=np.int32(np.ceil(P.max(0)+6)); H,W=f.shape[:2]; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<3 or y1-y0<3: return
    R=f[y0:y1,x0:x1].astype(np.float32); G=cv2.resize(R,None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC); h,w=G.shape[:2]; X,Y=np.meshgrid((np.arange(w)+.5)/q+x0-a[0],(np.arange(h)+.5)/q+y0-a[1]); s=(X*d[0]+Y*d[1])/L; u=X*n[0]+Y*n[1]; hw=l*profil(np.clip(s,0,1),forme); u_=u/np.maximum(hw,.3); dist=(hw-np.abs(u))*.9; dist=np.minimum(dist,(1-s)*L+(.0 if forme=='goutte' else .6)); dist=np.minimum(dist,s*L+.8); M=np.clip(dist*1.2+.5,0,1)
    gx=np.float32((a[0]-x0+d[0]*s*L-n[0]*u*.75)*q); gy=np.float32((a[1]-y0+d[1]*s*L-n[1]*u*.75)*q); r=cv2.remap(cv2.GaussianBlur(G,(0,0),q*.9),gx,gy,1,borderMode=1)          # ce qu'on voit au travers : à l'envers, comme dans une vraie goutte
    L_=(r@np.float32([.11,.59,.30]))[...,None]; gl=np.float32((255,214,140)); c=r*.26+gl*(.52+.26*L_/255)          # bleu glace, clair, on devine la peau derrière
    bord=ss(.45,1.,np.abs(u_))[...,None]; c=c*(1-.42*bord)+np.float32((196,128,62))*.42*bord; bas=(ss(.52,.86,s)*ss(1.02,.90,s)*ss(1.,.35,np.abs(u_+.12)))[...,None]; c=c+np.float32((70,64,52))*bas*.9
    ey,ex=(.40,-.36) if forme=='goutte' else (.22,-.34); ec=np.exp(-(((s-ey)/(.13 if forme=='goutte' else .17))**2+((u_-ex)/.20)**2)*1.4)[...,None]; c=c+(255-c)*np.clip(ec*1.25,0,1)*.95; e2=np.exp(-(((s-.80)/.05)**2+((u_-.34)/.17)**2))[...,None]; c=c+(255-c)*e2*.55
    an=(np.clip(1-np.abs(dist-.35)/.95,0,1)*.62)[...,None]; en=np.float32((118,58,26)); fo=ss(.0,.16,s) if forme=='goutte' else ss(-.02,.14,s); op=(M*fo*(.90 if forme=='goutte' else .88))[...,None]; an=an*fo[...,None]; o=G*(1-op)+np.clip(c,0,255)*op; o=o*(1-an)+en*an; f[y0:y1,x0:x1]=np.clip(cv2.resize(o,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA),0,255).astype(f.dtype)
def pose(f,cc,cam,to,lens,W,H):
    import foule as F
    for c,p,L,l,forme,*pe in cc.get('glace',()):
        HD=cc['HD'][c]; k=pe[0] if pe else 0.; P=[F.proj((HD@A(*q,1.))[:3],cam,to,lens,W,H) for q in(p,(p[0]+k,p[1],p[2]-L))]; e=np.linalg.norm(HD[:3,0]); dessine(f,A(*P[0][:2]),A(*P[1][:2]),l*e*P[0][3],forme)
    return f
