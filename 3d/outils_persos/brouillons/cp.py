import sys,os; os.environ['DOS']='/tmp/trait/'; sys.path.insert(0,'/home/claude/footzone/3d'); sys.argv=['x','y']; import essai_encrage as X; X.CLES=('mehdi','aminata'); X.styles(); import numpy as np
np.savez(os.environ['TAG'],*[X.une(c,p,'moyen')[0] for c in X.CLES for p in('gros','loin')])
