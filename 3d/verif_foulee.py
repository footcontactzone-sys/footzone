"""Contrôle d'une foulée : pieds qui glissent, genoux, coudes, haut-bas de la tête, temps de vol.   python3 verif_foulee.py [cle …] (tous les persos par défaut ; ANCIEN=1 pour comparer à l'ancien trot)"""
import sys,os; ICI0=os.path.dirname(os.path.abspath(__file__)); CL=sys.argv[1:] or ['mehdi','rayan','ancien','yanis','ines','karim','theo','enzo','kevin','lucas','moussa','jordan','sofiane','samira','aminata','ibrahim','nassim']; os.chdir(ICI0+'/persos/groupe3'); sys.path[:0]=[ICI0+'/persos/groupe3',ICI0+'/persos/groupe2',ICI0+'/persos',ICI0]; sys.argv=['x']
from voir3 import *; from mouvement import *; from mouvements import enchainer,trot
CM=180/10.2; deg=np.degrees
def ang(a,b,c): return 180-deg(np.arccos(np.clip(unit(a-b)@unit(c-b),-1,1)))
def analyse(p,nom,clip):
    a=Acteur(p,(0.,20.),enchainer([clip])); kx=getattr(p,'k',1.)*p.c.get('gabarit',(1,1))[0]; P0=a.P; O=np.array([0.,20.,0.]); a.P=lambda t:(lambda q:dict(q,loc=tuple(O+(np.array(q['loc'])-O)*kx)))(P0(t)); R=[]; gl=0.; prev={}
    for t in np.arange(8.,16.,.25):
        P=a.P(t); p.pose(P,False); B=p.B; J=p.J; w=lambda b,q:np.array(B[b]@Vector(q)); S0=(w('chest',J['s',1])+w('chest',J['s',-1]))/2-w('pelvis',(0,.02,5.58)); d=dict(torse=deg(np.arctan2(-S0[1],S0[2])),t=t,tete=np.array(p.HD)[2,3])
        for sd in(-1,1):
            H,K,C=w('pelvis',J['h',sd]),p.world['k',sd],p.world['a',sd]; d['g%d'%sd]=ang(np.array(p.world['h',sd]),np.array(K),np.array(C)); tq=np.array(K)-np.array(p.world['h',sd]); d['cu%d'%sd]=deg(np.arctan2(-tq[1],-tq[2])); S,E,W=w(('up',sd),J['s',sd]),w(('up',sd),J['e',sd]),w(('fore',sd),J['w',sd]); d['c%d'%sd]=ang(S,E,W); Ci=np.linalg.inv(np.array(B['chest'])); d['ey%d'%sd]=(Ci@np.r_[E,1])[1]; m=Ci@np.r_[W,1]; d['my%d'%sd],d['mz%d'%sd],d['mx%d'%sd]=m[1],m[2],m[0]*sd; ap=a.pied(sd,t)[3]; d['s%d'%sd]=ap; pts=points_pied(p,sd,P); i=pts[:,2].argsort()[:12]; d['z%d'%sd]=pts[:,2].min()
            if ap:
                k_=(sd,[x['on'] for x in a.ap[sd] if x['on']<=t<=x['off']][0]); base=pts
                if k_ in prev: bas=(prev[k_][:,2]<.05)&(pts[:,2]<.05); gl=max(gl,float(np.linalg.norm((pts-prev[k_])[bas][:,:2],axis=1).max()) if bas.any() else 0.)
                prev[k_]=pts
        R.append(d)
    f=lambda k:np.array([d[k] for d in R]); s_=f('s1'); vol=(f('s1')+f('s-1')==0).mean(); ap=s_>0
    fin=[d['g1'] for d,n in zip(R,R[1:]) if d['s1'] and not n['s1']]
    print('%-8s glisse %.1f mm | tête haut-bas %.1f cm | genou à la poussée %s° (0=tendu), plié max en l\'air %.0f° | coude %.0f à %.0f° | coude %.0f cm derrière / %.0f devant | main y %.2f..%.2f z %.2f..%.2f x %.2f..%.2f | torse %.0f à %.0f° | cuisse levée %.0f° | vol %.0f %% | sous le sol %.1f mm'%(nom,gl*CM*10,np.ptp(f('tete'))*CM,[round(x) for x in fin],f('g1').max(),f('c1').min(),f('c1').max(),f('ey1').max()*CM,-f('ey1').min()*CM,f('my1').min(),f('my1').max(),f('mz1').min(),f('mz1').max(),f('mx1').min(),f('mx1').max(),f('torse').min(),f('torse').max(),f('cu1').max(),vol*100,min(f('z1').min(),0)*CM*10),flush=True); return R
if __name__=='__main__':
    s=scene(4)
    for c in CL:
        p=perso(c)
        if os.environ.get('ANCIEN'): analyse(p,c+' av.',trot.ancien(8))
        analyse(p,c,trot.clip(8)); [setattr(o,'hide_render',True) for o in p.tout()]
