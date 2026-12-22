"""Vidéo test des paupières et du regard : python3 test_yeux.py calcul mehdi|ines [n…] ; python3 test_yeux.py film  -> test_yeux.mp4 (4 s, 540 x 960, 12 dessins par seconde)."""
import sys,os; from garcons import *; import cv2,subprocess; D='/tmp/ty/'; os.makedirs(D,exist_ok=True); N=24
def jeu(p,k):
    """un essai de 2 s : cligne, regarde à sa droite puis à sa gauche, puis passe de neutre à énervé"""
    gx=float(np.interp(k,[5,7,10,13,15,17],[0,-1,-1,1,1,0])); gz=float(np.interp(k,[5,7,10,13,15,17],[0,.0,.0,.0,.0,0])); E=p.passage('neutre','enerve',(k-16)/5); E.update(clin=YX.clin(k,0,5)+.0,gx=gx,gz=gz); return E
if __name__=='__main__' and sys.argv[1]=='calcul':
    cle=sys.argv[2]; import finition; s=scene(12); p=perso(cle); st=style(seuils={1:encre(cle)},doux=(1,) if cle=='ines' else ()); k_=getattr(p,'k',1.); z=9.55*k_
    for n in([int(a) for a in sys.argv[3:]] or range(2*N)):
        k=n%N; p.pose(dict(loc=(0,0,0),yaw=-.66 if n>=N else 0.,face=jeu(p,k))); s.camera((0,-7.6*k_,z),(0,0,z),33); s.lights((0,0,9*k_),(0,1),.60); T=D+cle+'.exr'; c=s.render(T,540,960,(0,1,.25,.75)); c.update(focus=7.6*k_,petit=0.)
        im=finition.styler(st,T,c) if cle=='ines' else st.cl(st.grade(st.load(T),c,3)); cv2.imwrite(D+'%s%02d.png'%(cle,n),np.uint8(im*255)[480:1440,:,::-1])
elif __name__=='__main__':
    for n in range(2*N): a,b=[cv2.resize(cv2.imread(D+'%s%02d.png'%(c,n)),(540,480),interpolation=cv2.INTER_AREA) for c in('mehdi','ines')]; b[:3]=(20,14,11); cv2.imwrite(D+'f%02d.png'%n,np.vstack([a,b]))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f%02d.png','-r','24','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','test_yeux.mp4'],check=True)
