// Peças do carro com vida própria (recado EI 1, parte 2): separa a malha de cada modelo em portas, capô, tampa, para-choques, para-lamas, retrovisores, faróis, lanternas e vidros.
// Os modelos trazem muitas peças como malhas soltas: solda os vértices na mesma posição, acha os pedaços ligados e dá nome pelo lugar e tamanho. O que o modelo tem fundido na carroceria é recortado por zona.
// Função pura: roda igual no jogo e no teste. Convenção: +x frente, +y cima, +z direita.
export const TIPOS = {      // massa (kg), vida (quanto de amassado aguenta, em metros somados) e dobradiça: eixo e lado preso
  capo: { kg: 14, vida: .34, dobra: 'y0' }, tampa: { kg: 16, vida: .36, dobra: 'topo' }, portaF: { kg: 24, vida: .42, dobra: 'frente' }, portaT: { kg: 20, vida: .42, dobra: 'frente' }, chF: { kg: 5, vida: .26 }, chT: { kg: 5, vida: .26 }, paralama: { kg: 4, vida: .5 }, retro: { kg: 1.2, vida: .09 }, farol: { kg: 1.5, vida: .13, vidro: 1 }, lanterna: { kg: 1, vida: .13, vidro: 1 }, vF: { kg: 0, vida: .6, vidro: 1 }, vT: { kg: 0, vida: .2, vidro: 1 }, vL: { kg: 0, vida: .12, vidro: 1 } };
const NOME = { capo: 'capô', tampa: 'tampa traseira', portaF: 'porta da frente', portaT: 'porta de trás', chF: 'para-choque da frente', chT: 'para-choque de trás', paralama: 'para-lama', retro: 'retrovisor', farol: 'farol', lanterna: 'lanterna', vF: 'para-brisa', vT: 'vidro de trás', vL: 'vidro lateral' };
export const nomePeca = (p) => NOME[p.t] + (p.l ? (p.l < 0 ? ' esquerdo' : ' direito') : '');
function pedacos(g){
  const P = g.attributes.position.array, I = g.index.array, C = g.attributes.aCls.array, R = g.attributes.aRoda.array, nv = C.length, chave = new Map(), id = new Int32Array(nv); let n = 0;
  for (let i = 0; i < nv; i++){ const k = Math.round(P[i * 3] * 2000) + ',' + Math.round(P[i * 3 + 1] * 2000) + ',' + Math.round(P[i * 3 + 2] * 2000) + ',' + C[i]; let q = chave.get(k); if (q === undefined){ q = n++; chave.set(k, q); } id[i] = q; }
  const pai = new Int32Array(n).map((_, i) => i), ach = (a) => { while (pai[a] !== a){ pai[a] = pai[pai[a]]; a = pai[a]; } return a; }; for (let i = 0; i < I.length; i += 3){ const a = ach(id[I[i]]); pai[ach(id[I[i + 1]])] = a; pai[ach(id[I[i + 2]])] = a; }
  const G = new Map(), de = new Int32Array(I.length / 3), L = []; for (let t = 0; t < de.length; t++){ const r = ach(id[I[t * 3]]); let k = G.get(r); if (k === undefined){ k = L.length; G.set(r, k); L.push({ c: C[I[t * 3]], roda: R[I[t * 3] * 4 + 2] > 0, n: 0, a: [1e9, 1e9, 1e9], b: [-1e9, -1e9, -1e9] }); } de[t] = k; const q = L[k]; q.n++; for (let j = 0; j < 3; j++) for (let e = 0; e < 3; e++){ const x = P[I[t * 3 + j] * 3 + e]; if (x < q.a[e]) q.a[e] = x; if (x > q.b[e]) q.b[e] = x; } }
  return { L, de };
}
// carro nosso: o arquivo já diz de que peça é cada vértice (tools/carros/nosso.mjs), então não há o que adivinhar
function pelosNomes(gs, info){
  const r = info.rodas, H = info.alt, nomes = gs[0].userData.pecas, pecas = [], por = {}, ids = gs.map((g) => g && new Uint8Array(g.index.count / 3)); let xN = -9, xT = 9, W = 0;
  gs.forEach((g, k) => { if (!g) return; const P = g.attributes.position.array, C = g.attributes.aCls.array, K = g.userData.peca, I = g.index.array; for (let i = 0; i < C.length; i++) if (C[i] === 0){ xN = Math.max(xN, P[i * 3]); xT = Math.min(xT, P[i * 3]); W = Math.max(W, Math.min(Math.abs(P[i * 3 + 2]), info.larg / 2)); }
    for (let t = 0; t < ids[k].length; t++){ const n = nomes[K[I[t * 3]]]; if (!n) continue; let i = por[n]; if (i === undefined){ const [, a, b] = n.match(/^([a-zA-Z]+)(-?\d)?$/); i = por[n] = pecas.push({ t: a, l: +(b || 0), a: [1e9, 1e9, 1e9], b: [-1e9, -1e9, -1e9], tris: 0, preso: false, vale: true }) - 1; } const p = pecas[i]; p.tris++; ids[k][t] = i + 1;
      for (let j = 0; j < 3; j++) for (let e = 0; e < 3; e++){ const v = P[I[t * 3 + j] * 3 + e]; if (v < p.a[e]) p.a[e] = v; if (v > p.b[e]) p.b[e] = v; } } }); for (const p of pecas) p.centro = p.a.map((v, e) => (v + p.b[e]) / 2);
  return { pecas, ids, medidas: { xF: Math.max(...r.map((w) => w[0])), xR: Math.min(...r.map((w) => w[0])), xN, xT, W, H } }; }
