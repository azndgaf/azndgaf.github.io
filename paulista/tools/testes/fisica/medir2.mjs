// O que o recado ED deixou sem teste: molhado, ladeira, ônibus e micro, e volante com freio no fundo. uso: node medir2.mjs ./novo.mjs
import init from 'jolt-physics'; const J = await init(); const M = await import(process.argv[2]); const { MundoV, Carro, FICHAS } = M;
const D = { 'fiat-uno': [3.69,1.55,1.445,2.36,1.33,.281], 'vw-voyage': [4.215,1.656,1.462,2.465,1.42,.301], 'hyundai-hb20': [4.015,1.72,1.47,2.53,1.50,.302], 'renault-logan': [4.29,1.74,1.534,2.63,1.47,.311], 'honda-civic': [4.49,1.755,1.45,2.70,1.50,.316], 'toyota-corolla-cross': [4.46,1.825,1.62,2.64,1.56,.344], 'hyundai-creta': [4.30,1.79,1.62,2.61,1.56,.338], 'onibus-ecoss': [12.5,2.55,3.33,6.1,2.1,.5], 'micro-micruss': [8.4,2.35,2.95,4.4,1.95,.42] };
const dt = 1/120; let ant; const linhas = [];
for (const id in D){ const [len,larg,alt,ee,bi,r] = D[id], novo = (piso = 1, rampa = 0) => { if (ant){ ant[1].tira(); ant[0].destroi(); } const m = new MundoV(J); m.estatico(-600,6000,-1,0,-300,300); const c = new Carro(m, { id, len, larg, alt }, [[ee/2,0,-bi/2,r],[ee/2,0,bi/2,r],[-ee/2,0,-bi/2,r],[-ee/2,0,bi/2,r]], 0,.05,0,0); c.piso = piso; for (let i = 0; i < 120; i++){ c.comando(0,0,0,0,dt); m.passo(dt); }
    if (rampa){ const a = Math.atan(rampa), S = Object.values(m).find((o) => o && typeof o.SetGravity === 'function'); S.SetGravity(new J.Vec3(-9.81*Math.sin(a), -9.81*Math.cos(a), 0)); } ant = [m, c]; return [m, c]; };
  const pes = FICHAS[id].massa > 5000, ate = (m, c, k) => { let t = 0; while (c.v*3.6 < k && t < 90){ c.comando(1,0,0,0,dt); m.passo(dt); t += dt; } return t; };
  const freia = (alvo, piso, vol = 0) => { const [m, c] = novo(piso); ate(m, c, alvo + 1); if (c.v*3.6 < alvo - 1) return ['-', 0, 0]; while (c.v*3.6 > alvo){ c.comando(0,0,0,0,dt); m.passo(dt); } const a = c.estado(); let t = 0, tr = 0, n = 0; while (c.v > .3 && t < 25){ c.comando(0,1,vol,0,dt); m.passo(dt); t += dt; n++; if (c.estado().rodas[0].trav) tr++; } const b = c.estado(); return [+(Math.hypot(b.x-a.x, b.z-a.z)).toFixed(1), Math.round(tr/n*100), +(b.z-a.z).toFixed(1)]; };
  const L = { carro: id }, K = pes ? 60 : 100; const s = freia(K, 1), w = freia(K, .7), v = freia(pes ? 50 : 80, 1, .3);
  L['freia de'] = K; L['seco m'] = s[0]; L['molh m'] = w[0]; L['molh trava%'] = w[1]; L['desvia freando m'] = v[2];
  { const [m, c] = novo(); L['0-60'] = +ate(m, c, 60).toFixed(1); } { const [m, c] = novo(.7); L['0-60 molh'] = +ate(m, c, 60).toFixed(1); }
  { const [m, c] = novo(1, .12); L['0-40 rampa12%'] = +ate(m, c, 40).toFixed(1); }
  { const [m, c] = novo(1, .12); const x = c.estado().x; for (let i = 0; i < 360; i++){ c.comando(0,1,0,0,dt); m.passo(dt); } L['segura na rampa m'] = +(c.estado().x - x).toFixed(2); }
  { const [m, c] = novo(1, .12); const x = c.estado().x; for (let i = 0; i < 360; i++){ c.comando(0,0,0,1,dt); m.passo(dt); } L['freio mao rampa m'] = +(c.estado().x - x).toFixed(2); }
  { const [m, c] = novo(); ate(m, c, 999); L.vmax = Math.round(c.v*3.6); }
  linhas.push(L); }
console.table(linhas); process.exit(0);
