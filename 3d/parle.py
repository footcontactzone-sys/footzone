"""BOUCHE QUI PARLE, commune à tous les persos (30/12). 9 formes de bouche faites avec les réglages existants (mo, mw, jaw, teeth, ol, moue, ovale, fv), calées sur le fichier son.

    import parle
    V=parle.Voix('voix.mp3', texte="Wesh, t'as vu ma passe ?")      # texte conseillé : lèvres fermées pile sur M, B, P et dents sur F, V. Sans texte : Rhubarb seul (moins précis)
    d=V.parle(t, base=p.expr('content'), graine=1)                  # celui qui parle, à la seconde t du son
    d=parle.ecoute(t, base=p.expr('neutre'), graine=2, voix=V)      # celui qui écoute : bouche fermée, il regarde, cligne, hoche un peu
    P['face']=d['face']; tete et torse : parle.pose(P,d)
    V.voix à lancer à la seconde V.debut de la vidéo : les lèvres partent AVANT le son (AVANCE), jamais après.

mots=[["Wesh,",0.0,0.56],…] (temps des mots d'ElevenLabs) rend le calage encore plus sûr."""
import os,sys,json,math,subprocess,hashlib,ctypes,re
import numpy as np
ICI=os.path.dirname(os.path.abspath(__file__)); RHUBARB=os.environ.get('RHUBARB','/opt/rhu/Rhubarb-Lip-Sync-1.13.0-Linux/rhubarb'); SR=16000
AVANCE=.045          # les lèvres sont en place 45 ms avant le son (jamais après)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
# --- les 9 formes ---------------------------------------------------------------------------------------------------
FORMES=dict(
 repos=dict(mo=0.,mw=.190,jaw=0.,teeth=1.,ol=1.2,moue=.00,ovale=0.,fv=0.),
 MBP  =dict(mo=0.,mw=.180,jaw=.02,teeth=1.,ol=1.2,moue=.16,ovale=0.,fv=0.),          # lèvres fermées, un peu serrées
 FV   =dict(mo=.084,mw=.196,jaw=.03,teeth=1.,ol=.42,moue=.05,ovale=0.,fv=1.),         # dents du haut sur la lèvre du bas
 S    =dict(mo=.062,mw=.212,jaw=.05,teeth=1.9,ol=1.05,moue=.00,ovale=0.,fv=0.),       # s, z, t, d : dents presque serrées
 I    =dict(mo=.082,mw=.240,jaw=.08,teeth=1.,ol=1.15,moue=.00,ovale=0.,fv=0.),        # i, é
 E    =dict(mo=.125,mw=.218,jaw=.22,teeth=1.,ol=1.35,moue=.00,ovale=.10,fv=0.),       # è, in, l, n
 A    =dict(mo=.192,mw=.212,jaw=.50,teeth=1.,ol=1.45,moue=.00,ovale=.22,fv=0.),       # a, an
 O    =dict(mo=.140,mw=.142,jaw=.34,teeth=.55,ol=1.25,moue=.45,ovale=.70,fv=0.),      # o, on
 OU   =dict(mo=.066,mw=.110,jaw=.12,teeth=.0,ol=1.1,moue=.80,ovale=.60,fv=0.))        # ou, u, ch, j
CLES=list(FORMES['repos'])
# phonème (espeak, français) -> formes et poids, force de la consigne (1 : obligatoire, moins : la voyelle voisine l'emporte)
PH={}
for q,m,w in (('p b m','MBP',1.),('f v','FV',1.),('s z','S',.8),('t d n ɲ ŋ','S',.45),('l','E',.45),('i j','I',.9),('e','I',.9),('ɛ ɛ̃ œ̃','E',1.),('a ɑ','A',1.),('ɑ̃','A',.95),('o ɔ ɔ̃','O',1.),('u w y ɥ','OU',1.),('ʃ ʒ','OU',.8),('k ɡ g ʁ r x h','',.0)):
    for k in q.split(): PH[k]=({m:1.} if m else {},w)
