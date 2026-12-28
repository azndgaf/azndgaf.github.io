// Som da abertura. A música manda no relógio; o resto é a lista ROTEIRO, que é do Som: troque arquivo, instante e volume aqui, sem mexer nos planos.
//   { t: segundos do tema, arq, de: corte dentro do arquivo, dura, vol, lado: -1 a 1, vel, sobe, desce }      arquivo que faltar só não toca
import { TEMPO, FORTE, BATE, QUEDAS } from './planos.js';
const [B0, B1] = TEMPO.barreira, [P0, P1] = TEMPO.padaria, SOBE = P1 - 3 * BATE, MAO = 1.35, V0 = TEMPO.volante[0], U0 = TEMPO.vultos[0], T0 = TEMPO.titulo[0], S = 'sons/', AB = '../../../../../assets/abertura/fx-abertura.opus';
export const ROTEIRO = [
  // um arquivo por plano, do Som (campo/som/abertura). Tempos de dentro de cada um: LEIA.md de lá
  { t: 0, arq: S + 'p2-neblina.opus', sobe: .8, vol: 1, desce: .6 }, { t: 0, arq: S + 'paulista-noite.opus', dura: B0 + .2, vol: .16, sobe: 1.5, desce: .4 },
  { t: B0, arq: S + 'p3-asfalto.opus', dura: B1 - B0 + .15, vol: 1, sobe: .04, desce: .3 },
  { t: P0, arq: S + 'augusta-noite.opus', dura: P1 - P0, vol: .24, sobe: .05, desce: .1 }, { t: P0 + .35, arq: AB, de: 7.6, dura: 2.05, vol: 1.2, sobe: .03, desce: .08 },
  { t: SOBE - .35, arq: S + 'p4-padaria.opus', dura: P1 - SOBE + .35, vol: 1, sobe: .2, desce: .08 },
  { t: P1, arq: S + 'lata.opus', de: P1 - 14.4, dura: FORTE - P1, vol: 1, sobe: .01, desce: .03 },
  { t: FORTE, arq: S + 'p5-augusta.opus', dura: V0 - FORTE + .2, vol: .7, sobe: .03, desce: .25 },
  { t: V0, arq: S + 'p6-volante.opus', dura: U0 - V0 + .2, vol: .9, sobe: .03, desce: .25 }, { t: V0, arq: S + 'sirene.opus', de: 3, dura: U0 - V0 + 2.4, vol: .16, sobe: .8, desce: 1.8, lado: -.2 },
  // dentro do arquivo o salto é em 2,62 e a mão chega no muro em 2,84; aqui ele entra adiantado para cair no primeiro vulto, e de novo, mais baixo, no segundo
  { t: U0, arq: S + 'p7-vultos.opus', de: 2.84 - MAO, dura: T0 - U0, vol: 1, sobe: .03, desce: .12 }, { t: U0 + .9, arq: S + 'p7-vultos.opus', de: 2.84 - MAO, dura: T0 - U0 - .9, vol: .6, sobe: .08, desce: .12, lado: .3 },
  { t: T0, arq: S + 'p8-chuva.opus', dura: 45.4 - T0, vol: .8, sobe: .5, desce: .5 },
  { t: T0 + QUEDAS[0] + .4, arq: S + 'p8-bala-1.opus', vol: 1, lado: -.2 }, { t: T0 + QUEDAS[1] + .4, arq: S + 'p8-bala-2.opus', vol: 1, lado: .2 },
];
export function criaSom(jogo){
  const aqui = new URL('./', import.meta.url).href, mapa = new Map(), pega = (u) => { if (!mapa.has(u)) mapa.set(u, fetch(u).then((r) => r.ok ? r.arrayBuffer() : null).catch(() => null)); return mapa.get(u); }, url = (a) => a.startsWith('../') ? `${jogo}assets/abertura/${a.split('/').pop()}` : aqui + a;
  const TEMA = `${jogo}assets/abertura/tema.mp3`; pega(TEMA); for (const o of ROTEIRO) pega(url(o.arq));
  let ac = null, geral, vm, mus, Z = 0, buf = null; const nos = [], D = new Map();
  // abre os sons já na carga, fora do clique: assim o Começar começa na hora
  const aberto = (async () => { const o = new (window.OfflineAudioContext || window.webkitOfflineAudioContext)(2, 1, 48000); for (const [u, p] of mapa){ const b = await p; if (b) try { D.set(u, await o.decodeAudioData(b.slice(0))); } catch (e){ console.warn('Abertura: som não abriu', u); } } })();
  async function liga(){ try { ac = new (window.AudioContext || window.webkitAudioContext)(); await Promise.race([ac.resume(), new Promise((ok) => setTimeout(ok, 800))]); } catch (e){ ac = null; return; }
    await Promise.race([aberto, new Promise((ok) => setTimeout(ok, 6000))]);
    geral = ac.createGain(); geral.gain.value = .9; const cp = ac.createDynamicsCompressor(); geral.connect(cp).connect(ac.destination); vm = ac.createGain(); vm.connect(ac.destination); Z = ac.currentTime + .12; buf = D.get(TEMA);
    // o tema toca inteiro no tempo dele e cala no corte do título
    if (buf){ mus = ac.createBufferSource(); mus.buffer = buf; mus.connect(vm); vm.gain.setValueAtTime(.9, Z); vm.gain.setValueAtTime(.9, Z + T0 - .03); vm.gain.linearRampToValueAtTime(0, Z + T0 + .05); mus.start(Z); mus.stop(Z + T0 + .3); }
    for (const o of ROTEIRO){ const b = D.get(url(o.arq)); if (!b) continue; const s = ac.createBufferSource(), g = ac.createGain(), p = ac.createStereoPanner(), v = o.vel || 1, d = o.dura || (b.duration - (o.de || 0)) / v, a = Z + o.t; s.buffer = b; s.playbackRate.value = v; s.loop = !!o.dura && !o.de && d > b.duration / v; p.pan.value = o.lado || 0; g.gain.setValueAtTime(o.sobe ? 0 : o.vol, a); if (o.sobe) g.gain.linearRampToValueAtTime(o.vol, a + o.sobe); if (o.desce){ g.gain.setValueAtTime(o.vol, Math.max(a + (o.sobe || 0), a + d - o.desce)); g.gain.linearRampToValueAtTime(0, a + d); } s.connect(g).connect(p).connect(geral); s.start(a, o.de || 0); s.stop(a + d + .05); nos.push(s); } }
  // depois do título a música volta baixa, do começo calmo, e fica no menu
  function fim(pulou){ if (!ac) return; const n = ac.currentTime; geral.gain.cancelScheduledValues(n); geral.gain.setValueAtTime(geral.gain.value, n); geral.gain.linearRampToValueAtTime(0, n + .4); if (pulou){ vm.gain.cancelScheduledValues(n); vm.gain.setValueAtTime(vm.gain.value, n); vm.gain.linearRampToValueAtTime(0, n + .4); if (mus) mus.stop(n + .45); } setTimeout(() => { for (const s of nos) try { s.stop(); } catch (e){ /* já parou */ } if (!buf || calado) return; vm.gain.cancelScheduledValues(0); vm.gain.setValueAtTime(0, ac.currentTime); vm.gain.linearRampToValueAtTime(.55, ac.currentTime + 2.5); mus = ac.createBufferSource(); mus.buffer = buf; mus.loop = true; mus.connect(vm); mus.start(); }, 600); }
  let calado = false; function cala(){ calado = true; if (!ac) return; const n = ac.currentTime; vm.gain.cancelScheduledValues(n); vm.gain.setValueAtTime(vm.gain.value, n); vm.gain.linearRampToValueAtTime(0, n + 2); setTimeout(() => ac.close().catch(() => {}), 2300); }
  return { liga, fim, cala, get t(){ return ac && ac.state === 'running' ? ac.currentTime - Z : null; } }; }
