import math,sys,os,types,pickle,importlib.util; Q=sys.argv[1]; D3='/tmp/rv/D3a/3d' if Q=='avant' else '/tmp/studio/3d'; OUTD='/tmp/rv/po_'+Q; os.makedirs(OUTD,exist_ok=True)
sys.path[:0]=[D3]
sys.argv=['x']; exec(open(D3+'/planche_mains.py').read().split("if __name__")[0].replace('os.path.abspath(__file__)',"'%s/planche_mains.py'"%D3))
sys.path.insert(0,'/tmp/mpw'); from sens import sens; import persos as BP; print(Q,BP.__file__,flush=True)
from mouvements import enchainer,trot,marche_ballon as MB,attente_bras_croises as BC; from mouvements.geste import DEBOUT; from mouvements import ballon_main as BM; from mouvement import Acteur
SALUT=dict(handl=(-.72,-.75,.95),elbl=(-1,.2,-.7),mainl='ouverte',handdl=(-.15,-.10,1),handxl=(.1,-1,0))
c='mehdi'; s=scene(8); s.ball((0,-900,0)); p=perso(c); st=style3(c); k=getattr(p,'k',1.); ac=Acteur(p,(0.,0.),enchainer([trot.naturel(12)])); T0=float(os.environ.get('T0','11'))
def pose_trot(): q=dict(ac.P(T0)); lag=ac.simule(2.,T0+1,[T0]); q['loc']=(0,0,q['loc'][2]) if len(q['loc'])>2 else (0,0,0); return dict(q,lag=lag[T0])
POSES=dict(salut=(dict(DEBOUT,**SALUT),-.15),bras_croises=(dict(DEBOUT,**BC.CROISES),0.),trot=(None,.0),ballon=(None,.25))
RES={}
for n,(P,yaw) in POSES.items():
    P=pose_trot() if n=='trot' else dict(DEBOUT,loc=(0,0,0),**BM.prise(p)[0]) if n=='ballon' else dict(P,loc=(0,0,0)); P['yaw']=P.get('yaw',0.)+yaw; f=p.expr('neutre'); P['face']=f; p.pose(P); s.ball((0,-900,0))
    if n=='ballon': BM.placer(p,s.E.ball)
    z=6.3*k; cam,to=(0,-17*k,z+.5),(0,0,z); cam=(-4.5*k,-16.4*k,z+.5) if n=='trot' else cam; s.camera(cam,to,46); s.lights((0,0,8*k),(0,1),.7); T='/tmp/po.exr'; cc=s.render(T,540,760); cc.update(focus=17*k,petit=.5,persos=[encrage.infos(p,f)],cle=c,encrage=dict(dosage='moyen',scene='jour'),mesure={}); im=(np.clip(st.grade(st.load(T),cc,3),0,1)*255).astype('uint8')[...,::-1]; cv2.imwrite(OUTD+'/%s.png'%n,im)
    s.S.cycles.samples=3
    for sd in(-1,1):
        o=[o for m_,o in p.hand[sd] if m_==P.get('main'+('l' if sd<0 else 'r'),'relax')][0]; W=np.array(o.matrix_world); H=W[:3,3]+W[:3,:3]@A(0,-.05,-.48); V=[]
        for az in(-1.9,-1.3,-.8,-.4,0.,.4,.8,1.3,1.9,2.6,3.6):
            for el in(-.15,.45):
                d=A(math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)); s.camera(tuple(H+d*6.5*k),tuple(H),88); s.S.render.image_settings.file_format; s.render('/tmp/pm.exr',320,320); q=st.load('/tmp/pm.exr'); g=np.uint8(np.clip(np.clip(q['Combined'][...,:3],0,None)**(1/2.2),0,1)*255)[...,::-1].copy(); g=cv2.resize(g,(640,640),interpolation=cv2.INTER_CUBIC); best=None
                for rot in(None,cv2.ROTATE_180,cv2.ROTATE_90_CLOCKWISE,cv2.ROTATE_90_COUNTERCLOCKWISE):
                    G=g if rot is None else cv2.rotate(g,rot)
                    for r in sens(G):
                        ce=(r[4]@np.array([112,130,1.])); 
                        if np.hypot(*(ce-320))<150 and(best is None or r[0]>best[0]): best=(r[0],r[1],r[2])
                V.append((az,el,best)); cv2.imwrite(OUTD+'/%s_%d_%+.1f_%+.2f.jpg'%(n,sd,az,el),g)
        att='droite' if sd<0 else 'gauche'; vu=[v[2] for v in V if v[2]]; ok=sum(v[1]==att for v in vu); print(Q,n,'main',att,'(%s)'%P.get('main'+('l' if sd<0 else 'r'),'relax'),': reconnue %d fois sur %d vues, note %+.2f'%(ok,len(vu),np.mean([(v[2]-.5)*2*(1 if att=='droite' else -1) for v in vu]) if vu else 0),flush=True); RES[n,sd]=V
    s.S.cycles.samples=8
pickle.dump(RES,open(OUTD+'/res.pkl','wb')); print('FIN',flush=True)
