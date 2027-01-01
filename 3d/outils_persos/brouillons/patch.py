import sys; sys.path[:0]=['/home/claude/footzone/3d']
import pickle
for n in ('c_groupe','d_fin','d_pont'):
    try: cc=pickle.load(open(f'/tmp/av/{n}.pkl','rb'))
    except Exception as e: print(n,e); continue
    for q in cc['persos']:
        q['souple']=1. if {v:k for k,v in cc['ids'].items()}[q['id']]!='petit_frere' else 0.
    pickle.dump(cc,open(f'/tmp/av/{n}.pkl','wb'))
