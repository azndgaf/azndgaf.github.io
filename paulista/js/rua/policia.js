// Polícia: patrulha, despacho pelo caminho real das ruas, abordagem, perseguição, cerco, perda de vista, busca que esfria, prisão.
// Módulo puro. As viaturas andam pelo `transito.js`; quem anda a pé é este módulo. Corporações inventadas, sem brasão nem nome oficial.
// A polícia só sabe o que alguém contou ou o que ela mesma viu, e só compara roupa, altura, acessório, carro e placa (denuncia.js).
import { criaSorte, criaFila, lim, dist2 } from './base.js?v=69';
import { semelhanca, clareza, junta, CRIMES, frase } from './denuncia.js?v=69';

// quem vem em cada nível. unidades: quantas ao mesmo tempo; cerco: quantas ruas fecham; frio: s sem ver ninguém até cair um nível; raio: até onde a busca cresce
export const NIVEIS = [
  { nome: 'livre', unidades: 0, cerco: 0, frio: 0, raio: 0 },
  { nome: 'averiguação', unidades: 1, cerco: 0, frio: 40, raio: 90, forca: 'Patrulha Urbana' },
  { nome: 'procurado', unidades: 3, cerco: 0, frio: 60, raio: 150, forca: 'Patrulha Urbana' },
  { nome: 'perseguição', unidades: 5, cerco: 2, frio: 80, raio: 220, forca: 'Ronda de Moto' },
  { nome: 'cerco', unidades: 7, cerco: 3, frio: 110, raio: 300, forca: 'Divisão de Capturas' },
  { nome: 'caçada', unidades: 9, cerco: 4, frio: 150, raio: 400, forca: 'Força Nacional de Busca' },
  { nome: 'cidade fechada', unidades: 12, cerco: 6, frio: 200, raio: 520, forca: 'Tropa de Contenção' } ];
const SOBE = [0, .12, .9, 1.9, 3.2, 5, 8];      // gravidade somada que leva a cada nível
// o que acontece com quem é preso, por nível: horas de jogo detido, multa e parte do dinheiro vivo que se perde. ESTIMADO, para o Victor calibrar.
export const CONSEQUENCIA = [null, { horas: 3, multa: 250, perde: .1 }, { horas: 8, multa: 900, perde: .25 }, { horas: 18, multa: 2500, perde: .4 }, { horas: 36, multa: 6000, perde: .6 }, { horas: 60, multa: 12000, perde: .8 }, { horas: 96, multa: 25000, perde: 1 }];
export const nivelDe = (pontos) => { let n = 0; for (let i = 1; i < 7; i++) if (pontos >= SOBE[i]) n = i; return n; };

// pode atirar? Só contra quem está armado e não se rendeu, e nunca com gente na linha. Criança perto do alvo cancela.
export function podeAtirar(ag, s, pessoas, nivel = 3){
  if (s.rende || s.crianca || !(s.atirando || (s.armado && nivel >= 3))) return false; const dx = s.x - ag.x, dz = s.z - ag.z, d = Math.hypot(dx, dz); if (d < .5 || d > 45) return false; const ux = dx / d, uz = dz / d;
  for (const p of pessoas || []){ if (p.id === s.id || p.policial) continue; const px = p.x - ag.x, pz = p.z - ag.z, l = px * ux + pz * uz, w = Math.abs(-px * uz + pz * ux); if (p.crianca && dist2(p.x, p.z, s.x, s.z) < 144) return false; if (l > 0 && l < d + 20 && w < 1 + l * .06 + (p.crianca ? 2.5 : 0)) return false; } return true; }

