"""où poser « footzone.app » : cherche une place libre (ni peau ni cheveux) dans la zone visible TikTok, pour toutes les images d'un plan.
python3 signe5.py DOSSIER [images] -> places libres par plan"""
import sys,pickle,os,numpy as np,cv2
from PIL import ImageFont
from post import ANT
ZOOM={'2':(1.0,1.045,(540,980)),'3':(1.0,1.055,(560,1150)),'5':(1.0,1.05,(420,960))}
Z=(60,940,150,1550)                                                                            # zone visible TikTok
def taille(px): f=ImageFont.truetype(ANT,px); return int(f.getlength('footzone.app')),int(px*1.02)
def tete(R): i=cv2.resize(np.float32(R['Object Index'] if 'Object Index' in R else R),(1080,1920),interpolation=cv2.INTER_NEAREST); i=np.rint(i).astype(int); return ((i>=10)&(i<30)&np.isin(i%10,(1,2))).astype(np.uint8)
if __name__=='__main__':
    D=sys.argv[1]; K=eval('list(%s)'%sys.argv[2]) if len(sys.argv)>2 else range(48); G={}
    for k in K:
        f='%s/%03d.pkl'%(D,k)
        if not os.path.exists(f): continue
        R,c=pickle.load(open(f,'rb')); m=tete(R['plein']);
        if 'avant' in R: m=np.maximum(m,cv2.dilate(tete(R['avant']),np.ones((41,41),np.uint8)))
        if c['plan'] in ZOOM: a,b,(cx,cy)=ZOOM[c['plan']]; z=a+(b-a)*c['i']/({'2':6,'3':12,'5':6}[c['plan']]-1); m=cv2.warpAffine(m,np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]),(1080,1920),flags=cv2.INTER_NEAREST)
        n=c['plan']; G[n]=np.maximum(G.get(n,0),cv2.dilate(m,np.ones((49,41),np.uint8)))
    for n,m in sorted(G.items()):
        if n=='2': print('plan 2 : posé sur la bande de case BD (montage5.py), jamais sur les boucles'); continue
        I=cv2.integral(m)
        for px in(58,52,46,42,38):
            w,h=taille(px); best=[]
            for y in range(Z[2],Z[3]-h,8):
                for x in range(Z[0],Z[1]-w,8):
                    if I[y+h,x+w]-I[y,x+w]-I[y+h,x]+I[y,x]==0: best.append((abs(x-64)+abs(y-166),x,y))
            print('plan',n,'taille',px,'largeur',w,'place',min(best)[1:] if best else 'AUCUNE',len(best))
