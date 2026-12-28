// Trabalha fora da linha principal: desenha a casa e calcula a luz. O jogo só recebe listas prontas para a placa.
import { decora } from './decora.js'; import { morador } from './morador.js'; import { padaria } from './padaria.js'; import { trapo } from './trapo.js'; import { zeraPecas } from './malha.js'; import { criaLuz } from './luz.js';
const FEITIO = { apartamento: (s, D) => decora(s, D, morador(s)), padaria: (s, D, op) => padaria(s, D, op), trapo: (s, D, op) => trapo(s, D, op) }; export const registra = (n, f) => { FEITIO[n] = f; };
// casa pronta para viajar: nada de função nem de classe
export function monta(tipo, semente, D, op){ zeraPecas(); const t = performance.now(), c = FEITIO[tipo](semente, D, op), malhas = {}; for (const [n, m] of Object.entries(c.malhas)){ const d = m.dados(); if (d.n) malhas[n] = d; } const partes = c.partes.map(({ malha, ...p }) => ({ ...p, d: malha.dados() })); return { ...c, malhas, partes, vidro: c.vidro.dados(), esp: D.esp || null, ms: performance.now() - t }; }
const ligas = (c) => [...Object.values(c.malhas), c.vidro, ...c.partes.map((p) => p.d)].flatMap((d) => [d.P, d.N, d.U, d.K, d.M, d.Q, d.I].map((a) => a.buffer));
if (typeof WorkerGlobalScope !== 'undefined' && self instanceof WorkerGlobalScope){ let L = null, casa = null; self.onmessage = ({ data: d }) => {
  if (d.casa){ D0 = d.D; casa = monta(d.casa, d.semente, { ...d.D }, d.op); L = criaLuz(casa.planta, casa.furados); L.casa = casa; self.postMessage({ casa }); }        // aqui fica uma cópia para a luz
  if (d.matrizes){ L.monta([...Object.values(casa.malhas), ...casa.partes.map((p, i) => ({ ...p.d, mat: d.matrizes[i] }))]); const s = L.sdf.slice(); const v = L.sombras(d.lampadas); self.postMessage({ sdf: s, medidas: L.medidas, ...v }, [s.buffer, v.vis[0].buffer, v.vis[1].buffer]); }
  if (d.acende){ const r = L.acende(d.acende); self.postMessage(r, [...r.sh.map((a) => a.buffer), r.rad.buffer, r.lugar.buffer]); } }; let D0 = null; void D0; void ligas; }
