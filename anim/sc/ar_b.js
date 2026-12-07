// Karim (id 5) prend son élan et frappe : le ballon part dans le noir et disparaît
function frame(t){ CAM = {x: 0, y: 2.2, z: 4.4, pit: .06, f: 1250, cy: 1180}; const tk = 1.6;
  const run = t < tk, kx = run ? lerp(-3, -.5, t/tk) : -.5, kz = run ? lerp(13, 10.5, t/tk) : 10.5;
  const A = [{id: 5, x: kx, z: kz, mode: run ? 'run' : 'idle', kick: t >= tk && t < tk + .35 ? Math.sin(Math.PI*(t - tk)/.35) : 0, mood: t > tk + .6 ? 'surprised' : 'serious', look: run ? 1 : 0},
    {id: 8, x: 2.6, z: 12, mood: t > tk + .8 ? 'surprised' : 'smile'}, {id: 10, x: -3.6, z: 14.5, mood: t > tk + .8 ? 'laugh' : 'talk'}];
  drawScene(t, A, () => { if (t < tk) ball(-.25, 0, 10.3, 0); else { const u = t - tk, al = cl(1 - (u - 1.1)/.6, 0, 1); if (al > 0){ X.globalAlpha = al; ball(-.25 + u*2.5, .3 + u*9 - 1.5*u*u, 10.3 + u*14, u); X.globalAlpha = 1; } } }); }
