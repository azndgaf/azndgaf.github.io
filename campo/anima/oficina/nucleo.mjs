// Núcleo da oficina de animação: esqueleto do jogo (Biped da Rocketbox), clipes, leitura de FBX convertido e de BVH da CMU,
// transferência de movimento, alcance de mão e pé (IK), trava do pé no chão e gravação de GLB só com clipes.
// Eixos: metros, +Y cima, +Z frente, +X esquerda da pessoa. Quatérnio [x, y, z, w].
import fs from 'fs';
export const G = Math.PI / 180;
export const V = { s: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], d: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], k: (a, k) => [a[0] * k, a[1] * k, a[2] * k], p: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], x: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], l: (a) => Math.hypot(a[0], a[1], a[2]), u: (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, m: (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t] };
export const Q = {
  m: (a, b) => [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]],
  i: (q) => [-q[0], -q[1], -q[2], q[3]], u: (q) => { const l = Math.hypot(...q) || 1; return q.map((x) => x / l); },
  v: (q, v) => { const t = V.k(V.x(q, v), 2); return V.s(V.s(v, V.k(t, q[3])), V.x(q, t)); },
  e: (e, a) => { const s = Math.sin(a / 2), n = V.u(e); return [n[0] * s, n[1] * s, n[2] * s, Math.cos(a / 2)]; },
  de: (a, b) => { a = V.u(a); b = V.u(b); const d = V.p(a, b); if (d < -.99999){ const p = V.u(V.x(a, Math.abs(a[0]) < .9 ? [1, 0, 0] : [0, 0, 1])); return [...p, 0]; } const c = V.x(a, b); return Q.u([...c, 1 + d]); },
  s: (a, b, t) => { let d = a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3], sg = d < 0 ? -1 : 1; d = Math.min(1, d * sg); if (d > .9995) return Q.u(a.map((x, i) => x + (b[i] * sg - x) * t)); const o = Math.acos(d), so = Math.sin(o), w = Math.sin((1 - t) * o) / so, z = Math.sin(t * o) / so * sg; return a.map((x, i) => x * w + b[i] * z); },
  // de uma base ortonormal (colunas x, y, z)
  b: (x, y, z) => { const t = x[0] + y[1] + z[2]; let q; if (t > 0){ const s = Math.sqrt(t + 1) * 2; q = [(y[2] - z[1]) / s, (z[0] - x[2]) / s, (x[1] - y[0]) / s, s / 4]; } else if (x[0] > y[1] && x[0] > z[2]){ const s = Math.sqrt(1 + x[0] - y[1] - z[2]) * 2; q = [s / 4, (y[0] + x[1]) / s, (z[0] + x[2]) / s, (y[2] - z[1]) / s]; } else if (y[1] > z[2]){ const s = Math.sqrt(1 + y[1] - x[0] - z[2]) * 2; q = [(y[0] + x[1]) / s, s / 4, (z[1] + y[2]) / s, (z[0] - x[2]) / s]; } else { const s = Math.sqrt(1 + z[2] - x[0] - y[1]) * 2; q = [(z[0] + x[2]) / s, (z[1] + y[2]) / s, s / 4, (x[1] - y[0]) / s]; } return Q.u(q); },
  // olha: +Z local para "f", +Y para cima
  o: (f, up = [0, 1, 0]) => { const z = V.u(f), x = V.u(V.x(up, z)); return Q.b(x, V.x(z, x), z); },
  // giro (graus): pitch em X (frente para baixo), yaw em Y (para a esquerda), roll em Z (tomba para a direita da pessoa... +Z = ombro esquerdo sobe). Ordem: yaw, depois pitch, depois roll
  g: (p = 0, y = 0, r = 0) => Q.m(Q.m(Q.e([0, 1, 0], y * G), Q.e([1, 0, 0], p * G)), Q.e([0, 0, 1], r * G)),
  ang: (a, b) => 2 * Math.acos(Math.min(1, Math.abs(a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]))) / G,
  esc: (q, k) => Q.s([0, 0, 0, 1], q, k),
  // parte do giro em torno de um eixo local
  tw: (q, e) => { const d = q[0] * e[0] + q[1] * e[1] + q[2] * e[2]; return Q.u([e[0] * d, e[1] * d, e[2] * d, q[3] || 1e-9]); },
};
export const suave = (t) => { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); };
export const entre = (x, a, b) => suave((x - a) / (b - a));

// ---------- GLB ----------
export function leGlb(f){ const b = fs.readFileSync(f), n = b.readUInt32LE(12), j = JSON.parse(b.slice(20, 20 + n)); return { j, bin: b.slice(28 + n) }; }
export function acc(g, i){ const a = g.j.accessors[i], v = g.j.bufferViews[a.bufferView], C = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }[a.type], o = (v.byteOffset || 0) + (a.byteOffset || 0), T = { 5126: Float32Array, 5123: Uint16Array, 5121: Uint8Array, 5125: Uint32Array, 5122: Int16Array }[a.componentType], s = g.bin.slice(o, o + a.count * C * T.BYTES_PER_ELEMENT); return new T(s.buffer.slice(s.byteOffset, s.byteOffset + s.length)); }

