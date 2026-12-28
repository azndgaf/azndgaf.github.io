// Dinheiro: carteira, conta, Pix, cartão, contas a pagar, trabalho, saque, propina, compra e venda de carro.
// Módulo puro. Tudo por dentro é CENTAVO INTEIRO, para nunca sumir nem nascer dinheiro por arredondamento; por fora entra e sai em reais.
// Só dinheiro do jogo. Nada aqui compra com dinheiro de verdade, sorteia caixa nem imita cassino.
import { criaSorte, lim } from './base.js?v=65';

export const cent = (v) => Math.round(v * 100), reais = (c) => c / 100;
export const escreve = (v) => { const c = Math.abs(cent(v)), i = String(Math.floor(c / 100)).replace(/\B(?=(\d{3})+$)/g, '.'); return `${v < 0 ? '-' : ''}R$ ${i},${String(c % 100).padStart(2, '0')}`; };

// ---------- preço: uma tabela só. Etiqueta, cardápio, caixa, conversa e celular chamam preco() e recebem o mesmo número.
// bairro: de 0 (mais barato da faixa) a 1 (mais caro). Estimado.
export const BAIRRO = { Grajaú: .1, periferia: .18, 'Zona Leste': .3, Mooca: .45, centro: .5, Augusta: .62, Paulista: .75, Pinheiros: .88, Jardins: .97 };
export function criaPrecos(tabela, { atual } = {}){
  const I = new Map(); for (const x of tabela.itens){ if (!x.fonte || !x.data || !(x.preco > 0) || !(x.faixa[0] <= x.preco && x.preco <= x.faixa[1])) throw new Error('preço sem fonte, sem data ou fora da faixa: ' + x.id); I.set(x.id, x); }
  const h = (s) => { let n = 7; for (const c of s) n = Math.imul(n, 31) + c.charCodeAt(0) | 0; return n >>> 0; };
  // loja: { id, bairro, nivel (-1 popular, 0, 1 cara) }. Mesmo item na mesma loja dá sempre o mesmo preço.
  function preco(id, loja = {}){ const x = I.get(id); if (!x) throw new Error('item sem preço: ' + id); const [a, b] = x.faixa; if (a === b) return x.preco; if (!loja.id && !loja.bairro) return x.preco;
    const q = lim((BAIRRO[loja.bairro] ?? .5) + (loja.nivel || 0) * .15 + ((h(id + '|' + (loja.id || '')) % 1000) / 1000 - .5) * .16, 0, 1), v = q < .5 ? a + (x.preco - a) * q * 2 : x.preco + (b - x.preco) * (q - .5) * 2;
    const c = Math.round(v * 100); if (x.unidade === 'litro') return lim(c, cent(a), cent(b)) / 100; const fim = v < 20 ? Math.round(c / 10) * 10 : v < 300 ? Math.round((c - 90) / 100) * 100 + 90 : Math.round(c / 100) * 100; return lim(fim, cent(a), cent(b)) / 100; }
  return { preco, item: (id) => I.get(id), da: (tipo) => tabela.itens.filter((x) => x.loja_tipo.includes(tipo)).map((x) => x.id), renda: tabela.renda, ids: [...I.keys()],
    // o que pode ir para a tela: sem `base` nem fonte, que citam produto real
    mostra(id, loja){ const x = I.get(id); return { id, nome: x.nome, marca: x.marca, unidade: x.unidade, preco: preco(id, loja), texto: escreve(preco(id, loja)) }; } }; }

