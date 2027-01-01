from mise5 import *; import itertools
bpy.ops.wm.read_factory_settings(use_empty=True); M=Char(MEHDI); R=Char(RAYAN); m,r,b=acteurs(M,R)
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
if __name__=='__main__':
    ok=[]
    for t,an,ro in itertools.product((26.2,26.4,26.6,26.8,27),range(-74,-39,4),(-.12,-.09,.09,.12)):
        for d in(26,40):
            v=vue(30.,.6,4.4,an,d,1.5,d/30*54,ro); q=bilan(v,t,t)
            x0=min(q['r']['visage'][0],q['m']['visage'][0]); x1=max(q['r']['visage'][1],q['m']['visage'][1],q['ballon'][1]); y0=min(q['m']['visage'][2],q['r']['visage'][2]); y1=q['ballon'][3]; k=min(880/(x1-x0),1370/(y1-y0)); hm,hr=q['m']['haut']*k,q['r']['haut']*k; rec=max(0,min(q['r']['visage'][1],q['m']['visage'][1])-max(q['r']['visage'][0],q['m']['visage'][0]))
            ok.append((min(hr,.62)+min(hm,.72)*.5-(hm>.8)*1,t,an,ro,d,round(k,2),round(hm,2),round(hr,2),round(rec)))
    ok.sort(reverse=True); print(*ok[:14],sep='\n')
    for d,l,hc in((12.5,23.6,.6),(17,32.,.6),(17,32,.9),(22,41,.7)):
        v=vue(1.54*3+1.1,-.25,4.1,50,d,hc,l); q=bilan(v,3,3,qui='m'); print(d,{k:(tuple(int(x) for x in w) if k=='ballon' else (tuple(int(x) for x in w['visage']),round(w['haut'],2),int(w['pieds']))) for k,w in q.items()})
