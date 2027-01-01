import sys,os; D3='/tmp/studio/3d'; sys.argv=['x']; exec(open(D3+'/planche_mains.py').read().split("if __name__")[0].replace('os.path.abspath(__file__)',"'%s/planche_mains.py'"%D3)); import importlib; sys.path.insert(0,D3+'/persos/groupe4')
s=scene(6); L=[]
for c in ('samira','aminata','ines'):
    try:
        p=perso(c); st=style3(c)
        try: S=dict(importlib.import_module(c).SITU)
        except Exception: S=dict(PEND,**(dict(mainl='poing',handl=(-.70,-.25,-3.0)) if c=='theo' else dict(handl=(-.05,-.34,-1.95),elbl=(-1,.6,-.1),mainl='poing',handdl=(.3,-.6,-.5),handxl=(0,-1,-.4))))
        P=attrape(p,S); im=rendre(s,p,st,c,P,lambda k:(0,-17*k,7.0*k),lambda k:(0,0,6.2*k),44,17,540,760,petit=.5); cv2.imwrite('/tmp/rv/si_%s.png'%c,im); print(c,'ok',flush=True)
    except BaseException as e: print(c,'ERREUR',repr(e)[:200],flush=True)
    try: [setattr(o,'hide_render',True) for o in p.tout()]
    except Exception: pass
print('FIN',flush=True)
