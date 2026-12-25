"""Karim bras croisés : enlève les petits traits cassés dans le pli entre la manche et le torse (dessins K0 à K66). Tout le reste (main, poignets, fermeture, contour) ne change pas.
python3 plis_karim.py DOSSIER_IMAGES DOSSIER_SORTIE K10 K11 …"""
import cv2,numpy as np,sys
def net(i,fixe=False):
    E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); B,G,R=[i[...,k].astype(int) for k in range(3)]; f=cv2.medianBlur(i,23); fb,fg,fr=[f[...,k].astype(int) for k in range(3)]; lum=lambda b,g,r:.114*b+.587*g+.299*r; fin=lum(fb,fg,fr)-lum(B,G,R)>9
    rouge=(fr>222)&(fg<105)&(fb<110); haut=np.zeros(R.shape,bool); haut[:1125]=True; rouge|=haut&(fr>170)&(fg<95)&(fb<95); blanc=(fr>205)&(fg>185)&(fb>185); autre=cv2.morphologyEx((~(rouge|blanc)).astype(np.uint8),cv2.MORPH_OPEN,E(9)); n,lb,st,_=cv2.connectedComponentsWithStats(autre); autre=np.isin(lb,[k for k in range(1,n) if st[k,4]>1500]).astype(np.uint8); autre=cv2.dilate(autre,E(15))>0          # main, poignets, fermeture : intouchables, avec leur contour
    z=np.zeros(R.shape,bool); z[1000:1330,175:530]=True; z[1000:1330,595:900]=True; m=fin&z&~autre; coeur=(R<150)&(G<75) if not fixe else (R<215)          # bras immobiles : tout trait fin du pli, pour qu'aucun n'apparaisse puis disparaisse
    n,lb,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m.astype(np.uint8),E(5))); ok=np.zeros(n,bool); ok[np.unique(lb[coeur&m])]=True; ok[0]=False; m=ok[lb]&m; m=cv2.dilate(m.astype(np.uint8),E(5)); m[autre]=0
    return cv2.inpaint(i,m,4,cv2.INPAINT_TELEA),m
def chaines(i,y0=1000,y1=1500):
    """traits entre les doigts dessinés en petits maillons (main vue de biais) : redessinés en un seul trait fin et lisse"""
    from skimage.morphology import skeletonize; from scipy.ndimage import gaussian_filter1d
    Z=i[y0:y1].copy(); B,G,R=[Z[...,k].astype(int) for k in range(3)]; E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); encre=((R<150)&(G<105)&(B<95)&(cv2.cvtColor(cv2.morphologyEx(Z,cv2.MORPH_CLOSE,E(13)),cv2.COLOR_BGR2GRAY).astype(int)-cv2.cvtColor(Z,cv2.COLOR_BGR2GRAY)>28)).astype(np.uint8)
    n,lb,st,_=cv2.connectedComponentsWithStats(1-encre,connectivity=4); trous=np.isin(lb,[k for k in range(1,n) if 2<=st[k,4]<=70]); 
    if not trous.any(): return i,0
    p=(encre>0)|trous; n,lb,st,_=cv2.connectedComponentsWithStats(p.astype(np.uint8),connectivity=8); fait=0
    for k in np.unique(lb[trous]):
        if k==0 or st[k,4]>1500 or max(st[k,2:4])<25: continue
        m=(lb==k); peau=cv2.dilate(m.astype(np.uint8),E(9))>0; peau&=~m
        if ((R>140)&(G>85)&(R-B>45))[peau].mean()<.60: continue                                              # seulement des traits posés sur la main
        ys,xs=np.where(skeletonize(m)); P=np.c_[xs,ys].astype(float); c=P.mean(0); u=np.linalg.svd(P-c,full_matrices=False)[2][0]; s=(P-c)@u; o=np.argsort(s); v=np.array([-u[1],u[0]]); S=np.arange(s.min(),s.max()+1); w=np.interp(S,s[o],((P-c)@v)[o]); w=gaussian_filter1d(w,6,mode='nearest'); Q=c+np.outer(S,u)+np.outer(w,v)
        Z=cv2.inpaint(Z,cv2.dilate(m.astype(np.uint8),E(5)),4,cv2.INPAINT_TELEA); g=np.zeros(m.shape,np.uint8); cv2.polylines(g,[np.int32(np.round(Q*16))],False,255,2,cv2.LINE_AA,4); a=(g/255.*.62)[...,None]; Z=np.uint8(Z*(1-a)+np.array((22,30,48))*a+.5); fait+=1
    i=i.copy(); i[y0:y1]=Z; return i,fait
if __name__=='__main__':
    D,O=sys.argv[1:3]
    for n in sys.argv[3:]: i=cv2.imread('%s/%s.jpg'%(D,n)); k=int(n[1:]); r,m=net(i,k<=57) if k<=66 else (i,np.zeros(1)); r,c=chaines(r) if 58<=k<=76 else (r,0); cv2.imwrite('%s/%s.jpg'%(O,n),r,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); print(n,int(m.sum()),c)
