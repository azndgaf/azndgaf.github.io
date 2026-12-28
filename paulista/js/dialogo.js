// O nosso personagem fala (recados CV, DU e DW): conversa em até três etapas com quem passa (tecla E) e pensamentos que só o jogador ouve.
// Falas do jogador: data/falas_<personagem>.json, gravadas em assets/voz/<personagem>/. Respostas: data/respostas.json, gravadas em assets/voz/respostas/ (cada pessoa usa sempre a mesma voz).
// A fala do jogador não tem posição no espaço (centro, um pouco mais de grave); a resposta vem 250 a 400 ms depois, presa a quem fala. Nada aqui usa nome real.
import { VELHOS, MADUROS } from './gerador.js?v=67';
const VOZ = 'assets/voz/', VINTE = 20 * 60000;
// quem é mais velho entre os avatares (julgado pelas fichas): só eles usam as vozes de idoso, e só elas
// jeito de falar (js/falas.js): que situação do jeito responde a cada chave de resposta
const DO_JEITO = { cq: 'cumprimenta', cn: 'cumprimenta', cf: 'pressa', ch: 'chuva', ia: 'insulto1', ib: 'insulto2', ic: 'insulto3', dq: 'despede' };
// assunto de cada fala de conversar do jogador: chave da resposta e quando cabe. s = situação (ver sit() no main.js)
const manha = (s) => s.h >= 5 && s.h < 12, tarde = (s) => s.h >= 12 && s.h < 18, noite = (s) => s.h >= 18 || s.h < 5, tardeNoite = (s) => s.h >= 14 || s.h < 5, chove = (s) => s.chuva > .3, seco = (s) => s.chuva <= .3;
const ASSUNTO = { c001: ['cq'], c002: ['cq'], c003: ['cq'], c004: ['cq', manha], c005: ['cq', tarde], c006: ['cq', noite], c009: ['cq'], c010: ['cq'],
  c011: ['ch', chove], c012: ['ch', chove], c013: ['ch', chove], c016: ['ch', chove], c017: ['ca', (s) => s.temp >= 27], c018: ['ca', (s) => s.temp >= 27], c019: ['ca', (s) => s.temp >= 27 && s.sol], c021: ['cg', (s) => s.temp <= 16], c022: ['cg', (s) => s.temp <= 16],
  c061: ['cl'], c062: ['cl'], c066: ['cl'], c059: ['cd', seco], c055: ['cv', seco], c060: ['cv'], c035: ['ct', (s) => s.h >= 14 && s.h < 19 && s.dia % 6], c038: ['ct', (s) => s.h >= 18 && s.dia % 6], c041: ['ct', tardeNoite],
  c025: ['cb', (s) => s.h >= 5 && s.h < 9.5], c029: ['cm', (s) => s.h >= 11.3 && s.h < 14.5], c030: ['cr', (s) => s.h >= 10.5 && s.h < 14.5], c031: ['cr', (s) => s.h >= 10.5 && s.h < 14.5], c037: ['ck', (s) => s.h >= 13.5 && s.h < 18], c023: ['ck', (s) => s.temp <= 16] };
const NO_PONTO = { c043: ['cp'], c044: ['cp'], c046: ['cp'] }, VENDEDOR = { c049: ['va'], c050: ['vp'], c051: ['vd'], c052: ['vb'], c054: ['vt'] };
// segunda fala de conversa ("continuar"): só as que respondem ao que a pessoa acabou de dizer. c = 'conjunto' quando vale para um grupo de voz só
const SEGUE = { cq: ['c079', 'c080', 'c081', 'c082'], cn: ['c098'], ch: ['c083', 'c084'], ca: ['c085', 'c086'], cg: ['c087'], cl: ['c067', 'c073'], cd: ['c067', 'c073'], cp: ['c088', 'c089'], cv: ['c090', 'c091'], ct: ['c076', 'c092'], cb: ['c093', 'c094'], cm: ['c095', 'c096'], ck: ['c097'], cr: ['c073'],
  va: ['c100'], vp: ['c101'], vd: ['c101'], vb: ['c101'], vt: ['c067', 'c074'], cs: ['c071', 'c077', 'c102'] };
