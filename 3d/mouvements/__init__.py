"""Bibliothèque de mouvements FootZone 3D. Chaque fichier = un mouvement, utilisable par n'importe quel perso.
from mouvements import course, touches, passement, crochet, feinte_ratee, enchainer
plan = enchainer([course.clip(3), passement.clip(), crochet.clip()], poids=1.)   ->   Acteur(perso, origine, plan)

Un clip est écrit dans son propre repère : temps 0 = début (en images à 12/s), f = devant, g = à gauche, 1,80 m = 10,2 unités.
  appuis : {-1: pied droit, 1: pied gauche} -> liste de dict(on, off, f, g, cap, vol...)      pistes : courbes par points clés
  sortie : (t, f, g) où le mouvement suivant s'enchaîne                                       touches : contacts pied-ballon (voir touches.py)
Options : miroir(clip) pour le faire de l'autre côté ; enchainer(..., cap=pi) pour courir dans l'autre sens."""
import copy,math,numpy as np
A=lambda *a:np.array(a,float)
def ap(on,off,f,g,cap=0.,**k): return dict(on=on,off=off,f=f,g=g,cap=cap,**k)
OPP={'mainl':'mainr','mainr':'mainl','librel':'librer','librer':'librel','genoul':'genour','genour':'genoul'}; SIGNE=('pg','cap','cote','torsion','regard','hanche')
def miroir(c):
    """même mouvement, de l'autre pied"""
    c=copy.deepcopy(c); q={}
    for sd,L in c['appuis'].items():
        for a in L: a['g']*=-1; a['cap']*=-1; a.update({'vol':[(t,f,-g,z,p,-k) for t,f,g,z,p,k in a['vol']]} if a.get('vol') else {})
        q[-sd]=L
    c['appuis']=q; P={}
    for k,K in c['pistes'].items():
        n=OPP.get(k,k); P[n]=[(t,-v) for t,v in K] if k in SIGNE else [(t,(-v[0],v[1])) for t,v in K] if k=='yeux' else [(t,v*A(-1,1,1)) for t,v in K] if k[:4]=='main' or k[:5]=='genou' else K
    c['pistes']=P; c['touches']=[dict(q,pied=-q['pied'],dir=(q['dir'][0],-q['dir'][1]),g=-q['g'] if q.get('g') is not None else None) for q in c.get('touches',[])]; t,f,g=c['sortie']; c['sortie']=(t,f,-g); return c
def placer(c,t0=0.,f0=0.,g0=0.,cap=0.):
    """clip -> repère du terrain"""
    c=copy.deepcopy(c); cs,sn=round(math.cos(cap),12),round(math.sin(cap),12); X=lambda f,g:(f0+f*cs-g*sn,g0+f*sn+g*cs)
    for L in c['appuis'].values():
        for a in L:
            a['f'],a['g']=X(a['f'],a['g']); a['cap']+=cap; a['on']+=t0; a['off']+=t0
            if a.get('vol'): a['vol']=[(t+t0,*X(f,g),z,p,k+cap) for t,f,g,z,p,k in a['vol']]
    P={k:[(t+t0,v) for t,v in K] for k,K in c['pistes'].items() if k not in('pf','pg')}; from scipy.interpolate import PchipInterpolator as I
    F,G=c['pistes']['pf'],c['pistes']['pg']
    if abs(sn)<1e-9: P['pf']=[(t+t0,f0+v*cs) for t,v in F]; P['pg']=[(t+t0,g0+v*cs) for t,v in G]
    else:
        T=sorted({t for t,_ in F}|{t for t,_ in G}); e=lambda K,t:float(np.interp(t,[k[0] for k in K],[k[1] for k in K])) if len(K)<2 else float(I([k[0] for k in K],[k[1] for k in K])(min(max(t,K[0][0]),K[-1][0]))); Q=[(t,*X(e(F,t),e(G,t))) for t in T]; P['pf']=[(t+t0,f) for t,f,_ in Q]; P['pg']=[(t+t0,g) for t,_,g in Q]
    P['cap']=[(t,v+cap) for t,v in P.get('cap',[(t0,0.)])]; c['pistes']=P
    c['visage']=[(t+t0,*r) for t,*r in c['visage']]; c['mains']=[(t+t0,m) for t,m in c['mains']]
    c['touches']=[dict(q,t=q['t']+t0,dir=(q['dir'][0]*cs-q['dir'][1]*sn,q['dir'][0]*sn+q['dir'][1]*cs),g=(g0+q['g']*cs if abs(sn)<1e-9 else None) if q.get('g') is not None else None) for q in c.get('touches',[])]; t,f,g=c['sortie']; c['sortie']=(t+t0,*X(f,g)); return c
def enchainer(clips,poids=None,H0=None,t0=0.,f0=0.,g0=0.,cap=0.):
    """colle les clips bout à bout -> plan pour Acteur"""
    from persos import EXPR
    R=dict(appuis={-1:[],1:[]},pistes={},visage=[],touches=[],libre=dict(mainl=1,mainr=1)); M=[]
    for c in clips:
        c=placer(c,t0,f0,g0,cap); t0,f0,g0=c['sortie']; [R['appuis'][s].extend(c['appuis'].get(s,[])) for s in(-1,1)]; R['touches']+=c['touches']; M+=c['mains']; R['visage']+=[(t,EXPR[e] if isinstance(e,str) else e) for t,e in c['visage']]
        for k,K in c['pistes'].items(): L=R['pistes'].setdefault(k,[]); L[:]=[q for q in L if q[0]<K[0][0]-1e-9]+K
    for s in(-1,1): R['appuis'][s].sort(key=lambda a:a['on'])
    for n in('mainl','mainr'):
        if n not in R['pistes']: R['libre'].pop(n)
    a=clips[0]; R.update({k:a[k] for k in('tissus','ecartement','tendu') if k in a}); R['bras']=a.get('bras'); R['lourd']=a.get('poids',1.) if poids is None else poids; R['H0']=a.get('H0',-.30) if H0 is None else H0; M.sort(key=lambda q:q[0]); R['mains']=lambda t,M=M:next((m for x,m in reversed(M) if t>x),M[0][1]); return R
