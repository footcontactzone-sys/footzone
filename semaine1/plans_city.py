# plans du city (nuit) : r_ recruteur, m_ daronne, d_ daron, a_ arbitre, c_ concours
import recruteur as Mrec,petit_frere as Mpf,daron as Mda,arbitre as Mar,gerant as Mge,daronne as Mdr
VUE_A=[8.,-2.,-.85]; VUE_C=[-8.,0.,.80]          # autres côtés du city : le fond change d'une vidéo à l'autre
def situ(c,**k): return dict(importlib.import_module(c).SITU,**k)
def corps(c,**k): return dict(importlib.import_module(c).CORPS,**k)
def r_fin():
    """couverture : le petit frère, pied sur le ballon, défie le recruteur qui serre son carnet"""
    P=dict(yaw=.42,hip=(0,-.05,-.05),hipr=(.02,.03,0),chest=(.05,-.02,.05),head=(.06,.06,.10),footl=(-.55,.25,0,0,-.26),footr=(.52,-.45,0,0,.20))
    def prep(p,P):
        P=tient_carnet(p,P,'l',(-1.15,-1.25,6.25),(.62,-.70,.10),(-.05,-.62,.80),(-1,.45,-.6)) if not hasattr(p,'carnet_') else bras_carnet(p,P); p.carnet_=1; MP.ajoute(p,'sachet',(1,)); P['mainr']='sachet'; Y_=P['yaw']; p.pose(dict(P,face={})); C=np.array(p.B['chest']); k=K_(p)[0]; l=A(*P['loc']); w=l+((C@np.r_[.0,-.86,7.62,1])[:3]-l)*k; Rm=MP.oriente(tourne_(Y_,-.80,-.12,.58),tourne_(Y_,.10,1.,.10)); return bras(p,P,'r',w-Rm@A(.02,-.300,-.760)*k,Rm,tourne_(Y_,1,.15,-.75))          # il serre sa cravate, comme dans le bus
    met('recruteur',P,'surprise',-2.15,1.4,prep=prep)
    Q=situ('petit_frere',yaw=-.12); met('petit_frere',Q,'DEFI',2.35,-.6); y=Q['yaw']; k=PP['petit_frere'].k; b=tourne_(y,.52*k,-1.22*k,0); ballon(2.35+b[0],-.6+b[1])
    lum(0,0,7); return dict(cam=(.2,-24.,8.4),to=(.2,0.,7.3),lens=33,trait=.34)
def bras_carnet(p,P):
    y=P['yaw']; l=A(*P['loc']); P['mainl']='porte'; return bras(p,P,'l',l+tourne_(y,-1.15,-1.25,6.25)*K_(p)[0],MP.oriente(tourne_(y,.62,-.70,.10),tourne_(y,-.05,-.62,.80)),tourne_(y,-1,.45,-.6))
import chemin
def lum(x,y,z,k=.85): a=TR[2]; s.lights(tr(x,y,z),(-math.sin(a),math.cos(a)),k)
def pied_ballon(c,x,y,yaw): k=PP[c].k; b=tourne_(yaw,.52*k,-1.22*k,0); ballon(x+b[0],y+b[1])
from match import Coureur,base
STR=dict(bi=.12,bo=-.02,lu=-.02,ll=.06,mw=.20,mo=.02,ol=1.2,teeth=2,grin=.6,cl=-.03,cr=-.03,jaw=.06)
def sous_bras(c,P): return dict(P,**chemin.BRAS_BALLON2)
def met_ballon(c,P,ex,x,y,**k):
    """perso avec le ballon sous le bras"""
    p=met(c,dict(P,**chemin.BRAS_BALLON2),ex,x,y,**k); Q=dict(P,**chemin.BRAS_BALLON2,loc=tr(x,y,0),yaw=P.get('yaw',0.)+TR[2]); chemin.ballon_sous_le_bras(p,s,Q,centre=chemin.CENTRE2); G[c]=VC.capture(p); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64,tenu=c); return p
