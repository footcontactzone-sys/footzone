// Karim, le Roberto Carlos du bâtiment B : élan, frappe, le ballon part dans le noir
function frame(t){ CAM = {x: -.6, y: 1.6, z: 6.4, pit: .03, f: 1400, cy: 1080}; const tk = 1.7;
  const run = t < tk, kx = run ? lerp(-2.6, -.6, t/tk) : -.6, kz = run ? lerp(12, 9.6, t/tk) : 9.6;
  drawScene(t, [{id: 5, x: kx, z: kz, mode: run ? 'run' : 'idle', look: run ? 1 : 0, kick: t >= tk && t < tk + .35 ? Math.sin(Math.PI*(t - tk)/.35) : 0, mood: t > tk + .5 ? 'laugh' : 'angry'}],
    () => { if (t < tk) ball(-.35, 0, 9.4, 0); else { const u = t - tk, al = cl(1 - (u - 1)/.5, 0, 1); if (al > 0){ X.globalAlpha = al; ball(-.35 + u*2, .3 + u*8 - 1.3*u*u, 9.4 + u*16, u); X.globalAlpha = 1; } } }); }
