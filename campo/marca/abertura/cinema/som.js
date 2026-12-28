// Som da abertura. A música manda no relógio; o resto é a lista ROTEIRO, que é do Som: troque arquivo, instante e volume aqui, sem mexer nos planos.
//   { t: segundos do tema, arq, de: corte dentro do arquivo, dura, vol, lado: -1 a 1, vel, sobe, desce }      arquivo que faltar só não toca
import { TEMPO, FORTE, batida } from './planos.js';
const [, FN] = TEMPO.neblina, [B0, B1] = TEMPO.barreira, [P0, P1] = TEMPO.padaria, V0 = TEMPO.volante[0], U0 = TEMPO.vultos[0], T0 = TEMPO.titulo[0], S = 'sons/', AB = '../../../../../assets/abertura/fx-abertura.opus';
export const ROTEIRO = [
  { t: 0, arq: S + 'paulista-noite.mp3', dura: B1, vol: .30, sobe: 1.5, desce: .3 },
  { t: B0, arq: S + 'chuva-asfalto.mp3', dura: B1 - B0, vol: .32, sobe: .05, desce: .1, chuva: true },
  { t: B0 + .55, arq: AB, de: 2.2, dura: B1 - B0 - 1.7, vol: 1.3, sobe: .03, desce: .08 },
  { t: P0, arq: S + 'augusta-noite.mp3', dura: P1 - P0, vol: .28, sobe: .05, desce: .1 },
  { t: P0 + .35, arq: AB, de: 7.6, dura: P1 - P0 - 3 * (FORTE - batida(-1)) - .75, vol: 1.3, sobe: .03, desce: .08 },
  { t: P1 - 3 * (FORTE - batida(-1)), arq: S + 'porta-aco-sobe-2.mp3', dura: 2.4, vol: .75, desce: .15 },
  { t: 17.44, arq: AB, de: 21.42, dura: .9, vol: .8, vel: .5, desce: .5 }, { t: 23.10, arq: AB, de: 22.4, dura: 1.9, vol: .8, sobe: .04, desce: .5 },
  { t: FORTE, arq: S + 'motor-gasto-pe-2300.mp3', dura: V0 - FORTE, vol: .26, sobe: .04, desce: .05 }, { t: FORTE, arq: S + 'chuva-asfalto.mp3', dura: V0 - FORTE, vol: .28, sobe: .03, desce: .05, chuva: true },
  { t: V0, arq: S + 'motor-gasto-pe-2300.mp3', dura: U0 - V0, vol: .16, sobe: .03, desce: .05 }, { t: V0, arq: S + 'chuva-teto-carro.mp3', dura: U0 - V0, vol: .34, sobe: .03, desce: .05, chuva: true }, { t: V0, arq: S + 'sirene-uivo.mp3', dura: U0 - V0 + 2.2, vol: .10, sobe: .8, desce: 1.6, lado: -.2 },
  ...[0, .29, .58, .87, 1.13].map((d, i) => ({ t: U0 + .05 + d, arq: `${S}passo-concreto-corrida-${i + 1}.flac`, vol: .5, lado: .3 - i * .06 })), ...[.62, .92, 1.21, 1.5, 1.79].map((d, i) => ({ t: U0 + d, arq: `${S}passo-concreto-corrida-${i + 6}.flac`, vol: .42, lado: -.25 + i * .05 })),
  { t: T0, arq: S + 'chuva-asfalto.mp3', dura: 45.4 - T0, vol: .12, sobe: .8, desce: .5, chuva: true },
  { t: T0 + 1.45, arq: S + 'capsula-asfalto-1.flac', vol: .9, lado: -.2 }, { t: T0 + 1.45 + 1.5 * (FORTE - batida(-1)), arq: S + 'capsula-asfalto-3.flac', vol: .9, lado: .2 },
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
