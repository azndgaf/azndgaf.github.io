// mecanica.js: a parte do carro que sofre por dentro. Módulo puro: sem Three.js, sem DOM, sem alocar por quadro.
// Eixos DO JOGO: +x frente, +y cima, +z direita. Rodas: 0 frente esquerda, 1 frente direita, 2 trás esquerda, 3 trás direita.
//   const m = criaMecanica({ xF, xR, len, larg, alt, massa, notas });      notas: de resistencia.js (quanto este carro aguenta)
//   m.bate({ x, y, z, dx, dy, dz, dv, fundo?, larg?, vt?, roda?, energia? });   dv em m/s; d = para onde a chapa foi empurrada; energia em joules, se a física souber
//   m.passo(dt, { v, rpm, pedal, freio, capotado, chuva });
//   m.est      cada peça de 1 (inteira) a 0        m.efeito   o que a física aplica (campo/fisica/sintomas.js)
//   m.sintoma  o que o som toca, de 0 a 1 (campo/som/NOMES.md)        m.luzes()   as luzes do painel, na ordem em que acendem
// A regra: a pancada é ENERGIA. A estrutura gasta força vezes distância até chegar em cada peça; só o que sobra chega nela, e cada peça tem a sua vida.
// Nada se conserta sozinho, e quase nada para na hora: vaza, esquenta, falha e só depois morre.
const lim = (x, a, b) => x < a ? a : x > b ? b : x, sm = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };

// quanto a chapa entra (m) para uma pancada de dv m/s: abaixo de uns 8 km/h o para-choque devolve; a 50 km/h num muro a frente encurta meio metro
import { I, incendioNovo, passaFogo, apagou, fase, extintor } from './incendio.js?v=72';
export function esmaga(dv, { frente = 1, lado = 0, larg = 1.4 } = {}){ const fino = 1 + .45 * sm(.9, .25, larg); return lim(lado ? (dv - 1.6) / 27 : (dv - 2.2) / (frente ? 23.4 : 22), 0, .85) * fino; }

// NOTAS DE CADA CARRO, de campo/carros/catalogo/carros.json (pedido 3d). 1 = carro médio de 2010; maior aguenta mais. Escolha de jogo, não medida de fábrica
const reta = (x, P) => { if (x <= P[0][0]) return P[0][1]; for (let i = 1; i < P.length; i++) if (x <= P[i][0]){ const [a, b] = P[i - 1], [c, d] = P[i]; return b + (d - b) * (x - a) / (c - a); } return P[P.length - 1][1]; };
export function notasDe(c = {}){ const k = (c.carroceria || '').toLowerCase(), m = (c.motor || '').toLowerCase(), ano = c.ano || 2014, chassi = /chassi|caminhão|jipe/.test(k), litros = parseFloat(m) || 1.3, eletrico = /elétrico/.test(m) && !/híbrido/.test(m), solo = c.medidas_mm && c.medidas_mm.altura_solo || 140, r = (x) => Math.round(x * 100) / 100;
  // frente: quanto a estrutura gasta de energia antes de a pancada chegar na mecânica. Carro novo dobra para salvar a cabine; popular de 90 quase não segura
  const frente = reta(ano, [[1974, .92], [1985, .86], [1993, .78], [2001, .86], [2008, .96], [2014, 1.06], [2020, 1.20], [2026, 1.28]]) * (chassi ? 1.55 : /picape/.test(k) ? 1.18 : /suv/.test(k) ? 1.12 : /van|furgão|cabine avançada/.test(k) ? .84 : /sedã|cupê/.test(k) ? 1.07 : /mínimo|subcompacto/.test(k) ? .90 : 1);
  // lataria: quanto resiste a amassar. Chapa grossa de antigamente e picape de chassi amassam pouco
  const lataria = reta(ano, [[1974, 1.28], [1985, 1.14], [1993, .98], [2005, .90], [2015, .90], [2026, .94]]) * (chassi ? 1.40 : /picape|suv/.test(k) ? 1.08 : 1);
  // mecânica: motor grande e simples aguenta mais; turbo pequeno e eletrônica, menos
  const mecanica = (eletrico ? 1.25 : (litros / 1.3) ** .34) * (/diesel/.test(m) ? 1.22 : 1) * (/a ar|carburad/.test(m) ? 1.08 : 1) * (/turbo/.test(m) && !/diesel/.test(m) ? .92 : 1) * (/híbrido/.test(m) ? .95 : 1) * (chassi ? 1.15 : 1) * (/longitudinal/.test(m) ? 1.04 : 1);
  return { lataria: r(lataria), frente: r(frente), mecanica: r(mecanica), vidro: r(reta(ano, [[1974, .92], [2000, .97], [2026, 1.05]]) * (chassi ? 1.1 : 1)), baixo: r(Math.min(1.8, solo / 145)), ano, motorAtras: /(boxer|traseiro)/.test(m), cilindros: /(\d) cil/.test(m) ? +m.match(/(\d) cil/)[1] : eletrico ? 0 : 4, aAr: /a ar/.test(m) }; }