// ---------- a conta de uma pessoa
const JURO_CARTAO = .14, JURO_ATRASO = .02;      // ao mês no rotativo e por dia de atraso em conta comum. ESTIMADO
export const PIX_NOITE = 1000;                    // das 20h às 6h
export function criaConta({ vivo = 0, conta = 0, limite = 0, dia = 1 } = {}){
  const S = { vivo: cent(vivo), conta: cent(conta), limite: cent(limite), fatura: 0, vencida: 0, dia, contas: [], extrato: [], pixNoite: 0, prox: 1, nome: 0 }; const ev = [];
  const anota = (v, meio, o) => { S.extrato.push({ dia: S.dia, v, meio, o }); if (S.extrato.length > 200) S.extrato.shift(); };
  const T = {
    get vivo(){ return S.vivo / 100; }, get conta(){ return S.conta / 100; }, get fatura(){ return (S.fatura + S.vencida) / 100; }, get total(){ return (S.vivo + S.conta - S.fatura - S.vencida - S.contas.reduce((a, c) => a + c.v, 0)) / 100; }, get dia(){ return S.dia; }, get contas(){ return S.contas.map((c) => ({ ...c, v: c.v / 100 })); }, get extrato(){ return S.extrato.map((e) => ({ ...e, v: e.v / 100 })); }, get sujo(){ return S.nome > 0; }, limiteLivre: () => Math.max(0, S.limite - S.fatura - S.vencida) / 100,
    recebe(v, meio = 'conta', o = ''){ const c = cent(v); if (!(c > 0)) return false; S[meio === 'vivo' ? 'vivo' : 'conta'] += c; anota(c, meio, o); return true; },
    // meio: 'vivo', 'pix', 'debito', 'credito'. Sem meio, tenta aproximar o débito, depois crédito, depois dinheiro
    pode(v, meio, hora = 12){ const c = cent(v); if (meio === 'vivo') return S.vivo >= c ? 'ok' : 'falta_dinheiro'; if (meio === 'credito') return S.nome ? 'nome_sujo' : S.limite - S.fatura - S.vencida >= c ? 'ok' : 'sem_limite'; if (S.conta < c) return 'sem_saldo'; if (meio === 'pix' && (hora >= 20 || hora < 6) && S.pixNoite + c > PIX_NOITE * 100) return 'limite_noturno'; return 'ok'; },
    paga(v, meio, { o = '', hora = 12 } = {}){ const c = cent(v); if (!(c >= 0)) return { ok: false, motivo: 'valor' }; if (!meio) meio = ['debito', 'credito', 'vivo'].find((m) => T.pode(v, m, hora) === 'ok') || 'debito'; const p = T.pode(v, meio, hora); if (p !== 'ok') return { ok: false, motivo: p, meio };
      if (meio === 'vivo') S.vivo -= c; else if (meio === 'credito') S.fatura += c; else { S.conta -= c; if (meio === 'pix' && (hora >= 20 || hora < 6)) S.pixNoite += c; } anota(-c, meio, o); return { ok: true, meio, valor: c / 100, som: meio === 'pix' ? 'pix' : meio === 'vivo' ? 'gaveta' : 'maquininha' }; },
    saca(v){ const c = Math.floor(cent(v) / 1000) * 1000; if (!c || S.conta < c) return { ok: false, motivo: c ? 'sem_saldo' : 'minimo_10' }; S.conta -= c; S.vivo += c; anota(c, 'saque', ''); return { ok: true, valor: c / 100 }; },
    deposita(v){ const c = Math.min(cent(v), S.vivo); if (c <= 0) return 0; S.vivo -= c; S.conta += c; anota(c, 'deposito', ''); return c / 100; },
    // conta a pagar: aluguel, multa, advogado, parcela. repete: de quantos em quantos dias volta
    deve(o, v, { em = 10, repete = 0, juro = true } = {}){ const c = { id: S.prox++, o, v: cent(v), base: cent(v), vence: S.dia + em, repete, juro, atraso: 0 }; S.contas.push(c); return c.id; },
    quita(id, meio, hora){ const k = S.contas.findIndex((c) => c.id === id); if (k < 0) return { ok: false, motivo: 'nao_existe' }; const c = S.contas[k], r = T.paga(c.v / 100, meio, { o: c.o, hora }); if (r.ok){ S.contas.splice(k, 1); if (c.repete) S.contas.push({ ...c, id: S.prox++, v: c.base, vence: c.vence + c.repete, atraso: 0 }); if (!S.contas.some((q) => q.atraso > 15) && !S.vencida) S.nome = 0; } return r; },
    cancela(o){ S.contas = S.contas.filter((c) => c.o !== o); },
    // vira o dia. auto: paga o que vence se houver saldo. A fatura fecha a cada 30 dias
    passaDia({ auto = true } = {}){ S.dia++; S.pixNoite = 0; if (S.dia % 30 === 0){ if (S.vencida) S.vencida = Math.round(S.vencida * (1 + JURO_CARTAO)); S.vencida += S.fatura; S.fatura = 0; const p = Math.min(S.conta, S.vencida); if (auto && p > 0){ S.conta -= p; S.vencida -= p; anota(-p, 'fatura', 'cartão'); } if (S.vencida){ S.nome = 1; ev.push({ tipo: 'fatura_atrasada', valor: S.vencida / 100 }); } }
      for (const c of [...S.contas]){ if (S.dia < c.vence) continue; if (auto && S.conta >= c.v){ T.quita(c.id, 'debito'); continue; } c.atraso++; if (c.juro) c.v += Math.round(c.base * JURO_ATRASO); if (c.atraso === 1) ev.push({ tipo: 'conta_atrasada', o: c.o, valor: c.v / 100 }); if (c.atraso === 16){ S.nome = 1; ev.push({ tipo: 'nome_sujo', o: c.o }); } if (c.o === 'aluguel' && c.atraso === 45) ev.push({ tipo: 'despejo' }); } const l = ev.splice(0); return l; },
    // perdas. Conta e Pix não se levam na mão: ladrão e polícia só alcançam o dinheiro vivo
    roubado(fracao = 1){ const c = Math.round(S.vivo * lim(fracao, 0, 1)); S.vivo -= c; if (c) anota(-c, 'roubo', ''); return c / 100; },
    preso({ multa = 0, perdeDinheiro = 0 }){ const levou = T.roubado(perdeDinheiro); if (multa > 0) T.deve('multa_judicial', multa, { em: 10 }); return { levou, multa }; },
    // hospital público não cobra; particular manda a conta
    hospital({ particular = false, gravidade = .5 } = {}){ if (!particular) return { custo: 0, horas: Math.round(4 + gravidade * 20) }; const v = Math.round((900 + gravidade * 9000) / 50) * 50; T.deve('hospital', v, { em: 15 }); return { custo: v, horas: Math.round(1 + gravidade * 8) }; },
    salva: () => JSON.parse(JSON.stringify(S)), abre(d){ Object.assign(S, JSON.parse(JSON.stringify(d))); } };
  return T; }

