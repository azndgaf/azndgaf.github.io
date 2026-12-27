import initJolt from 'jolt-physics/wasm-compat';
import { MundoV, Carro } from '/home/claude/paulista/js/veiculo.js';
import fs from 'fs';
const Jolt = await initJolt(), INFO = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/carros/carros.json')).find((i) => i.id === 'hyundai-hb20');
for (const obst of ['nada', 'caixa', 'cilindro']) for (const cast of [true, false]){
  const guarda = Jolt.EMotionQuality_LinearCast; if (!cast) Jolt.EMotionQuality_LinearCast = undefined;
  const m = new MundoV(Jolt); m.estatico(-300, 300, -1, 0, -300, 300); if (obst === 'cilindro') m.cilindro(30, 0, .24, 4); if (obst === 'caixa') m.estatico(29.76, 30.24, 0, 4, -.24, .24);
  const c = new Carro(m, INFO, INFO.rodas, 20, .02, 0, 0); Jolt.EMotionQuality_LinearCast = guarda; let quando = -1;
  for (let k = 0; k < 120 * 4; k++){ if (k === 60){ const l = new Jolt.Vec3(11, 0, 0); m.bi.SetLinearVelocity(c.corpo.GetID(), l); Jolt.destroy(l); } c.entrada(0, 0, 0, false); m.passo(1 / 120); const e = c.estado(); if (quando < 0 && !Number.isFinite(e.x + e.y + e.z)) quando = k; }
  const e = c.estado(); console.log(obst, 'detecção contínua', cast, '| virou número inválido no passo', quando, '| x final', e.x && +e.x.toFixed(1), '| y', e.y && +e.y.toFixed(2)); m.destroi(); }
