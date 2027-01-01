import cv2,numpy as np
G=lambda d,i:cv2.cvtColor(cv2.imread('/tmp/rv/%s/%04d.jpg'%(d,i)),cv2.COLOR_BGR2GRAY).astype(np.float32)
def largeur(g):
    # largeur 10-90 % des bords forts : contraste du bord / pente max
    gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3)/8; gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3)/8; m=np.hypot(gx,gy)
    r=cv2.dilate(g,np.ones((9,9)))-cv2.erode(g,np.ones((9,9))); s=(m>=cv2.dilate(m,np.ones((3,3)))-1e-3)&(r>90)
    return np.median(r[s]/m[s])
P={'Mehdi maillot':(4,40),'Mehdi zero':(55,80),'lance':(100,118),'potes':(205,223),'Jordan':(265,285),'Karim':(370,470),'fin':(600,650)}
for n,(a,b) in P.items():
    o=[]
    for d in('q0','q'):
        L=[G(d,i)[430:1500] for i in np.linspace(a,b,6).astype(int)]
        o.append((np.mean([largeur(x) for x in L]),np.mean([cv2.Laplacian(x,cv2.CV_32F).var() for x in L]),np.mean([cv2.Laplacian(cv2.GaussianBlur(x,(0,0),1),cv2.CV_32F).var() for x in L])))
    print('%-14s bord 14h %.2f px, final %.2f px | detail fin %.0f / %.0f | detail moyen %.1f / %.1f'%(n,o[0][0],o[1][0],o[0][1],o[1][1],o[0][2],o[1][2]))
# dessins identiques d'une image à l'autre dans les plans animés
for d in('q0','q'):
    z=[]
    for n,(a,b) in {'P':(2,84),'L':(86,119),'R':(177,224),'J':(226,258) if 0 else (178,224),'K':(366,476)}.items():
        g=[cv2.resize(G(d,i)[430:1500],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for i in range(a,b)]
        z.append('%s %d%%'%(n,100*np.mean([np.abs(x-y).mean()>.35 for x,y in zip(g,g[1:])])))
    print(d,'images nouvelles :',' '.join(z))
