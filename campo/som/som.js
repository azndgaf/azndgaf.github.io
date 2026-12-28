// Motor de som do Cr1me Hed1ondo. Módulo puro: sem Three.js, sem DOM. Serve para AudioContext e OfflineAudioContext (testes).
//
//   import { criaSom } from './som.js';
//   const som = await criaSom(AC, { base: 'campo/som/', parede: (ax, ay, az, bx, by, bz) => 0 a 1 });
//   som.lugar({ tipo: 'avenida', largura: 48, altura: 60 });      // refaz o eco quando o jogador muda de rua
//   a cada quadro:  som.ouvinte({ x, y, z, fx, fz, vx, vz, dentro, isola });  som.quadro(dt);
//   som.tiro('pistola', { x, y, z, meu: true });   som.toca('batida-3', { x, y, z, forca: .8 });
//   const m = som.motor('popular', { semente: carro.id });   // tipo, afina e abafa de cada carro: carros-som.json  m.poe({ x, y, z, vx, vz, rpm, carga });  m.para();
//
// Metros, metros por segundo, segundos. X para a direita do mundo, Y para cima, Z para o sul, como no jogo.
export const C_SOM = 343;
const lim = (x, a, b) => x < a ? a : x > b ? b : x, sobe = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }, dB = (d) => Math.pow(10, d / 20);
const sorte = (s) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

/* ---------- mesa: como cada tipo de som se comporta ----------
   ref: até esta distância (m) toca cheio; alcance: some; prio: quem ganha a vaga quando falta voz; max: quantos iguais ao mesmo tempo; eco: quanto vai para a rua */
export const MESA = {
  arma:      { bus: 'efeitos', ref: 14,  alcance: 1500, prio: 10, max: 24, eco: .3 },
  impacto:   { bus: 'efeitos', ref: 3,   alcance: 90,   prio: 6,  max: 8,  eco: .5 },
  capsula:   { bus: 'efeitos', ref: 1.6, alcance: 25,   prio: 3,  max: 5,  eco: .2 },
  batida:    { bus: 'efeitos', ref: 9,   alcance: 400,  prio: 9,  max: 10, eco: .8 },
  pneu:      { bus: 'efeitos', ref: 6,   alcance: 250,  prio: 7,  max: 8,  eco: .5 },
  motor:     { bus: 'motores', ref: 4,   alcance: 220,  prio: 5,  max: 40, eco: .22 },
  rolar:     { bus: 'motores', ref: 5,   alcance: 170,  prio: 3,  max: 14, eco: .3 },
  carro:     { bus: 'efeitos', ref: 2.5, alcance: 60,   prio: 6,  max: 8,  eco: .25 },
  buzina:    { bus: 'efeitos', ref: 7,   alcance: 350,  prio: 7,  max: 6,  eco: .8 },
  sirene:    { bus: 'efeitos', ref: 16,  alcance: 1200, prio: 8,  max: 4,  eco: 1 },
  passo:     { bus: 'efeitos', ref: 1.6, alcance: 35,   prio: 2,  max: 14, eco: .35 },
  luta:      { bus: 'efeitos', ref: 2.5, alcance: 60,   prio: 7,  max: 8,  eco: .3 },
  veiculo:   { bus: 'motores', ref: 8,   alcance: 500,  prio: 6,  max: 8,  eco: .5 },
  chuva:     { bus: 'ambiente', ref: 3,  alcance: 40,   prio: 3,  max: 6,  eco: 0 },
  trovao:    { bus: 'ambiente', ref: 900, alcance: 20000, prio: 8, max: 3, eco: .15 },
  ambiente:  { bus: 'ambiente', ref: 5,  alcance: 120,  prio: 4,  max: 8,  eco: 0 },
  interface: { bus: 'interface', ref: 1, alcance: 1e9,  prio: 10, max: 4,  eco: 0 },
};

/* ---------- contas puras (testadas em teste/som.mjs) ---------- */
// volume pela distância: cheio até ref, cai 6 dB a cada dobra e termina em zero no alcance
export const pelaDistancia = (d, ref, alcance) => d <= ref ? 1 : (ref / d) * (1 - sobe(alcance * .6, alcance, d));
// o ar come o agudo: frequência de corte do filtro a d metros, com ar úmido de cidade
export const corteDoAr = (d) => lim(21000 / (1 + Math.pow(d / 85, 1.25)), 500, 21000);
// Doppler: o = ouvinte, f = fonte, com x, y, z e vx, vy, vz. Devolve o fator da velocidade de reprodução
export function doppler(o, f){ const dx = o.x - f.x, dy = o.y - f.y, dz = o.z - f.z, d = Math.hypot(dx, dy, dz) || 1, vf = ((f.vx || 0) * dx + (f.vy || 0) * dy + (f.vz || 0) * dz) / d, vo = ((o.vx || 0) * dx + (o.vy || 0) * dy + (o.vz || 0) * dz) / d;
  return lim((C_SOM - lim(vo, -120, 120)) / (C_SOM - lim(vf, -120, 120)), .6, 1.6); }
// lado (-1 esquerda, 1 direita) e quanto está atrás (0 a 1). Colado no ouvinte, o som fica no meio
export function direcao(o, x, y, z){ const dx = x - o.x, dz = z - o.z, h = Math.hypot(dx, dz), d = Math.hypot(h, y - o.y); if (h < .05) return { d, lado: 0, atras: 0, h: [0, 0, -1] };
  const n = Math.hypot(o.fx, o.fz) || 1, fx = o.fx / n, fz = o.fz / n, lado = (dx * -fz + dz * fx) / h, frente = (dx * fx + dz * fz) / h; return { d, lado: lado * .92 * sobe(0, 1.5, h), atras: lim(-frente, 0, 1), h: [lado * h / d, (y - o.y) / d, -frente * h / d] }; }
// pesos das gravações de motor vizinhas do giro: crossfade de potência constante, em oitavas
export function pesosDoGiro(giros, rpm){ const n = giros.length, w = new Array(n).fill(0); if (!n) return w; if (rpm <= giros[0]){ w[0] = 1; return w; } if (rpm >= giros[n - 1]){ w[n - 1] = 1; return w; }
  let i = 0; while (rpm > giros[i + 1]) i++; const t = sobe(.15, .85, Math.log(rpm / giros[i]) / Math.log(giros[i + 1] / giros[i])); w[i] = Math.cos(t * Math.PI / 2); w[i + 1] = Math.sin(t * Math.PI / 2); return w; }

