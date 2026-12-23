"""temps partagés par l'image (montage.py) et le son (son.py)"""
import os,json
ICI=os.path.dirname(os.path.abspath(__file__))+'/'; C=json.load(open(ICI+'coupes.json')); COUPES,(COUPE,BLANC)=C['coupes'],C['blanc']; TB,DB=[float(x) for x in os.environ.get('FZ_BLANC','99,0').split(',')]; COUPES=sorted(COUPES+[[TB,TB]]) if TB<99 else COUPES; MOTS=json.load(open(ICI+'hu_w.json')); g=lambda t:round(t*24)/24
DEC=float(os.environ.get('FZ_DEC',0))                                                     # la voix commence plus tard (v2 : 1,6 s de scène muette au début)
def sh(t): return DEC+t-sum(min(max(t-a,0),b-a) for a,b in COUPES)+(BLANC if t>=COUPE else 0)+(DB if t>=TB else 0)          # temps dans la voix d'origine -> temps dans la vidéo
def mot(q,n=0): return [sh(m['start']) for m in MOTS if m['text'].lower().strip('.,')==q][n]
T2,T3=4.0,g(sh(7.555)-.02); T4=g(sh(18.84)); T5=T4+25/12.; FIN=float(os.environ.get('FZ_FIN') or g(sh(23.24)+1.13))
if __name__=='__main__': print('plans',[round(x,3) for x in(T2,T3,T4,T5,FIN)],'| blancs retirés',round(sum(b-a for a,b in COUPES),2)); print({q:round(mot(q),2) for q in('footzone','choisis','meilleurs','premier','prénom','rayan','cousins','revanche','envoie','app')})