export function classifica(gs, info){ if (gs[0].userData.pecas) return pelosNomes(gs, info);      // gs: [geometria opaca, geometria dos vidros]
  const r = info.rodas, xF = Math.max(...r.map((w) => w[0])), xR = Math.min(...r.map((w) => w[0])), raio = r[0][3], H = info.alt, prontos = gs.map((g) => g && pedacos(g)); let xN = -9, xT = 9, W = 0;
  for (const q of prontos) if (q) for (const p of q.L) if (p.c === 0){ xN = Math.max(xN, p.b[0]); xT = Math.min(xT, p.a[0]); if (p.n > 150) W = Math.max(W, Math.min(p.b[2], info.larg / 2)); }
  const cab = (xF + xR) / 2 - .02, pecas = [], por = {}; const peca = (t, l) => { const k = t + (l || ''); return por[k] ?? (por[k] = pecas.push({ t, l: l || 0, a: [1e9, 1e9, 1e9], b: [-1e9, -1e9, -1e9], tris: 0 }) - 1); };
  const nome = (p) => { const [x0, y0, z0] = p.a, [x1, y1, z1] = p.b, dx = x1 - x0, dy = y1 - y0, dz = z1 - z0, cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, l = (z0 + z1) / 2 < 0 ? -1 : 1, lado = Math.min(Math.abs(z0), Math.abs(z1)), fora = Math.max(Math.abs(z0), Math.abs(z1)); if (p.roda) return null;
    if (p.c === 3){ if (dz > .75 && cx > cab && cy > H * .58 && x1 < xF + .15) return ['vF']; if (dz > .75 && cx < cab && cy > H * .55 && x0 < xR + .35 && dy > .1) return ['vT']; if (dz < .45 && lado > W * .45 && cy > H * .6 && dx > .15) return ['vL', l * (cx > cab ? 1 : 2)]; }
    if (cx > xF + .12 && x0 > xF - .1 && lado > W * .25 && dz < W * .8 && y0 > H * .33 && y1 < H * .75 && (p.c === 1 || p.c === 3)) return ['farol', l];
    if (cx < xR - .1 && lado > W * .28 && dz < W * .8 && y0 > H * .33 && y1 < H * .85 && dx < .75 && (p.c === 1 || (p.c === 3 && dy < .35))) return ['lanterna', l];
    if (p.c === 3) return null;
    if (p.c === 0){
      if (x0 > xF - .62 && x1 > xF + .2 && y0 > H * .4 && y1 < H * .8 && dz > W * 1.1 && dx > .45) return ['capo'];
      if (x1 < xR + .45 && x0 < xT + .5 && y0 > H * .36 && dz > W * 1.05 && dy > .12 && p.n > 60) return ['tampa'];
      if (x0 > xF + .02 && y1 < H * .56 && dz > W * 1.1) return ['chF']; if (x1 < xR - .02 && y1 < H * .66 && dz > W * 1.1 && y0 < H * .36) return ['chT'];
      if (x0 > xR - .35 && x1 < xF - .1 && dx > .55 && dx < 1.45 && dy > H * .3 && y0 < H * .36 && lado > W * .5) return [cx > cab ? 'portaF' : 'portaT', l];
      if (x0 > xF - .75 && x1 > xF && lado > W * .5 && dx > .4 && dx < 1.35 && y1 < H * .75 && dy > .2) return ['paralama', l]; }
    if (cx < xF - .35 && cx > xF - 1.25 && y0 > H * .5 && y1 < H * .85 && dx < .4 && dz < .42 && fora > W * .93 && lado > W * .68) return ['retro', l];
    if (p.c === 2 && x0 > xF + .1 && y1 < H * .56 && dz > W * .9 && dy < .5) return ['chF']; if (p.c === 2 && x1 < xR - .1 && y1 < H * .56 && dz > W * .9) return ['chT'];
    return null; };
  const dono = prontos.map((q) => q && q.L.map((p) => { const n = nome(p); return n ? peca(n[0], n[1]) : -1; }));
  const soma = (i, a, b, n) => { const p = pecas[i]; for (let e = 0; e < 3; e++){ p.a[e] = Math.min(p.a[e], a[e]); p.b[e] = Math.max(p.b[e], b[e]); } p.tris += n; }; prontos.forEach((q, k) => q && q.L.forEach((p, i) => { if (dono[k][i] >= 0) soma(dono[k][i], p.a, p.b, p.n); }));
  // miudezas (maçaneta, friso, forro, refletor) dentro da caixa de uma peça vão junto com ela
  const ordem = ['portaF', 'portaT', 'retro', 'farol', 'lanterna', 'capo', 'tampa', 'chF', 'chT', 'paralama'];
  prontos.forEach((q, k) => q && q.L.forEach((p, i) => { if (dono[k][i] >= 0 || p.roda || p.c === 3) return; for (const t of ordem) for (let j = 0; j < pecas.length; j++){ const c = pecas[j]; if (c.t !== t || (c.c0 = c.c0 || [c.a.slice(), c.b.slice()], 0)) continue; const f = t === 'portaF' || t === 'portaT' ? [.05, .04, .1] : [.04, .04, .04]; let dentro = true; for (let e = 0; e < 3; e++) if (p.a[e] < c.c0[0][e] - f[e] || p.b[e] > c.c0[1][e] + f[e]) dentro = false; if (dentro){ dono[k][i] = j; c.tris += p.n; return; } } }));
  const ids = gs.map((g, k) => { if (!g) return null; const s = new Uint8Array(g.index.count / 3); for (let t = 0; t < s.length; t++) s[t] = dono[k][prontos[k].de[t]] + 1; return s; });
  // o que o modelo não traz solto é recortado da carroceria: triângulos da pintura (e do que está colado nela) pelo centro e pela direção
  const tem = (t, l) => { const i = por[t + (l || '')]; return i !== undefined && pecas[i].tris > (t === 'retro' ? 10 : 40); }, g = gs[0], P = g.attributes.position.array, N = g.attributes.normal.array, I = g.index.array, C = g.attributes.aCls.array, R = g.attributes.aRoda.array, corte = [];
  const zona = (t, l, f) => { if (!tem(t, l)) corte.push([peca(t, l), f]); }, cinta = H * .67;
  zona('capo', 0, (x, y, z, nx, ny) => x > xF - .3 && x < xN - .1 && y > H * .5 && y < H * .76 && ny > .55 && Math.abs(z) < W * .86);
  zona('chF', 0, (x, y, z, nx) => x > xF + raio + .04 && y < H * .42 && (nx > .1 || Math.abs(z) > W * .7)); zona('chT', 0, (x, y, z, nx) => x < xR - raio - .04 && y < H * .42 && (nx < -.1 || Math.abs(z) > W * .7));
  zona('tampa', 0, (x, y, z, nx, ny) => x < xR - .12 && y > H * .43 && y < H * .76 && Math.abs(z) < W * .74 && (nx < -.4 || ny > .5));
  const t0 = xF - raio - .16, t1 = cab + .02, t2 = xR + raio + .02;
  for (const l of [-1, 1]){ zona('portaF', l, (x, y, z, nx, ny, nz) => z * l > W * .6 && nz * l > .4 && x < t0 && x > t1 && y > H * .2 && y < cinta); zona('portaT', l, (x, y, z, nx, ny, nz) => z * l > W * .6 && nz * l > .4 && x <= t1 && x > t2 && y > H * .2 && y < cinta); zona('paralama', l, (x, y, z, nx, ny, nz) => z * l > W * .6 && nz * l > .4 && x >= t0 && x < xN - .28 && y > H * .3 && y < H * .66); }
  if (corte.length) for (let t = 0; t < ids[0].length; t++){ if (ids[0][t]) continue; const a = I[t * 3], b = I[t * 3 + 1], c = I[t * 3 + 2], cl = C[a]; if (cl === 1 || R[a * 4 + 2] > 0) continue; const m = (o, e) => (o[a * 3 + e] + o[b * 3 + e] + o[c * 3 + e]) / 3, x = m(P, 0), y = m(P, 1), z = m(P, 2), nx = m(N, 0), ny = m(N, 1), nz = m(N, 2); if (cl === 2 && Math.abs(z) < W * .75 && x < xF + .1 && x > xR - .1) continue;
    for (const [i, f] of corte) if (f(x, y, z, nx, ny, nz)){ ids[0][t] = i + 1; soma(i, [x, y, z], [x, y, z], 1); break; } }
  // peças que sobraram pequenas demais não viram peça
  // recorte em triângulos grandes (lateral lisa de Voyage e Civic) sairia serrilhado: a peça existe, amassa, mas fica presa
  const maior = new Float32Array(pecas.length); if (corte.length) for (let t = 0; t < ids[0].length; t++){ const i = ids[0][t] - 1; if (i < 0 || !/porta|paralama/.test(pecas[i].t)) continue; const a = I[t * 3], b = I[t * 3 + 1], c = I[t * 3 + 2]; for (const [p, q] of [[a, b], [b, c], [c, a]]) maior[i] = Math.max(maior[i], Math.abs(P[p * 3] - P[q * 3])); }
  const cortadas = new Set(corte.map((c) => c[0])); pecas.forEach((p, i) => { p.preso = cortadas.has(i) && /porta|paralama/.test(p.t) && maior[i] > .45; p.vale = p.tris >= 6; p.centro = p.a.map((v, e) => (v + p.b[e]) / 2); delete p.c0; }); for (const s of ids) if (s) for (let t = 0; t < s.length; t++) if (s[t] && !pecas[s[t] - 1].vale) s[t] = 0;
  return { pecas, ids, medidas: { xF, xR, xN, xT, W, H } };
}
