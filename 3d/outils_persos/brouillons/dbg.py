import sys,runpy; sys.path[:0]=['/home/claude/footzone/3d']
import trait,pickle; P0=trait.poser
def poser(m,s,E,N,p,c,idx,hero,char,TT,MI):
    pickle.dump(dict(m={k:getattr(m,k) for k in('W','H','BRUSH')},s=s,E=E,N=N,c=c,idx=idx,hero=hero,char=char,TT=TT,MI=MI),open('/tmp/tr.pkl','wb')); return P0(m,s,E,N,p,c,idx,hero,char,TT,MI)
trait.poser=poser; sys.argv=['atelier.py','/tmp/av','style','c_groupe']; runpy.run_path('atelier.py',run_name='__main__')
