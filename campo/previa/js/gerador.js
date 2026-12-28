// Gerador de gente por semente (recado EK 4, campo/dialogo/GERADOR.md): um número vira uma pessoa inteira, sempre a mesma.
// O JEITO DE FALAR sai só de: lugar, hora, categoria de uso da roupa (pessoas.json), idade e sexo da voz. Rosto, pele, cabelo e origem não entram em nenhuma conta, nem por tabela:
// por isso a peça de roupa vista a olho também não entra, só a categoria. O teste npc.mjs confere que duas pessoas de rosto diferente e mesma categoria têm a mesma chance de tudo.
export const VELHOS = new Set(['Business_Female_02', 'Male_Adult_03', 'Male_Adult_05', 'Gardener_Male_01']), MADUROS = new Set(['Business_Male_04', 'Business_Male_07', 'Male_Adult_14', 'Male_Adult_13', 'Male_Adult_07', 'Business_Female_03']);
export const idadeDe = (avatar) => VELHOS.has(avatar) ? 'idoso' : MADUROS.has(avatar) ? 'maduro' : 'adulto';
const JEITOS = { quebrada: ['mf', 'adulto'], raul: ['m', 'adulto'], clt: ['mf', 'adulto maduro'], escritorio: ['mf', 'adulto'], boteco: ['m', 'idoso maduro'], dona: ['f', 'idoso maduro'], augusta: ['mf', 'adulto'], doutor: ['mf', 'maduro idoso adulto'], corre: ['mf', 'adulto maduro'], mooca: ['mf', 'maduro idoso'] };
const PESO = {      // por categoria de uso da roupa, de dia, na Paulista. ESTIMADO; a soma de quebrada, raul e corre segue o GERADOR.md (perto de 12% de dia e 25% à noite)
  rua: { quebrada: 9, raul: 3.2, clt: 40, escritorio: 16, boteco: 30, dona: 40, augusta: 16, doutor: 3, corre: 6.5, mooca: 26 },
  social: { quebrada: 0, raul: 1.5, clt: 14, escritorio: 52, boteco: 8, dona: 26, augusta: 2, doutor: 16, corre: 0, mooca: 12 },
  festa: { quebrada: 8, raul: 5, clt: 6, escritorio: 14, boteco: 4, dona: 4, augusta: 62, doutor: 0, corre: 0, mooca: 4 },
  esporte: { quebrada: 8, raul: 2, clt: 26, escritorio: 40, boteco: 14, dona: 14, augusta: 14, doutor: 3, corre: 2, mooca: 14 },
  servico: { quebrada: 8, raul: 0, clt: 80, escritorio: 0, boteco: 20, dona: 14, augusta: 0, doutor: 0, corre: 5, mooca: 14 },
  entrega: { quebrada: 4, raul: 0, clt: 6, escritorio: 0, boteco: 0, dona: 0, augusta: 0, doutor: 0, corre: 90, mooca: 0 },
  tradicional: { quebrada: 0, raul: 0, clt: 50, escritorio: 30, boteco: 6, dona: 10, augusta: 0, doutor: 14, corre: 0, mooca: 6 } };
const NOITE = { quebrada: 2.1, raul: 2.4, corre: 1.6, augusta: 2.2, clt: .8, escritorio: .55, doutor: .35, dona: .5, boteco: 1.3, mooca: .9 };
const LUGAR = { paulista: {}, augusta: { quebrada: 1.7, raul: 1.6, corre: 1.5, augusta: 2.6, escritorio: .5, doutor: .4 } };
const CATEGORIA = { rua: 'rua', social: 'social', festa: 'festa', esporte: 'esporte', obra: 'servico', cozinha: 'servico', jardinagem: 'servico', saúde: 'servico', tradicional: 'tradicional' };
export const categoria = (uso, tipo) => tipo === 'entrega' ? 'entrega' : CATEGORIA[uso] || 'rua';
export const eNoite = (h) => h >= 19.5 || h < 5;
const PASSO = { gingado: .97, apressado: 1.13, arrastado: .88, reto: 1.03, cansado: .9 }, TEMP = ['calmo', 'pavio curto', 'medroso', 'zoeiro', 'curioso'];
const PASSOS = { quebrada: 'gingado gingado reto arrastado', raul: 'gingado apressado', clt: 'cansado cansado apressado reto', escritorio: 'apressado reto', boteco: 'arrastado reto', dona: 'arrastado reto', augusta: 'reto gingado arrastado', doutor: 'reto', corre: 'apressado', mooca: 'reto arrastado gingado' };
// números pseudoaleatórios de uma semente: o k-ésimo sorteio da mesma pessoa é sempre o mesmo, e um não depende do outro
export function sorteios(semente){ const s = Math.floor(semente) >>> 0; return (k) => { let t = (s ^ Math.imul(k + 1, 0x9E3779B9)) >>> 0; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
export function chances({ cat, idade, sexo, h, lugar = 'paulista' }){ const r = {}; let tot = 0; for (const j in JEITOS){ const [sx, id] = JEITOS[j]; if (!sx.includes(sexo) || !id.split(' ').includes(idade)) continue; const w = PESO[cat][j] * (eNoite(h) ? NOITE[j] : 1) * ((LUGAR[lugar] || {})[j] || 1); if (w > 0){ r[j] = w; tot += w; } } if (!tot) return cat === 'rua' ? { clt: 1 } : chances({ cat: 'rua', idade, sexo, h, lugar }); for (const j in r) r[j] /= tot; return r; }
export function gera(semente, { uso, tipo, idade, sexo, h = 13, lugar = 'paulista' }){
  const r = sorteios(semente), cat = categoria(uso, tipo), c = chances({ cat, idade, sexo, h, lugar }); let x = r(0), jeito = Object.keys(c)[0]; for (const j in c){ jeito = j; if ((x -= c[j]) <= 0) break; }
  const L = PASSOS[jeito].split(' '), passo = L[Math.floor(r(2) * L.length)];
  return { semente, cat, jeito, idade, sexo, anos: Math.round(idade === 'idoso' ? 62 + r(1) * 18 : idade === 'maduro' ? 48 + r(1) * 14 : 19 + r(1) * 27), passo, ritmo: PASSO[passo] * (.98 + r(3) * .04), temperamento: TEMP[Math.floor(r(4) * TEMP.length)], noite: eNoite(h) };
}
