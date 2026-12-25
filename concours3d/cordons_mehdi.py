"""Plan R : le contour des cordons du sweat de Mehdi sort en pointillés (cordon trop fin). On comble seulement les trous du trait.
   python3 cordons_mehdi.py DIR_IN DIR_OUT R0 R1 …"""
import sys,cv2,numpy as np
A,B=sys.argv[1:3]; X0,X1,Y0,Y1=470,610,740,925
for n in sys.argv[3:]:
    im=cv2.imread('%s/%s.jpg'%(A,n)); z=im[Y0:Y1,X0:X1].astype(np.float32); mi=z.min(2); lu=z.max(2)
    k,l,s,_=cv2.connectedComponentsWithStats(np.uint8(mi>150),connectivity=4)
    res=[i for i in range(1,k) if s[i][3]>110 and s[i][4]/s[i][3]<16]
    if len(res)!=2: print(n,'ATTENTION',len(res)); continue
    a=np.zeros(mi.shape,np.float32)
    for i in res:
        x,y,w,h,_=s[i]
        for r in range(y+3,y+h-4):
            c=np.where(l[r]==i)[0]
            if len(c)==0: continue
            g=c[0]; d=c[-1]
            if lu[r,max(0,g-4):g+1].min()>75:                    # pas de trait à gauche sur cette ligne
                a[r,g]=max(a[r,g],.80); a[r,g-1]=max(a[r,g-1],.55)
            if d-c[0]<13 and lu[r,d:d+5].min()>75: a[r,d]=max(a[r,d],.80); a[r,d+1]=max(a[r,d+1],.55)
    a=cv2.GaussianBlur(a,(1,3),0)[...,None]
    z=z*(1-a)+np.float32([34,26,20])*a
    im[Y0:Y1,X0:X1]=np.uint8(np.clip(z+.5,0,255)); cv2.imwrite('%s/%s.jpg'%(B,n),im,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444])
