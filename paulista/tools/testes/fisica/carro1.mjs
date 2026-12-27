// Protótipo isolado do carro do jogador (recado DC 1): mede o que o carro faz antes de ir para a avenida.
import initJolt from 'jolt-physics/wasm-compat';
import { MundoV, Carro, FICHAS } from '/home/claude/paulista/js/veiculo.js';
import fs from 'fs';
const Jolt = await initJolt(); const RD = JSON.parse(fs.readFileSync('/home/claude/cars/rodas_lidas.json')), INFO = JSON.parse(fs.readFileSync('/home/claude/paulista/assets/carros/carros.json'));
const so = process.argv[2];
function novo(id, extra){ const m = new MundoV(Jolt); m.estatico(-3000, 3000, -1, 0, -3000, 3000); if (extra) extra(m); const info = INFO.find((i) => i.id === id), c = new Carro(m, info, RD[id].map((r) => [r[0], r[1], r[3], r[2]]), 0, .02, 0, 0); return { m, c }; }
const anda = (o, n, f) => { for (let k = 0; k < n; k++){ if (f) f(k); o.m.passo(1 / 120); } };
const out = {};
for (const id of Object.keys(FICHAS)){ if (so && !id.includes(so)) continue; const R = {};
  // 1) repouso: assenta, não treme, roda no chão na altura do desenho
  let o = novo(id); anda(o, 600, () => o.c.entrada(0, 0, 0, false)); let e = o.c.estado(); R.repouso = { alturaDoCorpoCm: +(e.y * 100).toFixed(1), velocidade: +Math.abs(e.v).toFixed(3), molaCm: e.rodas.map((r) => +((r.sus - e.repouso) * 100).toFixed(1)), noChao: e.rodas.every((r) => r.chao) };
  // 2) arrancada: 0 a 100 km/h, e a velocidade aos 60 s
  let t100 = null, t60 = null, giroEsperado = 0; anda(o, 120 * 60, (k) => { o.c.comando(true, false, 0, false, 1 / 120); const v = o.c.v; if (t60 === null && v >= 60 / 3.6) t60 = k / 120; if (t100 === null && v >= 100 / 3.6) t100 = k / 120; });
  e = o.c.estado(); R.arrancada = { de0a60s: t60, de0a100s: t100, kmhAos60s: +(e.v * 3.6).toFixed(0), marcha: e.marcha, rpm: Math.round(e.rpm), desvioLateralM: +e.z.toFixed(2) };
  // 3) giro da roda: velocidade angular medida contra velocidade / raio (rodas de trás, que não tracionam nos carros de passeio)
  R.giro = { esperadoRadS: +(e.v / o.c.rodas[2][3]).toFixed(1), medidoRadS: +e.rodas[2].w.toFixed(1) };
  // 4) freada de 100 km/h (ou da máxima, se não chega lá) até parar
  o.m.destroi(); o = novo(id); const v0 = Math.min(100, R.arrancada.kmhAos60s - 3) / 3.6; anda(o, 240, () => o.c.entrada(0, 0, 0, false)); { const J = Jolt, l = new J.Vec3(v0, 0, 0); o.m.bi.SetLinearVelocity(o.c.corpo.GetID(), l); J.destroy(l); for (let i = 0; i < 4; i++) o.c.vc.GetWheel(i).SetAngularVelocity(v0 / o.c.rodas[i][3]); }
  const x0 = o.c.estado().x; let tp = 0; anda(o, 120 * 12, (k) => { o.c.comando(false, true, 0, false, 1 / 120); if (!tp && o.c.v < .3) tp = k / 120; if (tp) o.c.entrada(0, 0, 1, false); }); e = o.c.estado(); R.freada = { deKmh: +(v0 * 3.6).toFixed(0), metros: +(e.x - x0).toFixed(1), segundos: tp, desvioLateralM: +e.z.toFixed(2) };
  // 5) curva: 30 km/h com o volante todo para a direita; o carro tem de ir para +z (direita) e o raio medido sai do percurso
  o.m.destroi(); o = novo(id); anda(o, 120 * 14, (k) => { const v = o.c.v; o.c.entrada(v < 30 / 3.6 ? .6 : (v > 31 / 3.6 ? 0 : .15), k > 120 * 8 ? 1 : 0, 0, false); }); e = o.c.estado(); const w = o.c.corpo.GetAngularVelocity().GetY(); R.curva = { paraOndeFoi: e.z > 0 ? 'direita' : 'ESQUERDA (errado)', raioM: +(Math.abs(e.v / w)).toFixed(1), kmh: +(e.v * 3.6).toFixed(0) };
  // 6) guia de 15 cm a 12 km/h de frente e parede a 50 km/h
  o.m.destroi(); o = novo(id, (m) => { m.estatico(8, 60, 0, .15, -20, 20); m.estatico(80, 82, 0, 6, -20, 20); }); let yMax = 0; anda(o, 120 * 6, () => { o.c.entrada(o.c.v < 12 / 3.6 ? .5 : 0, 0, 0, false); yMax = Math.max(yMax, o.c.estado().y); }); e = o.c.estado(); R.guia = { subiu: e.x > 12 && e.y > .1, alturaCm: +(e.y * 100).toFixed(1), picoCm: +(yMax * 100).toFixed(1) };
  { const J = Jolt, l = new J.Vec3(50 / 3.6, 0, 0); o.c.poe(60, .17, 0, 0); anda(o, 120); o.m.bi.SetLinearVelocity(o.c.corpo.GetID(), l); J.destroy(l); } let xMax = 0; anda(o, 120 * 4, () => { o.c.entrada(0, 0, 0, false); xMax = Math.max(xMax, o.c.estado().x + o.c.info.len / 2); }); e = o.c.estado(); R.parede = { frenteMaisLongeX: +xMax.toFixed(2), atravessou: xMax > 80.3, parouEm: +e.x.toFixed(1), inteiro: Number.isFinite(e.y) && e.y < 1.5 };
  // 7) custo de um passo com o carro andando
  o.m.destroi(); o = novo(id); const t0 = performance.now(); anda(o, 2400, () => o.c.comando(true, false, .2, false, 1 / 120)); R.msPorPasso = +((performance.now() - t0) / 2400).toFixed(4); o.m.destroi();
  out[id] = R; console.log(id, JSON.stringify(R)); }
fs.writeFileSync('/home/claude/fis/carro1.json', JSON.stringify(out, null, 1));