// ---------- esqueleto ----------
const LADO = ['L', 'R'];
export class Esq {
  constructor(glb){
    const g = leGlb(glb), N = g.j.nodes, pai = new Array(N.length).fill(-1); N.forEach((n, i) => (n.children || []).forEach((c) => (pai[c] = i)));
    const raiz = N.findIndex((n) => n.name === 'Bip01'); this.nomes = []; this.pai = []; this.t0 = []; this.r0 = []; this.ix = {};
    const desce = (i, p) => { const n = N[i]; if (/Footsteps|Nub/i.test(n.name)) return; const k = this.nomes.length; this.nomes.push(n.name); this.ix[n.name] = k; this.pai.push(p); this.t0.push(n.translation || [0, 0, 0]); this.r0.push(Q.u(n.rotation || [0, 0, 0, 1])); (n.children || []).forEach((c) => desce(c, k)); };
    desce(raiz, -1); this.n = this.nomes.length;
    const b = (s) => this.ix['Bip01 ' + s]; this.b = b;
    this.B = { raiz: 0, bacia: b('Pelvis'), c0: b('Spine'), c1: b('Spine1'), c2: b('Spine2'), pesc: b('Neck'), cab: b('Head'), mand: b('MJaw') };
    for (const L of LADO) this.B[L] = { clav: b(L + ' Clavicle'), braco: b(L + ' UpperArm'), ante: b(L + ' Forearm'), mao: b(L + ' Hand'), coxa: b(L + ' Thigh'), perna: b(L + ' Calf'), pe: b(L + ' Foot'), dedo: b(L + ' Toe0') };
    // repouso em pé, de frente para +Z
    this.rep = this.mundo({ q: this.r0, p: this.t0[0] }); const W = this.rep, P = W.p;
    this.solaY = 0; this.perna = V.l(this.t0[this.B.L.perna]) + V.l(this.t0[this.B.L.pe]);
    for (const L of LADO){ const s = L === 'L' ? 1 : -1, H = this.B[L], f1 = b(L + ' Finger1'), f4 = b(L + ' Finger4'), f2 = b(L + ' Finger2');
      const dir = V.u(V.d(P[f2], P[H.mao])); let nor = V.u(V.x(V.d(P[f1], P[f4]), dir)); if (V.p(nor, [-s, -.3, 0]) < 0) nor = V.k(nor, -1); nor = V.u(V.d(nor, V.k(dir, V.p(nor, dir))));
      H.dir0 = dir; H.nor0 = nor; H.palma = V.l(V.d(P[f2], P[H.mao])); H.m0 = Q.m(Q.i(Q.b(V.x(nor, dir), nor, dir)), W.q[H.mao]); // base (lado, palma, dedos) -> osso
      H.tornoz = P[H.pe][1]; H.bola = [P[H.dedo][0] - P[H.pe][0], 0, P[H.dedo][2] - P[H.pe][2]]; H.dedos = [];
      // sentido em que cada dedo fecha: gira a falange em torno do eixo local que aproxima a ponta da palma
      for (let d = 0; d < 5; d++) for (let f = 0; f < 3; f++){ const nm = `${L} Finger${d}${f ? f : ''}`, k = b(nm); if (k === undefined) continue; const filho = this.pai.indexOf(k), loc = filho >= 0 ? this.t0[filho] : [1, 0, 0]; let best = null; for (const e of [[0, 0, 1], [0, 0, -1], [0, 1, 0], [0, -1, 0]]){ const v = Q.v(Q.m(W.q[k], Q.e(e, .3)), loc), v0 = Q.v(W.q[k], loc), g = V.p(V.d(v, v0), d ? nor : V.u(V.s(nor, V.k(V.x(dir, nor), 0)))); if (!best || g > best.g) best = { g, e }; } H.dedos.push({ k, d, f, e: best.e }); } }
  }
  mundo(c){ const q = [], p = []; for (let i = 0; i < this.n; i++){ const a = this.pai[i]; if (a < 0){ q[i] = c.q[i]; p[i] = c.p; } else { q[i] = Q.m(q[a], c.q[i]); p[i] = V.s(p[a], Q.v(q[a], this.t0[i])); } } return { q, p }; }
  // recalcula só a descendência de um osso
  refaz(c, W, de = 0){ const m = new Uint8Array(this.n); m[de] = 1; for (let i = de; i < this.n; i++){ const a = this.pai[i]; if (i !== de && !(a >= 0 && m[a])) continue; m[i] = 1; if (a < 0){ W.q[i] = c.q[i]; W.p[i] = c.p; } else { W.q[i] = Q.m(W.q[a], c.q[i]); W.p[i] = V.s(W.p[a], Q.v(W.q[a], this.t0[i])); } } }
  poeMundo(c, W, i, q){ const a = this.pai[i]; c.q[i] = Q.u(a < 0 ? q : Q.m(Q.i(W.q[a]), q)); this.refaz(c, W, i); }
  // dois ossos até o alvo; polo = direção do cotovelo ou joelho no mundo
  ik(c, W, a, b, e, alvo, polo, folga = .999){
    const pa = W.p[a], la = V.l(this.t0[b]), lb = V.l(this.t0[e]); let d = V.d(alvo, pa), D = V.l(d); const mx = (la + lb) * folga, mn = Math.abs(la - lb) + .02; const falta = Math.max(0, D - mx); d = V.u(d); D = Math.max(mn, Math.min(mx, D));
    const k = (la * la - lb * lb + D * D) / (2 * D), h = Math.sqrt(Math.max(0, la * la - k * k)); let n = V.d(polo, V.k(d, V.p(polo, d))); n = V.u(n);
    const J = V.s(V.s(pa, V.k(d, k)), V.k(n, h)), F = V.s(pa, V.k(d, D));
    // o osso gira com o plano da dobra: eixo da dobra no mundo antes e depois
    const gira = (o, filho, para, nMundo) => { const f0 = V.u(this.t0[filho]), dir = V.u(V.d(para, W.p[o])); const e0 = this.dobra[o]; const z = V.u(V.x(dir, nMundo)); /* base: dir, z */ const z0 = V.u(V.d(e0, V.k(f0, V.p(e0, f0)))); const Bm = Q.b(dir, V.x(z, dir), z), B0 = Q.b(f0, V.x(z0, f0), z0); this.poeMundo(c, W, o, Q.m(Bm, Q.i(B0))); };
    gira(a, b, J, n); gira(b, e, F, n); return falta; }
  // eixo local da dobra (cotovelo e joelho) de cada osso: tirado do repouso, com a dobra para trás no cotovelo e para a frente no joelho
  preparaDobra(){ this.dobra = []; const W = this.rep; for (const L of LADO){ const H = this.B[L], s = L === 'L' ? 1 : -1; for (const [o, f, n] of [[H.coxa, H.perna, [0, 0, 1]], [H.perna, H.pe, [0, 0, 1]], [H.braco, H.ante, V.u([0, -.25, -1])], [H.ante, H.mao, V.u([0, -.25, -1])]]){ const dir = V.u(Q.v(W.q[o], this.t0[f])), nn = V.u(V.d(n, V.k(dir, V.p(n, dir)))); this.dobra[o] = Q.v(Q.i(W.q[o]), V.x(dir, nn)); } } }
  copia(c){ return { q: c.q.map((x) => x), p: c.p }; }
  maoQ(L, dedos, palma){ const f = V.u(dedos), n = V.u(V.d(palma, V.k(f, V.p(palma, f)))); return Q.m(Q.b(V.x(n, f), n, f), this.B[L].m0); }
}
export const esqueleto = (glb) => { const e = new Esq(glb); e.preparaDobra(); return e; };

