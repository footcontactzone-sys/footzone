"""« Il t'a humilié » : image de fin et de couverture. Rayan assis par terre devant, Mehdi debout derrière lui, le city qui explose. python3 couv6.py DOSSIER LARGEUR [--ech 24] ; python3 couv6.py DOSSIER style"""
import sys,os,json,time as _t,math; ICI=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI+'/persos/groupe2']; ARG=sys.argv[1:]; ECH=14
if '--ech' in ARG: q=ARG.index('--ech'); ECH=int(ARG[q+1]); del ARG[q:q+2]
DOS=os.path.abspath(ARG[0]); MODE=ARG[1]; os.makedirs(DOS,exist_ok=True); os.chdir(ICI+'/persos/groupe2'); sys.path[:0]=[ICI+'/persos',ICI]
from voir2 import *; import pickle,expressions
NUM=dict(jordan=1,yanis=2,karim=3,kevin=4,ancien=5,lucas=6,mehdi=7,rayan=8); N=10; FIC=lambda e:DOS+'/couv.'+e
SRC=os.path.dirname(os.path.dirname(os.getcwd()))+'/couv6.py'
if MODE=='style':
    st=style(1080,1920,{i:encre(c) for c,i in NUM.items()}); im=st.cl(st.grade(st.load(FIC('exr')),pickle.load(open(FIC('pkl'),'rb')),3)); cv2.imwrite(FIC('jpg'),np.uint8(im*255+.5)[...,::-1],[1,97]); print('STYLE ok'); sys.exit()
w=int(MODE); s=scene(ECH); P={c:perso(c,i) for c,i in NUM.items()}
S_=lambda k,ph,n=1: math.sin(2*math.pi*(n*k/N+ph)); SAUT=lambda k,ph,n=1: abs(math.sin(math.pi*(n*k/N*2+ph)))
CRIE=dict(bi=.16,bo=.11,ba=.6,lu=0,ll=0,es=1.16,mw=.22,mo=.36,ol=1.3,teeth=1,jaw=1)
def pose(c,k):
    p=P[c]; b=dict(footl=(-.75,.06,0,0,-.22),footr=(.75,.06,0,0,.22)); h=SAUT(k,dict(jordan=0,yanis=.3,karim=.6,kevin=.15,ancien=.45,lucas=.8)[c])
    if c=='jordan':   # plié de rire, il montre Rayan du doigt
        r=S_(k,0,2); return dict(b,loc=(.15,-3.4,0),yaw=-.10,hip=(0,.25,-.35-.12*h),hipr=(.22,0,.03),chest=(.50+.10*r,.04,-.10),head=(-.55-.14*r,.10,.06),face=dict(p.expr('mdr')),handr=(.35,-1.0,-2.35),elbr=(1,.3,-.4),mainr='relax',handdr=(-1,.2,-.1),handxr=(0,1,0),handl=(-.35,-2.95+.10*r,-.55+.16*r),elbl=(-.9,.3,-.8),mainl='poing')
    if c=='yanis':    # mains sur la tête, bouche ouverte
        f=dict(p.expr('surprise')); f.update(CRIE); return dict(b,loc=(-2.65,.3,0),yaw=.26,hip=(0,0,-.10-.22*h),chest=(-.08+.03*S_(k,.1),0,.05),head=(-.10,.05*S_(k,.2),.06),face=f,handl=(.42,.05,2.02),elbl=(-1,.25,.1),handr=(-.42,.05,2.02),elbr=(1,.25,.1),mainl='ouverte',mainr='ouverte')
    if c=='karim':    # il se tient la tête et se détourne
        f=dict(p.expr('surprise')); f.update(CRIE,mw=.26); return dict(b,loc=(2.85,.5,0),yaw=-.28+.10*S_(k,.3),hip=(0,0,-.12-.20*h),chest=(-.12,.06*S_(k,0),-.06),head=(-.14,-.08,-.05),face=f,handl=(.40,.05,2.00),elbl=(-1,.25,.1),handr=(-.40,.05,2.00),elbr=(1,.25,.1),mainl='ouverte',mainr='ouverte')
    if c=='kevin':    # le bras en l'air, il hurle
        f=dict(p.expr('surprise')); f.update(CRIE); q=dict(b,**p.c.get('pose0',{})); q.update(loc=(-3.35,7.8,0),yaw=.25,hip=(0,0,-.10-.18*h),chest=(-.10,.04*S_(k,0),.05),head=(-.10,0,.05),face=f,handr=(.75,-.55,2.75+.25*S_(k,.2,2)),elbr=(1,.2,0),mainr='ouverte'); return q
    if c=='ancien':   # les deux bras levés
        f=dict(p.expr('joie')); f.update(mo=.34,ol=1.3); return dict(b,loc=(.15,5.0,0),yaw=.0,hip=(0,0,.10*h-.10),chest=(-.10,.05*S_(k,.1),0),head=(-.08,.04*S_(k,.1),0),face=f,handl=(-1.35,-.40,2.65+.2*S_(k,.1,2)),elbl=(-1,.2,0),handr=(1.35,-.40,2.65+.2*S_(k,.3,2)),elbr=(1,.2,0),mainl='ouverte',mainr='ouverte')
    f=dict(p.expr('surprise')); f.update(CRIE,mw=.18); return dict(b,loc=(3.6,7.6,0),yaw=-.28,hip=(0,0,-.08-.15*h),chest=(-.05,0,-.04),head=(-.04,.03*S_(k,.4),-.05),face=f,handl=(.55,-.92,.62),elbl=(-1,.4,-.6),mainl='ouverte',handr=(-.55,-.92,.62),elbr=(1,.4,-.6),mainr='ouverte')

