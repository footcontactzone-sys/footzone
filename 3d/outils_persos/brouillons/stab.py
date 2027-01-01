import numpy as np,cv2,pickle,sys; sys.path.insert(0,'/home/claude/footzone/3d'); import OpenEXR
G=[];L=[]
for i in range(18):
    A=np.load('/tmp/marche/encre_%02d.npy'%i).astype(np.float32); p=[q for q in OpenEXR.File('/tmp/marche/%02d.exr'%i).parts if 'ViewLayer.Object Index.X' in q.channels][0].channels['ViewLayer.Object Index.X'].pixels
    M=cv2.resize(((np.round(p)>=10)&(np.round(p)<90)).astype(np.float32),(1080,1920)); M=(cv2.GaussianBlur(M,(0,0),1.4)>.5).astype(np.uint8); n,lb,sta,_=cv2.connectedComponentsWithStats(M); M=(lb==1+sta[1:,4].argmax()).astype(np.uint8)
    b=M-cv2.erode(M,np.ones((3,3),np.uint8)); ink=cv2.dilate(A,np.ones((5,5),np.uint8)); trou=(b>0)&(ink<.35); G.append(100*trou.sum()/b.sum()); d=cv2.distanceTransform((A>.5).astype(np.uint8),cv2.DIST_L2,5); near=cv2.dilate(b,np.ones((7,7),np.uint8))>0; L.append(A[near].sum()/b.sum())
print('trous % du contour',np.round(G,2)); print('épaisseur moyenne px',np.round(L,2))
