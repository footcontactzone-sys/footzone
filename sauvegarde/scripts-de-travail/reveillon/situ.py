import sys,os,re; D3='/tmp/studio/3d'; sys.argv=['x']; t=open(D3+'/planche_mains.py').read().split("if __name__")[0].replace('os.path.abspath(__file__)',"'%s/planche_mains.py'"%D3); exec(t); import importlib
s=scene(6); L=[]
for c in ('moussa','enzo','jordan','lucas','nassim','aminata','tonton'):
    try:
        if c=='tonton': import garcons as GAR; continue
        p=perso(c); st=style3(c); M=importlib.import_module(c); P=attrape(p,dict(getattr(M,'SITU',PEND))); y=P.get('yaw',0.); r=[rendre(s,p,st,c,P,lambda k:(0,-17*k,7.0*k),lambda k:(0,0,6.6*k),46,17,560,700,petit=.5),rendre(s,p,st,c,dict(PEND,yaw=-.35),lambda k:(0,-17*k,7.0*k),lambda k:(0,0,6.6*k),46,17,560,700,petit=.5)]
        L.append(np.vstack(r)); cv2.imwrite('/tmp/rv/M5.jpg',np.hstack(L),[1,92]); print(c,flush=True); [setattr(o,'hide_render',True) for o in p.tout()]
    except Exception as e: print(c,'ERREUR',repr(e)[:200],flush=True)
print('FIN',flush=True)
