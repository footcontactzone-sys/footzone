import sys,cv2,numpy as np,gc; sys.argv=['x']; sys.path[:0]=['/tmp/studio/semaine1','/tmp/dr']
import foule; from placement import PLACES
def fixe(p,i,d='/tmp/dr/h'):
    f=cv2.imread('%s/%s_%03d.jpg'%(d,p,i)); z=np.load('%s/%s_%03d.npz'%(d,p,i)); b=[int(v) for v in z['b']]; k=[q for q in z if 'Object Index' in q][0]; x=z[k]; P=foule.Plan(p,PLACES[p]); foule.H,foule.W=f.shape[:2]; m=np.zeros((1440,810),np.uint8); print(p,b,x.shape,f.shape)
    y0,y1,x0,x1=b; C_=np.bincount(np.int32(np.round(x[(x>=10)&(x<90)]))//10); g=int(np.argmax(C_)); m[y0:y1,x0:x1]=(np.int32(np.round(x))//10==g); M=cv2.resize(cv2.dilate(m,cv2.getStructuringElement(2,(7,7))).astype(np.float32),(foule.W,foule.H),interpolation=1); P.m=1; P.silhouette=lambda t:cv2.GaussianBlur(M,(0,0),.7)
    if P.Z.shape!=f.shape[:2]: P.Z=cv2.resize(P.Z,(f.shape[1],f.shape[0]),interpolation=cv2.INTER_NEAREST); P.E=cv2.resize(P.E,(f.shape[1],f.shape[0]),interpolation=cv2.INTER_CUBIC)
    return P.image(i/24,f)
if __name__=='__main__':
    for p,i in(('a_vu',16),('m_score',36),('z_enzo',34)): cv2.imwrite('/tmp/dr/f_%s.png'%p,fixe(p,i)); gc.collect()
    cv2.imwrite('/tmp/dr/v.jpg',np.hstack([cv2.resize(cv2.imread('/tmp/dr/f_%s.png'%p),(650,1156)) for p in('a_vu','m_score','z_enzo')]))
