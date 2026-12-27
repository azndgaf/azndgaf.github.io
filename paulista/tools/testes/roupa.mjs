// Teste da v36: sorteia 16 avatares (8 mulheres, 8 homens) 4.000 vezes em cada cenário, com a mesma conta do jogo, e mostra quantos de cada uso aparecem em média. "fora" e "reservado" têm de dar zero.
import fs from 'node:fs';
const src = fs.readFileSync('/home/claude/paulista/js/people.js', 'utf8'), i0 = src.indexOf('export function pesoRoupa'), i1 = src.indexOf('\n}', i0) + 2;
const pesoRoupa = new Function(src.slice(i0, i1).replace('export function pesoRoupa', 'return function pesoRoupa'))();
const L = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/pessoas/pessoas.json', 'utf8')).avatares;
const sorteia = (lista, n, c) => { const fora = [], resto = lista.filter((x) => pesoRoupa(x, c) > 0); while (fora.length < n && resto.length){ const tot = resto.reduce((a, x) => a + pesoRoupa(x, c), 0); let r = Math.random() * tot, k = 0; while (k < resto.length - 1 && (r -= pesoRoupa(resto[k], c)) > 0) k++; fora.push(resto.splice(k, 1)[0]); } return fora; };
const cen = { 'terça 13h, 23 °C': { h: 13, dia: 2, chuva: 0, temp: 23 }, 'domingo 7h, 21 °C': { h: 7, dia: 0, chuva: 0, temp: 21 }, 'sexta 22h, 20 °C': { h: 22, dia: 5, chuva: 0, temp: 20 }, 'quarta 21h, chuva, 18 °C (cenário fixo)': { h: 21, dia: 3, chuva: 1, temp: 18 }, 'terça 8h, frio de 12 °C': { h: 8, dia: 2, chuva: 0, temp: 12 }, 'sábado 15h, calor de 31 °C': { h: 15, dia: 6, chuva: 0, temp: 31 } };
for (const [nome, c] of Object.entries(cen)){ const u = {}, cl = {}; const N = 4000; for (let k = 0; k < N; k++) for (const x of [...sorteia(L.filter((x) => x.sexo === 'f'), 8, c), ...sorteia(L.filter((x) => x.sexo === 'm'), 8, c)]){ u[x.uso] = (u[x.uso] || 0) + 1; cl[x.clima] = (cl[x.clima] || 0) + 1; }
  const f = (o) => Object.entries(o).sort((a, b) => b[1] - a[1]).map(([k, v]) => k + ' ' + (v / N).toFixed(2)).join(' · ');
  console.log(nome.padEnd(40), '|', f(u), '| clima:', f(cl), '| proibidos:', (u.fora || 0) + (u.reservado || 0)); }
