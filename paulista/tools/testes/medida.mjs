globalThis.document = { hidden: false }; const { criaMedida } = await import('../../js/medida.js'); let r = 0; const ok = (n, c, d = '') => { if (!c) r++; console.log(c ? 'OK  ' : 'FALHOU', n, d); };
{ const M = criaMedida(); let t = 0, b = 0; for (let i = 0; i < 700; i++){ t += 16; if (M.quadro(16, true, t).podeBaixar) b = b || t; } ok('na frente, só pode baixar depois de 10 s', b >= 10000 && b < 10100, b);
  let v = 0; for (let i = 0; i < 40; i++){ t += 1000; if (M.quadro(1000, false, t).vale) v++; } ok('aba atrás: nada conta', v === 0); t += 16; ok('avisa a volta', M.quadro(16, true, t).voltou); t += 16; ok('depois da volta conta, mas não baixa', M.quadro(16, true, t).vale && !M.podeBaixar);
  for (let i = 0; i < 700; i++){ t += 16; M.quadro(16, true, t); } t += 500; M.quadro(500, true, t); t += 16; M.quadro(16, true, t); ok('um tranco zera os 10 s', !M.podeBaixar); }
{ const M = criaMedida(); let t = 0, b = 0, v = 0; for (let i = 0; i < 60; i++){ t += 1000; if (M.quadro(1000, true, t).vale) v++; } ok('1 quadro por segundo, mesmo com foco, nunca vale', v === 0); }
{ const M = criaMedida(); let t = 0, b = 0; for (let i = 0; i < 100; i++){ t += 250; if (M.quadro(250, true, t).podeBaixar) b = b || t; } ok('placa fraca de verdade ainda consegue baixar', b > 0 && b < 16000, b); }
process.exit(r ? 1 : 0);