DEB=dict(footl=(-.52,.06,0,0,-.18),footr=(.54,-.10,0,0,.24),handl=(-.52,-.16,-3.10),elbl=(-.45,1,-.2),handr=(.52,-.16,-3.10),elbr=(.45,1,-.2),mainl='relax',mainr='relax')
def m_joue():
    """Nassim joue encore, il est 22 h : il s'éclate, le ballon au pied"""
    P=base(yaw=.30,hip=(0,0,-.40),chest=(.12,.04,.10),head=(-.06,.05,-.10),footl=(-.62,.75,0,0,-.35),footr=(.46,-.95,.55,.10,.10),handl=(-1.65,-.55,-1.75),handr=(1.60,.35,-1.75),elbl=(-.3,1,-.3),elbr=(.3,1,-.3),mainl='ouverte',mainr='ouverte')
    met('nassim',P,'content',-.3,0.); k=PP['nassim'].k; b=tourne_(.30,.44*k,-2.92*k,0); ballon(-.3+b[0],b[1]); lum(0,0,6,.9); return dict(cam=(.3,-21.,5.4),to=(.1,0.,6.9),lens=31,trait=.36)
def m_city():
    """la daronne débarque sur le city : tout le monde se fige"""
    met('daronne',situ('daronne',yaw=.80),R1.CRI,-2.7,-1.0); P=dict(DEB,yaw=-.45,chest=(-.05,.02,0),head=(.02,.04,-.12)); met_ballon('nassim',P,STR,2.5,.6)
    met('enzo',dict(DEB,yaw=-.35,chest=(-.05,0,0),head=(0,0,-.1),handl=(-.95,-1.25,-.80),handr=(.95,-1.25,-.80),elbl=(-.8,.2,-.8),elbr=(.8,.2,-.8),mainl='ouverte',mainr='ouverte',handdl=(-.1,-.35,1),handdr=(.1,-.35,1),handxl=(0,-1,-.2),handxr=(0,-1,-.2)),'surprise',-.6,15.5)
    met('karim',dict(DEB,yaw=-.30),'surprise',6.2,15.); lum(0,0,7); return dict(cam=(-.1,-24.5,8.6),to=(.0,0.,7.4),lens=33,trait=.34)
def m_fin():
    """couverture : la daronne devant, Nassim derrière"""
    met('daronne',corps('daronne',yaw=-.06),'JUGE',-1.35,-2.6); met_ballon('nassim',dict(DEB,yaw=-.25,chest=(-.05,.02,0),head=(.0,.06,-.10)),STR,3.0,6.0); lum(-1,-3,7); return dict(cam=(.0,-21.5,8.4),to=(.10,0.,7.4),lens=33,trait=.36)
def d_vante():
    met('daron',situ('daron',yaw=-.10),'content',.2,0.); lum(0,0,7); return dict(cam=(.35,-19.,8.4),to=(.35,0.,7.9),lens=34,trait=.40)
def d_echauf():
    P=dict(yaw=.12,hip=(.10,0,-.10),hipr=(0,.10,0),chest=(-.02,.34,.0),head=(.0,-.16,.02),footl=(-.95,.05,0,0,-.30),footr=(.95,-.05,0,0,.30),handl=(-.62,-.62,-1.95),elbl=(-1,.45,0),mainl='poing',handdl=(.7,.35,-.45),handxl=(.3,-.6,.3),handr=(-.55,-.35,2.55),elbr=(1,.1,.6),mainr='ouverte',handdr=(-.8,-.1,.55),handxr=(-.3,-1,-.3))
    met('daron',P,EX['concentration'],.2,0.); lum(0,0,7); return dict(cam=(.1,-22.5,8.),to=(.1,0.,7.3),lens=33,trait=.36)
