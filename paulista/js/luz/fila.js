// Evita a travada de 36 a 48 ms quando o quadro custa mais que o intervalo do monitor: sem isto o Chrome enfileira quadros na placa e depois segura todos de uma vez.
// Medido na RTX 2060 a 2957 x 1168, MASP novo: 19 travadas em 2,5 s viraram 0, o pior quadro caiu de 42 para 12 ms, e os quadros por segundo ficaram iguais.
//   const fila = criaFila(renderer);  no laço: if (!fila.cabe()) { requestAnimationFrame(loop); return; }  ... desenha ...  fila.mandou();
// Se pular, não atualize 'last' (o tempo): o próximo quadro anda o que faltou.
export function criaFila(renderer, max = 2){
  const gl = renderer.getContext(); let F = [], t0 = 0; if (!gl.fenceSync) return { cabe: () => true, mandou(){} };
  return { cabe(){ F = F.filter((f) => { const s = gl.clientWaitSync(f, 0, 0); if (s === gl.TIMEOUT_EXPIRED) return true; gl.deleteSync(f); return false; }); const agora = performance.now(); if (F.length < max || agora - t0 > 250) { if (F.length >= max){ F.forEach((f) => gl.deleteSync(f)); F = []; } return true; } return false; },
    mandou(){ const f = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); gl.flush(); if (f) F.push(f); t0 = performance.now(); } };
}