// ---------- clipes: { fps, f: [{ q: [...], p }] } ----------
export function leClipe(E, arq){ const g = leGlb(arq), A = g.j.animations[0], T = {}; let dur = 0, dt = 1 / 30; for (const c of A.channels){ const s = A.samplers[c.sampler], nm = g.j.nodes[c.target.node].name, t = acc(g, s.input); dur = Math.max(dur, t[t.length - 1]); if (t.length > 3) dt = Math.min(dt, t[1] - t[0]); T[nm + '.' + c.target.path] = { t, v: acc(g, s.output) }; }
  const N = Math.round(dur * 30) + 1, am = (k, n, tt) => { const o = T[k]; if (!o) return null; const t = o.t; let i = 0; if (t.length > 1){ i = Math.min(t.length - 2, Math.max(0, Math.floor((tt - t[0]) / ((t[t.length - 1] - t[0]) / (t.length - 1))))); while (i > 0 && t[i] > tt) i--; while (i < t.length - 2 && t[i + 1] < tt) i++; } const j = Math.min(t.length - 1, i + 1), u = j > i ? Math.max(0, Math.min(1, (tt - t[i]) / (t[j] - t[i]))) : 0, a = [...o.v.slice(i * n, i * n + n)], b = [...o.v.slice(j * n, j * n + n)]; return n === 4 ? Q.s(Q.u(a), Q.u(b), u) : V.m(a, b, u); };
  const f = []; let maxT = 0; for (let k = 0; k < N; k++){ const tt = k / 30, q = E.nomes.map((n, i) => { const r = am(n + '.rotation', 4, tt); if (r) return r; const nd = g.j.nodes.find((x) => x.name === n); return nd && nd.rotation ? Q.u(nd.rotation) : E.r0[i]; }); f.push({ q, p: am('Bip01.translation', 3, tt) || E.t0[0] }); for (const L of ['L', 'R']){ const h = am(`Bip01 ${L} Thigh.translation`, 3, tt); if (h) maxT = Math.max(maxT, V.l(V.d(h, E.t0[E.B[L].coxa]))); } }
  return { fps: 30, f, coxaSolta: maxT }; }
export const dur = (c) => (c.f.length - 1) / c.fps;
export function amostra(c, t){ const x = Math.max(0, Math.min(c.f.length - 1, t * c.fps)), i = Math.min(c.f.length - 1, Math.floor(x)), j = Math.min(c.f.length - 1, i + 1), u = x - i, a = c.f[i], b = c.f[j]; if (u < 1e-6) return { q: a.q.slice(), p: a.p.slice() }; return { q: a.q.map((q, k) => Q.s(q, b.q[k], u)), p: V.m(a.p, b.p, u) }; }
export const mist = (a, b, w, masc) => ({ q: a.q.map((q, k) => { const m = masc ? masc[k] * w : w; return m <= 0 ? q : Q.s(q, b.q[k], m); }), p: masc && !masc[0] ? a.p : V.m(a.p, b.p, w) });
export const corta = (c, a, b) => ({ ...c, f: c.f.slice(Math.round(a * c.fps), Math.round(b * c.fps) + 1).map((x) => ({ q: x.q.slice(), p: x.p.slice() })) });
export const ritmo = (c, k) => { const N = Math.round(dur(c) * k * 30) + 1, f = []; for (let i = 0; i < N; i++) f.push(amostra(c, i / (N - 1) * dur(c))); return { ...c, fps: 30, f }; };
// frente do corpo no chão (ângulo em Y) numa pose
export function rumo(E, f){ const q = Q.m(f.q[0], Q.i(E.r0[0])), v = Q.v(q, [0, 0, 1]); return Math.atan2(v[0], v[2]); }
// move e gira o clipe inteiro no chão
export function planta(c, dx, dz, ang, cx = 0, cz = 0){ const r = Q.e([0, 1, 0], ang); for (const f of c.f){ const v = Q.v(r, [f.p[0] - cx, 0, f.p[2] - cz]); f.p = [v[0] + dx, f.p[1], v[2] + dz]; f.q[0] = Q.m(r, f.q[0]); } return c; }
export function espelha(E, c){ const tr = E.nomes.map((n) => { const m = n.replace(/ (L|R) /, (s, l) => (l === 'L' ? ' R ' : ' L ')); return E.ix[m] ?? E.ix[n]; });
  return { ...c, f: c.f.map((x) => { const W = E.mundo(x), d = W.q.map((q, i) => Q.m(q, Q.i(E.rep.q[i]))), o = { q: [], p: [-x.p[0], x.p[1], x.p[2]] }, Wn = []; for (let i = 0; i < E.n; i++){ const e = d[tr[i]], w = Q.m([e[0], -e[1], -e[2], e[3]], E.rep.q[i]); Wn[i] = w; o.q[i] = E.pai[i] < 0 ? w : Q.m(Q.i(Wn[E.pai[i]]), w); } return o; }) }; }

// ---------- BVH da CMU ----------
export function leBvh(arq){ const L = fs.readFileSync(arq, 'utf8').split(/\r?\n/), J = [], pil = []; let i = 0, cn = 0; for (; !/^\s*MOTION/.test(L[i]); i++){ const s = L[i].trim().split(/\s+/); if (s[0] === 'ROOT' || s[0] === 'JOINT'){ J.push({ n: s[1], pai: pil.length ? pil[pil.length - 1] : -1, o: [0, 0, 0] }); pil.push(J.length - 1); } else if (s[0] === 'End'){ pil.push(-2); } else if (s[0] === 'OFFSET'){ const p = pil[pil.length - 1]; if (p >= 0) J[p].o = s.slice(1).map(Number); else J[pil[pil.length - 2]].fim = s.slice(1).map(Number); } else if (s[0] === 'CHANNELS'){ const j = J[pil[pil.length - 1]]; j.c = s.slice(2); j.i = cn; cn += +s[1]; } else if (s[0] === '}') pil.pop(); }
  const n = +L[i + 1].split(':')[1], dt = +L[i + 2].split(':')[1], F = []; for (let k = 0; k < n; k++){ const v = L[i + 3 + k]; if (v && v.trim()) F.push(v.trim().split(/\s+/).map(Number)); } return { J, F, dt }; }