def d_sprint():
    p=P_('daron'); P=dict(Coureur(p,'daron','sprint').P(1.6)); P.pop('lag',None); z=P['loc'][2]; P['yaw']=.62; met('daron',P,R1.EFF,.2,0.,z); lum(0,0,7); return dict(cam=(.4,-21.,5.2),to=(.3,0.,6.8),lens=32,trait=.36)
def d_genou():
    met('daron',corps('daron',yaw=.10),'AIE',.0,0.); lum(0,0,6); return dict(cam=(.1,-17.5,7.6),to=(.1,0.,7.5),lens=34,trait=.40)
def d_pont():
    """petit pont : le ballon passe entre les jambes du daron, le petit frère est déjà parti le chercher"""
    P=dict(yaw=-.10,hip=(0,.05,-.35),chest=(.34,.0,-.05),head=(.22,.05,.05),footl=(-1.02,.05,0,0,-.35),footr=(1.02,-.05,0,0,.35),handl=(-1.35,-.75,-1.95),handr=(1.35,-.75,-1.95),elbl=(-.6,1,-.3),elbr=(.6,1,-.3),mainl='ouverte',mainr='ouverte',handdl=(-.4,-.5,-.6),handdr=(.4,-.5,-.6)); met('daron',P,'surprise',-1.0,2.0); ballon(-1.22,4.2)
    q=P_('petit_frere'); Q=dict(Coureur(q,'petit_frere','trot').P(1.4)); Q.pop('lag',None); z=Q['loc'][2]; Q['yaw']=-.75; met('petit_frere',Q,R1.RI,3.0,.2,z); lum(0,0,6); return dict(cam=(.5,-23.,5.4),to=(.6,0.,6.9),lens=33,trait=.34)
def d_fin():
    met('daron',corps('daron',yaw=.18),'AIE',-1.75,1.2); y=-.16; met('petit_frere',situ('petit_frere',yaw=y),'DEFI',2.35,-.8); k=PP['petit_frere'].k; b=tourne_(y,.52*k,-1.22*k,0); ballon(2.35+b[0],-.8+b[1]); lum(0,0,7); return dict(cam=(.1,-23.,8.3),to=(.1,0.,7.2),lens=33,trait=.34)
def a_card():
    TR[:]=VUE_A
    met('arbitre',situ('arbitre'),R1.CRI,.1,0.); lum(0,0,8); return dict(cam=(-.1,-24.,8.2),to=(-.1,0.,8.0),lens=33,trait=.38)
DOIGT=dict(handr=(.35,-2.15,-.35),elbr=(.7,.4,-.8),mainr='ouverte',handdr=(-.05,-1,.10),handxr=(-1,-.05,-.15),handl=(-.85,-.55,-2.05),elbl=(-1,.5,-.1),mainl='poing')
def a_dispute():
    """deux joueurs s'embrouillent, personne au milieu"""
    TR[:]=VUE_A
    met('karim',dict(DEB,yaw=.95,chest=(.14,0,-.06),head=(-.06,.03,-.22),**DOIGT),R1.CRI,-2.75,.4); met('moussa',dict(DEB,yaw=-.85,chest=(-.04,0,.05),head=(.0,.04,.12),handl=(-1.35,-1.05,-1.10),handr=(1.35,-.95,-1.10),elbl=(-.7,.5,-.8),elbr=(.7,.5,-.8),mainl='ouverte',mainr='ouverte',handdl=(-.7,-.55,.35),handdr=(.7,-.55,.35),handxl=(-.2,-.2,1),handxr=(.2,-.2,1)),R1.CRI,2.65,1.6); ballon(.0,-1.6); lum(0,0,7); return dict(cam=(.0,-26.5,8.8),to=(.0,0.,7.6),lens=33,trait=.34)
