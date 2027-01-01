import sys,json; sys.path[:0]=['/tmp/studio/semaine1']; import anime
for p in sys.argv[1:]: anime.ranger('/tmp/dr/v',p); print(p,len(json.load(open('/tmp/studio/semaine1/anim/%s.json'%p))['t']),flush=True)
