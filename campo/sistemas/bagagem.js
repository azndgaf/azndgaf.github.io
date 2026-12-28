// Porta-malas: o que cabe em cada carro, de quem é, o que se perde e o que volta. Sem DOM. Tudo em metros, quilos e hora de jogo.
// O número de bolsas e o tamanho da arma saem de uma conta de encaixe no vão de verdade, nunca de uma tabela por modelo.
// Aqui só entra coisa: arma, bolsa, munição, colete e roupa. Pessoa não é carga, e isso não tem exceção.
import { criaSorte, lim } from './base.js';
import { PORTE } from './armas.js';

export const BOLSA = { a: .60, b: .32, c: .30, litros: 55, kg: 9 };
const FOLGA = .04, GROSSA = .18, FATIA = .105, CAMADA_ARMA = .12, PILHA = 2, CORREDOR = .5;
// 0 hatch, 1 sedã, 2 SUV, 5 picape, 6 van e furgão, 8 caminhão; 3 e 4 seguem a carroceria
const temBanco = (m) => /hatch|SUV|perua/i.test(m.carroceria || '') || m.tipo === 0 || m.tipo === 2;

// vão do porta-malas. Se o carro tem `malas` medido, usa; senão estima pela ficha (medidas em mm) e avisa em `estimado`
export function vaoDe(m, medido = m && m.malas){
  if (medido) return { larg_min: medido.larg_min ?? medido.larg * .78, ...medido, banco: temBanco(m), estimado: false };
  const k = m.medidas_mm, b = (m.carroceria || '').toLowerCase(), C = k.comprimento / 1000, L = k.largura / 1000, H = k.altura / 1000, tras = k.balanco_tras / 1000, ee = k.entre_eixos / 1000;
  const f = (comp, larg, larg_min, alt, acesso, o) => ({ comp, larg, larg_min, alt, acesso, litros: Math.round(comp * (larg + larg_min) / 2 * alt * 940), boca: { larg: larg * .9, soleira: .65, topo: .65 + alt }, banco: temBanco(m), estimado: true, ...o });
  if (/\bmoto\b|scooter|bicicleta/.test(b) || L < 1.1) return f(0, 0, 0, 0, 'nenhum');
  if (/motor atr/.test(b)) return f(.42, L * .62, L * .55, .38, 'frente', { banco: false });
  if (m.tipo === 8 || /caminh/.test(b)) return f(C * .62, L - .14, L - .14, H * .62, 'tras', { corredor: true });
  if (m.tipo === 6 || /furg|van/.test(b)){ const grande = C > 5; return /motor|cabine avan/.test(b) ? f(C * .36, L * .84, L * .62, H * .55, 'lateral') : f(C * (grande ? .54 : .39), L * .87, L * .66, H * (grande ? .72 : .6), 'tras', { corredor: grande }); }
  if (m.tipo === 5 || /picape/.test(b)) return f(/simples/.test(b) ? C * .39 : ee * .19 + tras * .84, L * .79, L * .6, .5, 'cacamba');
  if (m.tipo === 2 || /suv/.test(b)) return f(tras * .8, L * .77, L * .57, .58, 'tras');
  if (/perua/.test(b)) return f(tras, L * .78, L * .6, .6, 'tras');
  if (m.tipo === 1 || /sed/.test(b)) return f(tras * .92, L * .8, L * .58, .48, 'tras');
  return f(tras * .9 - .07, L * .77, L * .585, .57, 'tras');
}
// quantas bolsas no chão: fileiras de través (0,32 de fundo) ou de comprido (0,60). Só a fileira da porta usa a largura toda, as outras ficam entre as caixas de roda
function noChao(comp, larg, min){ let melhor = 0; const atraves = (w) => Math.floor(w / BOLSA.a + 1e-9), comprido = (w) => Math.floor(w / BOLSA.b + 1e-9), nC = Math.floor(comp / BOLSA.a + 1e-9);
  for (let c = 0; c <= nC; c++){ const t = Math.floor((comp - c * BOLSA.a) / BOLSA.b + 1e-9); if (c + t <= 0) continue; const base = c * comprido(min) + t * atraves(min); if (c) melhor = Math.max(melhor, base - comprido(min) + comprido(larg)); if (t) melhor = Math.max(melhor, base - atraves(min) + atraves(larg)); } return melhor; }
