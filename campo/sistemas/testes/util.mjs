let bons = 0; const maus = [];
export function ok(nome, passou, valor){ if (passou) bons++; else maus.push(nome + (valor === undefined ? '' : ` (deu ${Array.isArray(valor) ? valor.join(', ') : valor})`)); }
export function fim(){ console.log(`${bons} de ${bons + maus.length} passaram`); for (const m of maus) console.log('  FALHOU: ' + m); if (maus.length) process.exitCode = 1; }
export function tempo(f){ const a = performance.now(); f(); return performance.now() - a; }