const EIX = { X: [1, 0, 0], Y: [0, 1, 0], Z: [0, 0, 1] };
export function poseBvh(b, v){ const q = [], p = []; b.J.forEach((j, i) => { let r = [0, 0, 0, 1], t = j.o.slice(); j.c.forEach((c, k) => { const x = v[j.i + k]; if (/position/.test(c)) t['XYZ'.indexOf(c[0])] = x; else r = Q.m(r, Q.e(EIX[c[0]], x * G)); }); if (j.pai < 0){ q[i] = r; p[i] = t; } else { q[i] = Q.m(q[j.pai], r); p[i] = V.s(p[j.pai], Q.v(q[j.pai], t)); } }); return { q, p }; }
// passa a captura para o nosso esqueleto: giro de cada osso em relação à pose em T do primeiro quadro
export function daCmu(E, arq, a = 0, z = 1e9){ const b = leBvh(arq), ix = Object.fromEntries(b.J.map((j, i) => [j.n, i])), T = poseBvh(b, b.F[0]), B = E.B, W0 = E.rep;
  const esc = E.perna / (V.l(b.J[ix.LeftLeg].o) + V.l(b.J[ix.LeftFoot].o)); const pares = [];
  const alinha = (alvo, filhoAlvo, src, filhoSrc) => { const d0 = V.u(V.d(W0.p[filhoAlvo], W0.p[alvo])), d1 = V.u(V.d(T.p[ix[filhoSrc]], T.p[ix[src]])); pares.push([alvo, ix[src], Q.m(Q.de(d0, d1), W0.q[alvo])]); };
  const igual = (alvo, src) => pares.push([alvo, ix[src], W0.q[alvo]]);
  igual(0, 'Hips'); igual(B.c0, 'Hips'); igual(B.c1, 'LowerBack'); igual(B.c2, 'Spine1'); igual(B.pesc, 'Neck'); igual(B.cab, 'Head');
  for (const [L, S] of [['L', 'Left'], ['R', 'Right']]){ const H = B[L]; alinha(H.coxa, H.perna, S + 'UpLeg', S + 'Leg'); alinha(H.perna, H.pe, S + 'Leg', S + 'Foot'); igual(H.pe, S + 'Foot'); igual(H.clav, S + 'Shoulder'); alinha(H.braco, H.ante, S + 'Arm', S + 'ForeArm'); alinha(H.ante, H.mao, S + 'ForeArm', S + 'Hand');
    { const d = Q.de(V.u(V.d(W0.p[H.mao], W0.p[H.ante])), V.u(V.d(T.p[ix[S + 'Hand']], T.p[ix[S + 'ForeArm']]))); pares.push([H.mao, ix[S + 'Hand'], Q.m(d, W0.q[H.mao])]); } }
  const i0 = Math.max(1, Math.round(a / b.dt)), i1 = Math.min(b.F.length - 1, Math.round(z / b.dt)), N = Math.floor((i1 - i0) * b.dt * 30) + 1, f = []; const Ti = T.q.map(Q.i);
  for (let k = 0; k < N; k++){ const S = poseBvh(b, b.F[Math.min(i1, Math.round(i0 + k / 30 / b.dt))]), c = { q: E.r0.map((x) => x), p: V.k(S.p[ix.Hips], esc) }, W = E.mundo(c); for (const [al, s, t] of pares) E.poeMundo(c, W, al, Q.m(Q.m(S.q[s], Ti[s]), t)); f.push(c); }
  // chão: o ponto mais baixo do pé no trecho todo
  const c = { fps: 30, f, esc }; return c; }

