// Laboratório de física (protótipo isolado, fora do jogo): pessoas com peso que se equilibram, caem e levantam, esbarrão que troca movimento conforme a massa,
// objetos soltos (lixeira, cone), poste fixo, um carro dirigível com suspensão nas quatro rodas e a tecla E com conversar ou insultar.
// Motor de física: Rapier (Dimforge, Apache 2.0), de graça, rodando no navegador a 60 passos por segundo.
import * as THREE from 'three';
import RAPIER from '@dimforge/rapier3d-compat';

export const DT = 1 / 60;
export const pronto = () => RAPIER.init();
const V = (x, y, z) => ({ x, y, z }), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const giraY = (q) => { const x = q.x, y = q.y, z = q.z, w = q.w; return V(2 * (x * y - w * z), 1 - 2 * (x * x + z * z), 2 * (y * z + w * x)); };     // para onde aponta o "para cima" do corpo
const giraZ = (q) => { const x = q.x, y = q.y, z = q.z, w = q.w; return V(2 * (x * z + w * y), 2 * (y * z - w * x), 1 - 2 * (x * x + y * y)); };     // para onde aponta a frente do corpo
const volta = (a) => Math.atan2(Math.sin(a), Math.cos(a));

/* ---------- uma pessoa: cápsula com massa, que se mantém em pé com força limitada (como músculo), cai se o tranco for maior e levanta depois ---------- */
function criaPessoa(world, o){
  const mm = .62, r = .22, body = world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(o.x, (o.chao || 0) + mm + r + .01, o.z).setCanSleep(false).setLinearDamping(.05).setAngularDamping(.5));
  const col = world.createCollider(RAPIER.ColliderDesc.capsule(mm, r).setMass(o.massa).setFriction(0).setFrictionCombineRule(RAPIER.CoefficientCombineRule.Min).setRestitution(.02), body);
  const j = !!o.jogador;
  return { body, col, massa: o.massa, jogador: j, nome: o.nome || '', cor: o.cor || 0x8899aa, estado: 'de_pe', t: 0, alvo: V(0, 0, 0), rumo: o.rumo || 0, vel: o.vel || 0, ida: 1,
    K: j ? 1500 : 950, C: j ? 230 : 170, tmax: j ? 650 : 430, acel: j ? 6 : 3.2, fala: '', falaT: 0, conversa: 0, pressa: 0, quedas: 0 };
}
function passoPessoa(p){
  const b = p.body, q = b.rotation(), up = giraY(q), fr = giraZ(q), w = b.angvel(), v = b.linvel(), incl = Math.acos(clamp(up.y, -1, 1));
  p.incl = incl; p.t += DT;
  // tranco: mudança brusca de velocidade que não veio das próprias pernas (esbarrão, empurrão, batida). O corpo gira como se tivesse sido atingido 70 cm acima do centro de massa (altura do ombro).
  const va = p.vAnt || v, dvx = v.x - va.x, dvz = v.z - va.z, dv = Math.hypot(dvx, dvz); p.vAnt = V(v.x, v.y, v.z); p.trancoMax = Math.max(p.trancoMax || 0, dv);
  p.acum = (p.acum || 0) * Math.exp(-DT / .2); p.surpresa = Math.max(0, (p.surpresa || 0) - DT);
  if (dv > p.acel * DT * 1.6 && p.estado !== 'caido'){ p.acum += dv; p.surpresa = .22; { const g = Math.min(1, 70 / (dv * p.massa * .7)); b.applyTorqueImpulse(V(dvz * p.massa * .7 * g, 0, -dvx * p.massa * .7 * g), true); }
    // o motor de física espalha a pancada por alguns passos, então quem decide a queda é a soma dos últimos 0,2 s: mais de 2 m/s de tranco, ou escorregando a mais de 20 km/h, ninguém fica em pé
    if ((p.acum > 2 || Math.hypot(v.x, v.z) > 5.5) && p.estado === 'de_pe'){ p.estado = 'caido'; p.t = 0; p.quedas++; p.col.setFriction(.8); p.col.setFrictionCombineRule(RAPIER.CoefficientCombineRule.Average); return; } }
  if (p.estado === 'de_pe' && incl > .96){ p.estado = 'caido'; p.t = 0; p.quedas++; p.col.setFriction(.8); p.col.setFrictionCombineRule(RAPIER.CoefficientCombineRule.Average); }
  else if (p.estado === 'caido' && p.t > 2.6 && Math.hypot(v.x, v.y, v.z) < .5){ p.estado = 'levantando'; p.t = 0; }
  else if (p.estado === 'levantando' && incl < .16 && p.t > .5){ p.estado = 'de_pe'; p.t = 0; p.col.setFriction(0); p.col.setFrictionCombineRule(RAPIER.CoefficientCombineRule.Min); }
  if (p.estado === 'caido') return;
  // equilíbrio: um torque que puxa o corpo para a vertical, com teto (quem leva um tranco maior que isso cai)
  // pego de surpresa, o corpo demora uns 0,2 s para reagir: nesse intervalo o equilíbrio tem só 30% da força
  const lev = p.estado === 'levantando', sur = p.surpresa > 0 && !lev ? .3 : 1, K = (lev ? 2300 : p.K) * sur, tmax = (lev ? 1500 : p.tmax) * sur;
  let tx = -up.z * K - w.x * p.C, tz = up.x * K - w.z * p.C; const tm = Math.hypot(tx, tz); if (tm > tmax){ tx *= tmax / tm; tz *= tmax / tm; }
  const ty = clamp(volta(p.rumo - Math.atan2(fr.x, fr.z)) * 70 - w.y * 15, -120, 120);
  b.applyTorqueImpulse(V(tx * DT, ty * DT, tz * DT), true);
  if (lev) return;
  // andar: força horizontal até a velocidade desejada, limitada pela aceleração que uma pessoa consegue
  let fx = p.massa * (p.alvo.x - v.x) / .22, fz = p.massa * (p.alvo.z - v.z) / .22; const fm = Math.hypot(fx, fz), fmax = p.massa * p.acel; if (fm > fmax){ fx *= fmax / fm; fz *= fmax / fm; }
  b.applyImpulse(V(fx * DT, 0, fz * DT), true);
}

