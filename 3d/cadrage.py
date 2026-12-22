"""cadrage calculé : place visages et ballon dans la zone visible de TikTok, mesure la taille des persos. init(m,r,b) d'abord"""
from mise5 import *
ZONE=dict(x=(60,940),y=(150,1550))        # sur 1080x1920 : 150 px en haut, 370 en bas, 60 à gauche, 140 à droite
m=r=b=None
def init(*a):
    global m,r,b; m,r,b=a
def PX(v,p):
    f=unit(v['to']-v['cam']); M_=np.array((Vector(-f)).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(v.get('roulis',0),4,'Z')); q=np.asarray(p,float).reshape(-1,3)-v['cam']; z=q@(-M_[:3,2]); k=v['lens']/24*1920; return np.c_[540+q@M_[:3,0]/z*k,960-q@M_[:3,1]/z*k]
def points(a,t,d=(0,0)):
    P=a.P(float(t)); P['loc']=tuple(np.array(P['loc'])+A(d[1],-d[0],0)); a.ch.pose(P,peau=False); hd=np.array(a.ch.HD); H=lambda *q:hd[:3,:3]@A(*q)+hd[:3,3]
    F=np.array([H(x,y,z) for x in(-.85,.85) for y in(-1.0,-.3) for z in(-1.15,.6)]); return F,H(0,0,1.32),np.vstack([points_pied(a.ch,sd,P)[::12] for sd in(-1,1)])
def bilan(v,tm,tr,dm=(0,0),dr=(0,0),qui='mr',dit=True):
    o={}; B=b.pos(tm)+A(dm[1],-dm[0],0); q=PX(v,[B])[0]; z=(B-v['cam'])@unit(v['to']-v['cam']); rb=RB/z*v['lens']/24*1920; o['ballon']=(q[0]-rb,q[0]+rb,q[1]-rb,q[1]+rb)
    for a,t,n,d in((m,tm,'m',dm),(r,tr,'r',dr)):
        if n in qui: F,T,S=points(a,t,d); f,h,s_=PX(v,F),PX(v,[T])[0],PX(v,S); o[n]=dict(visage=(f[:,0].min(),f[:,0].max(),h[1],f[:,1].max()),haut=(s_[:,1].max()-h[1])/1920,pieds=s_[:,1].max())
    return o
def decale(v,dx,dy):
    """déplace l'image de dx,dy pixels (1080x1920) en bougeant la caméra"""
    f=unit(v['to']-v['cam']); M_=np.array((Vector(-f)).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(v.get('roulis',0),4,'Z')); D=np.linalg.norm(v['to']-v['cam']); k=v['lens']/24*1920/D; o=-M_[:3,0]*dx/k+M_[:3,1]*dy/k; return dict(v,cam=v['cam']+o,to=v['to']+o)
def ajuste(v,t,x=(70,935),y=(155,1545)):
    for _ in range(4):
        q=bilan(v,t,t); X=[q['r']['visage'][0],q['r']['visage'][1],q['m']['visage'][0],q['m']['visage'][1],*q['ballon'][:2]]; Y=[q['m']['visage'][2],q['r']['visage'][2],q['ballon'][3]]; k=min((x[1]-x[0])/(max(X)-min(X)),(y[1]-y[0])/(max(Y)-min(Y))); v=dict(v,lens=v['lens']*k); q=bilan(v,t,t); X=[q['r']['visage'][0],q['r']['visage'][1],q['m']['visage'][0],q['m']['visage'][1],*q['ballon'][:2]]; Y=[q['m']['visage'][2],q['r']['visage'][2],q['ballon'][3]]; v=decale(v,(x[0]+x[1])/2-(max(X)+min(X))/2,y[1]-max(Y))
    q=bilan(v,t,t); print(t,'lens %.1f'%v['lens'],'cam',v['cam'].round(2),'to',v['to'].round(2),'Mehdi %.2f Rayan %.2f'%(q['m']['haut'],q['r']['haut'])); return v
