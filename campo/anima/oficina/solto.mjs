// Parado solto: peso numa perna, a outra folgada, braço caído rente ao corpo e dedos meio dobrados. Um para mulher de 35 (Marina), um para homem de 63 (Nelson)
import { V, Q, G, poePe, rumo, cravaPes, dur } from './nucleo.mjs'; import { braco, postura } from './malas.mjs';
const JEITO = {
  f: { peso: -1, vai: .024, cai: 2.6, sobe: .004, livre: { frente: .055, fora: .012, gira: 13 }, peito: [-1.5, 0, 0], cab: [6, 0, 0], mao: { L: { fora: .004, frente: .062, dobra: .984, dedo: [.14, .13, .19, .25, .31] }, R: { fora: .008, frente: .088, dobra: .974, dedo: [.20, .19, .27, .33, .38] } } },
  m: { peso: 1, vai: .020, cai: 1.8, sobe: .002, livre: { frente: .045, fora: .006, gira: 9 }, peito: [2.5, 0, 0], cab: [-2.5, 0, 0], mao: { L: { fora: .010, frente: .085, dobra: .974, dedo: [.18, .22, .29, .35, .40] }, R: { fora: .010, frente: .058, dobra: .984, dedo: [.14, .17, .23, .29, .34] } } }
};
export function solto(E, c, s){ const J = JEITO[s], T = dur(c), livre = J.peso > 0 ? 'R' : 'L', sl = livre === 'L' ? 1 : -1, y = (t, n, f = 0) => Math.sin(2 * Math.PI * (n * t / T + f));
  postura(E, c, { peito: J.peito, cab: J.cab });
  c.f.forEach((f) => { const W0 = E.mundo(f), h = Q.e([0, 1, 0], rumo(E, f)), pe = {}; for (const L of ['L', 'R']) pe[L] = [W0.p[E.B[L].pe], W0.q[E.B[L].pe]];
    f.p = V.s(f.p, Q.v(h, [J.vai * J.peso, J.sobe, 0])); const gi = (o, g) => { const W = E.mundo(f); E.poeMundo(f, W, o, Q.m(Q.m(Q.m(h, Q.e([0, 0, 1], g * G)), Q.i(h)), W.q[o])); }; gi(0, J.cai * J.peso); gi(E.B.c1, -J.cai * .9 * J.peso); gi(E.B.c2, -J.cai * .7 * J.peso); gi(E.B.pesc, J.cai * .5 * J.peso);
    const W = E.mundo(f), q = Q.e([0, 1, 0], sl * J.livre.gira * G); pe[livre] = [V.s(pe[livre][0], Q.v(h, [sl * J.livre.fora, 0, J.livre.frente])), Q.m(q, pe[livre][1])]; for (const L of ['L', 'R']) poePe(E, f, W, L, ...pe[L]); });
  for (const L of ['L', 'R']){ const M = J.mao[L], H = E.B[L], P = E.rep.p, comp = V.l(V.d(P[H.braco], P[H.ante])) + V.l(V.d(P[H.ante], P[H.mao])), fz = L === 'L' ? .13 : .61;
    braco(E, c, L, (t, X) => { const S = X.s, d = comp * (M.dobra + .003 * y(t, 2, fz)), fora = S * (M.fora + .003 * y(t, 1, fz)), fr = M.frente + .007 * y(t, 1, fz + .3) + .003 * y(t, 3, fz);
      return { p: V.s(X.o, [fora, -Math.sqrt(d * d - fora * fora - fr * fr), fr]), polo: [S * .30, -.05, -1], f: [S * .02, -1, .20 + .03 * y(t, 1, fz + .1)], n: [-S, 0, -.50], g: M.dedo.map((x, i) => x + .035 * y(t, 2, fz + i * .07)) }; }); }
  cravaPes(E, c, { ciclo: true, chao: .02 }); return c; }
