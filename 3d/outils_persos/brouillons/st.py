import sys,os; D3='/home/claude/footzone/3d'; CL=sys.argv[1:]; sys.path[:0]=[D3+'/persos/groupe3',D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe3')
from voir3 import *; import encrage,course2 as C2; s=scene(5); s.ball((0,-900,0)); O=[]
for c in CL:
    p=perso(c); st=style3(c); r=C2.Coureur(p,c,'trot'); k=getattr(p,'k',1.); L=[]
    for i in (1,3,5,7):
        q=r.P(C2.T0+i); p.pose(dict(q,lag=r.lag[r.cl[i]])); y=r.O[1]-r.a.T('pf',C2.T0+i)*r.kx; to=A(0,y,5.4*k); cam=to+A(15,-18,1.4)*k; s.camera(tuple(cam),tuple(to),46); u=(to-cam)[:2]; s.lights((0,y,6),tuple(u/np.linalg.norm(u)),.85); cc=s.render('/tmp/st.exr',300,534); di=float(np.linalg.norm(cam-to)); cc.update(focus=di,petit=.6,recul=di,encrage=dict(scene='nuit'),persos=[encrage.infos(p,q['face'])]); L.append(cv2.resize(np.uint8(np.clip(st.grade(st.load('/tmp/st.exr'),cc,3),0,1)*255)[...,::-1],(300,534),interpolation=3))
    O.append(np.hstack(L)); [setattr(o,'hide_render',True) for o in p.tout()]; print(c,flush=True)
n=2; cv2.imwrite('/tmp/x.jpg',np.vstack([np.hstack(O[i:i+n]) for i in range(0,len(O),n)]))