// ---------- pés ----------
// pontos da sola no mundo: calcanhar e bola do pé
export function sola(E, W, L){ const H = E.B[L], R = Q.m(W.q[H.pe], Q.i(E.rep.q[H.pe])), a = W.p[H.pe], cal = V.s(a, Q.v(R, [0, -H.tornoz, -.055])), bol = V.s(a, Q.v(R, [H.bola[0], -H.tornoz, H.bola[2]])); const Rd = Q.m(W.q[H.dedo], Q.i(E.rep.q[H.dedo])), pon = V.s(W.p[H.dedo], Q.v(Rd, [0, -E.rep.p[H.dedo][1], .07])); return { cal, bol, pon, R }; }
export function chaoDe(E, c){ let m = []; for (const f of c.f){ const W = E.mundo(f); let y = 9; for (const L of ['L', 'R']){ const s = sola(E, W, L); y = Math.min(y, s.cal[1], s.bol[1]); } m.push(y); } m.sort((a, b) => a - b); return m[Math.floor(m.length * .1)]; }
export function poePe(E, c, W, L, alvo, q){ const H = E.B[L], j = W.p[H.perna], h = W.p[H.coxa], a = W.p[H.pe]; const lin = V.u(V.d(a, h)); let polo = V.d(j, h); polo = V.d(polo, V.k(lin, V.p(polo, lin))); const fr = Q.v(Q.m(W.q[H.coxa], Q.i(E.rep.q[H.coxa])), [0, 0, 1]); if (V.l(polo) < .02) polo = fr; else polo = V.s(V.u(polo), V.k(fr, .3)); const r = E.ik(c, W, H.coxa, H.perna, H.pe, alvo, polo, .9985); E.poeMundo(c, W, H.pe, q); return r; }
// trava: em cada apoio o pé fica onde pisou, com entrada e saída macias. ciclo: o clipe se repete e o corpo anda "avanco" [x, z] por volta
// v: velocidade do chão imposta (clipe no lugar): soma v*t antes, tira depois.
export function travaPes(E, c, { ciclo = false, avanco = [0, 0], alt = .045, vel = .35, chao = 0, solta = 4, desnivel = null, forca = 1 } = {}){
  const N = c.f.length, M = ciclo ? N - 1 : N, dt = 1 / c.fps, Ws = c.f.map((f) => E.mundo(f)), alvo = { L: [], R: [] };
  for (const L of ['L', 'R']){ const S = Ws.map((W) => sola(E, W, L)), em = (i) => { if (!ciclo) return S[Math.max(0, Math.min(N - 1, i))]; const v = Math.floor(i / M), s = S[((i % M) + M) % M], a = [avanco[0] * v, 0, avanco[1] * v]; return { cal: V.s(s.cal, a), bol: V.s(s.bol, a) }; };
    const cont = (p, i) => { const a = em(i - 1)[p], b = em(i + 1)[p], n = em(i)[p]; return n[1] - chao < alt && Math.hypot(b[0] - a[0], b[2] - a[2]) / (2 * dt) < vel; };
    // qual parte está no chão: 0 nada, 1 calcanhar, 2 bola, 3 as duas
    let K = []; for (let i = 0; i < M; i++) K.push((cont('cal', i) ? 1 : 0) | (cont('bol', i) ? 2 : 0)); const g = (i) => (ciclo ? K[((i % M) + M) % M] : K[Math.max(0, Math.min(M - 1, i))]);
    for (let r = 0; r < 2; r++) K = K.map((k, i) => (k === 0 && g(i - 1) && g(i + 1) ? g(i - 1) : k && !g(i - 1) && !g(i + 1) ? 0 : k)); alvo[L] = { K, em, g }; }
  const des = {}; // deslocamento do pé (no mundo) por quadro
  for (const L of ['L', 'R']){ const { K, em, g } = alvo[L], D = new Array(M).fill(null); let ini = 0; if (ciclo){ ini = K.findIndex((k, i) => k && !g(i - 1)); if (ini < 0) ini = 0; }
    let i = 0; const trechos = []; while (i < M){ const a = ini + i; if (!g(a) || (!ciclo && a >= M)){ i++; continue; } let b = a; while (b - ini < M && g(b + 1) && (ciclo || b + 1 < M) && b + 1 - ini < M) b++; trechos.push([a, b]); i = b - ini + 1; }
    for (const [a, b] of trechos){ // âncora: média ponderada da posição da parte apoiada; troca de calcanhar para bola sem salto
      let anc = null, parte = 0; const meio = Math.round((a + b) / 2); for (let k = a; k <= b; k++){ const m = g(k), s = em(k); let p = parte; if (!p || !(m & p)) p = m & 2 ? 2 : 1; const n = p === 2 ? 'bol' : 'cal'; if (p !== parte){ if (parte){ const ant = D[((k - 1) % M + M) % M]; anc = V.s(s[n], ant); anc[1] = chao; } else { anc = V.s(em(k)[n], [0, 0, 0]); anc[1] = chao; } parte = p; } const d = V.d(anc, s[n]); d[1] = Math.max(-s[n][1] + chao, Math.min(d[1], .06)); D[((k % M) + M) % M] = V.k(d, forca); }
      // centraliza: tira o desvio médio do trecho para dividir a correção entre os dois lados
      let mx = 0, mz = 0, n = 0; for (let k = a; k <= b; k++){ const d = D[((k % M) + M) % M]; mx += d[0]; mz += d[2]; n++; } for (let k = a; k <= b; k++){ const d = D[((k % M) + M) % M]; D[((k % M) + M) % M] = [d[0] - mx / n, d[1], d[2] - mz / n]; } }
    // no ar: volta ao natural entre um apoio e outro
    const R = D.slice(); for (let k = 0; k < M; k++) if (!D[k]){ let a = 1, b = 1; const pega = (i) => (ciclo ? D[((i % M) + M) % M] : i < 0 || i >= M ? [0, 0, 0] : D[i]); while (!pega(k - a) && a < M) a++; while (!pega(k + b) && b < M) b++; const A = pega(k - a) || [0, 0, 0], B = pega(k + b) || [0, 0, 0], u = suave(a / (a + b)); let x = V.m(A, B, u); x[1] = A[1] * Math.max(0, 1 - a / solta) + B[1] * Math.max(0, 1 - b / solta); R[k] = x; }
    des[L] = R; }
  let falta = 0; for (let k = 0; k < M; k++){ const f = c.f[k], W = E.mundo(f), T = {}; for (const L of ['L', 'R']){ const H = E.B[L]; T[L] = [V.s(W.p[H.pe], des[L][k]), W.q[H.pe]]; const s = sola(E, W, L), y = Math.min(s.cal[1], s.bol[1]) + des[L][k][1]; if (y < chao - .002) T[L][0][1] += chao - .002 - y; }
    // perna não alcança? desce a bacia
    let desce = 0; for (const L of ['L', 'R']){ const d = V.l(V.d(T[L][0], W.p[E.B[L].coxa])); desce = Math.max(desce, d - E.perna * .9975); } if (desce > 0){ f.p = [f.p[0], f.p[1] - Math.min(.05, desce * 1.05), f.p[2]]; E.refaz(f, W, 0); }
    for (const L of ['L', 'R']) falta = Math.max(falta, poePe(E, f, W, L, T[L][0], T[L][1])); }
  if (ciclo){ const a = c.f[0]; c.f[N - 1] = { q: a.q.slice(), p: [a.p[0] + avanco[0], a.p[1], a.p[2] + avanco[1]] }; }
  c.apoio = { L: alvo.L.K, R: alvo.R.K }; c.falta = falta; return c; }
