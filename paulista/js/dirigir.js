// Dirigir (recado DC 1): F entra no carro mais próximo e sai; W S A D e espaço (freio de mão); câmera atrás e no banco.
// O carro do jogador é um veículo do motor Jolt (js/veiculo.js): motor, câmbio, diferencial, suspensão e pneu por roda.
// O mundo físico é montado com o que a avenida já tem: pista, calçadas, canteiro, caixas de colisão (prédios, bancas, postes) e troncos.
// Os outros carros do trânsito entram como corpos levados pelo trânsito: o jogador bate neles, mas eles ainda não reagem (isso é a próxima versão).
import { THREE, std, L, XS, STREETS, boxes, trees, groundH } from './shared.js?v=71';
import { banco } from './motoristas.js?v=71';
import { MundoV, Carro, FICHAS } from './veiculo.js?v=71';
import { fazMarcas } from './marcas.js?v=71';
import { anota } from './dano.js?v=71';
import { fazSolta } from './solta.js?v=71';
import { livre as raio, semGente } from './camera3.js?v=71';
import { montaSomCarro } from './som_carro.js?v=71';
import { montaSomBatida } from './som_batida.js?v=71';
import { fazMotorSom } from './motor_som.js?v=71';
import { criaMecanica, notasDe } from './mecanica.js?v=71';
import { notas } from './resistencia.js?v=71';
import { queimaVivo, vidroVivo, contato, fumoDaRua, tiroNoCarro } from './d_chapa.js?v=71';
import { Mundo as MundoB, Boneco, PECAS, qMul, qInv, qGira } from './boneco.js?v=71';
// osso do avatar que segue cada peça do boneco físico (o mesmo mapa do laboratório, js/boneco_tela.js)
const OSSO = { bacia: 'Bip01_Pelvis', abdomen: 'Bip01_Spine', torax: 'Bip01_Spine2', cabeca: 'Bip01_Head', bracoE: 'Bip01_L_UpperArm', antebracoE: 'Bip01_L_Forearm', maoE: 'Bip01_L_Hand', bracoD: 'Bip01_R_UpperArm', antebracoD: 'Bip01_R_Forearm', maoD: 'Bip01_R_Hand',
  coxaE: 'Bip01_L_Thigh', pernaE: 'Bip01_L_Calf', peE: 'Bip01_L_Foot', coxaD: 'Bip01_R_Thigh', pernaD: 'Bip01_R_Calf', peD: 'Bip01_R_Foot' };

const RAIO = 3.6, PI = Math.PI, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), volta = (a) => { a = (a + PI) % (2 * PI); return (a < 0 ? a + 2 * PI : a) - PI; };

