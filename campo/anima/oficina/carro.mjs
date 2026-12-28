// Medidas do carro (eixos do carro: +X esquerda, +Y cima, +Z frente). Padrão: hatch de prova. O jogo passa as do carro dele e a mão se corrige sozinha.
import { V, Q, G } from './nucleo.mjs'; import { PALMA } from './ator.mjs';
export const CARRO = { quadril: [.345, .575, -.085], volante: { c: [.345, .935, .475], raio: .187, eixo: V.u([0, .407, -.914]) }, dobra: [.792, 0, .805], abre: 65, macaneta: [.842, .815, .0], puxador: [.735, .73, .06], piso: .225, soleira: .36, teto: [.60, 1.325], pedal: [.30, .30, .76], freio: [.40, .30, .74], embreagem: [.50, .30, .74], cambio: [-.0, .60, .30] };
export const porta = (g, p, C = CARRO) => { const r = Q.e([0, 1, 0], -g * G), d = V.d(p, C.dobra); return V.s(C.dobra, Q.v(r, d)); }; // ponto preso à porta aberta em g graus
export const portaQ = (g) => Q.e([0, 1, 0], -g * G);
// mão no aro: a = ângulo do ponto (graus, 0 no alto, positivo para a direita do motorista), giro = giro do volante (graus, positivo para a esquerda)
export function noAro(L, a, giro = 0, C = CARRO){ const v = C.volante, n = v.eixo, r = [-1, 0, 0], u = V.u(V.x(r, n)), up = u[1] < 0 ? V.k(u, -1) : u, k = (a - giro) * G; const dr = V.s(V.k(r, Math.sin(k)), V.k(up, Math.cos(k))), P = V.s(v.c, V.k(dr, v.raio)), tg = V.k(V.s(V.k(r, Math.cos(k)), V.k(up, -Math.sin(k))), L === 'L' ? 1 : -1);
  // dedos passam por fora do aro para a frente; palma apoiada no aro, virada para o centro
  const f = V.u(V.s(V.k(n, -.62), V.k(tg, .72))), nn = V.u(V.s(V.k(dr, -.92), V.k(n, -.38))); return { p: V.s(V.s(P, V.k(f, -PALMA)), V.k(nn, -.030)), f, n: nn, g: [.55, .72, .76, .78, .8] }; }