// vida de cada peça: energia (kJ) que a gasta quase toda. escudo: quanto da estrutura à frente dela protege (o radiador fica exposto)
const VIDA = { radiador: 40, correia: 40, ignicao: 52, motor: 80, oleo: 62, cambio: 95, bateria: 42, direcao: 60, tanque: 55, escape: 48 }, ESCUDO = { radiador: .42, correia: .76, bateria: .88, ignicao: .80, motor: .88 };
const PECAS = Object.keys(VIDA);

export function criaMecanica({ xF = 1.22, xR = -1.24, len = 3.9, larg = 1.67, alt = 1.45, massa = 1000, frente, raio, notas = null, motorAtras = notas ? notas.motorAtras : false, semRadiador = notas ? notas.aAr : false, caixas = null, autoLiga = true, semente = 1 } = {}){
  const Nt = { lataria: 1, frente: 1, mecanica: 1, vidro: 1, baixo: 1, cilindros: 4, ...notas }, eletrico = Nt.cilindros === 0, xp = frente ?? (xF + xR) / 2 + len / 2, xt = xp - len, hw = larg / 2, R = raio ?? alt * .2, mx = motorAtras ? -1 : 1, eixoM = motorAtras ? xR : xF, ponta = motorAtras ? xt : xp;
  // caixas: centro e meia medida de cada peça de dentro. As mesmas de cofre.js, viradas para os eixos do jogo (z do jogo = −x do ateliê)
  const cx = (x, y, z, a, b, c) => ({ x, y, z, a, b, c });
  const P = { radiador: cx(ponta - mx * .27, alt * .335, 0, .03, alt * .125, larg * .19), motor: cx(eixoM + mx * .13, alt * .37, larg * .06, .19, alt * .15, larg * .19), oleo: cx(eixoM + mx * .12, alt * .165, larg * .06, .15, .055, larg * .13), cambio: cx(eixoM + mx * .1, alt * .3, -larg * .2, .15, .13, larg * .09),
    bateria: cx(eixoM + mx * .26, alt * .455, -larg * .235, .085, .085, .115), direcao: cx(xF - .16, alt * .2, 0, .03, .03, larg * .28), tanque: cx(xR + .42, alt * .2, 0, .2, .1, larg * .25) };
  // caixas medidas no carro de verdade: { motor: { c: [x,y,z], m: [meias medidas] }, ... } nos eixos do ateliê, como em carro.F.caixas
  if (caixas) for (const k in caixas) if (P[k]){ const { c, m } = caixas[k]; P[k] = cx(c[2], c[1], -c[0], m[2], m[1], m[0]); }
  if (semRadiador || eletrico) delete P.radiador;      // motor a ar: nada na ponta para furar
  { const M = P.motor; P.correia = cx(M.x + mx * M.a * .55, M.y, M.z + M.c, .05 + M.a * .4, M.b * .8, .06); P.ignicao = cx(M.x, M.y + M.b * .85, M.z, M.a * .8, .05, M.c * .8); P.escape = cx((xF + xR) / 2 - .35, alt * .14, larg * .12, len * .30, .05, .07); if (eletrico){ delete P.correia; delete P.escape; delete P.oleo; } }
  const W = [[xF, -1], [xF, 1], [xR, -1], [xR, 1]].map(([x, s]) => ({ x, y: R, z: s * (hw - .125), s }));
  const est = { motor: 1, radiador: 1, oleo: 1, bateria: 1, tanque: 1, cambio: 1, correia: 1, ignicao: 1, escape: 1, carga: 1, fogo: 0, queima: 0, inc: incendioNovo(), temp: 88, agua: 1, nivelOleo: 1, combustivel: 1, freio: [1, 1, 1, 1], pneu: [1, 1, 1, 1], susp: [1, 1, 1, 1], roda: [1, 1, 1, 1], banda: [1, 1, 1, 1], toe: [0, 0, 0, 0], cambagem: [0, 0, 0, 0], direcao: 0, folga: 0, farol: [1, 1], morto: false, bolsa: false };
  const efeito = { est, torque: 1, falha: 0, puxa: 0, freio: [1, 1, 1, 1], aderencia: [1, 1, 1, 1], arrasto: [0, 0, 0, 0], altura: [0, 0, 0, 0], aro: [0, 0, 0, 0], esterco: 1, tremor: 0, marchas: 6, cilindrosMortos: 0, marchasRuins: [], discoTorto: [0, 0, 0, 0], direcaoPesada: 0, travada: [false, false, false, false], farol: { e: true, d: true }, eletrica: 1, fumaca: { tipo: 'nenhuma', q: 0 }, vaza: { agua: 0, oleo: 0, gasolina: 0 }, apagado: false, estouro: false, fogo: false };
  const sintoma = { correia: 0, biela: 0, cilindro: 0, fervura: 0, vapor: 0, escape: 0, escapeCaido: 0, cambio: 0, direcao: 0 };
  const gasto = { frente: 0, tras: 0, lado: 0, topo: 0 };      // J que cada face da estrutura já gastou: a segunda pancada no mesmo lugar encontra menos carro pela frente
  let parado = 0, quente = 0, t = 0, rs = semente * 9301 + 49297, tFalha = 0, fogoT = 0, ruim = 2 + semente % 3; const rnd = () => (rs = (rs * 9301 + 49297) % 233280) / 233280;

  // força média da estrutura (N) por face. Cresce com a massa, porque carro pesado precisa de mais força para parar na mesma distância
  const FORCA = { frente: 142e3 * Nt.frente, tras: 118e3 * (.5 + .5 * Nt.frente), lado: 92e3 * (.5 + .5 * Nt.lataria), topo: 120e3 * Nt.lataria }, km = (massa / 950) ** .95, solido = Nt.frente ** .55;
  const trabalho = (face, s, L) => FORCA[face] * km * (.55 + .45 * Math.min(1, L / 1.4)) * (s + .9 * s * s), entra = (face, E, L) => { const f = FORCA[face] * km * (.55 + .45 * Math.min(1, L / 1.4)); return (-1 + Math.sqrt(1 + 3.6 * E / f)) / 1.8; };      // energia <-> metros
  // a peça b está no caminho? Devolve a distância até ela e quanto ela é alcançada (0 a 1)
  function alcance(b, g, meia){ const ex = b.x - g.x, ey = b.y - g.y, ez = b.z - g.z, al = ex * g.dx + ey * g.dy + ez * g.dz, m = Math.abs(g.dx) * b.a + Math.abs(g.dy) * b.b + Math.abs(g.dz) * b.c; if (al < -m) return null;
    const px = Math.max(0, Math.abs(ex - al * g.dx) - b.a), py = Math.max(0, Math.abs(ey - al * g.dy) - b.b), pz = Math.max(0, Math.abs(ez - al * g.dz) - b.c), fora = Math.hypot(px, py * .6, pz); return { s: Math.max(0, al - m), k: 1 - sm(meia * .7, meia + .22, fora) }; }
  const fere = (k, kJ) => { const v = VIDA[k] * Nt.mecanica * Math.pow(massa / 1000, .6) * (k === 'oleo' || k === 'escape' ? Nt.baixo : 1), x = kJ / v - .05; if (x <= 0) return;      // todo suporte aguenta um tranco
    if (k === 'direcao'){ est.folga = lim(est.folga + .55 * (1 - Math.exp(-x)), 0, 1); est.direcao = lim(est.direcao + (rnd() < .5 ? -1 : 1) * 6 * (1 - Math.exp(-x)), -14, 14); } else est[k] = lim(est[k] * Math.exp(-x) - Math.max(0, x - 2.6) * .05, 0, 1); };

  function bate(h){
    const n = Math.hypot(h.dx, h.dy, h.dz) || 1, g = { x: h.x, y: h.y, z: h.z, dx: h.dx / n, dy: h.dy / n, dz: h.dz / n }, dv = Math.max(0, h.dv || 0), L = h.larg ?? 1.2, lado = Math.abs(g.dz) > .7, tras = g.dx > .5, topo = Math.abs(g.dy) > .7, face = topo ? 'topo' : lado ? 'lado' : tras ? 'tras' : 'frente';
    // energia: a que a física mediu ou metade da massa vezes dv ao quadrado, tirando o que o para-choque devolve
    const devolve = lado ? 1.6 : 2.2, E = h.energia !== undefined ? Math.max(0, h.energia - .5 * massa * devolve * devolve) : .5 * massa * Math.max(0, dv * dv - devolve * devolve), E0 = gasto[face], E1 = E0 + E * (lado ? .62 : 1), f = h.fundo ?? entra(face, E1, L) - entra(face, E0, L), meia = Math.max(.16, L / 2 + .08), antes = saude(); gasto[face] = E1;
    if (h.roda !== undefined){ if (dv > 3) fere('direcao', (dv - 3) * 4); gasto[face] = E0; } else if (E > 0) for (const k of PECAS){ const b = P[k]; if (!b) continue; const q = alcance(b, g, meia); if (!q || q.k <= 0) continue; const W0 = trabalho(face, topo ? q.s : Math.max(q.s, .16), L) * (topo && g.dy > 0 ? .1 : (ESCUDO[k] ?? 1) * (k === 'radiador' ? Math.pow(solido, .25) : solido)), chega = Math.max(0, E1 - W0) - Math.max(0, E0 - W0); if (chega > 0) fere(k, chega / 1e3 * q.k * (1 + .9 * (1 - Math.min(1, L / 1.4)))); }
    if (dv > 7.5 && !topo && Nt.ano >= 2012) est.bolsa = true;
    // faróis: quebram com pouca coisa, se a pancada chegou perto deles
    for (let i = 0; i < 2; i++){ const z = (i ? 1 : -1) * larg * .34, perto = Math.hypot((h.x - (xp - .25)) * .6, h.z - z) - L / 2; if (g.dx < .3 && h.x > xF && dv > 3.2 && perto < .22 && h.y < alt * .75) est.farol[i] = lim(est.farol[i] - (dv - 2.4) / 4, 0, 1); }
    // rodas: pancada na altura da roda, perto dela
    for (let i = 0; i < 4; i++){ const w = W[i], ex = w.x - g.x, ey = w.y - g.y, ez = w.z - g.z, al = ex * g.dx + ey * g.dy + ez * g.dz, fora = Math.hypot(ex - al * g.dx, (ey - al * g.dy) * .7, ez - al * g.dz), s = Math.max(0, al - R * Math.abs(g.dx) - .1), dir = h.roda === i;
      if (!dir && (al < -.25 || fora > meia + R * .7)) continue; const lat = Math.abs(g.dz), i0 = dir ? 0 : Math.max(0, f - s * .55) * (1 - sm(meia * .8, meia + R, fora)) * (.55 + .9 * rnd()), forca = (dir ? dv * .055 * (.35 + .65 * lat) : i0 * (.6 + lat)) / (.55 + .45 * Nt.mecanica * (dir ? Nt.baixo : 1)); if (forca <= .03) continue;
      est.susp[i] = lim(est.susp[i] - Math.max(0, forca - .05) * 1.7, 0, 1); est.toe[i] = lim(est.toe[i] + (g.dx < -.5 ? w.s : -w.s * Math.sign(ex + .01)) * forca * (lat > .5 ? 24 * (.6 + .4 * rnd()) : 19 * (.2 + 1.1 * rnd())), -24, 24); est.cambagem[i] = lim(est.cambagem[i] - forca * lat * 30, -26, 26);
      if (forca > .16 || (dir && dv > 6.5)) est.pneu[i] = Math.min(est.pneu[i], forca > .26 || rnd() < .45 ? 0.999 : 1); if (est.pneu[i] < 1 && !furo[i]) furo[i] = forca > .30 ? .9 : .06 + rnd() * .12; est.freio[i] = lim(est.freio[i] - Math.max(0, forca - .16) * 2.2, 0, 1);
      if (lat > .5 && dv > 14 && forca > .3) est.roda[i] = 0; if (est.susp[i] <= 0 && dv > 12 && lat > .3) est.roda[i] = 0; if (est.roda[i] === 0){ est.pneu[i] = 0; est.freio[i] = 0; } }
    // tranco forte na frente apaga o motor; ele tenta pegar de novo, e demora mais com a ignição ruim
    if (dv > 9 && !est.morto && (g.dx * -mx > .5 || dv > 15)){ efeito.apagado = true; parado = 1.2 + rnd() * 1.6 + 3 * (1 - est.ignicao); }
    if (est.motor <= .012 || (!eletrico && est.motor < .5 && (est.ignicao < .07 || est.bateria < .06))){      /* bloco partido, ou motor ruim sem faísca ou sem bateria: acabou */ est.morto = true; efeito.apagado = true; }
    calcula(0, { v: 0, rpm: 0, pedal: 0 }); return { fundo: f, energia: E, saude: saude(), perdeu: antes - saude() }; }
  const furo = [0, 0, 0, 0];

  // resumo para quem só quer um número (tela, desmanche): o motor manda; vazamento pesa pelo que ainda falta acontecer
  function saude(){ return est.morto ? 0 : Math.min(est.motor, .30 + .70 * est.radiador, .24 + .76 * (est.oleo * .4 + est.nivelOleo * .6), .35 + .65 * est.ignicao, .45 + .55 * est.correia, .4 + .6 * est.cambio); }

  function passo(dt, q){
    const v = Math.abs(q.v || 0), rpm = q.rpm || 0, pedal = q.pedal || 0, roda = !efeito.apagado && !est.morto, carga = roda ? .16 + .5 * Math.min(1, rpm / 5500) * (.45 + .55 * pedal) + .25 * pedal : 0; t += dt;
    if (efeito.apagado && !est.morto && autoLiga){ parado -= dt; if (parado <= 0) liga(); }
    // radiador: pinga (uns 15 min), vaza (4 a 6) ou esguicha (menos de 1). Com pressão sai mais; fervendo, também pelo ladrão
    const d = P.radiador ? 1 - est.radiador : 0, nivel = d < .42 ? 1 - d : (1 - d) * lim((.55 - d) / .13, 0, 1);      // furo pequeno pinga até a altura dele e para (da Física)
    if (d > .04 && est.agua > nivel) est.agua = Math.max(nivel, est.agua - dt * .00088 * Math.exp(3.9 * (d - .1)) * (est.temp > 70 ? 1 : .35)); if (est.temp > 113 && P.radiador) est.agua = Math.max(0, est.agua - dt * .007);
    // correia frouxa não carrega a bateria nem gira a ventoinha; arrebentada, a bomba d'água para junto
    const cor = est.correia, bomba = cor > .12 ? 1 : 0, vento = Math.max(.35 * sm(.12, .6, cor), Math.min(1, v / 14)); est.carga = lim(est.carga + dt * (roda ? (cor > .7 ? .02 : -(1 - cor) * .0021 / Math.max(.2, est.bateria)) : 0), 0, 1);
    // temperatura: o radiador segura em 90 enquanto dá conta. Sem ele sobe até 0,45 °C por segundo, conforme o esforço e o tamanho do motor
    const calor = carga * .56, frio = P.radiador ? est.agua * (.25 + .75 * est.radiador) * (.25 + .75 * bomba) * (.40 + .60 * vento) * (q.chuva ? 1.12 : 1) * 1.05 * lim((est.temp - 30) / 60, .8, 1.5) : .40 + .55 * vento; if (est.temp < 88) est.temp += dt * calor * 1.1; else est.temp += dt * lim(calor - frio, -.45, .45) / (.7 + .3 * Nt.mecanica); if (!roda) est.temp += (24 - est.temp) * dt * .0025; if (est.temp > 88 && frio > calor && est.temp < 91) est.temp = Math.max(88, est.temp); est.temp = lim(est.temp, 15, 150);
    // óleo: gota no chão (mais de 15 min), vazamento (uns 5) ou cárter aberto (menos de 1); de cabeça para baixo perde devagar
    const o = 1 - est.oleo, vazO = o > .04 ? .00055 * Math.exp(3.9 * (o - .1)) : 0; est.nivelOleo = Math.max(0, est.nivelOleo - dt * (vazO + (q.capotado ? .011 : 0)));
    const vazG = est.tanque < .8 ? .0010 + .011 * (.8 - est.tanque) : 0; est.combustivel = Math.max(0, est.combustivel - dt * (vazG + carga * .00012));
    // o que come o motor: andar fervendo e andar sem óleo
    if (roda && !eletrico){ let gasta = 0; if (est.temp > 118) gasta += .0012 + (est.temp - 118) * .00034; if (est.nivelOleo < .32) gasta += (.32 - est.nivelOleo) * .040 * (.3 + carga); if (est.motor < .12) gasta += .0006; est.motor = Math.max(0, est.motor - gasta * dt / Nt.mecanica); }
    if (roda && est.combustivel <= 0){ efeito.apagado = true; parado = 9; } if (roda && est.carga * est.bateria < .03 && !eletrico){ efeito.apagado = true; parado = 9; }      // bateria no fim: apaga e não pega mais
    // ignição ruim apaga o motor de vez em quando, mais em marcha lenta
    if (roda && !eletrico && est.ignicao < .42 && rnd() < dt * (.42 - est.ignicao) * .10 * (rpm < 1300 ? 3 : 1)){ efeito.apagado = true; parado = 1 + rnd() * 2.5 * (1.4 - est.ignicao); }
    if (est.motor <= 0 && !est.morto){ est.motor = 0; est.morto = true; efeito.apagado = true; }
    // pneu furado murcha; rodando murcho, esquenta e esfarela
    for (let i = 0; i < 4; i++) if (furo[i]) est.pneu[i] = Math.max(0, est.pneu[i] - dt * furo[i]);
    // rodando murcho a borracha esfarela: em uns 250 m a banda se solta em tiras e sobra o aro no asfalto
    for (let i = 0; i < 4; i++) if (est.roda[i] && est.pneu[i] < .15 && est.banda[i] > 0 && v > 1.2) est.banda[i] = Math.max(0, est.banda[i] - dt * v / 330 * (1 + v / 28));
    // fogo: só com gasolina vazando e motor em brasa, e mesmo assim demora
    if (!efeito.fogo && est.inc[I.motG] < 40 && est.motor < .12 && (vazG > .002 || est.temp > 135)){ fogoT += dt; if (fogoT > 14 + 30 * ((semente * .618) % 1)) efeito.fogo = true; } // o fogo cresce devagar; chuva segura. A pintura em cima do motor vai cozinhando
    if (efeito.fogo){ const E = est.inc; est.motor = Math.max(0, est.motor - dt * .02); if (E[I.motG] < 46) est.fogo = lim(est.fogo + dt * (q.chuva ? .012 : .030), .04, q.chuva ? .7 : 1); est.queima = lim(est.queima + dt * .030 * est.fogo, 0, 1);
      est.fogo = passaFogo(E, dt, { motor: est.fogo, chuva: q.chuva, aberto: q.aberto || 0, tanque: est.tanque, combustivel: est.combustivel, semente, roda: est.roda, motorAtras: !!Nt.motorAtras }, fogo.fatos); for (let i = 0; i < 4; i++) if (E[I.pG + i] > 0){ est.pneu[i] = 0; est.banda[i] = Math.min(est.banda[i], lim(1 - E[I.pG + i] / 26, 0, 1)); } if (E[I.cabQ] > .2){ est.bateria = Math.max(0, est.bateria - dt * .05); est.ignicao = 0; } if (est.fogo < .03 && apagou(E, est.fogo) && E[I.t] > 3){ efeito.fogo = false; est.fogo = 0; } } else est.fogo = 0; contaFogo(); 
    calcula(dt, q); efeito.vaza.agua = d > .04 && est.agua > .02 ? .06 + .94 * d * d : 0; efeito.vaza.oleo = est.nivelOleo > .02 ? lim(vazO * 70, 0, 1) : 0; efeito.vaza.gasolina = est.combustivel > 0 ? vazG * 70 : 0; }

  function calcula(dt, q){
    const e = efeito, m = est.motor, ig = est.ignicao, quenteK = sm(114, 138, est.temp), S = sintoma, anda = !e.apagado && !est.morto;
    // cilindro que não acende: pela ignição ou pelo bloco. Vai e volta antes de morrer de vez (leve = falha de vez em quando)
    const mau = Math.max(1 - ig, .85 * (1 - m), .7 * quenteK); if (dt && !est.morto){ tFalha -= dt; if (tFalha <= 0){ falhando = !falhando && mau > .14 && rnd() < .25 + mau; tFalha = falhando ? .15 + rnd() * 2.2 * mau : .4 + rnd() * 7 * (1.1 - mau); } } const fixo = eletrico ? 0 : mau > .80 ? 2 : mau > .42 ? 1 : 0; e.cilindrosMortos = eletrico || est.morto ? 0 : Math.min(Nt.cilindros - 1, fixo + (falhando && mau < .80 ? 1 : 0)); e.falha = est.morto ? 1 : lim(mau * 1.1 - .12, 0, 1); e.estouro = !!dt && falhando && mau > .5 && rnd() < dt * 1.2;
    e.torque = e.apagado || est.morto ? 0 : eletrico ? .4 + .6 * m : lim((.30 + .70 * m ** .75) * (1 - .30 * quenteK) * (1 - .75 * e.cilindrosMortos / Math.max(1, Nt.cilindros)) * (1 - .10 * (1 - est.escape)), .10, 1);
    // câmbio: arranha uma marcha, perde duas, fica com uma só
    const cb = est.cambio; e.marchas = cb > .52 ? 6 : cb > .22 ? 3 : 1; e.marchasRuins.length = 0; if (cb < .78 && cb > .22) e.marchasRuins.push(Math.min(ruim, e.marchas)); if (cb < .52 && cb > .22 && ruim !== 2) e.marchasRuins.push(2);
    let puxa = est.direcao; for (let i = 0; i < 4; i++){ const murcho = 1 - est.pneu[i], fora = est.roda[i] === 0, aro = e.aro[i] = fora || est.pneu[i] >= .15 ? 0 : sm(.62, .30, est.banda[i]); if (i < 2) puxa += est.toe[i] * .28 + murcho * (i ? 1 : -1) * 2.6 + (1 - est.susp[i]) * (i ? 1 : -1) * 1.2; e.freio[i] = fora ? 0 : est.freio[i]; e.aderencia[i] = fora ? .22 : (1 - .48 * murcho) * (1 - .25 * (1 - est.susp[i])) * (1 - .012 * Math.min(20, Math.abs(est.toe[i]))) * (1 - .38 * aro);
      e.discoTorto[i] = fora ? 0 : lim((1 - est.freio[i]) * .7 + Math.abs(est.cambagem[i]) * .008, 0, 1); e.travada[i] = !fora && est.susp[i] < .06 && Math.abs(est.toe[i]) + Math.abs(est.cambagem[i]) > 21;
      e.arrasto[i] = fora ? .5 : murcho * .10 + aro * .10 + Math.min(.3, Math.abs(est.toe[i]) * .008) + (est.susp[i] < .25 ? .16 : 0); e.altura[i] = -((1 - est.susp[i]) * .055 + murcho * R * .2 + aro * R * .09 + (fora ? R * .45 : 0)); }
    const viva = est.bateria * est.carga; e.puxa = lim(puxa, -18, 18); e.esterco = 1 - .6 * est.folga; e.direcaoPesada = lim(Math.max(e.apagado || est.morto ? 1 : 0, 1 - sm(.10, .55, est.correia), 1 - sm(.05, .3, viva)), 0, 1); e.tremor = Math.min(1, e.cilindrosMortos * .22 + Math.max(...est.toe.map(Math.abs)) * .02 + (1 - Math.min(...est.pneu)) * .5);
    e.eletrica = viva > .30 ? 1 : viva > .03 ? .45 + viva : 0; e.farol.e = est.farol[0] > .3 && e.eletrica > .1; e.farol.d = est.farol[1] > .3 && e.eletrica > .1;
    // o que se ouve
    const ox = 1 - est.nivelOleo; S.correia = anda && est.correia > .12 ? sm(.94, .30, est.correia) : 0; S.biela = anda && !eletrico ? Math.max(sm(.55, .95, ox), .8 * sm(.45, .1, m)) : 0; S.cilindro = anda ? lim(e.cilindrosMortos / 2, 0, 1) : 0; S.fervura = est.agua > .02 ? sm(104, 118, est.temp) : 0; S.escape = est.escape < .97 ? sm(1, .25, est.escape) : 0; S.escapeCaido = est.escape < .22 && est.escape > 0 ? 1 - est.escape * 2 : 0; S.cambio = sm(.80, .25, cb); S.direcao = Math.max(sm(4, 16, Math.max(...est.toe.map(Math.abs))), ...e.travada.map((x) => x ? 1 : 0));
    // o que se vê: vapor é água; azulada é óleo queimando; preta é o fim
    const F = e.fumaca, dr = P.radiador ? 1 - est.radiador : 0, vapor = est.agua > .01 && dr > .30 ? (.10 + .75 * sm(.30, 1, dr)) * sm(70, 100, est.temp) : 0, ferve = est.temp > 108 && est.agua > .01 ? sm(106, 122, est.temp) : 0;
    if (e.fogo || m < .10){ F.tipo = 'preta'; F.q = e.fogo ? 1 : est.morto ? Math.max(.10, .7 - quente * .02) : .45 + .5 * sm(.10, 0, m); if (est.morto) quente += dt; } else if (m < .42 && !e.apagado){ F.tipo = 'cinza'; F.q = sm(.46, .12, m) * .8 + .08; } else if (vapor > .02 || ferve > .02){ F.tipo = 'vapor'; F.q = Math.max(vapor, ferve); } else { F.tipo = 'nenhuma'; F.q = 0; } S.vapor = F.tipo === 'vapor' ? F.q : 0; }
  // fogo: q = motor (o que a Luz lê); as outras partes de 0 a 1; carvao = quanto a chapa de cada lugar já queimou; fatos = o que acabou de acontecer, para quem desenha tirar da lista
  const fogo = { q: 0, onde: 'motor', fase: 0, cabine: 0, mala: 0, pneu: [0, 0, 0, 0], calorCabine: 0, cinza: 0, carvao: { motor: 0, cabine: 0, mala: 0, pneu: [0, 0, 0, 0] }, fatos: [] };
  function contaFogo(){ const E = est.inc, c = fogo.carvao; fogo.q = est.fogo; fogo.cabine = E[I.cabQ]; fogo.mala = E[I.malQ]; fogo.calorCabine = E[I.cabC]; fogo.cinza = E[I.cinza]; c.motor = est.queima; c.cabine = E[I.cabK]; c.mala = E[I.malK]; for (let i = 0; i < 4; i++){ fogo.pneu[i] = efeito.fogo ? E[I.pQ + i] : 0; c.pneu[i] = lim(E[I.pG + i] / 26, 0, 1); } if (!efeito.fogo) fogo.cabine = fogo.mala = 0; fogo.fase = fase(E, est.fogo); } let falhando = false;
  // luzes do painel, com os nomes de mostradores.json. Carro antigo tem menos luz: o painel dele ignora as que não existem
  const luzL = []; function luzes(){ luzL.length = 0; if (est.nivelOleo < .5 || (est.morto && !eletrico)) luzL.push('oleo'); if (est.carga * est.bateria < .72 || est.correia < .35 || efeito.apagado) luzL.push('bateria'); if (est.temp > 106) luzL.push('temperatura'); if (est.motor < .82 || est.ignicao < .78 || est.escape < .5 || est.cambio < .5) luzL.push('motor'); if (Math.min(...est.pneu) < .7) luzL.push('pneu'); if (Math.min(...est.freio) < .6) luzL.push('abs'); if (est.bolsa) luzL.push('airbag'); if (est.combustivel < .10) luzL.push('combustivel'); return luzL; }
  // tenta dar partida. Motor morto não volta; bateria arriada não gira; ignição acabada não pega
  function liga(){ if (est.morto || est.combustivel <= 0 || (efeito.apagado && (est.bateria * est.carga < .06 || (est.ignicao < .07 && !eletrico)))) return false; if (efeito.apagado && est.ignicao < .5 && !eletrico && rnd() > .35 + est.ignicao){ parado = 1.2 + rnd() * 2; return false; } efeito.apagado = false; return true; }
  // só para oficina, quando o jogo tiver uma
  function conserta(){ for (const k of ['motor', 'radiador', 'oleo', 'bateria', 'tanque', 'cambio', 'correia', 'ignicao', 'escape', 'carga', 'agua', 'nivelOleo', 'combustivel']) est[k] = 1; est.temp = 88; est.direcao = est.folga = 0; est.morto = est.bolsa = false; for (const k of ['freio', 'pneu', 'susp', 'roda', 'banda']) est[k].fill(1); est.toe.fill(0); est.inc.fill(0); fogo.fatos.length = 0; est.cambagem.fill(0); est.farol.fill(1); furo.fill(0); for (const k in gasto) gasto[k] = 0; efeito.apagado = efeito.fogo = false; quente = fogoT = est.fogo = est.queima = 0; contaFogo(); calcula(0, {}); }
  // quem já sabe quanto a malha entrou em cada ponto (dano.js) usa isto para furar pneu, soltar roda etc.
  function perdeRoda(i){ est.roda[i] = 0; est.pneu[i] = 0; est.susp[i] = 0; est.freio[i] = 0; calcula(0, {}); }
  function fura(i, vel = .1){ if (est.pneu[i] >= 1) est.pneu[i] = .999; furo[i] = Math.max(furo[i], vel); }
  // tiro: o que a bala encontra por dentro. p e d nos eixos do jogo, dentro do carro; e = força, de 0 a 1. Radiador e tanque furam; no motor ela bate e fica
  function tiro(p, d, e = 1){ const pegou = []; for (const k in P){ const b = P[k]; let a = 0, z = 6, ok = true; for (const [q, u, c, m] of [[p[0], d[0], b.x, b.a], [p[1], d[1], b.y, b.b], [p[2], d[2], b.z, b.c]]){ if (Math.abs(u) < 1e-9){ if (Math.abs(q - c) > m) ok = false; continue; } let s = (c - m - q) / u, f = (c + m - q) / u; if (s > f) [s, f] = [f, s]; a = Math.max(a, s); z = Math.min(z, f); } if (ok && a <= z) pegou.push([a, k]); }
    pegou.sort((a, b) => a[0] - b[0]); const L = []; for (const [, k] of pegou){ if (e < .15) break; L.push(k); const f = { radiador: .30, motor: .06, oleo: .16, bateria: .5, cambio: .05, tanque: .22, correia: .45, ignicao: .28, escape: .15 }[k]; if (k === 'direcao') est.folga = lim(est.folga + .15 * e, 0, 1); else est[k] = lim(est[k] - f * e, 0, 1); e *= k === 'motor' || k === 'cambio' ? 0 : .6; } calcula(0, {}); return L; }
  // guardar e devolver o estado (jogo salvo, carro que saiu de perto). Texto antigo, sem as peças novas, também abre
  const salva = () => JSON.stringify({ est, furo, gasto, apagado: efeito.apagado, fogo: efeito.fogo }), abre = (s) => { const o = JSON.parse(s); for (const k in o.est) if (Array.isArray(o.est[k])) o.est[k].forEach((x, i) => { if (est[k]) est[k][i] = x; }); else est[k] = o.est[k]; o.furo.forEach((x, i) => { furo[i] = x; }); if (o.gasto) Object.assign(gasto, o.gasto); efeito.apagado = o.apagado; efeito.fogo = o.fogo; contaFogo(); calcula(0, {}); };
  calcula(0, {}); return { bate, tiro, passo, apagaFogo: (dt, forca) => { if (efeito.fogo){ est.fogo = extintor(est.inc, est.fogo, dt, forca); fogoT = 0; if (est.fogo < .06 && apagou(est.inc, 0)){ efeito.fogo = false; est.fogo = 0; } contaFogo(); } return efeito.fogo; }, poeFogo: (q = .06) => { efeito.fogo = true; est.fogo = Math.max(est.fogo, q); }, liga, conserta, perdeRoda, fura, salva, abre, luzes, est, efeito, sintoma, fogo, notas: Nt, nota: Nt, caixas: P, rodas: W, get saude(){ return saude(); } };
}
export const saude = (m) => m.saude;
// aplica o efeito no Carro do jogo (paulista/js/veiculo.js). Chamar antes de comando(); devolve o volante já corrigido
export function comandoComDano(m, lado, v){ const e = m.efeito, k = Math.min(1, Math.abs(v || 0) / 3); return lim(lado * e.esterco + e.puxa / 35 * k, -1, 1); }
