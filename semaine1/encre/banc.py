# banc.py : le banc de la fin est resté visible au fond des plans larges ; on remet le fond d'origine à cet endroit (jamais sur un perso)
import sys,glob,json,cv2,numpy as np; sys.path.insert(0,'/tmp/studio/semaine1'); import foule as F
XB,YB=17.2,56.6
def patch(p,f,sil,c={}):
    """f : image 1080 x 1920 ; sil : silhouette du perso (0 à 1)"""
    if p not in c:
        z=np.load(F.ICF+'fonds/%s.npz'%p); E=cv2.resize(cv2.imread(F.ICF+'fonds/%s.jpg'%p),(1080,1920),interpolation=cv2.INTER_CUBIC); E=cv2.addWeighted(E,1.45,cv2.GaussianBlur(E,(0,0),1.3),-.45,0); P=np.float32([F.proj(v,tuple(z['cam']),tuple(z['to']),float(z['lens']),1080,1920)[:2] for v in((XB-7.,YB-4.5,0.),(XB+9.,YB-4.5,0.),(XB+9.,YB+1.,7.2),(XB-7.,YB+1.,7.2))]); x0,x1,y0,y1=P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max(); m=np.zeros((1920,1080),np.float32); m[max(0,int(y0)-4):int(y1)+4,max(0,int(x0)):1080 if x1>1000 else int(x1)]=1; c[p]=(np.float32(E),cv2.GaussianBlur(m,(0,0),5))
    E,m=c[p]; a=(m*(1-sil))[...,None]; return np.uint8(f*(1-a)+E*a+.5)
if __name__=='__main__':
    p,i=sys.argv[1],int(sys.argv[2]); z=np.load('/tmp/dr/avant/masques/%s.npz'%p); j=int(np.argmin(np.abs(z['t']-i/24))); s=cv2.resize(cv2.dilate(np.unpackbits(z['m'][j])[:810*1440].reshape(1440,810),np.ones((9,9),np.uint8)).astype(np.float32),(1080,1920)); s=cv2.GaussianBlur(s,(0,0),1.5); f=cv2.imread('/tmp/dr/v/%s_%03d.jpg'%(p,i)); g=patch(p,f,s); cv2.imwrite('/tmp/dr/v.jpg',np.hstack([f[760:1360,480:],g[760:1360,480:]]))
