import sys,cv2,pickle; import pp; from post import *
def im(n): c=pickle.load(open('tt/%s.pkl'%n,'rb')); c['t']=0; return np.uint8(cl(grade(load('tt/%s.exr'%n),c,3))*255)[...,::-1]
if __name__=='__main__':
    R=[]
    for n in('mehdi','rayan'):
        for T in('avant','apres'): R.append(np.hstack([im('%s_%s_%s'%(T,n,v))[640:1280,270:810] for v in('face','34','profil')]))
    cv2.imwrite('/tmp/t.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]))
