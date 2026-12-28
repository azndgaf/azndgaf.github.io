// A quadra da Rua Augusta, da Paulista à Luís Coelho: por onde se anda, até onde, e em que porta se entra. Dado da Obra (obra/dados/augusta-vias.json, CC BY-SA 4.0, derivado do GeoSampa).
// Módulo puro. A calçada é uma linha com metros (s) e um lado: l positivo é para o prédio, negativo para o meio-fio.
import { lim } from './base.js?v=66';

const naLinha = (l, z) => { for (let i = 1; i < l.length; i++){ const a = l[i - 1], b = l[i], lo = Math.min(a[1], b[1]), hi = Math.max(a[1], b[1]); if (z >= lo && z <= hi) return a[0] + (b[0] - a[0]) * (z - a[1]) / (b[1] - a[1] || 1); } return l[Math.abs(l[0][1] - z) < Math.abs(l[l.length - 1][1] - z) ? 0 : l.length - 1][0]; };
// hora em que a porta está aberta, por ramo. ESTIMADO
const HORAS = { boteco: [10, 26], bar: [18, 28], restaurante: [11.5, 23.5], padaria: [6, 23], cafe: [8, 21], lanchonete: [9, 25], mercado: [7, 22], farmacia: [7, 23], barbearia: [9, 20], salao: [9, 19], tatuagem: [11, 21], chaveiro: [8.5, 18.5] }, RODA = { boteco: 3, bar: 3, restaurante: 1.6, lanchonete: 1.5, padaria: 1.5, cafe: 1.2, tatuagem: 1 };

// as três faixas viram duas vias para o mapa: descendo (duas faixas) e subindo (uma)
export function viasDaLadeira(D){ const de = D.faixas.filter((f) => f.sentido > 0).map((f) => f.pontos), so = D.faixas.find((f) => f.sentido < 0).pontos, meio = de[0].map((p) => [(p[0] + naLinha(de[1], p[1])) / 2, p[1]]), larg = de[0].reduce((a, p) => a + Math.abs(p[0] - naLinha(de[1], p[1])), 0) / de[0].length; return { desce: meio, sobe: so.map((p) => [p[0], p[1]]), off: larg / 2, z1: Math.max(...so.map((p) => p[1])) }; }

export function criaLadeira(D, { topo = 20.5 } = {}){
  const de = D.faixas.filter((f) => f.sentido > 0).map((f) => f.pontos), so = D.faixas.find((f) => f.sentido < 0).pontos;
  const lados = D.calcadas.map((c0) => { const c = [[c0[0][0], topo, c0[0][2]], ...c0], ac = [0]; for (let i = 1; i < c.length; i++) ac.push(ac[i - 1] + Math.hypot(c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1])); const pr = c[0][0] < 571 ? -1 : 1, pista = pr < 0 ? de.reduce((a, b) => a[0][0] < b[0][0] ? a : b) : so; return { c, ac, len: ac[ac.length - 1], pr, pista, banda: [], parede: [] }; });
  // ponto a s metros do topo, l metros para o prédio. out = [x, z, ux, uz]
  function ponto(k, s, l, out = [0, 0, 0, 0]){ const L = lados[k]; s = lim(s, 0, L.len); let i = 1; while (i < L.c.length - 1 && L.ac[i] < s) i++; const a = L.c[i - 1], b = L.c[i], n = L.ac[i] - L.ac[i - 1], ux = (b[0] - a[0]) / n, uz = (b[1] - a[1]) / n, d = s - L.ac[i - 1]; out[0] = a[0] + ux * d + uz * l * L.pr; out[1] = a[1] + uz * d - ux * l * L.pr; out[2] = ux; out[3] = uz; return out; }
  // de volta: em que metro e de que lado está (x, z). A calçada é quase reta, então o z já diz o trecho
  const o = [0, 0, 0, 0]; function acha(k, x, z){ const L = lados[k]; let i = 1; while (i < L.c.length - 1 && L.c[i][1] < z) i++; const a = L.c[i - 1], b = L.c[i], n = L.ac[i] - L.ac[i - 1], ux = (b[0] - a[0]) / n, uz = (b[1] - a[1]) / n, dx = x - a[0], dz = z - a[1]; o[0] = lim(L.ac[i - 1] + dx * ux + dz * uz, 0, L.len); o[1] = (dx * uz - dz * ux) * L.pr; return o; }
  // até onde dá para pisar, a cada metro: do meio-fio até a parede, poste ou mesa. boxes: [x0, x1, z0, z1, topo, pé]
  function cenario(boxes = []){ const q = [0, 0, 0, 0]; lados.forEach((L, k) => { const B = boxes.filter((b) => b[1] > 552 && b[0] < 594 && b[3] > 18 && b[2] < 176); L.banda.length = L.parede.length = 0; for (let s = 0; s <= Math.ceil(L.len); s++){ ponto(k, s, 0, q); const [x, z] = q, y = L.c[Math.min(L.c.length - 1, Math.max(0, L.c.findIndex((p) => p[1] >= z)))][2], fio = Math.abs(x - naLinha(L.pista, z)) - 1.75, bate = (l) => { const px = x + l * L.pr, r = .24; return B.some((b) => px > b[0] - r && px < b[1] + r && z > b[2] - .5 && z < b[3] + .5 && b[4] > y + .35 && (b[5] ?? 0) < y + 1.75); }; let a = 0, c = 0; while (a > -Math.max(.2, fio - .3) && !bate(a - .1)) a -= .1; while (c < (B.length ? 5 : .35) && !bate(c + .1)) c += .1; if (z < 24) { a = Math.max(a, -.5); c = Math.min(c, .5); } L.banda.push([a, c]); const w = c + .1; L.parede.push(B.length && c < 4.9 && [1.2, 1.5].every((h) => B.some((b) => { const px = x + (w + .3) * L.pr; return px > b[0] && px < b[1] && z > b[2] + .3 && z < b[3] - .3 && b[4] > y + h && (b[5] ?? 0) < y + .4; })) ? c + .24 : 0); } }); }
  cenario();
  const banda = (k, s) => lados[k].banda[lim(Math.round(s), 0, lados[k].banda.length - 1)], parede = (k, s) => lados[k].parede[lim(Math.round(s), 0, lados[k].parede.length - 1)];
  // as portas que dão para a ladeira. As da esquina que olham para a Paulista ficam com a avenida
  const portas = D.portas.filter((p) => p.z > 24 && p.x > 555 && p.x < 588).map((p) => { const k = p.x < 571 ? 0 : 1, [s, l] = acha(k, p.x, p.z), H = HORAS[p.ramo] || [10, 20]; return { ...p, k, s, l, abre: H[0], fecha: H[1], roda: RODA[p.ramo] || .3 }; });
  const aberta = (p, h) => h >= p.abre && h < p.fecha || h + 24 < p.fecha;
  return { lados, ponto, acha, cenario, banda, parede, portas, aberta, topo: [lados[0].c[0], lados[1].c[0]], x: 571 }; }
