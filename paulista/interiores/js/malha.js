// Construtor de malha dos interiores. Medida em metro, Y para cima. Tudo de uma sala cai numa malha só (uma chamada de desenho);
// o que se mexe (porta, gaveta, tampa) vira uma `parte` com dobradiça.
// Atributos: position f32x3 · normal i8x4 · uvm f32x2 (metros, u no sentido do veio) · tinta u8x4 (cor sRGB, desgaste) · mater u8x4 (tipo, camada, p1, p2) · peca u8x4 (sorteio da peça, oclusão, grupo de produto, unidade no grupo)
export const T = { PINTURA: 0, MADEIRA: 1, TACO: 2, AZULEJO: 3, GRANILITE: 4, TECIDO: 5, METAL: 6, ATLAS: 7, LUZ: 8, CAQUINHO: 9, TELA: 10, FOLHA: 11, PAREDE: 12, LADRILHO: 13, PEDRA: 14, PLASTICO: 15, LOUCA: 16, LIVRO: 17, VIDRO: 18, MARCA: 19, ESPELHO: 20, MASSA: 21 };
const hex = (c) => [(c >> 16) & 255, (c >> 8) & 255, c & 255];
class Vet { // vetor que cresce, sem virar lista de JavaScript
  constructor(C, n){ this.a = new C(n); this.n = 0; }
  cabe(k){ if (this.n + k > this.a.length){ const b = new this.a.constructor(Math.max(this.a.length * 2, this.n + k)); b.set(this.a); this.a = b; } }
  corta(){ return this.a.slice(0, this.n); }
}
let conta = 0;
// ---- rebater: o mesmo cômodo virado, como o apartamento do outro lado do corredor. x' = REB.s * x + REB.t. Letra, foto e tela continuam no sentido certo
export const REB = { s: 1, t: 0 }; const LIDOS = new Set([7, 10, 19]);      // atlas, tela e marca
export function vira(sim, cx){ const { s, t } = REB; if (sim){ REB.t = t + s * 2 * cx; REB.s = -s; } return () => { REB.s = s; REB.t = t; }; }      // devolve quem desfaz
export const reb = (x) => REB.s * x + REB.t, rebCaixa = (o) => { const a = reb(o.x0), b = reb(o.x1); return { ...o, x0: Math.min(a, b), x1: Math.max(a, b) }; };
// peça que se mexe: a malha dela é local, então vira em torno da própria dobradiça
export const novaParte = (m, o) => { const q = new Malha(o.nome, 300), g = m.m, e = REB.s; q.solta = true; const p = { nome: o.nome, id: o.id, tipo: o.tipo, base: [g[0], e * g[1], e * g[2], e * g[3], g[4], g[5], e * g[6], g[7], g[8], reb(g[9]), g[10], g[11]], piv: [e * o.piv[0], o.piv[1], o.piv[2]], ang: e * (o.ang || 0), corre: o.corre || 0, aberto: o.aberto || 0, malha: q, sala: m.nome }; o.f(q); return p; };
export const viraPlanta = (P) => { const n = P.nx - 1, v = (o) => o.ex === 'x' ? { ...o, i: n - o.i } : { ...o, a: n - o.b, b: n - o.a }, r = ([a, b, c, d]) => [n - c, b, n - a, d]; return { ...P, nome: P.nome + '-virada', virada: 1, salas: Object.fromEntries(Object.entries(P.salas).map(([k, q]) => [k, r(q)])), fora: (P.fora || []).map(r), portas: P.portas.map(v), janelas: P.janelas.map(v) }; };
export class Malha {
  constructor(nome = 'sala', n = 4096){ this.nome = nome; this.P = new Vet(Float32Array, n * 3); this.N = new Vet(Int8Array, n * 4); this.U = new Vet(Float32Array, n * 2); this.K = new Vet(Uint8Array, n * 4); this.M = new Vet(Uint8Array, n * 4); this.Q = new Vet(Uint8Array, n * 4); this.I = new Vet(Uint32Array, n * 6); this.v = 0;
    this.m = [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0]; this.pilha = []; this.tom = [200, 200, 200, 0]; this.mt = [0, 0, 0, 0]; this.oc = 255; this.id = 1; this.fixo = false; this.gr = 0; this.un = 0; this.postos = []; this.duras = []; }
  // ---- material: mat(tipo, camada, cor, {p1, p2, gasto})
  mat(tipo, camada = 0, cor = 0xffffff, { p1 = 0, p2 = 0, gasto = 0 } = {}){ this.mt = [tipo, camada, Math.round(Math.min(1, Math.max(0, p1)) * 255), Math.round(Math.min(1, Math.max(0, p2)) * 255)]; const c = hex(cor); this.tom = [c[0], c[1], c[2], Math.round(Math.min(1, gasto) * 255)]; return this; }
  peca(){ this.id = (conta = (conta * 73 + 41) % 251); return this; }
  // ---- posição: matriz 3x3 mais deslocamento, com pilha
  em(x, y, z, ang = 0, f, incX = 0, incZ = 0){ const g = this.m; this.pilha.push(g); const c = Math.cos(ang), s = Math.sin(ang); let R = [c, 0, s, 0, 1, 0, -s, 0, c];
    if (incX){ const a = Math.cos(incX), b = Math.sin(incX); R = mul(R, [1, 0, 0, 0, a, -b, 0, b, a]); } if (incZ){ const a = Math.cos(incZ), b = Math.sin(incZ); R = mul(R, [a, -b, 0, b, a, 0, 0, 0, 1]); }
    this.m = [...mul(g, R), g[0] * x + g[1] * y + g[2] * z + g[9], g[3] * x + g[4] * y + g[5] * z + g[10], g[6] * x + g[7] * y + g[8] * z + g[11]]; f(this); this.m = this.pilha.pop(); return this; }
  ponto(x, y, z){ const g = this.m; return [reb(g[0] * x + g[1] * y + g[2] * z + g[9]), g[3] * x + g[4] * y + g[5] * z + g[10], g[6] * x + g[7] * y + g[8] * z + g[11]]; }
  // ponto de pega (js/pegas.js): guarda qual objeto é e onde ele ficou, no quadro da sala ou, em peça que mexe, no dela
  marca(mod, un = this.un){ const g = this.m, e = REB.s; this.postos.push({ mod, gr: this.gr, un, m: [e * g[0], e * g[1], e * g[2], g[3], g[4], g[5], g[6], g[7], g[8], this.solta ? e * g[9] : reb(g[9]), g[10], g[11]] }); return this; }
  // volta de um vértice já gravado para o quadro atual
  desfaz(X, y, z){ const g = this.m, a = (this.solta ? X * REB.s : (X - REB.t) * REB.s) - g[9], b = y - g[10], c = z - g[11]; return [g[0] * a + g[3] * b + g[6] * c, g[1] * a + g[4] * b + g[7] * c, g[2] * a + g[5] * b + g[8] * c]; }
  vert(x, y, z, nx, ny, nz, u, v){ const g = this.m, P = this.P, N = this.N, U = this.U; P.cabe(3); N.cabe(4); U.cabe(2); this.K.cabe(4); this.M.cabe(4); this.Q.cabe(4);
    const e = REB.s, X = g[0] * x + g[1] * y + g[2] * z + g[9]; P.a[P.n++] = e < 0 ? this.solta ? -X : REB.t - X : X + (this.solta ? 0 : REB.t); P.a[P.n++] = g[3] * x + g[4] * y + g[5] * z + g[10]; P.a[P.n++] = g[6] * x + g[7] * y + g[8] * z + g[11];
    let a = g[0] * nx + g[1] * ny + g[2] * nz, b = g[3] * nx + g[4] * ny + g[5] * nz, c = g[6] * nx + g[7] * ny + g[8] * nz; const l = 127 / (Math.hypot(a, b, c) || 1); N.a[N.n++] = Math.round(e * a * l); N.a[N.n++] = Math.round(b * l); N.a[N.n++] = Math.round(c * l); N.a[N.n++] = 0;
    U.a[U.n++] = u; U.a[U.n++] = v; const K = this.K, M = this.M, Q = this.Q; for (let i = 0; i < 4; i++){ K.a[K.n++] = this.tom[i]; M.a[M.n++] = this.mt[i]; } Q.a[Q.n++] = this.id; Q.a[Q.n++] = this.oc; Q.a[Q.n++] = this.gr; Q.a[Q.n++] = this.un; return this.v++; }
  // caixa em pé, em qualquer giro: guardada como sólido exato para objeto solto (js/duras.js)
  dura(x, y, z, a, b, c){ const g = this.m; if (Math.abs(g[4] - 1) > 1e-3) return; const p = this.ponto(x, y, z), k = Math.hypot(g[0], g[6]); this.duras.push([p[0], p[1], p[2], a * k, b, c * k, REB.s * Math.atan2(g[2], g[0])]); }
  tri(a, b, c){ const I = this.I; I.cabe(3); I.a[I.n++] = a; I.a[I.n++] = b; I.a[I.n++] = c; }
  quad(a, b, c, d){ this.tri(a, b, c); this.tri(a, c, d); }
  // desenho com letra: ao virar a peça, o desenho desvira
  leitura(v0){ if (REB.s > 0 || !LIDOS.has(this.mt[0]) || this.semVirar) return; const U = this.U.a; let a = 1e9, b = -1e9; for (let i = v0; i < this.v; i++){ a = Math.min(a, U[i * 2]); b = Math.max(b, U[i * 2]); } for (let i = v0; i < this.v; i++) U[i * 2] = a + b - U[i * 2]; }
  get triangulos(){ return this.I.n / 3; }

