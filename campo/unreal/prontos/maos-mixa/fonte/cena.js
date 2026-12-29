// A fechadura do alvo-mixa.py em metros. Origem no centro do rasgo, na face da porta. x entra na porta, y para a direita de quem olha, z para cima
// ang: giro da mixa em graus. 0 = cabo embaixo, + = cabo para a direita, - = para a esquerda. No mixa.js: ang = angulo - 90
import { V3, pg, G } from '../../maos/fonte/corpo.js'; import { capsula, caixa } from '/campo/anima/maos.js'; import * as THREE from 'three';
export const alvo = ([X, Y, Z]) => [Y * .1, X * .1, Z * .1];           // unidade do alvo-mixa.py (10 cm; frente = -Y; rasgo em z 0) -> metros daqui
export const ARAME = [[0, .02, .016], [0, -.09, .016], [.006, -.20, .012], [.030, -.33, -.035], [.075, -.47, -.17], [.115, -.60, -.36], [.150, -.70, -.55]].map(alvo);
export const CABO = [[.120, -.615, -.385], [.150, -.70, -.55], [.185, -.80, -.74], [.225, -.90, -.95]].map(alvo);
export const RC = .0038;       // raio do cabo com a fita
export const MACA = [[0, -.16, 1.02], [-.03, -.43, 1.02], [-.29, -.485, 1.012], [-.55, -.50, 1.005], [-.85, -.485, 1.012], [-1.10, -.46, 1.02]].map(alvo), RM = .0083, EIXO_M = [-.043, 0, .102];
export const DOBRADICA = -.74, ALTURA = .918;
export const gira = ([x, y, z], a) => { const c = Math.cos(a * G), s = Math.sin(a * G); return [x, y * c - z * s, y * s + z * c]; };
export const giraM = ([x, y, z], a) => { const c = Math.cos(a * G), s = Math.sin(a * G); return [x, (y - EIXO_M[1]) * c - (z - EIXO_M[2]) * s + EIXO_M[1], (y - EIXO_M[1]) * s + (z - EIXO_M[2]) * c + EIXO_M[2]]; };
export const abre = ([x, y, z], a) => { const c = Math.cos(a * G), s = Math.sin(a * G), Y = y - DOBRADICA; return [x * c + Y * s, DOBRADICA + Y * c - x * s, z]; };   // a porta gira para dentro
const min = (L) => (p) => { let m = 9; for (const f of L) m = Math.min(m, f(p)); return m; }, tubo = (P, r) => min(P.slice(1).map((b, i) => capsula(pg(P[i]), pg(b), r)));
export const dArame = (a) => tubo(ARAME.slice(1).map((p) => gira(p, a)), .00075), dCabo = (a) => tubo(CABO.map((p) => gira(p, a)), RC);
export const dMaca = (m = 0, porta = 0) => tubo(MACA.map((p) => abre(giraM(p, m), porta)), RM);
export const dPorta = (() => { const L = [caixa(pg([-.0024, 0, .052]), new THREE.Quaternion(), [.022, .1025, .0024], .002), capsula(pg([-.0005, 0, 0]), pg([-.0010, 0, 0]), .0085), capsula(pg([0, 0, .102]), pg([-.004, 0, .102]), .0135), (p) => -p.z]; return min(L); })();   // p.z da cena = x daqui; a face é x = 0 e a pessoa está em x < 0
export const daPorta = (dist, porta) => (p) => { if (!porta) return dist(p); const c = Math.cos(porta * G), s = Math.sin(porta * G), x = p.z, y = -p.x - DOBRADICA; return dist(new V3(-(DOBRADICA + x * s + y * c), p.y, x * c - y * s)); };
