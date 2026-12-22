"""contrôle des images dessinées : appuis, contacts pied-ballon, sol, membres qui se traversent"""
import sys; from choreo import *
bpy.ops.wm.read_factory_settings(use_empty=True); M=Char(MEHDI); R=Char(RAYAN); m,r,b,rap=prepare(M,R); K=np.arange(0,36); bad=[]
def segd(a,b,c,d):
    u,v,w=b-a,d-c,a-c; A_,B_,C_,D_,E_=u@u,u@v,v@v,u@w,v@w; q=max(A_*C_-B_*B_,1e-9); s=np.clip((B_*E_-C_*D_)/q,0,1); t=np.clip((B_*s+E_)/C_,0,1); s=np.clip((B_*t-D_)/A_,0,1); return np.linalg.norm(a+u*s-c-v*t)
def corps(ch):
    W=lambda b,p:np.array(ch.B[b]@Vector(p)); J=ch.J; sw=ch.c['type']=='sweat'; S={}
    for sd in(-1,1):
        n='D' if sd<0 else 'G'; S['cuisse'+n]=(W(('th',sd),J['h',sd]),W(('th',sd),J['k',sd]),.36 if sw else .33); S['tibia'+n]=(W(('sh',sd),J['k',sd]),W(('sh',sd),J['a',sd]),.29 if sw else .22)
        F=ch.world['f',sd]; q=lambda p:F[:3,:3]@A(*p)+F[:3,3]; S['pied'+n]=(q((0,.25,-.15)),q((0,-.85,-.2)),.27); e,w=W(('fore',sd),J['e',sd]),W(('fore',sd),J['w',sd]); S['avbras'+n]=(e,w+unit(w-e)*.35,.27 if sw else .19)
    S['torse']=(W('chest',(0,0,7.5)),W('pelvis',(0,0,5.7)),.62 if sw else .52); S['tete']=(np.array(ch.HD@Vector((0,0,.2))),np.array(ch.HD@Vector((0,0,-.4))),.60); return S
print('touches',rap); prev={}
for a,nom in((m,'Mehdi'),(r,'Rayan')):
    gl=0; pen=[]; al=[]; sol=9
    for k in(K if nom=='Mehdi' else K[12:]):
        P=a.P(float(k)); a.ch.pose(P,peau=False); S=corps(a.ch)
        for sd in(-1,1):
            an,pi,cp,ap_=a.pied(sd,float(k)); F=a.ch.world['f',sd]; e=np.linalg.norm(F[:3,3]-an)
            if e>.03 and ap_: al.append((int(k),'D' if sd<0 else 'G','appui' if ap_ else 'vol',round(float(e),2)))
            tp=F[:3,:3]@A(0,-.50,-a.sol)+F[:3,3]; V=points_pied(a.ch,sd,P); zz=V[:,2].min()-(.11 if nom=='Rayan' else 0); sol=min(sol,zz); (print('  sous le sol : %s image %d pied %s %.2f (tangage %.2f)'%(nom,k,'droit' if sd<0 else 'gauche',zz,pi)) if zz<-.06 else None)
            key=(nom,sd,next((x['on'] for x in a.ap[sd] if x['on']<=k<=x['off']),None))
            if ap_: 
                if key in prev: gl=max(gl,np.linalg.norm((tp-prev[key])[:2]))
                prev[key]=tp
            d=np.linalg.norm(V-b.pos(float(k)),axis=1).min()-RB
            if d<.05: print('  %s image %d : pied %s / ballon %+.3f'%(nom,k,'droit' if sd<0 else 'gauche',d),'TOUCHE' if k in TOUCHES else '<<< pas une touche')
        N=list(S)
        for i in range(len(N)):
            for j in range(i+1,len(N)):
                x,y=N[i],N[j]
                if x[-1]==y[-1] and x[:-1]!='torse' and {x[:-1],y[:-1]} in({'cuisse','tibia'},{'tibia','pied'}): continue
                if {x,y}=={'cuisseD','cuisseG'} or 'torse' in(x,y) and ('cuisse' in x+y or 'tete' in x+y): 
                    if 'cuisse' in x and 'cuisse' in y: d=segd(S[x][0]*.45+S[x][1]*.55,S[x][1],S[y][0]*.45+S[y][1]*.55,S[y][1])-S[x][2]-S[y][2]
                    else: continue
                else: d=segd(*S[x][:2],*S[y][:2])-S[x][2]-S[y][2]
                if d<-.10: pen.append((int(k),x,y,round(float(d),2)))
    print(nom,'glissement max',round(float(gl),4),'| point le plus bas',round(float(sol),3),'| jambe trop courte',al,'\n   traversées',pen)
# les deux persos entre eux + ballon dans les jambes
for k in K[12:]:
    a_=[]
    for a in(m,r): a.ch.pose(a.P(float(k)),peau=False); a_.append(corps(a.ch))
    for x in a_[0]:
        for y in a_[1]:
            d=segd(*a_[0][x][:2],*a_[1][y][:2])-a_[0][x][2]-a_[1][y][2]
            if d<-.05: print('  image',k,'Mehdi',x,'/ Rayan',y,round(float(d),2))
