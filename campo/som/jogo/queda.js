// Moto que cai e corpo que escorrega, para o ouvido. Só lê, e não espera aviso: a moto caiu quando a matriz dela deita, bateu quando perde velocidade de repente, raspa enquanto anda deitada.
//   const Q = criaQueda(som, { life, dirigir });   Q.quadro(dt, O, { molha });   Q.fila(s) → true se tratou;   Q.motor(c) → quanto o motor dela ainda vive (0 a 1) e o giro
// Serve para a moto do jogador (sistemas/jogo/moto.js) e para as do trânsito quando a Física as soltar. Nomes em campo/som/NOMES.md, seção 9.
const lim = (x, a, b) => x < a ? a : x > b ? b : x, sm = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
// quanto ela está em pé: 1 de pé, 0 deitada. A escala da matriz não conta
export function emPe(c){ const e = c.fis && c.fis.elements; if (!e) return 1; const n = Math.hypot(e[4], e[5], e[6]); return n > 1e-6 && isFinite(n) ? Math.abs(e[5] / n) : 1; }
export function criaQueda(som, { life, dirigir, acaso = Math.random, alcance = 90 } = {}){
  const tem = new Set(som.eventos()), est = { quedas: 0, pancadas: 0, eventos: [] }, E = new Map(), C = new Map();
  const toca = (ev, p) => { if (!tem.has(ev)) return; est.eventos.unshift(ev); if (est.eventos.length > 30) est.eventos.pop(); som.toca(ev, p); };
  function laco(s, k, vol, p){ let f = s.L[k]; if (!tem.has(k) || vol < .012){ if (f){ f.para(.18); delete s.L[k]; } return; } if (!f){ f = s.L[k] = som.fonte(k, { ...p, vol: 0 }); f.tau = .05; } f.poe({ ...p, vol }); }
  const larga = (s) => { for (const k in s.L) s.L[k].para(.25); s.L = {}; };
  // f de 0 a 1: 3 m/s é um tombo parado, 14 m/s em diante é queda feia
  function cai(c, s, v){ const f = sm(1.5, 14, v), p = { x: c.x, y: .35, z: c.z }; est.quedas++; s.t = 0; s.v0 = v; s.assenta = false; s.pancada = .25; toca('moto-tomba', { ...p, vol: .55 + .45 * f, tom: 1.04 - .1 * f }); if (f > .12) toca('moto-cai', { ...p, vol: .35 + .75 * f, atraso: .015, validade: .4 }); if (v > 1.5) toca('roda-livre', { ...p, y: .5, vol: .25 + .5 * f, atraso: .45, validade: 1.5 });
    // o piloto: baque do corpo e, forte, o capacete no chão
    if (c.semMotorista === false){ toca('corpo-cai', { ...p, vol: .35 + .6 * f, atraso: .1 + .12 * f, validade: .6 }); if (f > .3) toca('capacete-bate', { ...p, vol: .3 + .6 * f, atraso: .2 + .2 * f, validade: .8 }); } }
  function moto(c, dt, molha){ let s = E.get(c); const a = emPe(c), dx = s ? c.x - s.x : 0, dz = s ? c.z - s.z : 0, salto = Math.hypot(dx, dz) > 6; if (!s || salto){ if (s) larga(s); E.set(c, s = { L: {}, x: c.x, z: c.z, v: Math.abs(c.v || 0), pico: Math.abs(c.v || 0), caida: a < .3, t: 99, v0: 0, assenta: true, pancada: 0, ux: 0, uz: 0 }); return s; }
    const v = Math.hypot(dx, dz) / Math.max(dt, .004); s.x = c.x; s.z = c.z; s.t += dt; s.pancada -= dt;
    if (!s.caida){ s.v = v; s.pico = Math.max(v, s.pico * Math.exp(-dt * 2.2), Math.min(Math.abs(c.v || 0), 60)); if (a < .3){ s.caida = true; cai(c, s, s.pico); } return s; }
    if (a > .8){ s.caida = false; s.pico = v; larga(s); return s; }
    // deitada: perdeu velocidade de uma vez, bateu em guia, carro ou poste
    const perdeu = s.v - v; if (perdeu > 2.2 && s.pancada <= 0 && s.t > .2){ s.pancada = .22; est.pancadas++; toca('moto-cai', { x: c.x, y: .4, z: c.z, vol: lim(perdeu / 9, .3, 1), tom: .95 + .1 * acaso(), validade: .3 }); } s.v += (v - s.v) * Math.min(1, dt * 14);
    const r = sm(.35, 9, s.v), agua = lim(molha, 0, 1); laco(s, 'moto-raspa', Math.pow(r, .65) * (1 - .3 * agua), { x: c.x, y: .15, z: c.z, vx: dx / Math.max(dt, .004), vz: dz / Math.max(dt, .004), tom: lim(.72 + s.v / 34, .72, 1.35) * (1 - .06 * agua) });
    if (!s.assenta && s.t > .35 && s.v < .5){ s.assenta = true; toca('moto-assenta', { x: c.x, y: .2, z: c.z, vol: .4 + .3 * sm(2, 12, s.v0), validade: .5 }); } return s; }
  // corpo que escorrega no chão: os bonecos da Física que já existem no jogo
  function corpos(dt){ const L = dirigir && dirigir.bonecos; const vivos = new Set(); if (L) for (const b of L){ const p = life.peds[b.i]; if (!p || b.parado) continue; vivos.add(b.i); let s = C.get(b.i); if (!s) C.set(b.i, s = { L: {} }); const v = +b.v || 0, chao = b.y === undefined || b.y < .45; laco(s, 'corpo-escorrega', chao ? sm(.8, 7, v) * .8 : 0, { x: p.x, y: .15, z: p.z, tom: lim(.8 + v / 25, .8, 1.3) }); } for (const [i, s] of C) if (!vivos.has(i)){ larga(s); C.delete(i); } }
  let tL = 0; const perto = [];
  return { est, get motos(){ return E.size; },
    // o motor de quem caiu: a mão torce o acelerador no tombo, o giro sobe, e o motor morre afogado
    motor(c){ const s = E.get(c); if (!s || !s.caida) return null; return s.t < .5 ? { vol: 1, giro: 1 + .9 * Math.sin(Math.min(1, s.t / .5) * Math.PI) } : s.t < 1.15 ? { vol: 1 - sm(.55, 1.15, s.t), giro: 1 - .45 * sm(.5, 1.1, s.t) } : { vol: 0, giro: .5 }; },
    quadro(dt, O, { molha = 0 } = {}){ if ((tL -= dt) <= 0){ tL = .25; perto.length = 0; for (const c of life.vehicles) if (c.type === 4 && Math.abs(c.x - O.x) < alcance && Math.abs(c.z - O.z) < alcance) perto.push(c); for (const [c, s] of E) if (!perto.includes(c)){ larga(s); E.delete(c); } } for (const c of perto) moto(c, dt, molha); corpos(dt); },
    fila(s){ const p = { x: s.x, y: s.y ?? .5, z: s.z }, v = s.v ?? (s.f ?? .7) * 9;
      if (s.tipo === 'moto_bateu' || s.tipo === 'motoBateu'){ let q = null; for (const [c, e] of E) if (Math.hypot(c.x - s.x, c.z - s.z) < 2) q = e; if (q){ if (q.pancada > 0) return true; q.pancada = .22; } est.pancadas++; toca('moto-cai', { ...p, vol: lim(v / 11, .3, 1.1), validade: .4 }); return true; }
      if (s.tipo === 'corpoBateu' || s.tipo === 'corpo'){ if (v < 1) return true; toca(s.capacete && /cabec/.test(s.peca || '') ? 'capacete-bate' : 'corpo-cai', { ...p, vol: lim(v / 9, .2, 1), validade: .4 }); return true; } return false; },
    para(){ for (const s of [...E.values(), ...C.values()]) larga(s); E.clear(); C.clear(); } }; }
