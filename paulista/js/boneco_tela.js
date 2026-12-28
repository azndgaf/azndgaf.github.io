// A parte que desenha o esqueleto físico (js/boneco.js): o avatar de verdade por cima das 15 peças, cada osso copiando a rotação da peça correspondente.
// Etapa 1 do recado CD: boneco solto (sem músculos), para conferir que o esqueleto está certo, cai como gente e não explode.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { glb } from './assets.js?v=67';
import initJolt from 'jolt-physics';
import { Mundo, testes, PECAS, AJUSTE, qMul, qInv, qGira } from './boneco.js?v=67';

const DIR = 'assets/pessoas/';
// qual osso do avatar acompanha cada peça física
const OSSO = { bacia: 'Bip01_Pelvis', abdomen: 'Bip01_Spine', torax: 'Bip01_Spine2', cabeca: 'Bip01_Head', bracoE: 'Bip01_L_UpperArm', antebracoE: 'Bip01_L_Forearm', maoE: 'Bip01_L_Hand', bracoD: 'Bip01_R_UpperArm', antebracoD: 'Bip01_R_Forearm', maoD: 'Bip01_R_Hand',
  coxaE: 'Bip01_L_Thigh', pernaE: 'Bip01_L_Calf', peE: 'Bip01_L_Foot', coxaD: 'Bip01_R_Thigh', pernaD: 'Bip01_R_Calf', peD: 'Bip01_R_Foot' };
const ELENCO = [{ avatar: 'Male_Adult_08', esq: 'homem', kg: 76, nome: 'homem de 76 kg' }, { avatar: 'Female_Adult_01', esq: 'mulher', kg: 58, nome: 'mulher de 58 kg' }, { avatar: 'Male_Adult_13', esq: 'homem', kg: 96, nome: 'homem de 96 kg' }];