// quanto o pé de apoio escorrega: pior e médio deslize (m) por apoio
export function mede(E, c, { v = [0, 0], alt = .02 } = {}){ let pior = 0, ruins = []; const dt = 1 / c.fps; for (const L of ['L', 'R']) for (const p of ['cal', 'bol']){ let ini = null, mx = 0; const fim = (k) => { if (ini && ini.n > 2){ pior = Math.max(pior, mx); ruins.push(+mx.toFixed(3)); } ini = null; mx = 0; }; c.f.forEach((f, k) => { const s = sola(E, E.mundo(f), L)[p], x = [s[0] + v[0] * k * dt, s[2] + v[1] * k * dt]; const K = c.apoio ? c.apoio[L][k % c.apoio[L].length] & (p === 'cal' ? 1 : 2) : s[1] < alt; if (!K) return fim(k); if (!ini) ini = { x, n: 0 }; ini.n++; mx = Math.max(mx, Math.hypot(x[0] - ini.x[0], x[1] - ini.x[1])); }); fim(); } let y = 9; for (const f of c.f){ const W = E.mundo(f); for (const L of ['L', 'R']){ const s = sola(E, W, L); y = Math.min(y, s.cal[1], s.bol[1]); } } return { pior: +pior.toFixed(4), media: +(ruins.reduce((a, b) => a + b, 0) / (ruins.length || 1)).toFixed(4), minY: +y.toFixed(3) }; }
// giro máximo por quadro (graus) de cada osso: acusa estalo
export function estalo(E, c, lim = 22, n = 0){ if (n){ const L = []; for (let i = 0; i < E.n; i++) for (let k = 1; k < c.f.length; k++){ const a = Q.ang(c.f[k].q[i], c.f[k - 1].q[i]); if (a > lim) L.push([+a.toFixed(0), E.nomes[i].slice(6) + '@' + (k / c.fps).toFixed(2)]); } return L.sort((a, b) => b[0] - a[0]).slice(0, n).map((x) => x.join(' ')); } let mx = 0, on = ''; for (let k = 1; k < c.f.length; k++) for (let i = 0; i < E.n; i++){ const a = Q.ang(c.f[k].q[i], c.f[k - 1].q[i]); if (a > mx){ mx = a; on = E.nomes[i] + '@' + (k / c.fps).toFixed(2); } } return [+mx.toFixed(1), on]; }

// ---------- laço: emenda o fim no começo ----------
export function laco(E, c, { mistura = .35, anda = false } = {}){ const n = Math.round(mistura * c.fps), N = c.f.length - n; const f = []; const des = V.d(c.f[N - 1 + 0].p, c.f[0].p);
  for (let k = 0; k < N; k++){ if (k >= n){ f.push(c.f[k]); continue; } const w = suave(k / n), a = c.f[N - 0 + k - 0] || c.f[c.f.length - 1], b = c.f[k]; const d = V.d(a.p, c.f[N].p); f.push({ q: a.q.map((q, i) => Q.s(q, b.q[i], w)), p: anda ? b.p : V.m(a.p, b.p, w) }); } f.push({ q: f[0].q.slice(), p: f[0].p.slice() }); return { ...c, f }; }
// suaviza (gauss) giros de ossos escolhidos
export function alisa(E, c, ossos, sig = 1, ciclo = false){ const N = c.f.length, r = Math.ceil(sig * 2.5), W = []; for (let i = -r; i <= r; i++) W.push(Math.exp(-i * i / (2 * sig * sig))); const M = ciclo ? N - 1 : N; const novo = ossos.map((o) => c.f.map((_, k) => { const ref = c.f[k].q[o]; let s = [0, 0, 0, 0]; for (let i = -r; i <= r; i++){ let j = k + i; j = ciclo ? ((j % M) + M) % M : Math.max(0, Math.min(N - 1, j)); const q = c.f[j].q[o], sg = q[0] * ref[0] + q[1] * ref[1] + q[2] * ref[2] + q[3] * ref[3] < 0 ? -1 : 1; for (let e = 0; e < 4; e++) s[e] += q[e] * sg * W[i + r]; } return Q.u(s); })); ossos.forEach((o, a) => c.f.forEach((f, k) => (f.q[o] = novo[a][k]))); return c; }

