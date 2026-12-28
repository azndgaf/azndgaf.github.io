// Chão da Augusta para o carro. O jogo tem uma laje plana em y = 0 na cidade inteira; na ladeira ela sai e entra a malha da rua.
//   chao(mundo, rua, Jolt)            no lugar da linha "a pista" do dirigir.js
//   laje(mundo, rua, ...argumentos)   no lugar de mundo.laje, para a calçada da Paulista parar na emenda
import { Z0, FAIXA, FIM, CASAS as K } from './augusta.js?v=69';
const ZF = 408;
export function pista(mundo, x0, x1, z0, z1){ for (const q of [[x0, x1, z0, Z0], [x0, FAIXA.x0, Z0, z1], [FAIXA.x1, x1, Z0, K.z0], [K.x1, x1, K.z0, K.z1], [FAIXA.x1, x1, K.z1, z1]]) mundo.estatico(q[0], q[1], -2, 0, q[2], q[3]); }
export function laje(mundo, x0, x1, z0, z1, h, b){ if (z0 < 0 || x1 <= FAIXA.x0 || x0 >= FAIXA.x1) return mundo.laje(x0, x1, z0, z1, h, b); mundo.laje(x0, x1, z0, Z0, h, b); if (x0 < FAIXA.x0) mundo.estatico(x0, FAIXA.x0, -.5, h, Z0, z1); if (x1 > FAIXA.x1) mundo.estatico(FAIXA.x1, x1, -.5, h, Z0, z1); }
// malha de um retângulo, em placas: cada uma com a sua caixa, para a busca do motor continuar barata. serve(x, z) diz que quadradinho entra
function malha(mundo, h, x0, x1, z0, z1, serve){ const J = mundo.J, st = .5, nx = Math.round((x1 - x0) / st), nz = Math.round((z1 - z0) / st), Y = new Float32Array((nx + 1) * (nz + 1)), sim = serve && new Uint8Array((nx + 1) * (nz + 1));
  for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++){ const x = x0 + i * st, z = z0 + j * st + (j ? 0 : 1e-4), k = j * (nx + 1) + i; if (sim && !(sim[k] = serve(x, z) ? 1 : 0)) continue; Y[k] = h(x, z); }
  const PZ = 21; for (let j0 = 0; j0 < nz; j0 += PZ){ const L = [], ok = (i, j) => !sim || sim[j * (nx + 1) + i]; for (let j = j0; j < Math.min(nz, j0 + PZ); j++) for (let i = 0; i < nx; i++) if (ok(i, j) && ok(i + 1, j) && ok(i, j + 1) && ok(i + 1, j + 1)) L.push([i, j, i, j + 1, i + 1, j], [i + 1, j, i, j + 1, i + 1, j + 1]); if (!L.length) continue;
    const T = new J.TriangleList(), a = new J.Float3(0, 0, 0), b = new J.Float3(0, 0, 0), c = new J.Float3(0, 0, 0), poe = (f, i, j) => { f.x = x0 + i * st; f.y = Y[j * (nx + 1) + i]; f.z = z0 + j * st; };
    T.resize(L.length); L.forEach((q, k) => { const t = T.at(k); poe(a, q[0], q[1]); poe(b, q[2], q[3]); poe(c, q[4], q[5]); t.set_mV(0, a); t.set_mV(1, b); t.set_mV(2, c); }); const s = new J.MeshShapeSettings(T), r = s.Create(); if (r.HasError()) throw new Error('malha da ladeira: ' + r.GetError().c_str()); mundo.nEst++; mundo.corpo(r.Get(), 0, 0, 0, 0, J.EMotionType_Static, 0, .8); for (const o of [T, a, b, c]) J.destroy(o); } }
export function chao(mundo, rua){ const h = rua.altura, ch = globalThis.__augusta?.chao; malha(mundo, h, FAIXA.x0, FAIXA.x1, Z0, ZF); if (ch) malha(mundo, h, FAIXA.x1, K.x1, K.z0, K.z1, (x, z) => ch.ponto(x, z).d < 3.2);
  for (const b of globalThis.__augusta?.soCarro || []) mundo.estatico(b[0], b[1], b[5], b[4], b[2], b[3]);
  for (const [a, b, c, d] of [[FAIXA.x0 - 3, FAIXA.x1 + 3, FIM + .6, FIM + 2.6]]) mundo.estatico(a, b, -20, 4, c, d);
  if (mundo.fis){ mundo.fis.ter.altura = (x, z) => z > Z0 && z < ZF && x > FAIXA.x0 && x < FAIXA.x1 || x >= FAIXA.x1 && x < K.x1 && z > K.z0 && z < K.z1 ? h(x, z) : 0; } }
