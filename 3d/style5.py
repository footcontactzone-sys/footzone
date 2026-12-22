"""Style + effets BD de la mise en scène 4 s : python3 style5.py DOSSIER [noms] -> DOSSIER/i<nom>.png (1080x1920)"""
import sys,pickle; from post import *
D=sys.argv[1]
def net(p): p={a:v.astype(np.float32) for a,v in p.items()}; p['Object Index']=cv2.medianBlur(np.round(p['Object Index']),3); return p
G=lambda a,q:cv2.GaussianBlur(a,(0,0),q) if q<9 else cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),q/4),(W,H),interpolation=cv2.INTER_LINEAR)
def silhouette(c,e=5): m=(c['hero']>.3).astype(np.uint8); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*e+1,2*e+1))); return G(m.astype(np.float32),1.2)[...,None]
def vitesse(s,c,i,cx,cy,ang,n=70,force=.85):
    """lignes de vitesse : traits qui filent derrière les persos, dans le sens de la course"""
    r=np.random.default_rng(i*31+5); m=np.zeros((H,W,3),np.float32); a=np.zeros((H,W),np.float32); d=np.array([math.cos(ang),math.sin(ang)]); q=np.array([-d[1],d[0]])
    for _ in range(n):
        o=r.uniform(-1150,1150); L=r.uniform(260,1250); x=r.uniform(-900,700); p0=np.array([cx,cy])+q*o+d*x; e=r.uniform(1.2,6.5)*(1+abs(o)/900); P=np.int32(np.array([p0,p0+d*L-q*e,p0+d*L+q*e])*16); cc=hexc(['#ffffff','#ffffff','#19e68c','#ff2e88','#ffd84d'][r.integers(5)]); k=force*sst(60,420,abs(o)+r.uniform(0,160)); cv2.fillPoly(m,[P],cc.tolist(),cv2.LINE_AA,4); cv2.fillPoly(a,[P],float(k),cv2.LINE_AA,4)
    return s*(1-a[...,None])+m*a[...,None]
def flash(s,c,bx,by,i=0):
    """flash BD d'une image : tout passe en encre et blanc, éclat au contact"""
    hero=c['hero'][...,None]; L=lum(G(s,1.5))[...,None]; ink=c['ink'][...,None]; dk=hexc('#0a0626'); f=np.ones_like(s)*hexc('#19e68c'); d=np.hypot(XX-bx,YY-by); g=sst(-.05,.05,1.35-d/900-HS*.9)[...,None]; f=f*(1-g)+hexc('#ffffff')*g; f=lines(f,bx,by,64,i+3,300,'#0a0626',.020)
    P=[(q,star(bx,by,r,12,sd,.1)) for q,r,sd in(('#0a0626',232,4),('#ff2e88',205,4),('#ffd84d',150,6),('#ffffff',92,8))]
    for q,p in P: f=poly(f,p,q)
    b=np.where(L>.40,1.,0.)*hexc('#ffffff')+np.where(L>.40,0.,1.)*dk; b=b*(1-ink)+dk*ink; k=silhouette(c,4); return f*(1-k)+b*k
def compose(n,i=0,charge=None):
    R,c=charge or pickle.load(open('%s/%s.pkl'%(D,n),'rb')); fx=c['fx']; s=grade(net(R['plein']),c,i)
    if 'fond' in R:
        c2=dict(c); f=grade(net(R['fond']),c2,i); om=cv2.resize(R['plein']['Ombre'].astype(np.float32),(W,H)); k=silhouette(c,4); idx=cv2.resize(np.round(R['fond']['Object Index']),(W,H),interpolation=0); sol=((idx==90)[...,None])*1.; gb=G(f,fx['flou_fond']); nearsol=s*(1-0)+0; f=gb*(1-om[...,None]*.42*sol); s=f*(1-k)+s*k
    v=c['v']; bx,by,_=c['balle']
    if fx.get('fx')=='vitesse':
        k=silhouette(c,5); s=vitesse(s,c,i,540,900,math.radians(4)+0*v.get('roulis',0))*(1-k)+s*k
        for q,cc in((38,'#19e68c'),(76,'#ff2e88')): g=shift(c['hero'],-q,q*.12)*(1-k[...,0])*sst(.45,.7,1-HA)*.6; s=s*(1-g[...,None])+hexc(cc)*g[...,None]
    if fx.get('fx')=='flash': s=flash(s,c,bx,by,i)
    if 'avant' in R:
        a=net(R['avant']); ca=dict(c,petit=0.,focus=5.); sa=grade(a,ca,i); m=np.maximum(ca['hero'],0)[...,None]; q=fx['flou_avant']; B=G(sa*m,q); Mb=G(m[...,0],q)[...,None]; s=s*(1-Mb)+B*1.02
    s=s*(1+.028*noise(i*5+3,1.6)[...,None]); vg=1-.28*sst(.55,1.05,np.hypot((XX/W-.5)*1.1,(YY/H-.5)))[...,None]; return cl(s*(vg if fx.get('fx')!='flash' else 1))
if __name__=='__main__':
    for n in (sys.argv[2].split(',') if len(sys.argv)>2 else ['1','2','3','4','4flash','5']): cv2.imwrite('%s/i%s.png'%(D,n),(compose(n,3)[...,::-1]*255+.5).astype(np.uint8)); print(n,flush=True)
