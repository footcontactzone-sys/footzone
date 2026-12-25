"""VÉRIFICATIONS D'UN NOUVEAU PERSO (demande de Kilyan, 25/12) : épaules et nez. À lancer avant de montrer un perso.
epaules(p)            après p.pose, perso de face : du col au bout de l'épaule, la ligne ne fait que descendre (aucune pointe, aucune bosse). Renvoie la plus grande remontée en cm (au plus 0,8)
nez(im,p,cam…)        sur l'image rendue : le nez se voit, il y a une vraie différence de lumière entre le nez et la joue. Renvoie l'écart (au moins 14 sur 255)
rapport(p,im,cc)      les deux, avec un message clair"""
import numpy as np,cv2
CM=17.65; REMONTE=.8; CONTRASTE=14.
def epaules(p):
    V=[]
    for q in p.skinned:
        if q['o'].name.split('.')[0]==p.n+'top': o=q['o']; v=np.empty(3*len(o.data.vertices),np.float32); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); M=np.array(o.matrix_world); V=v@M[:3,:3].T+M[:3,3]
    R=np.array(p.HD)[:3,:3]; c=np.array(p.HD)[:3,3]; C=np.array(p.B['chest'])[:3,:3]; W=np.array(p.skinned[0]['o'].matrix_world)[:3,:3]; dx=W@C@np.array([1.,0,0]); dx/=np.linalg.norm(dx); dz=W@C@np.array([0,0,1.]); dz/=np.linalg.norm(dz); k=p.k; r={}
    for sd in(-1,1):
        M=np.array(p.skinned[0]['o'].matrix_world); S=(M@np.array(p.B['up',sd],float)@np.r_[p.J['s',sd],1.])[:3]; x=(V-c)@dx*sd; z=(V-c)@dz; xs=(S-c)@dx*sd; b=np.linspace(.56*k,xs+.22*k,26); h=np.array([z[(x>a)&(x<=e)].max() if ((x>a)&(x<=e)).any() else np.nan for a,e in zip(b[:-1],b[1:])]); h=h[~np.isnan(h)]; bas=np.minimum.accumulate(h); r[sd]=float((h-bas).max()*CM)
    return max(r.values())
def nez(im,p,cc):
    """im : image finale (BGR, 0 à 255), même cadre que cc"""
    H,W=im.shape[:2]; C=cc['cam']; HD=np.array(p.HD,float); d=(HD[:3,3]-C[:3,3])@C[:3,:3]; f=cc['lens']/24*H; q=(HD@np.array([0,-1.05,-.33,1.]))[:3]-C[:3,3]; q=q@C[:3,:3]; x,y=W/2-q[0]/q[2]*f,H/2+q[1]/q[2]*f; e=float(np.linalg.norm(HD[:3,0]))*f/-d[2]; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float); z=g[int(y-.22*e):int(y+.14*e)+1,int(x-.17*e):int(x+.17*e)+1]
    return float(np.percentile(z,88)-np.percentile(z,12)),e
def rapport(p,im=None,cc=None):
    a=epaules(p); ok=a<=REMONTE; print('épaules %s : remontée %.1f cm (max %.1f)'%('OK' if ok else 'À CORRIGER',a,REMONTE))
    if im is not None: b,e=nez(im,p,cc); k=b>=CONTRASTE; ok&=k; print('nez %s : écart de lumière %.0f (min %.0f), tête de %.0f pixels'%('OK' if k else 'À CORRIGER',b,CONTRASTE,2.25*e))
    return ok
