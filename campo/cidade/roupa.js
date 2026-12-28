// Quanto de cada peça se vê na avenida. alvo(dado, { temp, hora, fds }) -> { cima, por_cima, baixo, pe, acessorio } em %. temperatura(dado, mes 1..12, hora) -> °C
export const faixa = (t) => t < 18 ? 'frio' : t < 23 ? 'ameno' : t < 27 ? 'agradavel' : 'calor';
export const periodo = (h) => { h = ((h % 24) + 24) % 24; return h < 5 || h >= 21 ? 'noite' : h < 11 ? 'manha' : h < 14 ? 'almoco' : h < 17 ? 'tarde' : 'volta'; };
export const alvo = (dado, { temp = 24, hora = 14, fds = false } = {}) => dado.tabela[fds ? 'fds' : 'util'][faixa(temp)][periodo(hora)];
export function temperatura(dado, mes, hora){ const m = dado.temperatura.por_mes[mes - 1], C = dado.temperatura.curva_do_dia, h = ((hora % 24) + 24) % 24, a = Math.floor(h), k = C[a] + (C[(a + 1) % 24] - C[a]) * (h - a); return +(m.minima + k * (m.maxima_estimada - m.minima)).toFixed(1); }
// sorteia uma peça do bloco: pega(bloco.cima, 0..1)
export function pega(o, r){ let q = r * 100; for (const [k, v] of Object.entries(o)) if ((q -= v) < 0) return k; return Object.keys(o)[0]; }
