"""Son complet du « Dernier du classement » (39,4 s) : voix + musique + bruitages.   python3 son_d.py SORTIE.wav
Voix attendues dans voix/ : mehdi.mp3, yanis.mp3, karim.mp3, debut.mp3 (fichiers d'ElevenLabs, envoyés par Kilyan). Sans elles : maquette avec musique et bruitages seuls."""
import sys,os,json,shutil; SO=sys.argv[1]; ICD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[ICD+'/../semaine1',ICD+'/../blinde7']; sys.argv=['x','/tmp/d3/_.mp4']; from moteur import *; import moteur as MO; FIN=39.4; BUT=25.95; SIL=25.35
#      qui, début et fin dans le fichier, début dans le film
REP=[('debut',0.,8.60,.06),('yanis',.04,4.26,8.62),('mehdi',5.52,13.12,12.95),('mehdi',13.34,15.0,20.62),('karim',.06,1.98,22.35),('yanis',4.80,5.62,27.05),('karim',2.43,4.0,28.0),('mehdi',15.10,17.86,29.68),('mehdi',17.98,19.40,32.55),('mehdi',21.30,23.16,34.35),('mehdi',23.38,25.16,36.95)]
MOTS=json.load(open(ICD+'/voix/mots.json')); M=[[w,a-d0+t,b-d0+t,q] for q,d0,d1,t in REP for w,a,b in MOTS[q] if d0<=a<d1]
def assemble(p):
    x=np.zeros(int(FIN*SR)); V={}
    for q,a,b,t in REP:
        if q not in V: v=lireson(ICD+'/voix/%s.mp3'%q); e=np.abs(lisse(np.abs(v),.05)); V[q]=v/np.sqrt((v[e>.1*e.max()]**2).mean())*.12
        s=V[q][int(a*SR):int(b*SR)].copy(); n=int(.012*SR); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); i=int(t*SR); s=s[:len(x)-i]; x[i:i+len(s)]+=s
    wavfile.write(p,SR,np.float32(x/np.abs(x).max()*.95)); return p
class Vx: E=[]; sh=staticmethod(lambda t:t)
Vx.M=[m[:3] for m in M]; OKV=all(os.path.exists(ICD+'/voix/%s.mp3'%q) for q in MOTS); Vx.mp3=assemble('/tmp/d3/voix.wav') if OKV else '/rien'
def foule(d,a=.05,k=2.2): t=TT(d); x=sum(bp(rgs.normal(0,1,len(t)),f,f*1.7)*(1+.35*np.sin(2*pi*r*t+r)) for f,r in((320,3.1),(620,4.3),(1150,5.9),(2100,7.7))); return un(x*np.minimum(1,t/a)*np.exp(-np.maximum(0,t-.7)*k))
def frappe(): t=TT(.28); return un(np.sin(2*pi*np.cumsum(75+230*np.exp(-t*45))/SR)*np.exp(-t*17)+.55*bp(rgs.normal(0,1,len(t)),700,4200)*np.exp(-t*70))
def filet(): t=TT(.55); return un(bp(rgs.normal(0,1,len(t)),1800,7000)*np.minimum(1,t/.02)*np.exp(-t*8)*(.6+.4*np.sin(2*pi*21*t)))
def pas(): t=TT(.10); return un(bp(rgs.normal(0,1,len(t)),180,1500)*np.exp(-t*55))
def banc(): t=TT(.42); return un(np.sin(2*pi*np.cumsum(210+55*np.sin(2*pi*7*t))/SR)*np.sin(pi*t/.42)**2*(.5+.5*np.sign(np.sin(2*pi*48*t)))+.25*bp(rgs.normal(0,1,len(t)),300,1400)*np.sin(pi*t/.42)**2)
def inter(): t=TT(.09); return un(bp(rgs.normal(0,1,len(t)),1400,6000)*np.exp(-t*120)+.5*np.sin(2*pi*420*t)*np.exp(-t*80))
def nuit(d): t=TT(d); return un(bp(rgs.normal(0,1,len(t)),90,500)*(1+.3*np.sin(2*pi*.21*t)))*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def quand(mot,q,apres=0.): return [m[1] for m in M if m[3]==q and re.sub(r'[.,]','',m[0].lower())==mot and m[1]>=apres][0]
def son(sortie):
    B=Bande(FIN); p=B.pose; c=B.court
    p(nuit(SIL),0.,-36); p(banc(),.02,-24); p(tinte(1500,.5),quand('quatre','debut'),-21); p(toc(1.),quand('quatre','debut')+.02,-15)          # le 412 tombe au-dessus de sa tête
    p(tinte(2350,.4),quand('classement','debut'),-23); p(wh(),8.50,-21); p(B.poc,quand('même','yanis')-.02,-15); p(c(B.boom,1.5),quand('toi','yanis')+.14,-11); p(c(B.rires,1.1,.5),12.5,-26)          # le banc est 411e : vine boom
    p(wh(),12.85,-21); p(wh(.18),quand('yanis','mehdi')-.1,-23); p(tinte(2350,.4),quand('lève','mehdi'),-22)
    p(wh(),20.5,-21); p(B.notif,21.55,-16); p(B.tap,22.25,-16)          # « il manque un joueur » : la notif, il appuie
    p(banc(),22.20,-25); [p(pas(),24.25+.145*i,-17+.35*i) for i in range(8)]; p(wh(.9,250,1800),24.40,-22)          # il court
    p(frappe(),BUT,-8.5); p(filet(),BUT+.13,-15); p(foule(3.2),BUT+.10,-14.5); p(wh(),29.58,-22)
    for m in('match','victoire','but','points'): p(B.poc if m!='points' else B.succes,quand(m,'mehdi',29.6)-.02,-17)
    a=quand('trois','mehdi',32.5)
    for i in range(22): p(tic(),31.80+.034*i,-27+.25*i)          # 412 → 390 : le compteur défile
    p(toc(1.),a-.03,-14); p(tinte(1800,.5),a-.03,-20); p(wh(.3,300,2600),34.15,-22); p(inter(),quand('vu','mehdi')+.50,-14); p(c(B.boom,1.),quand('vu','mehdi')+.52,-17)          # la lumière du snack s'éteint
    MO.SFX='/tmp/d3/sfx/'; os.makedirs(MO.SFX,exist_ok=True); shutil.copy(ICD+'/musique-dernier.mp3',MO.SFX)
    return mixe(sortie,Vx,B,(('dernier',2.),('douzième',2.),('sauf',1.5),('daronnes',2.5),('tête',1.5),('manque',1.5),('huit',2.),('personne',2.),('app',2.)),[('musique-dernier',0.,0.,FIN,0.)],FIN,coupes=((quand('footzone','mehdi',36.)-.05,quand('app','mehdi',36.)+.45,.6),),silence=(SIL,BUT))
if __name__=='__main__': print('voix' if OKV else 'MAQUETTE SANS VOIX'); son(SO)