export function fazDirigir(life, scene, U){
  const cones = [], coneMat = std({ color: 0xe8541a, roughness: .7 }), marcas = fazMarcas(scene); let somC = null, somB = null, somM = null, fum = life.rua ? fumoDaRua(scene, { chao: groundH, U }) : null, apagou = false, extra = null, patio = null;      // extra: ficha trocada pelo endereço de teste (tração traseira no drift)
  const bom = [0, 0, 0], camBoa = new THREE.Vector3(); let recolocado = 0;
  let falha = '', presoT = 0, trancoT = 0, desentalou = 0;
  let Jolt = null, mundo = null, carga = null, erro = '', meu = null, dirigindo = false, est = null, tombadoT = 0, passoMs = 0;
  let mergulho = 0, tranco = 0, camModo = 0, camYaw = 0, camPitch = -.16, olhaT = 9, rumoCam = 0, som = null, batidas = 0, maiorBatida = 0;
  const bonecos = [], qa = new THREE.Quaternion(), qb = new THREE.Quaternion(), vb = new THREE.Vector3(); let ESQ = null, grupoB = 0, bonecosFeitos = 0, autoT = 0, bonecoMs = 0, piorY = 9, piorJunta = 0;
  const pecas = fazSolta(scene), npc = [], sons = [], perigos = [];       // carros do trânsito que viraram corpo de verdade depois de uma batida (no máximo 8); sons a tocar; carros de que as pessoas têm de fugir
  const cin = new Map(), q = new THREE.Quaternion(), q2 = new THREE.Quaternion(), v = new THREE.Vector3(), um = new THREE.Vector3(1, 1, 1), eu = new THREE.Euler(0, 0, 0, 'YXZ');
  const infoDe = (c) => life.cars && life.cars.modelos[c.model];
  const rumoDe = (c) => c.fora ? (c.yawF || 0) : (c.dir > 0 ? 0 : PI) + (c.rumo || 0);

  // ?fisica=nova: a física do engenheiro da equipe (campo/fisica: carro.js, batida.js e a ponte com o Jolt), para o Victor comparar no volante. Sem isso vale a de sempre (js/veiculo.js)
  const NOVA = new URLSearchParams(location.search).get('fisica') === 'nova'; let ponte = null, fichasN = {};
  const novoCarro = (info, x, y, z, yaw, extra) => { if (!ponte) return new Carro(mundo, info, info.rodas, x, y, z, yaw, extra); return new ponte.Carro(mundo, info, info.rodas, x, y, z, yaw, { F: FICHAS[info.id] || FICHAS['hyundai-hb20'], ...extra }); };
  const poeDano = (d, ef) => { if (d.c.mec) ef.est = d.c.mec.est; d.fis.dano = ef; if (d.fis.fis) d.fis.fis.dano = ef; };
  // na física nova quem sabe da batida é ela (a lataria cede com força por metro de chapa): cada amassado novo entra na mesma lista de sempre, com a mecânica e as peças
  function batidasNovas(){ const ev = mundo.fis.eventos, L = [meu, ...npc]; ev.length = 0;
    for (const d of L){ const G = d.fis.golpes; d.gN ??= 0; while (d.gN < G.length){ const g = G[d.gN++], dv = Math.abs(g.dv || 0); if (dv < .6 && g.fundo < .01) continue; const h = { x: g.x, y: clamp(g.y || .6, .38, d.info.alt * .62), z: g.z, dx: g.dx, dy: 0, dz: g.dz, fundo: clamp(g.fundo, 0, .42), raio: clamp(g.raio, .26, 1.05), s: Math.random() * 6.283, tinta: clamp(g.tinta || .3, 0, 1), energia: g.energia }; anota(d.c, h); sofre(d, h, dv, h.raio * 1.6);
        batidas++; maiorBatida = Math.max(maiorBatida, dv); sons.push({ tipo: 'batida', x: d.c.x, z: d.c.z, f: dv }); if (dv > 1.5) life.batida = { x: d.c.x, z: d.c.z }; if (d !== meu){ if (d.estado === 'largado') d.t = 0; else { if (d.estado !== 'batido'){ d.estado = 'batido'; d.t = 0; d.buzina = .25 + Math.random() * .5; } d.c.pisca = true; } } } } }
  function carregar(){
    if (carga) return carga;
    carga = (window.__augusta ? import('../obra/js/augusta-fisica.js?v=71').then((m) => { window.__augustaFisica = m; }).catch((e) => console.warn('chão da Augusta:', e)) : Promise.resolve()).then(() => Promise.all([NOVA ? Promise.all([import('./f_ponte-jolt.js?v=71' + window.__VERSAO__), fetch('assets/carros/fisica.json').then((r) => r.json())]).then(([p, f]) => { ponte = p; fichasN = f; }).catch((e) => console.warn('Física nova não carregou, fica a de sempre:', e)) : null, import('jolt-physics').then((m) => m.default()), fetch('data/esqueleto.json').then((r) => r.ok ? r.json() : null).catch(() => null)]).then(([, J, esq]) => { Jolt = J; ESQ = esq; monta(); return true; })).catch((e) => { erro = String(e && e.message || e); console.warn('Física do carro não carregou:', erro); carga = null; return false; });
    return carga;
  }
  function monta(){
    mundo = new MundoV(Jolt); if (ponte){ ponte.liga(mundo); for (const m of life.cars.modelos) if (fichasN[m.id]) Object.assign(m, fichasN[m.id]); } const E = 470, F = 1090;      // de -470 a +1090
    // o mundo do carro passa a aceitar o boneco articulado do laboratório: mesmo jeito de criar peça e a mesma tabela de quem não colide com quem dentro do corpo
    mundo.filtro = new Jolt.GroupFilterTable(PECAS.length); mundo.filtro.AddRef(); mundo._corpo = MundoB.prototype._corpo; { const ix = (n) => PECAS.findIndex((q) => q[0] === n); PECAS.forEach(([n, pai], i) => { if (pai) mundo.filtro.DisableCollision(i, ix(pai)); });
      for (const [a, b] of [['abdomen', 'coxaE'], ['abdomen', 'coxaD'], ['torax', 'cabeca'], ['coxaE', 'coxaD'], ['bacia', 'torax'], ['abdomen', 'bracoE'], ['abdomen', 'bracoD']]) mundo.filtro.DisableCollision(ix(a), ix(b)); }
    life.aoAtropelar = viraBoneco;
    const rua = window.__augusta, FA = window.__augustaFisica; if (rua && FA) FA.pista(mundo, -E, F, -260, 260); else mundo.estatico(-E, F, -2, 0, -260, 260);                                                   // a pista
    for (const s of [1, -1]){                                                                  // calçadas, abertas onde há rua transversal
      const cortes = STREETS.filter(([, , sd]) => sd === 0 || sd === s).map(([x, hw]) => [x - hw, x + hw]).sort((a, b) => a[0] - b[0]); let x0 = -E;
      for (const [a, b] of [...cortes, [F, F]]){ if (a > x0) (rua && FA ? (...q) => FA.laje(mundo, ...q) : (...q) => mundo.laje(...q))(x0, a, s > 0 ? L.CURB : -260, s > 0 ? 260 : -L.CURB, L.SWH, [s > 0 ? 'z-' : 'z+', ...(x0 > -E ? ['x-'] : []), ...(a < F ? ['x+'] : [])]); x0 = Math.max(x0, b); }
    }
    { let x0 = -E; for (const [a, b] of [...XS.map((x) => [x - 13.5, x + 13.5]).sort((a, b) => a[0] - b[0]), [F, F]]){ if (a > x0) mundo.laje(x0, a, -L.MED, L.MED, L.MEDH, ['z-', 'z+', ...(x0 > -E ? ['x-'] : []), ...(a < F ? ['x+'] : [])]); x0 = Math.max(x0, b); } }      // canteiro central
    for (const b of boxes){ if ((b[5] || 0) > 2.2 || b[4] - Math.min(0, b[5] || 0) < .3 || b[1] - b[0] < .05 || b[3] - b[2] < .05) continue; mundo.estatico(b[0], b[1], b[5] || 0, Math.min(b[4], 12), b[2], b[3]); }      // prédios, bancas, postes, bancos
    if (window.__maspFisica && mundo.fis) window.__maspFisica.poeMasp(mundo.fis.ter);      // rampas e esquinas redondas do MASP novo
    for (const t of trees) mundo.cilindro(t[0], t[1], .24, 4);                                 // troncos
    for (const [a, b, c, d] of [[-346, -341, -200, 200], [941, 946, -200, 200], [-346, 946, -118, -113], ...(rua && FA ? [[-346, 545, 64, 69], [600, 946, 64, 69]] : [[-346, 946, 64, 69]])]) mundo.estatico(a, b, 0, 8, c, d); if (rua && FA) FA.chao(mundo, { altura: groundH });      // fim do trecho construído
  }

  /* ---------- BONECO FÍSICO NA AVENIDA (recado DA b): quem é atingido por um carro vira o boneco de 15 peças do laboratório, com tônus (motores fracos nas juntas), dentro do mesmo mundo do carro.
     A pele é um esqueleto só dela, cujos ossos seguem as peças. No máximo 8 ao mesmo tempo; criança nunca. Quem não cabe no limite continua na queda simples. ---------- */
  function segue(x){
    for (const l of x.liga){ const rr = l.p.body.GetRotation(), rq = [rr.GetX(), rr.GetY(), rr.GetZ(), rr.GetW()], w = qMul(rq, l.dif); l.o.parent.getWorldQuaternion(qa); qb.set(w[0], w[1], w[2], w[3]); l.o.quaternion.copy(qa.invert().multiply(qb)); l.o.updateWorldMatrix(false, false);
      if (l.o === x.ob){ const t = l.p.body.GetPosition(), d = qGira(rq, x.local); vb.set(t.GetX() + d[0], t.GetY() + d[1], t.GetZ() + d[2]); x.ob.parent.worldToLocal(vb); x.ob.position.copy(vb); x.ob.updateWorldMatrix(false, false); } }
  }
  // o boneco acaba: a pessoa volta a ser desenhada deitada do jeito simples, no lugar e no rumo em que o corpo parou, e levanta depois (ou fica, se a pancada foi forte)
  function termina(x, fica){
    const pb = x.b.porNome.bacia.body.GetPosition(), pc = x.b.porNome.cabeca.body.GetPosition(), dx = pc.GetX() - pb.GetX(), dz = pc.GetZ() - pb.GetZ(), yaw = Math.atan2(dx, dz), p = x.p;
    p.caiYaw = yaw; p.x = pb.GetX() - Math.sin(yaw) * .9; p.z = pb.GetZ() - Math.cos(yaw) * .9; p.cai = 1; p.boneco = false; p.caiT = fica ? 1e9 : 3 + Math.random() * 3; p.paraT = Math.min(p.caiT, 1e6); p.kx = 0; p.kz = 0; life.acordaCaidos();
    x.b.tira(); life.people.soltaRig(x.r);
  }
  function viraBoneco(i, p, g){
    if (!ESQ || !life.people || !life.people.rigBoneco || p.crianca) return false;
    if (bonecos.length >= 8){ const k = bonecos.findIndex((x) => x.parado); if (k < 0) return false; termina(bonecos[k], bonecos[k].forte); bonecos.splice(k, 1); }
    const r = life.people.rigBoneco(i); if (!r) return false;
    const fem = life.people.sexo(i) === 'f', massa = fem ? 58 : 76; let b;
    try { b = new Boneco(mundo, ESQ[fem ? 'mulher' : 'homem'], massa, [p.x, groundH(p.x, p.z) + .03, p.z], r.face, ++grupoB, .18); } catch (e){ console.warn('boneco físico não nasceu:', e); life.people.soltaRig(r); return false; }
    const l = new Jolt.Vec3(g.vx * .75, 1.1, g.vz * .75); for (const pc of b.pecas) pc.body.SetLinearVelocity(l); Jolt.destroy(l);
    const q4 = new THREE.Quaternion(), qy = [0, Math.sin(r.face / 2), 0, Math.cos(r.face / 2)], liga = [];
    for (const pc of b.pecas){ const o = r.ossos[OSSO[pc.nome]]; if (!o) continue; o.getWorldQuaternion(q4); liga.push({ p: pc, o, dif: qMul(qInv(pc.q0), qMul(qy, [q4.x, q4.y, q4.z, q4.w])) }); }
    const prof = (o) => { let n = 0; while (o.parent){ n++; o = o.parent; } return n; }; liga.sort((u, w) => prof(u.o) - prof(w.o));
    const bac = b.porNome.bacia, jm = b.juntaNoMundo('Pelvis'), local = qGira(qInv(bac.q0), [jm[0] - bac.pos0[0], jm[1] - bac.pos0[1], jm[2] - bac.pos0[2]]);
    const x = { i, p, b, r, liga, local, ob: r.ossos[OSSO.bacia], t: 0, quieto: 0, parado: false, forte: p.caiT > 1e8, vKmh: g.v * 3.6 }; bonecos.push(x); bonecosFeitos++; segue(x); return true;
  }
  // erro dentro do motor de física: o jogo NÃO pode congelar. Desliga a física do carro e os bonecos, deixa as pessoas na queda simples e avisa (main.js mostra o aviso).
  function quebra(e){
    falha = String(e && e.message || e); console.error('Física parou:', e);
    for (const x of bonecos){ try { x.p.boneco = false; x.p.cai = 1; x.p.caiT = 6; x.p.paraT = 6; life.people.soltaRig(x.r); } catch (_) { /* segue */ } } bonecos.length = 0; life.acordaCaidos(); life.aoAtropelar = null; life.perigos = [];
    if (meu){ meu.c.v = 0; meu.c.brake = true; } for (const m of npc){ m.c.v = 0; m.c.din = false; } npc.length = 0; mundo = null;
  }
  function passoBonecos(dt){
    if (!bonecos.length) return; const t0 = performance.now();
    for (let k = bonecos.length - 1; k >= 0; k--){ const x = bonecos[k]; x.t += dt; segue(x); const bp = x.b.porNome.bacia.body.GetPosition(); x.p.x = bp.GetX(); x.p.z = bp.GetZ();
      const e = x.b.estado(); if (e.v < .25) x.quieto += dt; else x.quieto = 0; x.parado = x.quieto > 1 || x.t > 9; if (e.y < piorY) piorY = e.y; x.v = e.v; x.y = e.y;
      if (x.parado && !x.forte && x.t > 2.5){ termina(x, false); bonecos.splice(k, 1); } }
    bonecoMs += (performance.now() - t0 - bonecoMs) * .1;
  }

  // distância do ponto ao retângulo do carro (0 = encostado)
  function distancia(c, x, z){ const info = infoDe(c), y = rumoDe(c), cs = Math.cos(y), sn = Math.sin(y), dx = x - c.x, dz = z - c.z, lx = dx * cs - dz * sn, lz = dx * sn + dz * cs; return Math.hypot(Math.max(0, Math.abs(lx) - info.len / 2), Math.max(0, Math.abs(lz) - info.larg / 2)); }
  // só carro de passeio por enquanto: ônibus, micro-ônibus e moto ainda não têm ficha de física acertada
  function maisPerto(x, z){ if (!life.cars) return null; let melhor = null, md = RAIO; for (const c of life.vehicles){ const info = infoDe(c); if (!info || info.tipo > 2 || !info.rodas || Math.abs(c.x - x) > 9) continue; const d = distancia(c, x, z); if (d < md){ md = d; melhor = c; } } return melhor; }

  function corpoDe(c){ let b = cin.get(c); if (!b){ const info = infoDe(c), hy = info.alt * .4; b = { corpo: mundo.cinematico(info.len / 2 - .05, hy, info.larg / 2 - .12), hy, x: 1e9, z: 0 }; cin.set(c, b); } return b; }
  // os outros veículos, levados pelo trânsito: só os que estão a menos de 110 m do carro do jogador
  function transito(dt){
    const mc = meu.c;
    for (const c of life.vehicles){ if (c === mc || c.din || !infoDe(c)) continue;
      const perto = Math.abs(c.x - mc.x) < 110 && Math.abs(c.z - mc.z) < 60; let b = cin.get(c); if (!perto){ if (b && b.x < 1e8){ mundo.poe(b.corpo, 0, -60, 0, 0); b.x = 1e9; } continue; }
      b = b || corpoDe(c); const y = rumoDe(c), yy = b.hy + .25;
      if (c.fora){ if (b.x !== c.x || b.z !== c.z){ mundo.poe(b.corpo, c.x, yy, c.z, y); b.x = c.x; b.z = c.z; } continue; }      // carro que o jogador largou: parado onde ficou
      if (Math.abs(b.x - c.x) > 12 || Math.abs(b.z - c.z) > 6) mundo.poe(b.corpo, c.x, yy, c.z, y); else mundo.leva(b.corpo, c.x, yy, c.z, y, dt);
      b.x = c.x; b.z = c.z; }
  }
  function solta(m){ if (m.estado && m.estado !== 'largado') m.c.semMotorista = false; m.c.din = false; m.c.meu = false; m.fis.tira(); const b = corpoDe(m.c); b.x = 1e9; }      // o carro anterior vira obstáculo parado
  function pega(c){
    if (meu && meu.c === c) return; if (meu) solta(meu); { const k = npc.findIndex((m) => m.c === c); if (k >= 0){ npc[k].fis.tira(); npc.splice(k, 1); c.din = false; } }
    const info = infoDe(c), y = rumoDe(c), vel = c.fora ? 0 : c.v, fis = novoCarro(info, c.x, c.fora ? (c.yF || .02) : .02, c.z, y, extra);
    if (vel > .1){ const l = new Jolt.Vec3(Math.cos(y) * vel, 0, -Math.sin(y) * vel); mundo.bi.SetLinearVelocity(fis.corpo.GetID(), l); Jolt.destroy(l); for (let i = 0; i < 4; i++) fis.vc.GetWheel(i).SetAngularVelocity(vel / fis.rodas[i][3]); }
    const b = cin.get(c); if (b){ mundo.poe(b.corpo, 0, -60, 0, 0); b.x = 1e9; }
    life.tomar(c); c.fis = c.fis || new THREE.Matrix4(); c.meiaL = info.len / 2; c.din = true; c.meu = true; c.pisca = false; meu = { c, fis, info, vx: Math.cos(y) * vel, vz: -Math.sin(y) * vel }; mundo.ouve(fis.corpo, meu); rumoCam = y; le();
  }
  // lê o carro na física e escreve no veículo do trânsito (é dali que o desenho, os faróis e o som tiram tudo)
  function leUm(m){
    const c = m.c, e = m.fis.estado(); q.set(e.q[0], e.q[1], e.q[2], e.q[3]); v.set(e.x, e.y, e.z); c.fis.compose(v, q, um);
    c.x = e.x; c.z = e.z; c.yF = e.y; c.v = Math.abs(e.v); v.set(1, 0, 0).applyQuaternion(q); c.ux = v.x; c.uz = v.z; c.yawF = Math.atan2(-v.z, v.x); e.cima = v.set(0, 1, 0).applyQuaternion(q).y;
    c.rod4 = e.rodas.map((r) => r.giro); c.sus4 = e.rodas.map((r) => clamp(e.repouso - r.sus, -.16, .14)); c.steer = (e.rodas[0].esterco + e.rodas[1].esterco) / 2; c.pitch = 0; m.e = e; return e;
  }
  function le(){ est = leUm(meu); }
  // dois retângulos (carros vistos de cima) se tocam? "folga" engorda o primeiro. Eixos separadores, quatro direções.
  function toca(a, ya, ia, b, yb, ib, folga){
    const ax = Math.cos(ya), az = -Math.sin(ya), bx = Math.cos(yb), bz = -Math.sin(yb), dx = b.x - a.x, dz = b.z - a.z, al = ia.len / 2 + folga, aw = ia.larg / 2 + folga * .6, bl = ib.len / 2, bw = ib.larg / 2;
    for (const [ex, ez] of [[ax, az], [-az, ax], [bx, bz], [-bz, bx]]){ const ra = al * Math.abs(ax * ex + az * ez) + aw * Math.abs(-az * ex + ax * ez), rb = bl * Math.abs(bx * ex + bz * ez) + bw * Math.abs(-bz * ex + bx * ez); if (Math.abs(dx * ex + dz * ez) > ra + rb) return false; }
    return true;
  }
  // um carro do trânsito vira corpo de verdade (massa, rodas, freio): acontece um instante ANTES do toque, para a batida já ser entre dois corpos com peso
  function converte(c){
    const info = infoDe(c); if (!info || info.tipo === 4 || !info.rodas || info.rodas.length < 4 || c.din) return null;      // moto ainda não (duas rodas)
    if (npc.length >= 8){ const k = npc.findIndex((m) => m.c.v < .3 && m.t > 3); if (k < 0) return null; const m = npc[k]; npc.splice(k, 1); solta(m); }      // o mais antigo parado vira obstáculo fixo
    const largado = !!c.fora, y = rumoDe(c), vel = largado ? 0 : c.v, fis = novoCarro(info, c.x, largado ? (c.yF || .02) : .02, c.z, y);      // carro largado também leva pancada, amassa e é empurrado; só não volta para o trânsito
    if (vel > .1){ const l = new Jolt.Vec3(Math.cos(y) * vel, 0, -Math.sin(y) * vel); mundo.bi.SetLinearVelocity(fis.corpo.GetID(), l); Jolt.destroy(l); for (let i = 0; i < 4; i++) fis.vc.GetWheel(i).SetAngularVelocity(vel / fis.rodas[i][3]); }
    const b = cin.get(c); if (b){ mundo.poe(b.corpo, 0, -60, 0, 0); b.x = 1e9; }
    life.tomar(c); c.fis = c.fis || new THREE.Matrix4(); c.meiaL = info.len / 2; c.din = true; const m = { c, fis, info, estado: largado ? 'largado' : 'susto', t: 0, vx: Math.cos(y) * vel, vz: -Math.sin(y) * vel, buzina: 0 }; mundo.ouve(fis.corpo, m); npc.push(m); leUm(m); return m;
  }
  // volta para o trânsito, na faixa mais próxima, se estiver na pista, de rodas no chão e mais ou menos no rumo da mão
  function devolve(m){
    const c = m.c, mao = c.z > 0 ? 1 : -1, az = Math.abs(c.z), des = Math.abs(volta(c.yawF - (mao > 0 ? 0 : PI))); if (az < 2.6 || az > 13.4 || des > .45 || m.e.cima < .9 || c.x < -335 || c.x > 935) return false;
    m.fis.tira(); c.din = false; c.pisca = false; c.semMotorista = false; c.fis = null; c.rod4 = null; c.sus4 = null; c.steer = 0; life.devolver(c, mao); return true;
  }
  // ---------- dano permanente (js/dano.js)
  const inv = new THREE.Matrix4(), pD = new THREE.Vector3(), nD = new THREE.Vector3();
  const local = (d, k) => { inv.copy(d.c.fis).invert(); pD.set(k.x, k.y, k.z).applyMatrix4(inv); nD.set(k.nx, k.ny, k.nz).transformDirection(inv); };
  // uma batida: junta os toques deste quadro com cada coisa atingida e crava um amassado por coisa, no lugar e na direção em que a chapa foi empurrada
  function pancada(d, dvx, dvz, forca){
    if (!Number.isFinite(dvx + dvz + forca) || forca < 1.1) return; const info = d.info, hl = info.len / 2, hw = info.larg / 2, grupos = new Map();
    for (const k of mundo.contatos){ if (k.d !== d || k.vn < .6) continue; const g = grupos.get(k.outro) || { p: 0, x: 0, y: 0, z: 0, nx: 0, ny: 0, nz: 0, larg: 0, vn: 0 }; const w = k.vn; g.p += w; for (const e of ['x', 'y', 'z', 'nx', 'ny', 'nz']) g[e] += k[e] * w; g.larg = Math.max(g.larg, k.larg); g.vn = Math.max(g.vn, k.vn); grupos.set(k.outro, g); }
    let maior = 0; for (const g of grupos.values()) maior = Math.max(maior, g.vn);
    if (!grupos.size){ const lx = dvx * d.c.ux + dvz * d.c.uz, lz = -dvx * d.c.uz + dvz * d.c.ux, n = Math.hypot(lx, lz) || 1; if (Math.abs(lx) + Math.abs(lz) < .5) return; const k = Math.min(hl / Math.abs(lx / n || 1e-6), hw / Math.abs(lz / n || 1e-6)); crava(d, -lx / n * k, .62, -lz / n * k, lx / n, 0, lz / n, forca, .5); return; }      // sem toque registrado: estima pela mudança de velocidade
    for (const g of grupos.values()){ if (g.vn < maior * .35) continue; local(d, { x: g.x / g.p, y: g.y / g.p, z: g.z / g.p, nx: g.nx, ny: g.ny, nz: g.nz }); crava(d, pD.x, pD.y, pD.z, nD.x, nD.y, nD.z, forca, g.larg); }
  }
  function crava(d, x, y, z, dx, dy, dz, forca, larg){
    const info = d.info, emPe = Math.abs(dy) > .75; if (emPe && y < info.alt * .5) return;      // o fundo do carro raspando na guia não amassa a lataria
    const fundo = clamp((forca - 1) * .032, .012, .35), l = Math.hypot(dx, dy, dz) || 1; if (!emPe){ dy *= .3; y = clamp(y, .38, info.alt * .62); }
    const g = { x: clamp(x, -info.len / 2, info.len / 2), y, z: clamp(z, -info.larg / 2, info.larg / 2), dx: dx / l, dy: dy / l, dz: dz / l, fundo, raio: clamp(larg * .5 + .26 + fundo * 1.1, .3, 1.05), s: Math.random() * 6.283, tinta: clamp(.25 + forca / 9, 0, 1) }; anota(d.c, g); sofre(d, g, forca, larg);
  }
  function fazMec(d){ const info = d.info; if (!d.c.mec) d.c.mec = criaMecanica({ notas: notasDe(d.fis.cat), xF: info.rodas[0][0], xR: info.rodas[2][0], len: info.len, larg: info.larg, alt: info.alt, massa: d.fis.F.massa, frente: info.len / 2, raio: info.rodas[0][3], semente: 1 + (d.c.iDano || 0), notas: notas(info.id, { tipo: info.tipo, massa: d.fis.F.massa, idade: d.c.age || 0 }) }); if (d.c.mecGuardada){ d.c.mec.abre(d.c.mecGuardada); d.c.mecGuardada = null; } return d.c.mec; }
  function sofre(d, g, forca, larg){
    const info = d.info;
    // por dentro: radiador, motor, óleo, direção, freio e pneu sofrem conforme onde e para onde a chapa andou (js/mecanica.js, do engenheiro de dano)
    if (info.tipo < 3){ const m = fazMec(d); m.bate({ x: g.x, y: g.y, z: g.z, dx: g.dx, dy: g.dy, dz: g.dz, dv: forca, larg: Math.max(.4, larg || 1), energia: g.energia }); poeDano(d, m.efeito); }
    const lv = d.fis.corpo.GetLinearVelocity(); if (life.cars && info.tipo < 3) pecas.bate(mundo, life.cars, d.c, info, g, forca, [lv.GetX(), lv.GetZ()]);
  }
  // raspão: encostado e deslizando, a tinta sai sem amassar; fica mais fundo quanto mais rápido e por mais tempo
  function raspa(dt){ for (const k of mundo.contatos){ if (k.vt < 1.5 || Math.abs(k.ny) > .7 || Math.random() > dt * 14) continue; local(k.d, k); const info = k.d.info; anota(k.d.c, { x: clamp(pD.x, -info.len / 2, info.len / 2) + (Math.random() - .5) * k.larg * .8, y: clamp(pD.y + (Math.random() - .5) * .25, .3, info.alt * .66), z: clamp(pD.z, -info.larg / 2, info.larg / 2), dx: nD.x, dy: 0, dz: nD.z, fundo: 0, raio: .16 + Math.random() * .14, s: Math.random() * 6, tinta: clamp(.3 + k.vt * .035 + Math.random() * .2, 0, .95) }); } }
  // motor, água, óleo e fogo andam com o tempo; a fumaça sai da frente do carro, na cor que o estrago pede
  const pF = new THREE.Vector3();
  function mecanica(dt, w, s){ for (const d of [meu, ...npc]){ if (d.c.mecGuardada) fazMec(d); const m = d.c.mec; if (!m) continue; if (d.fis.dano !== m.efeito) poeDano(d, m.efeito); const e = d === meu ? est : null, up = d.c.fis.elements[5]; m.passo(dt, { v: d.c.v, rpm: e ? e.rpm : 800, pedal: e && dirigindo && (w || s) ? 1 : 0, freio: 0, capotado: up < .2, chuva: U.rain.value > .2, aberto: d.c.vidroAberto || 0 }); queimaVivo(d.c, d.info, dt, sons, pecas, life.cars); vidroVivo(d.c, d.info, dt, sons, pecas);
      const F = m.efeito, gira = d.fis.fis && d.fis.fis.rodas; d.c.pneuFisico = !!gira; if (gira) for (let i = 0; i < 4; i++){ const mu = m.est.roda[i] ? 1 - m.est.pneu[i] : 1, lo = mu > .85 && m.est.banda ? 1 - m.est.banda[i] : 0; gira[i].furo = .775 * mu + .475 * lo; }
      if (F.fogo || F.fumaca.q > .02 || (F.aro && Math.max(...m.est.pneu.map((q) => 1 - q)) > .85)){ if (!fum) fum = fumoDaRua(scene, { chao: groundH, U }); const vv = [d.vx || 0, 0, d.vz || 0]; if (!F.fogo || m.fogo.q > .045) if (!window.__luz?.fumaca?.doCarro(d.c, d.info, vv)) fum.motor(d.c, d.info, vv, dt, (life.cars.cheios.find((x) => x.k === d.c.model) || {}).t); if (F.fogo || d.c.labareda > 0) fum.resto(d.c, d.info, vv, dt); fum.raspa = Math.max(fum.raspa || 0, fum.aro(d.c, d.info, vv, dt)); } }
    if (fum){ fum.anda(dt, innerHeight); fum.soa = fum.raspa || 0; fum.raspa = 0; } }
  function passo(dt, k){
    if (!mundo || !meu || dt <= 0) return; dt = Math.min(dt, 1 / 12);      // abaixo de 12 quadros por segundo o carro anda em câmera lenta, para o passo da física nunca passar de 1/120 s
    const t0 = performance.now(), n = clamp(Math.round(dt * 120), 1, 10), h = dt / n, c = meu.c;
    const auto = autoT > 0; if (auto) autoT -= dt;
    const w = auto || (dirigindo && !!k.KeyW), s = dirigindo && !!k.KeyS, lado = dirigindo ? (k.KeyD ? 1 : 0) - (k.KeyA ? 1 : 0) : 0, mao = auto ? false : (!dirigindo || !!k.Space);
    meu.fis.piso = 1 - .3 * Math.min(1, U.wet.value);      // pista molhada: 70% da aderência
    transito(dt);
    // quem está prestes a ser tocado por um carro com peso (o do jogador ou um já batido) passa a ter peso também
    const dins = [meu, ...npc];
    for (const d of dins){ if (d.c.v < .8 && d !== meu) continue; const yd = d.c.yawF || 0, folga = .35 + d.c.v * .22;
      for (const o of life.vehicles){ if (o.din || Math.abs(o.x - d.c.x) > 16 || Math.abs(o.z - d.c.z) > 16) continue; const io = infoDe(o); if (!io) continue; if (d === meu && d.c.v < .8 && o.v < .8) continue;
        if (toca(d.c, yd, d.info, o, rumoDe(o), io, folga + o.v * .22)) converte(o); } }
    for (let i = 0; i < n; i++){ if (dirigindo || auto) meu.fis.comando(w, s, lado, mao, h); else meu.fis.entrada(0, 0, 1, true, h);
      for (const m of npc) m.fis.entrada(0, 0, m.estado === 'largado' ? 0 : 1, m.estado === 'largado' || m.c.v < .5, h);                                // o motorista do carro atingido pisa no freio
      try { mundo.passo(h); } catch (e){ quebra(e); return; } }
    mecanica(dt, w, s); passoBonecos(dt);
    // carro entalado (acelerando, parado e com duas rodas ou menos no chão): depois de 1,2 s leva um tranco a cada 0,5 s; se em 4 s não saiu, é posto 1,5 m adiante
    { const noChao = meu.e ? meu.e.rodas.filter((r) => r.chao).length : 4, sent = s ? -1 : 1;
      if (dirigindo && (w || s) && c.v < .4 && noChao <= 2){ presoT += dt; if (presoT > 1.2 && (trancoT -= dt) <= 0){ meu.fis.tranco(sent); trancoT = .5; desentalou++; } if (presoT > 4){ meu.fis.poe(c.x + c.ux * 1.5 * sent, (c.yF || 0) + .3, c.z + c.uz * 1.5 * sent, c.yawF); meu.vx = meu.vz = 0; presoT = 0; } } else { presoT = 0; trancoT = 0; } }
    le(); c.brake = dirigindo && !auto && (mao || (meu.fis.pedal || 0) > .05); c.re = dirigindo && meu.fis.sentido === -1; for (const m of npc) leUm(m);
    // pancada: mudança brusca de velocidade (mais do que freio e motor conseguem) em qualquer carro com peso
    perigos.length = 0;
    if (ponte) batidasNovas(); else raspa(dt);
    for (const d of [meu, ...npc]){ const lv = d.fis.corpo.GetLinearVelocity(), vx = lv.GetX(), vz = lv.GetZ(), dvx = vx - d.vx, dvz = vz - d.vz, forca = Math.hypot(dvx, dvz); d.vx = vx; d.vz = vz;
      if (!ponte && forca > 13 * dt + .7){ pancada(d, dvx, dvz, forca); batidas++; maiorBatida = Math.max(maiorBatida, forca); sons.push({ tipo: 'batida', x: d.c.x, z: d.c.z, f: forca }); if (forca > 1.5) life.batida = { x: d.c.x, z: d.c.z };
        if (d !== meu && d.estado === 'largado') d.t = 0; else if (d !== meu){ if (d.estado !== 'batido'){ d.estado = 'batido'; d.t = 0; d.buzina = .25 + Math.random() * .5; } d.c.pisca = true; } }
      if (Math.hypot(vx, vz) > 1.5) perigos.push({ x: d.c.x, z: d.c.z, ux: d.c.ux, uz: d.c.uz, vx, vz, v: Math.hypot(vx, vz), hl: d.info.len / 2, hw: d.info.larg / 2 }); }
    perigos.push(...contato.perigos.splice(0)); life.perigos = perigos;
    // o que o motorista atingido faz depois: buzina, para, liga o pisca-alerta e, se o carro ficou em condição, volta para a faixa; senão fica parado onde está
    for (let i = npc.length - 1; i >= 0; i--){ const m = npc[i]; m.t += dt;
      if (m.buzina > 0 && (m.buzina -= dt) <= 0) sons.push({ tipo: 'buzina', x: m.c.x, z: m.c.z, f: .5 + Math.random() * .6 });
      m.c.brake = m.c.pisca ? (performance.now() % 700 < 350) : true;
      if (m.estado === 'largado'){ if (m.c.v < .15 && m.t > 2.5 && Math.hypot(m.c.x - c.x, m.c.z - c.z) > 7){ npc.splice(i, 1); solta(m); } }
      else if (m.estado === 'susto' && m.t > 1.4){ if (devolve(m)) npc.splice(i, 1); else { m.estado = 'batido'; m.t = 0; m.c.pisca = true; } }
      else if (m.estado === 'batido' && m.c.v < .3 && m.t > 9 && !(Math.hypot(m.c.x - c.x, m.c.z - c.z) < 7) && devolve(m)) npc.splice(i, 1);
      if (!Number.isFinite(m.e.y) || m.e.y < (window.__augusta ? -20 : -4)){ m.fis.poe(clamp(m.c.x || 0, -330, 930), .3, clamp(m.c.z || 0, -100, 55), 0); } }
    // capotado e parado por 2,5 s: volta para as rodas no mesmo lugar (não há como sair do carro de cabeça para baixo ainda)
    if (est.cima < .25 && c.v < 1.2){ if ((tombadoT += dt) > 2.5){ meu.fis.poe(c.x, .3 + Math.min(0, groundH(c.x, c.z)), c.z, c.yawF); meu.vx = meu.vz = 0; tombadoT = 0; } } else tombadoT = 0;
    { const ok = Number.isFinite(est.x + est.y + est.z + est.q[0] + est.q[1] + est.q[2] + est.q[3] + est.v) && est.y > (window.__augusta ? -20 : -4) && est.y < 30 && Math.abs(est.v) < 110;
      if (ok){ bom[0] = est.x; bom[1] = est.z; bom[2] = c.yawF; }
      else { recolocado++; meu.fis.poe(clamp(bom[0], -330, 930), .3 + Math.min(0, groundH(bom[0], bom[1])), clamp(bom[1], -100, window.__augusta ? 400 : 55), bom[2] || 0); meu.vx = meu.vz = 0; le(); } }      // recolocar o carro não conserta nada
    for (const k of cones){ const t = k.b.GetPosition(), r = k.b.GetRotation(); k.me.position.set(t.GetX(), t.GetY(), t.GetZ()); k.me.quaternion.set(r.GetX(), r.GetY(), r.GetZ(), r.GetW()); }
    { const fo = (r) => r.chao ? Math.min(1, Math.max((r.esc - .15) / .6, (r.der - 9) / 26, r.trav ? .8 : 0)) : 0;
      marcas.passo(dt, est.rodas.map((r, i) => { const R0 = meu.fis.rodas[i], x = c.x + c.ux * R0[0] - c.uz * R0[2], z = c.z + c.uz * R0[0] + c.ux * R0[2]; return { x, z, forca: Math.max(0, fo(r), meu.fis.absAtivo && c.v > 2 ? .35 : 0), abs: meu.fis.absAtivo && !r.trav && r.der < 12, peso: (meu.fis.carga ? meu.fis.carga[i] : 0) * 4 / (9.81 * meu.fis.F.massa) || 1, dx: r.vx, dz: r.vz }; }), Math.min(1, U.wet.value), .17, innerHeight); if (!fum) fum = fumoDaRua(scene, { chao: groundH, U }); fum.pneu(dt, meu.fis, c, est.rodas, Math.min(1, U.wet.value)); }
    if (life.cars) contato.quadro(dt, { life, mundo, groundH, infoDe, boxes, trees }); if (life.cars) pecas.passo(dt, mundo, life.cars, [meu, ...npc], (x, z) => life.vehicles.filter((o) => Math.abs(o.x - x) < 5 && Math.abs(o.z - z) < 4)); for (const r of pecas.ruidos.splice(0)) if (sons.length < 14) sons.push(r);
    mundo.contatos.length = 0;
    passoMs += (performance.now() - t0 - passoMs) * .05;
  }

  let fCam = 1, camCurta = 1;
  // câmera: 0 = longe, atrás do carro; 1 = no banco do motorista; 2 = perto, atrás do carro. dY e dP são o que o mouse ou as setas pediram neste quadro.
  function camera(cam, dt, dY, dP){
    const c = meu.c, e = est, info = meu.info; q.set(e.q[0], e.q[1], e.q[2], e.q[3]);
    camYaw = volta(camYaw + dY); camPitch = clamp(camPitch + dP, -1.1, .9); if (Math.abs(dY) + Math.abs(dP) > 1e-5) olhaT = 0; else olhaT += dt;
    if (olhaT > 1.4 && c.v > 1.5){ const k = 1 - Math.exp(-dt * 2.4); camYaw -= camYaw * k; camPitch += ((camModo === 1 ? -.04 : camModo === 2 ? -.12 : -.16) - camPitch) * k; }      // solta o mouse e a câmera volta para trás do carro
    // a frente mergulha na freada (2,5 a 3 graus): a câmera de fora acompanha 40% disso; no banco, o ABS dá um tranco curto 10 vezes por segundo (recado ED)
    v.set(1, 0, 0).applyQuaternion(q); mergulho += (Math.asin(clamp(v.y, -.2, .2)) * .4 - mergulho) * (1 - Math.exp(-dt * 9)); tranco = meu.fis.absAtivo && c.v > 2 ? tranco + dt : 0;
    if (camModo === 1){
      const b = banco(info); v.set(b[0] + .02, b[1] + .71, b[2]).applyQuaternion(q); cam.position.set(e.x + v.x, e.y + v.y + (tranco ? Math.sin(tranco * 62.8) * .0022 : 0), e.z + v.z);
      eu.set(camPitch, -PI / 2 + camYaw, 0); q2.setFromEuler(eu); cam.quaternion.copy(q).multiply(q2);
      eu.setFromQuaternion(cam.quaternion, 'YXZ'); return { yaw: eu.y, pitch: eu.x, abre: 0 };
    }
    const dv = Math.abs(meu.fis.deriva) < 1.4 ? meu.fis.deriva : 0; rumoCam += volta(c.yawF - dv * .65 - rumoCam) * (1 - Math.exp(-dt * 5.5)); const th = rumoCam - PI / 2 + camYaw, cp = Math.cos(camPitch), rapido = Math.abs(e.v), dist = camModo === 2 ? info.len * .8 + 1.5 : info.len * 1.05 + 2.7 + Math.min(2.4, rapido * .06);      // a de longe recua com a velocidade
    const ax = e.x, ay = e.y + info.alt * .62 + (camModo === 2 ? .22 : .4), az = e.z; let px = ax + Math.sin(th) * cp * dist, py = ay - Math.sin(camPitch) * dist, pz = az + Math.cos(th) * cp * dist;
    // a câmera não atravessa prédio, banca, poste nem tronco (recado DP 2): raio do carro até ela; encurta depressa (com folga para nunca entrar na parede), volta devagar, e sobe quando fica curta para não entrar no próprio carro
    { const livre = raio(ax, ay, az, px - ax, py - ay, pz - az, life.vehicles, c), alvo = Math.min(1, livre); fCam += (alvo - fCam) * (1 - Math.exp(-dt * (alvo < fCam ? 26 : 2.2))); const folga = .045 / dist; if (fCam > alvo + folga) fCam = alvo + folga; camCurta = fCam;
      px = ax + (px - ax) * fCam; pz = az + (pz - az) * fCam; py = ay + (py - ay) * fCam + (1 - fCam) * 1.5; }
    py = Math.max(py, groundH(px, pz) + .35);
    // o ponto final saiu da reta (subiu, ou o chão empurrou): confere de novo até ele, e tira a câmera de dentro de gente e do próprio carro
    { let k = Math.min(1, raio(ax, ay, az, px - ax, py - ay, pz - az, life.vehicles, c) + .045 / dist); k = semGente(ax, ay, az, px - ax, py - ay, pz - az, k, life.peds, groundH); px = ax + (px - ax) * k; py = ay + (py - ay) * k; pz = az + (pz - az) * k; const ux = Math.cos(c.yawF), uz = -Math.sin(c.yawF), lx = (px - e.x) * ux + (pz - e.z) * uz, lz = -(px - e.x) * uz + (pz - e.z) * ux; if (Math.abs(lx) < info.len / 2 + .15 && Math.abs(lz) < info.larg / 2 + .15) py = Math.max(py, e.y + info.alt + .2); }
    if (!Number.isFinite(px + py + pz + th)){ cam.position.copy(camBoa); return { yaw: cam.rotation.y, pitch: cam.rotation.x }; } camBoa.set(px, py, pz); cam.position.set(px, py, pz); cam.rotation.set(Math.atan2(ay - py, Math.hypot(ax - px, az - pz)) + .09 + mergulho, th, 0, 'YXZ');
    return { yaw: th, pitch: cam.rotation.x, abre: camModo === 2 ? Math.min(5, rapido * .14) : Math.min(10, rapido * .26) };      // abre: graus a mais no campo de visão
  }

  // som do motor: duas ondas no giro de explosão de um motor de 4 cilindros (rpm / 30), mais graves e fechadas em baixa carga. Sintetizado, sem arquivo.
  function audio(AC, master, ligado, dentroG, onde){
    if (!AC) return; if (!somC && meu && dentroG) somC = montaSomCarro(AC, master, dentroG);
    if (somC && est){ const R4 = est.rodas, c = meu.c, ap = !!(c.mec && c.mec.efeito.apagado), on = ligado && (dirigindo || c.v > .3); if (c.assobia === undefined) c.assobia = Math.random() < .12;
      somC.atualiza({ dt: .016, v: Math.hypot(c.v, 0), freio: meu.fis.freio || (meu.fis.solta > .9 ? .5 : 0), escorrega: Math.max(...R4.map((r) => r.esc)), deriva: Math.max(...R4.map((r) => r.der)), travada: R4.some((r) => r.trav), abs: meu.fis.absAtivo, molhado: Math.min(1, U.wet.value), chuva: Math.min(1, U.rain.value), rodas: R4.map((r, i) => ({ esc: r.esc, der: r.der, chao: r.chao, desliza: r.esc * Math.abs(c.v) + Math.abs(Math.sin(r.der / 57.3) * c.v), carga: ((meu.fis.carga ? meu.fis.carga[i] : 0) * 4 / (9.81 * meu.fis.F.massa)) || 1 })), larg: meu.info.tipo === 2 ? .215 : c.model !== undefined && meu.info.id === 'fiat-uno' ? .165 : .185, banco: dirigindo && camModo === 1, isola: meu.info.tipo === 2 ? 1 : .3, assobia: c.assobia, ligado: on }, AC.currentTime); } const toca = dirigindo && ligado && est;
    // motor gravado; o gerado antigo só toca enquanto as gravações não chegam
    if (!somM && meu) somM = fazMotorSom(AC, master); if (somM && meu && est){ const m = meu.c.mec, e = m && m.efeito, vivo = toca && !(e && e.apagado); somM.poe(meu.info.id, est.rpm, est.pedal ? 1 : 0, camModo === 1, e ? e.falha : 0, vivo); somM.vapor(ligado && e && e.fumaca.tipo === 'vapor' ? e.fumaca.q : 0); if (e && apagou && !e.apagado && dirigindo && ligado) somM.uma('partida-dificil'); apagou = !!(e && e.apagado); }
    if ((!som || !som.g) && toca){ const g = AC.createGain(); g.gain.value = 0; const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 500; f.Q.value = .8; const o1 = AC.createOscillator(), o2 = AC.createOscillator(), g2 = AC.createGain(); o1.type = 'sawtooth'; o2.type = 'square'; g2.gain.value = .35;
      o1.connect(f); o2.connect(g2); g2.connect(f); f.connect(g); g.connect(master); o1.start(); o2.start(); som = Object.assign(som || {}, { g, f, o1, o2 }); }
    // batida, lata e vidro (js/som_batida.js) e buzina de quem foi atingido; o volume cai com a distância até a câmera
    if (!somB && meu) somB = montaSomBatida(AC, master); const cx0 = onde ? onde.x : meu ? meu.c.x : 0, cz0 = onde ? onde.z : meu ? meu.c.z : 0;
    if (ligado && somB && sons.length){ for (const sv of sons.splice(0, 6)){ const dist = Math.hypot(sv.x - cx0, sv.z - cz0), vol = 1 / (1 + Math.max(0, dist - 3) / 8), t = AC.currentTime;
        if (sv.tipo !== 'buzina'){ somB.toca(sv.tipo, sv.tipo === 'batida' ? clamp(sv.f / 9, .12, 1) : sv.f, vol, t); continue; } const g = AC.createGain(); g.connect(master);
        { const dur = sv.f, f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 2200; f.connect(g); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.16 * vol, t + .02); g.gain.setValueAtTime(.16 * vol, t + dur); g.gain.linearRampToValueAtTime(0, t + dur + .06);
          for (const hz of [415, 523]){ const o = AC.createOscillator(); o.type = 'square'; o.frequency.value = hz; o.connect(f); o.start(t); o.stop(t + dur + .08); } } } }
    else if (!ligado) sons.length = 0; if (somB) somB.raspa(ligado ? Math.max(pecas.raspando, fum && fum.soa || 0) : 0, est ? Math.abs(est.v) : 0, AC.currentTime);
    if (!som || !som.g) return; const t = AC.currentTime;
    if (!toca){ som.g.gain.setTargetAtTime(0, t, .15); return; }
    const hz = est.rpm / 30, carga = est.pedal || 0, dentro = camModo === 1 ? .8 : 1;
    som.o1.frequency.setTargetAtTime(hz, t, .04); som.o2.frequency.setTargetAtTime(hz / 2, t, .04); som.f.frequency.setTargetAtTime((320 + est.rpm * .16 + carga * 900) * dentro, t, .08); som.g.gain.setTargetAtTime(somM && somM.pronto ? 0 : (.035 + carga * .05 + est.rpm / 6500 * .03) * dentro, t, .08);
  }

  return {
    // tiro em qualquer carro de tipo 0 a 2: o = origem, u = direção, no mundo. Devolve null ou { d, parte, ponto, normal, passou, dentro, vidro }
    contato, tiro(c, o, u, forca){ const info = infoDe(c); if (!info || info.tipo > 2 || !life.cars) return null; const d = [meu, ...npc].find((q) => q && q.c === c); if (d) fazMec(d); return tiroNoCarro({ cars: life.cars, pecas, c, info, chao: groundH }, o, u, forca); },
    carregar, maisPerto, get pronto(){ return !!mundo; }, get sons(){ return sons; }, get fisSom(){ return meu && meu.fis; }, get erro(){ return erro; }, get falha(){ return falha; }, get desentalou(){ return desentalou; }, get recolocado(){ return recolocado; }, get camCurta(){ return camCurta; }, get dirigindo(){ return dirigindo; }, get ativo(){ return !!meu; }, get meu(){ return meu && meu.c; }, get estado(){ return est; }, get camModo(){ return camModo; }, get pecas(){ return pecas; }, get passoMs(){ return passoMs; }, get corposParados(){ return mundo ? mundo.nEst : 0; }, get batidos(){ return npc.map((m) => ({ c: m.c, estado: m.estado, t: m.t })); }, get batidas(){ return batidas; }, get marcas(){ return marcas; }, get piso(){ return meu && meu.fis.piso; }, get deriva(){ return meu ? meu.fis.deriva * 57.3 : 0; }, get noBanco(){ return dirigindo && camModo === 1; },
    // pátio do endereço ?teste=drift: laje física longe da avenida; extra troca a ficha do carro (tração, torque)
    patio(x, z, meia, meiaZ, ficha){ extra = ficha || null; if (!patio){ patio = mundo.estatico(x - meia, x + meia, -2, 0, z - meiaZ, z + meiaZ); } },
    // cone solto (3 kg): caixa na física, cone no desenho
    cone(x, z){ const J = Jolt, cs = new J.BodyCreationSettings(new J.BoxShape(new J.Vec3(.15, .33, .15), .02), new J.RVec3(x, .34, z), new J.Quat(0, 0, 0, 1), J.EMotionType_Dynamic, 1); cs.mOverrideMassProperties = J.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = 3; cs.mFriction = .7; cs.mAngularDamping = .5; const b = mundo.bi.CreateBody(cs); J.destroy(cs); mundo.bi.AddBody(b.GetID(), J.EActivation_Activate);
      const g = new THREE.ConeGeometry(.15, .66, 14), me = new THREE.Mesh(g, coneMat); me.position.set(x, .34, z); scene.add(me); cones.push({ b, me }); }, get bonecos(){ return bonecos.map((x) => ({ i: x.i, t: x.t, v: x.v, y: x.y, parado: x.parado, forte: x.forte, kmh: x.vKmh, excesso: x.b.excesso() })); }, get bonecosFeitos(){ return bonecosFeitos; }, get bonecoMs(){ return bonecoMs; }, get piorY(){ return piorY; },
    // endereço de teste: o carro anda sozinho por alguns segundos (pé embaixo, sem ninguém ao volante)
    demo(seg){ autoT = seg; }, get maiorBatida(){ return maiorBatida; },
    passo(dt, k){ passo(dt, k); if (est) est.pedal = dirigindo && (k.KeyW || k.KeyS) ? 1 : 0; }, camera, audio,
    // entra no carro c (ou no mais próximo de x, z). Devolve o carro, ou null se não há carro ao alcance ou a física ainda não chegou.
    entra(c){ if (!mundo || !c) return null; pega(c); dirigindo = true; camYaw = 0; camPitch = camModo ? -.04 : -.16; olhaT = 9; c.semMotorista = camModo === 1; return c; },
    // sai pelo lado do motorista (esquerdo). Devolve [x, z, rumo do carro] para o jogador aparecer ao lado da porta, ou null se o carro ainda anda.
    sai(){ if (!dirigindo || !est) return null; if (meu.c.v > 2 && !falha) return null; dirigindo = false; meu.c.semMotorista = true; const c = meu.c, lado = meu.info.larg / 2 + .75, bx = banco(meu.info)[0]; const em = (a, b) => [c.x + c.ux * a - c.uz * b, c.z + c.uz * a + c.ux * b], hl = meu.info.len / 2 + .75; return { rumo: c.yawF, lugares: [em(bx, -lado), em(bx, lado), em(-hl, 0), em(hl, 0), em(-hl, -lado), em(-hl, lado)] }; },      // porta do motorista, do passageiro, atrás, na frente
    trocaCamera(qual){ camModo = qual === undefined ? [1, 2, 0][camModo] : qual; if (meu) meu.c.semMotorista = dirigindo && camModo === 1; camYaw = 0; camPitch = camModo === 1 ? -.04 : camModo === 2 ? -.12 : -.16; return camModo; }, get camModo(){ return camModo; }, get fisicaNova(){ return !!ponte; }, get somB(){ return somB; }, get somM(){ return somM; }, get saude(){ return meu && meu.c.mec ? meu.c.mec.saude : 1; }, get mec(){ return meu && meu.c.mec; },
    // estaciona um carro num ponto (endereço de teste): fica parado, pronto para o jogador entrar
    estaciona(c, x, z, yaw){ if (!mundo || !c) return null; c.x = x; c.z = z; c.v = 0; pega(c); if (!dirigindo) c.semMotorista = true; meu.fis.poe(x, .05 + Math.min(0, groundH(x, z)), z, yaw); meu.vx = meu.vz = 0; le(); return c; },
  };
}
