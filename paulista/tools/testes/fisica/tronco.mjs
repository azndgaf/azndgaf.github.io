// Recado DO 1: carro a 20, 40 e 80 km/h contra um tronco (cilindro de 24 cm de raio) e contra um poste fino (8 cm): estado sempre finito, não atravessa, velocidade sã.
import initJolt from 'jolt-physics/wasm-compat';
import { MundoV, Carro } from '/home/claude/paulista/js/veiculo.js';
import fs from 'fs';
const Jolt = await initJolt(), INFO = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/carros/carros.json')).find((i) => i.id === 'hyundai-hb20');
for (const raio of [.24, .08]) for (const kmh of [20, 40, 80]) for (const dz of [0, .6]){
  const m = new MundoV(Jolt); m.estatico(-300, 300, -1, 0, -300, 300); m.cilindro(30, dz, raio, 4); const c = new Carro(m, INFO, INFO.rodas, 0, .02, 0, 0), v0 = kmh / 3.6;
  for (let k = 0; k < 120; k++){ c.entrada(0, 0, 0, false); m.passo(1 / 120); } { const l = new Jolt.Vec3(v0, 0, 0); m.bi.SetLinearVelocity(c.corpo.GetID(), l); Jolt.destroy(l); c.poe; }
  let finito = true, vMax = 0, xMax = 0, yMax = 0; { const l = new Jolt.Vec3(v0, 0, 0); c.poe(20, .02, 0, 0); m.bi.SetLinearVelocity(c.corpo.GetID(), l); Jolt.destroy(l); }
  for (let k = 0; k < 120 * 5; k++){ c.entrada(0, 0, 0, false); m.passo(1 / 120); const e = c.estado(), lv = c.corpo.GetLinearVelocity(), av = c.corpo.GetAngularVelocity(), s = Math.hypot(lv.GetX(), lv.GetY(), lv.GetZ()); if (!Number.isFinite(e.x + e.y + e.z + e.q[0] + e.q[3] + s + av.GetY())) finito = false; vMax = Math.max(vMax, s); if (Math.abs(e.z) < .5) xMax = Math.max(xMax, e.x + INFO.len / 2); yMax = Math.max(yMax, e.y); }
  const e = c.estado(); console.log(JSON.stringify({ raioCm: raio * 100, kmh, deslocadoM: dz, finito, maiorVelocidadeKmh: +(vMax * 3.6).toFixed(0), atravessou: dz === 0 && e.x - INFO.len / 2 > 30.3, alturaMaxCm: +(yMax * 100).toFixed(0), parouEmX: +e.x.toFixed(1) })); m.destroi(); }
