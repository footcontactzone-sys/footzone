import json,sys
d=json.load(open(sys.argv[1])); N=dict(zip(['hSobUdhTVARUJVVc8GGD','lgdPxy0Jdb0WXCRFRznI','uNaeag2WcZoHHdvjjxtx','Ln8aY20i2ha5xCb1PmqS','NvmBBFzTQI2Itf4ssSbc','fzv89LEJtVUvsBLUIeX4','Qbrzr2jmST9xCjUykwAK','MDqSRwXBtfA5LcbEFzwP','elYck82sP49jhgEK5LG8','5TZIcuLMb0pIlI8pV3L9'],[a+b for a in('recruteur','daronne','annee2027','daron','tribunal') for b in('-prise1','-prise2')])); I=json.load(open('mots/prises.json')); I={k:v for k,v in I.items() if not k.startswith('recruteur')}
for m in d['media']:
    n=N[m['generation_id']]; w=[(a['text'],a['start'],a['end']) for a in m['words'] if a.get('type')=='word']; json.dump(w,open('mots/%s.json'%n,'w'),ensure_ascii=False); I[n]=dict(id=m['generation_id'],duree=m['duration_secs']); fz=[round(a[1],1) for a in w if 'ootzone' in a[0]]; print(n,m['duration_secs'],'Footzone à',fz)
json.dump(I,open('mots/prises.json','w'),indent=1)
