"""Essai du trait : actuel, -30 %, -50 %, -65 %. DOS=/tmp/trait/ TAILLE=720,900 python3 essai_encrage.py calcul mehdi aminata   puis   python3 essai_trait.py SORTIE.jpg"""
import sys,os; os.environ.setdefault('DOS','/tmp/trait/'); D3=os.path.dirname(os.path.abspath(__file__)); SOR=os.path.abspath(sys.argv[1]); sys.path.insert(0,D3)
import essai_encrage as X; X.CLES=('mehdi','aminata'); X.styles(); import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
COL=(('ACTUEL',None),('UN PEU PLUS FIN  -30 %',.70),('FIN  -50 %',.50),('TRÈS FIN  -65 %',.35)); F=lambda n:ImageFont.truetype(D3+'/polices/Anton-Regular.ttf',n)
w,gx,X0=760,16,80; CR=dict(gros=(170,190,760,840),moyen=(250,215,640,840),loin=(280,400,440,560)); NP=dict(gros='GROS PLAN',moyen='PLAN MOYEN',loin='DE LOIN'); HT={k:v[3]*w//v[2] for k,v in CR.items()}; IM=Image.new('RGB',(X0+4*(w+gx),140+2*(sum(HT.values())+3*gx+30)),'#0b0e14'); d=ImageDraw.Draw(IM); y=140
for j,(t,_) in enumerate(COL): d.text((X0+j*(w+gx)+w/2,72),t,font=F(64),fill='#fff',anchor='mm')
for c in X.CLES:
    for pl in X.PLANS:
        h=HT[pl]; L=Image.new('RGB',(h,X0),'#0b0e14'); ImageDraw.Draw(L).text((h/2,X0/2),NP[pl],font=F(38),fill='#19e68c',anchor='mm'); IM.paste(L.rotate(90,expand=True),(0,y))
        for j,(t,k) in enumerate(COL): im,me=X.une(c,pl,'leger' if c=='aminata' else 'moyen',trait=k); a,b,l,m=CR[pl]; im=im[b:b+m,a:a+l]; IM.paste(Image.fromarray(cv2.resize(im,(w,h),interpolation=cv2.INTER_CUBIC)[...,::-1]) if l!=w else Image.fromarray(im[...,::-1]),(X0+j*(w+gx),y)); print(c,pl,k,X.MES.get('t'),flush=True)
        y+=h+gx; print(c,pl,flush=True)
    y+=30
IM.save(SOR,quality=93)
