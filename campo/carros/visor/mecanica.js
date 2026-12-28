// mecanica.js: a parte do carro que sofre por dentro. Módulo puro: sem Three.js, sem DOM, sem alocar por quadro.
// Eixos DO JOGO: +x frente, +y cima, +z direita. Rodas: 0 frente esquerda, 1 frente direita, 2 trás esquerda, 3 trás direita.
//   const m = criaMecanica({ xF, xR, len, larg, alt, massa });
//   m.bate({ x, y, z, dx, dy, dz, dv, fundo?, larg?, vt?, roda? });   dv em m/s; d = para onde a chapa foi empurrada
//   m.passo(dt, { v, rpm, pedal, freio, capotado, chuva });
//   m.est  m.efeito  m.saude  m.liga()  m.conserta()      ângulos em graus, + = para a direita
// O estrago depende de ONDE e de COMO: a frente esmagada anda para dentro do carro e só machuca a peça que alcança. Nada se conserta sozinho.
const lim = (x, a, b) => x < a ? a : x > b ? b : x, sm = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };

// quanto a chapa entra (m) para uma pancada de dv m/s: abaixo de uns 8 km/h o para-choque devolve; a 50 km/h num muro a frente encurta meio metro
export function esmaga(dv, { frente = 1, lado = 0, larg = 1.4 } = {}){ const fino = 1 + .45 * sm(.9, .25, larg); return lim(lado ? (dv - 1.6) / 27 : (dv - 2.2) / (frente ? 23.4 : 22), 0, .85) * fino; }

// QUATRO NOTAS POR CARRO, do carros.json (pedido 3d do Victor, 28/12). 1 = popular de uns dez anos. Maior aguenta mais. Contas da Física, regra do Dano. São escolha de jogo, não medida de fábrica
//   lataria: quanto a chapa resiste   frente: quanto a frente segura antes de chegar no radiador e no motor   mecanica: quanto o motor, a água e o óleo aguentam   vidro: idem
export function notasDe(c = {}){
  const ano = c.ano || 2014, m = c.massa || 1000, solo = (c.medidas_mm && c.medidas_mm.altura_solo) || 145, car = c.carroceria || '', mot = c.motor || '', chassi = /chassi|caminhão/.test(car) || (m > 2000 && /furgão grande/.test(car)), picape = /picape/.test(car), diesel = /diesel/i.test(mot), turbo = /turbo/i.test(mot) && !diesel, lit = parseFloat(mot) || 1, esporte = c.tipo === 7 || /cupê/.test(car) && lit >= 2.5, idade = Math.max(0, 2026 - ano), ar = /a ar/.test(mot);
  const massa = Math.pow(m / 1000, .30), base = massa * (chassi ? 1.27 : picape ? 1.10 : 1) * (solo > 175 ? 1.04 : solo < 125 ? .96 : 1), epoca = ano < 1985 ? 1.06 : ano < 2003 ? .94 : ano < 2012 ? .97 : 1, k = (x) => Math.round(lim(x, .6, 2.4) * 100) / 100;
  return { lataria: k(base * (ano < 1985 ? 1.22 : epoca)), frente: k(base * (ano >= 2017 && !chassi && !picape ? .97 : epoca) * (esporte ? .92 : 1)), mecanica: k((diesel ? 1.45 : 1) * (turbo ? .92 : 1) * (lit >= 1.6 && !esporte ? 1.10 : 1) * (chassi ? 1.12 : 1) * (ar ? 1.08 : 1) * (esporte ? .84 : 1) * (1 - .006 * Math.min(35, idade)) * (solo < 125 ? .92 : 1) * 1.06), vidro: k((ano < 1992 ? .85 : 1) * (/furgão|van/.test(car) ? .92 : 1) * (ano >= 2017 ? 1.05 : 1)) }; }

