// Parkour no jogo, a regra de comando. A Física decide o movimento (campo/fisica/parkour.js), a Animação dobra o corpo (campo/anima/parkour.js); aqui: quando o aviso aparece, o que Espaço e C fazem, andar em cima, a borda e a queda.
// Espaço resolve o que está à frente. C desce. Correr contra a parede sem apertar nada nunca escala. Sem DOM e sem Three.
import { lim } from './base.js?v=71';

// nome da Física -> clipe que existe hoje, com a faixa de altura e a velocidade em que ele serve (campo/parkour/movimentos.json)
export const CLIPES = { apoia_e_sobe: ['sobe_120', .9, 1.58], agarra_e_puxa: ['muro_200', 1.55, 2.12], parede_1: ['parede_1', 2.05, 2.82], parede_2: ['parede_2', 2.8, 3.32], passa_de_lado: ['grade_mao', .8, 1.13], pendura_e_solta: ['desce_pendurado', 1.9, 3.45], pula_para_baixo: ['cai_agacha', 1.2, 2.4] };
// sem clipe próprio, mas simples: o corpo segue a curva do quadril da Física
const CURTOS = new Set(['pisa_em_cima', 'passa_por_cima', 'mao_e_pe', 'senta_e_gira', 'escorrega_de_quadril', 'pula_para_baixo', 'salta_vao', 'passa_de_lado', 'apoia_e_sobe']);
// o que se lê na tela. Curto e igual ao que a pessoa faz
const VERBO = { pisa_em_cima: 'subir', apoia_e_sobe: 'subir', agarra_e_puxa: 'subir', parede_1: 'subir', parede_2: 'subir', passa_por_cima: 'pular', mao_e_pe: 'passar por cima', passa_de_lado: 'pular', senta_e_gira: 'passar por cima', escorrega_de_quadril: 'passar por cima', salta_vao: 'saltar', pula_para_baixo: 'descer', pendura_e_solta: 'descer pendurado' };
const NAO = { 'alto demais': 'Alto demais.', 'sem corrida': 'Precisa de corrida para alcançar.', 'sola escorrega': 'A parede está escorregadia.', 'mão solta': 'A borda está molhada, a mão não segura.', 'sem mão livre': 'Precisa das mãos livres.', 'uma mão ocupada': 'Precisa das mãos livres.', 'sem espaço em cima': 'Não há espaço em cima.', 'sem lugar em cima': 'Não há onde pisar em cima.', 'sem espaço do outro lado': 'Não há espaço do outro lado.', 'sem fôlego': 'Falta fôlego.', 'borda curta': 'Não há onde segurar.', 'carro andando': 'O carro está andando.', beira: 'Aperte C para descer.', risco: 'Tem proteção em cima do muro.' };
export const porQueNao = (p) => p ? NAO[p.risco ? 'risco' : p.porque] || null : null;

// devolve { clipe, plano, curto } ou null se o jogo ainda não sabe mostrar este movimento
export function traduz(p){ if (!p || !p.ancoras || !p.quadril || p.volta) return null; const h = Math.abs(p.obstaculo.altura || 0), c = CLIPES[p.mov]; if (c && h >= c[1] && h <= c[2] && !(p.mov === 'passa_de_lado' && p.obstaculo.fundura > .14)) return { clipe: c[0], plano: p }; if (CURTOS.has(p.mov) && h < 1.35) return { clipe: null, curto: true, plano: p }; return null; }

