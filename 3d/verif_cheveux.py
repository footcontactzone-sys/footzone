"""CHEVEUX, casquette, voile : rien ne doit rebondir. OBLIGATOIRE pour chaque nouveau perso.
python3 verif_cheveux.py [cle …]     (tous les persos à visage fait par défaut)
On mesure, dans le repère de la tête et en centimètres, de combien chaque pièce bouge pendant la marche, le trot et le sprint.
Racines : 0,1 cm au plus. Coiffures courtes, casquette, voile : 0,4 cm au plus en sprint, 0 en marche. Longueurs : 6 cm au plus, sans rebond de haut en bas (2 cm au plus)."""
import sys,os; ICI0=os.path.dirname(os.path.abspath(__file__)); CL=sys.argv[1:] or ['mehdi','rayan','ancien','yanis','ines','karim','theo','enzo','kevin','lucas','moussa','jordan','sofiane','samira','aminata','ibrahim','nassim']; os.chdir(ICI0+'/persos/groupe3'); sys.path[:0]=[ICI0+'/persos/groupe3',ICI0+'/persos/groupe2',ICI0+'/persos',ICI0]; sys.argv=['x']
from voir3 import *; from mouvement import *; from mouvements import enchainer,course,trot,marche_ballon
CM=180/10.2
def pieces(p): return [o for o in p.face.parts if (o.pass_index%10 in(2,5,7) or any(o.name.split('.')[0].endswith(k) for k in p.c.get('longueurs',()))) and not any(k in o.name for k in('cil','sourc','brow','paup'))]
def mesure(p,P,T,lag):
    ref={o.name:B.getv(o).astype(float) for o in pieces(p)}; X={n:[] for n in ref}; g=0.
    for t in T:
        p.pose(dict(P(t),lag=lag.get(t,{}))); g=max(g,float(np.linalg.norm(lag.get(t,{}).get('cheveux',[0]))))
        for o in pieces(p): X[o.name].append(B.getv(o).astype(float))
    k=CM*float(np.linalg.norm(np.array(p.HD)[:3,0])); R=[]
    for n,L in X.items():
        L=np.array(L); m=L.mean(0); e=(L-m)*k; d=np.linalg.norm(e,axis=2).max(0); v=np.abs(e[...,2]).max(0); r=np.linalg.norm((m-A(0,.06,.12))/A(1.,1.06,1.05),axis=1); rc=p.c.get('racine'); haut=m[:,2]>.35 if rc is None else np.linalg.norm(m-A(*rc[0]),axis=1)<rc[1][0]*.95; R.append((n,float(d.max()),float(v.max()),float(d[haut].max()) if haut.any() else 0.))
    return R,g
if __name__=='__main__':
    s=scene(4)
    for c in CL:
        p=perso(c); lo=tuple(p.c.get('longueurs',()))
        for nom in('marche','trot','sprint'):
            a=marche_ballon.acteur()(p,(0,14,0)) if nom=='marche' else Acteur(p,(0.,20.),enchainer([trot.clip(8) if nom=='trot' else course.sprint(8,expression='neutre',balle=False)])); T=[1.+i for i in range(12)]; lag=a.simule(-3.,13.5,T); R,g=mesure(p,a.P,T,lag); lg=[r for r in R if any(r[0].split('.')[0].endswith(k) for k in lo)]; co=[r for r in R if r not in lg]
            mc=max([r[1] for r in co]+[0.]); ml=max([r[1] for r in lg]+[0.]); vl=max([r[2] for r in lg]+[0.]); ra=max([r[3] for r in lg]+[0.]); ok=mc<=(.4 if nom=='sprint' else .1) and ml<=6 and vl<=2 and ra<=.1
            print('%-8s %-7s fixe %.2f cm   longueurs %.1f cm (haut-bas %.1f, racines %.2f)   %s   [lag %.3f]'%(c,nom,mc,ml,vl,ra,'OK' if ok else 'A CORRIGER',g),flush=True)
        for o in p.tout(): o.hide_render=True
