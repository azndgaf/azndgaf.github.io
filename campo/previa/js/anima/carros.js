// Encaixe das cenas de tomar o carro em cada carro. As cenas foram feitas num hatch de prova; daqui sai quanto cada peça do seu carro difere dele.
//   import { encaixe } from './carros.js?v=66';  novoRoubo(banco, { carro: { raiz, ocupantes, ...encaixe(json) }, ... })
// Do json do carro vêm a dobradiça (pivos.porta_f_e) e o volante. A maçaneta de fora não está no json: foi medida na malha L0, no meio da peça. Se um dia entrar em json.pivos.macaneta_f_e, ela manda.
import * as THREE from 'three'; const V3 = THREE.Vector3;
const REF = { dobra: [.792, 0, .805], volante: [.345, .935, .475], macaneta: [.842, .815, 0], porta_borda: [.715, 1.03, .16], porta_puxador: [.735, .73, .06], peitoril: 1.042 };
export const MACANETA = { 'tor-quintal': [.827, .832, -.09], 'tor-caixote': [.788, .81, -.36], 'tor-terceirao': [.810, .81, -.03], 'druida': [.815, .828, -.03] };
const PEITORIL = { 'tor-quintal': 1.042, 'tor-caixote': .927, 'tor-terceirao': .962, 'druida': 1.002 };
// altura livre: forro do teto e travessa de cima da porta (x acima de 0,48), até o meio do vão; dali para a frente o para-brisa desce. Medido na malha L0
const VAO = { 'tor-quintal': [1.325, 1.315], 'tor-caixote': [1.30, 1.265], 'tor-terceirao': [1.275, 1.225], 'druida': [1.345, 1.27] };
const naPorta = (p, d, g, o) => { const s = Math.sin(g), c = Math.cos(g), x = p[0] - d[0], z = p[2] - d[2]; return o.set(d[0] + x * c + z * s, p[1], d[2] - x * s + z * c); };
export function encaixe(J){ const id = J.id, P = J.pivos, d = P.porta_f_e, v = P.volante, m = P.macaneta_f_e || MACANETA[id] || [d[0] + .05, REF.macaneta[1], d[2] - .80], zb = v[2] - REF.volante[2], raiz = [0, 0, zb + (m[2] - REF.macaneta[2] - zb) * .22] /* entre o banco e a maçaneta: o braço alcança as duas */, dx = d[0] - REF.dobra[0], vao = P.vao_f || VAO[id] || [J.alt - .10, J.alt - .13], novo = { macaneta: m, porta_borda: [REF.porta_borda[0] + dx, REF.porta_borda[1] + (PEITORIL[id] || 1) - REF.peitoril, d[2] - (REF.dobra[2] - REF.porta_borda[2])], porta_puxador: [REF.porta_puxador[0] + dx, REF.porta_puxador[1], d[2] - (REF.dobra[2] - REF.porta_puxador[2])] }, a = new V3(), b = new V3(), R = new V3(...raiz);
  return { id, parte: [1.27, -.40 + raiz[2]], baixo: raiz, pontos: novo, teto: (x, z) => (Math.abs(x) > .70 || z < -.9 ? 9 : (Math.abs(x) > .48 ? vao[1] : vao[0]) - Math.max(0, z - .10) * .55),
    // alvo da mão, com a porta aberta em `ang` radianos: quanto somar ao punho do clipe, já com o corpo deslocado por `baixo`
    desvio(alvo, ang = 0){ if (alvo === 'volante') return new V3(v[0], v[1], v[2]).sub(b.fromArray(REF.volante)).sub(R); const n = novo[alvo]; if (!n) return null; return naPorta(n, d, -ang, a).clone().sub(naPorta(REF[alvo], REF.dobra, -ang, b)).sub(R); },
    onde: (alvo, ang = 0) => (alvo === 'volante' ? new V3(...v) : naPorta(novo[alvo], d, -ang, new V3())) }; }
