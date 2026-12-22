import cv2,numpy as np,glob,sys
from multiprocessing import Pool
fs=sorted(glob.glob('pl6/*.jpg')); cv2.setNumThreads(1)
def feat(f):
    g=cv2.cvtColor(cv2.resize(cv2.imread(f),(1080,1920),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); g=cv2.createCLAHE(3,(8,12)).apply(g); k,d=cv2.SIFT_create(4500,contrastThreshold=.012).detectAndCompute(g,None); return np.float32([x.pt for x in k]),d
def reg(A,B):
    m=cv2.BFMatcher().knnMatch(A[1],B[1],k=2); m=[x for x,y in m if x.distance<.75*y.distance]; p=A[0][[x.queryIdx for x in m]]; q=B[0][[x.trainIdx for x in m]]
    o=p[:,1]>1130; p,q=p[o],q[o]                                        # pelouse proche seulement : c'est là que les persos posent les pieds
    M,i=cv2.findHomography(p,q,cv2.USAC_MAGSAC,1.5,maxIters=8000); return M,int(i.sum())
if __name__=='__main__':
    with Pool(2) as P: K=P.map(feat,fs)
    ref=84; H=[]                                                          # 11.0+84/60=12.4 s : image calibrée
    for k in range(len(fs)):
        if k==ref: H.append(np.eye(3)); continue
        M,n=reg(K[k],K[ref]); H.append(M); 
        if k%15==0: print(k,n,flush=True)
    H=np.array(H); H/=H[:,2:,2:]
    np.save('H6.npy',H)
