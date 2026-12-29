// Loja: horário, estoque, fila, sacola, caixa e furto. Sem DOM. Preço sempre de `criaPrecos` (dinheiro.js): etiqueta, caixa e celular dão o mesmo número.
// Quem trabalha na loja desconfia do que a pessoa FAZ (esconder, rondar, correr, rosto coberto, arma), nunca de como ela é. Nenhuma linha daqui recebe a aparência de ninguém.
// Movimento, chance de alguém ver e tempo de reação são ESTIMADOS.
import { criaSorte, lim } from './base.js?v=72';
import { reais, escreve } from './dinheiro.js?v=72';
import { clareza } from './denuncia.js?v=72';

// abre, fecha (hora corrida; 24 é meia-noite), fecha no domingo, caixas, tem alarme na porta, segurança, clientes no pico, quantas unidades por prateleira
export const TIPOS = {
  padaria:    { abre: 5.5, fecha: 22, domingo: [6, 20], caixas: 2, alarme: 0, seguranca: 0, pico: [[7.5, 1], [10, .4], [12.5, .5], [18, .95]], gente: 16, cabe: 24 },
  mercadinho: { abre: 7, fecha: 22, domingo: [8, 18], caixas: 2, alarme: 0, seguranca: 0, pico: [[9, .4], [12, .5], [18.5, 1]], gente: 14, cabe: 18 },
  roupa:      { abre: 10, fecha: 20, domingo: null, caixas: 1, alarme: .92, seguranca: .5, pico: [[13, .7], [17, 1]], gente: 8, cabe: 10, provador: 3 },
  farmacia:   { abre: 7, fecha: 23, domingo: [8, 21], caixas: 2, alarme: .85, seguranca: .3, pico: [[9, .5], [13, .5], [18.5, 1]], gente: 8, cabe: 14, balcao: true },
  lanchonete: { abre: 8, fecha: 23.5, domingo: [10, 22], caixas: 2, alarme: 0, seguranca: 0, pico: [[12.6, 1], [16, .3], [20, .8]], gente: 18, cabe: 30 } };
export const FORNADAS = [6, 7, 11, 17], ALMOCO = [11.6, 13.9];
const HISTORIA = 14;     // dias em que quem viu ainda lembra
export function movimento(tipo, h, dia){ const T = TIPOS[tipo]; let m = .12; for (const [c, k] of T.pico) m = Math.max(m, k * Math.exp(-((h - c) ** 2) / 1.6)); return T.gente * m * (dia === 6 ? 1.15 : dia === 0 ? .7 : 1); }
export function aberta(tipo, h, dia){ const T = TIPOS[tipo], d = dia === 0 ? T.domingo : [T.abre, T.fecha]; return !!d && h >= d[0] && h < d[1]; }

