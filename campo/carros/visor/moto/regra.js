// regra.js: o que cada joule faz na moto. Puro, sem Three e sem sorteio: a mesma batida dá sempre o mesmo estrago.
// Eixos da moto, os do Catálogo: +X esquerda, +Y cima, +Z frente; zero no chão, no meio dos eixos.
// Os limites, em joules, são ESTIMADOS: não achei ensaio aberto de retrovisor, pisca nem pedaleira de moto.
export const MASSA = 118, CG = [0, .535, -.02], G = 9.81;
export const LIM = {
  retrovisor: { gira: 4, quebra: 18, sai: 110 }, pisca: { pende: 10, sai: 35 }, pedaleira: { dobra: 60, sai: 500 }, garupa: { dobra: 40, sai: 350 }, manete: { dobra: 25, sai: 220 },
  bau: { abre: 120, sai: 600 }, paralama_f: { sai: 260 }, placa_t: { dobra: 25, sai: 180 }, farol: { quebra: 40 }, lanterna: { quebra: 30 }, tanque: { amassa: 20, vaza: 650 }, roda: { entorta: 450 }, garfo: { entorta: 700 }, guidao: { torce: 70 } };
// de que é feito cada pedaço que solta, e quanto pesa (kg, estimado)
export const SOLTA = { retrovisor_e: [.32, 'plastico_duro'], retrovisor_d: [.32, 'plastico_duro'], pisca_fe: [.09, 'plastico_duro'], pisca_fd: [.09, 'plastico_duro'], pisca_te: [.09, 'plastico_duro'], pisca_td: [.09, 'plastico_duro'], pedaleira_e: [.38, 'borracha'], pedaleira_d: [.38, 'borracha'], garupa_e: [.30, 'borracha'], garupa_d: [.30, 'borracha'], manete_e: [.12, 'aluminio'], manete_d: [.12, 'aluminio'], bau: [3.6, 'plastico_duro'], tampa_bau: [1.5, 'plastico_duro'], paralama_f: [.9, 'plastico_duro'], placa_t: [.6, 'aluminio'] };
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), tipoDe = (n) => /^(pisca|retrovisor|pedaleira|garupa|manete)_/.test(n) ? n.replace(/_.*/, '') : n === 'tampa_bau' ? 'bau' : /^roda_/.test(n) ? 'roda' : n;
export const estadoNovo = () => ({ v: 1, pecas: {}, golpes: [], riscos: [], rodas: { roda_f: null, roda_t: null }, garfo: 0, guidao: 0, vaza: 0 });

