// Malha da obra: junta tudo num só buffer por célula. JavaScript puro (roda no operário), sem Three.js.
// Vértice: posição, normal, uv em METROS, cor (tinta sRGB + sujeira), mat (tipo, camada, p1, p2) e aux (4 números que dependem do tipo).
export const T = { PAREDE: 0, VIDRO: 1, LETREIRO: 2, PISTA: 3, CALCADA: 4, LUZ: 5, LONGE: 6, GRADE: 7, FOLHA: 8, PIXO: 9, PLACA: 10 };
export const C = { REBOCO: 0, CONCRETO: 1, PASTILHA: 2, XADREZ: 3, GRANITO: 4, ENROLAR: 5, METAL: 6, ASFALTO: 7, CIMENTO: 8, PLACA: 9, PARALELO: 10, CASCA: 11, ZINCO: 12, FOLHAGEM: 13, CHAPA: 14, TIJOLO: 15 };
export const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
// matéria de que a borda é feita, para a mão, o pé e o som
export const materia = (t, c) => t === T.VIDRO ? 'vidro' : t === T.LETREIRO || t === T.PLACA || t === T.LUZ ? 'plastico' : t !== T.PAREDE ? 'outro' : ({ [C.CONCRETO]: 'concreto', [C.CIMENTO]: 'concreto', [C.PASTILHA]: 'azulejo', [C.GRANITO]: 'pedra', [C.METAL]: 'metal', [C.ENROLAR]: 'metal', [C.CHAPA]: 'metal', [C.ZINCO]: 'telha', [C.TIJOLO]: 'tijolo', 16: 'concreto' })[c] || 'reboco';
export const mix = (a, b, t) => a + (b - a) * t, sat = (x) => Math.min(1, Math.max(0, x));
export const cmix = (a, b, t) => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
// sorteio por endereço: a mesma chave dá sempre o mesmo número, em qualquer nível de detalhe
export function sorte(texto){
  let s = 2166136261; for (let i = 0; i < texto.length; i++) s = Math.imul(s ^ texto.charCodeAt(i), 16777619);
  const f = (a = 0, b = 0, c = 0) => { let h = s ^ Math.imul(Math.round(a * 97) + 11, 374761393) ^ Math.imul(Math.round(b * 89) + 7, 668265263) ^ Math.imul(Math.round(c * 83) + 3, 2147483647 - 58); h = Math.imul(h ^ h >>> 13, 1274126177); h = Math.imul(h ^ h >>> 15, 2246822519); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
  f.escolhe = (l, ...k) => l[Math.floor(f(...k) * l.length)]; f.entre = (a, b, ...k) => a + (b - a) * f(...k); return f;
}
export class Malha {
  constructor(ox = 0, oz = 0){ this.cx = ox; this.cz = oz; this.n = 0; this.ni = 0; this.cap = 4096; this.capi = 8192;
    this.P = new Float32Array(this.cap * 3); this.N = new Int8Array(this.cap * 4); this.UV = new Float32Array(this.cap * 2); this.K = new Uint8Array(this.cap * 4); this.M = new Uint8Array(this.cap * 4); this.A = new Float32Array(this.cap * 4); this.I = new Uint32Array(this.capi);
    this.quadro(0, 0, 0, 1, 0); this.sem = .5; this.chao = 0; this.fio = false; this.cartas = null; this.mat(0, 0, [200, 200, 200]); }
  cresce(){ this.cap *= 2; for (const [k, n, Ty] of [['P', 3, Float32Array], ['N', 4, Int8Array], ['UV', 2, Float32Array], ['K', 4, Uint8Array], ['M', 4, Uint8Array], ['A', 4, Float32Array]]){ const a = new Ty(this.cap * n); a.set(this[k]); this[k] = a; } }
  // quadro local: u para a direita de quem olha a fachada, y para cima, w para fora (rumo à rua)
  quadro(x, y, z, tx, tz){ this.ox = x; this.oy = y; this.oz = z; this.tx = tx; this.tz = tz; this.nx = -tz; this.nz = tx; return this; }
  // peça que pode ser escondida sem refazer a malha (letreiro de textura, toldo, porta, sala falsa)
  peca(pc, f){ const a = this.n; f(); if (pc && this.n > a) (this.pcs ||= []).push([a, this.n, pc]); }
  salva(){ return [this.ox, this.oy, this.oz, this.tx, this.tz]; } volta(q){ return this.quadro(...q); }
  mundo(u, y, w){ return [this.ox + u * this.tx + w * this.nx, this.oy + y, this.oz + u * this.tz + w * this.nz]; }
  mat(tipo, cam, cor, suj = .3, p1 = 0, p2 = 0){ this.t = tipo; this.c = cam; this.k = cor; this.s = suj; this.p1 = p1; this.p2 = p2; return this; }     // na parede p1 = lustro (0 fosco a 1 polido), p2 = metal
  v(u, y, w, nu, ny, nw, s, t, a0, a1, a2, a3){
    if (this.n === this.cap) this.cresce(); const i = this.n++, X = this.ox + u * this.tx + w * this.nx - this.cx, Z = this.oz + u * this.tz + w * this.nz - this.cz;
    this.P[i * 3] = X; this.P[i * 3 + 1] = this.oy + y; this.P[i * 3 + 2] = Z;
    this.N[i * 4] = Math.round((nu * this.tx + nw * this.nx) * 127); this.N[i * 4 + 1] = Math.round(ny * 127); this.N[i * 4 + 2] = Math.round((nu * this.tz + nw * this.nz) * 127);
    this.UV[i * 2] = s; this.UV[i * 2 + 1] = t; const k = this.k; this.K[i * 4] = k[0]; this.K[i * 4 + 1] = k[1]; this.K[i * 4 + 2] = k[2]; this.K[i * 4 + 3] = this.s * 255;
    this.M[i * 4] = this.t; this.M[i * 4 + 1] = this.c; this.M[i * 4 + 2] = this.p1 * 255; this.M[i * 4 + 3] = this.p2 * 255;
    this.A[i * 4] = a0; this.A[i * 4 + 1] = a1; this.A[i * 4 + 2] = a2; this.A[i * 4 + 3] = a3; return i; }
  // carta do segundo UV: n vértices a partir de i0, medidas w x h em metros, f(i) devolve a posição de cada um dentro dela
  carta(i0, n, w, h, f){ if (this.cartas) this.cartas.push({ d: this.du || 1, i0, n, w: Math.max(w, 1e-4), h: Math.max(h, 1e-4), q: Array.from({ length: n }, (_, i) => f(i)) }); }
  tri(a, b, c){ if (this.ni + 3 > this.capi){ this.capi *= 2; const q = new Uint32Array(this.capi); q.set(this.I); this.I = q; } this.I[this.ni++] = a; this.I[this.ni++] = b; this.I[this.ni++] = c; }
  // quadrilátero livre, anti-horário visto de fora. o: {uv: 4 pares, a1: 4 números (metros abaixo de um peitoril), ao: 4 números, n: normal, aux: [4]}
  q(a, b, c, d, o = {}){
    const e = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], f = [d[0] - a[0], d[1] - a[1], d[2] - a[2]]; let n = o.n;
    if (!n){ const g = [c[0] - b[0], c[1] - b[1], c[2] - b[2]]; n = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]]; let l = Math.hypot(...n); if (l < 1e-9){ n = [e[1] * g[2] - e[2] * g[1], e[2] * g[0] - e[0] * g[2], e[0] * g[1] - e[1] * g[0]]; l = Math.hypot(...n); if (l < 1e-9) return; } n = [n[0] / l, n[1] / l, n[2] / l]; }
    const X = Math.abs(n[0]), Y = Math.abs(n[1]), P = [a, b, c, d], i0 = this.n;
    for (let i = 0; i < 4; i++){ const p = P[i]; const uv = o.uv ? o.uv[i] : (X > .72 ? [-p[2] * Math.sign(n[0]), p[1]] : Y > .72 ? [p[0], p[2]] : [p[0], p[1]]);
      if (o.aux) this.v(p[0], p[1], p[2], n[0], n[1], n[2], uv[0], uv[1], ...o.aux); else this.v(p[0], p[1], p[2], n[0], n[1], n[2], uv[0], uv[1], p[1] + this.oy - this.chao, o.a1 ? o.a1[i] : 9, o.ao ? o.ao[i] : 1, this.sem); }
    if (this.cartas){ const l = Math.hypot(...e) || 1, b1 = l > 1e-7 ? e.map((v) => v / l) : [f[0], f[1], f[2]].map((v) => v / (Math.hypot(...f) || 1)), b2 = [n[1] * b1[2] - n[2] * b1[1], n[2] * b1[0] - n[0] * b1[2], n[0] * b1[1] - n[1] * b1[0]], S = P.map((p) => { const d = [p[0] - a[0], p[1] - a[1], p[2] - a[2]]; return [d[0] * b1[0] + d[1] * b1[1] + d[2] * b1[2], d[0] * b2[0] + d[1] * b2[1] + d[2] * b2[2]]; }), x0 = Math.min(...S.map((p) => p[0])), y0 = Math.min(...S.map((p) => p[1])); this.carta(i0, 4, Math.max(...S.map((p) => p[0])) - x0, Math.max(...S.map((p) => p[1])) - y0, (i) => [S[i][0] - x0, S[i][1] - y0]); }
    this.tri(i0, i0 + 1, i0 + 2); this.tri(i0, i0 + 2, i0 + 3); }
  painel(u0, u1, y0, y1, w, o){ if (u1 - u0 > 1e-4 && y1 - y0 > 1e-4) this.q([u0, y0, w], [u1, y0, w], [u1, y1, w], [u0, y1, w], o); }
  // ---- parkour: com `b` ligado (só na ferramenta), cada caixa anota onde está, de que é feita e se tem topo. Quem lê é ferramentas/bordas.mjs
  solido(u0, u1, y0, y1, w0, w1, topo = true, feito, marca, passo){ if (!this.b || Math.max(u1 - u0, w1 - w0) < .28 || y1 - y0 < .012) return; const p = this.mundo((u0 + u1) / 2, y0, (w0 + w1) / 2); this.b.push({ x: p[0], z: p[2], tx: this.tx, tz: this.tz, hx: (u1 - u0) / 2, hz: (w1 - w0) / 2, y0: p[1], y1: p[1] + y1 - y0, k: feito || materia(this.t, this.c), topo, dono: this.dono, marca, passo }); }
  perigo(u0, u1, y, w, tipo){ if (this.b) this.perigos.push({ a: this.mundo(u0, y, w), b: this.mundo(u1, y, w), tipo }); }
  // caixa; faces: f frente, b trás, t topo, s sob, e esquerda, d direita
  caixa(u0, u1, y0, y1, w0, w1, f = 'fbtsed', o){ if (this.b) this.solido(u0, u1, y0, y1, w0, w1, f.includes('t'));
    if (f.includes('f')) this.q([u0, y0, w1], [u1, y0, w1], [u1, y1, w1], [u0, y1, w1], o); if (f.includes('b')) this.q([u1, y0, w0], [u0, y0, w0], [u0, y1, w0], [u1, y1, w0], o);
    if (f.includes('t')) this.q([u0, y1, w1], [u1, y1, w1], [u1, y1, w0], [u0, y1, w0], o); if (f.includes('s')) this.q([u0, y0, w0], [u1, y0, w0], [u1, y0, w1], [u0, y0, w1], o);
    if (f.includes('e')) this.q([u0, y0, w0], [u0, y0, w1], [u0, y1, w1], [u0, y1, w0], o); if (f.includes('d')) this.q([u1, y0, w1], [u1, y0, w0], [u1, y1, w0], [u1, y1, w1], o); }
  // perfil [[w, y], ...] de baixo para cima, corrido de u0 a u1 (cornija, friso, marquise)
  perfil(u0, u1, pts, tampa = true){ let ac = 0; for (let i = 0; i < pts.length - 1; i++){ const a = pts[i], b = pts[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]); this.q([u0, a[1], a[0]], [u1, a[1], a[0]], [u1, b[1], b[0]], [u0, b[1], b[0]], { uv: [[u0, ac], [u1, ac], [u1, ac + l], [u0, ac + l]] }); ac += l; }
    if (tampa) for (const [u, s] of [[u0, -1], [u1, 1]]) for (let i = 1; i < pts.length - 1; i++){ const a = pts[0], b = pts[i], c = pts[i + 1]; const A = [u, a[1], a[0]], B = [u, b[1], b[0]], D = [u, c[1], c[0]]; s > 0 ? this.q(A, D, B, A, { n: [1, 0, 0] }) : this.q(A, B, D, A, { n: [-1, 0, 0] }); const sg = s; void sg; } }
  // cilindro em pé (ou tronco de cone)
  cil(u, w, y0, y1, r0, r1 = r0, n = 8, tampa = true){ const i0 = this.n, L = 6.2832 * r0; for (let i = 0; i <= n; i++){ const a = i / n * 6.283185, c = Math.cos(a), s = Math.sin(a); this.v(u + c * r0, y0, w + s * r0, c, 0, s, i / n * L, y0, y0 + this.oy - this.chao, 9, 1, this.sem); this.v(u + c * r1, y1, w + s * r1, c, 0, s, i / n * L, y1, y1 + this.oy - this.chao, 9, 1, this.sem); }
    this.carta(i0, (n + 1) * 2, L, y1 - y0, (i) => [(i >> 1) / n * L, i & 1 ? y1 - y0 : 0]);
    for (let i = 0; i < n; i++){ const a = i0 + i * 2; this.tri(a, a + 1, a + 3); this.tri(a, a + 3, a + 2); }
    if (tampa && r1 > .01){ const c = this.v(u, y1, w, 0, 1, 0, 0, 0, y1 + this.oy - this.chao, 9, 1, this.sem), j = this.n; for (let i = 0; i <= n; i++){ const a = i / n * 6.283185; this.v(u + Math.cos(a) * r1, y1, w + Math.sin(a) * r1, 0, 1, 0, Math.cos(a) * r1, Math.sin(a) * r1, y1 + this.oy - this.chao, 9, 1, this.sem); } for (let i = 0; i < n; i++) this.tri(c, j + i + 1, j + i); } }
  // tubo por uma lista de pontos locais; raio fixo ou por ponto
  tubo(pts, r, n = 5){ let ru = null, ac = 0; const i0 = this.n, R = (i) => typeof r === 'number' ? r : r[i];
    for (let i = 0; i < pts.length; i++){ const a = pts[Math.max(0, i - 1)], b = pts[Math.min(pts.length - 1, i + 1)]; let d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]]; const l = Math.hypot(...d) || 1; d = d.map((x) => x / l);
      if (!ru) ru = Math.abs(d[1]) > .9 ? [1, 0, 0] : [0, 1, 0]; const k = ru[0] * d[0] + ru[1] * d[1] + ru[2] * d[2]; let e = [ru[0] - k * d[0], ru[1] - k * d[1], ru[2] - k * d[2]]; const le = Math.hypot(...e) || 1; e = e.map((x) => x / le); ru = e; const f = [d[1] * e[2] - d[2] * e[1], d[2] * e[0] - d[0] * e[2], d[0] * e[1] - d[1] * e[0]];
      if (i) ac += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]);
      for (let j = 0; j <= n; j++){ const t = j / n * 6.283185, c = Math.cos(t), s = Math.sin(t), nn = [e[0] * c + f[0] * s, e[1] * c + f[1] * s, e[2] * c + f[2] * s], p = pts[i]; this.v(p[0] + nn[0] * R(i), p[1] + nn[1] * R(i), p[2] + nn[2] * R(i), nn[0], nn[1], nn[2], j / n * 6.2832 * R(i), ac, p[1] + this.oy - this.chao, this.fio ? 77 : 9, this.fio ? R(i) : 1, this.sem); } }
    { const c = 6.2832 * R(0); this.carta(i0, pts.length * (n + 1), c, ac, (i) => [(i % (n + 1)) / n * c, Math.floor(i / (n + 1)) / Math.max(1, pts.length - 1) * ac]); }
    for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < n; j++){ const a = i0 + i * (n + 1) + j, b = a + n + 1; this.tri(a, a + 1, b + 1); this.tri(a, b + 1, b); } }
  // superfície lisa por uma grade de pontos locais [linha][coluna]; normal calculada pelos vizinhos; fecha = a última coluna repete a primeira
  grade(G, fecha = true, uvm = [1, 1]){ const L = G.length, Cn = G[0].length, i0 = this.n, s = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; for (let i = 0; i < L; i++) for (let j = 0; j < Cn; j++){ const c0 = fecha ? (j === 0 ? Cn - 2 : j - 1) : Math.max(0, j - 1), c1 = fecha ? (j === Cn - 1 ? 1 : j + 1) : Math.min(Cn - 1, j + 1); let a = s(G[i][c1], G[i][c0]), b = s(G[Math.min(L - 1, i + 1)][j], G[Math.max(0, i - 1)][j]); if (Math.hypot(...a) < 1e-6){ const k = i ? i - 1 : 1; a = s(G[k][c1], G[k][c0]); } let n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; const l = Math.hypot(...n) || 1, p = G[i][j]; this.v(p[0], p[1], p[2], n[0] / l, n[1] / l, n[2] / l, j / (Cn - 1) * uvm[0], i / (L - 1) * uvm[1], p[1] + this.oy - this.chao, 9, 1, this.sem); }
    { const d = (a, b) => Math.hypot(...s(a, b)); let w = 0, h = 0; for (let j = 1; j < Cn; j++) w += d(G[L >> 1][j], G[L >> 1][j - 1]); for (let i = 1; i < L; i++) h += d(G[i][0], G[i - 1][0]); this.carta(i0, L * Cn, w, h, (i) => [(i % Cn) / (Cn - 1) * w, Math.floor(i / Cn) / (L - 1) * h]); }
    for (let i = 0; i < L - 1; i++) for (let j = 0; j < Cn - 1; j++){ const a = i0 + i * Cn + j, b = a + Cn; this.tri(a, a + 1, b + 1); this.tri(a, b + 1, b); } }
  corta(){ return { n: this.n, P: this.P.slice(0, this.n * 3), N: this.N.slice(0, this.n * 4), UV: this.UV.slice(0, this.n * 2), K: this.K.slice(0, this.n * 4), M: this.M.slice(0, this.n * 4), A: this.A.slice(0, this.n * 4), I: this.I.slice(0, this.ni) }; }
}
