# scint.py plan perso : recale chaque dessin sur la tête, mesure ce qui clignote
import sys,glob,pickle,cv2,numpy as np; sys.path.insert(0,'/tmp/studio/semaine1'); import foule as F
p,c=sys.argv[1:3]; L=sorted(glob.glob('/tmp/dr/v/%s_*.jpg'%p)); A=lambda *a:np.array(a,float); R=[]; S=460
P=[A(-.75,-.75,.35),A(.75,-.75,.35),A(-.45,-.85,-.95),A(.45,-.85,-.95)]; Q=np.float32([(90,110),(370,110),(146,385),(314,385)])
for f in L:
    k=pickle.load(open(f[:-3]+'pkl','rb')); v=k['vue']; HD=k['HD'][c]; u=np.float32([F.proj((HD@np.r_[q,1.])[:3],v['cam'],v['to'],v['lens'],1080,1920)[:2] for q in P]); R.append(cv2.warpPerspective(cv2.imread(f),cv2.getPerspectiveTransform(u,Q),(S,S),flags=cv2.INTER_CUBIC))
G=np.float32([cv2.GaussianBlur(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),(0,0),1.2) for r in R]); m=np.zeros((S,S),bool); m[150:380,255:400]=1
d=[np.abs(G[i+1]-G[i])[m].mean() for i in range(len(G)-1)]; cl=[np.minimum(np.abs(G[i+1]-G[i]),np.abs(G[i+1]-G[i+2]))*(np.sign(G[i+1]-G[i])==np.sign(G[i+1]-G[i+2])) for i in range(len(G)-2)]          # clignote : un point qui apparaît puis disparaît
fl=[(x[m]>18).mean()*100 for x in cl]; print(p,len(L),'dessins ; changement moyen %.2f'%np.mean(d),'; clignote %% de la zone : moyen %.2f max %.2f (dessin %d)'%(np.mean(fl),np.max(fl),int(np.argmax(fl))+1)); n=int(np.argmax(fl)); cv2.imwrite('/tmp/dr/sc_%s.jpg'%p,np.hstack([R[i] for i in range(max(0,n-1),min(len(R),n+4))]))
