"""« Il t'a humilié » v2 : les gars du city explosent (B). 6 persos validés, nouveaux designs. python3 foule6.py DOSSIER LARGEUR [dessins] [--ech 14] ; python3 foule6.py DOSSIER style"""
import sys,os,time as _t,math; ICI=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICI+'/persos/groupe2']; ARG=sys.argv[1:]; ECH=14
if '--ech' in ARG: q=ARG.index('--ech'); ECH=int(ARG[q+1]); del ARG[q:q+2]
DOS=os.path.abspath(ARG[0]); MODE=ARG[1]; os.makedirs(DOS,exist_ok=True); os.chdir(ICI+'/persos/groupe2'); sys.path[:0]=[ICI+'/persos',ICI]
from voir2 import *; import pickle,expressions
NUM=dict(jordan=1,yanis=2,karim=3,kevin=4,ancien=5,lucas=6); PL='v' if '--vote' in ARG else 'b'; ARG=[a for a in ARG if a!='--vote']; N=6 if PL=='v' else 10; FIC=lambda k,e:DOS+'/%s%03d.%s'%(PL,k,e)
if MODE=='style':
    st=style(1080,1920,{i:encre(c) for c,i in NUM.items()})
    for k in range(N):
        if os.path.exists(FIC(k,'jpg')) or not os.path.exists(FIC(k,'pkl')): continue
        t=_t.time(); im=st.cl(st.grade(st.load(FIC(k,'exr')),pickle.load(open(FIC(k,'pkl'),'rb')),k+3)); cv2.imwrite(FIC(k,'jpg'),np.uint8(im*255+.5)[...,::-1],[1,96]); print('STYLE',PL,k,round(_t.time()-t,1),flush=True)
    sys.exit()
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
def vote(c,k):
    """« votés par les gars du coin » : ils lèvent la main l'un après l'autre, tout sourire"""
    p=P[c]; q=pose(c,0); a=max(0.,min(1.,(k-dict(ancien=-1,jordan=0,karim=.6,yanis=1.2,kevin=.3,lucas=1.6)[c])/1.8)); a=a*a*(3-2*a); m=lambda u,v:tuple(np.array(u,float)*(1-a)+np.array(v,float)*a); sd=-1 if c=='kevin' else 1; dx=dict(jordan=-.38,karim=-.55,yanis=-.05,ancien=.1,kevin=.1,lucas=-.2)[c]; n='l' if sd<0 else 'r'; o='r' if sd<0 else 'l'
    q=dict(footl=q['footl'],footr=q['footr'],loc=q['loc'],yaw=q['yaw']); q['loc']=(.15,-3.0,0) if c=='jordan' else q['loc']; f=dict(p.expr(dict(jordan='mdr',ancien='joie',yanis='content',karim='provocation',kevin='content',lucas='content')[c])); q.update(face=f,hip=(0,0,-.08+.10*a),chest=(-.04*a,.05*sd*a,0),head=(-.06*a,.04*sd,0)); q['hand'+n]=m((sd*.55,-.12,-3.0),(sd*dx,-.30,3.15)); q['elb'+n]=(sd,.3,0); q['main'+n]='ouverte'; q['hand'+o]=(-sd*.55,-.12,-3.08); return q
E_=lambda n,d:float(os.environ.get(n,d)); cam=(E_('FX',.2),E_('FY',-17.5),E_('FZ',12.8)); to=(.2,1.,E_('FT',6.6)); s.camera(cam,to,E_('FL',33),E_('FR',.05)); s.lights((0,-1,8),(0,1),1.15); s.key.data.size=8; T_=os.environ.get
for k in ([int(q) for q in ARG[2].split(',')] if len(ARG)>2 else range(N)):
    if os.path.exists(FIC(k,'pkl')): continue
    t=_t.time()
    for c,p in P.items(): p.pose(attrape(p,(vote if PL=='v' else pose)(c,k)))
    cc=s.render(FIC(k,'exr'),w,w*16//9); cc.update(focus=17,petit=.45); pickle.dump(cc,open(FIC(k,'pkl'),'wb')); print('DESSIN',PL,k,round(_t.time()-t,1),flush=True)
