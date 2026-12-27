// Critério do recado DN: guia de 15 cm de frente a 20 km/h e a 45 graus a 30 km/h; canteiro de 18 cm por 4 m atravessado a 15 km/h sem entalar.
import initJolt from 'jolt-physics/wasm-compat';
import { MundoV, Carro } from '/home/claude/paulista/js/veiculo.js';
import fs from 'fs';
const Jolt = await initJolt(), INFO = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/carros/carros.json'));
function prova(id, kmh, graus, laje){
  const m = new MundoV(Jolt); m.estatico(-300, 300, -1, 0, -300, 300); laje(m); const info = INFO.find((i) => i.id.includes(id)), yaw = -graus * Math.PI / 180, c = new Carro(m, info, info.rodas, 0, .02, 0, yaw), alvo = kmh / 3.6;
  let arf = 0, rol = 0, ar = [0, 0, 0, 0], piorAr = 0, yMax = 0, quieto = null, passou = false, tGuia = null; const DT = 1 / 120;
  for (let k = 0; k < 120 * 14; k++){ const v = c.v; c.entrada(v < alvo ? .7 : (v > alvo + .3 ? 0 : .2), 0, 0, false, DT); m.passo(DT); const e = c.estado(), q = c.corpo.GetRotation(), f = q.RotateAxisX(), lado = q.RotateAxisZ();
    const dist = e.x * Math.cos(yaw) - e.z * Math.sin(yaw); if (dist < 6) continue; if (tGuia === null && e.rodas.some((r) => r.sus < e.repouso - .03)) tGuia = k * DT;
    if (tGuia === null) continue; arf = Math.max(arf, Math.abs(Math.asin(f.GetY())) * 57.3); rol = Math.max(rol, Math.abs(Math.asin(lado.GetY())) * 57.3); yMax = Math.max(yMax, e.y);
    e.rodas.forEach((r, i) => { ar[i] = r.chao ? 0 : ar[i] + DT; piorAr = Math.max(piorAr, ar[i]); });
    if (k * DT - tGuia > 6){ passou = true; break; } }
  const e = c.estado(); const r = { carro: id, kmh, graus, arfagemGraus: +arf.toFixed(1), rolagemGraus: +rol.toFixed(1), rodaNoArS: +piorAr.toFixed(2), subiuAlemDaGuiaCm: +((yMax - e.y) * 100).toFixed(1), alturaFinalCm: +(e.y * 100).toFixed(1), kmhFinal: +(e.v * 3.6).toFixed(0), andouM: +Math.hypot(e.x, e.z).toFixed(0) }; m.destroi(); return r;
}
const guia = (m) => m.laje(12, 200, -200, 200, .15, ['x-']), canteiro = (m) => m.laje(12, 16, -200, 200, .18, ['x-', 'x+']);
for (const id of ['hb20', 'creta']){ console.log(JSON.stringify(prova(id, 20, 0, guia))); console.log(JSON.stringify(prova(id, 30, 45, guia))); console.log('canteiro', JSON.stringify(prova(id, 15, 0, canteiro))); console.log('canteiro 30 graus', JSON.stringify(prova(id, 12, 60, canteiro))); }
