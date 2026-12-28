// Como a pessoa da rua reage à chuva, ao barulho e a uma briga por perto. Sem Three e sem DOM; quem chama é rotina.js.
// Pesa só o temperamento dela (medo, coragem, curiosidade, pressa) e a idade; nunca a aparência. Criança não reage sozinha: vai para onde o adulto for,
// e adulto com criança sempre se afasta. As taxas são ESTIMADAS, para o Victor calibrar olhando.
import { dist2, lim } from './base.js?v=71';

// raio em m. susto: quanto o corpo pula; interesse: quanto dá vontade de olhar; costume: some depois de ouvir várias vezes
export const SONS = {
  buzina: { raio: 16, susto: .25, interesse: .25, costume: .55 }, freada: { raio: 40, susto: .55, interesse: .7, costume: .2 }, batida: { raio: 70, susto: .8, interesse: 1, costume: 0 }, vidro: { raio: 28, susto: .7, interesse: .8, costume: .1 },
  escapamento: { raio: 45, susto: .65, interesse: .5, costume: .35 }, sirene: { raio: 90, susto: .08, interesse: .5, costume: .4 }, helicoptero: { raio: 200, susto: 0, interesse: .4, costume: .7 }, alarme: { raio: 30, susto: .3, interesse: .35, costume: .6 }, grito: { raio: 26, susto: .5, interesse: .9, costume: .1 }, trovao: { raio: 1e4, susto: .6, interesse: .2, costume: .3 } };
export const GESTOS = ['vira_a_cabeca', 'para_e_olha', 'susto', 'encolhe', 'olha_o_ceu', 'estende_a_mao', 'cobre_a_cabeca', 'abre_guarda_chuva', 'fecha_guarda_chuva', 'aperta_o_passo', 'afasta', 'desvia', 'filma', 'chama', 'aparta'];
// um gesto por vez. t: segundos; para: o corpo para enquanto dura. O mais forte ganha
export function gesto(p, nome, t, o = {}){ const f = o.forca ?? .5; if (p.gesto && p.gesto.t > 0 && p.gesto.forca > f) return false; p.gesto = { nome, t, forca: f, para: !!o.para, x: o.x, z: o.z, corre: o.corre || 1 }; return true; }
export function passaGesto(p, dt){ const g = p.gesto; if (!g) return 1; if ((g.t -= dt) <= 0){ const d = g.depois; p.gesto = null; if (d) d(); return 1; } return g.para ? 0 : g.corre; }

// ouviu alguma coisa. Tiro não entra aqui: tem regra própria, e mais forte
export function ouve(p, tipo, x, z, chuva = 0){ const S = SONS[tipo]; if (!S || p.crianca || p.desacordado || p.segura || p.reacao || p.estado === 'abrigado' && S.susto < .5) return null; const d = Math.sqrt(dist2(p.x, p.z, x, z)), R = S.raio * (1 - .3 * chuva) * (p.cel === 'fala' ? .7 : 1); if (d > R) return null; const perto = 1 - d / R, c = p.costume || (p.costume = {}), vezes = c[tipo] || 0, novo = Math.pow(1 - S.costume, vezes); c[tipo] = vezes + 1;
  const pula = S.susto * perto * (.5 + p.medo) * novo, olha = S.interesse * (.35 + .65 * perto) * (.4 + p.curioso * .9) * novo * (p.cel === 'digita' ? .6 : 1), q = p.sorte();
  if (pula > .42 && q < pula){ gesto(p, 'susto', .55 + p.sorte() * .3, { forca: .8, para: true, x, z }); if (p.gesto && olha > .25) p.gesto.depois = () => gesto(p, 'para_e_olha', 1.2 + p.sorte() * 2.5, { forca: .5, para: true, x, z }); return 'susto'; }
  if (q > olha) return null; const para = olha > .55 && p.f.pressa < .7 && Math.abs(p.z) > 14.6; gesto(p, para ? 'para_e_olha' : 'vira_a_cabeca', para ? 1.5 + p.sorte() * 4 : .7 + p.sorte() * .9, { forca: para ? .5 : .3, para, x, z }); return para ? 'para_e_olha' : 'vira_a_cabeca'; }

