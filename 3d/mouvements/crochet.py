"""CROCHET EXTÉRIEUR + ACCÉLÉRATION : appui gauche écarté, l'extérieur du pied droit pousse le ballon à droite, puis sprint. Validé le 22/12.
Se place à la suite de passement. Images clés : 1 touche du crochet ; 4 et 7 touches du sprint."""
from . import ap,A
def clip(expression='effort'):
    F,G=26.25,1.02; T=24.; q=lambda on,off,f,g,cap=0.,vol=None,**k:ap(round(on-T,3),round(off-T,3),f-F,g-G,cap,**dict(k,**(dict(vol=[(round(t-T,3),a-F,b-G,z,p,c) for t,a,b,z,p,c in vol]) if vol else {})))
    k=lambda K:[(round(t-T,3),v) for t,v in K]
    return dict(
     appuis={-1:[q(25.8,27.8,28.2,-1.40,-.55,att=0.,vol=[(23.6,24.75,-.45,.80,.60,.15),(25.,25.72,.60,.20,.12,.50)]),q(31.7,33.6,38.3,-4.75,-.05,ampl=1.15),q(37.7,39.5,50.2,-4.9,ampl=1.15)],
             1:[q(28.6,30.4,32.9,-3.0,-.32,ampl=1.1),q(34.7,36.6,44.1,-4.25,ampl=1.15),q(40.7,42.,56,-4.3)]},
     pistes=dict(pf=[(t,v-F) for t,v in k([(25,27.2),(25.8,28.05),(28.6,31.6),(31.7,36.8),(34.7,42.6),(37.7,48.6),(42,57)])],pg=[(t,v-G) for t,v in k([(25,.20),(25.8,-.38),(28.6,-2.6),(31.7,-4.2),(34.7,-4.6),(42,-4.6)])],
      cap=k([(25,-.30),(27,-.60),(30,-.28),(33,-.04),(36,0)]),dz=k([(24,-.55),(26,-.15),(29,0)]),calme=k([(26,0)]),buste=k([(24,.52),(26.2,.86),(30,.72),(36,.62)]),cote=k([(25,-.22),(27,-.27),(30,-.06),(33,0)]),torsion=k([(25,-.22),(28,0)]),
      regard=k([(24.4,0),(26,-.25),(29,0)]),menton=k([(25,.20),(27,.10),(31,.05)]),yeux=k([(24.4,(-.7,-.4)),(28,(-.1,-.1)),(36,(0,0))]),course=k([(26,1)]),librel=k([(25.6,0)]),librer=k([(25.6,0)]),mainl=k([(24,A(-1.35,.1,-2.0))]),mainr=k([(24,A(1.0,-1.1,-1.7))]),
      genoul=k([(23.8,A(.20,-1,.1)),(25,A(.05,-1,.1)),(26.5,A(-.16,-1,.1))]),genour=k([(25,A(.35,-1,.1)),(27,A(.16,-1,.1))])),
     visage=k([(24.2,expression)]),mains=k([(24.8,'relax')]),touches=[dict(t=1.,pied=-1,dir=(.60,-.80),frein=.25),dict(t=4.,pied=1,dir=(1,0),g=-2.95-G,frein=.15),dict(t=7.,pied=-1,dir=(1,0),g=-4.65-G,frein=.2)],sortie=(12.,43.8-F,-4.6-G))