// banco: traseiro deitado; som e gas: litros comidos por caixa de som ou cilindro
export function capacidade(v, { banco = false, som = 0, gas = 0, armas = 0 } = {}){
  // o encaixe manda: a posição junto da porta é a única que usa a largura toda
  if (!v || v.acesso === 'nenhum') return { bolsas: 0, arma: 0, longas: 0 };
  const deita = banco && v.banco, area = Math.max(.01, (v.larg + v.larg_min) / 2 * v.alt), comp = Math.max(0, v.comp + (deita ? .78 : 0) - (som + gas) / 1000 / area), corr = v.corredor ? CORREDOR : 0;
  const passa = v.boca ? Math.min(v.boca.larg, v.acesso === 'cacamba' ? 9 : v.boca.topo - v.boca.soleira) >= BOLSA.c : true, alto = Math.floor((v.alt - (armas ? CAMADA_ARMA : 0)) / BOLSA.c + 1e-9), bolsas = passa ? noChao(comp, v.larg - corr, v.larg_min - corr) * Math.min(PILHA, v.acesso === 'cacamba' ? 1 : alto) : 0;
  // arma reta ou na diagonal do piso, girando de 1 em 1 grau
  let arma = 0; for (let g = 0; g <= 90; g++){ const c = Math.cos(g * Math.PI / 180), s = Math.sin(g * Math.PI / 180), a = c > .01 ? (v.larg - GROSSA * s) / c : 9, b = s > .01 ? (comp - GROSSA * c) / s : comp >= GROSSA ? 9 : 0; arma = Math.max(arma, Math.min(a, b)); } arma = Math.max(0, arma - FOLGA);
  if (v.arma_max && !deita && !som && !gas) arma = Math.min(arma, v.arma_max);
  return { bolsas, arma, longas: arma > .5 ? Math.min(8, Math.floor(comp / FATIA + 1e-9)) : 0, comp }; }

// ---------- armário de casa: é para onde volta a arma comprada
export function criaArmario(){ const armas = [], roupas = []; return { armas, roupas, poe(a){ if (!armas.includes(a)) armas.push(a); return true; }, tira(id){ const i = armas.findIndex((a) => a === id || a.id === id); return i < 0 ? null : armas.splice(i, 1)[0]; }, salva: () => ({ armas: armas.map(limpa), roupas: [...roupas] }), abre(d){ armas.splice(0, armas.length, ...d.armas); roupas.splice(0, roupas.length, ...d.roupas); } }; }
const limpa = (a) => ({ id: a.id, dono: a.dono, balas: a.balas, estado: a.estado ?? 1, usos: Number.isFinite(a.usos) ? a.usos : undefined });

