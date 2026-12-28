// Braço da câmera: uma esfera sai da cabeça (ou do carro) e vai até o lugar da câmera; o primeiro obstáculo encurta o braço na hora, e ele volta devagar.
// Regra do Victor (28/12/2026, "nada atravessa nada"): a câmera nunca entra em parede, poste, tronco, carro ou pessoa, e guarda 15 cm de tudo.
import { boxes, trees } from './shared.js?v=71';
export const FOLGA = .15; const M = .2;      // a esfera tem 20 cm: sobram 5 para o braço assentar sem furar os 15
// medidas de verdade do carro: do modelo, quando o jogo diz qual é
let medida = null; export function medeCarro(f){ medida = f; }
const PADRAO = { 3: [1.28, 3.15], 4: [.42, 1.75] };      // ônibus; moto com gente em cima
const tamanho = (c) => { const i = medida && medida(c); return [i && i.larg ? i.larg / 2 : (PADRAO[c.type] || [.92])[0], c.type === 4 ? 1.75 : i && i.alt ? i.alt : (PADRAO[c.type] || [0, 1.55])[1], (c.len || (i && i.len) || 4) / 2]; };
export const eixo = (c) => { if (c.fora && c.yawF !== undefined) return [Math.cos(c.yawF), -Math.sin(c.yawF)]; if (c.ux !== undefined){ const l = Math.hypot(c.ux, c.uz || 0) || 1; return [c.ux / l, (c.uz || 0) / l]; } const d = c.dir || 1, r = c.rumo || 0; return [d * Math.cos(r), -d * Math.sin(r)]; };
// fração livre (0 a 1) do segmento que sai de (x, y, z) na direção (dx, dy, dz)
export function livre(x, y, z, dx, dy, dz, veiculos, menos, m = M){
  let f = 1; const comp2 = dx * dx + dz * dz;
  const corta = (o, d, lo, hi) => { let t0 = -1e9, t1 = 1e9; for (let k = 0; k < 3; k++){ if (Math.abs(d[k]) < 1e-6){ if (o[k] < lo[k] || o[k] > hi[k]) return null; continue; } let a = (lo[k] - o[k]) / d[k], c = (hi[k] - o[k]) / d[k]; if (a > c){ const q = a; a = c; c = q; } if (a > t0) t0 = a; if (c < t1) t1 = c; if (t0 > t1) return null; } return [t0, t1]; };
  // quem sai de dentro da folga (cabeça encostada no carro ou na parede) não ignora o obstáculo: a folga daquele encolhe até caber, e o corpo dele continua valendo
  const caixa = (o, d, lo, hi) => { let q = 0; for (let k = 0; k < 3; k++) q = Math.max(q, lo[k] - o[k], o[k] - hi[k]); if (q <= 0) return; const g = Math.min(m, q * .98), r = corta(o, d, lo.map((v) => v - g), hi.map((v) => v + g)); if (!r) return; const t = Math.max(0, r[0]); if (r[1] > 0 && t < f) f = t; };
  const X0 = Math.min(x, x + dx) - m, X1 = Math.max(x, x + dx) + m, Z0 = Math.min(z, z + dz) - m, Z1 = Math.max(z, z + dz) + m, O = [x, y, z], D = [dx, dy, dz];
  for (const b of boxes){ if (X0 > b[1] || X1 < b[0] || Z0 > b[3] || Z1 < b[2] || b[4] - (b[5] || 0) < .5) continue; caixa(O, D, [b[0], b[5] || 0, b[2]], [b[1], b[4], b[3]]); }
  if (comp2 > 1e-4) for (const t of trees){ const ox = x - t[0], oz = z - t[1]; if (Math.abs(ox) > 12 || Math.abs(oz) > 12) continue; const d0 = Math.hypot(ox, oz), r = .24 + Math.max(0, Math.min(m, (d0 - .24) * .98)), bb = ox * dx + oz * dz, cc = ox * ox + oz * oz - r * r, D2 = bb * bb - comp2 * cc; if (D2 <= 0 || cc < 0) continue; const k = (-bb - Math.sqrt(D2)) / comp2; if (k > 0 && k < f) f = k; }
  if (veiculos) for (const c of veiculos){ if (c === menos) continue; const ex = x - c.x, ez = z - c.z; if (Math.abs(ex) > 18 || Math.abs(ez) > 18) continue; const [ux, uz] = eixo(c), [w, h, l] = tamanho(c), y0 = c.yF || 0; caixa([ex * ux + ez * uz, y, -ex * uz + ez * ux], [dx * ux + dz * uz, dy, -dx * uz + dz * ux], [-l, y0, -w], [l, y0 + h, w]); }
  return Math.max(0, f);
}
// gente não encurta o braço quando só passa no meio (a imagem ficaria pulando): conta quando a câmera cairia dentro da pessoa. Devolve a fração em que ela sai
const RG = .24 + FOLGA;
export function semGente(x, y, z, dx, dy, dz, f, peds, chao){ if (!peds) return f; for (let v = 0; v < 3; v++){ let mudou = false; const cx = x + dx * f, cy = y + dy * f, cz = z + dz * f; for (const p of peds){ const ax = cx - p.x, az = cz - p.z; if (ax > RG || ax < -RG || az > RG || az < -RG || ax * ax + az * az >= RG * RG) continue; const pe = chao ? chao(p.x, p.z) : 0, alt = p.crianca ? 1.35 : 1.9; if (cy > pe + alt + FOLGA || cy < pe - .2) continue;
      const ox = x - p.x, oz = z - p.z, a = dx * dx + dz * dz, b = ox * dx + oz * dz, c = ox * ox + oz * oz - RG * RG; if (a < 1e-6) continue; const D = b * b - a * c; if (D <= 0) continue; const k = c < 0 ? 0 : (-b - Math.sqrt(D)) / a; if (k < f){ f = Math.max(0, k - .002); mudou = true; } } if (!mudou) break; } return f; }
// guarda quanto do braço está aberto; passo devolve a fração suavizada (encurta em uns 0,1 s, volta em cerca de 1 s) e nunca passa dos 15 cm
export function braco(){ let f = 1; return { get f(){ return f; }, zera(){ f = 1; }, passo(dt, alvo, comp){ f += (alvo - f) * (1 - Math.exp(-dt * (alvo < f ? 26 : 2.6))); const folga = .045 / Math.max(.3, comp); if (f > alvo + folga) f = alvo + folga; f = Math.max(0, Math.min(1, f)); return f; } }; }
export const PE = { perto: { atras: 2.2, lado: .42, sobe: .02 }, longe: { atras: 4.5, lado: .12, sobe: .42 } };