  // face plana por quatro cantos (sentido anti-horário visto de fora) e uv em metros
  face(p, uv, n){ if (!n){ const a = p[1].map((v, i) => v - p[0][i]), b = p[2].map((v, i) => v - p[0][i]); n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; } const q = p.map((o, i) => this.vert(o[0], o[1], o[2], n[0], n[1], n[2], uv[i][0], uv[i][1])); this.quad(q[0], q[1], q[2], q[3]); this.leitura(q[0]); return this; }

  // caixa com quina quebrada (r). Base em y, centro em x e z. veio: 'x', 'y' ou 'z'. sem: faces que não existem, ex.: 'b' (baixo) 't' (trás -z)
  caixa(x, y, z, w, h, d, { r = .003, veio = w >= d ? (w >= h ? 'x' : 'y') : (d >= h ? 'z' : 'y'), sem = '', novo = true } = {}){
    if (novo && !this.fixo) this.peca(); const a = w / 2, b = h / 2, c = d / 2, cy = y + b; r = Math.min(r, a * .98, b * .98, c * .98); const S = [a, b, c], C = [x, cy, z], G = 'xyz'.indexOf(veio), nomes = ['e', 'd', 'b', 'c', 't', 'f']; // -x +x -y +y -z +z
    if (!this.gr && !this.solta && a + b + c > .03) this.dura(x, cy, z, a, b, c); const V = {}; // vértice por (canto, eixo da normal)
    for (let k = 0; k < 8; k++){ const s = [k & 1 ? 1 : -1, k & 2 ? 1 : -1, k & 4 ? 1 : -1]; for (let e = 0; e < 3; e++){ const p = [0, 1, 2].map((i) => C[i] + s[i] * (S[i] - (i === e ? 0 : r))), n = [0, 0, 0]; n[e] = s[e]; let ui = G === e ? (G + 1) % 3 : G, vi = 3 - e - ui; V[k * 3 + e] = this.vert(p[0], p[1], p[2], n[0], n[1], n[2], s[ui] * S[ui] + S[ui], s[vi] * S[vi] + S[vi] + e * .37); } }
    const id = (s) => (s[0] > 0 ? 1 : 0) + (s[1] > 0 ? 2 : 0) + (s[2] > 0 ? 4 : 0);
    for (let e = 0; e < 3; e++) for (const s of [-1, 1]){ if (sem.includes(nomes[e * 2 + (s > 0 ? 1 : 0)])) continue; const i = (e + 1) % 3, j = (e + 2) % 3, c4 = [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([p, q]) => { const o = [0, 0, 0]; o[e] = s; o[i] = p; o[j] = q; return V[id(o) * 3 + e]; }); s > 0 ? this.quad(...c4) : this.quad(c4[3], c4[2], c4[1], c4[0]); }
    if (r > .0004){
      for (let e = 0; e < 3; e++){ const i = (e + 1) % 3, j = (e + 2) % 3; for (const p of [-1, 1]) for (const q of [-1, 1]){ const o = [0, 0, 0]; o[i] = p; o[j] = q; o[e] = -1; const A = id(o); o[e] = 1; const B = id(o); const l = [V[A * 3 + i], V[B * 3 + i], V[B * 3 + j], V[A * 3 + j]]; p * q > 0 ? this.quad(l[3], l[2], l[1], l[0]) : this.quad(...l); } }
      for (let k = 0; k < 8; k++){ const s = (k & 1 ? 1 : -1) * (k & 2 ? 1 : -1) * (k & 4 ? 1 : -1); s > 0 ? this.tri(V[k * 3], V[k * 3 + 1], V[k * 3 + 2]) : this.tri(V[k * 3], V[k * 3 + 2], V[k * 3 + 1]); } }
    return this; }