export function criaPolicia({ mapa, transito, semente = 5, patrulhas = 3 } = {}){
  const r = criaSorte(semente), fila = criaFila(), casos = new Map(), unid = [], bloq = [], placas = new Map(), ficha = new Map(); let prox = 1, t = 0, tVe = 0, tMira = 0, engano = null; const est = { despachos: 0, chegadas: 0, tempoChegada: [], prisoes: 0, escapes: 0, enganos: 0, bloqueios: 0, tiros: 0 }, P = [0, 0, 0, 0];

  // ---------- unidades
  function novaUnidade(tipo, via, s){ const moto = tipo === 'moto', c = transito.cria({ perfil: 'viatura', via, s, f: via.nf > 1 ? 1 : 0, carro: { modelo: moto ? 'moto-patrulha' : 'viatura', nome: moto ? 'Moto da Ronda' : 'Viatura', tipo: moto ? 4 : 1, cor: '#d8dadd', len: moto ? 2.1 : 4.6, larg: moto ? .85 : 1.8, massa: moto ? 260 : 1450, placa: 'PUR00P' + r.int(0, 9), crianca: false } });
    const u = { id: 'u' + prox++, tipo, veic: c, estado: 'patrulha', caso: null, alvo: null, espera: 0, tRota: 0, dentro: moto ? 1 : 2, agentes: [], fixa: false, tSaiu: 0 }; unid.push(u); return u; }
  function longe(x, z){ const l = mapa.entradas.filter((v) => dist2(v.de.x, v.de.z, x, z) > 130 * 130); return r.um(l.length ? l : mapa.entradas); }
  for (let i = 0; i < patrulhas; i++){ const v = r.um(mapa.vias.filter((q) => !q.para.portal && q.nf > 1)), u = novaUnidade('viatura', v, r.entre(10, v.len - 10)); u.fixa = true; transito.patrulha(u.veic.id); }

  const praOnde = (x, z, ux, uz) => mapa.viaPerto(x, z, ux === undefined ? null : [ux, uz]);
  function manda(u, x, z, ux, uz){ const q = praOnde(x, z, ux, uz); u.alvo = { x, z }; u.tRota = t; const g = transito.destino(u.veic.id, q.via, q.s); u.eta = g ? g.tempo : null; return g; }
  // a mais próxima pelo TEMPO DE RUA, não em linha reta
  function maisPerto(x, z, serve){ let m = null, melhor = 1e9; const q = praOnde(x, z); for (const u of unid){ if (!serve(u)) continue; const g = mapa.rota(u.veic.via, Math.max(0, u.veic.s), q.via, q.s); if (g && g.tempo < melhor){ melhor = g.tempo; m = u; } } return m; }
  function despacha(c, tipo = 'viatura'){ const o = pontoDe(c); let u = maisPerto(o.x, o.z, (q) => q.estado === 'patrulha' && q.agentes.length === 0); if (!u){ const v = longe(o.x, o.z); u = novaUnidade(tipo, v, 8); }
    u.estado = 'chamada'; u.caso = c; u.espera = r.entre(3, 9); u.tChamada = t; est.despachos++; fila.poe({ tipo: 'despacho', unidade: u.id, caso: c.id, texto: c.desc ? frase(c.desc) : 'verificar disparo', x: o.x, z: o.z }); return u; }
  function recolhe(u){ const kb = bloq.findIndex((b) => b.u === u); if (kb >= 0) bloq.splice(kb, 1); u.caso = null; u.bloqueio = null; transito.sirene(u.veic.id, false); if (u.agentes.length){ u.estado = 'volta'; return; } if (u.fixa || unid.filter((q) => q.estado === 'patrulha').length < patrulhas){ u.fixa = true; u.estado = 'patrulha'; transito.patrulha(u.veic.id); return; }
    u.estado = 'vai_embora'; const l = mapa.vias.filter((v) => v.para.portal); let m = null, b = 1e9; for (const v of l){ const g = mapa.rota(u.veic.via, Math.max(0, u.veic.s), v, v.len - 3); if (g && g.tempo < b){ b = g.tempo; m = v; } } if (m) transito.destino(u.veic.id, m, m.len - 3); }

  // ---------- casos
  function caso(id){ let c = casos.get(id); if (!c){ c = { id, pontos: 0, nivel: 0, estado: 'livre', desc: null, x: 0, z: 0, vx: 0, vz: 0, tVisto: -1e9, visual: false, rec: 0, frio: 0, raio: 0, setores: [], crimes: [], fugiu: false, parou: 0, agarra: 0, tCerco: 0, armado: false }; casos.set(id, c); } return c; }
  function nivel(c, n, motivo){ n = lim(n, 0, 6); if (n === c.nivel) return; const antes = c.nivel; c.nivel = n; c.frio = 0; fila.poe({ tipo: 'nivel', caso: c.id, de: antes, para: n, nome: NIVEIS[n].nome, motivo });
    if (n === 0){ c.estado = 'arquivado'; c.pontos = 0; c.visual = false; c.rec = 0; est.escapes++; ficha.set(c.id, { desc: c.desc, t }); fila.poe({ tipo: 'esfriou', caso: c.id }); for (const u of unid) if (u.caso === c) recolhe(u); } }
  function soma(c, tipo, visto){ const C = CRIMES[tipo] || { grav: .3, estrela: 1 }; c.pontos += C.grav; c.crimes.push(tipo); if (c.crimes.length > 30) c.crimes.shift(); if (!c.nivel){ c.tCaso = t; c.chegaram = false; } const n = Math.max(c.nivel, C.estrela, nivelDe(c.pontos)); c.frio = 0; nivel(c, visto ? n : Math.min(n, Math.max(3, c.nivel)), tipo); }      // denúncia sozinha não passa do nível 3: daí para cima, só o que a polícia vê
  // chegou uma denúncia (evento `denuncia` de denuncia.js)
  function denuncia(e){ const c = caso(e.autor), nova = c.nivel === 0; if (!e.desc && nova){ averigua(e.x, e.z); return c; } if (c.estado === 'preso') return c; c.desc = junta(c.desc, e.desc); if (e.desc && e.desc.carro && e.desc.carro.placa && !e.desc.carro.placa.includes('?')) placas.set(e.desc.carro.placa, c.id);
    if (e.por === 'camera' || e.por === 'video'){ if (nova){ c.pontos += .1; return c; } fila.poe({ tipo: 'descricao_melhor', caso: c.id, texto: frase(c.desc) }); return c; }      // imagem melhora a descrição, não o lugar
    if (!c.visto || !c.visto.has(e.crime)){ (c.visto = c.visto || new Set()).add(e.crime); soma(c, e.crimeTipo, false); } if (!c.visual && t - c.tVisto > 5){ c.x = e.x; c.z = e.z; c.vx = c.vz = 0; c.tVisto = t - e.atraso; c.raio = 25 + e.erro + Math.min(60, e.atraso * 1.4); c.estado = 'busca'; c.setores = []; } return c; }
  function averigua(x, z){ const u = maisPerto(x, z, (q) => q.estado === 'patrulha'); if (!u) return; u.estado = 'averigua'; manda(u, x, z); fila.poe({ tipo: 'averigua', unidade: u.id, x, z }); }
  // um policial viu o crime acontecer (evento `policial_viu`)
  function flagrante(e, s){ const c = caso(e.autor); if (c.estado === 'preso') return c; c.desc = junta(c.desc, e.desc); soma(c, e.crimeTipo, true); ve(c, s || e); return c; }
  function radar(e){ const id = placas.get(e.placa); if (!id) return; const c = casos.get(id); if (!c || !c.nivel || c.visual) return; c.x = e.x; c.z = e.z; c.tVisto = t; c.raio = 40; c.frio = Math.max(0, c.frio - 15); c.setores = []; c.estado = 'busca'; fila.poe({ tipo: 'placa_no_radar', caso: id, x: e.x, z: e.z }); }
  function rastreador(id, x, z){ const c = casos.get(id); if (!c || !c.nivel || c.visual) return; c.x = x; c.z = z; c.raio = 30; c.tVisto = t; c.estado = 'busca'; c.setores = []; }
  function ve(c, s){ if (!c.visual) fila.poe({ tipo: 'avistado', caso: c.id, x: s.x, z: s.z }); c.visual = true; c.estado = 'visual'; c.x = s.x; c.z = s.z; c.vx = s.vx || 0; c.vz = s.vz || 0; c.tVisto = t; c.rec = 1; c.frio = 0; c.raio = 0; c.setores = [];
    // trocou de roupa ou de carro à vista: a descrição acompanha
    if (s.aparencia){ const n = { certo: {} }, m = s.aparencia.carro ? { certo: {} } : null; for (const k in s.aparencia.pessoa || {}) if (k in APV){ n[k] = s.aparencia.pessoa[k]; n.certo[k] = .9; } if (m){ for (const k of ['tipo', 'modelo', 'cor']) if (s.aparencia.carro[k] !== undefined){ m[k] = s.aparencia.carro[k]; m.certo[k] = .9; } if (s.aparencia.carro.placa && t - (c.tPlaca || 0) > 0){ c.vendo = (c.vendo || 0) + .25; if (c.vendo > 3) m.placa = s.aparencia.carro.placa, placas.set(m.placa, c.id); else if (c.desc && c.desc.carro && c.desc.carro.placa) m.placa = c.desc.carro.placa; } } c.desc = { pessoa: n, carro: m, qualidade: .95 }; } }
  const APV = { sexo: 1, altura: 1, corCima: 1, corBaixo: 1, peca: 1, bone: 1, mochila: 1, capacete: 1 };
  const pontoDe = (c) => { const k = Math.min(t - c.tVisto, 5); return { x: c.x + c.vx * k, z: c.z + c.vz * k }; };

  // ---------- ver: cada viatura e cada policial a pé, quatro vezes por segundo
  function olha(dt, amb){ const luz = amb.luz ?? 1, chuva = amb.chuva || 0, olhos = []; for (const u of unid){ if (u.veic.fim) continue; if (u.dentro > 0) olhos.push({ x: u.veic.x, z: u.veic.z, ux: u.veic.ux, uz: u.veic.uz, carro: true, u }); for (const a of u.agentes) if (!a.desacordado) olhos.push(a); }
    for (const c of casos.values()){ if (!c.nivel && !(ficha.has(c.id) && t - ficha.get(c.id).t < 900)) continue; const s = amb.suspeitos.get(c.id); if (!s || c.estado === 'preso') continue; let viu = false, ganho = 0;
      const sm = c.desc ? semelhanca(c.desc, s.aparencia) : { valor: 0, certeza: 0 }; c.sim = sm.valor;
      if (!s.escondido) for (const o of olhos){ const d2 = dist2(o.x, o.z, s.x, s.z); if (d2 > 90 * 90) continue; const d = Math.sqrt(d2), an = Math.acos(lim(((s.x - o.x) * o.ux + (s.z - o.z) * o.uz) / (d || 1), -1, 1)), alc = s.noCarro ? 90 : 65, cl = clareza({ d, luz, chuva, visao: 1.1, angulo: c.visual ? an * .6 : an * .85, seg: 3, alcance: alc }); if (cl <= 0 || (amb.cega && amb.cega(o.x, o.z, s.x, s.z))) continue;
        if (c.visual){ if (cl > .04) viu = true; } else { const g = cl * (Math.max(0, sm.valor - .38) * 1.9 * (.35 + .65 * sm.certeza) + (s.armado ? .8 : 0) + (sm.valor > .3 && (s.v || 0) > 3.2 && !s.noCarro ? .15 : 0)); if (g > ganho) ganho = g; if (s.atirando) ganho = 9; } }
      if (c.visual){ if (viu) ve(c, s); else if (t - c.tVisto > 3.5){ c.visual = false; c.estado = 'busca'; c.vendo = 0; c.rec = 0; c.raio = 25; fila.poe({ tipo: 'perdido', caso: c.id, x: c.x, z: c.z }); } }
      else { c.rec = lim(c.rec + (ganho > .04 ? ganho * dt * .9 : -dt * .12), 0, 1); if (c.rec >= 1){ if (!c.nivel){ c.pontos = .3; nivel(c, 1, 'reconhecido'); } ve(c, s); } } }
    // gente parecida com a descrição: pode ser parada por engano, e é liberada
    if (!engano && amb.pessoas) for (const o of olhos){ if (o.carro || !o.caso || o.caso.visual || !o.caso.desc || r() > .1) continue; for (const p of amb.pessoas){ if (p.crianca || !p.aparencia || p.id === o.caso.id || p.policial || dist2(p.x, p.z, o.x, o.z) > 100) continue; const q = semelhanca(o.caso.desc, p.aparencia); if (q.valor > .85 && q.certeza > .55){ engano = { quem: p.id, agente: o.id, tf: 8 }; est.enganos++; fila.poe({ tipo: 'abordagem_engano', quem: p.id, agente: o.id }); break; } } if (engano) break; }
  }

  // ---------- pé: descer, correr, abordar, voltar
  function desce(u, n = 9){ while (u.dentro > (u.tipo === 'moto' ? 0 : 0) && n-- > 0){ const lado = u.dentro % 2 ? 1 : -1, c = u.veic; u.dentro--; u.agentes.push({ id: u.id + '.' + u.dentro, x: c.x - c.uz * lado * 1.5, z: c.z + c.ux * lado * 1.5, ux: c.ux, uz: c.uz, v: 0, unidade: u.id, caso: u.caso, policial: true, folego: 1, estado: 'desce', tf: .9, tTiro: 0 }); } u.tSaiu = t; }
  function anda(a, x, z, vmax, dt, amb){ let dx = x - a.x, dz = z - a.z, d = Math.hypot(dx, dz); if (d < .3){ a.v = 0; return d; } if (amb.caminho){ const q = amb.caminho(a.x, a.z, x, z); if (q){ dx = q[0] - a.x; dz = q[1] - a.z; } } const n = Math.hypot(dx, dz) || 1; a.v += lim(vmax - a.v, -6 * dt, 3 * dt); const p = Math.min(a.v * dt, n); a.ux = dx / n; a.uz = dz / n; a.x += a.ux * p; a.z += a.uz * p; return d; }
  function pe(u, dt, amb){ const c = u.caso, s = c && amb.suspeitos.get(c.id); let todos = true;
    // quem está em cima de alguma coisa não se agarra de baixo. Sobe um de cada vez; os outros fecham em volta e esperam
    const alto = c && c.visual && s && !s.noCarro ? (s.alto || 0) : 0; if (alto > .9){ if (!c.tAlto){ c.tAlto = t; fila.poe({ tipo: 'suspeito_subiu', caso: c.id, x: s.x, z: s.z, alto }); } } else if (c && c.tAlto && s && !(s.alto > .5)) c.tAlto = 0;
    for (let i = u.agentes.length - 1; i >= 0; i--){ const a = u.agentes[i]; a.caso = c; if (a.desacordado){ a.v = 0; a.estado = 'caido'; todos = false; continue; } if (a.tf > 0){ a.tf -= dt; continue; }
      if (u.estado === 'volta' || !c || !c.nivel){ a.estado = 'volta'; a.alto = a.sobe = 0; if (anda(a, u.veic.x, u.veic.z, 2.6, dt, amb) < 2.2){ u.agentes.splice(i, 1); u.dentro++; } continue; }
      if (c.visual && s){ const d = Math.hypot(s.x - a.x, s.z - a.z), corre = 5.4 * (.7 + .3 * a.folego); a.folego = lim(a.folego + (a.v > 4 ? -dt / 45 : dt / 30), 0, 1);
        const perigo = s.armado || s.atirando; if (perigo && !s.rende && c.nivel >= 2){ a.estado = 'cobre'; if (d > 22) anda(a, s.x, s.z, corre, dt, amb); else a.v = 0; olhaPara(a, s); if ((a.tTiro -= dt) <= 0 && podeAtirar(a, s, amb.pessoas, c.nivel)){ a.tTiro = r.entre(.8, 1.9); est.tiros++; fila.poe({ tipo: 'policial_atira', agente: a.id, x: a.x, z: a.z, alvo: c.id, precisao: lim(.55 - d / 90, .08, .5) }); } if (t - (c.tOrdem || -9) > 4){ c.tOrdem = t; fila.poe({ tipo: 'ordem', agente: a.id, fala: 'larga_a_arma', x: a.x, z: a.z }); } }
        else if (alto - (a.alto || 0) > .9) cercaAlto(a, u, c, s, d, alto, corre, dt, amb);
        else { if (a.alto && !(alto > .5) && d > 1.2) a.alto = 0; a.estado = d < 7 ? 'aborda' : 'corre'; if (d > 1.6) anda(a, s.x, s.z, (s.v || 0) < 1 && d < 8 ? 1.8 : corre, dt, amb); else a.v = 0; olhaPara(a, s); if (d < 16 && t - (c.tOrdem || -9) > 5){ c.tOrdem = t; fila.poe({ tipo: 'ordem', agente: a.id, fala: s.noCarro ? 'sai_do_carro' : 'parado', x: a.x, z: a.z }); } if (d < 7) c.pertoDele = true; if (d < 1.7) c.colado = true; } }
      else { a.estado = 'procura'; if (!a.vai || dist2(a.x, a.z, a.vai.x, a.vai.z) < 4){ const o = pontoDe(c), an = r() * 6.283, R = Math.min(c.raio || 30, 55) * Math.sqrt(r()); a.vai = { x: o.x + Math.cos(an) * R, z: o.z + Math.sin(an) * R }; if (dist2(a.vai.x, a.vai.z, u.veic.x, u.veic.z) > 70 * 70) a.vai = { x: u.veic.x + r.entre(-15, 15), z: u.veic.z + r.entre(-15, 15) }; } anda(a, a.vai.x, a.vai.z, 2.4, dt, amb); }
      todos = false; }
    return todos; }
  // SUBIU. Até 1,65 m um policial sobe atrás, depois de mandar descer. Até 2,3 m precisa do ombro de um colega. Mais alto que isso ninguém sobe: cercam, pedem reforço e esperam descer
  const SOBE_ATE = 1.65, COM_AJUDA = 2.3; function cercaAlto(a, u, c, s, d, alto, corre, dt, amb){ const time = []; for (const q of unid) if (q.caso === c) for (const b of q.agentes) if (!b.desacordado) time.push(b); const k = time.indexOf(a), n = Math.max(time.length, 2), quem = c.sobeQuem && time.find((b) => b.id === c.sobeQuem);
    if (a.sobe > 0){ a.v = 0; a.estado = 'sobe'; if ((a.sobe -= dt) <= 0){ a.x = s.x + (a.x - s.x) * .45; a.z = s.z + (a.z - s.z) * .45; a.alto = alto; a.sobe = 0; } return; }
    if (t - (c.tOrdem || -9) > 5 && d < 18){ c.tOrdem = t; fila.poe({ tipo: 'ordem', agente: a.id, fala: 'desce_dai', x: a.x, z: a.z }); }
    const pode = alto <= SOBE_ATE ? t - c.tAlto > 4 : alto <= COM_AJUDA && time.filter((b) => dist2(b.x, b.z, s.x, s.z) < 36).length > 1 && t - c.tAlto > 7; if (pode && !quem && d < 4.2){ c.sobeQuem = a.id; a.sobe = 1.4 + alto * .6; fila.poe({ tipo: 'policial_sobe', agente: a.id, x: a.x, z: a.z, alto, dura: a.sobe, ajuda: alto > SOBE_ATE }); return; }
    if (!pode && t - c.tAlto > 12 && !c.pediuApoio){ c.pediuApoio = true; const q = despacha(c); fila.poe({ tipo: 'pede_apoio', agente: a.id, unidade: q.id, x: a.x, z: a.z }); }
    // cada um no seu lado, a três metros e meio, olhando para cima
    const an = k / n * 6.2832 + (c.tAlto % 6), R = 3.5, x = s.x + Math.cos(an) * R, z = s.z + Math.sin(an) * R; a.estado = d < 7 ? 'cerca' : 'corre'; if (dist2(a.x, a.z, x, z) > .5 && (d > R + .6 || t - c.tAlto < 14)) anda(a, x, z, d > 9 ? corre : 1.9, dt, amb); else a.v = 0; olhaPara(a, s); if (d < 7) c.pertoDele = true; }
  const olhaPara = (a, s) => { const dx = s.x - a.x, dz = s.z - a.z, n = Math.hypot(dx, dz) || 1; a.ux = dx / n; a.uz = dz / n; };

  function prende(c, s){ const n = c.nivel, k = CONSEQUENCIA[Math.max(1, n)], q = ficha.get('passagens' + c.id) || 0; ficha.set('passagens' + c.id, q + 1); est.prisoes++; c.estado = 'preso'; c.visual = false; fila.poe({ tipo: 'preso', caso: c.id, nivel: n, x: s.x, z: s.z, horas: Math.round(k.horas * (1 + q * .25)), multa: Math.round(k.multa * (1 + q * .2)), perdeDinheiro: k.perde, recolheArmas: true, passagens: q + 1, crimes: [...new Set(c.crimes)] });
    c.nivel = 0; c.pontos = 0; c.crimes = []; c.visto = null; c.desc = null; for (const [p, id] of placas) if (id === c.id) placas.delete(p); for (const u of unid) if (u.caso === c) recolhe(u); }

  // ---------- cerco: fecha as saídas da área, primeiro as do lado para onde a pessoa ia
  function cerca(c){ const N = NIVEIS[c.nivel], o = pontoDe(c), R = Math.max(95, (c.raio || 0) + 60), tem = bloq.filter((b) => b.caso === c).length + unid.filter((u) => u.caso === c && u.bloqueio && u.estado === 'vai_fechar').length; if (tem >= N.cerco) return; const v = Math.hypot(c.vx, c.vz) || 1, l = mapa.saidas(o.x, o.z, R).filter((q) => q.s > 6 && !bloq.some((b) => b.via === q.via) && !unid.some((u) => u.bloqueio && u.bloqueio.via === q.via));
    for (const q of l){ mapa.ponto(q.via, q.s, 0, P); q.nota = ((P[0] - o.x) * c.vx + (P[1] - o.z) * c.vz) / (v * R) + r() * .3; } l.sort((a, b) => b.nota - a.nota);
    for (const q of l.slice(0, N.cerco - tem)){ const u = novaUnidade('viatura', longe(o.x, o.z), 8); u.estado = 'vai_fechar'; u.caso = c; u.bloqueio = q; transito.sirene(u.veic.id, true); const g = transito.destino(u.veic.id, q.via, q.s); if (!g) recolhe(u); } }

  function passo(dt, amb = {}){
    if (amb.t !== undefined) t = amb.t; else t += dt; if (!amb.suspeitos) amb.suspeitos = VAZIO;
    if ((tVe += dt) >= .25){ olha(tVe, amb); tVe = 0; } if (engano && (engano.tf -= dt) <= 0){ fila.poe({ tipo: 'liberado', quem: engano.quem }); engano = null; }
    const pensa = (tMira += dt) > .5; if (pensa) tMira = 0;
    for (const c of casos.values()){ if (!c.nivel) continue; const N = NIVEIS[c.nivel], s = amb.suspeitos.get(c.id); c.pertoDele = false; c.colado = false;
      if (!c.visual){ c.raio = Math.min(N.raio, c.raio + dt * (c.desc && c.desc.carro ? 5 : 1.6)); const saiu = s && dist2(s.x, s.z, c.x, c.z) > c.raio * c.raio; if (!c.chegaram && (t - c.tCaso > 150 || unid.some((u) => u.caso === c && dist2(u.veic.x, u.veic.z, c.x, c.z) < (c.raio + 45) ** 2))) c.chegaram = true;      // a busca só esfria depois que alguém chegou para procurar
        if (c.chegaram) c.frio += dt * (1 + .9 * (1 - (c.sim ?? 1)) + (saiu ? .5 : 0) + (s && s.escondido ? .25 : 0)); if (c.frio > N.frio){ c.pontos = SOBE[Math.max(0, c.nivel - 1)]; nivel(c, c.nivel - 1, 'esfriou'); continue; } }
      if (pensa){ const tem = unid.filter((u) => u.caso === c && !u.bloqueio).length; if (tem < N.unidades && t - (c.tMandou || -9) > 2.5){ c.tMandou = t; despacha(c, c.nivel >= 3 && tem % 2 ? 'moto' : 'viatura'); } if (N.cerco && (c.tCerco -= .5) <= 0){ c.tCerco = 8; cerca(c); } } }
    for (let i = unid.length - 1; i >= 0; i--){ const u = unid[i], v = u.veic, c = u.caso; if (v.fim){ unid.splice(i, 1); continue; }
      if (u.estado === 'chamada'){ if ((u.espera -= dt) <= 0){ u.estado = 'a_caminho'; const o = pontoDe(c); manda(u, o.x, o.z); transito.sirene(v.id, c.nivel >= 2 || (CRIMES[c.crimes[c.crimes.length - 1]] || {}).grav > .5); } continue; }
      if (u.estado === 'averigua'){ if (v.chegou && (u.espera = (u.espera || 0) + dt) > 15){ u.espera = 0; recolhe(u); } continue; }
      if (u.estado === 'vai_embora'){ if (v.chegou || (v.via.para.portal && v.via.len - v.s < 5)){ transito.remove(v.id); unid.splice(i, 1); } continue; }
      if (u.estado === 'vai_fechar'){ if (!c.nivel){ recolhe(u); continue; } if (v.chegou){ u.estado = 'fechou'; u.tFecha = t; mapa.ponto(u.bloqueio.via, u.bloqueio.s, u.bloqueio.via.off[0], P); const b = { caso: c, via: u.bloqueio.via, u, x: P[0], z: P[1], ux: P[2], uz: P[3], livre: u.bloqueio.via.nf > 1 ? u.bloqueio.via.nf - 1 : -1 }; bloq.push(b); est.bloqueios++; desce(u); for (const a of u.agentes) a.estado = 'bloqueia'; transito.sirene(v.id, false); fila.poe({ tipo: 'bloqueio', x: P[0], z: P[1], caso: c.id }); } continue; }
      if (u.estado === 'fechou'){ const o = pontoDe(c), far = dist2(v.x, v.z, o.x, o.z) > 420 * 420; if (!c.nivel || NIVEIS[c.nivel].cerco === 0 || far || t - u.tFecha > 75)recolhe(u); else for (const a of u.agentes){ a.tf = Math.max(0, a.tf - dt); if (c.visual) olhaPara(a, c); } continue; }
      if (u.estado === 'volta'){ if (pe(u, dt, amb) && u.dentro > 0 && !u.agentes.length) recolhe(u); continue; }
      if (u.estado === 'patrulha') continue; if (!c || !c.nivel){ recolhe(u); continue; }
      const s = amb.suspeitos.get(c.id), o = pontoDe(c), d = Math.hypot(v.x - o.x, v.z - o.z);
      if (u.agentes.length){ pe(u, dt, amb); const perto = s && u.agentes.some((a) => dist2(a.x, a.z, s.x, s.z) < 45 * 45), sumiu = (d > 80 && !(c.visual && perto)) || (s && s.noCarro && c.visual && (s.v || 0) > 4); if (sumiu && t - u.tSaiu > 4){ let volta = true; for (let k = u.agentes.length - 1; k >= 0; k--){ const a = u.agentes[k]; if (anda(a, v.x, v.z, 4.6, dt, amb) < 2.2){ u.agentes.splice(k, 1); u.dentro++; } else volta = false; } if (volta){ u.estado = 'a_caminho'; manda(u, o.x, o.z); } } continue; }
      if (d < 26 && !u.contou && u.tChamada){ u.contou = true; est.chegadas++; est.tempoChegada.push(t - u.tChamada); fila.poe({ tipo: 'chegou', unidade: u.id, x: v.x, z: v.z, demorou: t - u.tChamada }); }
      if (c.visual && s && !s.noCarro && d < 34){ freia(u); if (v.v < 1) desce(u); continue; }
      if (c.visual && s && s.noCarro && (s.v || 0) < 1 && d < 22){ freia(u); if (v.v < 1) desce(u); continue; }
      if (c.visual && t - u.tRota > 1.6){ manda(u, o.x, o.z, c.vx || undefined, c.vz); u.cola = d < 40; }                               // perseguição: refaz o caminho pela rua. u.cola avisa o jogo que a física pode assumir de perto
      else if (!c.visual && (v.chegou || t - u.tRota > 100 || (u.alvo && dist2(u.alvo.x, u.alvo.z, c.x, c.z) > (c.raio + 60) ** 2 && t - u.tRota > 4))){ if (v.chegou && d < 30 && !u.desceu){ u.desceu = true; desce(u); } else { u.desceu = false; if (!v.chegou && dist2(v.x, v.z, c.x, c.z) > 160 * 160) manda(u, c.x, c.z); else setor(u, c); } } }
    // render, parar ou ser alcançado
    for (const c of casos.values()){ if (!c.nivel || !c.visual) { c.parou = 0; c.agarra = 0; continue; } const s = amb.suspeitos.get(c.id); if (!s) continue; let ag = null, md = 1e9; for (const u of unid) if (u.caso === c) for (const a of u.agentes){ if (a.desacordado) continue; const d = Math.hypot(a.x - s.x, a.z - s.z); if (d < md){ md = d; ag = a; } } if (!ag) continue;
      const noAlto = !s.noCarro && (s.alto || 0) - (ag.alto || 0) > .9; if (noAlto){ c.parou = 0; c.agarra = 0; continue; } if (!(s.alto > .5)){ c.pediuApoio = false; c.sobeQuem = null; }
      const parado = (s.v || 0) < .5 && !s.atirando && !(s.armado && !s.rende); c.parou = parado && md < 7 ? c.parou + dt : 0; if ((s.v || 0) > 2 && md < 14 && !c.fugiu){ c.fugiu = true; c.pontos += .35; if (c.nivel === 1) nivel(c, 2, 'fugiu da abordagem'); }
      c.agarra = !s.noCarro && md < 1.7 && !s.armado ? c.agarra + dt : Math.max(0, c.agarra - dt * 2);
      if (c.parou > (s.rende ? 1.5 : 3.5) || c.agarra > 1.3) prende(c, s); }
  }
  const VAZIO = new Map();
  const freia = (u) => transito.para(u.veic.id);
  // divide a área de busca: cada unidade pega o pedaço que ninguém olhou há mais tempo
  function setor(u, c){ if (!c.setores.length || c.setoresR < c.raio * .7){ c.setores = []; c.setoresR = c.raio; for (let k = 0; k < 14; k++){ const a = k * 2.39996, R = Math.max(30, c.raio) * Math.sqrt((k + .5) / 14); c.setores.push({ x: c.x + Math.cos(a) * R, z: c.z + Math.sin(a) * R, t: -1e9 }); } } let m = null, b = 1e9; for (const q of c.setores){ const n = q.t + Math.hypot(q.x - u.veic.x, q.z - u.veic.z) * .3; if (n < b){ b = n; m = q; } } m.t = t; manda(u, m.x, m.z); if (u.estado !== 'a_caminho') u.estado = 'a_caminho'; }

  // uma patrulha que já vinha pela rua, a `d` metros atrás do ponto. Devolve a unidade, ou null se não há onde
  function passando(x, z, d = 120){ const q = praOnde(x, z); if (!q || q.s < d + 12) { const l = q ? q.via.de.entra.filter((v) => v.len > d && v.sai.some((o) => o.via === q.via)) : []; if (!l.length) return null; const v = l[0], u = novaUnidade('viatura', v, Math.max(10, v.len + q.s - d)); transito.patrulha(u.veic.id); return u; } const u = novaUnidade('viatura', q.via, q.s - d); transito.patrulha(u.veic.id); return u; }
  return { passo, passando, denuncia, flagrante, radar, rastreador, averigua, fila, est, unidades: unid, casos, bloqueios: bloq, NIVEIS,
    // fala do jogador na delegacia: solto() devolve a pessoa para a rua, limpa
    solto(id){ const c = casos.get(id); if (!c) return; c.nivel = 0; c.visual = false; for (const u of unid) if (u.caso === c) recolhe(u); casos.delete(id); }, nivelDe: (id) => (casos.get(id) || { nivel: 0 }).nivel,
    // policiais a pé (para denuncia.js, rotina.js e a tela)
    // o socorro levou um policial ferido
    levaram(id){ for (const u of unid){ const i = u.agentes.findIndex((a) => a.id === id); if (i < 0) continue; u.agentes.splice(i, 1); if (!u.agentes.length && !u.dentro) u.dentro = 1; return true; } return false; },
    aPe(){ const l = []; for (const u of unid) for (const a of u.agentes) l.push(a); return l; },
    // carros atravessados nos bloqueios, para o trânsito e para a física. Sobra uma faixa: a fila passa devagar
    obstaculos(){ const l = []; for (const b of bloq){ const n = b.via.nf; for (let f = 0; f < n; f++) if (f !== b.livre){ mapa.ponto(b.via, b.u.veic.s, b.via.off[f], P); l.push({ x: P[0], z: P[1], ux: P[2], uz: P[3], len: 3, larg: 2, v: 0, policia: true }); } } return l; },
    // para o minimapa: círculo da busca, nível e quanto falta para esfriar
    tela(id){ const c = casos.get(id); if (!c || !c.nivel) return { nivel: 0 }; const N = NIVEIS[c.nivel]; return { nivel: c.nivel, nome: N.nome, visto: c.visual, x: c.x, z: c.z, raio: c.visual ? 0 : c.raio, esfria: c.visual ? 0 : c.frio / N.frio, reconhecendo: c.rec, texto: c.desc ? frase(c.desc) : '' }; },
    salva(){ return { casos: [...casos.values()].filter((c) => c.nivel).map((c) => ({ id: c.id, pontos: c.pontos, nivel: c.nivel, desc: c.desc, x: c.x, z: c.z, raio: c.raio, crimes: c.crimes })), passagens: [...ficha].filter(([k]) => String(k).startsWith('passagens')) }; },
    abre(d){ for (const q of d.casos || []) Object.assign(caso(q.id), q, { estado: 'busca', tVisto: t }); for (const [k, v] of d.passagens || []) ficha.set(k, v); } };
}

