import sys,re; n=sys.argv[1]; sys.argv=['x','/tmp/s1/x.mp4']; sys.path.insert(0,'/tmp/studio/semaine1'); import moteur
moteur.sort=lambda *a:None; T=[]; C0=moteur.Calque
def haut(*L,**k): c=C0([([(a,moteur.BL),(b,moteur.JA)],40) for a,b,s in L],400); c.txt=' '.join(a+b for a,b,s in L); return c
moteur.haut=haut; g={}; exec(open('/tmp/studio/semaine1/v_%s.py'%n).read(),g); V=g['V']; ST=g['ST']; nz=lambda s:re.sub(r"[^a-z0-9àâçéèêëîïôûùü']+",' ',s.lower().replace('’',"'")).split()
print('==',n,'FIN',g['FIN']); prev=None; W=[(re.sub(r'[.,?]','',w.lower()),V.sh(a),V.sh(b)) for w,a,b in V.M]
for a,b,c in ST:
    if prev is not None and abs(a-prev)>.01: print('TROU',round(prev,2),round(a,2))
    prev=b; dit=' '.join(w for w,x,y in W if a-.12<=x<b-.12); ecrit=' '.join(nz(c.txt)); 
    if nz(dit.replace('-',' '))!=nz(ecrit.replace('-',' ')): print('%5.2f-%5.2f ECRIT: %s | DIT: %s'%(a,b,ecrit,dit))
    if b-a<.32: print('court',round(b-a,2),ecrit)
