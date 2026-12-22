"""images fixes 3D de la vidéo « Il t'a humilié » : python3 hum3d.py DOSSIER LARGEUR noms"""
import sys; NOMS=sys.argv[3].split(','); from film5 import *
EXTRA=dict(
    degoute=dict(bi=.085,bo=-.045,ba=-.25,lu=.40,ls=-.16,ll=.20,net=1,mw=.180,cl=-.034,cr=-.026,moue=.22,fur=.35,fro=.8,nas=.35,gx=.0,gz=-.25),
    crie=dict(bi=-.135,bo=.05,ba=-.4,lu=.10,ls=.30,ll=.16,fur=1,nas=.9,mw=.215,mo=.27,ol=1.2,teeth=1,jaw=1))
L0=np.array(r.P(26.5)['loc'])+A(0,14,0)
VUES=dict(
    degoute=dict(P=dict(loc=tuple(L0),yaw=math.pi+.10,chest=(.10,0,0),head=(.10,-.10,-.06),face=EXTRA['degoute'],handl=(-.45,-.1,-3.1),handr=(.45,-.1,-3.1)),vue=visage_rayan(-24,8,-.1,62,.50,.545),focus=8.,petit=.0,lisse=1.),
    revanche=dict(P=dict(loc=tuple(L0),yaw=math.pi-.10,chest=(.14,0,.22),head=(-.02,.06,-.10),face=EXTRA['crie'],mainr='poing',mainl='poing',handr=(.10,-2.05,.55),elbr=(.75,.1,-1),handl=(-.75,-.55,-2.45),elbl=(-.8,.8,-.2),handdr=(-.1,-.35,1)),vue=visage_rayan(20,13.5,-1.4,46,.50,.36),focus=13.,petit=.35))
VUES['mehdi']=dict(P=dict(loc=tuple(L0),yaw=math.pi+.16,chest=(.03,0,-.10),head=(-.10,.07,-.10),face=EXPR['provocation'],handl=(-.45,-.1,-3.1),handr=(.45,-.1,-3.1)),vue=visage_rayan(-14,13.5,-1.2,46,.50,.36),focus=13.,petit=.35,qui='m')
for n in NOMS:
    t=time.time(); I=VUES[n]; q=I.get('qui','r'); ch=(m if q=='m' else r).ch; ch.pose(I['P']); v=I['vue'](m,m if q=='m' else r); s.camera(v['cam'],v['to'],v['lens'],0.); lumiere(v); s.E.ball.hide_render=True
    P,c=couche('h_'+n,v,q,True,False,20); c.update(focus=I['focus'],petit=I['petit'],lisse=I.get('lisse',0.),t=0.,fx={},balle=(540,960,1.),v=v); pickle.dump(({'plein':P},c),open('%s/%s.pkl'%(D,n),'wb'),4); print(n,round(time.time()-t,1),'s',flush=True)
