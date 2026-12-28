// malha.js: prepara a malha de um modelo para amassar. Roda uma vez por modelo e fica guardado; todos os carros iguais dividem.
//  1. divide triângulo comprido da chapa (aresta de até 4,5 cm): sem vértice não há dobra
//  2. junta vértices no mesmo lugar, para a normal nova não abrir emenda
//  3. monta a armação: uma grade de nós de uns 24 cm com barras que esmagam e não voltam, e prende cada vértice na célula dele
import { fichaVertice } from './materiais.js';
import { pontos } from './cofre.js';
const FINO = { pintura: .10, plastico: .13, vidro: .14, lanterna: .14, lente: .14, forro: .40, preto: .50, placa: .10 };      // o Tor já vem com aresta curta: só parte o que passar disto
const DENTRO = /^(forro|painel|painel_claro|tecido2?|carpete|preto|preto_liso|disco|borracha|refletor|cromado|bulbo|farol_fundo|aro_escuro|aco|cinza|motor_bloco|motor_tampa|radiador|escape|bateria_polo|reservatorio|pintura_fosca)$/;
const MOLE = { pintura: 1, plastico: .45, forro: .5, preto: .5, carpete: .4, placa: 0, cromado: .3, vidro: 0, serigrafia: 0, lente: 0, lanterna: 0, espelho: 0, fresta: 0 };

// chapa plana recortada vem com triângulo-agulha (um fio de 80 cm por 2 mm), que não dobra: rasga em listras. Aqui a diagonal de cada par de triângulos no mesmo plano é trocada
// quando a outra é melhor (Delaunay). Não cria nem move vértice, então o carro parado fica idêntico
export function vira(p, idx, voltas = 6){ const nt = idx.length / 3, sub = (a, b) => [p[a * 3] - p[b * 3], p[a * 3 + 1] - p[b * 3 + 1], p[a * 3 + 2] - p[b * 3 + 2]], cz = (u, v) => [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], pt = (u, v) => u[0] * v[0] + u[1] * v[1] + u[2] * v[2];
  for (let q = 0; q < voltas; q++){ const E = new Map(), suja = new Uint8Array(nt); let mexeu = 0; for (let t = 0; t < nt; t++) for (let e = 0; e < 3; e++){ const a = idx[t * 3 + e], b = idx[t * 3 + (e + 1) % 3], k = a < b ? a * 1e7 + b : b * 1e7 + a, o = E.get(k); if (o === undefined){ E.set(k, t * 3 + e); continue; } if (o < 0) continue; E.set(k, -1); const t2 = (o / 3) | 0, e2 = o % 3; if (t2 === t || suja[t] || suja[t2] || idx[o] !== b) continue; const c = idx[t * 3 + (e + 2) % 3], d = idx[t2 * 3 + (e2 + 2) % 3]; if (c === d) continue;
        const ac = sub(a, c), bc = sub(b, c), ad = sub(a, d), bd = sub(b, d), n1 = cz(ac, bc), n2 = cz(bd, ad), l1 = Math.hypot(...n1), l2 = Math.hypot(...n2), s1 = pt(ac, bc), s2 = pt(ad, bd); if (s1 * l2 + s2 * l1 >= -1e-12 * 1) continue;      // cotangentes somam positivo: já está bom
        const lb = sub(a, b), L = Math.hypot(...lb); if (L < .004) continue; const m = l1 > l2 ? n1 : n2, lm = Math.max(l1, l2); if (lm < 1e-9) continue; const dc = sub(d, c), alt = Math.abs(pt(dc, m)) / lm; if (alt > .0004) continue;      // só no mesmo plano (0,4 mm)
        const f1 = cz(sub(a, c), sub(d, c)), f2 = cz(sub(d, c), sub(b, c)); if (pt(f1, m) <= 1e-9 * lm || pt(f2, m) <= 1e-9 * lm) continue; idx[t * 3] = c; idx[t * 3 + 1] = a; idx[t * 3 + 2] = d; idx[t2 * 3] = c; idx[t2 * 3 + 1] = d; idx[t2 * 3 + 2] = b; suja[t] = suja[t2] = 1; mexeu++; }
    if (!mexeu) break; } return idx; }

