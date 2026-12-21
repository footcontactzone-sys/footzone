import json,sys
def run(segs,out):
  W=[]
  for a,b,t in segs:
    ws=[x.rstrip(':') for x in t.split()]; L=sum(len(w)+1 for w in ws); x=a
    for w in ws:
      d=(b-a)*(len(w)+1)/L; W.append(dict(text=w,start=round(x,3),end=round(x+d,3))); x+=d
  json.dump(W,open(out,'w'),ensure_ascii=False); return W
cl=[(0.02,0.41,"Wesh,"),(0.58,2.30,"ton pote il dit qu'il est le meilleur du city."),(2.67,3.03,"Preuve ?"),(3.32,3.77,"Zéro."),(4.05,5.98,"Sur FootZone, y a un vrai classement, frère."),(6.20,7.58,"Chaque match joué, trois points."),(7.83,8.99,"Tu gagnes, trois de plus."),(9.19,10.20,"Un but, deux points."),(10.44,11.48,"Une passe, un point."),(11.73,13.96,"Et là, le soi-disant Ballon d'Or du quartier…"),(14.21,15.07,"cinquantième."),(15.28,16.96,"Derrière un gars qui joue en Crocs zarma."),(17.22,20.30,"Pas besoin de télécharger: tu cliques sur le lien et t'es dedans en dix secondes."),(20.52,21.59,"Footzone point app.")]
ka=[(0.02,0.90,"Avis de recherche."),(1.22,1.61,"Karim."),(1.94,2.77,"Dernier message:"),(3.07,4.13,"j'arrive dans deux minutes."),(4.52,5.99,"C'était il y a quarante minutes, frère."),(6.45,11.16,"Sur FootZone, tu lui envoies le terrain en message, il clique sur itinéraire, et il arrive direct au city."),(11.43,12.10,"Plus d'excuse."),(12.39,14.83,"Bon, sauf s'il est encore en train de choisir ses chaussettes, hein."),(15.14,16.14,"Pas besoin de télécharger:"),(16.34,18.58,"tu cliques sur le lien et t'es dedans en dix secondes."),(18.83,20.10,"Footzone point app.")]
for n,s in (('cl',cl),('ka',ka)):
  W=run(s,n+'_w.json'); print(n,[(w['text'],w['start']) for w in W if w['text'].strip('.,?…') in ('Zéro','FootZone','cinquantième','Crocs','itinéraire','chaussettes','dix','zarma','excuse','Karim','quarante','message')])
