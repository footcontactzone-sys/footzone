"""Plans animés de « 1 degré » : givre, foule, petite buée, goutte, puis textes, image par image.   python3 film7.py DOSSIER_STYLE SORTIE a_gardien|a_fin|a_tram …   (fait SORTIE/<plan>.mp4 avec le son de la voix, et SORTIE/<plan>_net/%03d.png sans texte, pour le montage)"""
import sys,os,glob,subprocess; D7,S7=sys.argv[1:3]; PL7=sys.argv[3:]; ICI7=os.path.dirname(os.path.abspath(__file__)); sys.argv=['images.py',D7,S7]; sys.path[:0]=[ICI7]
import images as I7; from images import *; import froid2d as FR,copy
from multiprocessing import Pool
B2=lambda *L,y=392,e=1.12:Calque([([(a,BL),(b,JA)],s_) for a,b,s_ in L],y,ecart=e,maxi=945); g=lambda *L,**k:dit('gardien',*L,m=945,**k); SON7=ICI7+'/voix/blinde-7-toutes.mp3'
# début dans la voix, sous-titres (début, fin, texte) en secondes du son
F7=dict(a_gard0=(3.75,[],None),a_debut=(0.,[],None),a_claq=(9.25,[],None),a_yanis=(11.,[],None),a_yanis2=(23.45,[],None),a_bonnet=(12.62,[],None),a_bonnet2=(17.9,[],None),          # textes : voir montage7.py
 a_gardien=(6.15,[(6.33,7.60,g(('JE PLONGE PAS, MOI.',165),y=392)),(7.72,9.30,g(('SI JE TOMBE, JE CASSE.',150),y=392))],voile(250,560,.72)),
 a_tram=(14.85,[(14.85,16.38,B2(("TOI, T'AS FAIT",'',132),('','TRENTE MINUTES DE TRAM,',118),y=372)),(16.40,18.3,B2(("SAUF QUE T'AS TOUCHÉ",'',118),('','ZÉRO BALLON.',170),y=378))],voile(300,640,.72)),
 a_fin=(25.62,[(27.05,30.,g(('FERMEZ LA CAGE,',150),("Y'A UN COURANT D'AIR.",118),y=262,e=1.10))],voile(330,620,.62)))
def gens_t(L,t): return [dict(q,t=q.get('t',0.)+t) for q in L]
def eclat(f,ts):
    """quand Mehdi dit « Footzone point app » : le panneau s'allume un peu (footzone.app n'est écrit qu'une fois à la fin)"""
    k=lim(ts,25.70,25.95)*(1-lim(ts,26.80,27.10))
    if k<=0: return f
    P=np.float32([FR.F.proj(c,*VUE_FIN,W,H)[:2] for c in coins(-.05)]); m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,np.int32(P),255,cv2.LINE_AA); h=cv2.GaussianBlur(m,(0,0),22).astype(np.float32)[...,None]/255; m=m.astype(np.float32)[...,None]/255; f=f.astype(np.float32); return np.uint8(np.clip(f*(1+.26*k*m)+np.float32((120,85,60))*h*(1-m)*.55*k,0,255))
def fait(a):
    n,i=a; cv2.setNumThreads(1); t=i/24; net='%s/%s_net/%03d.png'%(S7,n,i)
    if os.path.exists(net): f=cv2.imread(net)
    else: gens,b=FR.PLANS[n]; s=FR.Image_(D7,n,gens_t(gens,t),b,i); s.t=t; f=s(); cv2.imwrite(net,f,[16,2])
    T0,ST,V=F7[n]
    if V is None: return i
    if n=='a_fin': f=FI.Bache(coins(),VUE_FIN,marge=.085).pose(f); f=eclat(f,T0+t)
    f=pv(f,V); ts=T0+t
    if n!='a_fin': SIG.pose(f); MENTION.pose(f)
    for u,v,c in ST:
        if u-1e-6<=ts<v: pop(c,f,ts-u+(1. if abs(u-T0)<.01 else .02))
    cv2.imwrite('%s/%s_txt/%03d.jpg'%(S7,n,i),f,[1,96]); return i
if __name__=='__main__':
    for n in PL7:
        I=sorted(int(f[-7:-4]) for f in glob.glob('%s/%s_*.jpg'%(D7,n)))
        for q in('net','txt'): os.makedirs('%s/%s_%s'%(S7,n,q),exist_ok=True)
        with Pool(2) as P: [None for _ in P.imap_unordered(fait,[(n,i) for i in I if not os.path.exists('%s/%s_txt/%03d.jpg'%(S7,n,i))])]
        if F7[n][2] is None: print('NET',n,len(I),flush=True); continue
        d=len(I)/24; subprocess.run(['ffmpeg','-y','-v','error','-framerate','24','-i','%s/%s_txt/%%03d.jpg'%(S7,n),'-ss',str(F7[n][0]),'-t',str(d),'-i',SON7,'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(d),'%s/%s.mp4'%(S7,n)],check=True); print('FILM',n,len(I),flush=True)