/* ---------- eco do lugar ----------
   A resposta ao impulso é calculada, não gravada: cada parede devolve o som com atraso de distância ÷ 343, mais fraco e mais abafado a cada volta. */
export const LUGARES = {
  avenida:  { largura: 48, altura: 55, dura: 3.8, nivel: -4,  perda: .62, abafa: 5200, aberto: .55 },
  rua:      { largura: 14, altura: 30, dura: 2.4, nivel: -2,  perda: .70, abafa: 6000, aberto: .35 },
  beco:     { largura: 5,  altura: 18, dura: 1.4, nivel: -1,  perda: .74, abafa: 6500, aberto: .25 },
  tunel:    { largura: 11, altura: 6,  dura: 4.2, nivel: 4,   perda: .90, abafa: 4200, aberto: 0 },
  interior: { largura: 7,  altura: 3,  dura: .9,  nivel: 1,   perda: .72, abafa: 6500, aberto: 0 },
  garagem:  { largura: 22, altura: 3,  dura: 2.6, nivel: 3,   perda: .84, abafa: 4200, aberto: 0 },
  bairro:   { largura: 12, altura: 7,  dura: 1.5, nivel: -8,  perda: .55, abafa: 6000, aberto: .7 },
  parque:   { largura: 90, altura: 12, dura: 1.8, nivel: -16, perda: .35, abafa: 2600, aberto: .9 },
};
export function ecoDoLugar(sr, op = {}){
  const L = { ...LUGARES[op.tipo || 'avenida'], ...op }, n = Math.ceil(sr * L.dura), S = [new Float32Array(n), new Float32Array(n)], r = sorte(op.semente || 11), W = L.largura, y = lim(op.lado ?? .32, .05, .95) * W;      // y: distância até a parede da esquerda
  // rajada curta: a fachada tem janela, sacada e poste, então o reflexo chega espalhado em alguns milissegundos
  const bate = (c, t, g, ms, corte) => { const i0 = Math.floor(t * sr), m = Math.max(2, Math.floor(ms * sr / 1000)), k = Math.exp(-2 * Math.PI * corte / sr); let l = 0, e = 0; const v = new Float32Array(m); for (let i = 0; i < m; i++){ const w = i === 0 ? 1.5 : (r() * 2 - 1) * Math.exp(-3.2 * i / m); l = l * k + w * (1 - k); v[i] = l; e += l * l; } e = g / Math.sqrt(e || 1); for (let i = 0; i < m && i0 + i < n; i++) if (i0 + i >= 0) S[c][i0 + i] += v[i] * e; };
  // 1) vai e volta entre as duas paredes
  for (let k = 1; k <= 14; k++) for (const c of [0, 1]){ const par = (k >> 1) * 2 * W, dist = k % 2 ? par + 2 * (c ? W - y : y) : par, t = dist / C_SOM; if (t > L.dura * .9 || !dist) continue; const g = Math.pow(L.perda, k) * 10 / (10 + dist); bate(c, t, g, 3 + k * 2.2, L.abafa * Math.pow(.86, k)); bate(1 - c, t + .0006, g * .45, 4 + k * 2.2, L.abafa * .7 * Math.pow(.86, k)); }
  // 2) teto, quando há
  if (!L.aberto) for (let k = 1; k <= 10; k++) for (const c of [0, 1]) bate(c, 2 * k * L.altura / C_SOM + r() * .002, Math.pow(L.perda, k) * .7 * 10 / (10 + 2 * k * L.altura), 2 + k, L.abafa * Math.pow(.88, k));
  // 3) quarteirões ao longe: a rua respondendo em ondas, cada vez mais escuras
  if (L.aberto){ const passo = 55 + W * .6; for (let k = 1; k * 2 * passo / C_SOM < L.dura * .95; k++) for (const c of [0, 1]){ const dist = 2 * passo * k * (.9 + r() * .2); bate(c, dist / C_SOM, .42 * Math.pow(L.perda, k * .55) * 14 / (14 + dist * .35), 24 + 26 * k, L.abafa * .55 * Math.pow(.8, k)); } }
  // 4) cauda difusa: começa quando os reflexos se misturam; T60 pela parede e pela abertura para o céu
  const t0 = Math.max(.012, 1.4 * W / C_SOM), T60 = L.dura * (L.aberto ? .8 : .92), amp = (L.aberto ? .05 * (1 - L.aberto * .6) : .09);
  for (const c of [0, 1]){ let a = 0, b = 0; for (let i = Math.floor(t0 * sr); i < n; i++){ const t = i / sr, f = L.abafa * Math.exp(-1.5 * t / L.dura) * .8, k = 1 - Math.exp(-2 * Math.PI * f / sr); a += ((r() * 2 - 1) - a) * k; b += (a - b) * k; S[c][i] += b * amp * Math.min(1, (t - t0) / .03) * Math.pow(10, -3 * t / T60) * Math.sqrt(sr / 48000); } }
  // tira o grave que embola, fecha o fim e acerta a energia: nivel em dB em relação ao som direto
  let en = 0; for (const s of S){ let x1 = 0, y1 = 0; const k = Math.exp(-2 * Math.PI * 55 / sr); for (let i = 0; i < n; i++){ const o = k * (y1 + s[i] - x1); x1 = s[i]; y1 = o; s[i] = o * Math.min(1, (n - i) / (sr * .1)); en += s[i] * s[i]; } }
  const g = dB(L.nivel) / Math.sqrt(en / 2 || 1); for (const s of S) for (let i = 0; i < n; i++) s[i] *= g; return S;
}