export const MAX_ROUPAS = 5, PATIO_HORAS = 48, TAMPA_S = .9;
// dono: 'proprio' ou 'tomado'. `modelo` é a ficha do carro; `malas` o bloco medido, se houver
export function criaPortaMalas({ modelo, malas, dono = 'proprio', som = 0, gas = 0, semente = 1 } = {}){
  const v = vaoDe(modelo, malas || modelo.malas), r = criaSorte(semente), armas = [], bolsas = [], roupas = [], municao = {}; let coletes = 0, banco = false, tampa = 0, quer = 0, travada = false, avisou = false; const cacamba = v.acesso === 'cacamba';
  const cap = (nA = armas.length) => capacidade(v, { banco, som, gas, armas: nA }), aberta = () => cacamba || tampa > .6;
  const M = {
    vao: v, armas, bolsas, roupas, municao, get dono(){ return dono; }, set dono(d){ dono = d; }, get coletes(){ return coletes; }, get banco(){ return banco; }, get tampa(){ return tampa; }, get aberta(){ return aberta(); }, get cap(){ return cap(); }, get vazio(){ return !armas.length && !bolsas.length && !roupas.length && !coletes && !Object.values(municao).some(Boolean); }, get tapaRetrovisor(){ return tampa > .3 && v.acesso === 'tras'; },
    cabeArma(id){ const p = PORTE[id]; if (!p || !p.comp) return { ok: false, motivo: 'nao_guarda' }; if (v.acesso === 'nenhum') return { ok: false, motivo: 'sem_porta_malas' }; const c = cap(armas.length + 1);
      if (p.classe === 'longa'){ if (p.comp > c.arma + 1e-9){ const d = capacidade(v, { banco: true, som, gas, armas: 1 }); return { ok: false, motivo: !banco && v.banco && p.comp <= d.arma ? 'deite_o_banco' : 'comprida' }; } if (armas.filter((a) => PORTE[a.id].classe === 'longa').length >= c.longas) return { ok: false, motivo: 'cheio' }; } else if (armas.length >= 16) return { ok: false, motivo: 'cheio' };
      if (p.classe === 'longa' && !banco && v.encaixe_arma_max){ const vagas = [...v.encaixe_arma_max].sort((x, y) => y - x), l = [...armas.filter((a) => PORTE[a.id].classe === 'longa').map((a) => PORTE[a.id].comp), p.comp].sort((x, y) => y - x); if (l.some((q, i) => !(vagas[i] >= q - 1e-9))) return { ok: false, motivo: 'cheio' }; }      // entre as caixas de roda só entra arma mais curta
      return c.bolsas < bolsas.length ? { ok: false, motivo: 'bolsas_no_caminho' } : { ok: true }; },
    cabeBolsa: () => bolsas.length < cap().bolsas,
    poeArma(a){ if (!aberta()) return { ok: false, motivo: 'fechado' }; const q = M.cabeArma(a.id); if (q.ok) armas.push(a); return q; },
    tiraArma(a){ if (!aberta()) return null; const i = armas.findIndex((x) => x === a || x.id === a); return i < 0 ? null : armas.splice(i, 1)[0]; },
    poeBolsa(b){ if (!aberta()) return { ok: false, motivo: 'fechado' }; if (!M.cabeBolsa()) return { ok: false, motivo: v.acesso === 'nenhum' ? 'sem_porta_malas' : 'cheio' }; bolsas.push(b); return { ok: true, lugar: bolsas.length - 1 }; },
    tiraBolsa(i = bolsas.length - 1){ return aberta() && bolsas[i] ? bolsas.splice(i, 1)[0] : null; },
    // o botão "Guardar as longas": leva todas de uma vez, e diz quais não couberam
    guardaLongas(porte){ const foi = [], ficou = []; for (const a of [...porte.longas]) { const q = M.poeArma(a); if (q.ok){ porte.tira(a); foi.push(a.id); } else ficou.push({ id: a.id, motivo: q.motivo }); } return { foi, ficou }; },
    poeMunicao(tipo, n){ municao[tipo] = lim((municao[tipo] || 0) + n, 0, 600); return municao[tipo]; }, tiraMunicao(tipo, n){ const q = Math.min(n, municao[tipo] || 0); municao[tipo] = (municao[tipo] || 0) - q; return q; },
    poeColete(){ if (coletes >= 2) return false; coletes++; return true; }, tiraColete(){ if (!coletes) return false; coletes--; return true; },
    poeRoupa(x){ if (roupas.length >= MAX_ROUPAS || v.acesso === 'nenhum') return false; roupas.push(x); return true; }, tiraRoupa(i){ return roupas.splice(i, 1)[0] || null; },
    // deitar o banco: ninguém pode estar sentado atrás. Levantar: só se o que está dentro ainda couber
    deitaBanco(sim, { atras = 0 } = {}){ if (!v.banco) return { ok: false, motivo: 'nao_deita' }; if (sim && atras) return { ok: false, motivo: 'gente_atras' }; if (!sim){ const c = capacidade(v, { som, gas, armas: armas.length }); if (bolsas.length > c.bolsas || armas.some((a) => PORTE[a.id].classe === 'longa' && PORTE[a.id].comp > c.arma) || armas.filter((a) => PORTE[a.id].classe === 'longa').length > c.longas) return { ok: false, motivo: 'nao_cabe_mais' }; } banco = !!sim; return { ok: true, lugaresAtras: banco ? 0 : 3 }; },
    abre(){ if (cacamba || v.acesso === 'nenhum') return cacamba; if (travada) return false; quer = 1; return true; }, fecha(){ quer = 0; }, set travada(t){ travada = t; }, get travada(){ return travada; },
    passo(dt){ if (tampa === quer) return null; const de = tampa; tampa = quer > tampa ? Math.min(1, tampa + dt / TAMPA_S) : Math.max(0, tampa - dt / .45); return tampa === 1 ? 'abriu' : tampa === 0 && de > 0 ? 'bateu' : null; },
    // batida forte: a tampa abre e parte do que está solto cai na rua. dv: mudança de velocidade em m/s
    batida(dv, porTras = false){ if (dv < 7 || v.acesso === 'nenhum') return { caiu: [] }; if (!cacamba && r() < lim((dv - 7) / 14 * (porTras ? 1.6 : .7), 0, .9)){ quer = tampa = 1; if (porTras && dv > 12) travada = true; } if (!aberta()) return { caiu: [] }; const caiu = [], p = lim((dv - 5) / 25, .05, .6); for (const l of [bolsas, armas]) for (let i = l.length - 1; i >= 0; i--) if (r() < p) caiu.push(l.splice(i, 1)[0]); return { caiu, abriu: true }; },
    // para a Física: quanto pesa e onde, contado do meio do carro para trás
    peso(){ let kg = 0; for (const a of armas) kg += PORTE[a.id].kg || 0; for (const b of bolsas) kg += b.kg ?? BOLSA.kg; kg += coletes * 3 + roupas.length; return { kg, x: v.acesso === 'frente' ? 1.3 : v.piso_x ?? -1.35, solto: cacamba }; },
    // o que qualquer um enxerga: na caçamba sempre, no porta-malas só de tampa aberta. `arma` liga o crime arma_a_mostra em denuncia.js
    aVista(){ const ve = aberta(); return { bolsas: ve ? bolsas.length : 0, arma: ve && armas.some((a) => PORTE[a.id].classe === 'longa' || PORTE[a.id].classe === 'curta') }; },
    revista(){ return { achou: armas.length > 0 || bolsas.length > 0, armas: armas.map((a) => a.id), bolsas: bolsas.length, valor: bolsas.reduce((s, b) => s + (b.valor || 0), 0) }; },
    // carro aberto com bolsa, parado em lugar vazio: alguém leva. min: minutos de jogo; gente: quantos por perto. Não diz quem parece ser
    passaTempo(min, { gente = 0, noite = false, perto = false, movendo = false } = {}){ if (perto || movendo || !aberta() || !bolsas.length || gente > 6) return null; if (r() < 1 - Math.exp(-min * (noite ? .02 : .009) / (1 + gente * .4))) return { tipo: 'furtaram_bolsa', bolsa: bolsas.pop() }; return null; },
    // aviso da primeira vez que se guarda algo em carro que não é seu
    aviso(){ if (dono === 'proprio' || avisou || M.vazio) return null; avisou = true; return 'carro_tomado_perde_tudo'; },
    // como: 'morreu', 'preso', 'sumiu' (o carro saiu do mundo), 'destruido' ou 'apreendido'. Devolve o que se perdeu, o que voltou para o armário e o que foi para o pátio
    perde(como, armario, h = 0){ const o = { perdeu: { armas: [], bolsas: 0, valor: 0 }, voltou: [], patio: null }, some = dono !== 'proprio' ? true : como === 'destruido' || como === 'apreendido'; if (!some) return o;
      for (const a of armas.splice(0)) if (a.dono === 'comprada' && armario){ armario.poe(a); o.voltou.push(a.id); } else o.perdeu.armas.push(a.id);
      const b = bolsas.splice(0); if (como === 'apreendido' && dono === 'proprio' && b.length) o.patio = criaPatio(b, h); else { o.perdeu.bolsas = b.length; o.perdeu.valor = b.reduce((s, x) => s + (x.valor || 0), 0); }
      if (dono === 'proprio' && armario) armario.roupas.push(...roupas); roupas.length = 0; coletes = 0; for (const k in municao) municao[k] = 0; return o; },
    salva(){ return dono === 'proprio' ? { armas: armas.map(limpa), bolsas: bolsas.map((b) => ({ ...b })), roupas: [...roupas], municao: { ...municao }, coletes, banco, som, gas } : null; },
    abreSalvo(d){ if (!d) return; armas.splice(0, armas.length, ...d.armas); bolsas.splice(0, bolsas.length, ...d.bolsas); roupas.splice(0, roupas.length, ...d.roupas); Object.assign(municao, d.municao); coletes = d.coletes; banco = d.banco; som = d.som; gas = d.gas; } };
  return M; }
// saque no pátio: 48 horas de jogo para buscar. h: hora corrida do jogo
export function criaPatio(bolsas, h){ return { ate: h + PATIO_HORAS, bolsas, resta(agora){ return Math.max(0, h + PATIO_HORAS - agora); }, busca(agora){ return agora > h + PATIO_HORAS ? [] : bolsas.splice(0); } }; }
