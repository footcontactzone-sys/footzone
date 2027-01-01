@AC.acc
def moustache(s):
    """grosse moustache poivre et sel, posée sur la lèvre"""
    f=s.face; u=np.linspace(-1,1,25); x=u*.335; z=-.575-.12*np.abs(u)**1.7+.012*np.cos(u*3); y=f.S(x,z,.030); r=.082*(1-.80*np.abs(u)**2.6); m=B.mat(s.n+'moustm',vcol=True,rough=.6); V=B.sweep(np.c_[x,y,z],r*.62,r); n=len(V)//25; a=np.tile(np.arange(n)/n*2*np.pi,25); q=np.repeat(u,n); st_=.5+.5*np.sin(q*70+3*np.sin(a*2)); C=lin('#4b4643')*(1-st_)[:,None]+lin('#a8a29e')*st_[:,None]; f.parts.append(B.obj(s.n+'moustache',V,B.tube_faces(25),m,s.I+2,C))
TONTON=dict(KV.PERSO,cle='tonton',nom='Tonton',name='tonton',skin='#c08a5c',lip='#a4523c',hc='#8f8984',blush=.55,zip=1,top='#7f1d2d',topd='#4c0f1b',pants='#2b2f3d',shoe='#3a2417',sole='#1a1210',accessoires=[('barbe3j',),('col_zip','#4c0f1b','#e9d8b4'),('moustache',),('bidon',)],pose0={},expression='content')
