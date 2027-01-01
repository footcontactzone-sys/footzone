import sys; sys.argv=['x','non','x']; sys.path[:0]=['/home/claude/footzone/3d/persos/groupe2']
from course2 import *; from scipy.spatial import cKDTree
s=scene(6); p=perso('moussa'); st=style(seuils={1:encre('moussa')}); c_=Coureur(p,'moussa'); k=p.k; L=[]
import colorsys
def shot(i,marge):
    p.c['marge']=marge; [(q.pop('mg_',None),q.pop('our_',None),q.pop('pd_',None)) for q in p.skinned]
    t=T0+i; q=c_.P(t); p.pose(dict(q,lag=c_.lag[c_.cl[i]])); y=c_.O[1]-c_.a.T('pf',t)*c_.kx; dv=A(-15,20,0); to=A(0,y,4.6*k); cam=to+dv*k+A(0,0,1.2*k); s.camera(tuple(cam),tuple(to),150); s.lights((0,y,6),(1,-1),.85); s.render('/tmp/dm.exr',540,960); z=st.load('/tmp/dm.exr'); a=np.clip(z['Diffuse Color'][...,:3],0,1)**.45*255; ix=np.round(z['Object Index']); b=np.zeros_like(a); b[ix==14]=(200,200,0); b[ix==15]=(0,200,255); b[ix==16]=(255,0,100); b[ix==11]=(200,120,60); return np.hstack([a,b])[...,::-1]
L=[np.hstack([shot(13,1.),shot(4,1.)]),np.hstack([shot(17,1.),shot(1,1.)])]
print([ (q['o'].name,q['o'].pass_index) for q in p.skinned]); cv2.imwrite('/tmp/dm.jpg',cv2.resize(np.vstack([l[200:760] for l in L]),None,fx=1.,fy=1.))
