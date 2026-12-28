# plans de l'appartement : m_ daronne, k_ Kévin (2027), c_ concours
import daronne as Mdr,daron as Mda
from match import base
import chemin
def situ(c,**k): return dict(importlib.import_module(c).SITU,**k)
def corps(c,**k): return dict(importlib.import_module(c).CORPS,**k)
DEB=dict(footl=(-.52,.06,0,0,-.18),footr=(.54,-.10,0,0,.24),handl=(-.52,-.16,-3.10),elbl=(-.45,1,-.2),handr=(.52,-.16,-3.10),elbr=(.45,1,-.2),mainl='relax',mainr='relax')
STR=dict(bi=.12,bo=-.02,lu=-.02,ll=.06,mw=.20,mo=.02,ol=1.2,teeth=2,grin=.6,cl=-.03,cr=-.03,jaw=.06)
def MAI_(c): [setattr(o,'hide_render',c) for o in list(MAI)+[ETO,ETF]]
def lampe(x,y,z,k=1.05,feux=False): POUF.hide_render=True; FEUX.hide_render=not feux; MAI_(True); s.lights((x,y,z),(0,1),k); s.key.data.size=7; s.key.data.color=(1,.93,.82); s.r1.data.color=(1,.70,.38); s.r2.data.color=(.55,.62,1.)
def m_porte():
    """« je reviens dans dix minutes » : Nassim sort, ballon sous le bras, il fait coucou"""
    lampe(PX,1,7); P=dict(DEB,yaw=.10,chest=(-.03,.03,-.03),head=(-.03,-.03,.05),footl=(-.50,-.20,0,0,-.18),footr=(.55,.25,.05,.15,.20),handl=(-.62,-1.10,.35),elbl=(-1,.2,-1),mainl='ouverte',handdl=(-.15,-.10,1),handxl=(0,-1,-.1),**chemin.BRAS_BALLON2)
    p=met('nassim',P,R1.RI,PX+.1,1.5); chemin.ballon_sous_le_bras(p,s,dict(P,loc=(PX+.1,1.5,0)),centre=chemin.CENTRE2); G['nassim']=VC.capture(p); G['ballon']=VC.boule(np.array(s.E.ball.matrix_world)[:3,3],.64,tenu='nassim')
    return dict(cam=(PX+.2,-20.,8.2),to=(PX+.2,1.5,7.2),lens=33,trait=.38)
def m_attend():
    """la daronne attend devant la porte, bras de fer : de la tête aux claquettes (image haute, la caméra descend au montage)"""
    lampe(PX,1,7); met('daronne',corps('daronne',yaw=.04),'JUGE',PX+.1,2.2); return dict(cam=(PX+.1,-17.5,7.6),to=(PX+.1,2.2,6.2),lens=33,trait=.40)
def m_pieds():
    lampe(PX,1,3); met('daronne',corps('daronne',yaw=.04),'JUGE',PX+.1,2.2); return dict(cam=(PX+.6,-6.5,2.6),to=(PX+.1,2.2,1.9),lens=33,trait=.55,petit=0.)
def m_rassure():
    lampe(PX,1,8); met('daronne',corps('daronne',yaw=-.10,head=(.06,-.03,.14)),'content',PX+.1,2.2); return dict(cam=(PX+.2,-10.5,8.6),to=(PX+.2,2.2,8.9),lens=33,trait=.48,petit=.1)
def m_plat():
    s.lights((TX,-2,6),(0,1),.55); s.key.data.size=4; s.key.data.color=(.80,.90,1.); s.r1.data.color=(.35,.6,1.); s.r2.data.color=(.5,.7,1.); return dict(cam=(TX-.4,-11.2,10.8),to=(TX,-2.1,6.5),lens=33,trait=.5,petit=0.,clarte=0,scene='jour')
def m_ronfle():
    """le daron dort sur le canapé"""
    lampe(CX,2,5); P=dict(yaw=.0,hip=(0,.05,-1.45),hipr=(-.26,0,0),chest=(-.02,.06,.04),head=(-.14,.36,.10),footl=(-1.10,-3.3,0,0,-.30),footr=(1.05,-3.1,0,0,.28),kneel=(-.35,-.6,1.),kneer=(.35,-.6,1.),handl=(-.10,-1.15,-1.85),elbl=(-1,.3,-.3),handr=(1.55,-.55,-1.95),elbr=(.9,.3,-.5),mainl='relax',mainr='relax',handdl=(.75,-.45,-.40),handxl=(0,-.5,-.8))
    met('daron',P,dict(clin=1.,lu=1.,ll=.4,mw=.20,mo=.14,ol=1.2,teeth=0,jaw=.24,cl=-.01,cr=-.01),CX,3.45); return dict(cam=(CX,-16.5,7.4),to=(CX,3.,7.0),lens=33,trait=.40)
