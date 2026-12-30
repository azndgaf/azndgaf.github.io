// Corpo que muda com a vida. Dois relógios: a balança do dia (comida, água, banheiro) e o corpo (gordura e músculo, devagar).
// Números do jogo, para parecer gente. Não servem de conselho de saúde.
const lim = (x, a, b) => Math.min(b, Math.max(a, x));
export const TIPOS = { magrelo: { alt: [1.60, 1.90], gord: [.08, .12], musc: [.35, .39] }, comum: { alt: [1.55, 1.85], gord: [.17, .25], musc: [.37, .42] }, bolado: { alt: [1.60, 1.90], gord: [.10, .16], musc: [.46, .52] }, forteGordo: { alt: [1.65, 1.92], gord: [.26, .33], musc: [.40, .44] }, gordo: { alt: [1.52, 1.85], gord: [.33, .44], musc: [.31, .36] }, imenso: { alt: [1.68, 1.92], gord: [.50, .60], musc: [.24, .28] }, consumido: { alt: [1.55, 1.78], gord: [.055, .075], musc: [.27, .30] } };
export const MAIOR = 300, MENOR = 37, CHANCE = { magrelo: .13, comum: .52, bolado: .09, forteGordo: .13, gordo: .125, imenso: .005 };
// sorteia o tipo; ninguém fica fora da escala
export function sorteia(r) { let x = r(); for (const t in CHANCE) if ((x -= CHANCE[t]) < 0) return nasce(t, r); return nasce('comum', r); }
// o maior de todos: um só na cidade inteira, com nome e vida como qualquer um
// o mais magro: um só, consumido pelo vício. Pessoa com história, nunca piada
export const oMenor = r => nasce('consumido', r, { alt: 1.58, kg: MENOR - 1.05 });
export const oMaior = r => nasce('imenso', r, { alt: 1.86, kg: MAIOR - 1.5 });
const IMC = { magrelo: 18.7, comum: 24, bolado: 28, forteGordo: 32, gordo: 36, imenso: 58, consumido: 15 };
export function nasce(tipo, r, o = {}) { const T = TIPOS[tipo], e = ([a, b]) => a + (b - a) * r(), alt = o.alt ?? e(T.alt), kg = o.kg ?? lim(IMC[tipo] * (.93 + .14 * r()) * alt * alt, 44, MAIOR - 5), gord = kg * e(T.gord), musc = kg * e(T.musc); return { tipo, alt, base: kg - gord - musc, gord, musc, gord0: gord, musc0: musc, estomago: .3, intestino: .6, bexiga: .15, agua: 0, treino: 0, fome: .3, alvoC: 0 }; }
export const peso = c => c.base + c.gord + c.musc + c.estomago + c.intestino + c.bexiga + c.agua;
// energia que gasta por hora: corpo parado mais o que está fazendo (1 parado, 2 anda, 4 trabalho pesado, 7 corre ou luta)
export const gasta = (c, at) => (370 + 21.6 * (peso(c) - c.gord)) / 24 * (1 + .30 * (at - 1));
// come(kcal, kgDeComida, kgDeBebida): entra na barriga na hora
export function come(c, kcal, kg, bebe = 0) { const cabe = Math.max(0, 1.2 + peso(c) * .007 - c.estomago), k = Math.min(1, cabe / (kg + bebe || 1)); c.estomago += (kg + bebe) * k; c.alvoC += kcal * k; c.fome = Math.max(0, c.fome - kcal * k / 900); return k; }
export function xixi(c) { const q = c.bexiga - .03; c.bexiga = .03; return q; } export function coco(c) { const q = c.intestino * .55; c.intestino -= q; return q; }
export function hora(c, at = 1, h = 1, calor = 0) { const E = gasta(c, at) * h, passa = c.estomago * (1 - Math.exp(-h / 2.2)); c.estomago -= passa; c.intestino += passa * .16; c.bexiga += passa * .48; c.agua -= .035 * h * (1 + (at - 1) * .55) * (1 + calor) - passa * .30; c.agua = lim(c.agua, -2.5, .6);
  if (peso(c) >= MAIOR && c.alvoC > 0) c.alvoC *= .97; const s = c.alvoC * (1 - Math.exp(-h / 5)); c.alvoC -= s; const sobra = s - E; if (sobra > 0) c.gord += sobra * .85 / 7700; else c.gord += sobra * .92 / 7700; c.treino *= Math.exp(-h / (24 * 9)); if (at >= 4) c.treino += .010 * h * (at - 3); const teto = c.musc0 * 1.22, alvo = c.musc0 * (.94 + .28 * Math.min(1, c.treino * 1.6)); c.musc += (Math.min(alvo, teto) - c.musc) * h / (24 * 45); const min = c.base * .07; if (c.gord < min) { c.musc -= (min - c.gord) * .6; c.gord = min; } c.fome = lim(c.fome + h * .095 * (at > 3 ? 1.3 : 1), 0, 1); return { xixi: c.bexiga > .42, coco: c.intestino > .95, fome: c.fome > .72, sede: c.agua < -.9 }; }
// o que o desenho usa. De 0 a 1, muda sem ninguém ver o salto
export function forma(c) { const p = peso(c), g = c.gord / p, m = c.musc / p; return { alt: c.alt, kg: Math.round(p), imc: p / c.alt ** 2, gordura: lim((g - .06) / .52, 0, 1), musculo: lim((m - .30) / .22, 0, 1), veia: lim((.20 - g) / .12, 0, 1) * (.5 + .5 * lim((m - .33) / .15, 0, 1)), barriga: lim((c.estomago + c.intestino - .5) / 2, 0, 1), passo: lim(1.08 - (p / c.alt ** 2 - 22) * .012, .45, 1.05), empurra: p / 76, folego: lim((1 - (g - .15) * 1.1 + c.treino * .25) * (.40 + .60 * lim((p / c.alt ** 2 - 13.5) / 5, 0, 1)), .25, 1.2) }; }
