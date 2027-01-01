from cherche import *
import ap5; from ap5 import essai
import cherche; cherche.m,cherche.r,cherche.b=ap5.m,ap5.r,ap5.b
def decale(v,dx,dy):
    """déplace l'image de dx,dy pixels (1080x1920) en bougeant la caméra"""
    f=unit(v['to']-v['cam']); M_=np.array((Vector(-f)).to_track_quat('Z','Y').to_matrix().to_4x4()@Matrix.Rotation(v.get('roulis',0),4,'Z')); D=np.linalg.norm(v['to']-v['cam']); k=v['lens']/24*1920/D; o=-M_[:3,0]*dx/k+M_[:3,1]*dy/k; return dict(v,cam=v['cam']+o,to=v['to']+o)
def ajuste(v,t,x=(70,935),y=(155,1545)):
    for _ in range(4):
        q=bilan(v,t,t); X=[q['r']['visage'][0],q['r']['visage'][1],q['m']['visage'][0],q['m']['visage'][1],*q['ballon'][:2]]; Y=[q['m']['visage'][2],q['r']['visage'][2],q['ballon'][3]]; k=min((x[1]-x[0])/(max(X)-min(X)),(y[1]-y[0])/(max(Y)-min(Y))); v=dict(v,lens=v['lens']*k); q=bilan(v,t,t); X=[q['r']['visage'][0],q['r']['visage'][1],q['m']['visage'][0],q['m']['visage'][1],*q['ballon'][:2]]; Y=[q['m']['visage'][2],q['r']['visage'][2],q['ballon'][3]]; v=decale(v,(x[0]+x[1])/2-(max(X)+min(X))/2,y[1]-max(Y))
    q=bilan(v,t,t); print(t,'lens %.1f'%v['lens'],'cam',v['cam'].round(2),'to',v['to'].round(2),'Mehdi %.2f Rayan %.2f'%(q['m']['haut'],q['r']['haut'])); return v
if __name__=='__main__':
    L=[(t,t,ajuste(vue(30.,.6,4.4,an,d,h,72*d/40,ro),t),'mr') for t,an,d,h,ro in((26.4,-50,40,1.8,-.12),(26.7,-54,40,1.8,-.12),(27,-54,40,1.8,-.12),(27,-60,40,1.8,-.12),(27,-48,40,1.8,-.12),(27.3,-50,40,1.8,-.12))]; essai(L,'/tmp/e4.jpg')