const VERAO = (s) => s.mes === 12 || s.mes <= 2;
const TCHAU = { d001: (s) => s.vendedor, d005: noite, d006: (s) => s.h < 12 && s.h >= 5, d010: tarde, d011: noite, d014: (s) => s.h >= 11 && s.h < 13.5, d015: (s) => s.h >= 17, d018: chove, d019: (s) => s.dia === 5, d007: (s) => s.dica, d025: (s) => s.brigou, d021: (s) => !s.brigou, d016: (s) => !s.brigou, d009: null, d002: null, d003: null, d004: (s) => !s.brigou, d008: null, d012: null, d013: (s) => !s.brigou, d017: (s) => s.dica, d020: null, d022: null, d023: (s) => !s.brigou, d024: null };
const SO_ESBARRAO = new Set(['s002', 's004', 's010', 's011', 's020']);      // desculpas de quem trombou: não servem depois de um insulto
// opções depois de cada caminho (tabela do recado CV 2)
const OPCOES = { '': ['C', 'I'], C: ['C', 'I', 'D'], I: ['I', 'A', 'S', 'D'], CC: ['C', 'I', 'D'], CI: ['I', 'S', 'D'], IA: ['C', 'I', 'D'], IS: ['C', 'D'], II: ['I', 'A', 'D'] };
const NUMERO = { C: 1, I: 2, A: 3, S: 4, D: 5 };      // cada atitude tem sempre o mesmo número, em todas as etapas (recado DX a)
const ROTULO = { C: ['Conversar', 'Continuar a conversa'], I: ['Insultar', 'Insultar de novo'], A: ['Acalmar'], S: ['Pedir desculpa'], D: ['Despedir-se'] };
const lim = (v, a, b) => Math.max(a, Math.min(b, v)), um = (l) => l[Math.floor(Math.random() * l.length)], espera = (s) => new Promise((ok) => setTimeout(ok, s * 1000));