/* ---------- o motor ---------- */
export async function criaSom(AC, op = {}){
  const base = op.base ?? './', lista = op.lista || await (await fetch(base + 'jogo.json')).json(), acaso = op.acaso || Math.random;
  let MAX = op.vozes || 60, RESERVA = Math.round(MAX * .28), HMAX = op.hrtf ?? 8; const opc = { zumbido: 1, eco: 1, ...op.opcoes }, est = { vozes: 0, pico: 0, roubadas: 0, recusadas: 0, virtuais: 0, erros: [], bytes: 0 };
  const EV = new Map(), MOT = new Map(); for (const a of lista){ if (a.motor){ const m = MOT.get(a.motor) || { pe: [], alivio: [] }; m[a.carga].push(a); MOT.set(a.motor, m); } const e = a.evento || a.id; if (!EV.has(e)) EV.set(e, []); EV.get(e).push(a); if (e !== a.id && !EV.has(a.id)) EV.set(a.id, [a]); }
  for (const m of MOT.values()) for (const k of ['pe', 'alivio']) m[k].sort((a, b) => a.giro - b.giro);

  /* saída: barramentos -> ouvido (abafa depois do tiro) -> limitador -> teto */
  const no = (g = 1) => { const n = AC.createGain(); n.gain.value = g; return n; }, filtro = (hz, tipo = 'lowpass', Q = .5) => { const f = AC.createBiquadFilter(); f.type = tipo; f.frequency.value = hz; f.Q.value = Q; return f; };
  const geral = no(op.volume ?? 1), ouvido = filtro(21000), freio = AC.createDynamicsCompressor(), volta = no(dB(-3.4)), teto = AC.createWaveShaper();
  freio.threshold.value = -6; freio.knee.value = 3; freio.ratio.value = 20; freio.attack.value = .001; freio.release.value = .14;
  { const n = 4097, c = new Float32Array(n), a = .72, b = .885; for (let i = 0; i < n; i++){ const x = (i / (n - 1) * 2 - 1), m = Math.abs(x); c[i] = Math.sign(x) * (m < a ? m : a + (b - a) * Math.tanh((m - a) / (b - a))); } teto.curve = c; teto.oversample = '2x'; }
  ouvido.connect(freio); freio.connect(volta); volta.connect(teto); teto.connect(geral); geral.connect(op.destino || AC.destination);
  // cada barramento: entra -> rua (abafa de dentro do carro) -> abaixa (mixagem automática) -> volume do jogador
  const BUS = {}; for (const [k, fora, v] of [['efeitos', 1, 1], ['motores', 1, 1], ['ambiente', 1, 1], ['eco', 1, 1], ['cabine', 0, 1], ['fala', 1, 1], ['musica', 0, 1], ['interface', 0, 1]]){ const e = no(), f = fora ? filtro(21000) : null, a = no(), vol = no(v); if (f){ e.connect(f); f.connect(a); } else e.connect(a); a.connect(vol); vol.connect(k === 'interface' || k === 'musica' ? freio : ouvido); BUS[k] = { e, f, a, vol, baixa: [] }; }
  const O = { x: 0, y: 1.6, z: 0, fx: 0, fz: -1, vx: 0, vy: 0, vz: 0, dentro: false, isola: .3 };

  /* eco: dois convolutores que se revezam, para trocar de rua sem corte */
  const ecoE = no(), ecos = [0, 1].map(() => { const g = no(0), c = AC.createConvolver(); c.normalize = false; ecoE.connect(g); g.connect(c); c.connect(BUS.eco.e); return { g, c, k: '' }; }); let ecoAt = 0, lugarAt = null; const guardaEco = new Map();
  function lugar(l, so){ const L = typeof l === 'string' ? { tipo: l } : l, q = { ...L, largura: L.largura ? Math.round(L.largura / 2) * 2 : undefined }; for (const k in q) if (q[k] === undefined) delete q[k]; const k = JSON.stringify(q); if (!so && k === (lugarAt && lugarAt.k)) return; if (!so) lugarAt = { k, ...LUGARES[q.tipo || 'avenida'], ...q };
    if (!guardaEco.has(k)){ const s = ecoDoLugar(AC.sampleRate, q), b = AC.createBuffer(2, s[0].length, AC.sampleRate); b.getChannelData(0).set(s[0]); b.getChannelData(1).set(s[1]); guardaEco.set(k, b); if (guardaEco.size > 8) guardaEco.delete(guardaEco.keys().next().value); } if (so) return;
    const primeiro = !ecos[ecoAt].k, novo = primeiro ? ecoAt : 1 - ecoAt, t = AC.currentTime; ecos[novo].c.buffer = guardaEco.get(k); ecos[novo].k = k; ecos[novo].g.gain.setTargetAtTime(opc.eco, t, primeiro ? .001 : .25); if (!primeiro) ecos[ecoAt].g.gain.setTargetAtTime(0, t, .25); ecoAt = novo; }

  /* arquivos: baixa sob demanda ou por etapa; guarda decodificado e solta os menos usados acima do limite de memória */
  const buf = new Map(), LIMITE = (op.memoriaMB || 220) * 1048576; let relogio = 0;
  function carrega(a){ let b = buf.get(a.id); if (b){ b.uso = ++relogio; return b.p; } b = { uso: ++relogio, b: null, n: 0 }; buf.set(a.id, b);
    b.p = fetch(base + a.arquivo).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then((x) => new Promise((ok, no_) => { const p = AC.decodeAudioData(x, ok, no_); if (p && p.catch) p.catch(no_); })).then((x) => {
      // MP3 pode chegar com silêncio na frente, conforme o navegador: som curto pula até o começo de verdade
      let i0 = 0; if (!a.loop){ const d = x.getChannelData(0); let p = 0; for (let i = 0; i < d.length; i += 3) p = Math.max(p, Math.abs(d[i])); const l = p * .004, m = Math.min(d.length, x.sampleRate * .08); while (i0 < m && Math.abs(d[i0]) < l) i0++; if (i0 >= m) i0 = 0; }
      b.b = x; b.ini = Math.max(0, i0 / x.sampleRate - .001); b.n = x.length * x.numberOfChannels * 4; est.bytes += b.n; if (est.bytes > LIMITE) solta(); return b; }).catch((e) => { est.erros.push(a.id + ': ' + e.message); buf.delete(a.id); return null; }); return b.p; }
  function solta(){ const usados = new Set(); for (const c of canais) if (c.a) usados.add(c.a.id); for (const [id, b] of [...buf].sort((x, y) => x[1].uso - y[1].uso)){ if (est.bytes < LIMITE * .8) break; if (b.b && !b.fixo && !usados.has(id)){ est.bytes -= b.n; buf.delete(id); } } }
  const etapa = (n) => Promise.all(lista.filter((a) => (a.etapa || 4) <= n).map(carrega));

  /* motor por ciclos (motor-grao.js): os carros mais perto tocam ciclos de uma sessão gravada, na thread de áudio. Sem AudioWorklet, tudo segue nos laços */
  const GR = { max: op.motoresVivos ?? 8, nos: [], B: null, pronto: new Map(), liga: null }, MOTORES = new Set(), nfim = [];
  if (GR.max > 0 && AC.audioWorklet && typeof AudioWorkletNode !== 'undefined') GR.liga = (async () => { try { const [B] = await Promise.all([op.bancos || fetch(base + 'bancos.json').then((r) => r.json()), AC.audioWorklet.addModule(base + 'motor-grao.js')]); GR.B = B; for (let i = 0; i < GR.max + 2; i++){ const n = new AudioWorkletNode(AC, 'motor-grao', { numberOfInputs: 0, outputChannelCount: [1] }); GR.nos.push({ n, rpm: n.parameters.get('rpm'), carga: n.parameters.get('carga'), falha: n.parameters.get('falha'), dono: null }); } } catch (e) { est.erros.push('motor por ciclos: ' + e.message); } })();
  async function banco(tipo){ if (!GR.liga) return null; if (GR.pronto.has(tipo)) return GR.pronto.get(tipo).p; const o = { a: null }; GR.pronto.set(tipo, o); o.p = (async () => { try { await GR.liga; if (!GR.B || !GR.B[tipo] || !GR.nos.length) return null; const d = GR.B[tipo], real = d.usa || tipo; if (d.usa) { if (!await banco(real)) return null; } else { const x = await fetch(base + d.arquivo).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then((q) => new Promise((ok, no_) => { const p = AC.decodeAudioData(q, ok, no_); if (p && p.catch) p.catch(no_); })), y = x.getChannelData(0).slice(), k = x.sampleRate / d.sr; est.bytes += y.length * 4;
        GR.nos[0].n.port.postMessage({ banco: tipo, x: y, m: { sr: x.sampleRate, passo: d.passo * k, trechos: d.trechos.map((t) => ({ ...t, a: Math.round(t.a * k), n: Math.floor(t.n * k) })) } }, [y.buffer]); }
      const a = { id: 'banco-' + tipo, tipo: 'motor', loop: true, ini: 0, fim: 1, ganho: d.ganho, banco: real, corte: d.corte }; buf.set(a.id, { uso: 1e12, b: true, n: 0, fixo: true, p: null }); return o.a = a; } catch (e) { est.erros.push('banco ' + tipo + ': ' + e.message); return null; } })(); return o.p; }
  // o nó do motor vestido de fonte comum, para o resto do som.js não precisar saber a diferença
  function noVivo(v, a){ const N = GR.nos.find((q) => !q.dono); if (!N) return null; const s = { banco: N, playbackRate: { value: 1, dop: 1, setTargetAtTime(x){ this.dop = x; } }, connect(f){ N.n.connect(f); }, disconnect(){ try { N.n.disconnect(); } catch (_) {} N.n.port.postMessage({ para: 1 }); N.dono = null; }, start(){ N.rpm.cancelScheduledValues(0); N.carga.cancelScheduledValues(0); N.rpm.value = v.rpm || 900; N.carga.value = v.carga || 0; N.falha.value = v.falha || 0; N.n.port.postMessage({ tipo: a.banco, semente: v.semente || 1 }); }, stop(t){ nfim.push({ t, s }); }, onended: null }; N.dono = s; return s; }

  /* canais: filtro -> ganho -> lado -> barramento, com envio para o eco. São reaproveitados, nada é criado durante o jogo além da fonte */
  const canais = []; for (let i = 0; i < MAX + 10; i++){ const f = filtro(21000), g = no(0), p = AC.createStereoPanner(), e = no(0); f.connect(g); g.connect(p); f.connect(e); e.connect(ecoE); canais.push({ f, g, p, e, src: null, a: null, dono: null, bus: null, h: null }); }
  // ouvido 3D: os sons importantes mais próximos passam por HRTF, que distingue frente, trás e altura. Os demais só têm lado
  const HR = []; for (let i = 0; i < (op.hrtf ?? 8); i++){ const n = AC.createPanner(); n.panningModel = 'HRTF'; n.distanceModel = 'linear'; n.rolloffFactor = 0; n.positionZ.value = -1; HR.push({ n, livre: true }); } const IMPORTA = { arma: 3, batida: 3, buzina: 2, luta: 2, passo: 2, impacto: 2, sirene: 2, motor: 1, pneu: 1, veiculo: 1 };
  function ouve3d(c, v, d){ const w = v.dois || v.meu ? 0 : IMPORTA[v.tipo] || 0; if (!w || d < 1 || d > (w > 2 ? 400 : 45)) return; const L = HR.filter((h) => h.livre); if (!L.length || HR.length - L.length >= HMAX || (w < 2 && L.length <= 4)) return; c.h = L[0]; c.h.livre = false; }
  const vivos = () => canais.reduce((s, c) => s + (c.src && !c.saindo ? 1 : 0), 0), ultimo = new Map();
  function escolhe(ev, forca){ let L = EV.get(ev); if (!L){ if (!est.erros.includes('sem ' + ev)) est.erros.push('sem ' + ev); return null; } if (L.length > 1 && forca !== undefined){ const q = L.filter((a) => forca >= a.forca[0] - 1e-6 && forca <= a.forca[1] + 1e-6); if (q.length) L = q; } if (L.length === 1) return L[0]; const u = ultimo.get(ev), q = L.filter((a) => a.id !== u), a = q[Math.floor(acaso() * q.length)]; ultimo.set(ev, a.id); return a; }
  // para onde e com que força vai o som v agora. v: { x, y, z, vol, mesa, dois (sem posição), parede }
  function conta(v){ if (v.dois) return { g: v.vol, corte: 21000, lado: 0, e: 0, d: 0 }; const q = direcao(O, v.x, v.y, v.z), M = v.mesa, gd = pelaDistancia(q.d, v.ref || M.ref, v.alcance || M.alcance), o = v.par || 0;
    return { d: q.d, g: v.vol * gd * (1 - .66 * o), corte: Math.min(corteDoAr(q.d), v.abafa || 21000, 21000 * Math.pow(.045, o)) * (1 - .25 * q.atras), lado: q.lado * (1 - .4 * o), h: q.h, e: v.vol * M.eco * (v.eco ?? 1) * Math.pow(gd, .62) * (1 - .25 * o) }; }
  function aplica(c, k, t, tau){ if (c.h && k.h){ const n = c.h.n; [n.positionX, n.positionY, n.positionZ].forEach((p, i) => { if (tau) p.setTargetAtTime(k.h[i], t, tau); else { p.cancelScheduledValues(0); p.setValueAtTime(k.h[i], t); p.value = k.h[i]; } }); } if (tau){ c.g.gain.setTargetAtTime(k.g, t, tau); c.f.frequency.setTargetAtTime(k.corte, t, tau); c.p.pan.setTargetAtTime(k.lado, t, tau); c.e.gain.setTargetAtTime(k.e, t, tau); } else { for (const [p, x] of [[c.g.gain, k.g], [c.f.frequency, k.corte], [c.p.pan, k.lado], [c.e.gain, k.e]]){ p.cancelScheduledValues(0); p.setValueAtTime(x, t); p.value = x; } } }
  function larga(c, s = .015){ if (!c.src || c.saindo) return; c.saindo = true; const t = AC.currentTime; c.g.gain.cancelScheduledValues(t); c.g.gain.setTargetAtTime(0, t, s / 3); c.e.gain.cancelScheduledValues(t); c.e.gain.setTargetAtTime(0, t, s / 3); try { c.src.stop(t + s * 1.6); } catch (_) {} }
  function vaga(nota, mesaId, max){ const iguais = canais.filter((c) => c.src && !c.saindo && c.dono && c.dono.tipo === mesaId); if (iguais.length >= max){ const f = iguais.reduce((a, b) => a.nota < b.nota ? a : b); if (f.nota > nota){ est.recusadas++; return null; } larga(f); est.roubadas++; }
    else if (vivos() >= MAX){ let f = null; for (const c of canais) if (c.src && !c.saindo && (!f || c.nota < f.nota)) f = c; if (!f || f.nota >= nota){ est.recusadas++; return null; } larga(f); est.roubadas++; if (f.dono && f.dono.fonte) f.dono.fonte.canal = null; }
    return canais.find((c) => !c.src) || null; }
  function liga(v, a, b, quando, desde){ const k = conta(v), nota = (v.prio ?? v.mesa.prio) * 1000 * (.02 + k.g * a.ganho) + (v.meu ? 5000 : 0), c = vaga(nota, v.tipo, v.mesa.max); if (!c) return null;
    const s = a.banco ? noVivo(v, a) : AC.createBufferSource(); if (!s) return null; if (!a.banco) s.buffer = b.b; const t = Math.max(AC.currentTime, quando || 0), bus = v.bus || v.mesa.bus; if (c.bus !== bus){ if (c.bus) c.p.disconnect(); c.p.connect(BUS[bus].e); c.bus = bus; } ouve3d(c, v, k.d); if (c.h){ c.g.disconnect(); c.g.connect(c.h.n); c.h.n.connect(BUS[bus].e); }
    aplica(c, k, t); s.playbackRate.value = v.tom * (v.dois ? 1 : doppler(O, v)); if (a.loop && !a.banco){ s.loop = true; s.loopStart = a.ini; s.loopEnd = a.fim; } s.connect(c.f); c.src = s; c.a = a; c.dono = v; c.nota = nota; c.saindo = false; c.t0 = t;
    s.onended = () => { try { s.disconnect(); } catch (_) {} if (c.src === s){ c.src = null; c.a = null; c.dono = null; c.saindo = false; if (c.h){ c.h.n.disconnect(); c.g.disconnect(); c.g.connect(c.p); c.h.livre = true; c.h = null; } } }; a.banco ? s.start() : s.start(t, a.loop ? a.ini + (desde ?? acaso() * (a.fim - a.ini)) : b.ini); if (a.loop && !v.seco){ c.g.gain.setValueAtTime(0, t); c.g.gain.setTargetAtTime(k.g, t, v.entra || .03); }
    est.vozes = vivos(); est.pico = Math.max(est.pico, est.vozes); return c; }
  const novaVoz = (a, p) => { const M = MESA[p.tipo || a.tipo] || MESA.carro, v = { tipo: p.tipo || a.tipo, mesa: M, x: p.x || 0, y: p.y ?? 1, z: p.z || 0, vx: p.vx || 0, vy: p.vy || 0, vz: p.vz || 0, vol: (p.vol ?? 1) * a.ganho, tom: p.tom ?? 1, eco: p.eco, ref: p.ref, alcance: p.alcance, abafa: p.abafa, dois: p.dois || p.x === undefined, bus: p.bus, prio: p.prio, meu: p.meu, entra: p.entra, par: 0 }; if (!v.dois && op.parede && !p.semParede) v.par = lim(op.parede(O.x, O.y, O.z, v.x, v.y, v.z) || 0, 0, 1); return v; };

  // som curto. forca de 0 a 1 escolhe a gravação e o volume; o tom varia um pouco sozinho, para não repetir
  async function toca(ev, p = {}){ const a = typeof ev === 'string' ? escolhe(ev, p.forca) : ev; if (!a) return null; const pedido = AC.currentTime, b = await carrega(a); if (!b || !b.b) return null; if (AC.currentTime - pedido > (p.validade ?? .35)) return null;      // chegou tarde (ainda baixando): melhor calar do que tocar fora de hora
    const v = novaVoz(a, p); v.tom *= 1 + (acaso() * 2 - 1) * (p.varia ?? (a.tipo === 'interface' ? 0 : .035)); if (p.forca !== undefined) v.vol *= .35 + .65 * p.forca; const d = v.dois ? 0 : Math.hypot(v.x - O.x, v.y - O.y, v.z - O.z); return liga(v, a, b, AC.currentTime + (p.atraso || 0) + (d > 12 && !p.semAtraso ? d / C_SOM : 0)); }

  // som contínuo preso a alguma coisa. Fora do alcance ou sem vaga, continua existindo sem gastar voz e volta sozinho
  const fontes = new Set();
  function fonte(ev, p = {}){ const a = typeof ev === 'string' ? escolhe(ev) : ev, f = { a, v: a ? novaVoz(a, p) : null, canal: null, morta: !a, tom: p.tom ?? 1, vol: p.vol ?? 1, nasce: AC.currentTime,
      poe(q){ if (f.morta) return f; const v = f.v; for (const k of ['x', 'y', 'z', 'vx', 'vy', 'vz']) if (q[k] !== undefined) v[k] = q[k]; if (q.vol !== undefined) f.vol = q.vol; if (q.tom !== undefined) f.tom = q.tom; v.vol = f.vol * a.ganho; v.tom = f.tom; return f; },
      para(s = .12){ if (f.morta) return; f.morta = true; fontes.delete(f); if (f.canal && f.canal.dono === f.v) larga(f.canal, s); f.canal = null; } }; if (a){ f.v.fonte = f; f.v.seco = false; fontes.add(f); carrega(a); } return f; }

  /* ambiente: laços sem posição que se cruzam. ambiente({ 'paulista-dia': 1, 'chuva-asfalto': .5 }) */
  const camas = new Map(); function ambiente(alvo, s = 2.5){ for (const [k, c] of camas) if (!alvo[k]){ c.f.poe({ vol: 0 }); c.tau = s / 3; c.morre = AC.currentTime + s * 2; } for (const k in alvo){ let c = camas.get(k); if (!c){ c = { f: fonte(k, { dois: true, vol: 0, meu: true }), tau: s / 3 }; if (c.f.morta) continue; camas.set(k, c); } c.morre = 0; c.tau = s / 3; c.f.tau = s / 3; c.f.poe({ vol: alvo[k] }); } }

  /* motor de carro ou moto: até duas gravações vizinhas de giro em cada camada (pé embaixo e aliviando) */
  function motor(tipo, p = {}){ const M = MOT.get(tipo); if (!M){ est.erros.push('sem motor ' + tipo); return { poe(){ return this; }, para(){} }; } const r = sorte((p.semente || 1) * 7919), des = (p.afina || 1) * (1 + (r() * 2 - 1) * .03), anda = new Map(); let treme = 0, carga = 0, vai = null, vivo = true, rola = null; banco(tipo).then((a) => { m.vivoA = a; });
    const m = { tipo, vivoA: null, perto: !!p.meu, meu: p.meu, get d(){ return vai && vai.x !== undefined ? Math.hypot(vai.x - O.x, (vai.y || 0) - O.y, vai.z - O.z) : 0; }, get vozes(){ return anda.size; }, poe(q){ if (!vivo) return m; const antes = vai || q; vai = { ...antes, ...q }; carga += (lim(vai.carga || 0, 0, 1) - carga) * .25; treme += ((r() * 2 - 1) - treme) * .12; const rpm = Math.max(300, vai.rpm) * (1 + treme * .012 * (1 - sobe(900, 2200, vai.rpm)));
        const quer = new Map(), A = m.perto && m.vivoA; if (A) quer.set(A, 1); else for (const k of ['pe', 'alivio']){ const L = M[k]; if (!L.length) continue; const outro = M[k === 'pe' ? 'alivio' : 'pe'].length, gc = !outro ? .6 + .4 * carga : k === 'pe' ? Math.sin(carga * Math.PI / 2) : Math.cos(carga * Math.PI / 2) * .8; pesosDoGiro(L.map((a) => a.giro), rpm).forEach((w, i) => { if (w * gc > (p.meu ? .02 : .13)) quer.set(L[i], w * gc); }); }
        const cheio = (vai.vol ?? 1) * (.55 + .45 * sobe(700, 5200, rpm)) * (.8 + .2 * carga); for (const [a, w] of quer){ let f = anda.get(a); if (!f){ f = fonte(a, { ...vai, vol: 0, bus: vai.cabine ? 'cabine' : undefined, meu: p.meu, eco: p.eco }); f.tau = .03; if (f.v){ f.v.abafa = Math.min(p.abafa || 21000, a.corte || 21000); f.v.semente = (p.semente || 1) + 1; } anda.set(a, f); } f.quer = 1; f.poe({ x: vai.x, y: vai.y, z: vai.z, vx: vai.vx, vy: vai.vy, vz: vai.vz, vol: w * cheio, tom: a.banco ? 1 : lim(rpm / a.giro, .5, 2) * des }); if (a.banco && f.v){ f.v.rpm = Math.max(300, vai.rpm) * des; f.v.carga = lim(vai.carga || 0, 0, 1); f.v.falha = lim(vai.falha || 0, 0, 1); } }
        // pneu no asfalto: cresce com a velocidade (cerca de 9 dB a cada vez que ela dobra) e fica de fora na cabine
        const kv = Math.hypot(vai.vx || 0, vai.vz || 0); if (p.pneu !== false && !vai.cabine && EV.has('pneu-asfalto')){ if (kv > 1.5 && !rola) rola = fonte('pneu-asfalto', { ...vai, y: .15, vol: 0, tipo: 'rolar' }); if (rola){ rola.poe({ x: vai.x, y: .15, z: vai.z, vx: vai.vx, vz: vai.vz, vol: .95 * Math.pow(Math.min(kv, 34) / 14, 1.5) * (p.pesoPneu || 1), tom: (.84 + .3 * sobe(4, 30, kv)) * (1 + (des - 1) * .6) }); if (kv < .8){ rola.para(.3); rola = null; } } }
        for (const [a, f] of anda) if (!quer.has(a)){ f.para(.1); anda.delete(a); } return m; }, para(s = .25){ vivo = false; MOTORES.delete(m); if (rola) rola.para(s); for (const f of anda.values()) f.para(s); anda.clear(); } }; MOTORES.add(m); return m; }

  /* mixagem que abaixa: cada pedido é { db, ataque, segura, solta }; vale o mais fundo */
  function abaixa(bus, db_, ataque, segura, volta_){ const t = AC.currentTime; for (const b of [].concat(bus)) BUS[b].baixa.push({ db: db_, t0: t, ataque, ate: t + ataque + segura, volta: volta_ }); mistura(t); }
  const nivelBaixa = (q, t) => t < q.t0 + q.ataque ? q.db * lim((t - q.t0) / q.ataque + .5, 0, 1) : t < q.ate ? q.db : q.db * (1 - sobe(0, q.volta, t - q.ate));
  function mistura(t){ for (const k in BUS){ const B = BUS[k]; if (B.baixa.length || B.at){ let m = 0, rapido = .25; for (const q of B.baixa){ const d = nivelBaixa(q, t); if (d < m){ m = d; rapido = t < q.t0 + q.ataque * 2 ? q.ataque / 3 : .05; } } B.baixa = B.baixa.filter((q) => t < q.ate + q.volta); B.at = m < -.05; B.a.gain.setTargetAtTime(dB(m), t, rapido); } } }
  const falando = (seg) => abaixa(['ambiente', 'motores', 'efeitos', 'musica'], -5, .12, seg, .6);

  /* ouvido depois do tiro: abafa o mundo por instantes e deixa um zumbido baixo. O zumbido é o único som feito por cálculo que se ouve direto */
  let dose = 0, zum = null, abafado = 0; function machuca(q){ dose = Math.min(1, dose + q); abafado = Math.max(abafado, q); if (!opc.zumbido) return; if (!zum){ const g = no(0); g.connect(geral); zum = { g, n: [[5870, 1], [5893, .7], [8240, .35]].map(([hz, v]) => { const o = AC.createOscillator(), a = no(v); o.frequency.value = hz; o.connect(a); a.connect(g); o.start(); return o; }) }; } }

  // fachadas: cada parede devolve o estampido como se houvesse outro atirador atrás dela (fonte espelhada). O atraso, o lado e o volume saem da distância.
  // Diga onde elas estão com fachadas([{ eixo: 'z', em: -23 }, { eixo: 'z', em: 23 }, ...]); sem isso, vale a largura do lugar em volta do ouvinte
  let FACHADAS = null; const fachadas = (l) => { FACHADAS = l && l.length ? l : null; };
  function rebate(arma, p){ const L = lugarAt; if (!L || !L.aberto || L.aberto > .8 || opc.rebate === 0) return; const sx = p.x ?? O.x, sy = p.y ?? 1.4, sz = p.z ?? O.z, m = L.largura / 2, F = FACHADAS || [{ eixo: 'z', em: O.z - m }, { eixo: 'z', em: O.z + m }], I = [];
    const lado = (f, v) => Math.sign(v - f.em) || 1, vê = (f) => lado(f, f.eixo === 'x' ? O.x : O.z) === lado(f, f.eixo === 'x' ? sx : sz);
    for (const f of F){ if (!vê(f)) continue; const a = f.eixo === 'x' ? { x: 2 * f.em - sx, z: sz } : { x: sx, z: 2 * f.em - sz }; I.push({ ...a, q: .62 }); for (const g of F){ if (g === f || g.eixo !== f.eixo || lado(g, f.em) !== lado(g, f.eixo === 'x' ? O.x : O.z)) continue; const b = f.eixo === 'x' ? { x: 2 * g.em - a.x, z: a.z } : { x: a.x, z: 2 * g.em - a.z }; I.push({ ...b, q: .4 }); } }
    // esquinas e recuos dos dois lados da avenida: chegam depois, mais fracos e com menos agudo
    if (L.largura > 20) for (const k of [-1, 1]) I.push({ x: sx + k * (120 + acaso() * 90), z: O.z + (acaso() - .5) * m, q: .5, longe: true });
    I.map((i) => ({ ...i, d: Math.hypot(i.x - O.x, i.z - O.z) })).filter((i) => i.d > 5 && i.d < 420).sort((a, b) => a.d - b.d).slice(0, op.rebates ?? 6).forEach((i) => toca(arma + (i.d > 26 ? '-longe' : '-tiro'), { x: i.x, y: sy + 3, z: i.z, vol: (p.vol ?? 1) * i.q * .8 * (opc.rebate ?? 1), ref: 17, abafa: i.longe ? 2600 : 5200, eco: .35, varia: .05, atraso: i.d <= 12 ? i.d / C_SOM : 0, semParede: true })); }
  // tiro completo: estalo e corpo de perto, versão de longe, eco da rua, mixagem e ouvido. meu: quem atira é o jogador
  function tiro(arma, p = {}){ const d = p.meu ? .6 : Math.hypot(p.x - O.x, (p.y ?? 1.4) - O.y, p.z - O.z), perto = 1 - sobe(45, 170, d), longe = sobe(30, 130, d), fechado = lugarAt && !lugarAt.aberto ? 1.6 : 1, o = { ...p, varia: .02 };
    if (perto > .02) toca(arma + '-tiro', { ...o, vol: (p.vol ?? 1) * perto, meu: p.meu }); if (longe > .02) toca(arma + '-longe', { ...o, vol: (p.vol ?? 1) * longe, ref: 60 }); if (d < 220 && !p.silenciador && p.rebate !== false) rebate(arma, p);
    if (d < 140){ const f = 1 - sobe(20, 140, d); abaixa(['ambiente', 'motores', 'musica'], -12 * f, .015, .18, 1.5); } if (d < 5 && !p.silenciador) machuca(.16 * fechado * (1 - d / 6)); if (p.capsula !== false && (p.meu || d < 18)) capsula({ calibre: arma === 'calibre12' ? '12' : arma === 'fuzil762' ? '7,62' : '9mm', ...p }); }
  function capsula(p){ const cal = p.calibre || '9mm', piso = p.piso || 'concreto', a = acaso() * 6.28; toca(`capsula-${piso}`, { x: (p.x ?? O.x) + Math.cos(a) * .9, y: .05, z: (p.z ?? O.z) + Math.sin(a) * .9, atraso: .38 + acaso() * .22, tom: cal === '7,62' ? .86 : cal === '12' ? .62 : 1, ...(cal === '12' ? { vol: .25, abafa: 1500 } : { vol: .42 }), validade: 1 }); }
  // bala passando: x0 a x1 é o caminho. Só estala se for mais rápida que o som e passar a menos de 12 m do ouvido
  function bala(x0, y0, z0, x1, y1, z1, vel = 380){ const dx = x1 - x0, dy = y1 - y0, dz = z1 - z0, L = Math.hypot(dx, dy, dz) || 1, u = lim(((O.x - x0) * dx + (O.y - y0) * dy + (O.z - z0) * dz) / (L * L), 0, 1), x = x0 + dx * u, y = y0 + dy * u, z = z0 + dz * u, d = Math.hypot(x - O.x, y - O.y, z - O.z); if (u <= .02 || u >= .999 || d > 12 || vel < C_SOM * 1.02) return false;
    toca('bala-passa', { x, y, z, vol: 1 / (1 + d * .35), atraso: u * L / vel + d / C_SOM, semAtraso: true, semParede: true }); return true; }

  function ouvinte(q){ Object.assign(O, q); }
  let dentroAt = null, isolaAt = -1, abertoAt = 0, vez = 0; function quadro(dt = .016){ const t = AC.currentTime;
    if (O.dentro !== dentroAt || Math.abs(O.isola - isolaAt) > .02 || Math.abs((O.aberto || 0) - abertoAt) > .02){ dentroAt = O.dentro; isolaAt = O.isola; abertoAt = O.aberto || 0; const ab = Math.sqrt(abertoAt), fecha = 1900 * Math.pow(.38, O.isola), hz = O.dentro ? fecha * Math.pow(12000 / fecha, ab) : 21000, v = O.dentro ? dB((-5 - 9 * O.isola) * (1 - .75 * ab)) : 1; for (const k in BUS) if (BUS[k].f){ BUS[k].f.frequency.setTargetAtTime(hz, t, .06); BUS[k].e.gain.setTargetAtTime(v, t, .06); } }
    // parede: poucas consultas por quadro, em rodízio
    for (let i = nfim.length; i--;) if (t >= nfim[i].t){ const q = nfim.splice(i, 1)[0].s; if (q.onended) q.onended(); }
    // quem está mais perto toca por ciclos; quem já toca só perde a vez para alguém bem mais perto
    if (GR.nos.length){ const q = [...MOTORES].filter((m) => m.vivoA).sort((a, b) => (a.meu ? -1 : a.d * (a.perto ? .75 : 1)) - (b.meu ? -1 : b.d * (b.perto ? .75 : 1))); q.forEach((m, i) => { m.perto = i < GR.max; }); }
    const L = [...fontes]; if (op.parede) for (let i = 0; i < Math.min(8, L.length); i++){ const f = L[vez++ % L.length], v = f.v; if (!v.dois) v.par = lim(op.parede(O.x, O.y, O.z, v.x, v.y, v.z) || 0, 0, 1); }
    // contínuos: quem merece voz ganha, quem perdeu fica calado sem gastar
    for (const f of L){ const v = f.v, k = conta(v); f.k = k; f.nota = (v.prio ?? v.mesa.prio) * 1000 * k.g + (v.meu ? 5000 : 0); if (f.canal && f.canal.dono !== v) f.canal = null; }
    // vagas: contínuos usam até MAX menos a reserva dos curtos; quem já toca tem vantagem de 25%, para não ficar entrando e saindo
    let virt = 0, livres = MAX - RESERVA; const porTipo = {}; for (const f of L) f.pos = f.nota * (f.canal ? 1.25 : 1); L.sort((a, b) => b.pos - a.pos); for (const f of L){ const v = f.v, c = f.canal, n = porTipo[v.tipo] = (porTipo[v.tipo] || 0) + 1, cabe = v.meu || (livres > 0 && n <= v.mesa.max); if (cabe && (f.k.g >= .0008 || v.meu)) livres--; if (c){ if (!cabe || (f.k.g < .0008 && !v.meu)){ larga(c, .05); f.canal = null; virt++; continue; } const tau = f.tau || .035; aplica(c, f.k, t, tau); c.nota = f.nota * 1.15; c.src.playbackRate.setTargetAtTime(v.tom * (v.dois ? 1 : doppler(O, v)), t, .03); if (c.src.banco){ c.src.banco.rpm.setTargetAtTime(v.rpm * c.src.playbackRate.dop, t, .015); c.src.banco.carga.setTargetAtTime(v.carga, t, .02); c.src.banco.falha.value = v.falha || 0; } }
      else { const b = buf.get(f.a.id); if (!b || !b.b){ if (!b) carrega(f.a); virt++; continue; } if (!cabe || (f.k.g < .0015 && !v.meu)){ virt++; continue; } f.canal = liga(v, f.a, b); if (!f.canal) virt++; } }
    for (const [k, c] of camas) if (c.morre && t > c.morre){ c.f.para(.2); camas.delete(k); }
    // curtos em movimento seguem o ouvinte
    for (const c of canais) if (c.src && !c.saindo && c.dono && !c.dono.fonte && !c.dono.dois && t > c.t0 + .02) aplica(c, conta(c.dono), t, .05);
    mistura(t); if (dose > .001 || abafado > .001){ dose *= Math.exp(-dt / 2.2); abafado *= Math.exp(-dt / .9); const a = lim(abafado * 3.2, 0, 1); ouvido.frequency.setTargetAtTime(21000 * Math.pow(.11, a), t, .04); if (zum) zum.g.gain.setTargetAtTime(Math.min(.0085, dose * .012) * opc.zumbido, t, .15); } else if (zum) zum.g.gain.setTargetAtTime(0, t, .3);
    est.vozes = vivos(); est.pico = Math.max(est.pico, est.vozes); est.virtuais = virt; }

  lugar(op.lugar || { tipo: 'avenida' });
  // aperta ou solta com o jogo andando: menos vozes, menos motores ao vivo, menos ouvido 3D. Nunca passa do que foi criado no começo
  const V0 = MAX, M0 = GR.max; function limite({ vozes = V0, motores = M0, hrtf = HR.length } = {}){ MAX = Math.min(V0, vozes); RESERVA = Math.round(MAX * .28); GR.max = Math.min(M0, motores); HMAX = Math.min(HR.length, hrtf); return { vozes: MAX, motores: GR.max, hrtf: HMAX }; }
  return { AC, lista, est, opcoes: opc, limite, bus: BUS, carrega: (id) => Promise.all((EV.get(id) || []).map(carrega)), etapa, lugar, preparaLugar: (l) => lugar(l, true), ouvinte, quadro, toca, fonte, motor, ambiente, tiro, capsula, bala, fachadas, get ouvido3d(){ return HR.filter((h) => !h.livre).length; }, abaixa, falando, machuca, preparaMotor: banco, get motoresVivos(){ return GR.nos.filter((n) => n.dono).length; }, eventos: () => [...EV.keys()], motores: () => [...MOT.keys()],
    // para ligar as vozes e a música que já existem no jogo: fala.connect(som.entrada('fala'))
    entrada: (b) => BUS[b].e, volume(b, x){ (b === 'geral' ? geral : BUS[b].vol).gain.setTargetAtTime(x, AC.currentTime, .05); }, calaTudo(){ for (const f of [...fontes]) f.para(.05); camas.clear(); for (const c of canais) larga(c, .05); } };
}
