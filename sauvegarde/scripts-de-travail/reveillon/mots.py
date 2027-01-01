import sys; sys.argv=['x','/tmp/rv/t.wav']; exec(open('/tmp/studio/stmg3d/son.py').read().replace("os.path.dirname(os.path.abspath(__file__))+'/'","'/tmp/studio/stmg3d/'"))
print(); bv=lambda y:lp(bp(y,300,4000),4000)
for w,a,b in MOTS:
    i=slice(int(sh(a)*SR),int(sh(b)*SR)); u=rms(bv(vo)[i]); w2=rms(bv((F+m_).mean(1))[i]); 
    if u-w2<9: print(w,round(sh(a),2),'voix %.1f  reste %.1f  écart %.1f'%(u,w2,u-w2))