// planta: { porta: {x,z}, caixa: {x,z}, cameras: [{x,z,ux,uz,alcance,abre}], cega(ax,az,bx,bz) }. Vem dos Interiores; sem ela a loja usa uma sala de 8 por 10 m
const SALA = { porta: { x: 0, z: 0 }, caixa: { x: 2.5, z: 1.8 }, cameras: [{ x: -4, z: 0, ux: .5, uz: .87 }] };
export function criaLoja({ id, tipo, bairro, nivel = 0, precos, semente = 1, planta = SALA, base = { x: 0, z: 0 } } = {}){
  const T = TIPOS[tipo]; if (!T) throw new Error('loja desconhecida: ' + tipo); const r = criaSorte(semente), L = { id, tipo, bairro, nivel }, itens = precos.da(tipo).map((x) => x.id ?? x), est = {}, fila = [], eventos = [], sac = new Map(), memoria = new Map(), atend = { t: 0 };
  const tag = new Set(itens.filter((i) => T.alarme && precos.preco(i, L) >= (tipo === 'roupa' ? 0 : 18))), temSeg = r() < T.seguranca; let dia = -1, hora = 12, quente = -9, gaveta = 0, prox = 1;
  const poe = (e) => { if (eventos.length < 200) eventos.push({ loja: id, ...e }); }, cheio = (i) => Math.max(3, Math.round(T.cabe * (.6 + (precos.preco(i, L) < 15 ? .8 : .2)))), quem = (a) => { let s = sac.get(a); if (!s) sac.set(a, s = { itens: [], escondidos: [], suspeita: 0, dentro: 0, visto: false, aborda: null }); return s; };
  const val = (i) => typeof i === 'string' ? precos.preco(i, L) : i.preco, idDe = (i) => typeof i === 'string' ? i : i.id;      // item solto é o id; item pesado é { id, g, n, preco }
  const nomeado = (a, h) => { const m = memoria.get(a); return m && m.ate > h ? m : null; };
  function repoe(tudo){ for (const i of itens) est[i] = tudo ? cheio(i) : Math.min(cheio(i), (est[i] || 0) + Math.ceil(cheio(i) / 3)); } repoe(true);
  const O = {
    ficha: L, itens, estoque: est, eventos, temSeguranca: temSeg, get gaveta(){ return gaveta; }, get fila(){ return fila.length; }, get quente(){ return hora - quente >= 0 && hora - quente < 1; },
    aberta: (h = hora, d = dia) => aberta(tipo, h, d), etiqueta: (i) => ({ ...precos.mostra(i, L), tem: est[i] > 0, texto: est[i] > 0 ? escreve(precos.preco(i, L)) : 'acabou' }),
    // relógio: minutos de jogo desde a última chamada. Vende, repõe, assa pão e anda a fila
    passo(min, h, d){ const novo = d !== dia; if (novo){ dia = d; repoe(true); gaveta = 120 + r() * 80; } const antes = novo ? h : hora; hora = h; if (novo && tipo === 'padaria') quente = Math.max(-9, ...FORNADAS.filter((f) => f <= h)); if (!O.aberta()){ fila.length = 0; return; } const m = movimento(tipo, h, d);
      const vendas = m * min / 60 * 3; let n = Math.floor(vendas) + (r() < vendas % 1 ? 1 : 0); while (n-- > 0){ const i = r.um(itens); if (est[i] > 0){ est[i]--; if (r() < .18) gaveta += precos.preco(i, L); } } if (Math.floor(h) !== Math.floor(antes) && Math.floor(h) % 3 === 0) repoe(false);
      if (tipo === 'padaria') for (const f of FORNADAS) if (antes < f && h >= f){ quente = f; for (const i of itens) if (/^pao/.test(i)) est[i] = cheio(i); poe({ tipo: 'fornada', x: base.x, z: base.z }); }
      let chega = m * min / 60 * 7; while (chega > 0){ if (r() < chega && fila.length < 14) fila.push({ id: 'c' + prox++, seg: r.entre(35, 95) }); chega--; } atend.t += min * 60 * T.caixas; while (fila.length && fila[0].seg <= atend.t && !fila[0].jogador){ atend.t -= fila[0].seg; fila.shift(); } if (!fila.length || fila[0].jogador) atend.t = Math.min(atend.t, 60); },
    entraNaFila(a){ if (!fila.some((f) => f.id === a)) fila.push({ id: a, seg: 40, jogador: true }); return fila.findIndex((f) => f.id === a); }, saiDaFila(a){ const i = fila.findIndex((f) => f.id === a); if (i >= 0) fila.splice(i, 1); }, posicao: (a) => fila.findIndex((f) => f.id === a),
    pega(a, i){ if (!(est[i] > 0)) return { ok: false, motivo: 'acabou' }; if (T.balcao && /_ref$|_gen$/.test(i)) return { ok: false, motivo: 'peca_no_balcao' }; est[i]--; quem(a).itens.push(i); return { ok: true, preco: precos.preco(i, L) }; },
    pede(a, i){ if (!(est[i] > 0)) return { ok: false, motivo: 'acabou' }; est[i]--; const s = quem(a); s.itens.push(i); s.pediu = true; return { ok: true, preco: precos.preco(i, L) }; },
    // vendido a quilo: n unidades somando g gramas. O preço sai do quilo da etiqueta, arredondado no centavo
    pesa(a, i, n, g){ if (!(est[i] > 0)) return { ok: false, motivo: 'acabou' }; est[i] = Math.max(0, est[i] - g / 1000); const l = { id: i, n, g: Math.round(g), preco: Math.max(.01, Math.round(precos.preco(i, L) * g / 10) / 100) }; quem(a).itens.push(l); return { ok: true, linha: l, preco: l.preco }; },
    devolve(a, i){ const s = quem(a), k = s.itens.findIndex((q) => q === i || idDe(q) === i), e = s.escondidos.indexOf(i), l = s.itens[k]; if (k >= 0) s.itens.splice(k, 1); else if (e >= 0) s.escondidos.splice(e, 1); else return false; if (l && l.g) est[l.id] += l.g / 1000; else est[idDe(i)]++; return true; },
    sacola: (a) => { const s = quem(a); return { itens: [...s.itens], escondidos: s.escondidos.length, total: reais(s.itens.reduce((q, i) => q + Math.round(val(i) * 100), 0)) }; },
    provador(a){ const s = quem(a); if (!T.provador) return { ok: false, motivo: 'nao_tem' }; if (s.itens.length > T.provador) return { ok: false, motivo: 'pecas_demais', max: T.provador }; return { ok: true, pecas: [...s.itens] }; },
    paga(a, conta, meio, { valor } = {}){ const s = quem(a), v = valor ?? O.sacola(a).total; if (!s.itens.length) return { ok: false, motivo: 'sacola_vazia' }; const p = O.posicao(a); if (p > 0) return { ok: false, motivo: 'fila', frente: p }; const q = conta.paga(v, meio, { o: 'compra', hora }); if (!q.ok) return { ...q, total: v }; if ((q.meio || meio) === 'vivo') gaveta += v; const levou = s.itens.splice(0); s.pagos = (s.pagos || []).concat(levou); O.saiDaFila(a); poe({ tipo: 'venda', quem: a, valor: v }); return { ok: true, total: v, levou, meio: q.meio || meio }; },

    // ---------- furto. Guardar sem pagar ainda não é crime: vira crime ao sair pela porta
    // j: { x, z, luz, coberto } na sala. gente: [{ id, x, z, ux, uz, papel:'funcionario'|'seguranca'|'cliente', visao, crianca, desacordado }]
    esconde(a, i, j = { x: 0, z: 5 }, gente = []){ const s = quem(a); let k = s.itens.indexOf(i); if (k < 0){ const q = O.pega(a, i); if (!q.ok) return q; k = s.itens.length - 1; } s.itens.splice(k, 1); s.escondidos.push(i); const por = [], v = precos.preco(i, L);
      for (const p of gente){ if (p.id === a || p.crianca || p.desacordado || (planta.cega && planta.cega(p.x, p.z, j.x, j.z))) continue; const d = Math.hypot(p.x - j.x, p.z - j.z), an = p.ux === undefined ? .8 : Math.acos(lim(((j.x - p.x) * p.ux + (j.z - p.z) * p.uz) / (d || 1), -1, 1)), c = clareza({ d, luz: j.luz ?? 1, visao: p.visao ?? 1, angulo: an, seg: 1.5, alcance: 14 }); if (r() < c * (p.papel === 'cliente' ? .35 : p.papel === 'seguranca' ? .95 : .7) * (nomeado(a, dia * 24 + hora) ? 1.3 : 1)) por.push(p); }
      const cam = planta.cameras.find((q) => { const dx = j.x - q.x, dz = j.z - q.z, d = Math.hypot(dx, dz); return d < (q.alcance || 9) && (dx * q.ux + dz * q.uz) / (d || 1) > Math.cos(q.abre || .8) && !(planta.cega && planta.cega(q.x, q.z, j.x, j.z)); }); if (cam) s.gravado = true; const monitor = !!cam && temSeg && r() < .3;
      const func = por.find((p) => p.papel !== 'cliente'), cli = por.find((p) => p.papel === 'cliente'); s.suspeita += func || monitor ? 1 : cli ? .35 : cam ? .1 : 0; if (func || monitor){ s.visto = true; s.quemViu = func ? func.id : 'monitor'; } else if (cli && r() < .4){ s.visto = true; s.quemViu = cli.id; poe({ tipo: 'cliente_avisa', quem: cli.id }); }
      return { ok: true, visto: s.visto, por: por.map((p) => p.id), camera: !!cam, valor: v }; },
    // o que a pessoa faz lá dentro, por segundo. Só comportamento
    observa(a, dt, { correndo = false, coberto = false, arma = false, agachado = false, parado = false, crianca = false } = {}){ const s = quem(a); s.dentro += dt; if (arma && !s.panico){ s.panico = true; poe({ tipo: 'crime', crimeTipo: 'arma_a_mostra', autor: a, x: base.x, z: base.z, barulho: 0 }); }
      s.suspeita = lim(s.suspeita + dt * ((correndo ? .06 : 0) + (coberto ? .02 : 0) + (agachado ? .04 : 0) + (s.dentro > 420 && !s.itens.length && !parado ? .004 : 0) - .003), 0, 3); const m = nomeado(a, dia * 24 + hora); if (m && m.barrado && !s.barrou){ s.barrou = true; poe({ tipo: 'fala', fala: 'nao_entra_mais', quem: a }); }
      if (!s.aborda && s.suspeita >= 1){ s.aborda = { t: s.visto ? 4 : 9, tipo: s.visto && s.escondidos.length ? 'viu' : 'ajuda' }; } if (s.aborda && !s.aborda.feito && (s.aborda.t -= dt) <= 0){ s.aborda.feito = true; poe({ tipo: 'aborda', fala: s.aborda.tipo === 'viu' ? 'vai_pagar' : 'posso_ajudar', quem: a, por: temSeg ? 'seguranca' : 'funcionario' }); } return s.suspeita; },
    // resposta à abordagem: 'paga', 'devolve' ou 'ignora'
    responde(a, como, conta, meio){ const s = quem(a); if (como === 'paga'){ s.itens.push(...s.escondidos.splice(0)); O.saiDaFila(a); const q = O.paga(a, conta, meio); if (q.ok){ s.suspeita = .3; s.visto = false; s.aborda = null; } return q; } if (como === 'devolve'){ for (const i of [...s.escondidos, ...s.itens]) O.devolve(a, i); s.suspeita = .5; s.visto = false; s.aborda = null; lembra(a, false); return { ok: true, saiu: 'sem_policia' }; } return { ok: true }; },
    // passou pela porta. Quem saiu sem pagar comete furto; a loja só chama a polícia se percebeu
    sai(a, { correndo = false } = {}){ const s = quem(a), leva = [...s.itens, ...s.escondidos], valor = reais(leva.reduce((q, i) => q + Math.round(val(i) * 100), 0)); sac.delete(a); O.saiDaFila(a); if (!leva.length) return { furto: false, itens: [] };
      const apita = leva.some((i) => tag.has(idDe(i))) && r() < T.alarme, aVista = s.itens.length > 0 && r() < .8, percebeu = apita || s.visto || aVista; if (apita) poe({ tipo: 'alarme', x: base.x + planta.porta.x, z: base.z + planta.porta.z, barulho: 25 });
      poe({ tipo: 'crime', crimeTipo: 'furto_loja', autor: a, x: base.x + planta.porta.x, z: base.z + planta.porta.z, barulho: apita ? 25 : 0, percebeu, valor, gravado: !!s.gravado }); const atras = percebeu && temSeg; if (atras) poe({ tipo: 'segue', quem: a, ate: 40, fala: 'volta_aqui', encosta: false }); if (percebeu) lembra(a, true); else if (s.gravado) poe({ tipo: 'confere_gravacao', quem: a, em: Math.round(r.entre(180, 900)) }); poe({ tipo: 'falta_no_estoque', itens: leva.length });
      return { furto: true, percebeu, alarme: apita, seguem: atras, itens: leva, valor }; },
    // conferiram a gravação depois: passam a reconhecer
    confere(a){ lembra(a, true); return true; }, lembra: (a) => nomeado(a, dia * 24 + hora),
    // assalto ao caixa. Com criança na loja não existe. Quase tudo é Pix e cartão: a gaveta tem pouco
    assalta(a, gente = []){ if (gente.some((p) => p.crianca)) return { ok: false, motivo: 'crianca' }; if (!O.aberta()) return { ok: false, motivo: 'fechada' }; const v = Math.floor(gaveta * r.entre(.6, 1)); gaveta -= v; lembra(a, true); poe({ tipo: 'crime', crimeTipo: 'roubo', autor: a, x: base.x + planta.caixa.x, z: base.z + planta.caixa.z, barulho: 6, percebeu: true, arma: true, valor: v }); poe({ tipo: 'botao_panico', em: Math.round(r.entre(4, 25)), x: base.x, z: base.z }); return { ok: true, vivo: v }; },
    le(){ return eventos.splice(0); }, salva: () => ({ est: { ...est }, dia, gaveta, memoria: [...memoria] }), abre(d){ Object.assign(est, d.est); dia = d.dia; gaveta = d.gaveta; memoria.clear(); for (const [k, v] of d.memoria) memoria.set(k, v); } };
  function lembra(a, grave){ const m = memoria.get(a) || { vezes: 0 }; m.vezes += grave ? 1 : .3; m.ate = dia * 24 + hora + HISTORIA * 24 * Math.min(4, m.vezes); m.barrado = m.vezes >= 1; memoria.set(a, m); }
  return O; }
