// Ritmo do quadro nas páginas de interior: não deixa o navegador enfileirar quadros (fila.js, da Luz), mede o tempo de placa de verdade e, só quando passa da meta, baixa um degrau de resolução.
//   const ritmo = criaRitmo(renderer); no laço: if (!ritmo.cabe()) return; ... ritmo.comeca(); desenha(); ritmo.termina();
import { criaFila } from '../../luz/fila.js?v=70';
export function criaRitmo(R, { meta = 8.6, degraus = [1, .88, .76, .66] } = {}){
  const gl = R.getContext(), ext = gl.getExtension('EXT_disjoint_timer_query_webgl2'), fila = criaFila(R), cheio = R.getPixelRatio(); let at = null, espera = [], ms = 0, n = 0, d = 0, soma = 0, conta = 0, ultima = 0, solto = true;
  const poe = (k) => { d = k; R.setPixelRatio(cheio * degraus[k]); soma = conta = 0; ultima = performance.now(); };
  return { get ms(){ return ms; }, get resolucao(){ return degraus[d]; }, temPlaca: !!ext, livre(v){ solto = v; if (!v) poe(0); }, cabe: () => fila.cabe(),
    comeca(){ if (ext && !at && espera.length < 4 && n++ % 2 === 0){ at = gl.createQuery(); gl.beginQuery(ext.TIME_ELAPSED_EXT, at); } },
    termina(){ if (at){ gl.endQuery(ext.TIME_ELAPSED_EXT); espera.push(at); at = null; } fila.mandou();
      while (espera.length && gl.getQueryParameter(espera[0], gl.QUERY_RESULT_AVAILABLE)){ const q = espera.shift(); if (!gl.getParameter(ext.GPU_DISJOINT_EXT)){ const v = gl.getQueryParameter(q, gl.QUERY_RESULT) / 1e6; ms = ms ? ms * .8 + v * .2 : v; soma += v; conta++; } gl.deleteQuery(q); }
      if (solto && conta >= 12 && performance.now() - ultima > 900){ const m = soma / conta; soma = conta = 0; if (m > meta && d < degraus.length - 1) poe(d + 1); else if (d > 0 && m * (degraus[d - 1] / degraus[d]) ** 2 < meta * .86) poe(d - 1); } } };
}