/** E joules na peça `n`, no ponto p, empurrando para d (unitário). Muda S e devolve os acontecimentos. */
export function aplica(S, n, E, p, d, raio = .06){ const ev = [], t = tipoDe(n), L = LIM[t], q = S.pecas[n] ||= { est: 'inteira', E: 0 }, lado = /_(f|t)?e$/.test(n) ? 1 : -1, diz = (tipo, x = {}) => ev.push({ tipo, peca: n, E, p: [...p], ...x }); if (!(E > 0) || q.est === 'fora') return ev;
  q.E += E; const forte = (k) => E > L[k], sai = (motivo = 'arrancou') => { q.est = 'fora'; const m = SOLTA[n]; diz('sai', { motivo, kg: m[0], mat: m[1], d: [...d] }); };
  if (t === 'retrovisor'){ if (forte('sai')) sai(); else { if (forte('gira')){ q.gira = lim((q.gira || 0) + (d[2] > 0 ? 1 : -1) * lado * lim(E / 30, .15, 1.1), -1.9, 1.9); q.cai = lim((q.cai || 0) + lim(E / 90, .03, .35), 0, .6); if (q.est === 'inteira') q.est = 'torto'; diz('entorta'); } if (forte('quebra') && !q.trinca){ q.trinca = 1; diz('vidro'); } } }
  else if (t === 'pisca'){ if (forte('sai')) sai(); else if (forte('pende') && q.est !== 'pendurado'){ q.est = 'pendurado'; diz('pendura'); } }
  else if (t === 'pedaleira' || t === 'garupa' || t === 'manete' || t === 'placa_t'){ if (forte('sai') || q.a > 1.25) sai(); else if (forte('dobra')){ q.a = (q.a || 0) + lim((E - L.dobra) / (L.sai - L.dobra) * 1.3 + .12, 0, 1); q.tras = lim((q.tras || 0) + d[2] * -.35, -.6, .6); q.est = 'torto'; diz('entorta'); } }
  else if (t === 'bau'){ if (forte('sai')) sai(); else if (forte('abre') && q.est === 'inteira'){ q.est = 'aberto'; diz('abre'); } }
  else if (n === 'paralama_f'){ if (forte('sai')) sai(); }
  else if (t === 'farol' || t === 'lanterna'){ if (forte('quebra') && !q.trinca){ q.trinca = 1; q.est = 'quebrado'; diz('vidro'); } }
  else if (n === 'tanque'){ if (E > L.amassa){ const fundo = lim(E / 5200, .003, .055), perto = S.golpes.find((g) => Math.hypot(g.p[0] - p[0], g.p[1] - p[1], g.p[2] - p[2]) < .05); if (perto){ perto.fundo = Math.min(.07, Math.hypot(perto.fundo, fundo)); perto.raio = Math.max(perto.raio, .055 + perto.fundo * 1.7); } else if (S.golpes.length < 14) S.golpes.push({ p: [...p], d: [...d], fundo, raio: Math.max(raio, .05) * .6 + .03 + fundo * 1.7 }); q.est = 'amassado'; diz('amassa', { fundo }); if (forte('vaza') && !S.vaza){ S.vaza = 1; diz('vaza'); } } }
  else if (t === 'roda'){ if (E > L.entorta){ const r = S.rodas[n] ||= { fundo: 0, lado: 0, ang: null }, e = E - L.entorta; if (r.ang === null) r.ang = Math.atan2(p[1] - .309, p[2] - (n === 'roda_f' ? .6555 : -.6555)); r.fundo = Math.min(.028, r.fundo + e / 130000); r.lado = lim(r.lado + (Math.abs(d[0]) > .05 ? Math.sign(d[0]) : 1) * e * (.35 + Math.abs(d[0])) / 90000, -.026, .026); q.est = 'torta'; diz('entorta', { ...r }); } if (n === 'roda_f' && E > LIM.garfo.entorta && d[2] < -.3){ S.garfo = Math.min(8 * Math.PI / 180, S.garfo + (E - LIM.garfo.entorta) / 350 * Math.PI / 180); diz('garfo', { ang: S.garfo }); } }
  else if (n === 'guidao'){ if (E > L.torce){ S.guidao = lim(S.guidao + Math.sign(p[0] || 1) * -Math.sign(d[2] || -1) * (E - L.torce) / 900, -.24, .24); q.est = 'torto'; diz('entorta'); } }
  return ev; }

/** risco de asfalto: ponto, raio e força de 0 a 1 */
export function risca(S, p, raio, k){ const r = S.riscos.find((q) => Math.hypot(q.p[0] - p[0], q.p[1] - p[1], q.p[2] - p[2]) < .06); if (r){ r.k = Math.min(1, r.k + k); r.raio = Math.max(r.raio, raio); } else if (S.riscos.length < 40) S.riscos.push({ p: [...p], raio, k: Math.min(1, k) }); }

/** o que a Física, a Anima e a Luz precisam saber */
export function efeito(S){ const o = {}; for (const [n, q] of Object.entries(S.pecas)) o[n] = q.est; const f = S.rodas.roda_f, t = S.rodas.roda_t, na = (n) => o[n] !== 'fora'; return { bate: [f ? f.fundo : 0, t ? t.fundo : 0], bamba: [f ? Math.abs(f.lado) : 0, t ? Math.abs(t.lado) : 0], garfo: S.garfo, guidao: S.guidao, vaza: !!S.vaza, farol: o.farol !== 'quebrado', lanterna: o.lanterna !== 'quebrado', pisca: { fe: na('pisca_fe'), fd: na('pisca_fd'), te: na('pisca_te'), td: na('pisca_td') }, pe: { e: na('pedaleira_e'), d: na('pedaleira_d') }, espelho: { e: na('retrovisor_e'), d: na('retrovisor_d') }, freioF: na('manete_d'), embreagem: na('manete_e'), bau: o.bau === 'fora' ? 'fora' : o.tampa_bau === 'fora' ? 'sem tampa' : o.bau === 'aberto' || o.tampa_bau === 'aberto' ? 'aberto' : 'fechado', torta: o }; }
