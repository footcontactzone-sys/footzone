# « 1 degré », plans ANIMÉS (1/01, 13 h : « go » de Kilyan pour 2, 5 et 7). City : a_gardien, a_fin. 24 dessins par seconde, caméra fixe. À charger après plans_b7.py, plans_couv.py, plans_b7b.py
import parle
if 'V7_' not in globals(): V7_={}
def voix7(k,a,b,t0):
    """la voix du gardien, de a à b dans blinde-7-toutes.mp3 ; le plan commence à la seconde t0 du son"""
    if k not in V7_: V7_[k]=parle.Voix(ICI_S+'/../blinde7/voix/blinde-7-toutes.mp3',mots=json.load(open(ICI_S+'/../blinde7/voix/mots.json')),a=a,b=b,debut=a-t0); print('VOIX',k,V7_[k].controle(),flush=True)
    return V7_[k]
def frisson(t,f=6.3,ph=0.):
    """tremblement de froid : petit, rapide, jamais régulier, par vagues"""
    return math.sin(2*math.pi*f*t+ph)*(.55+.45*math.sin(2*math.pi*.61*t+ph*1.7))*.72+.28*math.sin(2*math.pi*f*1.37*t+ph*2.3)
def plus(a,b): return tuple(float(x)+float(y) for x,y in zip(a,b))
def a_gardien():
    """6,15 à 9,25 s : « Je plonge pas, moi. Si je tombe, je casse. » : il grelotte, fait non de la tête, puis regarde ses gants et nous"""
    enseigne(0); cage(0); p=P_('sofiane',**froid.SOFIANE); X0,Y0=.0,49.
    if isinstance(p,Faux): return dict(cam=(X0+.1,Y0-13.,9.3),to=(X0+.1,Y0,8.75),lens=29,lumiere=LUD)
    V=voix7('gardien',6.25,9.25,6.15); f=frisson(T_); f2=frisson(T_,5.7,1.9); non=bat(.20,1.05,2.3)
    hd=tj((.0,.02,.06),(.05,.40,(-.04,.0,.02)),(1.25,1.60,(.10,.05,-.06)),(1.95,2.35,(-.03,-.06,.08))); P=dict(DEB,yaw=.10,chest=plus((.14,.0,-.03),(.010*f,.007*f2,.014*f2)),epaules=.34+.045*f+tj(0.,(1.9,2.25,.10),(2.6,2.95,.0)),regard=tj((0.,-.02),(1.25,1.45,(.05,-.55)),(1.90,2.05,(0.,.0))),**SERRE)
    P['head']=plus(hd,(.012*f,.010*f2,.15*non+.010*f2)); fr=.07*math.sin(2*math.pi*1.55*T_); P['handr']=plus(P['handr'],(fr,.0,.018*f)); P['handl']=plus(P['handl'],(-fr,.0,.018*f2))
    from persos import melange; e=expr('sofiane',p,PARLE); u=doux((T_-1.80)/.30); e=melange(e,expr('sofiane',p,dict(PARLE,es=1.10,lu=-.04,bi=.15,ba=-.38)),u) if u>0 else e
    g=P.pop('regard'); d=V.parle(T_,dict(e),21,.8,fort=((8.69-6.15,9.06-6.15,1.25),)); P=parle.pose(P,d); q=P.pop('face'); q['gx']=q.get('gx',0.)+g[0]; q['gz']=q.get('gz',0.)+g[1]
    if q.get('mo',0.)<.04: q.update(mo=max(q.get('mo',0.),.034+.012*abs(f)),teeth=2,grin=.30,lie=0.)          # entre les mots : il claque des dents
    p=met('sofiane',P,q,X0,Y0); soigne('sofiane'); lum(X0,Y0-1,9,.9); lumiere_froide(); visage(X0,Y0-1.2,9.2,KV_); return dict(cam=(X0+.1,Y0-13.,9.3),to=(X0+.1,Y0,8.75),lens=29,trait=.5,trames=1.,grain=.8,petit=.2,bouge=['sofiane'],lumiere=LUD,glace=glace_sofiane(p))
def a_fin():
    """25,62 à 29,62 s : en boule, il grelotte pendant « Footzone point app » (bouche fermée), lève la tête : « Fermez la cage, y'a un courant d'air. », puis il tient la pose (couverture)"""
    enseigne(0); cage(1); X0,Y0=CX_-.1,51.6; p=P_('sofiane',**froid.SOFIANE); cam=dict(cam=(CX_,Y0-26.,9.8),to=(CX_,Y0,6.3),lens=33,lumiere=LUD)
    if isinstance(p,Faux): return cam
    V=voix7('fin',26.98,29.1,25.62); calme=1-.75*float(doux((T_-3.45)/.35)); f=frisson(T_,6.1,.7)*calme; f2=frisson(T_,5.6,2.4)*calme; P=dict(BOULE); P['chest']=plus(tj(P['chest'],(.05,.50,(.84,.0,.02)),(1.05,1.42,P['chest'])),(.010*f,.008*f2,.012*f2)); P['head']=plus(tj(P['head'],(.05,.50,(-.36,-.04,-.05)),(1.05,1.42,(-.68,.05,.06)),(2.25,2.60,(-.64,.0,-.06)),(3.15,3.50,P['head'])),(.012*f,.010*f2,.012*f2)); P['epaules']=.30+.040*f
    from persos import melange; e=expr('sofiane',p,PARLE); g=tj((0.,-.25),(1.05,1.25,(0.,.05)))
    d=V.parle(T_,dict(e),33,.7); P=parle.pose(P,d); q=P.pop('face'); q['gx']=q.get('gx',0.)+g[0]; q['gz']=q.get('gz',0.)+g[1]
    if T_>3.2: q['clin']=0.; q['gx']=q['gz']=0.          # jamais d'yeux fermés sur la dernière image
    if q.get('mo',0.)<.04 and (T_<1.2 or T_>3.3): q.update(mo=.0 if T_<1.2 else .040,teeth=1 if T_<1.2 else 2,lie=.7 if T_<1.2 else 0.)          # Mehdi parle : bouche fermée ; à la fin : dents serrées
    p=met('sofiane',P,q,X0,Y0); soigne('sofiane'); lum(X0,Y0-4,8,.9); lumiere_froide(); visage(X0,Y0-1.4,4.3,KV_)
    return dict(cam,ombres_sol=ombres([(X0,Y0+.3,2.7,2.0,0.),(X0,Y0-1.3,1.9,1.3,0.)]+ombres_debout('sofiane',1.45)),trait=.36,trames=.8,bouge=['sofiane'],glace=glace_sofiane(p))