// ---------- gravação ----------
// os ossos do rosto (filhos da cabeça) ficam com a camada de rosto; clipe de corpo não grava neles
// clipe pode levar objetos: c.obj = { arma: [{ p, q }...] } vira o nó obj_arma, no mesmo referencial do ator
export function gravaGlb(E, arq, clipes, { tolQ = .12, tolP = .0012, rosto = false } = {}){
  const nodes = [], mapa = {}; const usa = []; E.nomes.forEach((n, i) => { const a = E.pai[i]; usa[i] = rosto || a < 0 || (usa[a] && a !== E.B.cab); }); E.nomes.forEach((n, i) => { if (!usa[i]) return; mapa[i] = nodes.length; nodes.push({ name: n, translation: E.t0[i].map((x) => +x.toFixed(6)), rotation: E.r0[i].map((x) => +x.toFixed(6)) }); }); E.nomes.forEach((n, i) => { if (usa[i] && E.pai[i] >= 0) (nodes[mapa[E.pai[i]]].children ||= []).push(mapa[i]); });
  const nObj = {}; for (const { c } of clipes) for (const o in c.obj || {}) if (nObj[o] === undefined){ nObj[o] = nodes.length; nodes.push({ name: 'obj_' + o }); }
  const buf = [], acs = [], bvs = []; let off = 0; const poe = (arr, type, ct, extra = {}) => { const b = Buffer.from(arr.buffer, arr.byteOffset, arr.byteLength); while (off % 4){ buf.push(Buffer.alloc(1)); off++; } bvs.push({ buffer: 0, byteOffset: off, byteLength: b.length }); buf.push(b); off += b.length; acs.push({ bufferView: bvs.length - 1, componentType: ct, count: arr.length / { SCALAR: 1, VEC3: 3, VEC4: 4 }[type], type, ...extra }); return acs.length - 1; };
  const anims = clipes.map(({ nome, c, pos = 'tudo' }) => { const N = c.f.length, A = { name: nome, samplers: [], channels: [] }, tempos = {};
    const reduz = (v, dist, inter) => { const k = [0]; let a = 0; while (a < N - 1){ let b = a + 1; while (b + 1 < N && b - a < 24){ let ok = true; for (let m = a + 1; m <= b && ok; m++) if (dist(inter(v[a], v[b + 1], (m - a) / (b + 1 - a)), v[m]) > 1) ok = false; if (!ok) break; b++; } k.push(b); a = b; } if (k.length === 2 && dist(v[0], v[N - 1]) < .5) return [0]; return k; };
    const tempo = (k) => { const s = k.join(); return (tempos[s] ??= poe(new Float32Array(k.map((x) => x / c.fps)), 'SCALAR', 5126, { min: [k[0] / c.fps], max: [k[k.length - 1] / c.fps] })); };
    for (let i = 0; i < E.n; i++){ if (!usa[i]) continue; const v = c.f.map((f) => f.q[i]), k = reduz(v, (a, b) => Q.ang(a, b) / (/Finger/.test(E.nomes[i]) ? tolQ * 4 : tolQ), Q.s), o = new Int16Array(k.length * 4); let ant = null; k.forEach((x, j) => { let q = v[x]; if (ant && q[0] * ant[0] + q[1] * ant[1] + q[2] * ant[2] + q[3] * ant[3] < 0) q = q.map((y) => -y); ant = q; for (let e = 0; e < 4; e++) o[j * 4 + e] = Math.round(q[e] * 32767); }); A.samplers.push({ input: tempo(k), output: poe(o, 'VEC4', 5122, { normalized: true }), interpolation: 'LINEAR' }); A.channels.push({ sampler: A.samplers.length - 1, target: { node: mapa[i], path: 'rotation' } }); }
    { const v = c.f.map((f) => f.p), k = reduz(v, (a, b) => V.l(V.d(a, b)) / tolP, V.m); if (k.length === 1) k.push(N - 1); A.samplers.push({ input: tempo(k), output: poe(new Float32Array(k.flatMap((x) => v[x])), 'VEC3', 5126), interpolation: 'LINEAR' }); A.channels.push({ sampler: A.samplers.length - 1, target: { node: 0, path: 'translation' } }); }
    for (const o in c.obj || {}){ const T = c.obj[o], no = nObj[o], kp = reduz(T.map((x) => x.p), (a, b) => V.l(V.d(a, b)) / .0015, V.m), kq = reduz(T.map((x) => x.q), (a, b) => Q.ang(a, b) / .3, Q.s), oq = new Int16Array(kq.length * 4); let ant = null; kq.forEach((x, j) => { let q = T[x].q; if (ant && q.reduce((s, y, i) => s + y * ant[i], 0) < 0) q = q.map((y) => -y); ant = q; q.forEach((y, e) => (oq[j * 4 + e] = Math.round(y * 32767))); });
      A.samplers.push({ input: tempo(kp), output: poe(new Float32Array(kp.flatMap((x) => T[x].p)), 'VEC3', 5126), interpolation: 'LINEAR' }); A.channels.push({ sampler: A.samplers.length - 1, target: { node: no, path: 'translation' } }); A.samplers.push({ input: tempo(kq), output: poe(oq, 'VEC4', 5122, { normalized: true }), interpolation: 'LINEAR' }); A.channels.push({ sampler: A.samplers.length - 1, target: { node: no, path: 'rotation' } }); }
    return A; });
  while (off % 4){ buf.push(Buffer.alloc(1)); off++; } const bin = Buffer.concat(buf), j = { asset: { version: '2.0', generator: 'Asen Studios, oficina de animacao' }, scene: 0, scenes: [{ nodes: [0, ...Object.values(nObj)] }], nodes, animations: anims, accessors: acs, bufferViews: bvs, buffers: [{ byteLength: bin.length }] };
  let js = Buffer.from(JSON.stringify(j)); if (js.length % 4) js = Buffer.concat([js, Buffer.alloc(4 - js.length % 4, 32)]); const h = Buffer.alloc(20); h.writeUInt32LE(0x46546c67, 0); h.writeUInt32LE(2, 4); h.writeUInt32LE(28 + js.length + bin.length, 8); h.writeUInt32LE(js.length, 12); h.writeUInt32LE(0x4e4f534a, 16); const h2 = Buffer.alloc(8); h2.writeUInt32LE(bin.length, 0); h2.writeUInt32LE(0x004e4942, 4); fs.writeFileSync(arq, Buffer.concat([h, js, h2, bin])); return 28 + js.length + bin.length; }
