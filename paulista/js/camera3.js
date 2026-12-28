// Braço da câmera em terceira pessoa (recado EG 1): uma esfera de 20 cm sai da cabeça e vai até o lugar da câmera; se encontra parede, poste, tronco ou carro, a câmera encurta depressa e volta devagar.
import { boxes, trees } from './shared.js?v=59';
const M = .2;
// fração livre (0 a 1) do segmento que sai de (x, y, z) na direção (dx, dy, dz)
export function livre(x, y, z, dx, dy, dz, veiculos, menos, m = M){
  let f = 1; const comp2 = dx * dx + dz * dz;
  const caixa = (ox, oy, oz, ax, ay, az, x0, x1, y0, y1, z0, z1) => { let t0 = 0, t1 = f; for (const [o, d, lo, hi] of [[ox, ax, x0 - m, x1 + m], [oy, ay, y0 - m, y1 + m], [oz, az, z0 - m, z1 + m]]){ if (Math.abs(d) < 1e-6){ if (o < lo || o > hi) return; continue; } let a = (lo - o) / d, c = (hi - o) / d; if (a > c){ const k = a; a = c; c = k; } if (a > t0) t0 = a; if (c < t1) t1 = c; if (t0 >= t1) return; } if (t0 > 0 && t0 < f) f = t0; };
  for (const b of boxes){ if (b[4] < .9 || Math.min(x, x + dx) > b[1] + m || Math.max(x, x + dx) < b[0] - m || Math.min(z, z + dz) > b[3] + m || Math.max(z, z + dz) < b[2] - m) continue; caixa(x, y, z, dx, dy, dz, b[0], b[1], b[5] || 0, b[4], b[2], b[3]); }
  if (comp2 > 1e-4) for (const t of trees){ const ox = x - t[0], oz = z - t[1]; if (Math.abs(ox) > 12 || Math.abs(oz) > 12) continue; const r = .24 + m, bb = ox * dx + oz * dz, cc = ox * ox + oz * oz - r * r, D = bb * bb - comp2 * cc; if (D <= 0 || cc < 0) continue; const k = (-bb - Math.sqrt(D)) / comp2; if (k > 0 && k < f) f = k; }
  if (veiculos) for (const c of veiculos){ if (c === menos) continue; const ex = x - c.x, ez = z - c.z; if (Math.abs(ex) > 16 || Math.abs(ez) > 16) continue; const ux = c.ux === undefined ? c.dir || 1 : c.ux, uz = c.uz || 0, h = c.type === 3 ? 3.1 : c.type === 4 ? 1.1 : 1.5, l = (c.len || 4) / 2, w = c.type === 3 ? 1.25 : c.type === 4 ? .4 : .9; caixa(ex * ux + ez * uz, y, -ex * uz + ez * ux, dx * ux + dz * uz, dy, -dx * uz + dz * ux, -l, l, 0, h, -w, w); }
  return f;
}
// guarda quanto do braço está aberto; passo devolve a fração suavizada (encurta em uns 0,1 s, volta em cerca de 1 s) e nunca passa do obstáculo
export function braco(){ let f = 1; return { get f(){ return f; }, zera(){ f = 1; }, passo(dt, alvo, comp){ f += (alvo - f) * (1 - Math.exp(-dt * (alvo < f ? 26 : 2.6))); const folga = .1 / Math.max(.3, comp); if (f > alvo + folga) f = alvo + folga; f = Math.max(0, Math.min(1, f)); return f; } }; }
export const PE = { perto: { atras: 2.2, lado: .42, sobe: .02 }, longe: { atras: 4.5, lado: .12, sobe: .42 } };
