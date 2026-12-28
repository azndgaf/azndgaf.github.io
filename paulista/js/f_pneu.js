// Pneu com aderência combinada. Forma da curva: Fórmula Mágica (Pacejka, Tyre and Vehicle Dynamics) normalizada no pico, com escorregamento combinado por similaridade;
// atraso por comprimento de relaxação (mola do pneu), que também segura o carro parado na ladeira. Aquaplanagem: Horne.
import { lim } from './f_nucleo.js?v=69';
const MEIO = Math.PI / 2;
// curva: vale 1 em s = 1 e cai para "resto" quando s cresce
export function curva(s, resto){ const C = 2 - Math.asin(lim(resto, .2, .999)) / MEIO; return Math.sin(C * Math.atan(s * Math.tan(MEIO / C))); }
// velocidade de aquaplanagem em m/s para a pressão em kPa (Horne: 6,35 x raiz da pressão, em km/h, com o sulco já cheio de água)
export const vAquaplana = (kPa) => 6.35 * Math.sqrt(kPa) / 3.6;

// a: aderência do piso naquele ponto, já com água, velocidade e classe do pneu
export function aderencia(piso, agua, v, pneu, o){
  const S = piso.seco, M = piso.molhado, u = lim(agua / .5, 0, 1); let pico = S.pico + (M.pico - S.pico) * u, desl = S.desl + (M.desl - S.desl) * u;
  if (u > 0){ const q = Math.max(.55, 1 - (M.vel || 0) * u * Math.max(0, v - 11)); pico *= q; desl *= q; }
  // lâmina mais funda que o sulco consegue escoar: a água levanta o pneu com o quadrado da velocidade
  let sobe = 0; if (agua > 1){ const fundo = lim((agua - 1) / (1.2 + (pneu.sulco ?? 5) * .55), 0, 1), r = v / vAquaplana(pneu.kPa || 210); sobe = lim(r * r * fundo, 0, .96); }
  o.flutua = sobe; o.pico = pico * pneu.mu * (1 - sobe); o.resto = desl / pico; o.kx = S.kx + (M.kx - S.kx) * u; o.ky = (S.ky + (M.ky - S.ky) * u) * (pneu.deriva || 1); return o;
}

// Estado de um pneu: ux e uy são a deformação da borracha no contato (m)
export class Pneu {
  constructor(p){ this.p = p; this.ux = 0; this.uy = 0; this.Fx = 0; this.Fy = 0; this.s = 0; this.kap = 0; this.tan = 0; this.rig = 0; this.cont = 0; }
  // vx, vy: velocidade do ponto de contato na direção da roda e de lado; wr: velocidade da borracha (giro x raio); N: carga; ad: saída de aderencia()
  // guarda Fx, Fy (força do chão no pneu) e rig (N por m/s de giro, para integrar o giro da roda sem estourar)
  passo(h, vx, vy, wr, N, ad){
    const p = this.p; if (N <= 0){ this.ux *= .8; this.uy *= .8; this.Fx = this.Fy = this.s = this.rig = this.kap = this.tan = 0; return; }
    const sx = wr - vx, sy = -vy, ref = Math.max(Math.abs(vx), Math.abs(wr)), Lx = p.Lx, Ly = p.Ly, ax = 1 / (1 + ref * h / Lx), ay = 1 / (1 + ref * h / Ly);
    let ux = (this.ux + sx * h) * ax, uy = (this.uy + sy * h) * ay; const dx = Lx * ad.kx, dy = Ly * ad.ky; let a = ux / dx, b = uy / dy, s = Math.sqrt(a * a + b * b);
    const tudo = Math.sqrt(sx * sx + sy * sy), teto = 1 + Math.min(1, Math.max(ref, tudo) / 5) * 13; if (s > teto){ const k = teto / s; ux *= k; uy *= k; a *= k; b *= k; s = teto; } this.ux = ux; this.uy = uy;
    if (ref < 1.5){ const t = .012 * (1 - ref / 1.5); a += sx * t / dx; b += sy * t / dy; s = Math.sqrt(a * a + b * b); }                // borracha amortece: o carro parado não balança
    const mu = ad.pico * (1 - p.carga * (N / p.N0 - 1)), f = curva(s, ad.resto), T = Math.max(.15 * ad.pico, mu) * N * f; let ex = s > 1e-9 ? a / s : 0, ey = s > 1e-9 ? b / s : 0;
    if (s > 1.5 && tudo > .3){ const t = Math.min(1, (s - 1.5) / 3); ex += (sx / tudo - ex) * t; ey += (sy / tudo - ey) * t; const l = Math.hypot(ex, ey) || 1; ex /= l; ey /= l; }      // deslizando de vez, a força se opõe à velocidade de escorregamento
    this.Fx = T * ex; this.Fy = T * ey * p.lat; this.s = s; this.kap = ref > .3 ? sx / ref : 0; this.tan = ref > .3 ? sy / ref : 0; this.rig = s < 1.05 ? (s > .02 ? T / s : mu * N * 2.6) / dx * ax * h : 0;
  }
}
export const novoPneu = (o = {}) => ({ mu: 1, lat: .96, carga: .10, N0: 3000, Lx: .16, Ly: .38, sulco: 5, kPa: 210, deriva: 1, ...o });
