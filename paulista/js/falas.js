// As falas da rua por jeito de falar (recado EK 4): 10 jeitos, 20 situações, 13 conversas ouvidas (data/falas_jeito.json, textos nossos; gravação em assets/voz/jeito/).
// Regras: ninguém fala sem estar à vista e sem mexer a boca; no máximo 2 vozes a 12 m; uma fala só volta depois de 12 minutos E de todas as outras do mesmo jeito e situação;
// a mesma voz só volta depois de 6 pessoas diferentes; tudo para quando algo acontece perto ou o jogador abre conversa.
import { gera, idadeDe } from './gerador.js?v=67';
const DIR = 'assets/voz/jeito/', DOZE = 12 * 60000, lim = (v, a, b) => Math.max(a, Math.min(b, v)), um = (l) => l[Math.floor(Math.random() * l.length)];
export const NOMES = { quebrada: 'cria da quebrada', raul: 'raul', clt: 'trabalhador exausto', escritorio: 'do escritório', boteco: 'tio do balcão', dona: 'dona do bairro', augusta: 'da noite da Augusta', doutor: 'formal de gravata', corre: 'entregador e ambulante', mooca: 'da Mooca' };
export function fazFalas({ life, som, sit, legenda, jogador, personagem, ocupado }){
  let D = null, G = null; let filtroCena = null; const est = { prontos: 0, tocadas: 0, cenas: 0, telefones: 0, registro: [], erros: [] }, bufs = new Map(), vivas = [], ultimas = [], hist = {}, sessao = Math.floor(Math.random() * 1e6);
  try { Object.assign(hist, JSON.parse(localStorage.getItem('paulista-falas') || '{}')); } catch (e) { /* começa do zero */ }
  const guarda = (k) => { hist[k] = Date.now(); try { localStorage.setItem('paulista-falas', JSON.stringify(hist)); } catch (e) { /* vale só nesta visita */ } };
  const pronto = Promise.all([fetch('data/falas_jeito.json').then((r) => r.json()), fetch(DIR + 'jeito.json').then((r) => r.json())]).then(([a, b]) => { D = a; G = b; for (const k in D.jeitos) if (D.jeitos[k].pessoa) NOMES[k] = D.jeitos[k].nome; est.prontos = 1; }).catch((e) => est.erros.push('' + e));
  const baixa = (AC, arq) => { if (!bufs.has(arq)) bufs.set(arq, fetch(DIR + arq).then((r) => { if (!r.ok) throw new Error(arq + ' ' + r.status); return r.arrayBuffer(); }).then((b) => AC.decodeAudioData(b)).catch((e) => { est.erros.push('' + e.message); bufs.delete(arq); return null; })); return bufs.get(arq); };
  // quem é a pessoa: nasce da semente dela na primeira vez que alguém pergunta; quem está longe renasce quando o dia vira noite
  function dele(i){ const p = life.peds[i], P = life.people; if (!P || !P.ficha) return null; const s = sit(), n = s.h >= 19.5 || s.h < 5; if (p.npc && (p.npc.noite === n || p.dlg || p.npc.falou)) return p.npc;
    const f = P.ficha(i); return p.npc = comPessoa(gera(p.semente ?? (sessao * 1009 + i * 7919), { uso: f.uso, tipo: p.vendedor ? 'entrega' : f.tipo, idade: idadeDe(f.nome), sexo: f.sexo, h: s.h }), p); }
  // campo/vozes: gente com nome, voz e falas próprias. Sai da semente, da idade e do sexo da voz; rosto e pele não entram
  function comPessoa(n, p){ if (!D || p.vendedor || p.gente && p.gente.policial) return n; const h = Math.imul((n.semente >>> 0) + 77, 2654435761) >>> 0, L = Object.keys(D.jeitos).filter((k) => D.jeitos[k].pessoa === n.sexo && D.jeitos[k].idades.includes(n.idade)); if (!L.length || h % 100 >= 45) return n; n.base = n.jeito; n.jeito = L[(h >>> 8) % L.length]; return n; }
  // na tecla E a conversa usa a voz do grupo antigo: quem ainda não falou volta ao jeito de base, para não trocar de voz no meio
  const paraConversa = (i) => { const n = dele(i); if (n && n.base && !n.falou){ n.jeito = n.base; n.base = null; } return n; };
  const geraA = (i, h) => { const f = life.people.ficha(i), p = life.peds[i]; return gera(p.semente ?? i, { uso: f.uso, tipo: f.tipo, idade: idadeDe(f.nome), sexo: f.sexo, h }); };
  // sorteia uma fala: primeiro as nunca ouvidas; depois só vale repetir se já passaram 12 min e ela é a mais antiga de todas
  function sorteia(jeito, sx, situacao){ const L = D && D.jeitos[jeito] && D.jeitos[jeito].falas[situacao]; if (!L) return null; const ops = []; L.forEach((q, k) => { const t = q.t || q[sx]; if (!t || (q.voc && personagem() === 'jogadora')) return; const arq = `${jeito}_${sx}_${situacao}_${k}.opus`; if (G[arq]) ops.push({ arq, t, k: jeito + situacao + k }); });
    const novas = ops.filter((o) => !hist[o.k]); if (novas.length) return um(novas); const o = ops.sort((a, b) => hist[a.k] - hist[b.k])[0]; return o && Date.now() - hist[o.k] > DOZE ? o : null; }
  const ouvinte = (x, z) => { const j = jogador(); return Math.hypot(x - j.x, z - j.z); };
  // toca um arquivo preso a uma pessoa ou a duas, que se revezam pelos tempos da gravação; a boca de quem fala mexe com o volume
  async function toca(arq, quem, linhas, rotulos, extra = {}){ const s = som(); if (!s.ligado) return null; const v = { quem, i: 0, arq, fim: 1e9, para: null }; vivas.push(v); const tira = () => { const k = vivas.indexOf(v); if (k >= 0) vivas.splice(k, 1); for (const p of quem){ p.boca = 0; p.telefone = 0; } };
    const buf = await baixa(s.AC, arq); if (!buf || ouvinte(quem[0].x, quem[0].z) > 19 || quem.some((p) => p.caiT > 0)){      // demorou a baixar e o jogador já foi embora: não começa
      tira(); return null; } const AC = s.AC, g = G[arq] || {}, src = AC.createBufferSource(), gn = AC.createGain(), an = AC.createAnalyser(), pan = AC.createPanner(); src.buffer = buf; gn.gain.value = (g.g || 1) * (extra.ganho || 1); an.fftSize = 512;
    pan.panningModel = 'equalpower'; pan.distanceModel = 'inverse'; pan.refDistance = 2.4; pan.rolloffFactor = 1.5; pan.maxDistance = 60; src.connect(gn); gn.connect(an); gn.connect(pan); pan.connect(s.voz); const d = new Float32Array(an.fftSize), t0 = AC.currentTime;
    v.fim = buf.duration; v.passo = () => { const t = AC.currentTime - t0; if (g.tr) for (const [l, a, b] of g.tr) if (t >= a && t < b && v.l !== l){ v.l = l; v.i = l % 2; if (linhas[l] && ouvinte(quem[v.i].x, quem[v.i].z) < 9) legenda(rotulos[v.i], linhas[l], b - a); }
      const p = quem[v.i], y = 1.6; if (pan.positionX){ pan.positionX.value = p.x; pan.positionY.value = y; pan.positionZ.value = p.z; } else pan.setPosition(p.x, y, p.z); an.getFloatTimeDomainData(d); let e = 0; for (let k = 0; k < d.length; k++) e += d[k] * d[k]; const r = Math.sqrt(e / d.length); quem.forEach((q, k) => { q.boca = k === v.i ? lim(r * 5, 0, 1) : 0; }); };
    v.para = (seg = .25) => { gn.gain.setTargetAtTime(0, AC.currentTime, seg / 3); setTimeout(() => { try { src.stop(); } catch (e) { /* já parou */ } }, seg * 1000); }; src.onended = tira; v.passo(); src.start(); est.tocadas++; if (!g.tr && linhas[0]) legenda(rotulos[0], linhas[0], buf.duration); est.registro.push({ arq, texto: linhas.join(' / '), dist: +ouvinte(quem[0].x, quem[0].z).toFixed(1), vozes: vivas.length }); if (est.registro.length > 80) est.registro.shift(); return buf.duration; }
  const rotulo = (i) => life.peds[i].vendedor ? 'Ambulante' : life.people.sexo(i) === 'f' ? 'Mulher' : 'Homem', falando = (p) => vivas.some((v) => v.quem.includes(p)), vozesPerto = () => vivas.filter((v) => ouvinte(v.quem[0].x, v.quem[0].z) < 12).length;
  const voz = (n) => n.jeito + n.sexo, vozLivre = (i) => { const n = dele(i); return n && !ultimas.some((u) => u.v === voz(n) && u.i !== i); };
  function usou(i){ const n = dele(i); n.falou = true; const k = ultimas.findIndex((u) => u.i === i); if (k >= 0) ultimas.splice(k, 1); ultimas.push({ i, v: voz(n) }); if (ultimas.length > 6) ultimas.shift(); }
  // uma fala de uma pessoa numa situação. Devolve o texto, ou null quando não há fala inédita (quem chama decide o que fazer)
  function diz(i, situacao, extra = {}){ const p = life.peds[i], n = D && dele(i); if (!n || p.crianca || p.soCampo || falando(p) || !som().ligado) return null; if (!extra.sempre && (vozesPerto() >= 2 || !vozLivre(i))) return null; const o = sorteia(n.jeito, n.sexo, situacao); if (!o) return null; guarda(o.k); usou(i); toca(o.arq, [p], [o.t], [extra.rotulo || rotulo(i)], extra); return o.t; }
  // para o diálogo da tecla E: a fala já escolhida, sem tocar (js/dialogo.js toca)
  function resposta(i, situacao){ const n = D && dele(i); if (!n || life.peds[i].vendedor) return null; const o = sorteia(n.jeito, n.sexo, situacao); return o && { arq: 'jeito/' + o.arq, texto: o.t, ganho: G[o.arq].g, usa(){ guarda(o.k); usou(i); } }; }
  // o motorista atingido reclama de dentro do carro: jeito sorteado por carro, voz de homem ou de mulher também
  function motorista(c, situacao = 'carro_batido'){ if (!D || !som().ligado || c.falouT > performance.now() || vozesPerto() >= 2) return null; const n = c.npc = c.npc || gera(Math.floor(Math.random() * 1e9), { uso: 'rua', idade: Math.random() < .7 ? 'adulto' : 'maduro', sexo: Math.random() < .5 ? 'm' : 'f', h: sit().h }), o = sorteia(n.jeito, n.sexo, situacao); if (!o) return null; c.falouT = performance.now() + 20000; guarda(o.k); toca(o.arq, [c], [o.t], [n.sexo === 'f' ? 'Motorista' : 'Motorista'], { ganho: .9 }); return o.t; }
  // boca de quem fala por outro caminho (diálogo da tecla E, esbarrão antigo)
  const bocas = []; function boca(AC, no, p, dur){ const an = AC.createAnalyser(); an.fftSize = 512; no.connect(an); bocas.push({ an, p, ate: AC.currentTime + dur, AC, d: new Float32Array(512) }); }
  const cala = () => { for (const v of vivas) if (v.para) v.para(); };
  // ---------- a vida em volta: conversas ouvidas, telefone, resmungo
  let tCena = 14, tTel = 22, tPassa = 9, tGrude = 0, grude = -1, tQ = 0; const cansou = new Map(), pode = (i) => (cansou.get(i) || 0) < performance.now();
  function cena(k0){ const j = jogador(), n = life.pessoasNaRua, P = life.peds, cand = [];
    const bom = (p) => p.v > 0 && !p.crianca && !p.vendedor && !(p.caiT > 0) && !p.boneco && !falando(p) && !(p.paraT > 0);
    for (let i = 0; i < n; i++){ const p = P[i], d = Math.hypot(p.x - j.x, p.z - j.z); if (d < 5 || d > 15 || !bom(p) || !pode(i)) continue; const frente = (p.x - j.x) * j.fx + (p.z - j.z) * j.fz; if (frente < d * .35) continue;
      if (p.lider !== undefined && p.lider < n && bom(P[p.lider])){ cand.push([p.lider, i, d]); continue; } if (p.lider !== undefined || p.seg !== undefined) continue;
      for (let q = i + 1; q < n; q++){ const o = P[q]; if (Math.abs(o.x - p.x) > 1.7 || Math.abs(o.z - p.z) > 1.5 || o.lider !== undefined || o.seg !== undefined || !bom(o)) continue; if (Math.hypot(o.x - p.x, o.z - p.z) > .7) cand.push([i, q, d + 2]); } }
    cand.sort((a, b) => a[2] - b[2]); const sx = (i) => life.people.sexo(i), id = (i) => dele(i).idade === 'adulto' ? ['jovem', 'adulto'] : [dele(i).idade], cabe = (i, jt) => D.jeitos[jt].idades.some((a) => id(i).includes(a)) && (!dele(i).falou || dele(i).jeito === jt);
    for (const [a, b] of cand) for (const [x, y] of [[a, b], [b, a]]){ const C = D.cenas.filter((c, k) => (!filtroCena || filtroCena(c)) && (k0 === undefined || k === k0) && G[c.id + '.opus'] && c.sexos[0] === sx(x) && c.sexos[1] === sx(y) && cabe(x, c.a) && cabe(y, c.b) && (!hist[c.id] || Date.now() - hist[c.id] > DOZE)); if (!C.length) continue;
      const c = um(C.filter((q) => !hist[q.id])) || C.sort((p, q) => hist[p.id] - hist[q.id])[0], dur = G[c.id + '.opus'].d; for (const [i, o, jt] of [[x, y, c.a], [y, x, c.b]]){ const n = dele(i); n.jeito = jt; n.falou = true; P[i].paraT = dur + 1.2; P[i].fx = P[o].x; P[i].fz = P[o].z; P[i].papoAte = 0; cansou.set(i, performance.now() + 240000); }
      guarda(c.id); est.cenas++; toca(c.id + '.opus', [P[x], P[y]], c.falas, [rotulo(x), rotulo(y)]); return c.id; } return null; }
  // filtroCena: campo/vozes diz se a conversa cabe no lugar
  let ritmado = false;
  function atualiza(dt, ativo){
    for (let k = bocas.length - 1; k >= 0; k--){ const b = bocas[k]; if (b.AC.currentTime > b.ate){ b.p.boca = 0; bocas.splice(k, 1); continue; } b.an.getFloatTimeDomainData(b.d); let e = 0; for (const x of b.d) e += x * x; b.p.boca = lim(Math.sqrt(e / b.d.length) * 5, 0, 1); }
    if (!ritmado && life.people && life.people.ficha){ ritmado = true; life.peds.forEach((p, i) => { if (p.v > 0 && !p.crianca) p.v *= dele(i).ritmo; }); }      // cada um no seu passo (gingado, apressado, arrastado, reto, cansado)
    for (const v of vivas){ if (!v.passo) continue; v.passo(); for (const p of v.quem) if (p.caiT > 0 || p.alertaAte !== undefined && p.pressaT > 4){ v.para(.1); break; } }
    // o jogador andou e uma terceira voz entrou no raio: a mais distante some em meio segundo
    { const L = vivas.filter((v) => v.para && !v.cala && ouvinte(v.quem[0].x, v.quem[0].z) < 12); if (L.length > 2){ L.sort((a, b) => ouvinte(b.quem[0].x, b.quem[0].z) - ouvinte(a.quem[0].x, a.quem[0].z)); for (const v of L.slice(0, L.length - 2)){ v.cala = 1; v.para(.5); } } }
    if (!D || !G || !life.people || !life.people.assado || !ativo) return; const j = jogador(), oc = ocupado(); if (oc){ for (const v of vivas) if (v.quem.length > 1 && v.para && !v.cala){ v.cala = 1; v.para(.6); } tGrude = 0; return; }
    tCena -= dt; tTel -= dt; tPassa -= dt; if ((tQ -= dt) > 0) return; tQ = .5; const P = life.peds, n = life.pessoasNaRua, s = sit();
    if (!j.ape) return;
    // encarar alguém de perto por mais de 3 s
    const g = life.perto(j.x, j.z, j.fx, j.fz); if (g >= 0 && Math.hypot(P[g].x - j.x, P[g].z - j.z) < 1.05 && !P[g].vendedor){ if (g === grude) tGrude += .5; else { grude = g; tGrude = 0; } if (tGrude >= 3 && pode(g)){ tGrude = -20; if (diz(g, 'perto_demais')){ P[g].paraT = Math.max(P[g].paraT || 0, 2.5); P[g].fx = undefined; cansou.set(g, performance.now() + 60000); } } } else { grude = -1; tGrude = 0; }
    if (vozesPerto() >= 2) return; if (tCena <= 0){ tCena = cena() ? 45 + Math.random() * 45 : 2; if (tCena > 2) return; }
    if (tTel > 0 && tPassa > 0) return; const perto = []; for (let i = 0; i < n; i++){ const p = P[i], dx = p.x - j.x, dz = p.z - j.z, d = Math.hypot(dx, dz); if (d < 7 && d > 1.2 && (dx * j.fx + dz * j.fz) > d * .4 && !p.vendedor && !p.crianca && !(p.caiT > 0) && !falando(p) && pode(i) && !(p.paraT > 0)) perto.push([d, i]); } perto.sort((a, b) => a[0] - b[0]);
    for (const [d, i] of perto){ const p = P[i];
      if (tTel <= 0 && d > 2.5 && p.v > 0 && p.lider === undefined && p.seg === undefined && life.people.comPele(i)){ const t = diz(i, 'telefone'); if (t){ p.telefone = 1; est.telefones++; tTel = 50 + Math.random() * 50; tPassa = Math.max(tPassa, 14); cansou.set(i, performance.now() + 200000); return; } }
      if (tPassa <= 0 && d < 4.5){ const t = diz(i, p.v === 0 && Math.random() < .6 ? 'transito' : s.chuva > .3 && Math.random() < .6 ? 'chuva' : 'passa'); if (t){ tPassa = 32 + Math.random() * 30; cansou.set(i, performance.now() + 200000); return; } } }
  }
  // alguém que viu a cena forte (atropelamento, batida séria) comenta, uma pessoa só
  let tViu = 0; function viu(x, z){ if (!D || performance.now() < tViu) return null; const P = life.peds, n = life.pessoasNaRua, L = []; for (let i = 0; i < n; i++){ const p = P[i], d = Math.hypot(p.x - x, p.z - z); if (d > 2.5 && d < 16 && ouvinte(p.x, p.z) < 18 && !p.crianca && !(p.caiT > 0) && !p.boneco) L.push([d, i]); } L.sort((a, b) => a[0] - b[0]); for (const [, i] of L.slice(0, 5)){ const t = diz(i, 'viu_crime'); if (t){ tViu = performance.now() + 30000; const p = P[i]; p.paraT = Math.max(p.paraT || 0, 3); p.fx = x; p.fz = z; return t; } } return null; }
  return { paraConversa, toca, vozesPerto, set filtroCena(f){ filtroCena = f; }, pronto, est, dele, gera: geraA, diz, resposta, motorista, viu, cena, cala, atualiza, falando, boca, get vivas(){ return vivas; }, get dados(){ return D; }, get ganhos(){ return G; }, sorteia, marca: guarda, zera(){ for (const k in hist) delete hist[k]; }, relogio(c, t, p){ tCena = c; tTel = t; tPassa = p; } };
}
