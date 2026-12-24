"""Style encre + trames pour les filles : lumière verte et rose coupée sur les cheveux, contour fin autour de la queue-de-cheval, pas de trame sur la peau."""
import numpy as np,cv2
def styler(st,chemin,cc,filles=(1,),ep=4.2,melange=False,n=3):
    p=st.load(chemin); idx=np.round(p['Object Index']); em=p['Emission'][...,:3].sum(-1)>.0015; g=np.isin(idx//10,filles)&(idx>=10); k=idx%10; al=np.maximum(p['Diffuse Color'][...,:3],0); rgb=p['Combined'][...,:3]; l=np.float32([.2126,.7152,.0722]); ra=(rgb@l)/np.maximum(al@l,.004); ra=np.where(k==1,np.sqrt(ra*ra+.40**2),ra); neu=al*ra[...,None]*np.float32([1.05,.99,.94])
    tn=np.where(((k==0)|(k==2))[...,None],np.float32([.72,.80,.90]),1.)
    a=np.where(g&~em&((k==0)|(k==2)),.92,np.where(g&~em&(k==1),.60,0.))[...,None]; C=p['Combined'].copy(); C[...,:3]=rgb*(1-a)+neu*tn*a; p['Combined']=C.astype(np.float32); Q=(g&(k==0)&~em&(p['cou']>.75)).astype(np.float32)          # la queue (les petits cheveux fins ont cou=.5)
    if melange:
        s=st.grade({q:v.copy() for q,v in p.items()},dict(cc,lisse=0.),n); s2=st.grade(p,dict(cc,lisse=1.),n); m=cv2.GaussianBlur(cv2.resize(g.astype(np.float32),(st.W,st.H)),(0,0),1.)[...,None]; s=s*(1-m)+s2*m
    else: s=st.grade(p,dict(cc,lisse=1.),n)
    e=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2); M=(cv2.resize(Q,(st.W,st.H),interpolation=cv2.INTER_LINEAR)>.5).astype(np.uint8); u=max(1,int(round(ep*1.5))); M=cv2.morphologyEx(cv2.morphologyEx(M,cv2.MORPH_CLOSE,e(u)),cv2.MORPH_OPEN,e(int(u*1.5))); nb,lb,sta,_=cv2.connectedComponentsWithStats(M); M=np.isin(lb,[i for i in range(1,nb) if sta[i,4]>max(.12*sta[1:,4].max(),60*ep*ep)]).astype(np.uint8) if nb>1 else M; M=(cv2.GaussianBlur(M.astype(np.float32),(0,0),ep*.8)>.5).astype(np.uint8)
    F_=(cv2.morphologyEx(M,cv2.MORPH_CLOSE,e(int(ep*3)))>0)&(M==0); nb,lb,sta,_=cv2.connectedComponentsWithStats(F_.astype(np.uint8)); M=np.where(np.isin(lb,[i for i in range(1,nb) if sta[i,4]<60*ep*ep])&F_,1,M).astype(np.uint8); nb,lb,sta,_=cv2.connectedComponentsWithStats(1-M); pt=[i for i in range(1,nb) if sta[i,4]<90*ep*ep]; trou=np.isin(lb,pt)&(M==0); M=np.where(trou,1,M).astype(np.uint8); s=np.where(cv2.dilate(trou.astype(np.uint8),e(2))[...,None]>0,st.hexc('#2b1712'),s)      # petits trous entre les boucles : ombre brune
    fo=cv2.resize((idx>=90).astype(np.float32)+(idx<10),(st.W,st.H)); tr=cv2.GaussianBlur(((fo>.25)&(cv2.erode(M,e(1))>0)).astype(np.float32),(0,0),1.)[...,None]; s=s*(1-tr)+st.hexc('#54301f')*tr       # jamais de décor visible entre les mèches
    vt=((s[...,1]>s[...,0]*.98)&(cv2.erode(M,e(2))>0)).astype(np.float32); vt=np.clip(cv2.GaussianBlur(cv2.dilate(vt,e(1)),(0,0),1.)*1.3,0,1)[...,None]; s=s*(1-vt)+st.hexc('#54301f')*vt       # ni reflet vert
    s=meches(st,s,p,Q>0,M,ep)
    d=np.where(M>0,cv2.distanceTransform(M,cv2.DIST_L2,5),-cv2.distanceTransform(1-M,cv2.DIST_L2,5)); lg=np.clip(ep*(.5+.10*st.BRUSH)*(cc.get('trait',.5 if cc.get('encrage') else None) or 1.)+.6-np.abs(d),0,1); lg=cv2.GaussianBlur(lg.astype(np.float32),(0,0),.7)[...,None]*.93; return st.cl(s*(1-lg)+st.hexc('#0a0626')*lg)
