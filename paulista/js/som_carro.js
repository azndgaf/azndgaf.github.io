// Som de freada e de dentro do carro (recado DS, campo/som.md, 9 e 10). Tudo sintetizado na hora, sem arquivo.
// monta(AC, rua, dentro): "rua" é o barramento que fica abafado quando a câmera está no banco; "dentro" vai direto para a saída. Serve também para um OfflineAudioContext (teste).
// atualiza(d, t): d = { v (m/s), freio 0 a 1, escorrega (longitudinal, 0 a 1), deriva (graus do pneu que mais escorrega), travada, abs, molhado 0 a 1, chuva 0 a 1, banco (câmera no banco), isola 0 a 1, assobia, ligado }
import { carregaPneu } from './som_pneu.js?v=63';
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
export function montaSomCarro(AC, rua, dentro){
  const ruido = (seg, marrom) => { const b = AC.createBuffer(1, Math.floor(AC.sampleRate * seg), AC.sampleRate), d = b.getChannelData(0); let l = 0; for (let i = 0; i < d.length; i++){ const w = Math.random() * 2 - 1; if (marrom){ l = (l + .02 * w) / 1.02; d[i] = l * 3.5; } else d[i] = w; } return b; };
  const branco = ruido(2.7), marrom = ruido(3.1, true);
  const camada = (buf, cadeia, para) => { const s = AC.createBufferSource(); s.buffer = buf; s.loop = true; let n = s; const fs = cadeia.map(([type, freq, Q]) => { const f = AC.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = Q; n.connect(f); n = f; return f; }); const g = AC.createGain(); g.gain.value = 0; n.connect(g); g.connect(para); s.start(); return { g, fs }; };
  const pastilha = camada(marrom, [['bandpass', 260, .9], ['lowpass', 900, .5]], rua), arrasta = camada(branco, [['bandpass', 420, .7], ['lowpass', 1500, .4]], rua), agua = camada(branco, [['highpass', 1700, .5], ['lowpass', 7000, .3]], rua);
  const canto = camada(branco, [['bandpass', 850, 16], ['bandpass', 860, 9]], rua);
  // o canto do pneu: dois tons desafinados que tremem, somados ao ruído estreito
  const tom = AC.createGain(); tom.gain.value = 0; const tf = AC.createBiquadFilter(); tf.type = 'bandpass'; tf.frequency.value = 1500; tf.Q.value = .5; const osc = [1, 1.37].map((k) => { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = 800 * k; o.connect(tf); o.start(); return [o, k]; }); tf.connect(tom); tom.connect(rua);
  const treme = AC.createOscillator(), tremeG = AC.createGain(); treme.frequency.value = 23; tremeG.gain.value = 26; treme.connect(tremeG); for (const [o] of osc) tremeG.connect(o.frequency); treme.start();
  const apito = AC.createOscillator(), apitoG = AC.createGain(); apito.type = 'sine'; apito.frequency.value = 2350; apitoG.gain.value = 0; apito.connect(apitoG); apitoG.connect(rua); apito.start();
  const rodagem = camada(marrom, [['lowpass', 190, .7]], dentro), vento = camada(branco, [['bandpass', 620, .5], ['lowpass', 1600, .5]], dentro), teto = camada(branco, [['bandpass', 1500, .8], ['lowpass', 2600, .6]], dentro);
  const tac = camada(marrom, [['lowpass', 150, 1.1]], dentro);      // ABS: o tranco da bomba, ouvido de dentro, 10 vezes por segundo
  let pneu = null; carregaPneu(AC, rua).then((p) => { pneu = p; }).catch((e) => console.warn('Som de pneu gravado não carregou:', e.message));      // com as gravações, o canto antigo cala
  const vai = (p, x, t, k = .05) => p.setTargetAtTime(x, t, k); let vAnt = 0, nhec = 0;
  return { atualiza(d, t){
    const on = d.ligado ? 1 : 0, vk = lim(d.v / 14, 0, 1), anda = lim(d.v / .8, 0, 1), seco = 1 - lim(d.molhado, 0, 1), esc = Math.max(d.escorrega, lim((d.deriva - 7) / 30, 0, 1)), abs = d.abs ? (Math.sin(t * 2 * Math.PI * 12) > 0 ? 1 : .35) : 1;
    vai(pastilha.g.gain, on * d.freio * anda * (.05 + .12 * vk), t); vai(pastilha.fs[0].frequency, 180 + 160 * vk, t);
    // canta só a partir de 15% de escorregamento, no seco, e sobe de 700 a 1.100 Hz; roda travada de todo canta menos e arrasta mais
    if (pneu && d.rodas) pneu.atualiza(d.rodas, d, t, d.ligado);
    const velho = pneu ? 0 : 1, c = velho * lim((esc - .15) / .35, 0, 1) * seco * lim(d.v / 3, 0, 1) * on, f = 700 + 400 * lim(esc, 0, 1) - (d.travada ? 130 : 0);
    vai(canto.g.gain, c * .3 * abs * (d.travada ? .6 : 1), t, .03); vai(tom.gain, c * .012 * abs * (d.travada ? .5 : 1), t, .03); for (const [o, k] of osc) vai(o.frequency, f * k, t, .06); vai(canto.fs[0].frequency, f, t, .06); vai(canto.fs[1].frequency, f * 1.03, t, .06);
    vai(arrasta.g.gain, velho * on * (d.travada ? .3 : c * .12) * lim(d.v / 4, 0, 1) * (.35 + .65 * seco) * abs, t, .04); vai(arrasta.fs[0].frequency, 260 + 330 * vk, t);
    vai(agua.g.gain, on * d.molhado * lim(d.v / 5, 0, 1) * (.02 + .02 * vk + .1 * lim(esc / .4, 0, 1)), t);
    // carro com pastilha gasta assobia ao frear devagar; todo carro dá um "nhec" curto no fim da freada
    if (vAnt > .5 && d.v <= .5 && d.freio > .2) nhec = .14; nhec = Math.max(0, nhec - Math.max(0, d.dt || .016)); vAnt = d.v;
    vai(apitoG.gain, on * ((d.assobia && d.freio > .1 && d.v > .6 && d.v < 6 ? .012 * d.freio : 0) + (nhec > 0 ? .02 : 0)), t, .02); vai(apito.frequency, nhec > 0 ? 640 : 2250 + d.v * 40, t, .02);
    vai(tac.g.gain, d.banco && d.abs && d.v > 2 ? on * ((t * 10) % 1 < .35 ? .9 : .05) : 0, t, .008);
    const b = d.banco ? on : 0, iso = 1.15 - .5 * d.isola; vai(rodagem.g.gain, b * iso * .5 * lim(d.v / 25, 0, 1), t, .1); vai(rodagem.fs[0].frequency, 120 + 140 * vk, t, .1);
    vai(vento.g.gain, b * iso * .16 * lim((d.v - 13.9) / 20, 0, 1), t, .15); vai(teto.g.gain, b * .12 * d.chuva, t, .2);
  } };
}
// barramento da rua: aberto por fora; de dentro, dois cortes de agudos em 900 Hz (vidro fechado). Troca em 0,2 s
export function montaRua(AC, saida){
  const e = AC.createGain(), a = AC.createBiquadFilter(), b = AC.createBiquadFilter(), g = AC.createGain(); for (const f of [a, b]){ f.type = 'lowpass'; f.frequency.value = 19000; f.Q.value = .5; } e.connect(a); a.connect(b); b.connect(g); g.connect(saida);
  let dentro = false; return { entrada: e, poe(d, t){ if (d === dentro) return; dentro = d; for (const f of [a, b]) f.frequency.setTargetAtTime(d ? 900 : 19000, t, .06); g.gain.setTargetAtTime(d ? .75 : 1, t, .06); } };
}
