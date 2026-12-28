// O que a pessoa leva no corpo e a roda de armas. Sem DOM: a tela lê `roda()` e devolve `escolhe()`.
// Limite fixo: 2 curtas, 2 longas, 1 corpo a corpo, 1 tipo de explosivo, 1 de equipamento e até 2 bolsas. Nada aumenta.
import { lim } from './base.js?v=68';
import { ARMAS, PORTE, criaArma } from './armas.js?v=68';

export const POSICOES = ['curta1', 'curta2', 'longa1', 'longa2', 'corpo', 'explosivo', 'equipamento', 'maos'], TEMPO_DA_RODA = .25;
export const MAX_MUNICAO = { curta_38: 60, curta_9: 180, cartucho: 40, fuzil: 180 }, MAX_JOGAVEL = { granada: 4, fumaca: 4, lanterna: 1 };
const LUGARES = { curta: ['curta1', 'curta2'], longa: ['longa1', 'longa2'], corpo: ['corpo'], explosivo: ['explosivo'], equipamento: ['equipamento'] };
// arma com dono. dono: 'comprada' (sua para sempre) ou 'tomada'
export function novaArma(id, { dono = 'tomada', balas, estado = 1, n = 1 } = {}){ const a = ARMAS[id] ? criaArma(id, { balas }) : { id, n }; a.dono = dono; a.estado = estado; return a; }
export const veste = (d) => Object.assign(novaArma(d.id, d), d.usos === undefined ? {} : { usos: d.usos });