// Socorro: ambulância e guincho vão pela rua, abrem caminho, atendem e levam. chama() recebe um ponto e quem está ferido.
export function criaSocorro({ mapa, transito, semente = 9, max = 3 } = {}){
  const r = criaSorte(semente), fila = criaFila(), l = [], espera = [], est = { chamadas: 0, tempos: [] }; let t = 0;
  const chama = (o) => { est.chamadas++; espera.push({ ...o, tf: r.entre(8, 25), t }); };
  function passo(dt, amb = {}){ if (amb.t !== undefined) t = amb.t; else t += dt;
    for (let i = espera.length - 1; i >= 0; i--){ const e = espera[i]; if ((e.tf -= dt) > 0 || l.length >= max) continue; espera.splice(i, 1); const g = e.tipo === 'guincho', q = mapa.viaPerto(e.x, e.z); let m = null, b = 1e9; for (const v of mapa.entradas){ const c = mapa.rota(v, 10, q.via, q.s); if (c && c.tempo < b){ b = c.tempo; m = v; } } const c = transito.cria({ perfil: 'ambulancia', via: m, s: 10, carro: { modelo: g ? 'guincho' : 'ambulancia', nome: g ? 'Guincho' : 'Ambulância', tipo: g ? 8 : 6, cor: '#f0f0ee', len: g ? 7 : 5.6, larg: 2, massa: 3500, placa: 'SOC00S1', crianca: false } }); if (!g) transito.sirene(c.id, true); transito.destino(c.id, q.via, q.s); l.push({ c, e, fase: 'vai', tf: 0, t }); fila.poe({ tipo: 'socorro_saiu', id: c.id, para: e }); }
    for (let i = l.length - 1; i >= 0; i--){ const a = l[i]; if (a.c.fim){ l.splice(i, 1); continue; }
      if (a.fase !== 'atende' && !a.c.chegou && !a.c.dest && !a.c.fora){ const q = a.fase === 'vai' ? mapa.viaPerto(a.e.x, a.e.z) : null; if (q) transito.destino(a.c.id, q.via, q.s); else { transito.remove(a.c.id); l.splice(i, 1); continue; } }      // perdeu o caminho: refaz
      if (a.fase === 'vai' && a.c.chegou){ a.fase = 'atende'; a.tf = r.entre(25, 60); est.tempos.push(t - a.e.t); fila.poe({ tipo: 'socorro_chegou', id: a.c.id, para: a.e, demorou: t - a.e.t }); }
      else if (a.fase === 'atende' && (a.tf -= dt) <= 0){ a.fase = 'leva'; fila.poe({ tipo: 'socorro_levou', id: a.c.id, para: a.e }); if (a.e.libera) for (const id of a.e.libera) transito.libera(id); let m = null, b = 1e9; for (const v of mapa.vias) if (v.para.portal){ const g = mapa.rota(a.c.via, a.c.s, v, v.len - 3); if (g && g.tempo < b){ b = g.tempo; m = v; } } transito.destino(a.c.id, m, m.len - 3); }
      else if (a.fase === 'leva' && a.c.chegou){ transito.remove(a.c.id); l.splice(i, 1); } } }
  return { chama, passo, fila, est, equipes: l };
}