// a chuva começa, aperta e passa. O guarda-chuva e o abrigo continuam em rotina.js; aqui é o corpo
export function sente(p, chuva, dt){ if (p.crianca || p.reacao || p.estado === 'abrigado') return 1; const antes = p.molhado || 0; p.molhado = lim(antes + (p.guarda ? -.01 : chuva > .05 ? chuva * dt / 45 : -dt / 300), 0, 1);
  if (chuva > .05 && !p.viuChuva){ if (p.sorte() < dt * .5){ p.viuChuva = true; const q = p.sorte(); if (q < .22) gesto(p, 'olha_o_ceu', 1.1, { forca: .3 }); else if (q < .38) gesto(p, 'estende_a_mao', 1.3, { forca: .3 }); } } else if (chuva <= .02) p.viuChuva = false;
  if (p.guarda || chuva < .1) return 1; if (chuva > .3 && !p.gesto && p.sorte() < dt * .12) gesto(p, p.aparencia.pessoa.mochila || p.sorte() < .5 ? 'encolhe' : 'cobre_a_cabeca', 3 + p.sorte() * 5, { forca: .2 });
  return p.idoso ? 1.04 : p.corre > 1 ? 1.05 : 1 + lim(chuva, 0, 1) * (.12 + p.f.pressa * .28) * (1 - .45 * p.molhado); }      // quem já se encharcou para de correr

// uma briga ou discussão feia que dura. nivel: 1 bate-boca, 2 empurra-empurra, 3 soco. Cada pessoa decide uma vez, ao chegar perto
export function criaBriga({ x, z, nivel = 1, dura = 20, quem = [] }){ return { x, z, nivel, tf: dura, quem: new Set(quem), viu: new Map(), apartou: null, chamou: 0, roda: 0 }; }
export function vePerto(p, B, chuva = 0){ if (p.crianca || p.desacordado || p.reacao || B.quem.has(p.id) || B.viu.has(p.id)) return null; const d = Math.sqrt(dist2(p.x, p.z, B.x, B.z)), R = 9 + B.nivel * 5; if (d > R) return null; const M = p.medo, C = p.coragem, Q = p.curioso, n = B.nivel, s = p.sorte;
  let a; if (p.comCrianca) a = 'afasta'; else { const op = [['segue', (.9 - n * .2) * (.5 + p.f.pressa)], ['desvia', .5 + M * .6], ['afasta', M * n * .55 + (p.idoso ? .5 : 0)], ['para_e_olha', B.roda < 7 ? Q * (.5 + n * .3) * (1 - .6 * chuva) : 0], ['filma', B.roda < 7 && n > 1 && p.celular ? Q * .35 : 0], ['chama', n > 1 && B.chamou < 2 && p.celular ? C * .3 * n : 0], ['aparta', !B.apartou && n < 3 && !p.idoso && d < 9 ? C * C * (p.f.simpatia ?? .5) * .5 : 0]]; let w = 0; for (const o of op) w += Math.max(0, o[1]); let q = s() * w; for (const o of op) if ((q -= Math.max(0, o[1])) <= 0){ a = o[0]; break; } }
  B.viu.set(p.id, a); const o = { x: B.x, z: B.z }; if (a === 'afasta' || a === 'desvia') gesto(p, a, a === 'afasta' ? 7 : 4, { ...o, forca: .6, corre: a === 'afasta' ? 1.35 : 1.05 }); else if (a === 'para_e_olha' || a === 'filma'){ B.roda++; gesto(p, a, 5 + s() * Math.min(20, B.tf), { ...o, forca: .6, para: d > 4 }); } else if (a === 'chama'){ B.chamou++; gesto(p, 'chama', 9 + s() * 6, { ...o, forca: .7, para: true }); } else if (a === 'aparta'){ B.apartou = p.id; gesto(p, 'aparta', 6 + s() * 5, { ...o, forca: .9 }); } return a; }
// para onde o corpo vai enquanto o gesto dura: longe da briga, em volta dela, ou até ela. Devolve [x, z] ou null
export function rumoDoGesto(p, lado){ const g = p.gesto; if (!g || g.x === undefined) return null; const dx = p.x - g.x, dz = p.z - g.z, d = Math.hypot(dx, dz) || 1; if (g.nome === 'afasta') return [p.x + dx / d * 12, p.z]; if (g.nome === 'desvia' && d < 7) return [p.ax, lado * (Math.abs(g.z) > 19 ? 16.6 : 21.4)]; if (g.nome === 'aparta') return d > 1.4 ? [g.x + dx / d * 1.2, g.z + dz / d * 1.2] : null; return null; }
