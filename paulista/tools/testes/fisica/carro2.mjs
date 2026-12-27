import initJolt from 'jolt-physics/wasm-compat';
import { MundoV, Carro } from '/home/claude/paulista/js/veiculo.js';
import fs from 'fs';
const Jolt = await initJolt(); const INFO = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/carros/carros.json')).find((i) => i.id === 'hyundai-hb20');
const m = new MundoV(Jolt); m.estatico(-3000, 3000, -1, 0, -3000, 3000); const c = new Carro(m, INFO, INFO.rodas, 0, .02, 0, 0);
for (let k = 0; k < 360; k++){ c.comando(true, false, 1, false, 1 / 120); m.passo(1 / 120); } let e = c.estado();
console.log('volante à DIREITA: esterço das rodas da frente', e.rodas[0].esterco.toFixed(3), e.rodas[1].esterco.toFixed(3), '| z', e.z.toFixed(2), '(positivo = foi para a direita) | giro', e.rodas.map((r) => r.giro.toFixed(2)).join(' '), '| w', e.rodas.map((r) => r.w.toFixed(1)).join(' '), '| v', e.v.toFixed(2));
// ré: S parado
const c2 = new Carro(m, INFO, INFO.rodas, 0, .02, 30, 0); for (let k = 0; k < 480; k++){ c2.comando(false, true, 0, false, 1 / 120); m.passo(1 / 120); } e = c2.estado(); console.log('S parado por 4 s: x', e.x.toFixed(2), 'v', e.v.toFixed(2), 'marcha', e.marcha, '| w das rodas', e.rodas.map((r) => r.w.toFixed(1)).join(' '));
for (let k = 0; k < 240; k++){ c2.comando(true, false, 0, false, 1 / 120); m.passo(1 / 120); } e = c2.estado(); console.log('depois W por 2 s: v', e.v.toFixed(2), 'marcha', e.marcha);
// freio de mão a 60 km/h com volante: a traseira solta?
const c3 = new Carro(m, INFO, INFO.rodas, 0, .02, 60, 0); for (let k = 0; k < 1200; k++){ c3.comando(true, false, 0, false, 1 / 120); m.passo(1 / 120); } const v0 = c3.v; for (let k = 0; k < 180; k++){ c3.comando(false, false, 1, true, 1 / 120); m.passo(1 / 120); } e = c3.estado(); const yaw = Math.atan2(2 * (e.q[3] * e.q[1] + e.q[0] * e.q[2]), 1 - 2 * (e.q[1] * e.q[1] + e.q[0] * e.q[0]));
console.log('freio de mão a', (v0 * 3.6).toFixed(0), 'km/h com volante por 1,5 s: girou', (yaw * 57.3).toFixed(0), 'graus; rodas de trás', e.rodas[2].w.toFixed(1), e.rodas[3].w.toFixed(1), 'frente', e.rodas[0].w.toFixed(1), '| v', (e.v * 3.6).toFixed(0));
