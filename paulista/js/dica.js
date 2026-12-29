// Mensagem de celular no canto da tela (desenho de campo/menu/dica, recado EF): chega tremendo, com bzz bzz. DICA.mostra({ de, foto, html, seg }); uma por vez, o resto espera na fila.
// som(): devolve { AC, saida } ou null com o som desligado; usa o som do jogo, então respeita o botão Som.
import { UI } from './interface/ponte.js?v=72';
export function fazDica(som){
  let el = null, rel = 0; const fila = [];
  const bz = () => { const S = som(); if (navigator.vibrate) try { navigator.vibrate([230, 110, 230]); } catch (_) {} if (!S) return; const { AC, saida } = S, t = AC.currentTime + .02, m = AC.createGain(), f = AC.createBiquadFilter(); m.gain.value = .16; f.type = 'lowpass'; f.frequency.value = 720; m.connect(f).connect(saida);
    for (const q of [0, .34]) for (const [h, v] of [[158, 1], [316, .42], [474, .24], [637, .12]]){ const o = AC.createOscillator(), g = AC.createGain(); o.type = h < 200 ? 'square' : 'sawtooth'; o.frequency.setValueAtTime(h * .9, t + q); o.frequency.linearRampToValueAtTime(h, t + q + .05); o.frequency.linearRampToValueAtTime(h * .93, t + q + .26); g.gain.setValueAtTime(0, t + q); g.gain.linearRampToValueAtTime(v, t + q + .02); g.gain.setValueAtTime(v, t + q + .2); g.gain.linearRampToValueAtTime(0, t + q + .26); o.connect(g).connect(m); o.start(t + q); o.stop(t + q + .28); } };
  function prox(){ const d = fila[0]; if (!d) return; el = {}; if (UI.recado(d)) bz(); clearTimeout(rel); rel = setTimeout(fecha, (d.seg || 9) * 1000); }
  function fecha(){ if (!el) return; el = null; clearTimeout(rel); UI.tiraRecado(); setTimeout(() => { fila.shift(); prox(); }, 450); }
  return { mostra(d){ fila.push(d); if (fila.length === 1) prox(); }, fecha, get aberta(){ return !!el; } };
}
