// Chão da obra: relevo, pista, sarjeta, guia, calçada, rampas e raízes, tudo saindo de UMA função de altura. Sem degrau: quem usa o chão (malha, prédio, mobília, física) lê a mesma função.
import { T, C, mix, sat, sorte } from './malha.js';
const ss = (a, b, x) => { const t = sat((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export function criaChao(D){
  const ruas = D.ruas.map((r) => { let q = r.eixo.map(([x, z, y], i) => [x, z, y, ...r.meia[i]]);
    // arredonda as quinas do eixo (corte de canto, três passadas): sem isso o chão daria um saltinho em cada mudança de direção
    for (let k = 0; k < 3 && q.length > 2; k++){ const n = [q[0]]; for (let i = 0; i < q.length - 1; i++){ const a = q[i], b = q[i + 1]; if (i) n.push(a.map((v, j) => mix(v, b[j], .25))); if (i < q.length - 2) n.push(a.map((v, j) => mix(v, b[j], .75))); } n.push(q[q.length - 1]); q = n; }
    let s = 0; const p = q.map(([x, z, y, me, md], i) => { if (i) s += Math.hypot(x - q[i - 1][0], z - q[i - 1][1]); return { x, z, y, s, me, md }; }); return { ...r, p, comp: s, fx: [] }; });
  const em = D.emenda, rampas = [], arvores = (D.mobilia || []).filter((m) => m.tipo === 'arvore');
  // projeção num eixo: distância com sinal (lat > 0 = lado de x maior para quem desce a Augusta), comprimento percorrido, altura e meia pista
  function proj(r, x, z){ const P = r.p, n = P.length; let bi = 0, bt = 0, bd = 1e18;
    for (let i = 0; i < n - 1; i++){ const a = P[i], c = P[i + 1], dx = c.x - a.x, dz = c.z - a.z, ex = x - a.x, ez = z - a.z; if (i && i < n - 2){ const l = Math.sqrt(bd) + c.s - a.s; if (ex * ex + ez * ez > l * l) continue; } let t = (ex * dx + ez * dz) / (dx * dx + dz * dz); if (t < 0){ if (i || r.fecha) t = 0; } else if (t > 1 && i < n - 2) t = 1; const qx = ex - dx * t, qz = ez - dz * t, d = qx * qx + qz * qz; if (d < bd){ bd = d; bi = i; bt = t; } }
    const a = P[bi], c = P[bi + 1], l = c.s - a.s, k = bt < 0 ? 0 : bt > 1 ? 1 : bt, cr = ((x - a.x) * (c.z - a.z) - (z - a.z) * (c.x - a.x)), D = Math.sqrt(bd), me = mix(a.me, c.me, k), w = me + mix(a.md, c.md, k), e = (cr < 0 ? -D : D) + me; return { lat: cr < 0 ? -D : D, me, w, s: a.s + l * bt, y: a.y + (c.y - a.y) * (bt < 0 && bi === 0 ? 0 : bt), m: w / 2, d: Math.max(-e, e - w) }; }
  const RAIO = 4.2;
  // tudo o que se sabe de um ponto: d < 0 na pista, 0 na guia, > 0 na calçada
  function ponto(x, z){ let d = 1e9, sw = 0, sy = 0, dono = null, q = 0, dn = 0, d2 = 1e9;
    ruas.forEach((r, i) => { const p = proj(r, x, z), w = Math.pow(Math.pow(Math.max(p.d, 0), 2) + .4, -2.2) * (1 - Math.max(Math.min(p.d, 0), -3) * .5); sw += w; sy += w * p.y; if (p.d < 0) dn++; if (!dono || p.d < dono.d){ if (dono) d2 = Math.min(d2, dono.d); dono = p; q = i; } else d2 = Math.min(d2, p.d);
      d = i ? Math.max(RAIO, Math.min(d, p.d)) - Math.hypot(Math.max(RAIO - d, 0), Math.max(RAIO - p.d, 0)) : p.d; });      // união com canto arredondado: é a curva da guia na esquina
    return { d, base: sy / sw, p: dono, i: q, cruz: dn > 1 || d2 < 2.7 }; }
  const f = (z) => D.plano ? 0 : em ? ss(em.z, em.z + 9, z) : 1;
  const hPista = (x, z, q = ponto(x, z)) => q.base + f(z) * (Math.min(-q.d, 5.5) * .019 - .022 * ss(-.6, -.15, q.d));
  const rampa = (x, z, d) => { let r = 0; for (const a of rampas){ const l = Math.abs((x - a.x) * a.tx + (z - a.z) * a.tz); if (l > a.l / 2 + 1.3) continue; if (Math.hypot(x - a.x, z - a.z) > a.l / 2 + 4) continue; r = Math.max(r, (1 - ss(a.l / 2, a.l / 2 + 1.25, l)) * (1 - ss(.15, a.f, d))); } return r; };
  const hCalc = (x, z, q = ponto(x, z)) => { const d = Math.max(q.d, 0), r = rampa(x, z, d); let h = q.base + mix(.15, .012, r) + f(z) * d * .02 * (1 - r); if (!D.plano) for (const a of arvores){ const e = Math.hypot(x - a.x, z - a.z); if (e < 2.1 && e > .3){ const g = Math.atan2(z - a.z, x - a.x), am = .075 * (a.porte ?? .7); h += am * ss(2.05, .85, e) * ss(.3, .85, e) * (.45 + .55 * Math.cos(g * 3 + a.x * 7)) * ss(.05, .5, d); } } return h; };
  // chão para física e gente: pista, guia e calçada
  const altura = (x, z) => { const q = ponto(x, z); return q.d < 0 ? hPista(x, z, q) : hCalc(x, z, q); };
  for (const r of ruas) r.lotes = [];
  for (const l of D.lotes){ const c = [(l.frente[0][0] + l.frente[1][0]) / 2, (l.frente[0][1] + l.frente[1][1]) / 2], ri = Math.max(0, ruas.findIndex((r) => r.id === l.rua)), a = proj(ruas[ri], ...l.frente[0]), b = proj(ruas[ri], ...l.frente[1]); ruas[ri].lotes.push({ l, s0: Math.min(a.s, b.s), s1: Math.max(a.s, b.s), lado: Math.sign(a.lat) }); void c;
    if (l.tipo === 'estacionamento'){ const L = Math.hypot(l.frente[1][0] - l.frente[0][0], l.frente[1][1] - l.frente[0][1]), t = (L * .42 + 2.1) / L, tx = (l.frente[1][0] - l.frente[0][0]) / L, tz = (l.frente[1][1] - l.frente[0][1]) / L; let x = mix(l.frente[0][0], l.frente[1][0], t), z = mix(l.frente[0][1], l.frente[1][1], t); const p = proj(ruas[ri], x, z); x += -tz * p.d; z += tx * p.d; rampas.push({ x, z, tx, tz, l: 4.2, f: 1.5 }); } }
  // faixas de pedestre: na chegada de cada cruzamento, dos dois lados dele; com rampa nas pontas
  ruas.forEach((r, i) => ruas.forEach((o, j) => { if (i === j || o.fecha) return; for (let s = 0; s <= r.comp; s += .5){ const q = em_(r, s), p = proj(o, q.x, q.z); const d = p.d; const ant = s ? proj(o, ...Object.values(em_(r, s - .5)).slice(0, 2)).d : d; for (const lim of [4.6]) if ((ant - lim) * (d - lim) < 0) r.fx.push(s); } }));
  function em_(r, s){ for (let i = 0; i < r.p.length - 1; i++) if (s <= r.p[i + 1].s || i === r.p.length - 2){ const a = r.p[i], b = r.p[i + 1], t = (s - a.s) / (b.s - a.s); return { x: mix(a.x, b.x, t), z: mix(a.z, b.z, t), tx: (b.x - a.x) / (b.s - a.s), tz: (b.z - a.z) / (b.s - a.s), me: mix(a.me, b.me, t), md: mix(a.md, b.md, t) }; } }
  for (const r of ruas) for (const s of r.fx){ const e = em_(r, s); for (const [k, m] of [[1, e.md], [-1, e.me]]) rampas.push({ x: e.x + e.tz * k * m, z: e.z - e.tx * k * m, tx: e.tx, tz: e.tz, l: 1.8, f: 1.5 }); }
  const dentro = (x, z, folga) => { for (const l of D.lotes){ const [a, b] = l.frente, L = Math.hypot(b[0] - a[0], b[1] - a[1]), tx = (b[0] - a[0]) / L, tz = (b[1] - a[1]) / L, u = (x - a[0]) * tx + (z - a[1]) * tz, w = (x - a[0]) * -tz + (z - a[1]) * tx; if (u > folga && u < L - folga && w < -folga && w > -l.fundo + folga) return l; } return null; };
  return { D, ruas, ponto, proj, altura, hPista, hCalc, rampas, dentro, em: em_, arvores, LARG: 17 };
}
// recorta um polígono [{x,z,...escala}] deixando lo <= campo <= hi
function corta(P, c, lo, hi){ for (const [v, s] of [[lo, 1], [hi, -1]]){ if (!isFinite(v)) continue; const Q = []; for (let i = 0; i < P.length; i++){ const a = P[i], b = P[(i + 1) % P.length], da = (a[c] - v) * s, db = (b[c] - v) * s; if (da >= 0) Q.push(a); if (da * db < 0){ const t = da / (da - db), q = {}; for (const k in a) q[k] = a[k] + (b[k] - a[k]) * t; Q.push(q); } } P = Q; if (P.length < 3) return []; } return P; }
const PISOS = ['concreto', 'ladrilho', 'mosaico', 'remendo', 'granito'];
export function chao(m, ch, x0, z0, x1, z1, nd){
  const { D } = ch, st = D.plano ? [1, 2, 4, 4][nd] : nd === 0 ? .5 : nd === 1 ? 1 : 4; m.quadro(0, 0, 0, 1, 0); m.chao = 0;
  const nx = Math.round((x1 - x0) / st), nz = Math.round((z1 - z0) / st), W = nx + 1, G = new Array(W * (nz + 1)), zmin = D.emenda ? D.emenda.z : -1e9;
  const pt = (i, j) => { const k = j * W + i; if (G[k]) return G[k]; const x = x0 + i * st, z = z0 + j * st, q = ch.ponto(x, z); return (G[k] = { x, z, d: q.d, q }); };
  const eps = .05, nor = (h, x, z) => { const a = h(x + eps, z) - h(x - eps, z), b = h(x, z + eps) - h(x, z - eps), l = Math.hypot(a, 2 * eps, b); return [-a / l, 2 * eps / l, -b / l]; };
  // frame identidade: quadro(…,1,0): u = x, w = z
  const guarda = new Map(), GP = new Map(); const hn = (h, x, z) => { const k = (Math.round((x - x0) * 2000) + 5000) * 262144 + Math.round((z - z0) * 2000) + 5000 + (h === ch.hPista ? 0 : 1e12); let v = guarda.get(k); if (!v){ v = [h(x, z), nor(h, x, z)]; guarda.set(k, v); } return v; };
  const emite = (P, h, aux) => { if (P.length < 3) return; if (m.cartas) (m.cortes ||= new Set()).add(m.n); const id = P.map((p) => { const [y, n] = hn(h, p.x, p.z), a = aux(p); return m.v(p.x, y, p.z, n[0], n[1], n[2], p.x, p.z, ...a); }); for (let i = 1; i < P.length - 1; i++) m.tri(id[0], id[i + 1], id[i]); };
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++){
    const a = pt(i, j), b = pt(i + 1, j), c = pt(i + 1, j + 1), d = pt(i, j + 1), dm = Math.min(a.d, b.d, c.d, d.d); if (dm > ch.LARG || c.z <= zmin) continue;
    if (dm > .3 && ch.dentro(a.x, a.z, .35) && ch.dentro(c.x, c.z, .35) && ch.dentro(b.x, b.z, .35) && ch.dentro(d.x, d.z, .35)) continue;
    const mx = (a.x + c.x) / 2, mz = (a.z + c.z) / 2, qm = ch.ponto(mx, mz), ru = ch.ruas[qm.i];
    for (const tri of [[a, b, c], [a, c, d]]){
      let P = tri.map((p) => { const kk = qm.i + '|' + p.x + '|' + p.z; let r = GP.get(kk); if (!r){ r = ch.proj(ru, p.x, p.z); GP.set(kk, r); } return { x: p.x, z: p.z, d: p.d, s: r.s, l: r.lat, e: r.lat + r.me, m: r.m }; }); P = corta(P, 'z', zmin, Infinity); if (D.corte && P.length){ P = corta(P, 'x', ...D.corte.x); if (P.length) P = corta(P, 'z', ...D.corte.z); } if (!P.length) continue;
      const dn = Math.min(...P.map((p) => p.d)), dx = Math.max(...P.map((p) => p.d));
      if (dn < 0){ const fx = ru.fx.length ? ru.fx.reduce((k, s) => Math.abs(s - P[0].s) < Math.abs(k - P[0].s) ? s : k) : 1e4; m.mat(T.PISTA, C.ASFALTO, [ru.mao === 'dupla' ? 255 : 0, Math.ceil((ru.faixas || 2) / 2) * 20, 130], .5, qm.p.w / 40, (ru.faixas || 2) / 10); emite(corta(P, 'd', -1e9, 0), ch.hPista, (p) => [p.s, p.e, qm.cruz ? 900 : Math.max(-900, Math.min(900, p.s - fx)), p.d]); }
      if (dx > 0 && dn < 0){ // face da guia
        const Q = []; for (let k = 0; k < P.length; k++){ const e = P[k], g = P[(k + 1) % P.length]; if (e.d < 0 !== g.d < 0){ const t = e.d / (e.d - g.d); Q.push([mix(e.x, g.x, t), mix(e.z, g.z, t), mix(e.s, g.s, t)]); } } if (Q.length === 2){ let [A, B] = Q; const gx = ch.ponto(mx + .1, mz).d - ch.ponto(mx - .1, mz).d, gz = ch.ponto(mx, mz + .1).d - ch.ponto(mx, mz - .1).d, lg = Math.hypot(gx, gz) || 1, n = [-gx / lg, 0, -gz / lg]; if ((B[0] - A[0]) * n[2] - (B[1] - A[1]) * n[0] < 0) [A, B] = [B, A]; m.mat(T.PAREDE, C.GRANITO, [166, 162, 154], .55, .1); const y = (p, h) => h(p[0], p[1]); m.sem = .5; const ya = y(A, ch.hPista) - .03, yb = y(B, ch.hPista) - .03, ta = y(A, ch.hCalc), tb = y(B, ch.hCalc); m.q([A[0], ya, A[1]], [B[0], yb, B[1]], [B[0], tb, B[1]], [A[0], ta, A[1]], { n, uv: [[A[2], 0], [B[2], 0], [B[2], .15], [A[2], .15]], aux: [.4, 9, 1, .5] }); } }
      if (dx > 0){ m.mat(T.PAREDE, C.GRANITO, [176, 172, 164], .5, .1); emite(corta(P, 'd', 0, .14), ch.hCalc, () => [.4, 9, 1, .5]);
        let R = corta(P, 'd', .14, ch.LARG); if (R.length){ const lado = Math.sign(R[0].l), ls = ru.lotes.filter((o) => o.lado === lado), s0 = Math.min(...R.map((p) => p.s)), s1 = Math.max(...R.map((p) => p.s)); let resto = R; const parte = (Q, o) => { if (!Q.length) return; const id = o ? o.l.id : ru.id, r = sorte(id + 'piso'), pi = o ? (o.l.piso ? PISOS.indexOf(o.l.piso) : ({ vidro: 4, comercial: 4, atual: 0, estacionamento: 3, galeria: 2, hotel: 2 }[o.l.tipo] ?? r.escolhe([0, 1, 1, 2, 3, 3, 0], 1))) : 0, k = r.escolhe([[198, 194, 184], [186, 180, 168], [204, 196, 180]], 2); m.mat(T.CALCADA, C.CIMENTO, k, o ? sat(o.l.estado * .8 + .15) : .5, pi / 10, r(3)); emite(Q, ch.hCalc, (p) => [p.s, p.d, r(4), 1]); };
          const cand = ls.filter((o) => o.s1 > s0 && o.s0 < s1).sort((p, q) => p.s0 - q.s0); let cur = -Infinity; for (const o of cand){ if (o.s0 > cur) parte(corta(resto, 's', cur, o.s0), null); parte(corta(resto, 's', Math.max(cur, o.s0), o.s1), o); cur = Math.max(cur, o.s1); } if (cur < s1) parte(cur === -Infinity ? resto : corta(resto, 's', cur, Infinity), null); } } } }
}
