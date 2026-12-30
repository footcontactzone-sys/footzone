# ESSAI « il parle » (30/12) : 4 s en gros plan. Lancé par semaine1/anim.py avec {"plan":"p_parle","tout24":1,"plus":["…/3d/scenes/parle_essai.py"]}
import parle
PV=json.load(open('/tmp/parle_voix.json')) if os.path.exists('/tmp/parle_voix.json') else {}          # son, texte ou mots, qui parle
VX=parle.Voix(PV['son'],texte=PV.get('texte'),mots=PV.get('mots'),a=PV.get('a',0.),b=PV.get('b'),debut=PV.get('debut',.25)); print('VOIX',VX.controle(),flush=True); QUI_=PV.get('qui','mehdi')
def p_parle():
    """l'attaquant (Yanis, le Solo), seul devant le but, en gros plan : « Filmez-moi, filmez-moi, c'est dedans »"""
    enseigne(0) if 'enseigne' in globals() else None
    p=P_(QUI_); k=K_(p)[0]; b=p.expr(dict(__import__('persos').EXPR['content'],mw=.21,cl=.026,cr=.038,grin=0,nas=0,bl=.02,br=.05,lu=.10,ll=.08)); d=VX.parle(T_,b,14); P=parle.pose(dict(yaw=.24,chest=(.05,0,0),head=(-.03,-.16,.05),footl=(-.55,.05,0,0,-.2),footr=(.55,-.1,0,0,.2)),d); f=P.pop('face'); f['gx']+=-.06
    met3(QUI_,P,f,0.,0.,L=None,R=None,ph=.1); h=9.25*k; lum(0,0,h-1.); return dict(cam=(.25,-15.5,h+.10),to=(.02,0.,h-.14),lens=104,trait=.42,scene='jour',focus=15.5,petit=.4,bouge=[QUI_])