PH['ɔ']=(dict(O=.75,A=.25),1.); PH['ɑ̃']=(dict(A=.72,O=.28),1.); PH['ə']=(dict(E=.55,OU=.45),.6); PH['ø']=(dict(OU=.60,E=.40),.95); PH['œ']=(dict(E=.60,O=.40),1.)
RH=dict(A='MBP',B='S',C='E',D='A',E='O',F='OU',G='FV',H='E',X='repos')
VOY=set('i e ɛ ɛ̃ œ̃ a ɑ ɑ̃ o ɔ ɔ̃ u y ə ø œ'.split())
# --- son ------------------------------------------------------------------------------------------------------------
def lire(f,a=0.,b=None,sr=SR):
    c=['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(b-a)] if b else [])+['-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-']; return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
def rhubarb(x):
    """formes de Rhubarb, mode phonetic (toutes langues) : [[t0, t1, lettre]…]"""
    import wave,tempfile; f=tempfile.mktemp('.wav'); w=wave.open(f,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes()); w.close()
    r=json.loads(subprocess.run([RHUBARB,'-q','-r','phonetic','-f','json','--extendedShapes','GHX',f],capture_output=True,check=True).stdout); os.remove(f); return [[c['start'],c['end'],c['value']] for c in r['mouthCues']]
def espeak(texte):
    """lecture de synthèse du texte (jamais entendue) : son et phonèmes datés, pour retrouver chaque son dans la vraie voix"""
    import espeakng_loader as L
    lib=ctypes.CDLL(L.get_library_path())
    class U(ctypes.Union): _fields_=[('number',ctypes.c_int),('name',ctypes.c_char_p),('string',ctypes.c_char*8)]
    class Ev(ctypes.Structure): _fields_=[('type',ctypes.c_int),('uid',ctypes.c_uint),('pos',ctypes.c_int),('len',ctypes.c_int),('ms',ctypes.c_int),('sample',ctypes.c_int),('user',ctypes.c_void_p),('id',U)]
    S=[];E=[]; CB=ctypes.CFUNCTYPE(ctypes.c_int,ctypes.POINTER(ctypes.c_short),ctypes.c_int,ctypes.POINTER(Ev))
    def cb(w,n,e):
        if w and n>0: S.append(np.ctypeslib.as_array(w,(n,)).copy())
        i=0
        while e[i].type:
            if e[i].type==7: E.append((e[i].ms/1000.,bytes(e[i].id.string).split(b'\0')[0].decode('utf8','ignore')))
            elif e[i].type==1: E.append((e[i].ms/1000.,'#%d'%e[i].uid if 0 else '#'))
            i+=1
        return 0
    cb_=CB(cb); sr=lib.espeak_Initialize(1,0,L.get_data_path().encode() if isinstance(L.get_data_path(),str) else L.get_data_path(),1|2); lib.espeak_SetSynthCallback(cb_); lib.espeak_SetVoiceByName(b'fr'); b=texte.encode('utf8')+b'\0'; lib.espeak_Synth(b,len(b),0,0,0,1,None,None); lib.espeak_Synchronize(); x=np.concatenate(S).astype(np.float32)/32768
    return x,sr,E
def _mfcc(x,sr):
    import librosa; x=librosa.resample(x,orig_sr=sr,target_sr=SR) if sr!=SR else x; m=librosa.feature.mfcc(y=x,sr=SR,n_mfcc=14,n_fft=512,hop_length=160,win_length=400); e=m[0:1]; m=m[1:]; f=lambda q:(q-q.mean(1,keepdims=True))/(q.std(1,keepdims=True)+1e-6); m=f(m); d=librosa.feature.delta(m); return np.vstack([m,.6*d,1.6*f(e)])
def _coupe(q):
    """« bɔ̃ » -> sons un par un"""
    q=re.sub('[ˈˌː‿ |_\\-\u200d.]','',q); r=[]
    for c in q: (r.__setitem__(-1,r[-1]+c) if c=='\u0303' and r else r.append(c))
    return r
def phonemes(x,texte,mots=None):
    """[[t0, t1, phonème]…] du texte, recalés sur la vraie voix (par morceaux si on a les temps des mots)"""
    import librosa; R=[]
    if mots:          # morceaux coupés aux silences entre les mots
        G=[[]]
        for m in mots:
            if G[-1] and m[1]-G[-1][-1][2]>.16: G.append([])
            G[-1].append(m)
        blocs=[(' '.join(m[0] for m in g),max(0,g[0][1]-.06),g[-1][2]+.10) for g in G]
    else: blocs=[(texte,0.,len(x)/SR)]
    for tx,a,b in blocs:
        y=x[int(a*SR):int(b*SR)]; z,sr,E=espeak(tx); e=np.abs(z); on=np.where(e>.02)[0]; z0=max(0,on[0]/sr-.03); z1=on[-1]/sr+.05; P=[(t,p) for t,p in E if p and p!='#']; Mx,My=_mfcc(z[int(z0*sr):int(z1*sr)],sr),_mfcc(y,SR)
        D,w=librosa.sequence.dtw(Mx,My,metric='euclidean',step_sizes_sigma=np.array([[1,1],[1,2],[2,1],[1,3],[3,1]]),weights_mul=np.array([1.,1.1,1.1,1.4,1.4])) if .4<Mx.shape[1]/My.shape[1]<2.4 else librosa.sequence.dtw(Mx,My); w=w[::-1]; f=lambda t:a+float(np.interp((t-z0)*100,w[:,0],w[:,1]))/100
        T=[f(t) for t,p in P]+[b-.06]
        for (t,p),u,v in zip(P,T,T[1:]):
            c=_coupe(p); R+=[[u+(v-u)*i/len(c),u+(v-u)*(i+1)/len(c),q] for i,q in enumerate(c)]
    for p,q in zip(R,R[1:]):          # « oi », « ui » : passage bref, la voyelle prend le reste
        if p[2] in('w','ɥ','j') and q[2] in VOY and p[1]-p[0]>.075: p[1]=q[0]=p[0]+.075
    for p,q in zip(R,R[1:]):          # « mez » : la voyelle entre deux lèvres fermées reste visible
        if p[2] in('p','b','m') and q[2] in VOY and q[1]-q[0]<.055 and p[1]-p[0]>.075: p[1]=q[0]=p[0]+.055
    return R
def energie(x):
    n=160; k=len(x)//n; e=np.sqrt((x[:k*n].reshape(k,n)**2).mean(1)+1e-9); return e          # 100 valeurs par seconde
class Voix:
    def __init__(s,son,texte=None,mots=None,a=0.,b=None,debut=.25,cache=None):
        """son[a:b] ; debut : seconde de la vidéo où le son démarre (il faut un petit temps avant, pour que les lèvres partent les premières)"""
        s.son,s.a,s.b,s.debut=son,a,b,max(debut,AVANCE+.08); x=lire(son,a,b); s.duree=len(x)/SR; e=energie(x); s.e=np.convolve(np.pad(e,6,'edge'),np.hanning(13)/np.hanning(13).sum(),'valid')/max(np.percentile(e,95),1e-4); s.fin_=e/max(np.percentile(e,95),1e-4)
        mots=[[m,max(0,u-a),v-a] for m,u,v in mots if u>=a-.02 and v<=(b or 1e9)+.02] if mots else None; texte=texte or (' '.join(m[0] for m in mots) if mots else None); s.mots=mots
        s.rh=rhubarb(x) if os.path.exists(RHUBARB) else []; s.ph=phonemes(x,texte,mots) if texte else None; s.cles_=s._cles(); s.accents=s._accents()
    def _cles(s):
        """consignes : [t0, t1, réglages, force, nom]"""
        L=[]; f=s.fin_; mn=lambda a,b:(lambda i,j:i+int(np.argmin(f[i:j])))(max(0,int(a*100)),max(int(a*100)+1,min(len(f),int(b*100)+1)))/100
        if s.ph:
            for u,v,q in s.ph:
                w,k=PH.get(q,({},0.))
                if not w: continue
                if q in 'pb':          # la fermeture est au creux du son, l'ouverture à l'éclat
                    c=mn(u-.05,v+.03); u,v=min(u,c-.02),max(min(v,c+.05),c+.02)
                if set(w)&{'MBP','FV'} and v-u<.052: m_=(u+v)/2; u,v=m_-.030,m_+.022          # visible sur au moins une image
                am=1.
                if q in VOY: i,j=int(u*100),max(int(u*100)+1,int(v*100)); am=float(np.clip(.62+.48*s.e[min(i,len(s.e)-1):j].mean() if i<len(s.e) else .7,.62,1.15))
                g={c:sum(FORMES[n][c]*p for n,p in w.items()) for c in CLES}; g['mo']*=am; g['jaw']*=am; L.append([u,v,g,k,max(w,key=w.get)])
        else:
            for u,v,c in s.rh:
                n=RH[c]; i,j=int(u*100),max(int(u*100)+1,int(v*100)); am=float(np.clip(.6+.5*s.e[i:j].mean() if i<len(s.e) else .6,.55,1.15)) if n in('A','E','O','I') else 1.; g=dict(FORMES[n]); g['mo']*=am; g['jaw']*=am; L.append([u,v,g,1. if n in('MBP','FV','repos') else .9,n])
        # silences : la bouche se referme
        muet=s.e<.045; i=0
        while i<len(muet):
            if muet[i]:
                j=i
                while j<len(muet) and muet[j]: j+=1
                if j-i>=16: L.append([i/100+.05,j/100-.03,dict(FORMES['repos']),1.,'repos'])
                i=j
            i+=1
        return sorted(L,key=lambda q:q[0])
    def _accents(s):
        """syllabes fortes : petits mouvements de sourcils et de tête"""
        e=s.e; P=[i for i in range(8,len(e)-8) if e[i]==e[i-8:i+9].max() and e[i]>.55]; r=[]
        for i in P:
            if not r or i/100-r[-1][0]>.42: r.append((i/100,float(min(1.2,e[i]))))
        return r
    def bouche(s,t):
        """réglages de la bouche à la seconde t du SON. Moyenne pondérée des consignes voisines ; M, B, P et F, V passent toujours devant."""
        t=t+AVANCE; W=np.zeros(len(CLES)); w=0.; D=[]
        for u,v,g,k,n in s.cles_:
            if v<t-.30 or u>t+.30: continue
            d=u-t if t<u else t-v if t>v else 0.; dur=n in('MBP','FV')
            if dur: e_=min([.075]+[max(.018,(q[0]-v)/2 if q[0]>=v else (u-q[1])/2) for q in s.cles_ if q[4] in('MBP','FV') and q[0]!=u and min(abs(q[0]-v),abs(u-q[1]))<.12]); D.append((float(1-ss(min(.012,e_*.3),e_,d)),g,n)); continue          # deux fermetures proches (« mez-moi ») : la bouche s'entrouvre entre les deux
            r=.070 if n!='repos' else .10; q=k*math.exp(-(d/r)**2*2.2); W+=q*np.array([g[c] for c in CLES]); w+=q
        R=np.array([FORMES['repos'][c] for c in CLES]); g=(W+.05*R)/(w+.05)
        for q,h,n in sorted(D,key=lambda z:z[0]): g=g*(1-q)+np.array([h[c] for c in CLES])*q
        g=dict(zip(CLES,map(float,g))); g['mo']=max(0.,g['mo']); return g
    def parle(s,t,base=None,graine=1,tete=1.,fort=(),tient=0.,plein=0.):
        """t : seconde de la VIDÉO. fort=((t0,t1,1.3),…) : mots forts, bouche plus ouverte (secondes de la vidéo ; les fermetures M, B, P, F, V ne changent pas). tient=1 : une fois la phrase finie, il garde le sourire de « base » au lieu de redevenir neutre. plein : la bouche pleine (0 à 1), il articule moins et mâche dans les silences"""
        u=t-s.debut; g=s.bouche(u) if -.4<u<s.duree+.4 else dict(FORMES['repos']); am=1+sum((k-1)*float(ss(a-.10,a+.04,t)*(1-ss(b-.04,b+.12,t))) for a,b,k in fort); g['mo']*=1+(am-1)*(1-g['fv']); g['jaw']*=am
        if plein: g['mo']*=1-.22*plein*(1-g['fv']); g['jaw']+=.10*plein
        f=dict(base or {}); m0=f.get('mw',.19); b0={k:f.get(k,0.) for k in('cl','cr','grin','jaw')}
        o=float(ss(.0,.07,g['mo'])); f.update(g); L_=[q for q in s.cles_ if q[4]!='repos'] or [[0,0]]; fi=tient*float(ss(L_[-1][1]-.06,L_[-1][1]+.22,u)); f['mw']=g['mw']+(.35+.65*fi)*(m0-.19); f['lie_']=fi; f['cl'],f['cr']=b0['cl']*(1-.45*o),b0['cr']*(1-.45*o); f['grin']=b0['grin']*.8; f.pop('lie_')
        f['lie']=.7+.3*float(ss(L_[0][0]-.34,L_[0][0]-.10,u)*(1-ss(L_[-1][1]+.05,L_[-1][1]+.40,u))); f['mo']=0. if f['mo']<.0125 else f['mo']
        ac=sum(a*math.exp(-((u-c+.05)/(.11 if u<c else .20))**2) for c,a in s.accents); ac=min(1.2,ac); v=vie(t,graine,[z for z in s.pauses()]); f['bl']=f.get('bl',0.)+.050*ac; f['br']=f.get('br',0.)+.062*ac; f['clin']=max(f.get('clin',0.),v['clin']); f['gx']=f.get('gx',0.)+v['gx']; f['gz']=f.get('gz',0.)+v['gz']
        return dict(face=f,head=tuple(tete*q for q in(.030*ac+v['h'][0],v['h'][1],v['h'][2])),chest=tuple(tete*q for q in(.010*ac,v['h'][1]*.25,v['h'][2]*.3)))
    def pauses(s): return [(q[0]+q[1])/2+s.debut for q in s.cles_ if q[4]=='repos']
    def controle(s,fps=24):
        """le son ne part jamais avant les lèvres ; bouche fermée sur M, B, P ; dents sur F, V"""
        T=np.arange(-.3,s.duree+.3,1/200); B=[s.bouche(t) for t in T]; mo=np.array([b['mo'] for b in B]); son0=np.argmax(s.fin_>.06)/100; lev0=float(T[np.argmax((np.abs(np.gradient(mo))>2e-4)|(np.array([b['moue'] for b in B])>.03))]); r=dict(son=round(son0,3),levres=round(lev0,3),avance_ms=round((son0-lev0)*1000)); F=np.arange(0,s.duree,1/fps); ok=[0,0]; ko=[]
        for u,v,g,k,n in s.cles_:
            if n not in('MBP','FV'): continue
            q=[s.bouche(i/fps-s.debut) for i in range(int((u-AVANCE-.03+s.debut)*fps),int((v-AVANCE+.03+s.debut)*fps)+2)]; bon=min(z['mo'] for z in q)<.013 if n=='MBP' else max(z['fv'] for z in q)>.9; ok[1]+=1; ok[0]+=bon; (ko.append((n,round(u,2))) if not bon else 0)
        r['fermetures']='%d/%d'%tuple(ok); r['rates']=ko; return r
def vie(t,graine,pauses=()):
    """clignements (dans les pauses si possible), petits mouvements des yeux et de la tête, sans boucle"""
    r=np.random.default_rng(1000+graine); c=0.; C=[]; x=r.uniform(.7,1.4)
    while x<t+3: C.append(min(pauses,key=lambda p:abs(p-x)) if len(pauses) and min(abs(p-x) for p in pauses)<.45 else x); x+=r.uniform(1.7,3.4)
    for a in C: d=t-a; c=max(c,float(ss(-.075,0,d)*(1-ss(.03,.15,d))))
    ph=r.uniform(0,6.28,6); h=(.012*math.sin(t*1.7+ph[0])+.008*math.sin(t*2.9+ph[1]),.016*math.sin(t*1.25+ph[2])+.008*math.sin(t*2.3+ph[3]),.028*math.sin(t*1.05+ph[4])+.012*math.sin(t*2.1+ph[5])); gx=gz=0.; x=0.; k=0
    while x<=t: x1=x+r.uniform(.6,1.6); a,b=r.uniform(-.14,.14),r.uniform(-.09,.07); u=float(ss(0,.06,t-x)); gx,gz=gx*(1-u)+a*u,gz*(1-u)+b*u; x=x1
    return dict(clin=c,gx=gx,gz=gz,h=h)
def ecoute(t,base=None,graine=2,voix=None):
    """celui qui ne parle pas : bouche fermée, regard, clignements, deux ou trois petits hochements"""
    f=dict(base or {}); f.update(lie=.7,mo=0.,teeth=0,jaw=0.,ovale=0.,fv=0.); v=vie(t,graine); f['clin']=max(f.get('clin',0.),v['clin']); f['gx']=f.get('gx',0.)+.6*v['gx']; f['gz']=f.get('gz',0.)+.6*v['gz']; n=0.
    if voix:
        for c in voix.pauses()[::1]: d=t-c; n+=.045*math.sin(np.clip(d/.55,0,1)*2*math.pi)*float(ss(0,.1,d)*(1-ss(.45,.55,d)))
    return dict(face=f,head=(v['h'][0]*.7+n,v['h'][1]*.7,v['h'][2]*.6),chest=(0.,0.,0.))
def pose(P,d):
    """ajoute la tête et le torse à une position"""
    P=dict(P); P['face']=d['face']
    for k in('head','chest'): a=P.get(k,(0.,0.,0.)); P[k]=tuple(a[i]+d[k][i] for i in range(3))
    return P
