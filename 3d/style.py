"""Style encre + trames en 1080x1920 : python3 style.py DOSSIER [images]"""
import sys,os,pickle,time; from post import *
D=sys.argv[1]; K=eval('list(%s)'%sys.argv[2]) if len(sys.argv)>2 else sorted(int(f[:3]) for f in os.listdir(D) if f[3:]=='.npz'); T=[]
for k in K:
    o='%s/s%03d.png'%(D,k)
    if os.path.exists(o) or not os.path.exists('%s/%03d.pkl'%(D,k)): continue
    t=time.time(); p={a:v.astype(np.float32) for a,v in np.load('%s/%03d.npz'%(D,k)).items()}; p['Object Index']=cv2.medianBlur(np.round(p['Object Index']),3); c=pickle.load(open('%s/%03d.pkl'%(D,k),'rb')); s=grade(p,c,k); cv2.imwrite(o,(cl(s)[...,::-1]*255+.5).astype(np.uint8),[1,1]); T.append(time.time()-t); print('STYLE',k,round(T[-1],1),flush=True)
if T: print('MOYENNE STYLE',round(sum(T)/len(T),2))