// divide todas as arestas acima de L, em passadas, sem deixar emenda: a regra depende só do tamanho da aresta, então dois triângulos vizinhos decidem igual
function divide(P, N, T, I, L, plana){
  let p = Array.from(P), n = Array.from(N), t = Array.from(T), idx = Array.from(I); if (plana) vira(p, idx); const L2 = L * L;
  for (let volta = 0; volta < 5; volta++){ const meio = new Map(), nova = []; let mexeu = false; const nv = 1e7;
    const m = (a, b) => { const dx = p[a * 3] - p[b * 3], dy = p[a * 3 + 1] - p[b * 3 + 1], dz = p[a * 3 + 2] - p[b * 3 + 2]; if (dx * dx + dy * dy + dz * dz <= L2) return -1; const k = a < b ? a * nv + b : b * nv + a; let r = meio.get(k); if (r === undefined){ r = p.length / 3; meio.set(k, r); for (let c = 0; c < 3; c++) p.push((p[a * 3 + c] + p[b * 3 + c]) / 2); const x = n[a * 3] + n[b * 3], y = n[a * 3 + 1] + n[b * 3 + 1], z = n[a * 3 + 2] + n[b * 3 + 2], l = Math.hypot(x, y, z); if (l < .05) n.push(n[a * 3], n[a * 3 + 1], n[a * 3 + 2]); else n.push(x / l, y / l, z / l); t.push((t[a * 2] + t[b * 2]) / 2, (t[a * 2 + 1] + t[b * 2 + 1]) / 2); } return r; };
    for (let i = 0; i < idx.length; i += 3){ const a = idx[i], b = idx[i + 1], c = idx[i + 2], x = m(a, b), y = m(b, c), z = m(c, a), k = (x >= 0 ? 1 : 0) + (y >= 0 ? 2 : 0) + (z >= 0 ? 4 : 0); if (!k){ nova.push(a, b, c); continue; } mexeu = true;
      if (k === 7) nova.push(a, x, z, x, b, y, z, y, c, x, y, z); else if (k === 1) nova.push(a, x, c, x, b, c); else if (k === 2) nova.push(b, y, a, y, c, a); else if (k === 4) nova.push(c, z, b, z, a, b); else if (k === 3) nova.push(x, b, y, a, x, y, a, y, c); else if (k === 6) nova.push(y, c, z, b, y, z, b, z, a); else nova.push(z, a, x, c, z, x, c, x, b); }
    idx = nova; if (!mexeu) break; if (plana) vira(p, idx, 3); }
  return { p, n, t, idx }; }

