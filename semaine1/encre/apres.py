# apres.py PLAN… : enlève le banc du fond, range les dessins, accorde les silhouettes aux dessins gardés
import sys,os,json,glob,cv2,numpy as np; sys.path[:0]=['/tmp/studio/semaine1','/tmp/dr']; import anime,banc
S='/tmp/studio/semaine1/'; D='/tmp/dr/v'; W_='/tmp/dr/w'; os.makedirs(W_,exist_ok=True)
for p in sys.argv[1:]:
    m='/tmp/dr/avant/masques/%s.npz'%p; z=np.load(m) if p!='p_jambes' and os.path.exists(m) else None; D_=D
    if p[0]=='e' and p!='e_banc':
        D_=W_; [os.remove(f) for f in glob.glob(W_+'/%s_*.jpg'%p)]; M=z['m']
        for f in sorted(glob.glob(D+'/%s_[0-9][0-9][0-9].jpg'%p)):
            i=int(f[-7:-4]); j=int(np.argmin(np.abs(z['t']-i/24))); s=cv2.resize(cv2.dilate(np.unpackbits(M[j])[:810*1440].reshape(1440,810),np.ones((9,9),np.uint8)).astype(np.float32),(1080,1920)); cv2.imwrite(W_+'/'+os.path.basename(f),banc.patch(p,cv2.imread(f),cv2.GaussianBlur(s,(0,0),1.5)),[1,97])
    anime.ranger(D_,p); t=np.float32(json.load(open(S+'anim/%s.json'%p))['t'])
    if z is not None: I=[int(np.argmin(np.abs(z['t']-x))) for x in t]; assert np.abs(z['t'][I]-t).max()<.003,p; np.savez_compressed(S+'masques/%s.npz'%p,t=t,m=z['m'][I]); print('silhouettes',p,len(I),flush=True)
