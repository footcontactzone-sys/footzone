import sys; n=sys.argv[1]; sys.path.insert(0,'/tmp/studio/semaine1'); sys.argv=['x','/tmp/fin/x.mp4']
import os; os.chdir('/tmp/studio/semaine1'); src=open(n+'.py').read().replace('sort(image2,FIN,son)',''); g={}; exec(src,g)
print(n,{k:round(float(v),3) for k,v in g.items() if k.startswith('T') and isinstance(v,(int,float)) or k=='FIN'})
