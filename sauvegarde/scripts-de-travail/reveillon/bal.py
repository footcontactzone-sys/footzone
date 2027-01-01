import sys; Q='apres'; sys.argv=['x','apres']; exec(open('/tmp/rv/poses.py').read().split("RES={}")[0]); from mouvements import ballon_main as BM; import itertools; s.S.cycles.samples=5
print('creux',BM.creux(p),p._contact,flush=True); R=[]; ST=[]
rng=np.random.default_rng(3)
for _ in range(6000):
    pa=tuple(rng.uniform((-.9,-.35,.55),(-.2,.25,1.))); do=tuple(rng.uniform((-1,-.9,-.9),(-.3,.0,-.1))); co=tuple(rng.uniform((.6,.2,-.6),(2.4,1.8,.4))); ha=(rng.uniform(-.5,.05),rng.uniform(5.7,6.25)); P,i=BM.prise(p,pa,do,co,ha)
    f_=i['avant']; tt=np.clip((i['C']-i['E'])@f_,0,1.38); dg=np.linalg.norm(i['E']+f_*tt-i['C']); ST.append((i['portee'],dg,i['poignet'],i['dessous']))
    if i['portee']>3.25 or dg<.64/k+.17 or i['poignet']>58 or i['dessous']>36: continue
    ab=np.degrees(np.arccos(np.clip(-(i['E']-p.J['s',1])[2]/1.8,-1,1))); R.append((ab*.8+max(0,i['poignet']-25)*.8+i['dessous']*.5+abs(ha[0]+.2)*20+max(0,-i['avant'][0])*0,pa,do,co,ha,i,ab))
R.sort(key=lambda r:r[0]); print(len(R)); ST=np.array(ST); print(np.percentile(ST,[2,25,50,75,98],axis=0).round(2)); L=[]
import time; t0=time.time(); K=[]
for r in R[:1400:7]:
    P,i=BM.prise(p,*r[1:5]); PP=dict(DEBOUT,loc=(0,0,0),yaw=0.,face=p.expr('neutre')); PP.update(P); p.pose(PP); c=BM.placer(p,s.E.ball); D=BM.controle(p,c); pen=max([-v for n_,v in D.items() if 'main' not in n_]+[0]); K.append((r[0]+max(0,pen-.03)*900,pen,r))
    if time.time()-t0>200: break
K.sort(key=lambda q:q[0]); print(len(K),round(time.time()-t0)); R=[q[2] for q in K]
for r in R[:4]:
    P,i=BM.prise(p,*r[1:5]); PP=dict(DEBOUT,loc=(0,0,0),yaw=0.,face=p.expr('neutre')); PP.update(P); p.pose(PP); c=BM.placer(p,s.E.ball); print([tuple(np.round(q,2)) for q in r[1:5]],'poignet',round(i['poignet']),'dessous',round(i['dessous']),'dégagé',round(i['degage'],2),'bras',round(r[6]),BM.controle(p,c),flush=True); G=[]
    s.lights((0,0,8*k),(0,1),.7)
    for cam in((0,-14,6.6),(9,-11,7.4),(13,-1,6.6),(6,-11,3.6)): s.camera(tuple(A(*cam)*k),(.7*k,-.1*k,6.2*k),62); s.render('/tmp/cb.exr',400,460); g=np.uint8(np.clip(np.clip(st.load('/tmp/cb.exr')['Combined'][...,:3],0,None)**(1/2.2),0,1)*255)[...,::-1].copy(); G.append(g)
    L.append(np.hstack(G)); cv2.imwrite('/tmp/rv/bal.jpg',np.vstack(L))