export class Mundo {
  constructor(){
    const w = this.world = new RAPIER.World(V(0, -9.81, 0)); w.timestep = DT; this.t = 0;
    w.createCollider(RAPIER.ColliderDesc.cuboid(60, .5, 60).setTranslation(0, -.5, 0).setFriction(1));                                   // asfalto
    w.createCollider(RAPIER.ColliderDesc.cuboid(30, .075, 3).setTranslation(0, .075, 6).setFriction(1));                                  // calçada de 15 cm, de z 3 a z 9
    this.poste = w.createCollider(RAPIER.ColliderDesc.cylinder(2.2, .09).setTranslation(-4, 2.35, 3.6));                                  // poste fixo
    const solto = (desc, x, y, z, massa) => { const b = w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(x, y, z).setAngularDamping(.3)); w.createCollider(desc.setMass(massa).setFriction(.7).setRestitution(.1), b); return b; };
    this.lixeira = solto(RAPIER.ColliderDesc.cylinder(.42, .22), 2.5, .15 + .43, 4.2, 12);                                               // lixeira de 12 kg
    this.cone = solto(RAPIER.ColliderDesc.cone(.36, .19), 9, .37, -1.2, 2.5);                                                            // cone de 2,5 kg
    this.jogador = criaPessoa(w, { x: 0, z: 0, massa: 75, jogador: true, cor: 0x2b6cb0, nome: 'você (75 kg)' });
    this.pessoas = [
      criaPessoa(w, { x: -6, z: 5.2, chao: .15, massa: 58, vel: 1.25, cor: 0xb04a5a, nome: 'Dona Cida (58 kg)' }),
      criaPessoa(w, { x: 3, z: 6.4, chao: .15, massa: 76, vel: 1.4, cor: 0x4f8a4a, nome: 'Jonas (76 kg)' }),
      criaPessoa(w, { x: 8, z: 7.6, chao: .15, massa: 96, vel: 1.15, cor: 0x9a7b2c, nome: 'Seu Altair (96 kg)' }),
    ];
    // carro: chassi de 1.150 kg sobre quatro rodas com mola e amortecedor (controlador de veículo do Rapier)
    const ch = this.chassi = w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(6, .8, -5).setCanSleep(false).setAngularDamping(.4));
    w.createCollider(RAPIER.ColliderDesc.cuboid(.84, .3, 2.0).setMass(1150).setFriction(.5).setRestitution(.05), ch);
    const vc = this.carro = w.createVehicleController(ch); vc.indexUpAxis = 1; vc.setIndexForwardAxis = 2;
    this.rodas = [[-.78, 1.28], [.78, 1.28], [-.78, -1.28], [.78, -1.28]];
    this.rodas.forEach(([x, z], i) => { vc.addWheel(V(x, -.16, z), V(0, -1, 0), V(-1, 0, 0), .30, .31); vc.setWheelSuspensionStiffness(i, 30); vc.setWheelSuspensionCompression(i, 2.8); vc.setWheelSuspensionRelaxation(i, 3.6);
      vc.setWheelMaxSuspensionTravel(i, .2); vc.setWheelMaxSuspensionForce(i, 14000); vc.setWheelFrictionSlip(i, 1.15); });
    this.comando = { acel: 0, freio: 0, volante: 0 }; this.dirigindo = false; this.estercoAtual = 0;
  }
  passo(){
    this.t += DT;
    for (const p of this.pessoas){
      // cada pessoa anda de um lado para o outro da calçada; para quando conversa; aperta o passo depois de um insulto
      if (p.conversa > 0){ p.conversa -= DT; p.alvo = V(0, 0, 0); const a = this.jogador.body.translation(), c = p.body.translation(); p.rumo = Math.atan2(a.x - c.x, a.z - c.z); }
      else { const c = p.body.translation(); if (c.x > 11) p.ida = -1; if (c.x < -11) p.ida = 1; const vv = p.vel * (p.pressa > 0 ? 1.7 : 1); p.pressa -= DT; p.alvo = V(p.ida * vv, 0, clamp((p.zFaixa ?? (p.zFaixa = c.z)) - c.z, -.5, .5)); p.rumo = p.ida > 0 ? Math.PI / 2 : -Math.PI / 2; }
      if (p.falaT > 0) p.falaT -= DT;
      passoPessoa(p);
    }
    if (!this.dirigindo) passoPessoa(this.jogador);
    const vc = this.carro, c = this.comando; this.estercoAtual += (c.volante * .55 - this.estercoAtual) * Math.min(1, DT * 6);
    for (let i = 0; i < 4; i++){ vc.setWheelEngineForce(i, i < 2 ? c.acel * 1500 : 0); vc.setWheelBrake(i, c.freio * (i < 2 ? 50 : 28) + (this.dirigindo ? 0 : 8)); vc.setWheelSteering(i, i < 2 ? this.estercoAtual : 0); }
    vc.updateVehicle(DT); this.world.step();
  }
  kmh(){ const v = this.chassi.linvel(); return Math.hypot(v.x, v.z) * 3.6; }
  // tecla F: entra no carro se estiver a menos de 3 m, ou sai dele
  entraOuSai(){ const a = this.jogador.body.translation(), c = this.chassi.translation();
    if (this.dirigindo){ this.dirigindo = false; this.comando = { acel: 0, freio: 0, volante: 0 }; const f = giraZ(this.chassi.rotation()); this.jogador.body.setEnabled(true); this.jogador.body.setTranslation(V(c.x + f.z * 1.6, .9, c.z - f.x * 1.6), true); this.jogador.body.setLinvel(V(0, 0, 0), true); this.jogador.body.setRotation({ x: 0, y: 0, z: 0, w: 1 }, true); return 'saiu'; }
    if (Math.hypot(a.x - c.x, a.z - c.z) < 3){ this.dirigindo = true; this.jogador.body.setEnabled(false); return 'entrou'; } return 'longe'; }
  // tecla E: a pessoa mais próxima, a até 2,4 m
  perto(){ const a = this.jogador.body.translation(); let m = null, dm = 2.4; for (const p of this.pessoas){ if (p.estado !== 'de_pe') continue; const c = p.body.translation(), d = Math.hypot(a.x - c.x, a.z - c.z); if (d < dm){ dm = d; m = p; } } return m; }
  conversar(p, texto){ p.fala = texto; p.falaT = 4.5; p.conversa = 4.5; }
  insultar(p, texto, sorte = Math.random()){
    p.fala = texto; p.falaT = 4.5; const a = this.jogador.body.translation(), c = p.body.translation(), d = Math.hypot(a.x - c.x, a.z - c.z) || 1, nx = (a.x - c.x) / d, nz = (a.z - c.z) / d;
    if (sorte < .18){ p.conversa = 1.2; const J = 95; this.jogador.body.applyImpulse(V(nx * J, 0, nz * J), true); p.body.applyImpulse(V(-nx * J, 0, -nz * J), true); return 'empurra'; }      // empurrão de volta: o mesmo impulso nos dois, em sentidos opostos
    if (sorte < .40){ return 'ignora'; } p.pressa = 6; return 'aperta_o_passo'; }
}

