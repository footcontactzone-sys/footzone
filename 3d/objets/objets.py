"""Objets du lot 1 : python3 objets.py main|seul|dos|ballon|bras SORTIE.jpg [div]
main : smartphone tenu à une main (vraie capture) ; seul : posé sur le banc ; ballon : au sol ; bras : ballon sous le bras"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.dirname(os.path.abspath(__file__))+'/../decors']
from outils import *; import chemin; from telephone import *; import telephone as TL
def rot(*e): return np.array(Matrix.Rotation(e[2],4,'Z')@Matrix.Rotation(e[0],4,'X')@Matrix.Rotation(e[1],4,'Y'))
def place(x,y,z,r=None,k=1.): M=np.eye(4) if r is None else r.copy(); M[:3,:3]*=k; M[:3,3]=(x,y,z); return M
if __name__=='__main__':
    quoi,out=sys.argv[1:3]; div=int(sys.argv[3]) if len(sys.argv)>3 else 2; s=scene(24)
    if quoi in('main','seul','dos'):
        rue(s); t=Telephone(B); s.ball((0,-900,0)); C=A(0,-26,8.2)
        if quoi=='main': t.main(); r=rot(-.05,.03,.05); f=2.12; dx,dz=0.02,-.14
        elif quoi=='seul': r=rot(-.10,-.10,.42); f=2.35; dx,dz=0.,0.
        else: r=rot(-.06,.10,np.pi-.45); f=2.35; dx,dz=0.,0.
        t.poser(place(*C,r)); d=.96/2/np.tan(np.arctan(12/40))/.62*.62
        for nom,l,to,e,c,z in(('k',(-1.6,-2.2,1.6),(0,0,0),70,(1,.93,.82),1.6),('v',(1.9,1.0,.5),(0,0,0),60,(.12,1,.55),1.),('r',(-1.9,1.1,.2),(0,0,0),46,(1,.12,.62),1.)): o=env.light('obj'+nom,tuple(C+A(*l)),tuple(C+A(*to)),e,c,z); o.visible_camera=False; o.visible_glossy=False
        s.lights((0,-26,8),(0,1),.0); im=rendre(s,out,(C[0]+dx,C[1]-f,C[2]+dz),(C[0]+dx,C[1],C[2]+dz),40,seuils={1:.085},focus=9.,petit=1.,tels=(t,),halos=[((x,y,17.8),6,.5,'#ffd98a') for x,y in((-24,66),(22,66))],div=div)
    elif quoi=='ballon':
        rue(s); s.ball((0,-30,.64),(.5,0,.4)); s.lights((0,-30,1),(0,1),.45); rendre(s,out,(-1.2,-37.4,2.0),(0.,-30,1.15),44,focus=9,petit=1.,div=div,halos=[((x,y,17.8),6,.5,'#ffd98a') for x,y in((-24,66),(22,66))])
    else:
        rue(s); p=perso('karim'); P=dict(p.c.get('pose0',{}),loc=(0,-26,0),yaw=-.42,chest=(-.02,.04,.05),head=(0,.16,.03),handl=(-.58,-.12,-3.08),footl=(-.60,.06,0,0,-.22),footr=(.62,.06,0,0,.22),face=p.expr('content'),**chemin.BRAS_BALLON); p.pose(P); chemin.ballon_sous_le_bras(p,s,P); s.lights((0,-26,7),(0,1),.8); k=p.k; rendre(s,out,(.65,-26-19.5*k,7.0*k),(.60,-26,6.35*k),50,seuils={1:encre('karim')},focus=17,petit=.6,div=div)