export function criaMecanica({ xF = 1.22, xR = -1.24, len = 3.9, larg = 1.67, alt = 1.45, massa = 1000, frente, raio, motorAtras = false, semRadiador = false, caixas = null, autoLiga = true, semente = 1, notas = null } = {}){
  const nota = { lataria: 1, frente: 1, mecanica: 1, vidro: 1, ...notas };
  const xp = frente ?? (xF + xR) / 2 + len / 2, xt = xp - len, hw = larg / 2, R = raio ?? alt * .2, mx = motorAtras ? -1 : 1, eixoM = motorAtras ? xR : xF, ponta = motorAtras ? xt : xp;
  // caixas: centro e meia medida de cada peça de dentro. As mesmas de cofre.js, viradas para os eixos do jogo (z do jogo = −x do ateliê)
  const cx = (x, y, z, a, b, c) => ({ x, y, z, a, b, c });
  const P = { radiador: cx(ponta - mx * .27, alt * .335, 0, .03, alt * .125, larg * .19), motor: cx(eixoM + mx * .13, alt * .37, larg * .06, .19, alt * .15, larg * .19), oleo: cx(eixoM + mx * .12, alt * .165, larg * .06, .15, .055, larg * .13), cambio: cx(eixoM + mx * .1, alt * .3, -larg * .2, .15, .13, larg * .09),
    bateria: cx(eixoM + mx * .26, alt * .455, -larg * .235, .085, .085, .115), direcao: cx(xF - .16, alt * .2, 0, .03, .03, larg * .28), tanque: cx(xR + .42, alt * .2, 0, .2, .1, larg * .25) };
  // caixas medidas no carro de verdade: { motor: { c: [x,y,z], m: [meias medidas] }, ... } nos eixos do ateliê, como em carro.F.caixas
  if (caixas) for (const k in caixas) if (P[k]){ const { c, m } = caixas[k]; P[k] = cx(c[2], c[1], -c[0], m[2], m[1], m[0]); }
  if (semRadiador) delete P.radiador;      // motor a ar: nada na ponta para furar
  const W = [[xF, -1], [xF, 1], [xR, -1], [xR, 1]].map(([x, s]) => ({ x, y: R, z: s * (hw - .125), s }));
  const ESC = { radiador: .30, motor: .62, oleo: .42, cambio: .62, bateria: .75, direcao: .30, tanque: .5 }, FOLGA = { radiador: .015, motor: .02, oleo: .03, cambio: .04, bateria: .02, direcao: .04, tanque: .05 };
  const est = { motor: 1, radiador: 1, oleo: 1, bateria: 1, tanque: 1, cambio: 1, temp: 88, agua: 1, nivelOleo: 1, combustivel: 1, freio: [1, 1, 1, 1], pneu: [1, 1, 1, 1], susp: [1, 1, 1, 1], roda: [1, 1, 1, 1], banda: [1, 1, 1, 1], toe: [0, 0, 0, 0], cambagem: [0, 0, 0, 0], direcao: 0, folga: 0, farol: [1, 1], morto: false };
  const efeito = { torque: 1, falha: 0, puxa: 0, freio: [1, 1, 1, 1], aderencia: [1, 1, 1, 1], arrasto: [0, 0, 0, 0], altura: [0, 0, 0, 0], aro: [0, 0, 0, 0], esterco: 1, tremor: 0, marchas: 6, farol: { e: true, d: true }, eletrica: 1, fumaca: { tipo: 'nenhuma', q: 0 }, vaza: { agua: 0, oleo: 0, gasolina: 0 }, apagado: false, estouro: false, fogo: false };
  let parado = 0, quente = 0, t = 0, rs = semente * 9301 + 49297, tFalha = 0, fogoT = 0; const rnd = () => (rs = (rs * 9301 + 49297) % 233280) / 233280;

  // quanto o esmagamento entrou numa caixa: a chapa anda "fundo"; o que está no meio do caminho vira um calço de 45% da espessura
  function alcance(b, g, fundo, meia){
    const ex = b.x - g.x, ey = b.y - g.y, ez = b.z - g.z, al = ex * g.dx + ey * g.dy + ez * g.dz, m = Math.abs(g.dx) * b.a + Math.abs(g.dy) * b.b + Math.abs(g.dz) * b.c; const s = Math.max(0, al - m); if (al < -m) return 0;
    const px = Math.max(0, Math.abs(ex - al * g.dx) - b.a), py = Math.max(0, Math.abs(ey - al * g.dy) - b.b), pz = Math.max(0, Math.abs(ez - al * g.dz) - b.c), fora = Math.hypot(px, py * .6, pz); return Math.max(0, fundo - s * .55) * (1 - sm(meia * .7, meia + .22, fora)); }

  function bate(h){
    const n = Math.hypot(h.dx, h.dy, h.dz) || 1, g = { x: h.x, y: h.y, z: h.z, dx: h.dx / n, dy: h.dy / n, dz: h.dz / n }, dv = Math.max(0, h.dv || 0), L = h.larg ?? 1.2, lado = Math.abs(g.dz) > .7, tras = g.dx > .5;
    const duro = g.dx < -.5 ? nota.frente : nota.lataria, f = h.fundo ?? esmaga(dv, { frente: !tras, lado, larg: L }) / duro, meia = Math.max(.16, L / 2 + .08), antes = saude();
    if (f > .01) for (const k in P){ const i = alcance(P[k], g, f, meia) - FOLGA[k]; if (i <= 0) continue; const i1 = i / (ESC[k] * (k === 'tanque' ? 1 : .5 + .5 * nota.mecanica)), d = k === 'radiador' ? Math.pow(i1, 1.35) : i1; if (k === 'direcao'){ est.folga = lim(est.folga + d * .5, 0, 1); est.direcao = lim(est.direcao + (g.z >= 0 ? 1 : -1) * d * 7, -14, 14); } else if (k === 'oleo') est.oleo = lim(est.oleo - d * .8, 0, 1); else est[k] = lim(est[k] - d, 0, 1); }
    // faróis: quebram com pouca coisa, se a pancada chegou perto deles
    for (let i = 0; i < 2; i++){ const z = (i ? 1 : -1) * larg * .34, perto = Math.hypot((h.x - (xp - .25)) * .6, h.z - z) - L / 2; if (g.dx < .3 && h.x > xF && dv > 3.2 && perto < .22 && h.y < alt * .75) est.farol[i] = lim(est.farol[i] - (dv - 2.4) / 4, 0, 1); }
    // rodas: pancada na altura da roda, perto dela
    for (let i = 0; i < 4; i++){ const w = W[i], ex = w.x - g.x, ey = w.y - g.y, ez = w.z - g.z, al = ex * g.dx + ey * g.dy + ez * g.dz, fora = Math.hypot(ex - al * g.dx, (ey - al * g.dy) * .7, ez - al * g.dz), s = Math.max(0, al - R * Math.abs(g.dx) - .1), dir = h.roda === i;
      if (!dir && (al < -.25 || fora > meia + R * .7)) continue; const lat = Math.abs(g.dz), i0 = dir ? 0 : Math.max(0, f - s * .55) * (1 - sm(meia * .8, meia + R, fora)), forca = dir ? dv * .055 * (.35 + .65 * lat) : i0 * (.6 + lat); if (forca <= .03) continue;
      est.susp[i] = lim(est.susp[i] - Math.max(0, forca - .05) * 1.7, 0, 1); est.toe[i] = lim(est.toe[i] + (g.dx < -.5 ? w.s : -w.s * Math.sign(ex + .01)) * forca * (lat > .5 ? 24 : 11) * (.6 + .4 * rnd()), -24, 24); est.cambagem[i] = lim(est.cambagem[i] - forca * lat * 30, -26, 26);
      if (forca > .13 || (dir && dv > 6.5)) est.pneu[i] = Math.min(est.pneu[i], forca > .2 || rnd() < .6 ? 0.999 : 1); if (est.pneu[i] < 1 && !furo[i]) furo[i] = forca > .25 ? .9 : .06 + rnd() * .12; est.freio[i] = lim(est.freio[i] - Math.max(0, forca - .16) * 2.2, 0, 1);
      if (lat > .5 && dv > 14 && forca > .3) est.roda[i] = 0; if (est.susp[i] <= 0 && dv > 12) est.roda[i] = 0; if (est.roda[i] === 0){ est.pneu[i] = 0; est.freio[i] = 0; } }
    // tranco forte na frente apaga o motor; ele tenta pegar de novo
    if (dv > 9 && !est.morto && (g.dx * -mx > .5 || dv > 15)){ efeito.apagado = true; parado = 1.2 + rnd() * 1.6; }
    calcula(0, { v: 0, rpm: 0, pedal: 0 }); return { fundo: f, saude: saude(), perdeu: antes - saude() }; }
  const furo = [0, 0, 0, 0];

  // o que o painel mostra: o pior entre motor, radiador e óleo. Radiador e óleo zerados não são motor morto, por isso têm piso; só o motor chega a zero
  function saude(){ return est.morto ? 0 : Math.min(est.motor, Math.max(.22, est.radiador), Math.max(.12, est.oleo * .4 + est.nivelOleo * .6)); }

  function passo(dt, q){
    const v = Math.abs(q.v || 0), rpm = q.rpm || 0, pedal = q.pedal || 0, roda = !efeito.apagado && !est.morto, carga = roda ? .16 + .5 * Math.min(1, rpm / 5500) * (.45 + .55 * pedal) + .25 * pedal : 0; t += dt;
    if (efeito.apagado && !est.morto && autoLiga){ parado -= dt; if (parado <= 0) liga(); }
    // água: escapa pelo furo, mais depressa com pressão; fervendo, sai pelo ladrão
    const buraco = 1 - est.radiador; if (buraco > .02 && est.agua > 0) { /* furo pequeno pinga até a altura dele e para; rachado, esvazia */ const nivel = buraco < .42 ? 1 - buraco : (1 - buraco) * lim((.55 - buraco) / .13, 0, 1); if (est.agua > nivel) est.agua = Math.max(nivel, est.agua - dt * (.0008 + .036 * buraco * buraco) / nota.mecanica * (est.temp > 70 ? 1 : .4)); } if (est.temp > 112) est.agua = Math.max(0, est.agua - dt * .012 / nota.mecanica);
    // temperatura: o radiador segura em 90 enquanto dá conta; sem água sobe de 0,2 a 0,5 °C por segundo conforme o esforço
    const calor = carga * .62, frio = est.agua * (.25 + .75 * est.radiador) * (.55 + .45 * Math.min(1, v / 14)) * (q.chuva ? 1.12 : 1) * 1.05 * lim((est.temp - 30) / 60, .8, 1.5);      // água mais quente devolve mais calor: com furo pequeno o ponteiro sobe e estaciona
    if (est.temp < 88) est.temp += dt * calor * 1.1; else est.temp += dt * lim(calor - frio, -.45, .6); if (!roda) est.temp += (24 - est.temp) * dt * .0025; if (est.temp > 88 && frio > calor && est.temp < 91) est.temp = Math.max(88, est.temp); est.temp = lim(est.temp, 15, 165);
    // óleo: cárter furado escorre; de cabeça para baixo perde devagar
    const vazO = (1 - est.oleo) > .03 ? (.0010 + .011 * (1 - est.oleo) ** 1.5) / nota.mecanica : 0; est.nivelOleo = Math.max(0, est.nivelOleo - dt * (vazO + (q.capotado ? .011 : 0)));
    const vazG = est.tanque < .75 ? .0012 + .012 * (.75 - est.tanque) : 0; est.combustivel = Math.max(0, est.combustivel - dt * (vazG + carga * .00012));
    // o que come o motor: andar fervendo e andar sem óleo
    if (roda){ let gasta = 0; if (est.temp > 118) gasta += ((est.temp - 118) * .00016 + .0009) * (.35 + carga); if (est.nivelOleo < .35) gasta += (.35 - est.nivelOleo) * .024 * (.3 + carga); if (est.motor < .2) gasta += .0008; gasta /= nota.mecanica; est.motor = Math.max(0, est.motor - gasta * dt); if (est.combustivel <= 0){ efeito.apagado = true; parado = 9; } }
    if (est.motor <= 0 && !est.morto){ est.motor = 0; est.morto = true; efeito.apagado = true; }
    // pneu furado murcha; rodando murcho, esquenta e esfarela
    for (let i = 0; i < 4; i++) if (furo[i]) est.pneu[i] = Math.max(0, est.pneu[i] - dt * furo[i]);
    // rodando murcho a borracha esfarela: em uns 250 m a banda se solta em tiras e sobra o aro no asfalto
    for (let i = 0; i < 4; i++) if (est.roda[i] && est.pneu[i] < .15 && est.banda[i] > 0 && v > 1.2) est.banda[i] = Math.max(0, est.banda[i] - dt * v / 330 * (1 + v / 28));
    // fogo: só com gasolina vazando e motor em brasa, e mesmo assim demora
    if (!efeito.fogo && est.motor < .12 && (vazG > .002 || est.temp > 135)){ fogoT += dt; if (fogoT > 14 + 30 * ((semente * .618) % 1)) efeito.fogo = true; } if (efeito.fogo) est.motor = Math.max(0, est.motor - dt * .02);
    calcula(dt, q); efeito.vaza.agua = buraco > .02 && est.agua > .02 ? .2 + .8 * buraco : 0; efeito.vaza.oleo = est.nivelOleo > .02 ? vazO * 50 : 0; efeito.vaza.gasolina = est.combustivel > 0 ? vazG * 70 : 0; }

  function calcula(dt, q){
    const s = saude(), e = efeito, m = est.motor, quenteK = sm(112, 135, est.temp); e.falha = est.morto ? 1 : Math.max(sm(.62, .12, m) * .8, sm(.45, .2, s) * .3, quenteK * .45); e.estouro = false;
    // falha: o motor engasga em soluços curtos, não numa perda lisa de força
    let corte = 1; if (dt && e.falha > .03 && !e.apagado){ tFalha -= dt; if (tFalha <= 0){ falhando = !falhando && rnd() < e.falha * .9; tFalha = falhando ? .05 + rnd() * .22 * (.4 + e.falha) : .12 + rnd() * 1.3 * (1.15 - e.falha); if (!falhando && s < .2 && rnd() < .35) e.estouro = true; } if (falhando) corte = .12; } else falhando = false;
    e.torque = e.apagado || est.morto ? 0 : lim((.28 + .72 * sm(0, .72, m)) * (1 - .35 * quenteK) * (.75 + .25 * est.cambio), 0, 1) * corte; e.marchas = est.cambio > .6 ? 6 : est.cambio > .3 ? 3 : est.cambio > .05 ? 2 : 0; if (!e.marchas) e.torque = 0;
    let puxa = est.direcao; for (let i = 0; i < 4; i++){ const murcho = 1 - est.pneu[i], fora = est.roda[i] === 0, aro = e.aro[i] = fora || est.pneu[i] >= .15 ? 0 : sm(.62, .30, est.banda[i]); if (i < 2) puxa += est.toe[i] * .28 + murcho * (i ? 1 : -1) * 2.6 + (1 - est.susp[i]) * (i ? 1 : -1) * 1.2; e.freio[i] = fora ? 0 : est.freio[i]; e.aderencia[i] = fora ? .22 : (1 - .48 * murcho) * (1 - .25 * (1 - est.susp[i])) * (1 - .012 * Math.min(20, Math.abs(est.toe[i]))) * (1 - .38 * aro);
      e.arrasto[i] = fora ? .5 : murcho * .10 + aro * .10 + Math.min(.3, Math.abs(est.toe[i]) * .008) + (est.susp[i] < .25 ? .25 : 0); e.altura[i] = -((1 - est.susp[i]) * .055 + murcho * R * .2 + aro * R * .09 + (fora ? R * .45 : 0)); }
    e.puxa = lim(puxa, -18, 18); e.esterco = 1 - .6 * est.folga; e.tremor = Math.min(1, e.falha * .5 + Math.max(...est.toe.map(Math.abs)) * .02 + (1 - Math.min(...est.pneu)) * .5);
    e.eletrica = est.bateria > .03 ? 1 : roda0(e) ? .45 : 0; e.farol.e = est.farol[0] > .3 && e.eletrica > .1; e.farol.d = est.farol[1] > .3 && e.eletrica > .1;
    // fumaça: vapor é água; cinza é óleo queimando; preta é o fim
    const F = e.fumaca, vapor = est.agua > .01 && (1 - est.radiador) > .08 ? (.18 + .8 * (1 - est.radiador)) * sm(60, 100, est.temp) : 0, ferve = est.temp > 110 && est.agua > .01 ? sm(108, 122, est.temp) : 0;
    if (e.fogo || m < .2){ F.tipo = 'preta'; F.q = e.fogo ? 1 : est.morto ? Math.max(.12, .8 - quente * .02) : .55 + .45 * sm(.2, 0, m); if (est.morto) quente += dt; } else if (m < .45 && !e.apagado){ F.tipo = 'cinza'; F.q = sm(.5, .2, m) * .8 + .1; } else if (vapor > .02 || ferve > .02){ F.tipo = 'vapor'; F.q = Math.max(vapor * (s > .45 ? .55 : 1), ferve); } else { F.tipo = 'nenhuma'; F.q = 0; } }
  let falhando = false; const roda0 = (e) => !e.apagado && !est.morto;
  // tenta dar partida. Motor morto não volta; bateria arriada não gira
  function liga(){ if (est.morto || est.combustivel <= 0 || (efeito.apagado && est.bateria < .03)) return false; efeito.apagado = false; return true; }
  // só para oficina, quando o jogo tiver uma
  function conserta(){ for (const k of ['motor', 'radiador', 'oleo', 'bateria', 'tanque', 'cambio', 'agua', 'nivelOleo', 'combustivel']) est[k] = 1; est.temp = 88; est.direcao = est.folga = 0; est.morto = false; for (const k of ['freio', 'pneu', 'susp', 'roda', 'banda']) est[k].fill(1); est.toe.fill(0); est.cambagem.fill(0); est.farol.fill(1); furo.fill(0); efeito.apagado = efeito.fogo = false; quente = fogoT = 0; calcula(0, {}); }
  // quem já sabe quanto a malha entrou em cada ponto (dano.js) usa isto para furar pneu, soltar roda etc.
  function perdeRoda(i){ est.roda[i] = 0; est.pneu[i] = 0; est.susp[i] = 0; est.freio[i] = 0; calcula(0, {}); }
  function fura(i, vel = .1){ if (est.pneu[i] >= 1) est.pneu[i] = .999; furo[i] = Math.max(furo[i], vel); }
  // tiro: o que a bala encontra por dentro. p e d nos eixos do jogo, dentro do carro; e = força, de 0 a 1. Radiador e tanque furam; no motor ela bate e fica
  function tiro(p, d, e = 1){ const pegou = []; for (const k in P){ const b = P[k]; let a = 0, z = 6, ok = true; for (const [q, u, c, m] of [[p[0], d[0], b.x, b.a], [p[1], d[1], b.y, b.b], [p[2], d[2], b.z, b.c]]){ if (Math.abs(u) < 1e-9){ if (Math.abs(q - c) > m) ok = false; continue; } let s = (c - m - q) / u, f = (c + m - q) / u; if (s > f) [s, f] = [f, s]; a = Math.max(a, s); z = Math.min(z, f); } if (ok && a <= z) pegou.push([a, k]); }
    pegou.sort((a, b) => a[0] - b[0]); const L = []; for (const [, k] of pegou){ if (e < .15) break; L.push(k); const f = { radiador: .30, motor: .07, oleo: .16, bateria: .5, cambio: .05, tanque: .22 }[k]; if (k === 'direcao') est.folga = lim(est.folga + .15 * e, 0, 1); else est[k] = lim(est[k] - f * e, 0, 1); e *= k === 'motor' || k === 'cambio' ? 0 : .6; } calcula(0, {}); return L; }
  // guardar e devolver o estado (jogo salvo, carro que saiu de perto)
  const salva = () => JSON.stringify({ est, furo, apagado: efeito.apagado, fogo: efeito.fogo }), abre = (s) => { const o = JSON.parse(s); for (const k in o.est) if (Array.isArray(o.est[k])) o.est[k].forEach((x, i) => { est[k][i] = x; }); else est[k] = o.est[k]; o.furo.forEach((x, i) => { furo[i] = x; }); efeito.apagado = o.apagado; efeito.fogo = o.fogo; calcula(0, {}); };
  calcula(0, {}); return { bate, tiro, passo, liga, conserta, perdeRoda, fura, salva, abre, est, efeito, nota, caixas: P, rodas: W, get saude(){ return saude(); } };
}
export const saude = (m) => m.saude;
// aplica o efeito no Carro do jogo (paulista/js/veiculo.js). Chamar antes de comando(); devolve o volante já corrigido
export function comandoComDano(m, lado, v){ const e = m.efeito, k = Math.min(1, Math.abs(v || 0) / 3); return lim(lado * e.esterco + e.puxa / 35 * k, -1, 1); }
