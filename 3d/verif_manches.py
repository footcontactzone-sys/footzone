"""Contrôle des manches longues : le bout de la manche doit toujours rester collé au poignet, à chaque dessin.
python3 verif_manches.py [cle …]     (mehdi, karim, kevin par défaut ; à lancer avant tout rendu où un perso en sweat ou en veste plie les bras ou tourne le buste)
Repère : 0,17 = parfait ; au-dessus de 0,30, l'avant-bras commence à se décoller de la main."""
import sys,os; ICI0=os.path.dirname(os.path.abspath(__file__)); CL=sys.argv[1:] or ['mehdi','karim','kevin']; os.chdir(ICI0+'/persos/groupe2'); sys.path[:0]=[ICI0+'/persos/groupe2',ICI0+'/persos',ICI0]; sys.argv=['x']
from voir2 import *; from mouvement import *; from mouvements import enchainer,course,trot
def ecart(P):
    """(gauche, droite) : distance entre le bout de la manche et le poignet"""
    q=next(q for q in P.skinned if q['o'].name.split('.')[0]==P.n+'top'); V=B.getv(q['o']).reshape(-1,3); r=[]
    for sd in(-1,1): t=q['tissu_'][3][sd]; a=q['tissu_'][2][sd]; F=np.array(P.B['fore',sd]); W=np.array(P.J['w',sd]); m=(a>.9)&(t>3.)&(t<3.4); r.append(float(np.linalg.norm(V[m].mean(0)-F[:3,:3]@W-F[:3,3])))
    return r
if __name__=='__main__':
    s=scene(6)
    for i,c in enumerate(CL):
        P=perso(c,i+1)
        for nom,cl in(('sprint',course.sprint(8,expression='neutre',balle=False)),('trot',trot.clip(8))):
            a=Acteur(P,(0.,20.),enchainer([cl])); L=[]
            for k in range(24): P.pose(a.P(1.+k)); L+=ecart(P)
            print('%-8s %-7s pire écart %.2f  %s'%(c,nom,max(L),'OK' if max(L)<.30 else 'A CORRIGER'),flush=True)
