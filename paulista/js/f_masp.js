// O TRECHO DO MASP NOVO para a física e para o pé: rampas, esquinas redondas e o que faltava na colisão. Sem Three.js e sem DOM.
//   import { poeMasp, alturaMasp, caixasDoMasp } from './f_masp.js?v=67';
//   caixas = caixasDoMasp(caixas)          antes de limpa({ ..., caixas })
//   poeMasp(fis.ter)                       depois de monta() criar as lajes (fis = o que liga(mundo) devolve)
//   groundH(x, z) => alturaMasp(x, z, y)   y = altura que o jogo já calcula; para gente, câmera, marca de pneu
import { Terreno } from './f_terreno.js?v=67';
export const AREA = { x0: -112, x1: 200, z0: -60, z1: 62 };
const GUIA = 13.8, RUAS = [[-52.5, 6.5, [-1, 1]], [45, 6, [1]], [127, 6.5, [-1, 1]]], RAIO = 4.2;
// centro das rampas na linha da guia, como em campo/obra/js/rua.js: faixas da Paulista e bocas das travessas
const NA_AVENIDA = [-63.5, -41, 116, 138.5], NA_TRAVESSA = [[-46, 1], [-59, -1], [133.5, 1], [120.5, -1]];
export function poeMasp(ter){
  for (const x of NA_AVENIDA) for (const s of [-1, 1]) ter.rebaixo(x, s * GUIA, 1, 0, 0, s);
  for (const [x, n] of NA_TRAVESSA) for (const z of [-18, 18.5]) ter.rebaixo(x, z, 0, 1, n, 0); ter.rebaixo(51, 18.5, 0, 1, 1, 0); ter.rebaixo(39, 18.5, 0, 1, -1, 0);
  for (const [x, m, L] of RUAS) for (const s of L) for (const k of [-1, 1]) ter.canto(x + k * m, s * GUIA, k, s, RAIO); return ter;
}
let T = null;
export function alturaMasp(x, z, y){ if (x < AREA.x0 || x > AREA.x1 || Math.abs(z) < GUIA || y < .1 || y > .16) return y; if (!T){ T = poeMasp(new Terreno()); let a = AREA.x0; for (const s of [-1, 1]){ a = AREA.x0 - 1; for (const [c, m, L] of RUAS) if (L.includes(s)){ T.laje(a, c - m, s > 0 ? GUIA : -90, s > 0 ? 90 : -GUIA); a = c + m; } T.laje(a, AREA.x1 + 1, s > 0 ? GUIA : -90, s > 0 ? 90 : -GUIA); } } return T.em(x, z, O).y; }
const O = {};
// [x0, x1, z0, z1, topo, piso]: balizadores do vão, o corpo suspenso do museu e as duas vigas vermelhas
export function caixasDoMasp(L){
  const M = [...L]; for (let x = -39.5; x < 39; x += 2.2) if (Math.abs(Math.abs(x) - 37) > 2.4) M.push([x - .055, x + .055, 24.195, 24.305, .8, 0].map((v) => +v.toFixed(3)));
  M.push([-35, 35, 17, 47, 22, 8]); for (const z of [22.5, 40.5]) M.push([-39, 39, z - 1.25, z + 1.25, 25.8, 22]); return M;
}
