import sys,os; D3='/home/claude/footzone/3d'; sys.path[:0]=[D3+'/persos/groupe2',D3+'/persos/filles',D3]; os.chdir(D3+'/persos/groupe2')
from voir2 import *; from mouvements.geste import Geste; from mouvements import marche_ballon
s=scene(4); p=perso('mehdi'); g=Geste(p,marche_ballon.clip(),loc=(0,14,0)).simule(range(18))
for i in range(0,18,3): print(i,{k:np.round(v,2).tolist() for k,v in g.lag[float(i)].items() if k in('cord','capuche','ourlet')})