/* ---------- testes de aceitação: rodam a física sem desenhar e devolvem números ---------- */
export function testes(){
  const R = [], anda = (m, s, cada) => { for (let i = 0; i < Math.round(s * 60); i++){ if (cada) cada(i); m.passo(); } }, n = (v, c = 2) => +v.toFixed(c), parado = (m) => { for (const p of m.pessoas){ p.vel = 0; } };
  { const m = new Mundo(); parado(m); anda(m, 2.5); const c = m.chassi.translation(), comp = [0, 1, 2, 3].map((i) => .30 - (m.carro.wheelSuspensionLength(i) ?? .30));
    R.push({ nome: 'repouso', pessoasEmPe: m.pessoas.every((p) => p.estado === 'de_pe' && p.incl < .1), alturaChassi: n(c.y), molaComprimidaCm: n(comp.reduce((a, b) => a + b, 0) / 4 * 100, 1), lixeiraEmPe: giraY(m.lixeira.rotation()).y > .99,
      ok: m.pessoas.every((p) => p.estado === 'de_pe') && comp.every((x) => x > .02 && x < .19) }); }
  const esbarrao = (vel, massa) => { const m = new Mundo(); parado(m); const p = m.pessoas[1]; p.massa = massa; p.col.setMass(massa); p.body.setTranslation(V(0, .15 + .85, 6), true); m.jogador.body.setTranslation(V(-3.2, .15 + .85, 6), true); m.jogador.rumo = Math.PI / 2;
    anda(m, .5); let vmax = 0, vj = 9, imax = 0; const x0 = p.body.translation().x; anda(m, 3.2, () => { m.jogador.alvo = V(vel, 0, 0); imax = Math.max(imax, p.incl || 0); const v = p.body.linvel(), d = p.body.translation().x - m.jogador.body.translation().x; vmax = Math.max(vmax, Math.hypot(v.x, v.z)); if (d < .6) vj = Math.min(vj, m.jogador.body.linvel().x); });
    m.jogador.alvo = V(0, 0, 0); anda(m, 1); return { vmax: n(vmax), jogadorCaiuPara: n(vj), empurrado: n(p.body.translation().x - x0), caiu: p.quedas > 0, inclMaxGraus: n(imax * 57.3, 0), trancoMax: n(p.trancoMax || 0), jogadorCaiu: m.jogador.quedas > 0 }; };
  const a = esbarrao(1.5, 76), b = esbarrao(3.6, 76), leve = esbarrao(1.5, 55), pesado = esbarrao(1.5, 100);
  R.push({ nome: 'esbarrão andando (1,5 m/s contra 76 kg parado)', ...a, ok: a.vmax > .15 && !a.caiu && !a.jogadorCaiu });
  R.push({ nome: 'esbarrão correndo (3,6 m/s contra 76 kg parado)', ...b, ok: b.vmax > a.vmax });
  R.push({ nome: 'peso: o mesmo esbarrão em 55 kg e em 100 kg', leve55: leve.vmax, pesado100: pesado.vmax, ok: leve.vmax > pesado.vmax });
  { const m = new Mundo(); parado(m); m.jogador.body.setTranslation(V(.2, 1, 4.2), true); const x0 = m.lixeira.translation().x; anda(m, 3, () => { m.jogador.alvo = V(1.5, 0, 0); }); const d = m.lixeira.translation().x - x0; R.push({ nome: 'lixeira de 12 kg empurrada andando', deslocouM: n(d), tombou: giraY(m.lixeira.rotation()).y < .7, ok: d > .3 }); }
  { const m = new Mundo(); parado(m); m.dirigindo = true; anda(m, 1.5); const z0 = m.chassi.translation().z; m.comando.acel = 1; anda(m, 5); const v1 = m.kmh(), dz = m.chassi.translation().z - z0; m.comando.acel = 0; m.comando.freio = 1; const zf = m.chassi.translation().z; let tp = 0, zPar = null; anda(m, 6, () => { if (m.kmh() > 1) tp += DT; else if (zPar === null) zPar = m.chassi.translation().z; });
    const recuou = zPar === null ? 0 : Math.abs(m.chassi.translation().z - zPar);
    R.push({ nome: 'carro: 5 s acelerando e freada', kmhEm5s: n(v1, 1), andouM: n(Math.abs(dz), 1), sentido: dz > 0 ? '+z' : '-z', freouEmS: n(tp, 1), freouEmM: n(Math.abs((zPar ?? m.chassi.translation().z) - zf), 1), andouDepoisDeParar: n(recuou, 2), ok: v1 > 15 && m.kmh() < 1 && recuou < .3 }); }
  const batida = (alvo) => { const m = new Mundo(); parado(m); m.dirigindo = true; const ob = alvo === 'cone' ? m.cone : m.pessoas[0].body; ob.setTranslation(V(6, alvo === 'cone' ? .37 : .86, 22), true); anda(m, 1); const p0 = ob.translation(), x0 = p0.x, z0 = p0.z;
    let vBat = 0; anda(m, 9, () => { const k = m.kmh(); if (Math.abs(m.chassi.translation().z - ob.translation().z) < 2.6 && !vBat) vBat = k; m.comando.acel = vBat ? 0 : (k < 30 ? 1 : 0); m.comando.freio = vBat ? 1 : 0; }); anda(m, 5);      // o motorista freia assim que bate
    const pf = ob.translation(); return { m, kmhNaBatida: n(vBat, 1), arremessadoM: n(Math.hypot(pf.x - x0, pf.z - z0), 1) }; };
  { const r = batida('cone'); R.push({ nome: 'carro a 30 km/h num cone de 2,5 kg', kmhNaBatida: r.kmhNaBatida, arremessadoM: r.arremessadoM, ok: r.arremessadoM > 1 }); }
  { const r = batida('pessoa'), p = r.m.pessoas[0]; R.push({ nome: 'carro a 30 km/h numa pessoa de 58 kg', kmhNaBatida: r.kmhNaBatida, arremessadaM: r.arremessadoM, caiu: p.quedas > 0, levantouDepois: p.estado === 'de_pe', ok: p.quedas > 0 }); }
  return R;
}

