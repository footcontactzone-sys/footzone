"""les nouveaux yeux laissent des morceaux de visage dans les décors calculés à part (numéros d'objet 10 à 39) : on les efface en recopiant l'herbe d'à côté. Appelé par video5.decor_fixe"""
import numpy as np,cv2
def nettoie(d):
    ix=np.round(d['Object Index']); m=((ix>=10)&(ix<40)).astype(np.uint8)
    if not m.sum(): return d
    print('décor nettoyé :',int(m.sum()),'pixels'); m=cv2.dilate(m,np.ones((9,9),np.uint8))>0; H,W=m.shape; ys,xs=np.where(m); sx=np.zeros_like(xs)
    for i,(y,x) in enumerate(zip(ys,xs)):
        L=R=x
        while L>0 and m[y,L]: L-=1
        while R<W-1 and m[y,R]: R+=1
        q=2*L-x if (L>0 and (x-L<=R-x or R>=W-1)) else 2*R-x; sx[i]=np.clip(q,0,W-1)
        if m[y,sx[i]]: sx[i]=max(0,xs[ys==y].min()-3)
    d={k:np.array(v) for k,v in d.items()}
    for k in d: d[k][ys,xs]=d[k][ys,sx]
    return d
