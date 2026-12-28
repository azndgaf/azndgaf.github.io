// Parkour dentro do jogo: Espaço resolve o obstáculo, C desce. A regra é de sobe.js, a decisão é da Física, o corpo é da Animação, as bordas são da Obra.
// Enquanto o corpo sobe, anda em cima ou desce, quem manda no jogador é este arquivo; no chão, volta tudo ao jogo.
import { Cenario, decide, paraAnima, quadrilEm, atualiza } from './fisica_parkour.js?v=70';
import { novoParkour } from './anima_parkour.js?v=70';
import { abreBordas } from './bordas.js?v=70';
import { criaSobe } from './sobe.js?v=70';
import { bancoDe } from './clipes.js?v=70';
import { fere } from './armas.js?v=70';
import { METRO } from './avenida.js?v=70';
import { boxes, trees, groundH } from '../shared.js?v=70';
import * as THREE from 'three';

const lim = (x, a, b) => Math.max(a, Math.min(b, x)), OLHO = 1.6, V3 = THREE.Vector3, CSS = 'position:fixed;left:50%;bottom:33%;transform:translateX(-50%);z-index:39;pointer-events:none;display:none;font:600 17px/1 Barlow,"Segoe UI",sans-serif;color:#f1eee6;text-shadow:0 1px 3px #000c;white-space:nowrap';
export function criaSobeDoJogo({ R, P, corpo, primeira, olhar, teclas, molhado, life, toast, pode, maos }){
  let C = null, nCx = -1, S = null, M = null, tC = 0, t = 0, base = null, dono = null, preso = false, vy = 0, cai = null, carroDe = null, antes = { x: 0, z: 0 }; const cid = R.rua.cidade, j = cid.jogador, carros = [], bordas = [], o3 = [0, 0, 0], pv = new V3(), q0 = new THREE.Quaternion();
  const dicaE = document.createElement('div'); dicaE.style.cssText = CSS; document.body.append(dicaE); let dicaV = '';
  // muros, lajes e grades de verdade: MASP e Augusta. O resto da avenida usa as caixas de colisão do jogo
  for (const f of ['masp-bordas.json', 'augusta-bordas.json']) fetch(new URL('../../obra/dados/' + f, import.meta.url)).then((r) => r.ok ? r.json() : null).then((d) => { if (d){ bordas.push(abreBordas(d)); nCx = -1; } }).catch(() => {});
  // a entrada do metrô é um buraco com guarda-corpo, e o jogo a trata como caixa cheia: ali ninguém sobe
  const buraco = (b) => b[4] < 1.8 && Math.min(b[1] - b[0], b[3] - b[2]) > .8 && METRO.some((m) => Math.abs((b[0] + b[1]) / 2 - m[0]) < 9 && (b[2] + b[3]) / 2 * m[1] > 14 && (b[2] + b[3]) / 2 * m[1] < 27);
  function monta(){ nCx = boxes.length; C = Cenario.doJogo({ boxes: boxes.filter((b) => !buraco(b)), trees, groundH }, { materialDe: (b) => b[4] - (b[5] || 0) < 1.2 ? 'concreto' : 'reboco' }); for (const b of bordas) b.noCenario(C); const e = S && S.e; S = criaSobe({ C, decide, chao: groundH }); if (e) Object.assign(S.e, e); }
  // só os carros a menos de 9 m, com a caixa do modelo que está desenhado
  function poeCarros(){ carros.length = 0; for (const c of life.vehicles){ const dx = c.x - P.x, dz = c.z - P.z; if (dx * dx + dz * dz > 81 || c.type === 4 || c.meu && c.din) continue; const i = life.cars && life.cars.modelos[c.model], y = c.fora ? (c.yawF ?? (c.dir > 0 ? 0 : Math.PI)) : (c.dir > 0 ? 0 : Math.PI) + (c.rumo || 0); if (!i) continue; carros.push({ id: 'c' + life.vehicles.indexOf(c), x: c.x, y: groundH(c.x, c.z), z: c.z, yaw: y, v: Math.abs(c.v || 0), len: i.len, larg: i.larg || 1.8, alt: i.alt || 1.48, c }); } C.poeCarros(carros); }
  const ator = () => { const B = corpo(); return B && B.ator ? B.ator : null; }, opc = () => ({ molhado: molhado(), mao: maos() }), rumo = () => olhar()[0] + Math.PI;
  function segura(){ const B = corpo(); if (B && !preso){ preso = B.preso = true; const A = B.ator; if (A && !A.chaoAntes){ A.chaoAntes = A.chao; A.chao = (x, z) => S && S.e.fase !== 'chao' && S.e.y - groundH(x, z) > .3 ? C.apoio(x, z, S.e.y + .05).y : groundH(x, z); } } }
  function solta(){ const B = corpo(); if (preso){ preso = false; if (B){ B.preso = false; if (B.assume && B.ator) B.assume(.3); } } j.alto = 0; carroDe = null; M = null; }
  // começa o movimento. O corpo pisa no pé certo antes: a Animação acerta a passada
  function comeca(q){ segura(); t = 0; base = q.plano; dono = null; M = null; const A = ator(), e = S.e; carroDe = base.obstaculo && base.obstaculo.carro ? base.obstaculo.carro.c : null;
    if (q.clipe && A && bancoDe(A, 'parkour', [q.clipe]) && A.C[q.clipe]){ const p = paraAnima(base, { y: e.y, v: e.v, folego: e.folego, molhado: molhado() }), F = A.C[q.clipe].ficha, vem = F.v0 || 0; p.mov = q.clipe; p.v = lim(e.v, 0, Math.max(vem, 1)); if (F.sai !== undefined && F.sai !== null) p.sai = lim(base.obstaculo.d, .28, F.sai); M = novoParkour(A.banco, { ator: A, plano: p, aviso: (x) => { S3.avisos.push(x.tipo); if (S3.avisos.length > 60) S3.avisos.shift(); if (S3.aoAviso) S3.aoAviso(x); } }); if (M) dono = { v: e.v, x: e.x, z: e.z, correndo: true, t: 0 }; } }
  function acaba(x, y, z, r){ const B = corpo(), l = base && base.queda ? base.queda.lesao || 0 : 0; if (l > .02) fere(j.saude, { parte: Math.random() < .5 ? 'perna_e' : 'perna_d', dano: l * 70 }); const f = S.chega(x, y, z, r); base = null; M = null; if (f === 'chao') solta(); void B; }
  function queda(h){ const e = S.e; cai = { y: e.y, v: 0, h }; segura(); }
  // um passo. Devolve true enquanto o jogador é daqui
  function passo(dt){ if (!C || (tC -= dt) < 0 && boxes.length !== nCx){ monta(); } if (tC < 0) tC = 1; const e = S.e, A = ator(); if (!pode()){ if (e.fase !== 'chao'){ e.fase = 'chao'; solta(); } dica(null); antes.x = P.x; antes.z = P.z; return false; }
    if (A && !S3.clipes) S3.clipes = bancoDe(A, 'parkour', ['sobe_120', 'muro_200']);      // pede os movimentos assim que o corpo existe
    if (e.fase === 'chao'){ const v = Math.hypot(P.x - antes.x, P.z - antes.z) / Math.max(dt, .001); e.v += (Math.min(v, 9) - e.v) * Math.min(1, dt * 14); e.x = P.x; e.z = P.z; e.y = groundH(P.x, P.z); e.rumo = rumo(); antes.x = P.x; antes.z = P.z; S.descansa(dt); if (tDica(dt)){ poeCarros(); } dica(S.dica(dt, { ...opc(), quieto: false })); return false; }
    antes.x = P.x; antes.z = P.z; e.rumo = e.fase === 'alto' && Math.hypot(e.vx || 0, e.vz || 0) > .2 ? e.rumo : rumo(); poeCarros();
    if (e.fase === 'faz'){ dica(null); t += dt;
      if (M){ if (dono.correndo){ // os últimos passos até o pé de impulso
          const F = M.ficha, ini = M.inicio, dx = ini.x - dono.x, dz = ini.z - dono.z, d = Math.hypot(dx, dz), quer = F.inicio ? 1.2 : lim(Math.max(dono.v, F.v0 || 2.4), 1.6, 5.4); dono.v += lim(quer - dono.v, -6 * dt, 7 * dt); dono.t += dt; const r = base.obstaculo ? Math.atan2(-base.obstaculo.nx, -base.obstaculo.nz) : e.rumo, chega = M.prepara(dt, { x: dono.x, y: e.y, z: dono.z, v: dono.v }) || dono.t > 1.4 || F.inicio && d < .06;
          if (!chega){ const p = Math.min(dono.v * dt, d || 1), ux = d ? dx / d : 0, uz = d ? dz / d : 0; dono.x += ux * p; dono.z += uz * p; A.anda(dt, { x: dono.x, y: e.y, z: dono.z, vx: ux * dono.v, vz: uz * dono.v, sent: M.prep.k, olhar: F.inicio ? undefined : r }); P.x = dono.x; P.z = dono.z; P.y = e.y + OLHO; return true; } dono.correndo = false; }
        if (carroDe && !atualiza(base, C, t)){ if (M.desiste()){ acaba(M.saida.x, e.y, M.saida.z); return true; } }
        M.passo(dt); A.O('Pelvis').getWorldPosition(pv); P.x = pv.x; P.z = pv.z; P.y += (pv.y + .70 - P.y) * Math.min(1, dt * 16); j.alto = Math.max(0, P.y - OLHO - groundH(P.x, P.z)); if (M.pronto) acaba(M.saida.x, M.saida.y, M.saida.z, M.saida.rumo); return true; }
      // movimento curto, ou corpo sem clipe: a curva do quadril da Física
      quadrilEm(base, Math.min(t, base.dura), o3); const px = P.x, pz = P.z; P.x = o3[0]; P.z = o3[2]; P.y = o3[1] - .93 + OLHO; if (A) A.anda(dt, { x: P.x, y: o3[1] - .93, z: P.z, vx: (P.x - px) / dt, vz: (P.z - pz) / dt }); j.alto = Math.max(0, o3[1] - .93 - groundH(P.x, P.z)); if (t >= base.dura) acaba(base.saida.x, base.saida.y, base.saida.z); return true; }
    if (cai){ cai.v += 9.81 * dt; e.y -= cai.v * dt; const a = C.apoio(e.x, e.z, e.y + .1, .1); if (e.y <= a.y){ const h = cai.y - a.y; e.y = a.y; cai = null; if (h > 2.4) fere(j.saude, { parte: 'perna_d', dano: (h - 2.2) * 22 }); S.chega(e.x, e.y, e.z); if (e.fase === 'chao'){ P.set(e.x, e.y + OLHO, e.z); solta(); return true; } } P.set(e.x, e.y + OLHO, e.z); if (A) A.anda(dt, { x: e.x, y: e.y, z: e.z, vx: 0, vz: 0 }); return true; }
    // em cima: anda, com a beira segurando
    const K = teclas(), f = (K.KeyW ? 1 : 0) - (K.KeyS ? 1 : 0), s = (K.KeyD ? 1 : 0) - (K.KeyA ? 1 : 0), y = olhar()[0], sy = Math.sin(y), cy = Math.cos(y), l = Math.hypot(f, s) || 1, vm = K.ShiftLeft || K.ShiftRight ? 3.4 : 1.5; e.vx = (e.vx || 0) + ((-sy * f + cy * s) / l * vm - (e.vx || 0)) * Math.min(1, dt * 8); e.vz = (e.vz || 0) + ((-cy * f - sy * s) / l * vm - (e.vz || 0)) * Math.min(1, dt * 8); const x0 = e.x, z0 = e.z;
    if (S.semApoio() > .3){ queda(S.semApoio()); return true; } S.anda(dt, Math.hypot(e.vx, e.vz) > .05 ? e.vx : 0, Math.hypot(e.vx, e.vz) > .05 ? e.vz : 0); const vx = (e.x - x0) / dt, vz = (e.z - z0) / dt; P.x = e.x; P.z = e.z; P.y += (e.y + OLHO - P.y) * Math.min(1, dt * 12); j.alto = Math.max(0, e.y - groundH(e.x, e.z)); if (A) A.anda(dt, { x: e.x, y: e.y, z: e.z, vx, vz, olhar: primeira() ? rumo() : undefined });
    { const a = C.apoio(e.x, e.z, e.y + .05, .1); carroDe = a.caixa && a.caixa.carro ? a.caixa.carro.c : null; if (carroDe && carroDe.sim && (S3.tCarro = (S3.tCarro || 0) - dt) <= 0){ S3.tCarro = 2.5; cid.transito.assusta(carroDe.sim, 'abaixa', 3); if (!S3.noCarro){ S3.noCarro = true; cid.crime('dano', { x: e.x, z: e.z }); } } if (!carroDe) S3.noCarro = false; }
    if (e.fase === 'chao'){ solta(); return true; } S.descansa(dt); dica(S.dica(dt, { ...opc() })); return true; }
  let tD = 0; const tDica = (dt) => (tD -= dt) < 0 && ((tD = .1), true);
  function dica(d){ const v = d ? d.tecla + d.texto : ''; if (v === dicaV) return; dicaV = v; dicaE.style.display = d ? 'block' : 'none'; if (d){ const k = document.createElement('kbd'); k.textContent = d.tecla; k.style.cssText = 'display:inline-block;min-width:24px;padding:4px 8px;margin-right:8px;text-align:center;background:#f1eee6;color:#16171a;border-radius:3px;font:inherit;font-size:15px;text-shadow:none'; dicaE.replaceChildren(k, d.texto[0].toUpperCase() + d.texto.slice(1)); } }
  function aperta(quer){ if (!C) monta(); if (!pode() || cai || S.e.fase === 'faz') return false; poeCarros(); S.e.rumo = rumo(); const q = S.aperta(quer, opc()); if (q.ok){ comeca(q); return true; } if (q.texto) toast(q.texto, 1.8); return S.e.fase === 'alto'; }
  addEventListener('keydown', (e) => { if (e.repeat || !pode()) return; if (e.code === 'Space'){ aperta('sobe'); } else if (e.code === 'KeyC' && S && S.e.fase !== 'chao'){ aperta('desce'); e.stopImmediatePropagation(); } }, true);
  // de olhos: a câmera segue a cabeça do corpo, sem virar o olhar de quem joga
  function filma(cam, dt){ const A = ator(); if (!A || !primeira() || !S || S.e.fase !== 'faz' || !M || dono.correndo) return; A.olho(pv, q0, dt); cam.position.lerp(pv, .85); }
  const S3 = { passo, aperta, filma, avisos: [], aoAviso: null, get e(){ return S && S.e; }, get C(){ return C; }, olha: (q, o) => { poeCarros(); return S.olha(q, o); }, get dono(){ return !!S && S.e.fase !== 'chao'; }, get dica(){ return dicaV; }, get M(){ return M; }, poeCarros, get medidas(){ return M ? { t: M.t, fase: M.fase, falta: M.prep.falta } : null; } }; return S3; }