#--
PL=json.loads(os.environ.get('PL','{}')); E_=lambda n,d:float(os.environ.get(n,d))
LOC=dict(jordan=(-3.75,1.2,0),yanis=(4.15,1.6,0),karim=(3.0,6.8,0),kevin=(.7,12.,0),ancien=(-1.95,7.6,0),lucas=(-5.9,9.5,0)); LOC.update({k:tuple(v) for k,v in PL.items()})
def place(c):
    q=dict(pose(c,dict(jordan=1,yanis=3,karim=4,kevin=2,ancien=6,lucas=7)[c])); q['loc']=LOC[c]; q['yaw']=dict(jordan=.30,yanis=-.30,karim=-.30,kevin=.30,ancien=.05,lucas=-.10)[c]
    if c=='ancien': q.update({k:v for k,v in pose('karim',4).items() if k[:4] in('hand','elbl','elbr','main')})      # bras levés : ils sortaient de la tête des voisins
    if c=='jordan': q.update(handr=(.9,-1.7,-1.6),elbr=(1,.3,-.4))
    return q
def mehdi():
    """debout au-dessus de lui, bras croisés, petit sourire en coin"""
    p=P['mehdi']; f=dict(expressions.E['malin']); f.update(gz=E_('MGZ',-.1),gx=E_('MGX',0),cr=E_('MCR',.135),grin=E_('MGR',.12))
    return dict(loc=(E_('MX',.75),E_('MY',-1.6),0),yaw=E_('MW',-.10),footl=(-.95,.06,0,0,-.25),footr=(.95,.06,0,0,.25),hip=(0,0,-.06),chest=(-.06,.03,-.04),head=(.12,.07,-.05),face=f,handr=(-1.28,-1.02,-1.42),elbr=(1,.05,-.6),handdr=(-1,-.05,.10),handxr=(.0,1,.1),mainr='relax',handl=(1.20,E_('HLY',-1.0),E_('HLZ',-1.10)),elbl=(-1,.05,-.6),handdl=(1,-.05,.05),handxl=(0,1,.1),mainl='relax')
def rayan():
    """assis par terre, les mains sur la tête, il n'y croit pas"""
    p=P['rayan']; f=dict(expressions.E['stress']); f.update(gx=E_('RGX',0),gz=E_('RGZ',0),bi=.19,bo=-.07,es=1.12,mo=E_('RMO',.17))
    return dict(loc=(E_('RX',-.55),E_('RY',-6.6),0),yaw=E_('RW',.10),hip=(0,0,-4.35),hipr=(-.10,0,.0),footl=(-1.55,-3.1,.25,-.5,-.35),footr=(1.55,-3.1,.25,-.5,.35),kneel=(-.6,-.6,1.),kneer=(.6,-.6,1.),chest=(.12,.03,.02),head=(E_('RH',-.16),.05,.05),face=f,handl=(.40,.02,2.02),elbl=(-1,E_('EY',-.35),E_('EZ',0)),handr=(-.40,.02,2.02),elbr=(1,E_('EY',-.35),E_('EZ',0)),mainl='ouverte',mainr='ouverte')
cam=(E_('FX',.1),E_('FY',-17.),E_('FZ',7.2)); to=(E_('TX',.1),1.,E_('FT',6.55)); s.camera(cam,to,E_('FL',27.5),E_('FR',.03)); s.lights((0,-3,8),(0,1),1.2); s.key.data.size=8
for c,p in P.items(): p.pose(attrape(p,mehdi() if c=='mehdi' else rayan() if c=='rayan' else place(c)))
t=_t.time(); cc=s.render(FIC('exr'),w,w*16//9); cc.update(focus=12,petit=.35); pickle.dump(cc,open(FIC('pkl'),'wb')); print('RENDU',round(_t.time()-t,1),flush=True)
#--
if '--atelier' in sys.argv:                                                                    # les persos restent chargés : écrire {"EX":..,"w":..,"ech":..} dans DOSSIER/job.json, le bas du script est relu
    while True:
        if os.path.exists(DOS+'/job.json'):
            _t.sleep(.2); J=json.load(open(DOS+'/job.json')); os.remove(DOS+'/job.json')
            if J.get('fin'): break
            os.environ.update({k:str(v) for k,v in J.get('env',{}).items()}); w=J.get('w',360); s.S.cycles.samples=J.get('ech',4)
            try: exec(open(SRC).read().split('#--\n')[1]); open(DOS+'/fait','w').write('ok')
            except Exception as e: import traceback; traceback.print_exc(); open(DOS+'/fait','w').write('ERREUR '+repr(e))
        _t.sleep(.3)
