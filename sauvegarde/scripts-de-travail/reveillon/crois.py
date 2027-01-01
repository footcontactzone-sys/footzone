Q='apres'; import sys; sys.argv=['x','apres']; exec(open('/tmp/rv/poses.py').read().split("RES={}")[0]); s.S.cycles.samples=4; L=[]
V=dict(actuel={},a=dict(handxr=(0,1,-.35)),b=dict(handr=(-1.22,-1.00,-1.62)),c=dict(handr=(-1.20,-1.02,-1.64),handxr=(0,1,-.30)),d=dict(handxr=(0,1,.6)))
from persos import getv
for n,d in V.items():
    P=dict(dict(DEBOUT,**BC.CROISES),loc=(0,0,0),yaw=0.,face=p.expr('neutre')); P.update(d); p.pose(P); s.lights((0,0,8*k),(0,1),.7); R=[]
    H=np.array([-.55,-1.3,5.9])*k
    for cam in((0,-9,7.0),(-3.2,-8,8.6),(3.5,-7.5,8.8),(0,-9,4.2)): s.camera(tuple(A(*cam)*k),(0,-1*k,6.0*k),52); s.render('/tmp/cr.exr',420,420); g=np.uint8(np.clip(np.clip(st.load('/tmp/cr.exr')['Combined'][...,:3],0,None)**(1/2.2),0,1)*255)[...,::-1].copy(); cv2.putText(g,n,(8,24),0,.7,(0,0,255),2); R.append(g)
    L.append(np.hstack(R)); cv2.imwrite('/tmp/rv/crois.jpg',np.vstack(L))