def meches(st,s,p,Q,M,ep):
    """encre entre les mèches bouclées : une ligne par frontière de mèche, plus fine là où une boucle passe devant elle-même"""
    from scipy.ndimage import distance_transform_edt as edt
    if not Q.any(): return s
    y0,x0=[max(0,q.min()-4) for q in np.where(Q)]; y1,x1=[q.max()+5 for q in np.where(Q)]; q=Q[y0:y1,x0:x1]; lab=np.where(q,np.round((p['cou'][y0:y1,x0:x1]-.80)/.01),-1).astype(int); net=np.full(q.shape,-1)
    for i in np.unique(lab[lab>=0]): m=cv2.morphologyEx((lab==i).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); net[m>0]=i
    if not (net>=0).any(): return s
    j=edt(net<0,return_distances=False,return_indices=True); net=net[j[0],j[1]]; H,W=Q.shape; fx,fy=st.W/W,st.H/H; sz=(int(round((x1-x0)*fx)),int(round((y1-y0)*fy))); ox,oy=int(round(x0*fx)),int(round(y0*fy)); L=np.zeros((sz[1],sz[0]),np.float32); B_=L.copy()
    z=p['Depth'][y0:y1,x0:x1].astype(np.float32); hi=cv2.dilate(np.where(q,z,-1e3).astype(np.float32),np.ones((5,5))); lo=cv2.erode(np.where(q,z,1e3).astype(np.float32),np.ones((5,5))); fort=cv2.GaussianBlur(cv2.resize(((hi-lo>.14)&q).astype(np.float32),sz,interpolation=cv2.INTER_LINEAR),(0,0),ep*1.1); fort=st.sst(.35,.75,fort)          # encre seulement où une mèche passe nettement devant une autre
    for i in np.unique(net): m=(cv2.GaussianBlur(cv2.resize((net==i).astype(np.float32),sz,interpolation=cv2.INTER_LINEAR),(0,0),ep*.42)>.5).astype(np.uint8); d=np.minimum(cv2.distanceTransform(m,cv2.DIST_L2,5)+(m==0)*99,99); L=np.maximum(L,np.clip(ep*.26*(.4+.6*fort)+.5-d+.4,0,1)*fort); B_=np.maximum(B_,np.clip(ep*.55-d*.8,0,1)*.85)
    e=np.zeros_like(z)
    for ax in(0,1): dz=np.abs(z-np.roll(z,1,ax)); e=np.maximum(e,((dz>.16)&q&np.roll(q,1,ax)).astype(np.float32))
    e=cv2.GaussianBlur(cv2.resize(e,sz,interpolation=cv2.INTER_LINEAR),(0,0),ep*.30); L=np.maximum(L,st.sst(.30,.65,e)*.6); G=np.zeros((st.H,st.W),np.float32); h,w=min(sz[1],st.H-oy),min(sz[0],st.W-ox); G[oy:oy+h,ox:ox+w]=L[:h,:w]; G2=np.zeros_like(G); G2[oy:oy+h,ox:ox+w]=cv2.GaussianBlur(B_,(0,0),ep*.3)[:h,:w]; G2=(G2*(M>0))[...,None]; s=s*(1-G2)+s*np.float32([.42,.33,.36])*G2          # ailleurs : simple ombre brune entre deux mèches
    G=(cv2.GaussianBlur(G,(0,0),.6)*(M>0))[...,None]*.90; return s*(1-G)+st.hexc('#0a0626')*G