  // torno: perfil [[raio, y], ...] de baixo para cima; quina viva quando o ângulo passa de 40 graus
  torno(x, y, z, perfil, { n = 20, ang = Math.PI * 2, ini = 0, elipse = 1 } = {}){ if (!this.fixo) this.peca(); const seg = []; for (let i = 0; i < perfil.length - 1; i++){ const [r0, y0] = perfil[i], [r1, y1] = perfil[i + 1], l = Math.hypot(r1 - r0, y1 - y0) || 1; seg.push([(y1 - y0) / l, -(r1 - r0) / l, l]); } let vv = 0;
    for (let i = 0; i < seg.length; i++){ const s = seg[i], media = (o) => o && o[0] * s[0] + o[1] * s[1] > .76 ? [(o[0] + s[0]), (o[1] + s[1])] : s, na = media(seg[i - 1]), nb = media(seg[i + 1]), A = [], B = [], R = Math.max(perfil[i][0], perfil[i + 1][0]);
      for (let k = 0; k <= n; k++){ const t = ini + ang * k / n, c = Math.cos(t), e = Math.sin(t), u = t * R; A.push(this.vert(x + c * perfil[i][0], y + perfil[i][1], z + e * perfil[i][0] * elipse, c * na[0], na[1], e * na[0] / elipse, u, vv)); B.push(this.vert(x + c * perfil[i + 1][0], y + perfil[i + 1][1], z + e * perfil[i + 1][0] * elipse, c * nb[0], nb[1], e * nb[0] / elipse, u, vv + s[2])); }
      for (let k = 0; k < n; k++){ if (perfil[i][0] > 1e-5) this.tri(A[k], B[k + 1], A[k + 1]); if (perfil[i + 1][0] > 1e-5) this.tri(A[k], B[k], B[k + 1]); } vv += s[2]; }
    return this; }
  cilindro(x, y, z, r, h, o = {}){ const q = Math.min(o.q ?? .002, r * .5, h * .4), r2 = o.r2 ?? r; return this.torno(x, y, z, [[0, 0], [r - q, 0], [r, q], [r2, h - q], [r2 - q, h], [0, h]], o); }

