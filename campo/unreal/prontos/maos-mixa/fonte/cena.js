// A fechadura do alvo-mixa.py em metros. Origem no centro do rasgo, na face da porta. x entra na porta, y para a direita de quem olha, z para cima
// ang: giro da mixa em graus. 0 = cabo embaixo, + = cabo para a direita, - = para a esquerda. No mixa.js: ang = angulo - 90
import { V3, pg, G } from '../../maos/fonte/corpo.js'; import { capsula, caixa } from '/campo/anima/maos.js'; import * as THREE from 'three';
// Medidas das pecas de campo/unreal/prontos/fechadura (Materiais). mm da peca: X direita, Y = -fora, Z cima
export const ENCAIXE = { comum: .0069, reforcada: .0139, multiponto: .0107 };      // a boca do rasgo sai isso da porta
const pc = ([X, Y, Z]) => [Y / 100 - ENCAIXE.comum, X / 100, Z / 100 - .0008];      // cm da mixa.glb -> metros daqui, encaixada na comum
export const ARAME = [[0, .8, .1], [0, -.60, .06], [.03, -1.20, -.01], [.10, -1.76, -.17], [.22, -2.30, -.44], [.52, -3.18, -1.21], [.94, -4.12, -2.57], [1.30, -4.93, -4.02], [1.65, -5.70, -5.50]].map(pc);
export const CABO = [[1.62, -5.63, -5.35], [2.22, -6.95, -7.99], [2.82, -8.18, -10.48], [3.45, -9.10, -11.90]].map(pc);
export const RC = .0033, RL = .0013;       // o cabo e oval: 9,2 x 6,6 mm. LARGO = para onde ele e mais largo, com o cabo embaixo
const t_ = CABO[2].map((v, i) => v - CABO[1][i]), nt = Math.hypot(...t_), tz = t_[2] / nt, l_ = [-t_[0] / nt * tz, -t_[1] / nt * tz, 1 - tz * tz], nl = Math.hypot(...l_); export const LARGO = l_.map((v) => v / nl);
const m_ = (L, z) => L.map(([X, Y, Z]) => [Y, X, z + Z]);
// macaneta: linha do meio, raio e quanto ela tem de altura alem do raio (as de verdade nao sao redondas)
export const TRANCA = { comum: { z: .070, L: m_([[0, -.0185, 0], [0, -.034, 0], [-.0045, -.048, .0004], [-.019, -.0545, .0022], [-.045, -.056, .005], [-.075, -.0545, .003], [-.098, -.052, -.004], [-.113, -.050, -.0105]], .070), r: .0072, h: .0025, espelho: [.023, .106, .022, .0048], cil: .0096 },
  reforcada: { z: .085, L: m_([[0, -.0185, 0], [0, -.050, 0], [-.004, -.0575, 0], [-.013, -.060, 0], [-.070, -.060, 0], [-.133, -.060, 0]], .085), r: .0095, h: 0, espelho: [.028, .116, .026, .0085], cil: .0176 },
  multiponto: { z: .085, L: m_([[0, -.0185, 0], [0, -.050, 0], [-.004, -.056, 0], [-.030, -.056, 0], [-.080, -.056, 0], [-.136, -.056, 0]], .085), r: .0044, h: .0068, espelho: [.020, .131, .020, .0100], cil: .0119 } };
export const DOBRADICA = -.74, ALTURA = .918;
export const gira = ([x, y, z], a) => { const c = Math.cos(a * G), s = Math.sin(a * G); return [x, y * c - z * s, y * s + z * c]; };
export const giraM = ([x, y, z], a, tipo = 'comum') => { const c = Math.cos(a * G), s = Math.sin(a * G), Z = TRANCA[tipo].z; return [x, y * c - (z - Z) * s, y * s + (z - Z) * c + Z]; };
export const abre = ([x, y, z], a) => { const c = Math.cos(a * G), s = Math.sin(a * G), Y = y - DOBRADICA; return [x * c + Y * s, DOBRADICA + Y * c - x * s, z]; };   // a porta gira para dentro
const min = (L) => (p) => { let m = 9; for (const f of L) m = Math.min(m, f(p)); return m; }, tubo = (P, r) => min(P.slice(1).map((b, i) => capsula(pg(P[i]), pg(b), r)));
export const dArame = (a) => tubo(ARAME.slice(1).map((p) => gira(p, a)), .00075), dCabo = (a) => min([-RL, RL].map((k) => tubo(CABO.map((p) => gira(p.map((v, i) => v + LARGO[i] * k), a)), RC))), raioC = (c, a) => RC + RL * Math.abs(c.dot(pg(gira(LARGO, a))));
export const dMaca = (m = 0, porta = 0, tipo = 'comum') => { const T = TRANCA[tipo], F = (T.h ? [-T.h, 0, T.h] : [0]).map((k) => tubo(T.L.map(([x, y, z]) => abre(giraM([x, y, z + k], m, tipo), porta)), T.r)); return min(F); };
export const dPorta = (tipo = 'comum') => { const [w, h, z, e] = TRANCA[tipo].espelho, L = [caixa(pg([-e / 2, 0, z]), new THREE.Quaternion(), [w, h, e / 2], .002), capsula(pg([-TRANCA[tipo].cil + .007, 0, 0]), pg([0, 0, 0]), .0070), (p) => -p.z]; return min(L); };   // p.z da cena = x daqui; a face é x = 0 e a pessoa está em x < 0
export const daPorta = (dist, porta) => (p) => { if (!porta) return dist(p); const c = Math.cos(porta * G), s = Math.sin(porta * G), x = p.z, y = -p.x - DOBRADICA; return dist(new V3(-(DOBRADICA + x * s + y * c), p.y, x * c - y * s)); };
