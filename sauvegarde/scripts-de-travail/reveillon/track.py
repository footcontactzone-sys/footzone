import cv2,numpy as np,glob
fs=sorted(glob.glob('pl/*.jpg')); G=[cv2.cvtColor(cv2.resize(cv2.imread(f),(1080,1920),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for f in fs]
cl=cv2.createCLAHE(3,(8,12)); G=[cl.apply(g) for g in G]
S=cv2.SIFT_create(5000,contrastThreshold=.012)
K=[S.detectAndCompute(g,None) for g in G]
ref=len(G)//2; H=[None]*len(G); H[ref]=np.eye(3)
def reg(a,b):
    m=cv2.BFMatcher().knnMatch(K[a][1],K[b][1],k=2); m=[x for x,y in m if x.distance<.75*y.distance]
    p=np.float32([K[a][0][x.queryIdx].pt for x in m]); q=np.float32([K[b][0][x.trainIdx].pt for x in m])
    M,i=cv2.findHomography(p,q,cv2.USAC_MAGSAC,1.5,maxIters=8000); i=i.ravel()>0; r=cv2.perspectiveTransform(p[i][None],M)[0]-q[i]; return M,int(i.sum()),float(np.median(np.hypot(*r.T))),p[i]
for k in range(len(G)):
    if k==ref: continue
    M,n,e,p=reg(k,ref); H[k]=M; bas=(p[:,1]>1150).sum()
    if k%6==0: print(k,n,'dont pelouse proche',bas,'err',round(e,2),'dx',M[0,2].round(0),M[1,2].round(0))
np.save('H.npy',np.array(H))