  // tubo ao longo de pontos (curva suavizada se liso)
  tubo(pts, r, { n = 8, liso = 0, tampa = true } = {}){ if (!this.fixo) this.peca(); let p = pts; if (liso){ p = []; const g = (i) => pts[Math.max(0, Math.min(pts.length - 1, i))]; for (let i = 0; i < pts.length - 1; i++) for (let k = 0; k < liso; k++){ const t = k / liso, a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2); p.push([0, 1, 2].map((j) => .5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t * t * t))); } p.push(pts[pts.length - 1]); }
    let up = null, L = 0, ant = null; for (let i = 0; i < p.length; i++){ const a = p[Math.max(0, i - 1)], b = p[Math.min(p.length - 1, i + 1)], t = nor(sub(b, a)); if (!up){ up = Math.abs(t[1]) < .9 ? [0, 1, 0] : [1, 0, 0]; } let s = nor(cruz(t, up)); up = cruz(s, t); if (i) L += Math.hypot(...sub(p[i], p[i - 1])); const an = [], R = typeof r === 'function' ? r(i / (p.length - 1)) : r;
      for (let k = 0; k <= n; k++){ const w = k / n * Math.PI * 2, c = Math.cos(w), e = Math.sin(w), q = [0, 1, 2].map((j) => s[j] * c + up[j] * e); an.push(this.vert(p[i][0] + q[0] * R, p[i][1] + q[1] * R, p[i][2] + q[2] * R, q[0], q[1], q[2], L, w * R)); }
      if (ant) for (let k = 0; k < n; k++) this.quad(ant[k], ant[k + 1], an[k + 1], an[k]); if (tampa && (i === 0 || i === p.length - 1)){ const f = i ? 1 : -1, cc = this.vert(...p[i], t[0] * f, t[1] * f, t[2] * f, 0, 0), bo = []; for (let k = 0; k <= n; k++){ const o = an[k] * 3; const g = this.pilha.length ? null : null; void g; bo.push(this.copia(an[k], t[0] * f, t[1] * f, t[2] * f)); void o; } for (let k = 0; k < n; k++) f > 0 ? this.tri(cc, bo[k], bo[k + 1]) : this.tri(cc, bo[k + 1], bo[k]); } ant = an; }
    return this; }
  copia(i, nx, ny, nz){ const g = this.m; this.P.cabe(3); for (let k = 0; k < 3; k++) this.P.a[this.P.n++] = this.P.a[i * 3 + k]; this.N.cabe(4); const a = [g[0] * nx + g[1] * ny + g[2] * nz, g[3] * nx + g[4] * ny + g[5] * nz, g[6] * nx + g[7] * ny + g[8] * nz], l = 127 / (Math.hypot(...a) || 1); this.N.a[this.N.n++] = REB.s * a[0] * l; this.N.a[this.N.n++] = a[1] * l; this.N.a[this.N.n++] = a[2] * l; this.N.a[this.N.n++] = 0; this.U.cabe(2); this.U.a[this.U.n++] = this.U.a[i * 2]; this.U.a[this.U.n++] = this.U.a[i * 2 + 1]; for (const V of [this.K, this.M, this.Q]){ V.cabe(4); for (let k = 0; k < 4; k++) V.a[V.n++] = V.a[i * 4 + k]; } return this.v++; }

  // superfície por função f(s, t) -> [x, y, z], s e t de 0 a 1; normal por diferença. lados: 1 só frente, 2 frente e verso
  superficie(f, ns, nt, { lados = 1, uv = (s, t) => [s, t], fecha = false, novo = true } = {}){ const v0 = this.v; if (novo && !this.fixo) this.peca(); const e = 1e-3, G = []; for (let j = 0; j <= nt; j++) for (let i = 0; i <= ns; i++){ const s = i / ns, t = j / nt, p = f(s, t); const w = (a) => fecha ? (a + 1) % 1 : Math.min(1, Math.max(0, a)); const a = sub(f(w(s + e), t), f(w(s - e), t)), b = sub(f(s, Math.min(1, t + e)), f(s, Math.max(0, t - e))); let n = cruz(a, b); if (Math.hypot(...n) < 1e-9){ const q = t > .5 ? t - .03 : t + .03, a2 = sub(f(w(s + .01), q), f(w(s - .01), q)); n = cruz(a2, sub(f(s, Math.min(1, q + .02)), f(s, Math.max(0, q - .02)))); if (Math.hypot(...n) < 1e-12) n = [0, 1, 0]; } G.push([p, nor(n), uv(s, t)]); }
    for (const L of lados === 2 ? [1, -1] : [lados]){ const q = G.map(([p, n, u]) => this.vert(p[0], p[1], p[2], n[0] * L, n[1] * L, n[2] * L, u[0], u[1])); for (let j = 0; j < nt; j++) for (let i = 0; i < ns; i++){ const a = q[j * (ns + 1) + i], b = q[j * (ns + 1) + i + 1], c = q[(j + 1) * (ns + 1) + i + 1], d = q[(j + 1) * (ns + 1) + i]; L > 0 ? this.quad(a, b, c, d) : this.quad(d, c, b, a); } } this.leitura(v0); return this; }

  // almofada: caixa estufada, com costura na borda. cheia 0 a 1; afunda: quem senta deixa marca
  almofada(x, y, z, w, h, d, { cheia = .5, n = 7, afunda = 0, ruga = .004, veio = 0 } = {}){ if (!this.fixo) this.peca(); const s0 = this.id * 1.7; const rr = Math.min(w, h, d) * .5;
    const forma = (a, b, c) => { // a, b, c em -1..1 na casca do cubo -> casca arredondada
      const sx = w / 2, sy = h / 2, sz = d / 2, q = [a * sx, b * sy, c * sz], cr = rr * (.55 + .45 * cheia), i = [Math.max(-(sx - cr), Math.min(sx - cr, q[0])), Math.max(-(sy - cr), Math.min(sy - cr, q[1])), Math.max(-(sz - cr), Math.min(sz - cr, q[2]))], o = sub(q, i), l = Math.hypot(...o) || 1, p = [i[0] + o[0] / l * cr, i[1] + o[1] / l * cr, i[2] + o[2] / l * cr];
      const A = w > h && d > h ? [p[0] / sx, p[2] / sz, 1] : d <= w && d <= h ? [p[0] / sx, p[1] / sy, 2] : [p[1] / sy, p[2] / sz, 0], bojo = (1 - A[0] ** 4) * (1 - A[1] ** 4) * .5 + (1 - A[0] ** 2) * (1 - A[1] ** 2) * .5; p[A[2]] *= .72 + .5 * cheia * bojo + .16 * (1 - cheia);
      if (afunda && A[2] === 1 && p[1] > 0) p[1] -= afunda * h * Math.min(1, p[1] / (sy * .55)) * Math.exp(-((p[0] / sx) ** 2 * 3 + ((p[2] / sz) - .05) ** 2 * 3)); const rg = ruga * (Math.sin(p[0] * 41 + s0 + Math.sin(p[2] * 23 + s0) * 1.6) + Math.sin(p[2] * 37 + p[1] * 29 + s0 * 2.1 + Math.sin(p[0] * 31))) * .5 * (A[0] ** 2 + A[1] ** 2); p[0] += rg; p[1] += rg; p[2] += rg; return [x + p[0], y + h / 2 + p[1], z + p[2]]; };
    this.fixo = true; const sv = this.fixo; for (const [e, s] of [[0, 1], [0, -1], [1, 1], [1, -1], [2, 1], [2, -1]]){ const D = [w, h, d], i = (e + 1) % 3, j = (e + 2) % 3; const g = (v) => { const t = v * 2 - 1; return Math.sign(t) * (1 - (1 - Math.abs(t)) ** 1.5); };
      this.superficie((a, b) => { const q = [0, 0, 0]; q[e] = s; q[i] = g(a) * s; q[j] = g(b); return forma(...q); }, n, n, { uv: (a, b) => veio ? [g(b) * D[j] / 2 + 3, g(a) * D[i] / 2 + 3] : [g(a) * D[i] / 2 + 3, g(b) * D[j] / 2 + 3] }); } this.fixo = false; void sv; return this; }

  // extrusão de um contorno 2D (x, y) anti-horário, na profundidade z0..z1. Convexo ou em leque a partir do primeiro ponto
  extrusao(cont, z0, z1, { liso = false } = {}){ if (!this.fixo) this.peca(); const n = cont.length; for (const [z, s] of [[z1, 1], [z0, -1]]){ const q = cont.map(([x, y]) => this.vert(x, y, z, 0, 0, s, x, y)); for (let i = 1; i < n - 1; i++) s > 0 ? this.tri(q[0], q[i], q[i + 1]) : this.tri(q[0], q[i + 1], q[i]); } let L = 0; const nn = cont.map((p, i) => { const q = cont[(i + 1) % n]; return nor([q[1] - p[1], -(q[0] - p[0]), 0]); });
    for (let i = 0; i < n; i++){ const p = cont[i], q = cont[(i + 1) % n], l = Math.hypot(q[0] - p[0], q[1] - p[1]), a = liso ? nor(som(nn[i], nn[(i + n - 1) % n])) : nn[i], b = liso ? nor(som(nn[i], nn[(i + 1) % n])) : nn[i]; const v = [this.vert(p[0], p[1], z1, ...a, L, z1), this.vert(p[0], p[1], z0, ...a, L, z0), this.vert(q[0], q[1], z0, ...b, L + l, z0), this.vert(q[0], q[1], z1, ...b, L + l, z1)]; this.quad(...v); L += l; } return this; }

  // retângulo com desenho do atlas: r = [u0, v0, u1, v1]; virado para +z local, centro em x, y
  figura(x, y, z, w, h, r, { rot = 0 } = {}){ if (!this.fixo) this.peca(); const u = [[r[0], r[1]], [r[2], r[1]], [r[2], r[3]], [r[0], r[3]]]; const w0 = REB.s < 0 ? [1, 0, 3, 2] : [0, 1, 2, 3], k = (i) => u[(w0[i] + rot) % 4]; this.semVirar = true; this.face([[x - w / 2, y - h / 2, z], [x + w / 2, y - h / 2, z], [x + w / 2, y + h / 2, z], [x - w / 2, y + h / 2, z]], [k(0), k(1), k(2), k(3)], [0, 0, 1]); this.semVirar = false; return this; }

  // a ordem dos cantos segue a normal: quem desenha peça não precisa pensar no sentido
  acerta(){ const P = this.P.a, N = this.N.a, I = this.I.a; for (let i = 0; i < this.I.n; i += 3){ const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2], A = I[i] * 4, B = I[i + 1] * 4, D = I[i + 2] * 4; if ((uy * vz - uz * vy) * (N[A] + N[B] + N[D]) + (uz * vx - ux * vz) * (N[A + 1] + N[B + 1] + N[D + 1]) + (ux * vy - uy * vx) * (N[A + 2] + N[B + 2] + N[D + 2]) < 0){ const t = I[i + 1]; I[i + 1] = I[i + 2]; I[i + 2] = t; } } }
  dados(){ this.acerta(); return { nome: this.nome, P: this.P.corta(), N: this.N.corta(), U: this.U.corta(), K: this.K.corta(), M: this.M.corta(), Q: this.Q.corta(), I: this.I.corta(), n: this.v }; }
}
const mul = (a, b) => { const o = []; for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) o.push(a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j]); return o; };
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], som = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], cruz = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nor = (a) => { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
export function zeraPecas(){ conta = 0; }