// C: Cenario da Física. decide, paraAnima: as funções dela. chao(x, z)
export function criaSobe({ C, decide, chao }){
  const e = { fase: 'chao', x: 0, y: 0, z: 0, rumo: 0, v: 0, folego: 1, plano: null, dica: null, tDica: 0, desde: 0 }, Q = {};
  const pede = (quer, o = {}) => Object.assign(Q, { x: e.x, y: e.y, z: e.z, rumo: e.rumo, v: e.v, altura: o.altura || 1.78, folego: e.folego, sola: o.sola || 'tenis', molhado: o.molhado || 0, mao: o.mao || 'livre', pe: 'E', quer });
  // proteção em cima do muro: cerca elétrica, concertina, caco de vidro. O jogo recusa e diz, em vez de machucar
  const risco = (p) => { const k = p.obstaculo && p.obstaculo.caixa; return !!(k && (k.risco || k.perigo) && k.risco !== 'lanca'); };
  function olha(quer, o){ const p = decide(C, pede(quer, o)); if (p && risco(p)) return { mov: 'nada', risco: true, obstaculo: p.obstaculo }; return p; }
  return { e, olha,
    // o aviso: só parado ou andando, de frente, a menos de um passo, por mais de 0,15 s, e só se dá para fazer. Correndo não aparece: quem corre já sabe
    dica(dt, o = {}){ if (e.fase === 'faz' || o.quieto){ e.dica = null; e.desde = 0; return null; } if ((e.tDica -= dt) > 0) return e.dica && e.desde > .15 ? e.dica : null; e.tDica = .1; let d = null; const p = olha('sobe', o), t = traduz(p);
      if (t && p.obstaculo.d < 1.15 && Math.abs(p.obstaculo.altura) > .34 && p.obstaculo.frente > .75 && e.v < 3.6) d = { tecla: 'Espaço', texto: VERBO[p.mov] }; else if (e.fase === 'alto'){ const q = olha('desce', o); if (traduz(q)) d = { tecla: 'C', texto: VERBO[q.mov] }; }
      e.desde = d && e.dica && e.dica.texto === d.texto ? e.desde + .1 : d ? .05 : 0; e.dica = d; return d && e.desde > .15 ? d : null; },
    // Espaço ou C. Devolve { ok, clipe, plano } ou { ok: false, texto }
    aperta(quer, o = {}){ if (e.fase === 'faz') return { ok: false }; const p = olha(quer, o), t = traduz(p); if (!t) return { ok: false, texto: porQueNao(p) }; e.fase = 'faz'; e.plano = t; e.dica = null; e.folego = lim(e.folego - (Math.abs(p.obstaculo.altura) > 1 && quer === 'sobe' ? .16 : .04), .1, 1); return { ok: true, ...t }; },
    // o movimento acabou neste ponto
    chega(x, y, z, rumo){ e.x = x; e.y = y; e.z = z; if (rumo !== undefined) e.rumo = rumo; e.plano = null; const a = C.apoio(x, z, y + .05); if (Math.abs(a.y - y) < .5) e.y = a.y; e.fase = e.y - chao(x, z) > .34 ? 'alto' : 'chao'; return e.fase; },
    descansa(dt){ e.folego = Math.min(1, e.folego + dt * (e.v > 4 ? .01 : .05)); },
    // andar em cima. (vx, vz) é a vontade em m/s. A beira segura o pé: ninguém cai andando. Degrau de até 55 cm desce sozinho
    anda(dt, vx, vz){ const vv = Math.hypot(vx, vz), n = Math.max(1, Math.ceil(vv * dt / .08)); let foi = 0; for (let i = 0; i < n; i++){ const px = vx * dt / n, pz = vz * dt / n; for (const [dx, dz] of [[px, pz], [px, 0], [0, pz]]){ if (!dx && !dz) continue; const x = e.x + dx, z = e.z + dz, a = C.apoio(x, z, e.y); if (a.teto === -1 || a.y > e.y + .33 || a.teto - a.y < 1.5) continue; const l = Math.hypot(dx, dz), r = C.raio(e.x, e.z, dx / l, dz / l, l + .24, e.y + .4, e.y + 1.5); if (r) continue; if (a.y < e.y - .55) continue; e.x = x; e.z = z; e.y = a.y; foi += l; break; } }
      e.v = foi / Math.max(dt, 1e-4); if (vv > .1) e.rumo = Math.atan2(vx, vz); if (e.y - chao(e.x, e.z) < .34){ e.fase = 'chao'; } return e; },
    // o que segurava os pés saiu (o carro andou): quanto se cai
    semApoio(){ if (e.fase !== 'alto') return 0; const a = C.apoio(e.x, e.z, e.y + .02, .1); return a.y < e.y - .3 ? e.y - a.y : 0; } };
}