/* ---------- a parte que desenha e lê o teclado ---------- */
export async function abre(canvas, ui){
  await pronto();
  const falas = await fetch('data/interacao.json').then((r) => r.json()).catch(() => ({ conversar: ['Oi, tudo bem?'], insultar: ['Eu, hein!'] }));
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true }); renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x9fb4c8); scene.fog = new THREE.Fog(0x9fb4c8, 40, 110);
  const cam = new THREE.PerspectiveCamera(58, 1, .1, 300); scene.add(new THREE.HemisphereLight(0xdfe8f2, 0x4a4a44, 1.1)); const sol = new THREE.DirectionalLight(0xfff1dc, 1.6); sol.position.set(8, 14, 5); scene.add(sol);
  const mat = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: .8, ...o }), M = (g, m) => { const o = new THREE.Mesh(g, m); scene.add(o); return o; };
  M(new THREE.BoxGeometry(120, 1, 120), mat(0x3a3c40)).position.y = -.5; M(new THREE.BoxGeometry(60, .15, 6), mat(0x8d8b86)).position.set(0, .075, 6);
  for (let x = -27; x <= 27; x += 6) M(new THREE.BoxGeometry(3, .01, .15), mat(0xe8e8e0)).position.set(x, .006, -3);
  M(new THREE.CylinderGeometry(.09, .09, 4.4, 12), mat(0x222428, { metalness: .6 })).position.set(-4, 2.35, 3.6);
  let m = new Mundo();
  const lix = M(new THREE.CylinderGeometry(.22, .22, .84, 16), mat(0x2f3338)), cone = M(new THREE.ConeGeometry(.19, .72, 16), mat(0xe8641a));
  const boneco = (p) => { const g = new THREE.Group(); const c = new THREE.Mesh(new THREE.CapsuleGeometry(.22, 1.24, 6, 14), mat(p.cor)); g.add(c); const cab = new THREE.Mesh(new THREE.SphereGeometry(.13, 14, 10), mat(0xd9b08c)); cab.position.set(0, .93, 0); g.add(cab); const nariz = new THREE.Mesh(new THREE.BoxGeometry(.06, .06, .1), mat(0x222222)); nariz.position.set(0, .93, .14); g.add(nariz); scene.add(g); return g; };
  const bonecos = new Map(); const todos = () => [m.jogador, ...m.pessoas]; for (const p of todos()) bonecos.set(p, boneco(p));
  const carro = new THREE.Group(); carro.add(new THREE.Mesh(new THREE.BoxGeometry(1.68, .6, 4.0), mat(0x8a1216, { roughness: .35, metalness: .3 }))); const cabine = new THREE.Mesh(new THREE.BoxGeometry(1.5, .5, 2.0), mat(0x1a2530, { roughness: .2 })); cabine.position.set(0, .55, -.2); carro.add(cabine);
  const farol = new THREE.Mesh(new THREE.BoxGeometry(1.4, .12, .05), mat(0xfff3c0, { emissive: 0xfff3c0, emissiveIntensity: .6 })); farol.position.set(0, .05, 2.01); carro.add(farol); scene.add(carro);
  const rodasM = m.rodas.map(() => { const r = new THREE.Mesh(new THREE.CylinderGeometry(.31, .31, .22, 18), mat(0x111214)); r.geometry.rotateZ(Math.PI / 2); const calota = new THREE.Mesh(new THREE.BoxGeometry(.24, .5, .06), mat(0xb8bcc2)); r.add(calota); scene.add(r); return r; });
  const rotulo = new Map(); for (const p of m.pessoas){ const d = document.createElement('div'); d.className = 'balao'; ui.appendChild(d); rotulo.set(p, d); }
  const tecla = {}; let camYaw = 0, menu = null, aviso = '', avisoT = 0, pausa = false;
  const diz = (t) => { aviso = t; avisoT = 3; };
  addEventListener('keydown', (e) => { tecla[e.code] = true;
    if (e.code === 'KeyF'){ const r = m.entraOuSai(); diz(r === 'entrou' ? 'Você entrou no carro: W acelera, S freia e dá ré, A e D viram.' : r === 'saiu' ? 'Você saiu do carro.' : 'Chegue a menos de 3 m do carro para entrar.'); }
    else if (e.code === 'KeyE' && !m.dirigindo){ const p = m.perto(); if (!p) diz('Ninguém perto o bastante (chegue a menos de 2,4 m de alguém em pé).'); else { menu = p; ui.querySelector('#menu').style.display = 'block'; ui.querySelector('#quem').textContent = p.nome; } }
    else if (menu && (e.code === 'Digit1' || e.code === 'Digit2')){ const lista = e.code === 'Digit1' ? falas.conversar : falas.insultar, t = lista[Math.floor(Math.random() * lista.length)]; if (e.code === 'Digit1') m.conversar(menu, t); else { const r = m.insultar(menu, t); if (r === 'empurra') diz('Levou um empurrão de volta.'); } menu = null; ui.querySelector('#menu').style.display = 'none'; }
    else if (e.code === 'Escape'){ menu = null; ui.querySelector('#menu').style.display = 'none'; }
    else if (e.code === 'KeyR'){ for (const g of bonecos.values()) scene.remove(g); bonecos.clear(); m = new Mundo(); for (const p of todos()) bonecos.set(p, boneco(p)); const ds = [...rotulo.values()]; rotulo.clear(); m.pessoas.forEach((p, i) => rotulo.set(p, ds[i])); diz('Cena recomeçada.'); }
    else if (e.code === 'KeyT'){ pausa = true; ui.querySelector('#saida').textContent = 'Rodando os testes…'; setTimeout(() => { const r = testes(); ui.querySelector('#saida').textContent = r.map((x) => (x.ok ? 'PASSOU  ' : 'FALHOU  ') + x.nome + '\n        ' + Object.entries(x).filter(([k]) => k !== 'nome' && k !== 'ok').map(([k, v]) => k + ' ' + v).join(' · ')).join('\n'); window.__resultado = r; pausa = false; }, 30); }
    if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Space'].includes(e.code)) e.preventDefault(); });
  addEventListener('keyup', (e) => { tecla[e.code] = false; });
  const tam = () => { renderer.setSize(innerWidth, innerHeight, false); cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); }; addEventListener('resize', tam); tam();
  const poe = (obj, body) => { const t = body.translation(), q = body.rotation(); obj.position.set(t.x, t.y, t.z); obj.quaternion.set(q.x, q.y, q.z, q.w); };
  const v3 = new THREE.Vector3(), qe = new THREE.Quaternion(), eu = new THREE.Euler(); let acum = 0, antes = performance.now();
  function quadro(agora){
    const dtR = Math.min(.1, (agora - antes) / 1000); antes = agora; if (!pausa) acum += dtR;
    if (tecla.ArrowLeft) camYaw += dtR * 1.8; if (tecla.ArrowRight) camYaw -= dtR * 1.8;
    const fx = Math.sin(camYaw), fz = Math.cos(camYaw), a = (tecla.KeyW ? 1 : 0) - (tecla.KeyS ? 1 : 0), l = (tecla.KeyD ? 1 : 0) - (tecla.KeyA ? 1 : 0);
    if (m.dirigindo){ const frente = giraZ(m.chassi.rotation()), v = m.chassi.linvel(), vf = v.x * frente.x + v.z * frente.z; m.comando.acel = a > 0 ? 1 : (a < 0 && vf < .5 ? -.5 : 0); m.comando.freio = (a < 0 && vf > .5) || tecla.Space ? 1 : 0; m.comando.volante = -l; camYaw += volta(Math.atan2(frente.x, frente.z) - camYaw) * Math.min(1, dtR * 2.5); }
    else { const vel = tecla.ShiftLeft || tecla.ShiftRight ? 3.6 : 1.5, mx = fx * a - fz * l, mz = fz * a + fx * l, mm = Math.hypot(mx, mz); m.jogador.alvo = mm ? V(mx / mm * vel, 0, mz / mm * vel) : V(0, 0, 0); if (mm) m.jogador.rumo = Math.atan2(mx, mz); }
    let passos = 0; while (acum >= DT && passos < 4){ m.passo(); acum -= DT; passos++; } if (passos === 4) acum = 0;
    for (const [p, g] of bonecos){ g.visible = !(p.jogador && m.dirigindo); poe(g, p.body); }
    poe(lix, m.lixeira); poe(cone, m.cone); poe(carro, m.chassi); carro.position.y += .0;
    m.rodas.forEach(([x, z], i) => { const len = m.carro.wheelSuspensionLength(i) ?? .3; v3.set(x, -.16 - len, z).applyQuaternion(carro.quaternion).add(carro.position); rodasM[i].position.copy(v3); qe.setFromEuler(eu.set(m.carro.wheelRotation(i) || 0, m.carro.wheelSteering(i) || 0, 0, 'YXZ')); rodasM[i].quaternion.copy(carro.quaternion).multiply(qe); });
    const alvo = m.dirigindo ? m.chassi.translation() : m.jogador.body.translation(), dist = m.dirigindo ? 8 : 4.6; cam.position.set(alvo.x - fx * dist, alvo.y + (m.dirigindo ? 3 : 1.9), alvo.z - fz * dist); cam.lookAt(alvo.x, alvo.y + .6, alvo.z);
    for (const [p, d] of rotulo){ const t = p.body.translation(); v3.set(t.x, t.y + 1.25, t.z).project(cam); const vis = v3.z < 1 && p.falaT > 0; d.style.display = vis ? 'block' : 'none'; if (vis){ d.textContent = p.fala; d.style.left = ((v3.x * .5 + .5) * innerWidth) + 'px'; d.style.top = ((-v3.y * .5 + .5) * innerHeight) + 'px'; } }
    if (avisoT > 0) avisoT -= dtR; const pj = m.jogador, perto = m.dirigindo ? null : m.perto();
    ui.querySelector('#estado').textContent = (m.dirigindo ? `No carro · ${m.kmh().toFixed(0)} km/h · mola dianteira ${(100 * (.3 - (m.carro.wheelSuspensionLength(0) ?? .3))).toFixed(1)} cm comprimida` : `A pé · ${pj.estado === 'de_pe' ? 'em pé' : pj.estado === 'caido' ? 'no chão' : 'levantando'} · ${Math.hypot(pj.body.linvel().x, pj.body.linvel().z).toFixed(1)} m/s`) + (perto ? ` · E para falar com ${perto.nome}` : '') + (avisoT > 0 ? ' · ' + aviso : '');
    renderer.render(scene, cam); requestAnimationFrame(quadro);
  }
  requestAnimationFrame(quadro);
  window.__fisica = { get mundo(){ return m; }, testes };
}
