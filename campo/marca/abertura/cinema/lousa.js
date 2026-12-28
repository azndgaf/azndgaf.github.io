// Marca a lousa do café da Panificadora Flor da Augusta (cavalete, obra/dados/augusta-formas.json) como peça que se esconde: obra.peca(window.__lousa, true) some com ela, false devolve.
// Script comum, antes dos módulos: a malha chega do operário uma vez só, e a cópia da memória some depois que a placa recebe.
window.__lousa = 16383;      // último número do mapa de peças da Obra; as da banca começam do zero
window.__naCelula = (r) => { try { const X = 575.39 - r.ox, Y = -2.705, Z = 94.52 - r.oz; if (Math.abs(X) > 66 || Math.abs(Z) > 66) return;
  for (const g of [r.m, r.rec]){ if (!g || !g.n) continue; const { P, I, D } = g, perto = (i) => Math.abs(P[i * 3] - X) < .46 && Math.abs(P[i * 3 + 2] - Z) < .46 && P[i * 3 + 1] > Y - .06 && P[i * 3 + 1] < Y + 1.05, alto = (i) => P[i * 3 + 1] > Y + .05, V = new Set();
    for (let k = 0; k < I.length; k += 3){ const a = I[k], b = I[k + 1], c = I[k + 2]; if ((alto(a) || alto(b) || alto(c)) && perto(a) && perto(b) && perto(c)) V.add(a).add(b).add(c); }
    for (const i of V) if (D[i * 2 + 1] < 4) D[i * 2 + 1] += window.__lousa * 4; window.__lousaPontos = (window.__lousaPontos || 0) + V.size; } } catch (e){ console.warn('Lousa do café não foi marcada:', e); } };
