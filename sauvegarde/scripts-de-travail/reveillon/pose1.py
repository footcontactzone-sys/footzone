import math,sys,os,types,pickle,importlib.util; Q=sys.argv[1]; D3='/tmp/rv/D3a/3d' if Q=='avant' else '/tmp/studio/3d'; OUTD='/tmp/rv/po_'+Q; os.makedirs(OUTD,exist_ok=True)
sys.path[:0]=[D3]
sys.argv=['x']; exec(open(D3+'/planche_mains.py').read().split("if __name__")[0].replace('os.path.abspath(__file__)',"'%s/planche_mains.py'"%D3))
sys.path.insert(0,'/tmp/mpw'); from sens import sens; import persos as BP; print(Q,BP.__file__,flush=True)
from mouvements import enchainer,trot,marche_ballon as MB,attente_bras_croises as BC; from mouvements.geste import DEBOUT; from mouvement import Acteur
SALUT=dict(handl=(-.72,-.75,.95),elbl=(-1,.2,-.7),mainl='ouverte',handdl=(-.15,-.10,1),handxl=(.1,-1,0))
c='mehdi'; s=scene(8); s.ball((0,-900,0)); p=perso(c); st=style3(c); k=getattr(p,'k',1.); ac=Acteur(p,(0.,0.),enchainer([trot.naturel(12)])); T0=float(os.environ.get('T0','11'))
def pose_trot(): q=dict(ac.P(T0)); lag=ac.simule(2.,T0+1,[T0]); q['loc']=(0,0,q['loc'][2]) if len(q['loc'])>2 else (0,0,0); return dict(q,lag=lag[T0])
POSES=dict(salut=(dict(DEBOUT,**SALUT),-.15),bras_croises=(dict(DEBOUT,**BC.CROISES),0.),trot=(None,.0),ballon=(dict(DEBOUT,**MB.BALLON),.25))
POSES={k_:v for k_,v in POSES.items() if k_=='bras_croises'}
RES={}
for n,(P,yaw) in POSES.items():
    P=pose_trot() if P is None else dict(P,loc=(0,0,0)); P['yaw']=P.get('yaw',0.)+yaw; f=p.expr('neutre'); P['face']=f; p.pose(P); s.ball((0,-900,0))
    if n=='ballon': MB.ballon(types.SimpleNamespace(p=p),0,s)
    z=6.3*k; cam,to=(0,-17*k,z+.5),(0,0,z); cam=(-4.5*k,-16.4*k,z+.5) if n=='trot' else cam; s.camera(cam,to,46); s.lights((0,0,8*k),(0,1),.7); T='/tmp/po.exr'; cc=s.render(T,540,760); cc.update(focus=17*k,petit=.5,persos=[encrage.infos(p,f)],cle=c,encrage=dict(dosage='moyen',scene='jour'),mesure={}); im=(np.clip(st.grade(st.load(T),cc,3),0,1)*255).astype('uint8')[...,::-1]; cv2.imwrite(OUTD+'/%s.png'%n,im)