// ---------- trabalho. O dia do jogo dura 48 minutos: 1 h de jogo são 2 minutos de verdade.
// O preço não muda por causa disso. Quem acelera é o serviço: 1 hora de jogo trabalhada (2 min de verdade) paga RITMO horas reais daquele trabalho.
export const RITMO = 8, MIN_POR_HORA = 2;
export const TRABALHOS = { entrega: { renda: 'entregador_hora', dura: 1, cada: 9.75, nome: 'pedidos', custo: 'já descontado' }, corrida: { renda: 'motorista_hora', dura: 1, cada: 23, nome: 'corridas' }, bico: { renda: 'piso_paulista_mes', dura: 2, cada: 8.52, nome: 'horas' } };
export function rendaHora(tipo, precos){ const q = precos.renda[TRABALHOS[tipo].renda]; return tipo === 'bico' ? q.valor / 220 : q.valor; }
// feito: de 0 a 1, como o jogador entregou (tempo, comida inteira). Gorjeta só para serviço bem-feito
export function trabalha(conta, tipo, precos, { horas, feito = 1, r = criaSorte(1), chuva = 0 } = {}){ const W = TRABALHOS[tipo], h = horas ?? W.dura, base = rendaHora(tipo, precos) * h * RITMO * (.55 + .45 * lim(feito, 0, 1)) * r.entre(.88, 1.12) * (1 + chuva * .25), gorjeta = feito > .85 && r() < .25 ? r.entre(3, 12) : 0, v = Math.round((base + gorjeta) * 100) / 100; conta.recebe(v, 'conta', tipo); return { valor: v, quantos: Math.max(1, Math.round(base / W.cada)), unidade: W.nome, gorjeta, minutos: h * MIN_POR_HORA }; }

// ---------- o que cada um leva no bolso. Muita gente não leva dinheiro vivo. ESTIMADO.
// Lê só ofício, idade e hora, nunca rosto, roupa ou bairro.
export function bolso(p, { hora = 15, r } = {}){ if (p.crianca) return { vivo: 0, celular: 0, nada: true }; r = r || criaSorte((p.f ? p.f.semente : p.semente) * 5 + 9); const of = (p.f || p).oficio, idoso = p.idoso || (p.f || p).idoso, sem = of === 'ambulante' ? .02 : idoso ? .15 : of === 'garcom' || of === 'entregador' ? .3 : .52, vivo = r() < sem ? 0 : Math.min(600, Math.exp(r.entre(0, 1) + r.entre(0, 1) + r.entre(0, 1) + 1.6) * (of === 'ambulante' ? 2.6 * lim((hora - 8) / 8, .2, 1.2) : idoso ? 1.5 : 1)); const cel = (p.celular ?? (p.f || p).celular) === false ? 0 : Math.round(r.peso([[r.entre(60, 180), .55], [r.entre(180, 420), .35], [r.entre(420, 900), .1]]) / 10) * 10; return { vivo: Math.round(vivo), celular: cel }; }

