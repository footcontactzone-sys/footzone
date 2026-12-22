"""contrôle numérique d'une scène : contacts, glissements, traversées. controle(acteurs, ballon, temps des touches, images)"""
from mouvement import *
def segd(a,b,c,d):
    u,v,w=b-a,d-c,a-c; A_,B_,C_,D_,E_=u@u,u@v,v@v,u@w,v@w; q=max(A_*C_-B_*B_,1e-9); s=np.clip((B_*E_-C_*D_)/q,0,1); t=np.clip((B_*s+E_)/C_,0,1); s=np.clip((B_*t-D_)/A_,0,1); return np.linalg.norm(a+u*s-c-v*t)
def corps(ch):
    W=lambda b,p:np.array(ch.B[b]@Vector(p)); J=ch.J; sw=ch.c['type']=='sweat'; S={}
    for sd in(-1,1):
        n='D' if sd<0 else 'G'; S['cuisse'+n]=(W(('th',sd),J['h',sd]),W(('th',sd),J['k',sd]),.36 if sw else .33); S['tibia'+n]=(W(('sh',sd),J['k',sd]),W(('sh',sd),J['a',sd]),.29 if sw else .22)
        F=ch.world['f',sd]; q=lambda p:F[:3,:3]@A(*p)+F[:3,3]; S['pied'+n]=(q((0,.25,-.15)),q((0,-.85,-.2)),.27); e,w=W(('fore',sd),J['e',sd]),W(('fore',sd),J['w',sd]); S['avbras'+n]=(e,w+unit(w-e)*.35,.27 if sw else .19)
    S['torse']=(W('chest',(0,0,7.5)),W('pelvis',(0,0,5.7)),.62 if sw else .52); S['tete']=(np.array(ch.HD@Vector((0,0,.2))),np.array(ch.HD@Vector((0,0,-.4))),.60); return S

def controle(acteurs,b,touches,K,dit=print):
    ok=True; prev={}
    for a in acteurs:
        gl=0; pen=[]; court=[]; bal=[]; lst=[]
        for k in K:
            P=a.P(float(k)); a.ch.pose(P,peau=False); S=corps(a.ch)
            for sd in(-1,1):
                an,pi,cp,ap_=a.pied(sd,float(k)); F=a.ch.world['f',sd]; e=float(np.linalg.norm(F[:3,3]-an)); tp=F[:3,:3]@A(0,-.50,-a.sol)+F[:3,3]
                if ap_:
                    if e>.03: court.append((float(k),sd,round(e,2)))
                    key=(id(a),sd,next(x['on'] for x in a.ap[sd] if x['on']<=k<=x['off'])); gl=max(gl,float(np.linalg.norm((tp-prev[key])[:2])) if key in prev else 0); prev[key]=tp
                if b is not None:
                    d=float(np.linalg.norm(points_pied(a.ch,sd,P)-b.pos(float(k)),axis=1).min()-RB)
                    if d<-.03: bal.append((float(k),sd,round(d,2)))
                    if abs(d)<.03: lst.append(float(k))
            N=list(S)
            for i in range(len(N)):
                for j in range(i+1,len(N)):
                    x,y=N[i],N[j]
                    if x[-1]==y[-1] and x[:-1]!='torse' and {x[:-1],y[:-1]} in({'cuisse','tibia'},{'tibia','pied'}) or 'torse' in(x,y) and ('cuisse' in x+y or 'tete' in x+y): continue
                    if {x,y}=={'cuisseD','cuisseG'}: d=segd(S[x][0]*.45+S[x][1]*.55,S[x][1],S[y][0]*.45+S[y][1]*.55,S[y][1])
                    else: d=segd(*S[x][:2],*S[y][:2])
                    d-=S[x][2]+S[y][2]
                    if d<-.10: pen.append((float(k),x,y,round(float(d),2)))
        dit('  %s : glissement max %.1f mm | touches %s | pied dans le ballon %s | jambe trop courte %s | traversées %s'%(a.ch.n,gl/10.2*1800,sorted({round(t) for t in lst}&{round(t) for t in touches}),bal,court,pen)); ok&=not(bal or court or pen) and gl<.06
    return ok