def k_promet():
    """Kévin, le poing levé : cette année je m'y remets"""
    lampe(CX,0,7,feux=True); P=dict(DEB,yaw=.05,chest=(-.05,-.03,.05),head=(-.04,.05,.05),footl=(-.72,.06,0,0,-.30),footr=(.70,-.15,0,0,.30),handr=(.55,-.95,2.35),elbr=(1,.2,-.2),mainr='poing',handdr=(0,-.1,1.),handxr=(-.2,-1,0),handl=(-1.05,-.55,-2.35),elbl=(-1,.6,-.1),handdl=(-.08,.52,-.85),mainl='poing')
    met('kevin',P,'content',CX-.2,-.5); return dict(cam=(CX,-18.5,8.4),to=(CX,-.5,7.7),lens=33,trait=.40)
def k_canape():
    """Kévin s'enfonce dans le canapé avec ses chips"""
    lampe(CX,2,5,feux=True); P=dict(yaw=.0,hip=(0,.45,-1.90),hipr=(-.26,0,0),chest=(.02,.03,.04),head=(.12,-.10,-.06),footl=(-1.10,-3.2,0,0,-.30),footr=(1.05,-3.0,0,0,.28),kneel=(-.35,-.6,1.),kneer=(.35,-.6,1.),handl=(-1.35,-.95,-1.55),elbl=(-1,.3,-.5),mainl='poing',handdl=(-.08,-.2,-.95),handr=(.55,-1.25,-1.70),elbr=(1,.3,-.3),mainr='relax',handdr=(-.75,-.45,-.40),handxr=(0,-.5,-.8))
    met('kevin',P,'blase',CX,4.2); return dict(cam=(CX,-16.5,7.4),to=(CX,3.,7.0),lens=33,trait=.40)
def c_allonge():
    """toi, allongé sur le canapé"""
    lampe(CX,2,5); POUF.hide_render=False; P=dict(yaw=0.,hip=(0,-.85,-1.90),hipr=(-.72,0,0),chest=(.14,.05,.04),head=(.42,.16,.12),footl=(-.62,-5.1,1.42,-.35,-.24),footr=(.50,-5.3,1.42,-.35,.26),kneel=(-.35,-.3,1.),kneer=(.35,-.3,1.),handl=(-1.75,-.55,-1.85),elbl=(-.9,.3,-.5),mainl='relax',handr=(1.55,-.55,-1.95),elbr=(.9,.3,-.5),mainr='relax')
    met('yanis',P,'blase',CX,4.4); return dict(cam=(CX,-16.5,7.4),to=(CX,3.,7.0),lens=33,trait=.40)
def k_crampons():
    s.lights((BX,0,3),(0,1),.62); s.key.data.size=4; s.key.data.color=(1,.95,.88); s.r1.data.color=(1,.6,.3); s.r2.data.color=(.6,.5,1.); return dict(cam=(BX-.6,-10.6,6.9),to=(BX+.05,.2,3.1),lens=33,trait=.5,petit=0.,clarte=0)
def k_choc():
    """Kévin vient de recevoir le lien : grillé"""
    lampe(CX,0,8,feux=True); P=dict(DEB,yaw=.02,chest=(-.08,.0,0),head=(-.05,.02,0),footl=(-.72,.06,0,0,-.30),footr=(.70,-.15,0,0,.30),handr=(1.15,-1.15,-.35),elbr=(.9,.2,-.8),mainr='ouverte',handdr=(.25,-.35,1.),handxr=(0,-1,-.2),handl=(-1.05,-.55,-2.35),elbl=(-1,.6,-.1),handdl=(-.08,.52,-.85),mainl='poing')
    met('kevin',P,'surprise',CX-.1,-.5); return dict(cam=(CX+.2,-15.8,9.2),to=(CX+.2,-.5,9.2),lens=33,trait=.46,petit=.15)
def k_fin():
    """couverture : Kévin en grand, sûr de lui, le doigt levé, feux d'artifice derrière"""
    lampe(CX,0,8,feux=True); P=dict(DEB,yaw=-.10,chest=(-.06,.05,.05),head=(-.03,-.08,.06),footl=(-.72,.06,0,0,-.30),footr=(.70,-.15,0,0,.30),handr=(.30,-1.35,-.55),elbr=(1,.4,-.8),mainr='relax',handdr=(-.75,.10,.25),handxr=(0,.9,-.3),handl=(-1.05,-.55,-2.35),elbl=(-1,.6,-.1),handdl=(-.08,.52,-.85),mainl='poing')
    met('kevin',P,'content',CX-.1,-.5); return dict(cam=(CX,-16.8,8.4),to=(CX,-.5,8.7),lens=33,trait=.44,petit=.15)
def c_maillot():
    s.lights((PX+13.4,4,10),(0,1),.75); s.key.data.size=5; s.key.data.color=(1,.94,.84); s.r1.data.color=(1,.7,.38); s.r2.data.color=(.55,.62,1.); FEUX.hide_render=True; POUF.hide_render=True; MAI_(False); return dict(cam=(PX+13.4,-10.4,10.2),to=(PX+13.5,7.,11.3),lens=32,trait=.5,petit=0.,clarte=0)