export function criaPorte({ armario = null } = {}){
  const L = {}, mun = {}, itens = {}; let mao = 'maos', antes = 'maos', bolsas = [], colete = 0, noCarro = false;
  const liga = (a) => { const t = PORTE[a.id].municao; if (t) Object.defineProperty(a, 'reserva', { configurable: true, enumerable: false, get: () => mun[t] || 0, set: (n) => { mun[t] = lim(n, 0, MAX_MUNICAO[t]); } }); return a; };
  const solta = (a) => { if (PORTE[a.id].municao) Object.defineProperty(a, 'reserva', { configurable: true, enumerable: true, writable: true, value: 0 }); return a; }, onde = (a) => POSICOES.find((p) => L[p] && (L[p] === a || L[p].id === a)), serve = (p) => p === 'maos' || (!!L[p] && !(bolsas.length > 1 && !p.startsWith('curta')) && !(noCarro && p.startsWith('longa')));
  const P = {
    get mao(){ return mao; }, get arma(){ return L[mao] || null; }, get longas(){ return ['longa1', 'longa2'].map((p) => L[p]).filter(Boolean); }, get curtas(){ return ['curta1', 'curta2'].map((p) => L[p]).filter(Boolean); }, get bolsas(){ return bolsas; }, get colete(){ return colete > 0; }, municao: mun, itens, em: (p) => L[p] || null,
    // pega: se não há lugar, troca com a que está na mão (ou com a primeira) e devolve a que saiu
    pega(a, { troca = true } = {}){ const c = PORTE[a.id] && PORTE[a.id].classe, ps = LUGARES[c]; if (!ps) return { ok: false, motivo: 'nao_leva' }; if (MAX_JOGAVEL[a.id] && L[ps[0]] && L[ps[0]].id === a.id){ const e = L[ps[0]], q = Math.min(a.n || 1, MAX_JOGAVEL[a.id] - e.n); e.n += q; return { ok: q > 0, motivo: q ? undefined : 'cheio', pos: ps[0] }; }
      let p = ps.find((x) => !L[x]), saiu = null; if (!p){ if (!troca) return { ok: false, motivo: 'cheio' }; p = ps.includes(mao) ? mao : ps[0]; saiu = solta(L[p]); } L[p] = liga(a); return { ok: true, pos: p, saiu }; },
    tira(a){ const p = onde(a); if (!p) return null; const x = solta(L[p]); delete L[p]; if (mao === p) mao = 'maos'; return x; },
    // largar no chão: a comprada volta sozinha para o armário, a tomada fica no chão para quem achar
    larga(a = L[mao]){ const x = a && P.tira(a); if (!x) return null; if (x.dono === 'comprada' && armario){ armario.poe(x); return { arma: x, para: 'armario' }; } return { arma: x, para: 'chao' }; },
    poeMunicao(t, n){ if (!(t in MAX_MUNICAO)) return 0; const q = Math.min(n, MAX_MUNICAO[t] - (mun[t] || 0)); mun[t] = (mun[t] || 0) + q; return q; },
    gasta(){ const a = L[mao]; if (!a || a.n === undefined || !MAX_JOGAVEL[a.id]) return false; if (a.id === 'lanterna') return true; if (--a.n <= 0){ delete L[mao]; mao = antes !== mao && serve(antes) ? antes : 'maos'; } return true; },
    vesteColete(){ colete = 100; }, bateColete(d){ colete = Math.max(0, colete - d); return colete > 0; },
    escolhe(p){ if (!POSICOES.includes(p)) return { ok: false, motivo: 'nao_existe' }; if (p !== 'maos' && !L[p]) return { ok: false, motivo: 'vazia' }; if (!serve(p)) return { ok: false, motivo: noCarro ? 'no_carro' : 'mao_ocupada' }; if (p !== mao) antes = mao; mao = p; return { ok: true, segundos: p.startsWith('longa') ? .75 : p === 'maos' ? .25 : .4 }; },
    ultima: () => P.escolhe(serve(antes) ? antes : 'maos'), guarda: () => P.escolhe('maos'),
    pegaBolsa(b){ if (bolsas.length >= 2) return { ok: false, motivo: 'cheio' }; bolsas.push(b); if (!serve(mao)) mao = 'maos'; return { ok: true, n: bolsas.length }; }, soltaBolsa(){ const b = bolsas.pop(); return b || null; },
    // aba Itens: guardar e usar. Celular, chave e guarda-chuva não acabam
    poeItem(id, n = 1){ itens[id] = Math.min(20, (itens[id] || 0) + n); return itens[id]; }, usaItem(id){ if (!(itens[id] > 0)) return false; if (!NAO_ACABA.has(id)) itens[id]--; return true; },
    // o que o corpo aguenta: Física e Animação leem daqui
    corpo(){ let kg = bolsas.reduce((s, b) => s + (b.kg ?? 9), 0); for (const p in L) kg += (PORTE[L[p].id].kg || 0) * (L[p].n || 1); return { corre: bolsas.length < 2, velocidade: lim(1 - Math.max(0, kg - 6) * .008 - (bolsas.length > 1 ? .2 : 0), .55, 1), pula: bolsas.length < 2, umaMao: bolsas.length > 1, costas: P.longas.filter((a) => a !== L[mao]).map((a) => a.id), bolsas: bolsas.length, kg }; },
    // o que os outros enxergam. casaco comprido não esconde longa. `crime` é a chave para denuncia.js
    aVista(){ const m = L[mao], naMao = !!m && ['curta', 'longa', 'explosivo'].includes(PORTE[m.id].classe), nasCostas = !noCarro && P.longas.some((a) => a !== m); return { naMao, longa: P.longas.length > 0, peloVidro: noCarro && P.longas.length > 0, bolsas: bolsas.length, crime: naMao || nasCostas ? 'arma_a_mostra' : null, ate: naMao ? (PORTE[m.id].classe === 'longa' ? 60 : 25) : noCarro ? (P.longas.length ? 5 : 0) : nasCostas ? 45 : 0 }; },
    // longa vai para o banco do lado ou para o chão, se tiver alguém no banco; quem olhar pela janela a menos de 5 m vê. Bolsa vai para trás
    entraNoCarro({ passageiro = false } = {}){ noCarro = true; if (!serve(mao)) mao = 'maos'; return { longas: P.longas.map((a) => a.id), onde: passageiro ? 'chao' : 'banco' }; }, saiDoCarro(){ noCarro = false; }, get noCarro(){ return noCarro; },
    preso(){ return perdeTudo(true); }, morreu(){ return perdeTudo(false); },
    // aba: 'armas' ou 'itens'. mala: porta-malas aberto ao alcance, ou null
    roda({ aba = 'armas', mala = null } = {}){ if (aba === 'itens') return { aba, tempo: TEMPO_DA_RODA, itens: Object.keys(itens).filter((k) => itens[k] > 0).map((k) => ({ id: k, n: itens[k] })), acoes: [] };
      const pos = POSICOES.map((p) => { const a = L[p]; if (p === 'maos') return { p, id: 'maos', nome: 'Mãos livres', serve: true, naMao: mao === p }; const outras = mala && mala.aberta ? mala.armas.filter((x) => LUGARES[PORTE[x.id].classe].includes(p)).map((x) => x.id) : []; if (!a) return { p, vazia: true, serve: false, outras }; const A = ARMAS[a.id], t = PORTE[a.id].municao; return { p, id: a.id, nome: A ? A.nome : NOMES[a.id], pente: t ? a.balas : undefined, bolso: t ? mun[t] || 0 : undefined, n: a.n, estado: a.estado > .66 ? 'boa' : a.estado > .33 ? 'gasta' : 'ruim', dono: a.dono === 'comprada' ? 'sua' : 'tomada', serve: serve(p), naMao: mao === p, outras }; });
      const acoes = []; if (mala && mala.aberta){ if (P.longas.length) acoes.push({ id: 'guardar_longas', nome: 'Guardar as longas', ok: P.longas.some((a) => mala.cabeArma(a.id).ok), motivo: P.longas.map((a) => mala.cabeArma(a.id).motivo).find(Boolean) }); if (mala.armas.length || mala.bolsas.length) acoes.push({ id: 'pegar', nome: 'Pegar', ok: true }); if (Object.keys(MAX_MUNICAO).some((t) => mala.municao[t] > 0)) acoes.push({ id: 'municao', nome: 'Munição', ok: true }); if (mala.coletes) acoes.push({ id: 'colete', nome: 'Colete', ok: colete < 100 }); if (mala.roupas.length) acoes.push({ id: 'roupa', nome: 'Roupa', ok: true }); if (bolsas.length) acoes.push({ id: 'guardar_bolsa', nome: 'Guardar a bolsa', ok: mala.cabeBolsa() }); }
      return { aba, tempo: TEMPO_DA_RODA, pos, acoes }; },
    // executa a ação do porta-malas. x: o que pegar (arma ou número da bolsa ou da roupa)
    acao(id, mala, x){ if (!mala || !mala.aberta) return { ok: false, motivo: 'fechado' }; if (id === 'guardar_longas'){ const q = mala.guardaLongas(P); return { ok: q.foi.length > 0, ...q }; }
      if (id === 'guardar_bolsa'){ const b = bolsas[bolsas.length - 1]; if (!b) return { ok: false, motivo: 'sem_bolsa' }; const q = mala.poeBolsa(b); if (q.ok) bolsas.pop(); return q; }
      if (id === 'pegar' && typeof x === 'number'){ if (bolsas.length >= 2) return { ok: false, motivo: 'cheio' }; const b = mala.tiraBolsa(x); return b ? P.pegaBolsa(b) : { ok: false, motivo: 'vazio' }; }
      if (id === 'pegar'){ const a = mala.tiraArma(x); if (!a) return { ok: false, motivo: 'vazio' }; const q = P.pega(a); if (q.ok && q.saiu && !mala.poeArma(q.saiu).ok){ P.tira(a); P.pega(q.saiu); mala.poeArma(a); return { ok: false, motivo: 'a_outra_nao_cabe' }; } if (!q.ok) mala.poeArma(a); return q; }
      if (id === 'municao'){ let n = 0; for (const t in MAX_MUNICAO){ const q = P.poeMunicao(t, mala.municao[t] || 0); mala.tiraMunicao(t, q); n += q; } return { ok: n > 0, n }; } if (id === 'colete'){ if (!mala.tiraColete()) return { ok: false }; P.vesteColete(); return { ok: true }; } if (id === 'roupa') return { ok: mala.roupas[x] !== undefined, roupa: mala.tiraRoupa(x) }; return { ok: false, motivo: 'nao_existe' }; },
    salva: () => ({ armas: POSICOES.filter((p) => L[p]).map((p) => ({ p, id: L[p].id, dono: L[p].dono, balas: L[p].balas, estado: L[p].estado, n: L[p].n, usos: Number.isFinite(L[p].usos) ? L[p].usos : undefined })), municao: { ...mun }, itens: { ...itens }, bolsas: bolsas.map((b) => ({ ...b })), colete, mao }),
    abre(d){ for (const p in L) delete L[p]; for (const a of d.armas) L[a.p] = liga(veste(a)); Object.assign(mun, d.municao); Object.assign(itens, d.itens); bolsas = d.bolsas.map((b) => ({ ...b })); colete = d.colete; mao = d.mao; } };
  // preso ou morto: a comprada volta para o armário, a tomada e as bolsas somem. Preso perde também a munição
  function perdeTudo(preso){ const o = { voltou: [], perdeu: [], bolsas: bolsas.length, valor: bolsas.reduce((s, b) => s + (b.valor || 0), 0) }; for (const p in L){ const a = solta(L[p]); delete L[p]; if (a.dono === 'comprada' && armario){ armario.poe(a); o.voltou.push(a.id); } else o.perdeu.push(a.id); } bolsas = []; colete = 0; mao = antes = 'maos'; if (preso) for (const t in mun) mun[t] = 0; return o; }
  return P; }
const NAO_ACABA = new Set(['celular', 'chave', 'guarda_chuva', 'camiseta']);
const NOMES = { granada: 'Granada', fumaca: 'Fumaça', lanterna: 'Lanterna' };
