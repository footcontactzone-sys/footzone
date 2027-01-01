import verif_croise as VC
exec(open(ICI0+'/plans.py').read(),globals()); src_=open(ICI0+'/jeu.py').read()
for w in ((-.62,-1.20,-1.28),(-.62,-1.12,-1.38),(-.70,-1.16,-1.45),(-.55,-1.16,-1.34),(-.50,-1.22,-1.30)):
    exec(src_.replace("(-.62,-1.34,-1.22)",repr(w)),JM.__dict__); JEU.clear(); r=[]
    for k in range(57,72): plan('K',k); bpy.context.view_layer.update(); r+=[(k,q[2],round(q[5],1)) for q in VC.verifie({'karim':VC.capture(P_['karim'])},dit=False)]
    print('KK2',w,r,flush=True)
