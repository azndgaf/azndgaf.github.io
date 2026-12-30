// Loja de roupa: vende as mesmas peças que a rua veste. Cada modelo = molde (o corte) + acabamento (o que o torna outro). Dinheiro só do jogo.
import { KIT, PUNK16 } from './guarda.js'; import { semente } from './pessoa.js';
const ACAB = ['lisa', 'lavada', 'com remendo', 'desbotada', 'com detalhe bordado', 'de segunda mão'], NOVO = { cima: 45, fora: 160, baixo: 95, pe: 130 };
export function catalogo(kit) { const L = []; for (const t of ['cima', 'fora', 'baixo', 'pe']) { if (kit === 'punk' && t === 'fora') { PUNK16.forEach(([molde, det], i) => L.push({ id: `punk-fora-${i}`, tipo: t, molde, det })); continue; } for (const [nome] of KIT[kit][t] || []) ACAB.forEach((det, i) => L.push({ id: `${kit}-${t}-${nome}-${i}`, tipo: t, molde: nome, det })); } return L; }
// vitrine da semana: a loja nunca mostra tudo; o que não saiu volta com desconto; o brechó vende peça gasta e única
export function vitrine(kit, semana, o = {}) { const r = semente(semana * 131 + kit.length * 977 + (o.loja || 0)), C = catalogo(kit), n = Math.min(C.length, o.vagas || 24); return C.map(x => [r(), x]).sort((a, b) => a[0] - b[0]).slice(0, n).map(([, x]) => { const brecho = o.brecho || x.det === 'de segunda mão', gasto = brecho ? +(.25 + r() * .5).toFixed(2) : 0; return { ...x, gasto, preco: Math.round(NOVO[x.tipo] * (.75 + r() * .7) * (brecho ? .38 : 1)), tamanhos: Array.from({ length: 20 }, (_, i) => 32 + i * 2).filter(t => t <= 52 ? r() < .85 : r() < .5) }; }); }
export const serve = (p, tam) => p.tamanhos.includes(tam) ? 'tem' : p.tamanhos.some(t => Math.abs(t - tam) <= 2) ? 'ajusta na costureira' : 'encomenda';

export { PUNK16 };
// a primeira loja: rock inteiro, cada tribo com o seu canto
export const ROCK = ['punk', 'metal', 'emo', 'gotico', 'grunge', 'hardcore', 'roqueiro'];
export const lojaDoRock = semana => Object.fromEntries(ROCK.map(k => [k, vitrine(k, semana, { loja: 7, vagas: k === 'punk' ? 26 : 16 })]));
