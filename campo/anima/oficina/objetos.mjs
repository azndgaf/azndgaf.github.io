// Objetos na mão. O objeto manda: ele tem a trajetória dele e as mãos correm atrás dos pontos de pega. Assim a mão sempre encosta.
import { V, Q, G, suave } from './nucleo.mjs'; import { PALMA } from './ator.mjs';
// referencial de cada objeto: +Z para a frente dele, +Y para cima. Pega = { p: meio da palma, f: direção dos dedos, n: para onde a palma olha, g: quanto fecha }
export const ARMA = { comp: [-.30, .65], // cabo na origem, cano para +Z
  D: { p: [-.018, -.055, -.02], f: V.u([0, -.30, .95]), n: [1, 0, 0], g: [.45, .42, .85, .9, .92] }, E: { p: [.0, -.045, .32], f: V.u([-.92, .15, .25]), n: V.u([.12, 1, 0]), g: [.35, .62, .66, .68, .7] }, Ecima: { p: [0, .03, .32], f: V.u([-.9, -.1, .3]), n: V.u([0, -1, 0]), g: [.35, .6, .64, .66, .7] } };
export const BOLSA = { tam: [.32, .30, .60], // largura, altura, comprimento. Origem no meio do fundo; alça em cima
  alca: { p: [0, .345, 0], f: V.u([1, -.1, 0]), n: [0, 1, 0], g: .92 } };
export const pega = (o, k, s = 1, rec = .028) => { const f = Q.v(o.q, k.f), n = Q.v(o.q, k.n), m = V.s(o.p, Q.v(o.q, k.p)); return { p: V.s(V.s(m, V.k(f, -PALMA)), V.k(n, -rec)), f, n, g: k.g }; };
export const mistO = (a, b, w) => ({ p: V.m(a.p, b.p, w), q: Q.s(a.q, b.q, w) });
// chaves [[t0, t1, pose ou função(t, ctx), arco?]...]: parado de t0 a t1, viaja entre uma e outra
export const trilho = (K) => (t, c) => { let i = K.findIndex((k) => t <= k[1]); if (i < 0) i = K.length - 1; const v = (k, x) => (typeof k[2] === 'function' ? k[2](x, c) : k[2]), a = K[i]; if (t >= a[0] || !i) return v(a, t); const b = K[i - 1], u = (t - b[1]) / (a[0] - b[1]), s = a[4] ? a[4](u) : suave(u), r = mistO(v(b, t), v(a, t), s); if (a[3]) r.p = V.s(r.p, V.k(a[3], Math.sin(Math.PI * s))); return r; };
// pose presa ao peito: posição a partir do osso Spine2, giro relativo ao peito
export const noPeito = (p, q) => (t, c) => ({ p: V.s(c.c2, Q.v(c.R, p)), q: Q.m(c.R, q) });
export const base3 = (z, y) => { z = V.u(z); y = V.u(V.d(y, V.k(z, V.p(z, y)))); return Q.b(V.x(y, z), y, z); };