// propina: quase sempre dá errado. Nunca é garantida e aumenta a pena
export function propina(conta, valor, { nivel = 1, honesto = .7, r = criaSorte(1) } = {}){ if (nivel >= 3) return { ok: false, motivo: 'nivel_alto', pena: 1.4 }; if (conta.pode(valor, 'vivo') !== 'ok') return { ok: false, motivo: 'so_dinheiro_vivo', pena: 1 }; if (r() < honesto) return { ok: false, motivo: 'recusou', pena: 1.5 }; const pede = 400 * nivel; if (valor < pede) return { ok: false, motivo: 'pouco', pede, pena: 1 }; conta.paga(valor, 'vivo', { o: 'propina' }); return { ok: true }; }

// ---------- carro: preço da tabela quando existe, senão a estimativa de roubo.js
export function precoCarro(c, estado = 1, precos, estima){ const id = 'carro:' + (c.modelo || c.id), x = precos && precos.item(id), cheio = x ? x.preco : estima(c, 1); return Math.round(cheio * (.35 + .65 * lim(estado, 0, 1)) / 50) * 50; }
// CarrosOnline: anúncio de carro próprio. Carro tomado não anuncia
export function anuncia(c, { dono = 'proprio', estado = 1, precos, estima, r = criaSorte(1) }){ if (dono !== 'proprio') return { ok: false, motivo: 'sem_documento' }; const v = precoCarro(c, estado, precos, estima); return { ok: true, pede: Math.round(v * 1.08 / 100) * 100, justo: v, diasAteVender: r.int(1, 6) }; }
// pechincha: quem vende tem um mínimo que não conta. Oferta ofensiva encerra a conversa
export function criaPechincha(pede, { justo = pede, pressa = .5, r = criaSorte(1) } = {}){ const min = Math.round(justo * (1 - .04 - pressa * .12 - r() * .03) / 50) * 50; let agora = pede, voltas = 0, fim = false; return { get pede(){ return agora; }, oferta(v){ if (fim) return { r: 'acabou' }; if (v >= agora || v >= min && voltas > 1){ fim = true; return { r: 'fechou', valor: Math.min(v, agora) }; } if (v < min * .7){ fim = true; return { r: 'ofendeu' }; } voltas++; const novo = Math.max(min, Math.round((agora - (agora - Math.max(v, min)) * .45) / 50) * 50); if (voltas > 4){ fim = true; return { r: 'desistiu' }; } agora = novo; return { r: 'contraproposta', pede: agora }; } }; }

// ---------- negócio próprio: o bar. Conta do mês com preço de tabela; movimento, margem e custo fixo são ESTIMADOS
export const BAR = { capital: 60000, m2: 60, clientes: 88, cmv: .4, imposto: .07, gente: 3, encargos: 1.7, outros: 190 };
export function criaBar({ precos, loja = { id: 'bar', bairro: 'Augusta' }, sorte = criaSorte(1) }){ const aluguelDia = precos.preco('aluguel_ponto_m2', loja) * BAR.m2 / 30, folhaDia = precos.renda.piso_paulista_mes.valor * BAR.encargos * BAR.gente / 30; let fama = 1; return { capital: BAR.capital, get fama(){ return fama; }, aluguelDia, folhaDia,
    ticket: () => precos.preco('cerveja_rua', loja) * 1.6 + precos.preco('prato_feito', loja) * .45,
    dia({ semana = 3, chuva = 0, presente = true, assaltado = false } = {}){ const mov = [.75, .55, .7, .85, 1.05, 1.5, 1.6][semana], n = Math.round(BAR.clientes * mov * (1 - chuva * .3) * fama * (presente ? 1 : .8) * sorte.entre(.8, 1.2)), entra = n * this.ticket(), sobra = entra * (1 - BAR.cmv - BAR.imposto) - aluguelDia - folhaDia - BAR.outros - (presente ? 0 : entra * .04); fama = lim(fama + (presente ? .006 : -.012), .6, 1.35); const perda = assaltado ? entra * .5 : 0; return { clientes: n, entra: Math.round(entra * 100) / 100, sobra: Math.round((sobra - perda) * 100) / 100 }; } }; }
