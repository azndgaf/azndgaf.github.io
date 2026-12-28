// Quando a medida da placa vale. Aba atrás de outra recebe um quadro por segundo: isso não é placa lenta, e já derrubou o Ultra para Baixa (993 x 416) sem volta (28/12/2026).
export const VAO = 200, FRENTE = 10000;      // intervalo que não conta; tempo seguido com a aba na frente antes de a imagem poder baixar
export function criaMedida(){
  let desde = -1, fora = true, lentos = 0; const M = { vale: false, podeBaixar: false, voltou: false };
  // ms: intervalo entre quadros; frente: aba visível e em foco
  M.quadro = (ms, frente, agora) => { M.voltou = false; const buraco = ms > VAO;
    if (!frente || document.hidden){ fora = true; desde = -1; lentos = 0; M.vale = M.podeBaixar = false; return M; }
    if (fora){ fora = false; desde = agora; lentos = 0; M.voltou = true; M.vale = M.podeBaixar = false; return M; }
    // um tranco solto zera a contagem; quinze seguidos, com a aba na frente, são placa fraca de verdade, e aí a imagem precisa poder baixar
    lentos = buraco && ms < 900 ? lentos + 1 : 0; M.vale = !buraco || lentos >= 15; if (!M.vale) desde = agora; M.podeBaixar = M.vale && agora - desde >= FRENTE; return M; };
  return M;
}