// arrasto de verdade: quanto o ponto da sola que está encostado (abaixo de 1,2 cm) anda pelo chão sem levantar, por apoio. Devolve [cm, pé, instante]
export function arrasto(E, c, { v = 0, chao = .012 } = {}){ let pior = [0]; for (const L of ['L', 'R']){ let ini = null, ant = null, soma = 0; for (let k = 0; k < c.f.length; k++){ const s = sola(E, E.mundo(c.f[k]), L), p = s.cal[1] < s.bol[1] - .004 ? 'cal' : 'bol', y = Math.min(s.cal[1], s.bol[1]); if (y > chao){ ini = null; ant = null; soma = 0; continue; } if (ini === null){ ini = k; soma = 0; } if (ant){ const a = ant[p], b = s[p]; soma += Math.hypot(b[0] - a[0], b[2] + v / c.fps - a[2]); } ant = s; if (soma > pior[0]) pior = [soma, L, k / c.fps]; } } return [+(pior[0] * 100).toFixed(1), ...pior.slice(1)]; }
// giro parado: em vez de o pé rodar arrastado, ele pisa. Cada pé fica cravado (posição e rumo) e troca de lugar em passos curtos, com o tempo tirado da própria captura
export function pisaGiro(E, c, { alto = .055, passo = 34, dmin = 9, ate = 1e9, anda = false } = {}){ const N = c.f.length, Ws = c.f.map((f) => E.mundo(f)), inv = {}, S = {}, Y = {}; for (const L of ['L', 'R']){ inv[L] = Q.i(E.rep.q[E.B[L].pe]); S[L] = Ws.map((W) => sola(E, W, L)); let a = 0; Y[L] = Ws.map((W, k) => { const v = Q.v(Q.m(W.q[E.B[L].pe], inv[L]), [0, 0, 1]); let y = Math.atan2(v[0], v[2]); while (y - a > Math.PI) y -= 2 * Math.PI; while (y - a < -Math.PI) y += 2 * Math.PI; a = y; return y; }); }
  const M = Math.min(N - 1, ate), meio = (L, k) => V.k(V.s(S[L][k].cal, S[L][k].bol), .5), falta = (L, de, k) => Math.max(0, V.l(V.d(V.s(meio(L, de), [0, E.B[L].tornoz, 0]), Ws[k].p[E.B[L].coxa])) / E.perna - .985) * 30 + Math.abs(Y[L][k] - Y[L][de]) / G / passo + Math.hypot(...[0, 2].map((e) => meio(L, k)[e] - meio(L, de)[e])) / .16;
  // agenda: um pé por vez; anda o que está mais longe de onde deveria estar
  const pl = { L: [[0, 0]], R: [[0, 0]] }, onde = { L: 0, R: 0 }; let k = 0, ult = null; while (k < M){ const fim = Math.min(M, k + dmin), a = falta('L', onde.L, fim), b = falta('R', onde.R, fim); let L = a > b ? 'L' : 'R'; if (ult === L && (L === 'L' ? b : a) > (anda ? .2 : .35)) L = L === 'L' ? 'R' : 'L'; const d = L === 'L' ? a : b, ultimo = k > M - dmin * 3 && d > .10; if ((d > .8 || ultimo) && M - k >= dmin - 1){ let alvo = Math.min(M, fim + Math.round(dmin * .8)); if (anda){ let mv = 1e9; for (let q = fim; q <= Math.min(M, fim + 13); q++){ const v = V.l(V.d(meio(L, Math.min(M, q + 1)), meio(L, Math.max(0, q - 1)))) + Math.max(0, Math.min(S[L][q].cal[1], S[L][q].bol[1]) - .02) * 2 + Math.abs(q - fim - dmin * .7) * .0006; if (v < mv){ mv = v; alvo = q; } } } pl[L].push([k, fim, alvo]); onde[L] = alvo; ult = L; k = fim + 1; } else k++; }
  for (const L of ['L', 'R']){ const P = pl[L]; const em = (i) => (i === 0 ? 0 : P[i][2]); for (let q = 0; q < N; q++){ if (q > M) break; let i = P.length - 1; while (i > 0 && q < P[i][0]) i--; const A = em(i); let p = meio(L, A), y = Y[L][A], up = 0; if (i > 0 && q < P[i][1]){ const B = em(i - 1), u = (q - P[i][0]) / (P[i][1] - P[i][0]), s = suave(u); p = V.m(meio(L, B), p, s); y = Y[L][B] + (y - Y[L][B]) * s; up = Math.sin(Math.PI * u); } c.f[q]['_' + L] = { p: [p[0], 0, p[2]], y, up }; } }
  const TT = [], DS = []; for (let q = 0; q <= M; q++){ const f = c.f[q], W = E.mundo(f), T = {}; let desce = 0; for (const L of ['L', 'R']){ const a = f['_' + L], H = E.B[L], ry = Q.e([0, 1, 0], a.y), rp = Q.e([1, 0, 0], 14 * G * a.up), R = Q.m(ry, rp), off = V.k(V.s([0, -H.tornoz, -.055], [H.bola[0], -H.tornoz, H.bola[2]]), .5), pe = V.d([a.p[0], a.up * alto, a.p[2]], Q.v(ry, off)); T[L] = [pe, Q.m(R, E.rep.q[H.pe])]; desce = Math.max(desce, V.l(V.d(pe, W.p[H.coxa])) - E.perna * .985); } TT.push(T); DS.push(Math.min(.11, desce * 1.06)); }
  { const mx = DS.map((_, q) => Math.max(...DS.slice(Math.max(0, q - 4), q + 5))); for (let q = 0; q <= M; q++){ let a = 0, w = 0; for (let j = -4; j <= 4; j++){ const g = Math.exp(-j * j / 8); a += g * mx[Math.max(0, Math.min(M, q + j))]; w += g; } DS[q] = a / w; } }
  for (let q = 0; q <= M; q++){ const f = c.f[q], T = TT[q]; f.p = [f.p[0], f.p[1] - DS[q], f.p[2]]; const W = E.mundo(f); for (const L of ['L', 'R']){ poePe(E, f, W, L, T[L][0], T[L][1]); f.q[E.B[L].dedo] = E.r0[E.B[L].dedo]; delete f['_' + L]; } } return c; }
// tranco: osso que muda de velocidade de repente. Espalha o pico para os quadros vizinhos; trava = janelas em que a mão está encostada em alguma coisa e não pode sair
export function desempena(E, c, { lim = 780, trava = {}, ciclo = false, ossos = null, voltas = 220, excecao = [] } = {}){ const N = c.f.length, M = ciclo ? N - 1 : N, g = (k) => (ciclo ? ((k % M) + M) % M : k), gr = ossos ? [[ossos, null]] : ['L', 'R'].map((L) => [[E.B[L].clav, E.B[L].braco, E.B[L].ante, E.B[L].mao], L]); let mexeu = 0;
  for (const [O, L] of gr){ const T = trava[L] || [], pr = (k) => T.some(([a, b]) => k / c.fps >= a - .001 && k / c.fps <= b + .001), li = (k) => (excecao.some((x) => (!x[2] || x[2] === L) && k / c.fps >= x[0] && k / c.fps <= x[1]) ? 1700 : lim); for (const o of O) for (let v = 0; v < voltas; v++){ let pior = 0; const quer = new Set(); for (let k = 1; k < N; k++){ const w = Q.ang(c.f[k].q[o], c.f[k - 1].q[o]) * c.fps; if (w > li(k)){ pior = Math.max(pior, w); for (let j = k - 3; j <= k + 2; j++) if (ciclo || (j > 0 && j < N - 1)) quer.add(g(j)); } } if (!pior) break; mexeu++; const nv = []; for (const k of quer){ if (pr(k)) continue; const a = c.f[ciclo ? g(k - 1) : k - 1].q[o], b = c.f[ciclo ? g(k + 1) : k + 1].q[o]; nv.push([k, Q.s(c.f[k].q[o], Q.s(a, b, .5), .6)]); } for (const [k, q] of nv) c.f[k].q[o] = q; if (ciclo) c.f[N - 1].q[o] = c.f[0].q[o].slice(); } } c.desempenos = mexeu; return c; }
export const pernasDe = (E) => ['L', 'R'].flatMap((L) => [E.B[L].coxa, E.B[L].perna, E.B[L].pe, E.B[L].dedo]);
