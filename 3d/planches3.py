from voirt import *
ink=hexc('#0a0626'); C_=lambda n:np.float32(im(n)[640:1280,270:810])[...,::-1]/255
def T(s,t,x,y,z,col='#ffffff'): return text(s,t,x,y,z,col,3,stroke=5)
for n in('mehdi','rayan'):
    s=np.zeros((H,W,3),np.float32); V=(('profil','PROFIL'),('34','TROIS QUARTS'),('dos','DOS'),('face','FACE'))
    for i,(v,_) in enumerate(V): y,x=640*(i//2),540*(i%2); s[y:y+640,x:x+540]=C_('apres_%s_%s'%(n,v)); s[1280:1600,270*i:270*i+270]=cv2.resize(C_('v2_%s_%s'%(n,v)),(270,320),interpolation=cv2.INTER_AREA)
    s[:1280,537:543]=ink; s[637:643]=ink; s[1274:1286]=ink
    for i in(1,2,3): s[1280:1600,270*i-2:270*i+2]=ink
    for i,(_,t) in enumerate(V): s=T(s,t,270+540*(i%2),600+640*(i//2),44,'#ffd84d')
    s=T(s,'AVANT',80,1322,42); cv2.imwrite('/home/claude/out/footzone-3d-profil-%s.jpg'%n,np.uint8(cl(s[:1600])*255)[...,::-1],[1,95])
    cv2.imwrite('/home/claude/out/footzone-3d-course-%s.jpg'%n,im('course_%s'%n),[1,95])
