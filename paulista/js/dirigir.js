// Dirigir (recado DC 1): F entra no carro mais próximo e sai; W S A D e espaço (freio de mão); câmera atrás e no banco.
// O carro do jogador é um veículo do motor Jolt (js/veiculo.js): motor, câmbio, diferencial, suspensão e pneu por roda.
// O mundo físico é montado com o que a avenida já tem: pista, calçadas, canteiro, caixas de colisão (prédios, bancas, postes) e troncos.
// Os outros carros do trânsito entram como corpos levados pelo trânsito: o jogador bate neles, mas eles ainda não reagem (isso é a próxima versão).
import { THREE, L, XS, STREETS, boxes, trees, groundH } from './shared.js?v=40';
import { banco } from './motoristas.js?v=40';
import { MundoV, Carro } from './veiculo.js?v=40';

const RAIO = 3.6, PI = Math.PI, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), volta = (a) => { a = (a + PI) % (2 * PI); return (a < 0 ? a + 2 * PI : a) - PI; };

export function fazDirigir(life){
  let Jolt = null, mundo = null, carga = null, erro = '', meu = null, dirigindo = false, est = null, tombadoT = 0, passoMs = 0;
  let camModo = 0, camYaw = 0, camPitch = -.16, olhaT = 9, rumoCam = 0, som = null;
  const cin = new Map(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), v = new THREE.Vector3(), um = new THREE.Vector3(1, 1, 1), eu = new THREE.Euler(0, 0, 0, 'YXZ');
  const infoDe = (c) => life.cars && life.cars.modelos[c.model];
  const rumoDe = (c) => c.fora ? (c.yawF || 0) : (c.dir > 0 ? 0 : PI) + (c.rumo || 0);

  function carregar(){
    if (carga) return carga;
    carga = import('jolt-physics').then((m) => m.default()).then((J) => { Jolt = J; monta(); return true; }).catch((e) => { erro = String(e && e.message || e); console.warn('Física do carro não carregou:', erro); carga = null; return false; });
    return carga;
  }
  function monta(){
    mundo = new MundoV(Jolt); const E = 470;
    mundo.estatico(-E, E, -2, 0, -260, 260);                                                   // a pista
    for (const s of [1, -1]){                                                                  // calçadas, abertas onde há rua transversal
      const cortes = STREETS.filter(([, , sd]) => sd === 0 || sd === s).map(([x, hw]) => [x - hw, x + hw]).sort((a, b) => a[0] - b[0]); let x0 = -E;
      for (const [a, b] of [...cortes, [E, E]]){ if (a > x0) mundo.estatico(x0, a, -.5, L.SWH, s > 0 ? L.CURB : -260, s > 0 ? 260 : -L.CURB); x0 = Math.max(x0, b); }
    }
    { let x0 = -E; for (const [a, b] of [...XS.map((x) => [x - 13.5, x + 13.5]).sort((a, b) => a[0] - b[0]), [E, E]]){ if (a > x0) mundo.estatico(x0, a, -.5, L.MEDH, -L.MED, L.MED); x0 = Math.max(x0, b); } }      // canteiro central
    for (const b of boxes){ if ((b[5] || 0) > 2.2 || b[4] < .3 || b[1] - b[0] < .05 || b[3] - b[2] < .05) continue; mundo.estatico(b[0], b[1], b[5] || 0, Math.min(b[4], 12), b[2], b[3]); }      // prédios, bancas, postes, bancos
    for (const t of trees) mundo.cilindro(t[0], t[1], .24, 4);                                 // troncos
    for (const [a, b, c, d] of [[-346, -341, -200, 200], [341, 346, -200, 200], [-346, 346, -118, -113], [-346, 346, 64, 69]]) mundo.estatico(a, b, 0, 8, c, d);      // fim do trecho construído
  }

  // distância do ponto ao retângulo do carro (0 = encostado)
  function distancia(c, x, z){ const info = infoDe(c), y = rumoDe(c), cs = Math.cos(y), sn = Math.sin(y), dx = x - c.x, dz = z - c.z, lx = dx * cs - dz * sn, lz = dx * sn + dz * cs; return Math.hypot(Math.max(0, Math.abs(lx) - info.len / 2), Math.max(0, Math.abs(lz) - info.larg / 2)); }
  // só carro de passeio por enquanto: ônibus, micro-ônibus e moto ainda não têm ficha de física acertada
  function maisPerto(x, z){ if (!life.cars) return null; let melhor = null, md = RAIO; for (const c of life.vehicles){ const info = infoDe(c); if (!info || info.tipo > 2 || !info.rodas || Math.abs(c.x - x) > 9) continue; const d = distancia(c, x, z); if (d < md){ md = d; melhor = c; } } return melhor; }

  function corpoDe(c){ let b = cin.get(c); if (!b){ const info = infoDe(c), hy = info.alt * .4; b = { corpo: mundo.cinematico(info.len / 2 - .05, hy, info.larg / 2 - .12), hy, x: 1e9, z: 0 }; cin.set(c, b); } return b; }
  // os outros veículos, levados pelo trânsito: só os que estão a menos de 110 m do carro do jogador
  function transito(dt){
    const mc = meu.c;
    for (const c of life.vehicles){ if (c === mc || !infoDe(c)) continue;
      const perto = Math.abs(c.x - mc.x) < 110 && Math.abs(c.z - mc.z) < 60; let b = cin.get(c); if (!perto){ if (b && b.x < 1e8){ mundo.poe(b.corpo, 0, -60, 0, 0); b.x = 1e9; } continue; }
      b = b || corpoDe(c); const y = rumoDe(c), yy = b.hy + .25;
      if (c.fora){ if (b.x !== c.x || b.z !== c.z){ mundo.poe(b.corpo, c.x, yy, c.z, y); b.x = c.x; b.z = c.z; } continue; }      // carro que o jogador largou: parado onde ficou
      if (Math.abs(b.x - c.x) > 12 || Math.abs(b.z - c.z) > 6) mundo.poe(b.corpo, c.x, yy, c.z, y); else mundo.leva(b.corpo, c.x, yy, c.z, y, dt);
      b.x = c.x; b.z = c.z; }
  }
  function solta(m){ m.c.semMotorista = false; m.fis.tira(); const b = corpoDe(m.c); b.x = 1e9; }      // o carro anterior vira obstáculo parado
  function pega(c){
    if (meu && meu.c === c) return; if (meu) solta(meu);
    const info = infoDe(c), y = rumoDe(c), vel = c.fora ? 0 : c.v, fis = new Carro(mundo, info, info.rodas, c.x, c.fora ? (c.yF || .02) : .02, c.z, y);
    if (vel > .1){ const l = new Jolt.Vec3(Math.cos(y) * vel, 0, -Math.sin(y) * vel); mundo.bi.SetLinearVelocity(fis.corpo.GetID(), l); Jolt.destroy(l); for (let i = 0; i < 4; i++) fis.vc.GetWheel(i).SetAngularVelocity(vel / fis.rodas[i][3]); }
    const b = cin.get(c); if (b){ mundo.poe(b.corpo, 0, -60, 0, 0); b.x = 1e9; }
    life.tomar(c); c.fis = c.fis || new THREE.Matrix4(); c.meiaL = info.len / 2; meu = { c, fis, info }; rumoCam = y; le();
  }
  // lê o carro na física e escreve no veículo do trânsito (é dali que o desenho, os faróis e o som tiram tudo)
  function le(){
    const c = meu.c, e = est = meu.fis.estado(); q.set(e.q[0], e.q[1], e.q[2], e.q[3]); v.set(e.x, e.y, e.z); c.fis.compose(v, q, um);
    c.x = e.x; c.z = e.z; c.yF = e.y; c.v = Math.abs(e.v); v.set(1, 0, 0).applyQuaternion(q); c.ux = v.x; c.uz = v.z; c.yawF = Math.atan2(-v.z, v.x); est.cima = v.set(0, 1, 0).applyQuaternion(q).y;
    c.rod4 = e.rodas.map((r) => r.giro); c.sus4 = e.rodas.map((r) => clamp(e.repouso - r.sus, -.16, .14)); c.steer = (e.rodas[0].esterco + e.rodas[1].esterco) / 2; c.pitch = 0;
  }
  function passo(dt, k){
    if (!mundo || !meu || dt <= 0) return; dt = Math.min(dt, 1 / 12);      // abaixo de 12 quadros por segundo o carro anda em câmera lenta, para o passo da física nunca passar de 1/120 s
    const t0 = performance.now(), n = clamp(Math.round(dt * 120), 1, 10), h = dt / n, c = meu.c;
    const w = dirigindo && !!k.KeyW, s = dirigindo && !!k.KeyS, lado = dirigindo ? (k.KeyD ? 1 : 0) - (k.KeyA ? 1 : 0) : 0, mao = !dirigindo || !!k.Space;
    transito(dt);
    for (let i = 0; i < n; i++){ if (dirigindo) meu.fis.comando(w, s, lado, mao, h); else meu.fis.entrada(0, 0, 1, true, h); mundo.passo(h); }
    le(); c.brake = dirigindo && (mao || (s && est.v > .6) || (w && est.v < -.6));
    // capotado e parado por 2,5 s: volta para as rodas no mesmo lugar (não há como sair do carro de cabeça para baixo ainda)
    if (est.cima < .25 && c.v < 1.2){ if ((tombadoT += dt) > 2.5){ meu.fis.poe(c.x, .3, c.z, c.yawF); tombadoT = 0; } } else tombadoT = 0;
    if (!Number.isFinite(est.y) || est.y < -4){ meu.fis.poe(clamp(c.x || 0, -330, 330), .3, clamp(c.z || 0, -100, 55), 0); }
    passoMs += (performance.now() - t0 - passoMs) * .05;
  }

  // câmera: 0 = atrás do carro, em terceira pessoa; 1 = no banco do motorista. dY e dP são o que o mouse ou as setas pediram neste quadro.
  function camera(cam, dt, dY, dP){
    const c = meu.c, e = est, info = meu.info; q.set(e.q[0], e.q[1], e.q[2], e.q[3]);
    camYaw = volta(camYaw + dY); camPitch = clamp(camPitch + dP, -1.1, .9); if (Math.abs(dY) + Math.abs(dP) > 1e-5) olhaT = 0; else olhaT += dt;
    if (olhaT > 1.4 && c.v > 1.5){ const k = 1 - Math.exp(-dt * 2.4); camYaw -= camYaw * k; camPitch += ((camModo ? -.04 : -.16) - camPitch) * k; }      // solta o mouse e a câmera volta para trás do carro
    if (camModo === 1){
      const b = banco(info); v.set(b[0] + .02, b[1] + .71, b[2]).applyQuaternion(q); cam.position.set(e.x + v.x, e.y + v.y, e.z + v.z);
      eu.set(camPitch, -PI / 2 + camYaw, 0); q2.setFromEuler(eu); cam.quaternion.copy(q).multiply(q2);
      eu.setFromQuaternion(cam.quaternion, 'YXZ'); return { yaw: eu.y, pitch: eu.x };
    }
    rumoCam += volta(c.yawF - rumoCam) * (1 - Math.exp(-dt * 5.5)); const th = rumoCam - PI / 2 + camYaw, cp = Math.cos(camPitch), dist = info.len * 1.05 + 2.7;
    const ax = e.x, ay = e.y + info.alt * .62 + .4, az = e.z; let px = ax + Math.sin(th) * cp * dist, py = ay - Math.sin(camPitch) * dist, pz = az + Math.cos(th) * cp * dist;
    py = Math.max(py, groundH(px, pz) + .35); cam.position.set(px, py, pz); cam.rotation.set(Math.atan2(ay - py, Math.hypot(ax - px, az - pz)) + .09, th, 0, 'YXZ');
    return { yaw: th, pitch: cam.rotation.x };
  }

  // som do motor: duas ondas no giro de explosão de um motor de 4 cilindros (rpm / 30), mais graves e fechadas em baixa carga. Sintetizado, sem arquivo.
  function audio(AC, master, ligado){
    if (!AC) return; const toca = dirigindo && ligado && est;
    if (!som && toca){ const g = AC.createGain(); g.gain.value = 0; const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 500; f.Q.value = .8; const o1 = AC.createOscillator(), o2 = AC.createOscillator(), g2 = AC.createGain(); o1.type = 'sawtooth'; o2.type = 'square'; g2.gain.value = .35;
      o1.connect(f); o2.connect(g2); g2.connect(f); f.connect(g); g.connect(master); o1.start(); o2.start(); som = { g, f, o1, o2 }; }
    if (!som) return; const t = AC.currentTime;
    if (!toca){ som.g.gain.setTargetAtTime(0, t, .15); return; }
    const hz = est.rpm / 30, carga = est.pedal || 0, dentro = camModo === 1 ? .8 : 1;
    som.o1.frequency.setTargetAtTime(hz, t, .04); som.o2.frequency.setTargetAtTime(hz / 2, t, .04); som.f.frequency.setTargetAtTime((320 + est.rpm * .16 + carga * 900) * dentro, t, .08); som.g.gain.setTargetAtTime((.035 + carga * .05 + est.rpm / 6500 * .03) * dentro, t, .08);
  }

  return {
    carregar, maisPerto, get pronto(){ return !!mundo; }, get erro(){ return erro; }, get dirigindo(){ return dirigindo; }, get ativo(){ return !!meu; }, get meu(){ return meu && meu.c; }, get estado(){ return est; }, get camModo(){ return camModo; }, get passoMs(){ return passoMs; }, get corposParados(){ return mundo ? mundo.nEst : 0; },
    passo(dt, k){ passo(dt, k); if (est) est.pedal = dirigindo && (k.KeyW || k.KeyS) ? 1 : 0; }, camera, audio,
    // entra no carro c (ou no mais próximo de x, z). Devolve o carro, ou null se não há carro ao alcance ou a física ainda não chegou.
    entra(c){ if (!mundo || !c) return null; pega(c); dirigindo = true; camYaw = 0; camPitch = camModo ? -.04 : -.16; olhaT = 9; c.semMotorista = camModo === 1; return c; },
    // sai pelo lado do motorista (esquerdo). Devolve [x, z, rumo do carro] para o jogador aparecer ao lado da porta, ou null se o carro ainda anda.
    sai(){ if (!dirigindo || !est) return null; if (meu.c.v > 2) return null; dirigindo = false; meu.c.semMotorista = false; const c = meu.c, lado = meu.info.larg / 2 + .75, bx = banco(meu.info)[0]; return [c.x + c.ux * bx + c.uz * lado, c.z + c.uz * bx - c.ux * lado, c.yawF]; },
    trocaCamera(){ camModo = 1 - camModo; if (meu) meu.c.semMotorista = dirigindo && camModo === 1; camYaw = 0; camPitch = camModo ? -.04 : -.16; return camModo; },
    // estaciona um carro num ponto (endereço de teste): fica parado, pronto para o jogador entrar
    estaciona(c, x, z, yaw){ if (!mundo || !c) return null; c.x = x; c.z = z; c.v = 0; pega(c); meu.fis.poe(x, .05, z, yaw); le(); return c; },
  };
}
