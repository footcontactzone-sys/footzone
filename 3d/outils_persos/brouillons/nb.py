import sys,os; I='/home/claude/footzone/3d/persos/groupe4'; sys.path[:0]=[I,I+'/../groupe3',I+'/../groupe2',I+'/../filles',I+'/../../decors',I+'/../..']; os.chdir(I)
from voir3 import *; import verif_croise as VC,itertools
s=scene(1); p=perso('nassim'); k=p.k; print('k',k)
b=dict(handl=(-.58,-.12,-3.08),footl=(-.62,.06,0,0,-.22),footr=(.62,.06,0,0,.22))
for hx,hy,hz,ex,ey in itertools.product((1.25,1.5),(-.45,-.15),(-2.3,-2.6),(.95,),(.75,.3)):
    P={**b,'handr':(hx,hy,hz),'elbr':(ex,ey,-.1),'mainr':'relax','handdr':(-.72,-.10,-.52),'handxr':(-.30,.42,.80),'yaw':0,'loc':(0,0,0),'face':p.expr('neutre')}; p.pose(P); g=VC.capture(p)
    c=VC.cale_ballon(g,(1.35*k,-.12,5.9*k),(1,0,0)); d={n:(.64-np.linalg.norm(v-c,axis=1).min())*17.65 for n,v,f in g['parts']}; L={n:round(e,1) for n,e in d.items() if e>-3}; print((hx,hy,hz,ex,ey),c.round(2),L,flush=True)
