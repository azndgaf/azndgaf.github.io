// Reprodução da trava da v43 (recado DM): tabela de colisão do boneco sem referência própria é apagada quando o primeiro boneco sai; o seguinte usa tabela morta.
import initJolt from 'jolt-physics/wasm-compat';
import { Mundo, Boneco, PECAS } from '/home/claude/paulista/js/boneco.js';
import fs from 'fs';
const Jolt = await initJolt(), ESQ = JSON.parse(fs.readFileSync('/home/claude/paulista/data/esqueleto.json'));
function roda(comRef){
  const m = new Mundo(Jolt); m.filtro = new Jolt.GroupFilterTable(PECAS.length); if (comRef) m.filtro.AddRef(); PECAS.forEach(([n, pai], i) => { if (pai) m.filtro.DisableCollision(i, PECAS.findIndex((p) => p[0] === pai)); });
  const refs = []; try {
    for (let k = 1; k <= 12; k++){ const b = new Boneco(m, ESQ.homem, 76, [0, .05, 0], 0, k, .18); refs.push(m.filtro.GetRefCount()); m.passo(60); b.tira(); refs.push(m.filtro.GetRefCount()); m.passo(10); }
    return { comRef, ok: true, referencias: refs.slice(0, 6) };
  } catch (e){ return { comRef, ok: false, erro: String(e.message || e).slice(0, 80), bonecosAntesDoErro: Math.floor(refs.length / 2), referencias: refs.slice(0, 6) }; }
}
console.log(JSON.stringify(roda(true))); console.log(JSON.stringify(roda(false)));
