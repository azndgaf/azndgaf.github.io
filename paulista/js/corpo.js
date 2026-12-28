// O corpo do jogador (recado EG 1): o mesmo boneco completo da rua, com esqueleto próprio. Parado, caminhada, trote e corrida se misturam pela velocidade, com os pés no mesmo compasso,
// e o ciclo avança pelos metros andados (o pé não desliza). O corpo vira para onde anda. Os números de cada animação ficam em data/corpo.json.
import { THREE, std } from './shared.js?v=62';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { glb } from './assets.js?v=62';
const DIR = 'assets/pessoas/', volta = (a) => a - Math.round(a / (2 * Math.PI)) * 2 * Math.PI;
export async function fazCorpo(scene, quem){
  const ficha = (await (await fetch('data/corpo.json')).json())[quem], lista = (await (await fetch(DIR + 'pessoas.json')).json()).avatares, info = lista.find((a) => a.nome === ficha.avatar), gl = new GLTFLoader(), tl = new THREE.TextureLoader();
  const T = (n) => new Promise((ok) => tl.load(DIR + n, (t) => { t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; ok(t); }, undefined, () => ok(null)));
  const nomes = [ficha.parado, ...ficha.passos.map((p) => p.clipe)];
  const [modelo, corpo, rosto, cabelo, ...clipes] = await Promise.all([glb(gl, DIR + ficha.avatar + '.glb'), T(ficha.avatar + '_body.webp'), T(ficha.avatar + '_head.webp'), info && info.cabelo_a_parte ? T(ficha.avatar + '_opacity.webp') : null, ...nomes.map((n) => glb(gl, DIR + 'anim_' + n + '.glb'))]);
  const mats = { body: std({ map: corpo, roughness: .66 }), head: std({ map: rosto, roughness: .52 }), opacity: std({ map: cabelo, alphaTest: .45, side: THREE.DoubleSide, roughness: .6 }) }, malhas = {}, rig = modelo.scene;
  rig.traverse((o) => { if (!o.isSkinnedMesh) return; const k = /head/i.test(o.material.name) ? 'head' : /opacity/i.test(o.material.name) ? 'opacity' : 'body'; if (k === 'opacity' && !cabelo){ o.visible = false; return; } o.material = mats[k]; o.frustumCulled = false; o.userData.part = 'jogador'; malhas[k] = o; });
  // sombra de contato: mancha macia embaixo do corpo
  const cv = document.createElement('canvas'); cv.width = cv.height = 64; { const g = cv.getContext('2d'), r = g.createRadialGradient(32, 32, 2, 32, 32, 31); r.addColorStop(0, 'rgba(0,0,0,.55)'); r.addColorStop(.5, 'rgba(0,0,0,.25)'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); }
  const mancha = new THREE.Mesh(new THREE.PlaneGeometry(.95, .8).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 })); mancha.layers.set(1); mancha.renderOrder = 20; scene.add(mancha);
  rig.visible = mancha.visible = false; scene.add(rig);
  const mixer = new THREE.AnimationMixer(rig), acoes = clipes.map((g) => { const c = g.animations[0]; c.tracks = c.tracks.filter((t) => t.name.endsWith('.quaternion') || /^Bip01(_Pelvis)?\.position$/.test(t.name)); for (const t of c.tracks) if (t.name.endsWith('.position')){ const v = t.values, x0 = v[0], z0 = v[2]; for (let i = 0; i < v.length; i += 3){ v[i] = x0; v[i + 2] = z0; } } const a = mixer.clipAction(c); a.play(); a.setEffectiveWeight(0); return a; });
  const cabeca = (v) => { if (malhas.head) malhas.head.visible = v; if (malhas.opacity) malhas.opacity.visible = v; };
  const passos = ficha.passos, est = { fase: 0, tParado: 0, v: 0, rumo: 0, giro: 0, inclina: 0, y: null, pesos: [1, 0, 0, 0, 0] };
  // pesos: quanto de cada animação nesta velocidade (0 = parado). Entre duas vizinhas a mistura é linear
  function pesa(v){ const w = est.pesos.fill(0), V = passos.map((p) => p.v); if (v < V[0]){ const k = Math.min(1, v / (V[0] * .55)); w[0] = 1 - k; w[1] = k; return w; } for (let i = 0; i < V.length - 1; i++) if (v < V[i + 1]){ const k = (v - V[i]) / (V[i + 1] - V[i]); w[i + 1] = 1 - k; w[i + 2] = k; return w; } w[V.length] = 1; return w; }
  return { ficha, rig, malhas, est, get visivel(){ return rig.visible; }, mostra(on, primeira){ rig.visible = mancha.visible = !!on; est.primeira = !!primeira; cabeca(!primeira); },
    // na primeira pessoa a cabeça some só para a câmera: no reflexo do chão molhado ela está lá
    reflexo(dentro){ if (rig.visible && est.primeira) cabeca(dentro); },
    osso(n){ return rig.getObjectByName(n); },
    // x, y, z: chão embaixo do jogador; vx, vz: velocidade; olhar: para onde ele olha (usado parado, quando encara alguém); encara: vira o corpo para o olhar
    // primeira pessoa: o tronco segue o olhar, as pernas viram até 60 graus para o lado do passo, e andar de costas roda a passada ao contrário
    passo(dt, x, y, z, vx, vz, encara, olhar, primeira){
      const v = Math.hypot(vx, vz); est.v += (v - est.v) * Math.min(1, dt * 12); if (est.y === null || Math.abs(y - est.y) > 1.2) est.y = y; est.y += (y - est.y) * Math.min(1, dt * 14);
      let alvo = v > .25 ? Math.atan2(vx, vz) : encara ? olhar + Math.PI : est.rumo, sent = 1; if (primeira){ const fr = olhar + Math.PI; if (v > .25){ let df = volta(Math.atan2(vx, vz) - fr); if (Math.abs(df) > 1.75){ sent = -1; df = volta(df + Math.PI); } alvo = fr + Math.max(-1.05, Math.min(1.05, df * .7)); } else { const df = volta(est.rumo - fr); alvo = Math.abs(df) > .85 || est.vira ? fr : est.rumo; est.vira = Math.abs(volta(est.rumo - fr)) > .08 && (est.vira || Math.abs(df) > .85); } } const g = volta(alvo - est.rumo), taxa = Math.max(-9, Math.min(9, g * 11)); est.rumo = volta(est.rumo + (Math.abs(taxa * dt) > Math.abs(g) ? g : taxa * dt)); est.giro += (taxa - est.giro) * Math.min(1, dt * 8);
      const w = pesa(est.v), vb = passos.reduce((s, p, i) => s + w[i + 1] * p.dur * p.v, 0) + w[0] * passos[0].dur * passos[0].v; est.fase = (((est.fase + sent * v * dt / vb) % 1) + 1) % 1; est.tParado += dt;
      acoes.forEach((a, i) => { a.setEffectiveWeight(w[i]); if (w[i] > 0) a.time = i ? ((est.fase + passos[i - 1].ini) % 1) * a.getClip().duration : est.tParado % a.getClip().duration; }); mixer.update(0);
      est.inclina += (Math.max(-.16, Math.min(.16, est.giro * est.v * -.006)) - est.inclina) * Math.min(1, dt * 7);      // deita um pouco para dentro da curva quando corre
      const rec = primeira ? .17 + .05 * Math.min(1, est.v / 5) : 0, ol = olhar + Math.PI; rig.position.set(x - Math.sin(ol) * rec, est.y, z - Math.cos(ol) * rec); rig.rotation.set(0, est.rumo, 0); rig.rotateZ(est.inclina); mancha.position.set(x, y + .1, z); mancha.rotation.y = est.rumo; },
  };
}