def a_enzo():
    """Enzo, tombé tout seul, réclame un penalty"""
    TR[:]=VUE_A
    P=dict(yaw=.35,hip=(0,.35,-4.72),hipr=(-.32,0,0),chest=(.12,0,-.10),head=(-.05,.05,-.10),footl=(-.75,-2.5,0,0,-.30),footr=(.80,-3.4,0,-.35,.25),kneel=(-.30,-.25,1.),kneer=(.25,-.35,1.),handl=(-.72,.45,-2.78),handr=(.62,-.55,1.95),elbl=(-1,.6,.1),elbr=(.8,.1,-.4),handdl=(-.75,-.45,-.22),handdr=(.10,-.25,1.),handxl=(0,-.25,-1),handxr=(-.1,-1,-.2))
    met('enzo',P,R1.CRI,-.2,0.,prep=mains('posee','ecartee')); ballon(3.4,6.0); lum(0,0,4,.9); return dict(cam=(.3,-17.5,5.4),to=(.3,0.,5.3),lens=34,trait=.38)
def a_fin():
    TR[:]=VUE_A
    P=dict(yaw=.35,hip=(0,.35,-4.72),hipr=(-.32,0,0),chest=(.12,0,-.10),head=(-.05,.05,.02),footl=(-.75,-2.5,0,0,-.30),footr=(.80,-3.4,0,-.35,.25),kneel=(-.30,-.25,1.),kneer=(.25,-.35,1.),handl=(-.72,.45,-2.78),handr=(.62,-.95,1.55),elbl=(-1,.6,.1),elbr=(.8,.1,-.6),handdl=(-.75,-.45,-.22),handdr=(.05,-.35,1.),handxl=(0,-.25,-1),handxr=(-.1,-1,-.2))
    met('arbitre',situ('arbitre',yaw=-.30),'SERIEUX',1.9,2.4); met('enzo',P,STR,-2.4,-1.6,prep=mains('posee','ecartee')); lum(0,0,7); return dict(cam=(-.1,-24.5,8.2),to=(-.1,0.,7.3),lens=33,trait=.34)
def c_groupe():
    """toute l'équipe ramenée au city : cousin, voisin, gars du snack, daron, petit frère"""
    TR[:]=VUE_C
    met('daron',situ('daron',yaw=.10),'content',-4.7,5.0); met('gerant',dict(corps('gerant'),yaw=-.05),'content',.1,6.4); met('ibrahim',dict(DEB,yaw=-.15),'content',4.7,5.0)
    y=-.10; met('petit_frere',situ('petit_frere',yaw=y),'DEFI',.0,-2.2); pied_ballon('petit_frere',.0,-2.2,y+TR[2]) if 0 else None; k=PP['petit_frere'].k; b=(math.cos(y)*.52*k+math.sin(y)*1.22*k,math.sin(y)*.52*k-math.cos(y)*1.22*k); ballon(.0+b[0],-2.2+b[1]); met('nassim',dict(DEB,yaw=-.20),'content',2.75,-.2); met('mehdi',dict(DEB,yaw=.20),'content',-2.75,-.2)
    lum(0,0,7); return dict(cam=(.0,-32.,11.4),to=(.0,0.,7.6),lens=31,trait=.32)
def a_vide():
    """même cadre que a_card, sans l'arbitre"""
    TR[:]=VUE_A; lum(0,0,8); return dict(cam=(-.1,-24.,8.2),to=(-.1,0.,8.0),lens=33,trait=.38)
def a_paix():
    """affaire classée : les deux ont le sourire, bras le long du corps"""
    TR[:]=VUE_A; met('karim',dict(DEB,yaw=.35,chest=(-.03,0,.02),head=(-.02,.05,.08),handl=(-.62,-.24,-2.10),elbl=(-1,.45,-.1),mainl='poing',handdl=(.75,-.30,-.45),handxl=(.2,-.9,.3)),'content',-2.5,.4); met('moussa',dict(DEB,yaw=-.35,chest=(-.03,0,-.02),head=(-.02,-.04,-.08)),'content',2.5,1.2); pied=ballon(.0,-1.6); lum(0,0,7); return dict(cam=(.0,-26.5,8.8),to=(.0,0.,7.6),lens=33,trait=.34)