export const fazCelula = ({ nx, ny, nz, hx, hy, hz, x0, y0, z0 }) => (x, y, z, w, o) => { let a = (x - x0) / hx, b = (y - y0) / hy, c = (z - z0) / hz; const i = Math.max(0, Math.min(nx - 2, Math.floor(a))), j = Math.max(0, Math.min(ny - 2, Math.floor(b))), k = Math.max(0, Math.min(nz - 2, Math.floor(c))); w[o] = a - i; w[o + 1] = b - j; w[o + 2] = c - k; return (k * ny + j) * nx + i; };
export function prepara(mod, { fator } = {}){ fator ??= mod.triangulos > 60000 ? 1 : mod.triangulos > 20000 ? 1.8 : 2.8;      // modelo de longe divide menos
  if (mod.preparado) return mod.preparado; const F = mod.ficha, S = { F, pecas: new Map() };
  // ---------- armação
  const h = .24, cx = mod.caixa, x0 = Math.min(cx.min.x, -F.larg / 2) - .02, y0 = cx.min.y - .02, z0 = cx.min.z - .03, X = Math.max(cx.max.x, F.larg / 2) + .02 - x0, Y = cx.max.y + .02 - y0, Z = cx.max.z + .03 - z0, nx = Math.max(4, Math.round(X / h)) + 1, ny = Math.max(4, Math.round(Y / h)) + 1, nz = Math.max(6, Math.round(Z / h)) + 1, hx = X / (nx - 1), hy = Y / (ny - 1), hz = Z / (nz - 1), nn = nx * ny * nz, id = (i, j, k) => (k * ny + j) * nx + i;
  const A = S.armacao = { nx, ny, nz, hx, hy, hz, x0, y0, z0, nn, R: new Float32Array(nn * 3), w: new Float32Array(nn), cheio: new Uint8Array(nn) };
  const celula = fazCelula(A); A.celula = celula; A.canto = [0, 1, nx, nx + 1, nx * ny, nx * ny + 1, nx * ny + nx, nx * ny + nx + 1];
  // ---------- peças
  for (const [nome, d] of mod.pecas){
    const rigida = /^(roda|calota)_/.test(nome), Pp = [], Np = [], Tp = [], Ip = [], grupos = [], Cp = [], Mp = [], mole = [], den = []; let base = 0;
    for (const { mat, g } of d.partes){ const at = g.attributes, L = fator > 1 && !/^(pintura|plastico|vidro|parabrisa)$/.test(mat) ? 9 : (FINO[mat] || .8) * fator; const q = rigida ? { p: at.position.array, n: at.normal.array, t: at.uv.array, idx: g.index.array } : divide(at.position.array, at.normal.array, at.uv.array, g.index.array, L, fator === 1 && (mat === 'pintura' || mat === 'plastico'));
      grupos.push({ mat, start: Ip.length, count: q.idx.length, v0: base, v1: base + q.p.length / 3 }); for (let i = 0; i < q.idx.length; i++) Ip.push(q.idx[i] + base); for (let i = 0; i < q.p.length; i++){ Pp.push(q.p[i]); Np.push(q.n[i]); } for (let i = 0; i < q.t.length; i++) Tp.push(q.t[i]);
      const f = fichaVertice(mat, nome), mo = MOLE[mat] ?? .25; for (let i = 0; i < q.p.length / 3; i++){ Cp.push(...f.cor); Mp.push(...f.mat); mole.push(mo); den.push(DENTRO.test(mat) ? 1 : 0); } base += q.p.length / 3; }
    const n = base, o = { nome, rigida, n, grupos, P0: new Float32Array(Pp), N0: new Float32Array(Np), uv: new Float32Array(Tp), idx: new Uint32Array(Ip), cor: new Float32Array(Cp), mat: new Float32Array(Mp), mole: new Float32Array(mole), dentro: new Uint8Array(den), cel: new Uint32Array(n), wt: new Float32Array(n * 3), grp: new Uint32Array(n), borda: new Float32Array(n).fill(1), caixa: d.caixa };
    const chaves = new Map(); let ng = 0; for (let i = 0; i < n; i++){ const x = o.P0[i * 3], y = o.P0[i * 3 + 1], z = o.P0[i * 3 + 2]; o.cel[i] = celula(x, y, z, o.wt, i * 3); const k = (Math.round((x + 4) * 1e4) * 131072 + Math.round((y + 1) * 1e4)) * 131072 + Math.round((z + 6) * 1e4); let g = chaves.get(k); if (g === undefined){ g = ng++; chaves.set(k, g); } o.grp[i] = g; }
    o.ng = ng; o.G0 = new Float32Array(ng * 3); normais(o, o.P0, o.G0); o.celulas = new Uint32Array(new Set(o.cel)); S.pecas.set(nome, o);
    // distância até a borda, só para o que quebra como vidro
    for (const g of grupos) if (/^(vidro|lente|lente_re|lanterna)$/.test(g.mat)){ const cont = new Map(); for (let i = g.start; i < g.start + g.count; i += 3) for (let k = 0; k < 3; k++){ const a = o.grp[o.idx[i + k]], b = o.grp[o.idx[i + (k + 1) % 3]], c = a < b ? a * 1e7 + b : b * 1e7 + a; const e = cont.get(c); if (e) e.n++; else cont.set(c, { n: 1, a: o.idx[i + k], b: o.idx[i + (k + 1) % 3] }); }
      const pts = []; for (const e of cont.values()) if (e.n === 1) for (const t of [0, .5]) pts.push([0, 1, 2].map((c) => o.P0[e.a * 3 + c] * (1 - t) + o.P0[e.b * 3 + c] * t)); for (let v = g.v0; v < g.v1; v++){ let m = 1; for (const p of pts){ const q = (p[0] - o.P0[v * 3]) ** 2 + (p[1] - o.P0[v * 3 + 1]) ** 2 + (p[2] - o.P0[v * 3 + 2]) ** 2; if (q < m) m = q; } o.borda[v] = Math.sqrt(m); } }
    if (!rigida && nome !== 'volante') for (let i = 0; i < n; i++) for (const c of A.canto) A.cheio[o.cel[i] + c] = 1; }
  // amostras de contato: pontos da casca de fora, um a cada uns 9 cm
  { const visto = new Set(), L = []; for (const o of S.pecas.values()) if (!o.rigida && !/^(volante|vidro_l0)/.test(o.nome)) for (const g of o.grupos) if (/^(pintura|plastico|vidro|lente|lanterna|disco|preto|aco|radiador|motor_bloco)$/.test(g.mat)) for (let v = g.v0; v < g.v1; v++){ const k = [0, 1, 2].map((c) => Math.round(o.P0[v * 3 + c] / .11)).join(); if (visto.has(k)) continue; visto.add(k); L.push([o, v]); }
    S.amostras = L; }
  // ---------- nós: massa e rigidez por zona. A célula dos ocupantes é presa; é dela que tudo se mede
  const zF = F.rodas.f_e.z - .43, zT = F.rodas.t_e.z + .12, hw = F.larg / 2, M = F.caixas?.motor || pontos(F).motor; A.zF = zF; A.zT = zT; const rig = new Float32Array(nn);
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++){ const q = id(i, j, k), x = x0 + i * hx, y = y0 + j * hy, z = z0 + k * hz; A.R.set([x, y, z], q * 3); const ax = Math.abs(x) / hw, dentro = z < zF && z > zT, motor = Math.abs(x - M.c[0]) < M.m[0] + .08 && Math.abs(y - M.c[1]) < M.m[1] + .08 && Math.abs(z - M.c[2]) < M.m[2] + .08;
    const nucleo = dentro && ax < .56 && y < F.alt * .62 && z < zF - .08 && z > zT + .1; let w = 1, r = .32; if (dentro){ r = y > F.alt * .66 ? .62 : ax > .8 ? .50 : .8; w = .55; } if (motor){ r = .95; w = .16; } else if (!dentro && ax > .35 && ax < .75 && y > F.alt * .2 && y < F.alt * .42) r = .48;      // longarinas
    if (!A.cheio[q]) r = .12; if (nucleo) w = 0; A.w[q] = w; rig[q] = r; }
  const B = []; const liga = (a, b) => { B.push([a, b]); }; for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++){ const a = id(i, j, k), X1 = i + 1 < nx, Y1 = j + 1 < ny, Z1 = k + 1 < nz; if (X1) liga(a, id(i + 1, j, k)); if (Y1) liga(a, id(i, j + 1, k)); if (Z1) liga(a, id(i, j, k + 1));
    if (X1 && Y1){ liga(a, id(i + 1, j + 1, k)); liga(id(i + 1, j, k), id(i, j + 1, k)); } if (X1 && Z1){ liga(a, id(i + 1, j, k + 1)); liga(id(i + 1, j, k), id(i, j, k + 1)); } if (Y1 && Z1){ liga(a, id(i, j + 1, k + 1)); liga(id(i, j + 1, k), id(i, j, k + 1)); } }
  const b = B.filter(([p, q]) => A.w[p] + A.w[q] > 0), nb = b.length; Object.assign(A, { nb, a: new Uint32Array(nb), b: new Uint32Array(nb), L0: new Float32Array(nb), k: new Float32Array(nb), esc: new Float32Array(nb) });
  b.forEach(([p, q], i) => { A.a[i] = p; A.b[i] = q; A.L0[i] = Math.hypot(A.R[p * 3] - A.R[q * 3], A.R[p * 3 + 1] - A.R[q * 3 + 1], A.R[p * 3 + 2] - A.R[q * 3 + 2]); const r = Math.sqrt(rig[p] * rig[q]); A.k[i] = .25 + .75 * r; A.esc[i] = .008 + .05 * r * r; });
  let t = 0; for (const o of S.pecas.values()) t += o.idx.length / 3; S.triangulos = t; return mod.preparado = S; }

// soma das normais das faces por lugar
export function normais(o, P, G, usa){ G.fill(0); const I = o.idx, g = o.grp; for (let i = 0; i < I.length; i += 3){ const a = I[i], b = I[i + 1], c = I[i + 2], a3 = a * 3, b3 = b * 3, c3 = c * 3, x1 = P[b3] - P[a3], y1 = P[b3 + 1] - P[a3 + 1], z1 = P[b3 + 2] - P[a3 + 2], x2 = P[c3] - P[a3], y2 = P[c3 + 1] - P[a3 + 1], z2 = P[c3 + 2] - P[a3 + 2], x = y1 * z2 - z1 * y2, y = z1 * x2 - x1 * z2, z = x1 * y2 - y1 * x2; for (const v of [g[a] * 3, g[b] * 3, g[c] * 3]){ G[v] += x; G[v + 1] += y; G[v + 2] += z; } } }
