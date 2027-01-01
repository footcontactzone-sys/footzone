# essai.py DOSSIER nom : remet le nouveau style sur un dessin gardé (mêmes calculs)
import pickle,sys,os,glob
sys.path.insert(0,'/tmp/studio/3d')
D=sys.argv[1]; GR=float(sys.argv[2]) if len(sys.argv)>2 else 1.; GN=float(sys.argv[3]) if len(sys.argv)>3 else .85
for f in glob.glob(D+'/*_[0-9][0-9][0-9].pkl'):
    c=pickle.load(open(f,'rb')); c['encrage']['gros']=GR; c['grain']=GN; inv={v:k for k,v in c['ids'].items()}
    for q in c['persos']: n=inv[q['id']]; q['nez']=True; q['ombre_douce']=.9 if n=='petit_frere' else 0.; q['peau']=''
    pickle.dump(c,open(f,'wb')); j=f[:-3]+'jpg'; os.path.exists(j) and os.remove(j)
