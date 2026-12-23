"""Test en course : python3 course2.py calcul cle [dessins…] ; python3 course2.py film SORTIE.mp4 cle [cle…] (2 s chacun, 540 x 960). Une seconde de trois quarts face, une seconde de trois quarts dos."""
import sys; from voir2 import *; import subprocess
from mouvement import *; from mouvements import enchainer,course,trot
D='/tmp/crs/'; os.makedirs(D,exist_ok=True); N=24; T0=1.; NOMS=dict(enzo='ENZO',kevin='KÉVIN',lucas='LUCAS',moussa='MOUSSA',jordan='JORDAN')
REGL=dict(enzo=dict(expression='effort'),kevin=dict(expression='effort',poids=1.45,H0=-.38,buste=.55),lucas=dict(expression='concentration',buste=.72),moussa=dict(expression='enerve',poids=1.45,H0=-.38,buste=.62),jordan=dict(expression='joie',buste=.70))
class Coureur:
    """un perso de n'importe quelle taille sur les mouvements validés : tout le trajet est agrandi comme lui, les appuis restent donc fixes au sol"""
    def __init__(s,p,cle,allure='sprint'):          # allure : 'trot' (course normale) ou 'sprint' (25° maximum)
        s.allure=allure; r=dict(REGL.get(cle,{})); e=r.pop('expression','concentration'); r.pop('buste',None); e='neutre' if allure=='trot' else e; s.p,s.cle=p,cle; s.O=np.array([0.,20.,0.]); s.a=Acteur(p,(0,20.),enchainer([course.sprint(8,expression=e,balle=False,**r) if allure=='sprint' else trot.clip(8,expression=e,**({'poids':1.05,'H0':-.28} if r.get('poids',1.)>1.2 else {}))])); s.e=e; g=p.c.get('gabarit',(1,1)); s.kx=getattr(p,'k',1.)*g[0]
        s.a.P0=s.a.P; s.a.P=s.P; s.cl=[T0+i for i in range(N)]; s.lag=s.a.simule(T0-4,T0+N+.5,s.cl)
    def P(s,t):
        q=Acteur.P(s.a,t); l=np.array(q['loc']); q['loc']=tuple(s.O+(l-s.O)*s.kx); f=s.p.expr(s.e); f.update(gx=0.,gz=-.05,clin=YX_.clin(t-T0,9,4)); q['face']=f
        for k,sd in(('l',-1),('r',1)) if s.allure=='sprint' else ():                                             # bras qui part devant : coude et main un peu écartés, on voit toujours un bout d'avant-bras de dos
            h,e=np.array(q['hand'+k],float),np.array(q['elb'+k],float); f=B.ss1(.1,-1.3,h[1]); h+=A(sd*.84,.30,-.12)*f; e[0]+=sd*1.5*f; q['hand'+k],q['elb'+k]=tuple(h),tuple(e)
        if s.cle=='kevin': q['handdl']=(0,-.30,-1.); q['handxl']=(.35,-1,0); h=np.array(q['handl']); q['handl']=tuple(np.array([-.52,-.70,-2.25])+(h-np.array([-.40,-.62,-2.30]))*A(1,.45,.45))
        return q
import yeux as YX_
if __name__=='__main__' and sys.argv[1]=='calcul':
    cle=sys.argv[2]; AL=os.environ.get('ALLURE','sprint'); s=scene(9); p=perso(cle); st=style(seuils={1:encre(cle)}); c_=Coureur(p,cle,AL); k=getattr(p,'k',1.); T='/tmp/crs_%s.exr'%cle
    for i in([int(a) for a in sys.argv[3:]] or range(N)):
        t=T0+i; q=c_.P(t); p.pose(dict(q,lag=c_.lag[c_.cl[i]])); y=c_.O[1]-c_.a.T('pf',t)*c_.kx; dv=A(13.5,-23,0) if i<N//2 else A(-15,20,0); to=A(0,y,5.0*k); cam=to+dv*k+A(0,0,1.2*k)
        s.camera(tuple(cam),tuple(to+(A(0,0,.55*k) if AL=='trot' else 0)),50 if AL!='trot' else 47); u=(to-cam)[:2]; s.lights((0,y,6),tuple(u),.85); cc=s.render(T,540,960); cc.update(focus=27*k,petit=.8); cv2.imwrite(D+'%s%02d.png'%(cle,i),cv2.resize(np.uint8(st.cl(st.grade(st.load(T),cc,3))*255)[...,::-1],(540,960),interpolation=cv2.INTER_AREA)); print(i,flush=True)
elif __name__=='__main__' and sys.argv[1]=='film':
    import glob; [os.remove(f) for f in glob.glob(D+'f[0-9][0-9][0-9].png')]
    from PIL import Image,ImageDraw,ImageFont; f=ImageFont.truetype(ICI2+'/../../../polices/Anton-Regular.ttf',44); n=0
    for c,t in [(k,NOMS[k]) for k in sys.argv[3:]]:
        for i in range(N): im=Image.open(D+'%s%02d.png'%(c,i)).convert('RGB'); ImageDraw.Draw(im).text((270,70),t,font=f,fill='#fff',stroke_width=3,stroke_fill='#0b0e14',anchor='mm'); im.save(D+'f%03d.png'%n); n+=1
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',D+'f%03d.png','-r','24','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[2]],check=True)