export function fazDialogo({ life, som, sit, legenda, menu, base = '', personagem = 'jogador', jeito = null }){
  const est = { personagem, prontos: 0, falhas: [], faladas: 0, respostas: 0, pensamentos: 0, ultima: null, registro: [] };
  let nivel = 1, F = null, R = null, D = null, grupos = null; const arquivos = new Map();
  let ouvidas = {}; try { ouvidas = JSON.parse(localStorage.getItem('paulista-dialogo') || '{}') || {}; } catch (e) { ouvidas = {}; }
  const guarda = (id) => { ouvidas[id] = Date.now(); try { localStorage.setItem('paulista-dialogo', JSON.stringify(ouvidas)); } catch (e) { /* vale só nesta visita */ } };
  // sorteio sem repetição: primeiro o que nunca tocou; depois o mais antigo, se já passou de 20 minutos (forca = aceita repetir quando não há outra saída)
  const sorteia = (ids, forca) => { const n = ids.filter((i) => !ouvidas[i]); if (n.length) return um(n); const v = ids.filter((i) => forca || Date.now() - ouvidas[i] > VINTE).sort((a, b) => ouvidas[a] - ouvidas[b]); return v[0] || null; };
  const carrega = () => Promise.all([fetch(`${base}data/falas_${personagem}.json`).then((r) => r.json()), fetch(base + 'data/respostas.json').then((r) => r.json())]).then(([a, b]) => { F = {}; for (const f of a.falas) F[f.id] = f; nivel = a.voz.ganho || 1; R = b; grupos = { m: [], f: [] }; for (const g of R.grupos) for (const v of g.vozes) grupos[v.sexo].push({ id: g.id, g, idoso: v.idade === 'idoso' }); est.prontos = 1; }).catch((e) => est.falhas.push('textos: ' + e));
  const pronto = carrega(); let TAB = {}; fetch(base + 'data/vozes_ganho.json').then((r) => r.json()).then((j) => { TAB = j; }).catch(() => {});      // um ganho por gravação (campo/som, diretor de som): todas chegam ao mesmo volume

  // ---------- som
  const baixa = (arq) => { const s = som(); if (!s.AC) return Promise.resolve(null); if (!arquivos.has(arq)) arquivos.set(arq, fetch(base + VOZ + arq).then((r) => { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); }).then((b) => s.AC.decodeAudioData(b)).catch((e) => { est.falhas.push(arq + ' ' + e.message); arquivos.delete(arq); return null; })); return arquivos.get(arq); };
  const segundos = (t) => .9 + t.length * .062;          // sem gravação ou sem som: tempo de leitura
  let eco = null;
  function salinha(AC){ if (eco && eco.AC === AC) return eco.no; const n = Math.round(AC.sampleRate * .55), b = AC.createBuffer(2, n, AC.sampleRate); for (let c = 0; c < 2; c++){ const d = b.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / AC.sampleRate / .1); } const no = AC.createConvolver(); no.buffer = b; eco = { AC, no }; return no; }
  // modo: 'eu' (centro, seco, mais grave), 'pensa' (centro, abafado, eco curto) ou uma pessoa (som preso a ela). Devolve a duração quando o som começou
  async function fala(arq, texto, modo, ganho = 1){
    const s = som(), buf = s.ligado ? await Promise.race([baixa(arq), espera(2.5).then(() => null)]) : null; if (!buf) return { dur: segundos(texto), comVoz: false };
    const AC = s.AC, src = AC.createBufferSource(); src.buffer = buf;
    if (modo === 'eu' || modo === 'pensa'){ const g = AC.createGain(), f = AC.createBiquadFilter(); f.type = 'lowshelf'; f.frequency.value = 190; f.gain.value = 3; src.connect(f);
      if (modo === 'eu'){ g.gain.value = .95 * (TAB[arq] || nivel); f.connect(g).connect(s.lim || s.geral); }
      else { const a = AC.createBiquadFilter(), m = AC.createGain(); a.type = 'lowpass'; a.frequency.value = 4200; f.connect(a); g.gain.value = .72 * (TAB[arq] || nivel); a.connect(g).connect(s.lim || s.geral); m.gain.value = .15 * (TAB[arq] || nivel); a.connect(m).connect(salinha(AC)).connect(s.geral); } }
    else { const pan = AC.createPanner(); pan.panningModel = 'equalpower'; pan.distanceModel = 'inverse'; pan.refDistance = 2.4; pan.rolloffFactor = 1.4; pan.maxDistance = 60; const pos = () => { if (pan.positionX){ pan.positionX.value = modo.x; pan.positionY.value = 1.6; pan.positionZ.value = modo.z; } else pan.setPosition(modo.x, 1.6, modo.z); }; pos(); const g = AC.createGain(); g.gain.value = 1.15 * (TAB[arq] || ganho); src.connect(g).connect(pan).connect(s.voz || s.rua); if (s.boca) s.boca(g, modo, buf.duration); const t = setInterval(pos, 60); src.onended = () => clearInterval(t); }
    src.start(); return { dur: buf.duration, comVoz: true };
  }

  // ---------- quem é a pessoa: grupo de voz fixo e humor de -2 a 2
  function pessoa(i){
    const p = life.peds[i]; if (p.dlg) return p.dlg; const sx = life.people && life.people.assado !== undefined ? life.people.sexo(i) : 'm', av = life.people && life.people.avatar ? life.people.avatar(i) : '', f = p.ficha || {}, s = sit(i);
    let L = grupos[sx].filter((g) => VELHOS.has(av) ? g.idoso : MADUROS.has(av) ? (g.idoso && g.id !== 'g05') || !g.idoso : !g.idoso); if (p.vendedor){ const v = L.filter((g) => g.g.falas.va); L = v.length ? v : grupos[sx].filter((g) => g.g.falas.va); }
    const nj = jeito && !p.vendedor ? (jeito.paraConversa || jeito.dele)(i) : null, gj = nj && jeito.dados && jeito.dados.jeitos[nj.jeito].grupo[sx], g = (gj && grupos[sx].find((x) => x.id === gj)) || L[(i * 7 + 3) % L.length], humor = lim(Math.round(((f.sociavel ?? .5) - .42) * 3.4 - ((f.pressa ?? 0) > .75 ? .8 : 0) - (s.chuva > .5 ? .4 : 0) + (p.vendedor ? 1 : 0)), -1, 2);
    return p.dlg = { sx, g, jeito: nj && nj.jeito, usadas: new Set(), humor, insultos: 0, amiga: false, brava: false, idoso: g.idoso, calmo: f.sociavel ?? .5, medo: f.medroso ?? .5 };
  }
  const textoDe = (q, k) => (q.sx === 'f' && q.g.g.fem[k]) || q.g.g.falas[k], arqDe = (q, k) => `respostas/${q.g.id}_${q.sx}_${k}.opus`, rotuloDe = (p, q) => p.vendedor ? 'Ambulante' : (q.sx === 'f' ? 'Mulher' : 'Homem');
  const chave = (q, nomes, forca) => { const l = nomes.filter((k) => q.g.g.falas[k] && !q.usadas.has(k)); if (!l.length) return null; const s = sorteia(l.map((k) => q.g.id + q.sx + '_' + k), forca !== false); return s && s.split('_')[1]; };

  // resposta garantida: tenta cada lista com falas que a pessoa ainda não usou; se todas já foram, repete a que o jogador ouviu há mais tempo. Nunca devolve fala que não existe.
  const resp = (q, ...listas) => { for (const l of listas){ const k = chave(q, l); if (k) return k; } const id = (k) => q.g.id + q.sx + '_' + k; return listas.flat().filter((k) => q.g.g.falas[k]).sort((a, b) => (ouvidas[id(a)] || 0) - (ouvidas[id(b)] || 0))[0] || null; };

  // escolhe a fala do jogador e a resposta para um ato, sem tocar nada (assim dá para baixar antes)
  // a pessoa responde do jeito dela quando há fala do jeito que ainda não se ouviu; se não há, vale a resposta de sempre, na mesma voz
  function prepara(ato){ const x = prepara0(ato); if (x && x.k && jeito && !(x.k.startsWith('ic') && x.foge)){ const s = DO_JEITO[x.k.replace(/\d+$/, '')], n = D.passos.length; if (s && !(s === 'cumprimenta' && n)) x.j = jeito.resposta(D.i, s); } return x; }
  function prepara0(ato){
    const p = life.peds[D.i], q = D.q, s = sit(D.i), n = D.passos.length, minhas = (pre, ok) => sorteia(Object.keys(F).filter((id) => id[0] === pre && !D.minhas.has(id) && (!ok || ok(id))), true);
    s.vendedor = !!p.vendedor; s.brigou = q.insultos > 0; s.dica = !!D.dica;
    if (ato === 'C'){
      if (p.crianca) return { ato, eu: sorteia(['c001', 'c002', 'c009'], true), k: null, humor: 0 };                            // criança não responde com voz: só para e olha, junto do adulto
      if (n && D.passos[n - 1] === 'C'){ let ops2 = SEGUE[D.assunto] || SEGUE.cs; if (D.assunto === 'cm' && q.g.id === 'g05') ops2 = ['c068']; const eu = minhas('c', (id) => ops2.includes(id) && (id !== 'c085' || VERAO(s))); return { ato, eu, assunto: 'cs', k: resp(q, ['cs1', 'cs2']), humor: 1 }; }
      if (q.brava || q.humor <= -2){ const eu = minhas('c', (id) => ASSUNTO[id] && ASSUNTO[id][0] === 'cq' && (!ASSUNTO[id][1] || ASSUNTO[id][1](s))); return { ato, eu, k: resp(q, ['cf']), humor: 0, fim: true }; }
      const T = p.vendedor ? { ...VENDEDOR } : p.v === 0 ? { ...ASSUNTO, ...NO_PONTO } : ASSUNTO, valem = Object.keys(T).filter((id) => F[id] && !D.minhas.has(id) && (!T[id][1] || T[id][1](s))), tem = (k) => (k === 'cq' ? ['cq1', 'cq2', 'cn'] : [k]).some((x) => q.g.g.falas[x] && !q.usadas.has(x));
      // o assunto da situação vem antes do cumprimento genérico em dois de cada três casos; metade dos que estão no ponto falam do ônibus
      const bons = valem.filter((id) => tem(T[id][0])), esp = bons.filter((id) => T[id][0] !== 'cq'), ponto = esp.filter((id) => NO_PONTO[id]), eu = sorteia(ponto.length && Math.random() < .6 ? ponto : esp.length && (n || Math.random() < .67) ? esp : bons, true); if (!eu) return { ato, eu: sorteia(['c001', 'c009'], true), k: resp(q, ['cf']), humor: 0, fim: true };
      if (q.humor <= -1 && !p.vendedor && !n && Math.random() < .55) return { ato, eu, k: resp(q, ['cf'], T[eu][0] === 'cq' ? ['cq1', 'cq2', 'cn'] : [T[eu][0]]), humor: 0, fim: true };
      const k = T[eu][0]; return { ato, eu, assunto: k, k: k === 'cq' ? resp(q, q.humor >= 1 ? ['cq1', 'cq2'] : ['cn', 'cq1'], ['cq1', 'cq2', 'cn']) : k, humor: 1 };
    }
    if (ato === 'I'){ const m = q.insultos; const eu = minhas('i'); if (m === 0){ const foge = q.medo > .82 && Math.random() < .5; return { ato, eu, k: foge ? null : resp(q, q.calmo > .6 ? ['ia1', 'ia3', 'ia2'] : ['ia2', 'ia1']), humor: -1, fim: foge, foge }; }
      if (m === 1) return q.medo > .7 ? { ato, eu, k: resp(q, ['ic']), humor: -2, fim: true, foge: true } : { ato, eu, k: resp(q, ['ib1', 'ib2']), humor: -1 }; return { ato, eu, k: resp(q, ['ic'], ['ib1', 'ib2']), humor: -2, fim: true, foge: q.medo > .5 }; }
    if (ato === 'A'){ const ok = Math.random() < lim(.4 + q.calmo * .5 - .22 * (q.insultos - 1), .08, .92); return { ato, eu: minhas('a'), k: resp(q, [ok ? 'ap' : 'ar']), humor: ok ? 1 : 0, aceitou: ok }; }
    if (ato === 'S'){ const ok = Math.random() < lim(.9 - .25 * (q.insultos - 1), .2, .9); return { ato, eu: minhas('s', (id) => !SO_ESBARRAO.has(id)), k: ok ? resp(q, ['ss1', 'ss2']) : resp(q, ['sr']), humor: ok ? 1 : 0, aceitou: ok }; }
    return { ato, eu: minhas('d', (id) => { const c = TCHAU[id]; return id in TCHAU && (!c || c(s)); }), k: q.humor >= 0 ? resp(q, ['dq1', 'dq2']) : resp(q, ['df']), humor: 0, fim: true };
  }
  const ops = () => { const c = D.passos.join(''); if (D.passos.length >= 3) return []; const l = OPCOES[c] || []; return life.peds[D.i].crianca ? l.filter((a) => a === 'C' && !c) : l; };
  function abreOpcoes(seg){ const l = ops(); if (!l.length) return acaba(); D.plano = {}; for (const a of l){ const x = D.plano[a] = prepara(a); if (som().ligado){ if (x.eu) baixa(`${personagem}/${x.eu}.opus`); if (x.j) baixa(x.j.arq); else if (x.k) baixa(arqDe(D.q, x.k)); } } D.fase = 'escolha'; D.t = seg; D.ops = l; menu(l.map((a) => [NUMERO[a], ROTULO[a][Math.min(D.passos.filter((b) => b === a).length, ROTULO[a].length - 1)]]), escolhe); }
  function abre(i){ if (!F || D) return false; const p = life.peds[i]; const q = pessoa(i); life.abordar(i, 'conversar'); D = { i, p, q, passos: [], minhas: new Set(), assunto: '', fase: '', t: 0, vez: Math.random() }; abreOpcoes(8); return true; }
  function acaba(foge){ if (!D) return; const d = D; D = null; menu(null); d.p.dlgT = 0; life.solta(d.i, d.q.insultos > 0 && d.q.humor < 0, foge); }
  async function escolhe(n){
    if (!D || D.fase !== 'escolha' || !D.ops.some((a) => NUMERO[a] === n)) return null; const d = D, ato = d.ops.find((a) => NUMERO[a] === n), x = d.plano[ato], p = d.p, q = d.q; d.fase = 'falando'; d.ato = ato; menu(null); life.segura(d.i, 12);
    const reg = { i: d.i, ato, eu: F[x.eu] ? F[x.eu].texto : '', ela: x.j ? x.j.texto : x.k ? textoDe(q, x.k) : '', voz: x.j ? x.j.arq : x.k ? arqDe(q, x.k) : '', jeito: x.j ? q.jeito : '', humorAntes: q.humor }; est.registro.push(reg); if (est.registro.length > 60) est.registro.shift(); est.ultima = reg;
    if (x.eu){ d.minhas.add(x.eu); guarda(x.eu); const a = await fala(`${personagem}/${x.eu}.opus`, F[x.eu].texto, 'eu'); reg.euComVoz = a.comVoz; est.faladas++; legenda('Você', F[x.eu].texto, a.dur); await espera(a.dur); }
    if (D !== d) return reg;
    if (ato === 'I') q.insultos++; q.humor = lim(q.humor + x.humor, -2, 2); if (x.assunto){ d.assunto = x.k === 'cn' ? 'cn' : x.assunto; if (['cl', 'cd', 'cr', 'vp'].includes(x.assunto)) d.dica = true; } if (x.aceitou) q.brava = false; else if (q.insultos >= 2) q.brava = true; if (ato === 'D' && q.humor > 0) q.amiga = true; reg.humor = q.humor; d.passos.push(ato);
    if (x.k){ await espera(.25 + Math.random() * .15); if (D !== d) return reg; if (x.j) x.j.usa(); else { q.usadas.add(x.k); guarda(q.g.id + q.sx + '_' + x.k); } const b = await fala(reg.voz, reg.ela, p, x.j ? x.j.ganho : (q.g.g.ganho || {})[q.sx] || 1); reg.elaComVoz = b.comVoz; est.respostas++; legenda(rotuloDe(p, q), reg.ela, b.dur); await espera(b.dur + .1); }
    if (D !== d) return reg; if (x.fim || d.passos.length >= 3) acaba(x.foge); else abreOpcoes(4); return reg;
  }

  // ---------- pensamentos: só o jogador ouve; raros. Acontecimento (batida, atropelo...) passa na frente do que é ambiente
  let tPensa = 0, tAmb = 22, pensando = 0; const descanso = {};
  async function pensa(situacao, filtro){ if (!F || D || pensando > 0) return null; const id = sorteia(Object.keys(F).filter((k) => k[0] === 'p' && F[k].situacao === situacao && (!filtro || filtro(k)))); if (!id) return null; pensando = 9; guarda(id); const a = await fala(`${personagem}/${id}.opus`, F[id].texto, 'pensa'); pensando = a.dur; legenda('', F[id].texto, a.dur); est.pensamentos++; est.registro.push({ pensa: situacao, texto: F[id].texto, comVoz: a.comVoz }); return id; }
  const fila = [];
  // acontecimento: pensa daqui a "atraso" segundos, no máximo um por situação a cada "pausa" segundos
  function acontece(situacao, atraso = 1, pausa = 60){ const t = performance.now() / 1000; if ((descanso[situacao] || 0) > t) return; descanso[situacao] = t + pausa; fila.push({ situacao, t: atraso }); if (fila.length > 2) fila.shift(); }
  function atualiza(dt, s){
    if (pensando > 0) pensando -= dt;
    if (D){ if (D.fase === 'escolha' && (D.t -= dt) <= 0) acaba(); if (D){ life.segura(D.i, 1.2); const d = Math.hypot(D.p.x - s.x, D.p.z - s.z); if (d > 4.5 || !s.ape || D.p.caiT > 0) acaba(); } return; }
    for (const f of fila) f.t -= dt; if (fila.length && fila[0].t <= 0 && pensando <= 0){ pensa(fila.shift().situacao); tAmb = Math.max(tAmb, 35); return; }
    if ((tAmb -= dt) > 0 || !s.dentro || fila.length || pensando > 0) return; tAmb = 4; tPensa++;
    const c = []; if (s.ape){ if (s.lugar === 'museu') c.push('museu', 'museu'); if (s.lugar === 'parque') c.push('parque', 'parque'); if (s.chuva > .3 && s.lugar !== 'museu') c.push('chuva'); if (s.temp >= 28 && s.sol) c.push('calor'); if (s.temp <= 15) c.push('frio'); if (s.h >= 6 && s.h < 9) c.push('manha'); if (s.h >= 19 || s.h < 5) c.push('noite'); if ((s.h >= 11.5 && s.h < 14) || (s.h >= 18.5 && s.h < 21)) c.push('fome'); if (s.paradoT > 40) c.push('parado', 'parado'); if (s.genteOlhando) c.push('conhecido'); }
    const L = c.filter((x) => (descanso[x] || 0) < performance.now() / 1000); if (!L.length) return; const x = um(L); descanso[x] = performance.now() / 1000 + 240; tAmb = 55 + Math.random() * 50; pensa(x, (k) => k === 'p007' ? s.vendedorPerto : k === 'p032' ? s.h >= 6.8 && s.h < 8 : k === 'p027' ? s.mes === 12 : k === 'p002' ? true : true);
  }
  return { abre, escolhe, acaba, atualiza, pensa, acontece, pronto, est, get aberto(){ return D && D.i; }, get fase(){ return D ? D.fase : ''; }, get ops(){ return D ? D.ops : []; }, pessoa, get pensando(){ return pensando > 0; }, zera(){ ouvidas = {}; }, troca(q){ if (q === personagem) return pronto; acaba(); personagem = est.personagem = q; F = null; return carrega(); } };
}
