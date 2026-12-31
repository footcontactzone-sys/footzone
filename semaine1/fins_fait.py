"""Fins dans la scène, version animée : pose le logo sur l'objet du décor et les gens derrière, image par image (24/s) -> anim_f/<plan>.
python3 fins_fait.py e_banc|t_part|c_cintre DUREE [t t …]   (avec des temps : images de contrôle /tmp/fin/fait_<plan>_<t>.jpg, sans rien ranger)"""
import sys,os,math,json,subprocess; IC=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[IC]; import cv2,numpy as np,fins as FI,anime
NOM,D=sys.argv[1],float(sys.argv[2]); TS=[float(x) for x in sys.argv[3:]]; W,H=1080,1920
def tourne(V): c_,s_=math.cos(V[2]),math.sin(V[2]); return lambda x,y,z:(V[0]+c_*x-s_*y,V[1]+s_*x+c_*y,z)
if NOM=='e_banc':
    XB,YB=17.2,56.6; cx=XB+1.80; q=anime.Seq('e_banc',brut=True); q.entre=True; b=FI.Bache([(XB-4.0,59.70,13.0),(XB+7.5,59.70,13.0),(XB+7.5,59.70,8.3),(XB-4.0,59.70,8.3)],((cx,YB-32.5,7.8),(cx,YB,7.3),33)); image=lambda t:b.pose(q.fluide(t))
else:
    import foule as F; from placement import PLACES; P=F.Plan(NOM,PLACES[NOM]); s0=P.silhouette; F.W,F.H=W,H
    def sil(t): F.W,F.H=810,1440; q=s0(t); F.W,F.H=W,H; return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)          # les masques sont en 810 x 1440
    P.E=cv2.resize(P.E,(W,H)); P.Z=cv2.resize(P.Z,(W,H),interpolation=cv2.INTER_NEAREST); P.silhouette=sil
    if NOM=='t_part': tr=tourne((8.,-2.,-.85)); TX=dict(x0=-11.2,x1=2.0,z0=9.7,z1=15.6,y=29.); co=[tr(TX[a],TX['y'],TX[c]) for a,c in(('x0','z1'),('x1','z1'),('x1','z0'),('x0','z0'))]; kw=dict(marge=.10,haut=.10)
    else:
        tr=tourne((-36.,8.,math.pi/2)); PAN=(-3.75,3.75,12.35,14.95); r=.03; cx,cz=(PAN[0]+PAN[1])/2,(PAN[2]+PAN[3])/2; w,h=(PAN[1]-PAN[0])/2,(PAN[3]-PAN[2])/2; co=[tr(cx+a*w*math.cos(r)+b_*h*math.sin(r),5.5,cz-a*w*math.sin(r)+b_*h*math.cos(r)) for a,b_ in((-1,1),(1,1),(1,-1),(-1,-1))]; kw=dict(marge=.075)
    b=FI.Bache(co,(P.cam,P.to,P.lens),W,H,**kw); image=lambda t:P.image(t,b.pose(P.q.fluide(t),sil(t)))
if TS: [cv2.imwrite('/tmp/fin/fait_%s_%.2f.jpg'%(NOM,t),image(t),[1,94]) for t in TS]; sys.exit()
N=int(math.ceil(D*24)); D_=IC+'/anim_f/'; tm=D_+NOM+'_tmp.mp4'; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-c:v','libx264','-crf','11','-preset','medium','-pix_fmt','yuv444p',tm],stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(np.ascontiguousarray(image(i/24)).tobytes())
p.stdin.close(); assert p.wait()==0; os.rename(tm,D_+NOM+'.mp4'); json.dump(dict(t=[round(i/24,4) for i in range(N)]),open(D_+NOM+'.json','w')); print(NOM,N,'images')
