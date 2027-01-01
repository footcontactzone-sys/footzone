"""python3 public.py [plan…] : pose le public et les autres joueurs derrière l'action (sprites de semaine1/gens), lit /tmp/af, écrit images/<plan>-1-debut.jpg et -2-fin.jpg, puis planche.jpg"""
import sys,os,pickle,cv2,numpy as np,zipfile; I_=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path[:0]=[I_+'../../semaine1']; import foule as F; D='/tmp/af/'; A=lambda *v:np.array(v,float)
import OpenEXR
# u, d : places dans le city (x vers la droite, y vers le fond), instant du geste
R=[('ravi',-7.6,22.,.2),('hugo',-4.4,23.,.2),('ibrahim',5.4,27.,.5),('karim',9.0,21.,.1),('mathis',11.5,28.,.1),('wei',-13.,46.,.3),('sofiane',-9.4,47.,.0),('nassim',-2.6,49.,.2),('ancien',1.4,51.,.0),('ines',6.6,48.,.4),('kevin',11.,50.,.0),('aminata',15.,49.,.1),('mehdi',-6.,53.,.6),('bilal',-11.5,27.,.3)]
G=[('ravi',-7.3,64.,.2),('hugo',-4.9,64.5,.2),('kevin',-2.2,64.,.0),('mehdi',1.2,64.,.6),('karim',3.7,64.5,.1),('ibrahim',6.5,64.,.4),('mathis',9.2,64.5,.1),('aminata',11.8,64.,.1),('nassim',-10.,64.,.1),('bilal',14.4,64.,.2)]
L=dict(dribble=R+[('moussa',15.5,24.,.1),('theo',20.,33.,.4),('yanis',24.,42.,.2)],frappe=[q for q in R if q[0]!='bilal']+[('yanis',-11.5,27.,.3)],but=G,controle=R,defense=R,arret=G,passe=[q for q in R if q[0]!='theo'])
NOM=dict(dribble='DRIBBLE',frappe='FRAPPE',but='BUT',controle='CONTRÔLE',defense='DÉFENSE',arret='ARRÊT',passe='PASSE')
def brut(f): return {k:(v.pixels[...,0] if v.pixels.ndim>2 else v.pixels) for q in OpenEXR.File(f).parts for k,v in q.channels.items() if 'Depth' in k or 'Object Index' in k or 'IndexOB' in k}
def fait(p):
    os.makedirs(I_+'images',exist_ok=True)
    for i,nom,t in((0,'1-debut',.9),(24,'2-fin',1.75)):
        im=cv2.imread(D+'x_%s_%03d.jpg'%(p,i)); H,W=im.shape[:2]; c=pickle.load(open(D+'x_%s_%03d.pkl'%(p,i),'rb')); E=brut(D+'x_%s_base.exr'%p); Z=next(v for k,v in E.items() if 'Depth' in k).copy(); X=next(v for k,v in E.items() if 'Depth' not in k).copy(); z=np.load(D+'x_%s_%03d.npz'%(p,i)); y0,y1,x0,x1=z['b']
        Z[y0:y1,x0:x1]=np.squeeze(next(z[k] for k in z.files if 'Depth' in k)); X[y0:y1,x0:x1]=np.squeeze(next(z[k] for k in z.files if 'Index' in k))
        X=np.round(X); m=((X>=10)&(X<90)|(X==97)).astype(np.uint8); m=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(2,(5,5))).astype(np.float32),(0,0),.8)
        q=F.Plan.__new__(F.Plan); F.W,F.H=W,H; q.E=im; q.Z=np.float32(Z); q.cam,q.to,q.lens=tuple(c['vue']['cam']),tuple(c['vue']['to']),float(c['vue']['lens']); C,FF,RR,U=F.cam_(q.cam,q.to); g=A(FF[0],FF[1],0); g/=np.linalg.norm(g); q.G,q.R,q.C=g,RR,C; q.m=1; q.silhouette=lambda t:m
        q.L=[]
        for n,x,y,dt in L[p]:
            v=A(x-C[0],y-C[1],0); q.L.append(dict(c='f_'+n,u=float(v@RR),d=float(v@g),t=dt))
        cv2.imwrite(I_+'images/%s-%s.jpg'%(p,nom),q.image(t,im),[1,95])
if __name__=='__main__': [(fait(p),print(p,flush=True)) for p in(sys.argv[1:] or L)]
