// Mistura do som de pneu (recado EF, campo/som-pneu.md): seis gravações em laço, dosadas pelo que a física diz de cada roda. Sem nenhuma nota sintetizada.
// Enquanto as gravações não chegam, GRAVACOES fica vazio e quem toca é o som antigo, mais baixo. Para ligar: pôr os seis arquivos e o endereço de cada um aqui.
export const ENTRADAS = ['chiado', 'canto', 'travada', 'arrasto', 'agua', 'areia'];
export const GRAVACOES = null;      // ex.: { chiado: 'assets/som/pneu/chiado.opus', ... }
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), sobe = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
// rodas: [{ esc 0 a 1, der graus, carga (1 = a parte dela com o carro parado), desliza m/s, chao }], d: { v m/s, molhado 0 a 1, areia 0 a 1, abs, larg (largura do pneu em metros) }
// Devolve o ganho de cada entrada (0 a 1) e a velocidade de reprodução. Função pura: o teste tools/testes/fisica/pneu.mjs confere cada situação.
export function mistura(rodas, d){
  const g = { chiado: 0, canto: 0, travada: 0, arrasto: 0, agua: 0, areia: 0 }; let vd = 0, peso = 0; const anda = sobe(.4, 3, d.v), seco = 1 - .88 * lim(d.molhado, 0, 1), firme = 1 - lim(d.areia || 0, 0, 1);
  for (const r of rodas){ if (!r.chao) continue; const c = lim(r.carga, 0, 2.2) / 4, s = Math.max(r.esc / .12, Math.abs(r.der) / 8), trav = sobe(.7, .95, r.esc);      // s = 1 no ponto de maior aderência (12% ou 8 graus)
    const base = c * anda * seco * firme;
    g.chiado += base * sobe(.35, .95, s) * (1 - sobe(1.1, 1.8, s)); g.canto += base * sobe(.85, 1.25, s) * (1 - .75 * sobe(1.8, 3.6, s)) * (1 - trav) * (d.abs ? 0 : 1);
    g.arrasto += base * sobe(1.8, 3.6, s) * (1 - .6 * trav); g.travada += base * trav; if (d.abs) g.travada += base * .55 * sobe(.8, 1.4, s) * (1 - trav);
    g.agua += c * lim(d.molhado, 0, 1) * sobe(1.5, 14, d.v) * (.35 + .65 * sobe(.8, 3, s)); g.areia += c * anda * lim(d.areia || 0, 0, 1) * (.3 + .7 * sobe(.8, 3, s));
    vd += r.desliza * c; peso += c; }
  if (d.abs) g.chiado *= .35;      // com ABS o que se ouve é o rosnado cortado, não o chiado
  for (const k in g) g[k] = lim(g[k], 0, 1);
  // o tom segue a velocidade com que a borracha escorrega (0 a 14 m/s), não a do carro: de 0,85 a 1,2; pneu estreito mais agudo, largo mais grave
  const tom = lim(.88 + .26 * lim((peso ? vd / peso : 0) / 14, 0, 1) + (.185 - (d.larg || .185)) * 1.6, .85, 1.2);
  return { g, tom };
}
export async function carregaPneu(AC, rua){
  if (!GRAVACOES) return null; const L = {};
  await Promise.all(ENTRADAS.map(async (k) => { const b = await AC.decodeAudioData(await (await fetch(GRAVACOES[k])).arrayBuffer()), s = AC.createBufferSource(), g = AC.createGain(); s.buffer = b; s.loop = true; g.gain.value = 0; s.connect(g).connect(rua); s.start(0, Math.random() * b.duration); L[k] = { s, g }; }));
  let tremor = 0; return { atualiza(rodas, d, t, ligado){ const m = mistura(rodas, d); tremor += (Math.random() * 2 - 1 - tremor) * .25; const corta = d.abs ? ((t * 10) % 1 < .5 ? 1 : .15) : 1;
    // sobe em uns 50 ms e morre em uns 120 ms, nunca de uma vez
    for (const k of ENTRADAS){ const x = ligado ? m.g[k] * (k === 'travada' ? corta : 1) : 0, p = L[k].g.gain; p.setTargetAtTime(x, t, x > p.value ? .018 : d.abs ? .012 : .04); L[k].s.playbackRate.setTargetAtTime(m.tom * (1 + tremor * .025), t, .05); } } };
}
