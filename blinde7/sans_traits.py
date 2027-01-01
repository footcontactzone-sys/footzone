"""enlève les petits traits dessinés (front, coins de la bouche) d'un plan calculé : en très gros plan ils ressemblent à des coutures.   python3 sans_traits.py PLAN_000.pkl"""
import sys,os,pickle
for p in sys.argv[1:]:
    if not os.path.exists(p): continue
    c=pickle.load(open(p,'rb')); [q['face'].update(bi=0.,fro=0.,grin=0.,mw=.2,fur=0.,ll=0.) for q in c['persos']]; p_=os.path.realpath(p); pickle.dump(c,open(p_,'wb'))