export async function abreBoneco(canvas, ui){
  const diz = (t) => { ui.querySelector('#estado').textContent = t; }; diz('Carregando o motor de física (Jolt) e os avatares…');
  const [Jolt, ESQ] = await Promise.all([initJolt(), fetch('data/esqueleto.json').then((r) => r.json())]);
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true }); renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.outputColorSpace = THREE.SRGBColorSpace;
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0xa9bccd); scene.fog = new THREE.Fog(0xa9bccd, 18, 60);
  const cam = new THREE.PerspectiveCamera(50, 1, .05, 200); scene.add(new THREE.HemisphereLight(0xe6eef6, 0x55524c, 1.25)); const sol = new THREE.DirectionalLight(0xfff0dc, 1.7); sol.position.set(5, 9, 6); scene.add(sol);
  const chao = new THREE.Mesh(new THREE.PlaneGeometry(80, 80).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: 0x6f7378, roughness: .92 })); scene.add(chao);
  const grade = new THREE.GridHelper(80, 80, 0x4a4e54, 0x5d6167); grade.position.y = .002; scene.add(grade);
  // avatares: um modelo por pessoa do elenco, com as texturas de corpo, rosto e cabelo
  const gl = new GLTFLoader(), tl = new THREE.TextureLoader(), T = (n) => new Promise((ok) => tl.load(DIR + n, (t) => { t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; ok(t); }, undefined, () => ok(null)));
  const lista = await (await fetch(DIR + 'pessoas.json')).json(), cabelo = (n) => (lista.avatares.find((x) => x.nome === n) || {}).cabelo_a_parte;
  const modelos = await Promise.all(ELENCO.map(async (e) => { const [g, corpo, rosto, opa] = await Promise.all([glb(gl, DIR + e.avatar + '.glb'), T(e.avatar + '_body.webp'), T(e.avatar + '_head.webp'), cabelo(e.avatar) ? T(e.avatar + '_opacity.webp') : null]);
    const mats = { body: new THREE.MeshStandardMaterial({ map: corpo, roughness: .7 }), head: new THREE.MeshStandardMaterial({ map: rosto, roughness: .55 }), opacity: new THREE.MeshStandardMaterial({ map: opa, alphaTest: .45, side: THREE.DoubleSide, roughness: .6 }) };
    g.scene.traverse((o) => { if (!o.isSkinnedMesh) return; const k = /head/i.test(o.material.name) ? 'head' : /opacity/i.test(o.material.name) ? 'opacity' : 'body'; if (k === 'opacity' && !opa){ o.visible = false; return; } o.material = mats[k]; o.frustumCulled = false; });
    return g.scene; }));
  let m = null, bonecos = [], verPecas = false, escolhido = 0, pausa = false, lento = false;
  const matPeca = new THREE.MeshStandardMaterial({ color: 0x3aa0ff, transparent: true, opacity: .45, roughness: .6, depthWrite: false }), matSel = new THREE.MeshStandardMaterial({ color: 0xffb020, transparent: true, opacity: .5, roughness: .6, depthWrite: false });
  const v3 = new THREE.Vector3(), q4 = new THREE.Quaternion(), qa = new THREE.Quaternion();
  // liga um avatar a um boneco físico: guarda, para cada osso mapeado, a diferença entre a rotação da peça e a do osso na pose de descanso
  function veste(b, cena, yaw){
    cena.rotation.set(0, 0, 0); cena.position.set(0, 0, 0); cena.updateMatrixWorld(true); scene.add(cena);
    const ossos = {}; cena.traverse((o) => { if (o.isBone) ossos[o.name] = o; });
    const liga = []; for (const p of b.pecas){ const o = ossos[OSSO[p.nome]]; if (!o) continue; o.getWorldQuaternion(q4); const qy = [0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)], w0 = qMul(qy, [q4.x, q4.y, q4.z, q4.w]);       // o osso na pose de descanso, já virado para onde o boneco nasceu
      liga.push({ p, o, dif: qMul(qInv(p.q0), w0) }); }
    // a bacia também leva a posição: onde fica a junta da bacia (osso Pelvis) em relação ao centro da peça, no referencial da peça
    const bac = b.porNome.bacia, ob = ossos[OSSO.bacia], jm = b.juntaNoMundo('Pelvis'), local = qGira(qInv(bac.q0), [jm[0] - bac.pos0[0], jm[1] - bac.pos0[1], jm[2] - bac.pos0[2]]);
    // ordem de pai para filho, para a rotação do pai já estar pronta quando o filho for calculado
    const prof = (o) => { let n = 0; while (o.parent){ n++; o = o.parent; } return n; }; liga.sort((x, y) => prof(x.o) - prof(y.o));
    const formas = b.pecas.map((p) => { const d = p.dim, g = d.tipo === 'capsula' ? new THREE.CapsuleGeometry(d.raio, d.meia * 2, 6, 12) : d.tipo === 'esfera' ? new THREE.SphereGeometry(d.raio, 16, 12) : new THREE.BoxGeometry(d.meio[0] * 2, d.meio[1] * 2, d.meio[2] * 2); const me = new THREE.Mesh(g, matPeca); me.visible = false; scene.add(me); return me; });
    return { b, cena, liga, local, ob, formas };
  }
  function segue(x){
    const { b, liga, local, ob } = x;
    for (const l of liga){ const r = l.p.body.GetRotation(), w = qMul([r.GetX(), r.GetY(), r.GetZ(), r.GetW()], l.dif); l.o.parent.getWorldQuaternion(qa); q4.set(w[0], w[1], w[2], w[3]); l.o.quaternion.copy(qa.invert().multiply(q4)); l.o.updateWorldMatrix(false, false);
      if (l.o === ob){ const t = l.p.body.GetPosition(), rq = [r.GetX(), r.GetY(), r.GetZ(), r.GetW()], d = qGira(rq, local); v3.set(t.GetX() + d[0], t.GetY() + d[1], t.GetZ() + d[2]); ob.parent.worldToLocal(v3); ob.position.copy(v3); ob.updateWorldMatrix(false, false); } }
    x.cena.updateMatrixWorld(true);
    x.formas.forEach((me, i) => { me.visible = verPecas; if (!verPecas) return; const p = b.pecas[i], t = p.body.GetPosition(), r = p.body.GetRotation(); me.position.set(t.GetX(), t.GetY(), t.GetZ()); me.quaternion.set(r.GetX(), r.GetY(), r.GetZ(), r.GetW()); me.material = bonecos[escolhido] === x ? matSel : matPeca; });
  }
  const soltos = [];
  function monta(){
    for (const x of bonecos){ scene.remove(x.cena); x.formas.forEach((f) => scene.remove(f)); } for (const s of soltos) scene.remove(s.me); soltos.length = 0; bonecos = []; if (m) m.destroi();
    m = new Mundo(Jolt); ELENCO.forEach((e, i) => { const yaw = (i - 1) * -.25, em = [(i - 1) * 1.15, .01, 0], b = m.boneco(ESQ[e.esq], e.kg, em, yaw); b.rotulo = e.nome; bonecos.push(veste(b, modelos[i], yaw)); });
    for (const x of bonecos) segue(x);
  }
  monta();
  const tecla = {}; let yawC = .5, altC = .28, distC = 5.2, saida = ui.querySelector('#saida');
  const empurra = (forca) => { const x = bonecos[escolhido]; if (!x) return; const fx = -Math.sin(yawC), fz = -Math.cos(yawC); x.b.empurra('torax', [fx * forca, 0, fz * forca]); };
  addEventListener('keydown', (e) => { tecla[e.code] = true; if (e.repeat) return;
    if (/^Digit[1-3]$/.test(e.code)) escolhido = +e.code[5] - 1;
    else if (e.code === 'KeyE') empurra(25);                     // esbarrão: 25 N·s no peito, vindo de onde a câmera olha
    else if (e.code === 'KeyQ') empurra(90);                     // tranco forte: 90 N·s
    else if (e.code === 'KeyJ'){ const x = bonecos[escolhido]; if (x) x.b.empurra('pernaE', [-Math.sin(yawC) * 30, 0, -Math.cos(yawC) * 30]); }       // rasteira: 30 N·s numa perna
    else if (e.code === 'KeyC'){ const x = bonecos[escolhido]; if (x){ const t = x.b.porNome.torax.body.GetPosition(), meio = [.2, .2, .2], body = m.caixaSolta([t.GetX(), t.GetY() + 2.2, t.GetZ()], meio, 20), me = new THREE.Mesh(new THREE.BoxGeometry(.4, .4, .4), new THREE.MeshStandardMaterial({ color: 0x8a5a2b, roughness: .8 })); scene.add(me); soltos.push({ body, me }); } }
    else if (e.code === 'KeyP'){ const i = bonecos.length % ELENCO.length, e2 = ELENCO[i], b = m.boneco(ESQ[e2.esq], e2.kg, [(Math.random() - .5) * .4, 1.7, (Math.random() - .5) * .4], Math.random() * 6); b.rotulo = e2.nome; diz('Mais um boneco na pilha: só as peças (os três avatares já estão em uso).'); bonecos.push({ b, cena: new THREE.Group(), liga: [], local: [0, 0, 0], ob: null, formas: b.pecas.map((p) => { const d = p.dim, g = d.tipo === 'capsula' ? new THREE.CapsuleGeometry(d.raio, d.meia * 2, 6, 12) : d.tipo === 'esfera' ? new THREE.SphereGeometry(d.raio, 16, 12) : new THREE.BoxGeometry(d.meio[0] * 2, d.meio[1] * 2, d.meio[2] * 2); const me = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: [0xc98a6b, 0x6b8fc9, 0x7fb07a][i], roughness: .7 })); scene.add(me); return me; }), soPecas: true }); }
    else if (e.code === 'KeyB') verPecas = !verPecas;
    else if (e.code === 'KeyR') monta();
    else if (e.code === 'KeyL') lento = !lento;
    else if (e.code === 'Space'){ pausa = !pausa; e.preventDefault(); }
    else if (e.code === 'KeyT'){ pausa = true; saida.textContent = 'Rodando os testes (leva de 20 a 60 s)…'; setTimeout(() => { const r = testes(Jolt, ESQ, { rapido: !e.shiftKey }); saida.textContent = r.map((x) => (x.ok ? 'PASSOU  ' : 'FALHOU  ') + x.nome + '\n        ' + Object.entries(x).filter(([k]) => k !== 'nome' && k !== 'ok').map(([k, v]) => k + ' ' + (typeof v === 'object' ? JSON.stringify(v) : v)).join(' · ')).join('\n'); window.__resultado = r; pausa = false; }, 40); }
    if (/^Arrow/.test(e.code)) e.preventDefault(); });
  addEventListener('keyup', (e) => { tecla[e.code] = false; });
  let arrasto = null; canvas.addEventListener('pointerdown', (e) => { arrasto = [e.clientX, e.clientY]; }); addEventListener('pointerup', () => { arrasto = null; });
  addEventListener('pointermove', (e) => { if (!arrasto) return; yawC -= (e.clientX - arrasto[0]) * .006; altC = Math.max(.03, Math.min(1.3, altC + (e.clientY - arrasto[1]) * .005)); arrasto = [e.clientX, e.clientY]; });
  canvas.addEventListener('wheel', (e) => { distC = Math.max(1.6, Math.min(16, distC * (e.deltaY > 0 ? 1.1 : .9))); e.preventDefault(); }, { passive: false });
  const tam = () => { renderer.setSize(innerWidth, innerHeight, false); cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); }; addEventListener('resize', tam); tam();
  const alvo = new THREE.Vector3(0, .9, 0); let acum = 0, antes = performance.now(), msFis = 0;
  function desenha(){
    for (const x of bonecos){ if (x.soPecas) x.formas.forEach((me, i) => { const p = x.b.pecas[i], t = p.body.GetPosition(), r = p.body.GetRotation(); me.position.set(t.GetX(), t.GetY(), t.GetZ()); me.quaternion.set(r.GetX(), r.GetY(), r.GetZ(), r.GetW()); }); else segue(x); }
    for (const s of soltos){ const t = s.body.GetPosition(), r = s.body.GetRotation(); s.me.position.set(t.GetX(), t.GetY(), t.GetZ()); s.me.quaternion.set(r.GetX(), r.GetY(), r.GetZ(), r.GetW()); }
    const x = bonecos[escolhido]; if (x){ const t = x.b.porNome.bacia.body.GetPosition(); alvo.lerp(v3.set(t.GetX(), Math.max(.45, t.GetY()), t.GetZ()), .12); }
    cam.position.set(alvo.x + Math.sin(yawC) * Math.cos(altC) * distC, alvo.y + Math.sin(altC) * distC, alvo.z + Math.cos(yawC) * Math.cos(altC) * distC); cam.lookAt(alvo);
    renderer.render(scene, cam);
  }
  function quadro(agora){
    const dt = Math.min(.1, (agora - antes) / 1000); antes = agora;
    if (tecla.ArrowLeft) yawC += dt * 1.6; if (tecla.ArrowRight) yawC -= dt * 1.6; if (tecla.ArrowUp) altC = Math.min(1.3, altC + dt); if (tecla.ArrowDown) altC = Math.max(.03, altC - dt);
    if (!pausa){ acum += dt * (lento ? .2 : 1); let n = 0; const t0 = performance.now(); while (acum >= m.DT && n < 6){ m.passo(1); acum -= m.DT; n++; } if (n === 6) acum = 0; if (n) msFis += ((performance.now() - t0) / n - msFis) * .1; }
    desenha();
    const sel = bonecos[escolhido], e = sel ? sel.b.estado() : null, x = sel ? sel.b.excesso() : null;
    diz(`${sel ? sel.b.rotulo : ''} · ${e ? (e.v < .02 ? 'parado' : 'peça mais rápida a ' + e.v.toFixed(1) + ' m/s') : ''} · junta mais forçada: ${x && x.graus > .05 ? x.junta + ' ' + x.graus.toFixed(1) + '° além do limite' : 'todas dentro do limite'} · física ${msFis.toFixed(2)} ms por passo, ${bonecos.length} bonecos${pausa ? ' · PAUSADO' : ''}${lento ? ' · câmera lenta' : ''}`);
    requestAnimationFrame(quadro);
  }
  requestAnimationFrame(quadro);
  window.__boneco = { get mundo(){ return m; }, bonecos: () => bonecos, passo(n){ m.passo(n); }, desenha, empurra, olha(y, a, d){ yawC = y; altC = a; distC = d; }, escolhe(i){ escolhido = i; }, pecas(v){ verPecas = v; }, pausa(v){ pausa = v; }, testes: (rapido = true) => testes(Jolt, ESQ, { rapido }), AJUSTE };
}
