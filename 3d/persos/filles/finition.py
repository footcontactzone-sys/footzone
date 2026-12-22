"""Style encre + trames pour les filles : lumière verte et rose coupée sur les cheveux, contour fin autour de la queue-de-cheval, pas de trame sur la peau."""
import numpy as np,cv2
def styler(st,chemin,cc,filles=(1,),ep=4.2,melange=False,n=3):
    p=st.load(chemin); idx=np.round(p['Object Index']); em=p['Emission'][...,:3].sum(-1)>.0015; g=np.isin(idx//10,filles)&(idx>=10); k=idx%10; al=np.maximum(p['Diffuse Color'][...,:3],0); rgb=p['Combined'][...,:3]; l=np.float32([.2126,.7152,.0722]); ra=(rgb@l)/np.maximum(al@l,.004); ra=np.where(k==1,np.sqrt(ra*ra+.40**2),ra); neu=al*ra[...,None]*np.float32([1.05,.99,.94])
    tn=np.where(((k==0)|(k==2))[...,None],np.float32([.72,.80,.90]),1.)
    qe=(g&(k==0)&~em)[...,None]; rq=np.clip(neu.sum(-1)/np.maximum(al.sum(-1),1e-4),0,3)[...,None]; neu=np.where(qe,al*np.float32([1.10,1.01,.93])*1.25*rq**1.45,neu)          # queue : boucles plus contrastées
    a=np.where(g&~em&((k==0)|(k==2)),.92,np.where(g&~em&(k==1),.60,0.))[...,None]; C=p['Combined'].copy(); C[...,:3]=rgb*(1-a)+neu*tn*a; p['Combined']=C.astype(np.float32); Q=(g&(k==0)&~em&(p['cou']>.75)).astype(np.float32)          # la queue (les petits cheveux fins ont cou=.5)
    if melange:
        s=st.grade({q:v.copy() for q,v in p.items()},dict(cc,lisse=0.),n); s2=st.grade(p,dict(cc,lisse=1.),n); m=cv2.GaussianBlur(cv2.resize(g.astype(np.float32),(st.W,st.H)),(0,0),1.)[...,None]; s=s*(1-m)+s2*m
    else: s=st.grade(p,dict(cc,lisse=1.),n)
    e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2); M=(cv2.resize(Q,(st.W,st.H),interpolation=cv2.INTER_LINEAR)>.5).astype(np.uint8); u=max(1,int(round(ep*1.5))); M=cv2.morphologyEx(cv2.morphologyEx(M,cv2.MORPH_CLOSE,e(u)),cv2.MORPH_OPEN,e(int(u*1.5))); nb,lb,sta,_=cv2.connectedComponentsWithStats(M); M=np.isin(lb,[i for i in range(1,nb) if sta[i,4]>max(.12*sta[1:,4].max(),60*ep*ep)]).astype(np.uint8) if nb>1 else M; M=(cv2.GaussianBlur(M.astype(np.float32),(0,0),ep*.8)>.5).astype(np.uint8)
    fo=cv2.resize((idx>=90).astype(np.float32)+(idx<10),(st.W,st.H)); tr=cv2.GaussianBlur(((fo>.25)&(cv2.erode(M,e(1))>0)).astype(np.float32),(0,0),1.)[...,None]; s=s*(1-tr)+st.hexc('#2f1a14')*tr       # jamais de décor visible entre les mèches
    vt=((s[...,1]>s[...,0]*.98)&(cv2.erode(M,e(2))>0)).astype(np.float32); vt=np.clip(cv2.GaussianBlur(cv2.dilate(vt,e(1)),(0,0),1.)*1.3,0,1)[...,None]; s=s*(1-vt)+st.hexc('#3a2018')*vt       # ni reflet vert
    d=np.where(M>0,cv2.distanceTransform(M,cv2.DIST_L2,5),-cv2.distanceTransform(1-M,cv2.DIST_L2,5)); lg=np.clip(ep*(.5+.10*st.BRUSH)+.6-np.abs(d),0,1); lg=cv2.GaussianBlur(lg.astype(np.float32),(0,0),.7)[...,None]*.93; return st.cl(s*(1-lg)+st.hexc('#0a0626')*lg)
