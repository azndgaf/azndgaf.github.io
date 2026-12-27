// Pedestres: avatares com esqueleto do Microsoft Rocketbox (MIT, ver CREDITOS.md) com animação de caminhada e de espera.
// Cada grupo (avatar + animação) tem um esqueleto animado só, desenhado uma vez para todos os pedestres do grupo.
import { THREE, U, std, groundH } from './shared.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';

const DIR = 'assets/pessoas/';
const AVATARS = [['Female_Adult_01', 'f'], ['Male_Adult_12', 'm'], ['Female_Adult_09', 'f'], ['Male_Adult_03', 'm'], ['Female_Adult_15', 'f'], ['Male_Adult_08', 'm'], ['Female_Adult_04', 'f'], ['Male_Adult_04', 'm']];
const SEM_CABELO_A_PARTE = ['Male_Adult_12'];      // este avatar não tem a malha separada de cabelo e cílios
const CLIPS = { m: ['m_walk_neutral_01', 'm_walk_cool_01', 'm_idle_neutral_01'], f: ['f_walk_neutral_01', 'f_walk_fast_01', 'f_idle_neutral_01'] };

export async function makePeople(scene, peds){
  const gl = new GLTFLoader(), tl = new THREE.TextureLoader();
  const T = (name, srgb) => new Promise((res) => tl.load(DIR + name, (t) => { t.flipY = false; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData.foto = true; res(t); }, undefined, () => res(null)));
  const clipNames = [...new Set([...CLIPS.m, ...CLIPS.f])];
  const [models, clips] = await Promise.all([
    Promise.all(AVATARS.map(([n]) => gl.loadAsync(DIR + n + '.glb'))),
    Promise.all(clipNames.map((n) => gl.loadAsync(DIR + 'anim_' + n + '.glb').then((g) => {
      const c = g.animations[0];
      // só rotações (os ossos de cada avatar têm comprimentos próprios) e a altura da bacia; nada de deslocamento no chão
      c.tracks = c.tracks.filter((t) => t.name.endsWith('.quaternion') || /^Bip01(_Pelvis)?\.position$/.test(t.name));
      for (const t of c.tracks) if (t.name.endsWith('.position')){ const v = t.values, x0 = v[0], z0 = v[2]; for (let i = 0; i < v.length; i += 3){ v[i] = x0; v[i + 2] = z0; } }
      return c;
    }))),
  ]);
  const clipBy = Object.fromEntries(clipNames.map((n, i) => [n, clips[i]]));
  const groups = [];
  for (let a = 0; a < AVATARS.length; a++){
    const [name, sex] = AVATARS[a];
    const [body, bodyN, head, headN, opa] = await Promise.all([T(name + '_body.jpg', true), T(name + '_body_n.jpg'), T(name + '_head.jpg', true), T(name + '_head_n.jpg'), SEM_CABELO_A_PARTE.includes(name) ? null : T(name + '_opacity.png', true)]);
    const mats = {
      body: std({ map: body, normalMap: bodyN, roughness: .62 }), head: std({ map: head, normalMap: headN, roughness: .5 }),
      opacity: std({ map: opa, alphaTest: .45, side: THREE.DoubleSide, roughness: .6 }),
    };
    CLIPS[sex].forEach((cn, k) => {
      const rig = SkeletonUtils.clone(models[a].scene), mixer = new THREE.AnimationMixer(rig), act = mixer.clipAction(clipBy[cn]); act.play();
      const meshes = [];
      rig.traverse((o) => { if (!o.isSkinnedMesh) return; const key = /head/i.test(o.material.name) ? 'head' : /opacity/i.test(o.material.name) ? 'opacity' : 'body'; if (key === 'opacity' && !opa){ o.visible = false; return; }
        o.material = mats[key]; o.frustumCulled = false; o.userData.part = 'pedestres';
        // truque de instância: a mesma malha com esqueleto é desenhada várias vezes, uma por pedestre do grupo
        o.isInstancedMesh = true; o.instanceMatrix = new THREE.InstancedBufferAttribute(new Float32Array(16 * 24), 16); o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); o.instanceColor = null; o.count = 0; meshes.push(o); });
      scene.add(rig);
      groups.push({ rig, mixer, meshes, clip: clipBy[cn], idle: /idle/.test(cn), speed: 0, n: 0, avatar: a, phase: Math.random() * 3 });
    });
  }
  // velocidade natural de cada caminhada: quanto o pé anda para trás enquanto está no chão (assim o pé não desliza)
  const foot = new THREE.Vector3();
  for (const g of groups){
    if (g.idle) continue; const d = g.clip.duration, bone = g.rig.getObjectByName('Bip01_L_Foot'); let lo = 1e9, hi = -1e9, fwd = 'z';
    const xs = [], zs = [];
    for (let i = 0; i < 40; i++){ g.mixer.setTime(d * i / 40); g.rig.updateMatrixWorld(true); bone.getWorldPosition(foot); xs.push(foot.x); zs.push(foot.z); }
    const rx = Math.max(...xs) - Math.min(...xs), rz = Math.max(...zs) - Math.min(...zs); g.fwdAxis = rz >= rx ? 'z' : 'x'; g.speed = Math.max(rx, rz) / (d * .62);
    g.mixer.setTime(0);
  }
  // distribui os pedestres: quem está parado no ponto de ônibus usa a espera; os outros, uma das três caminhadas do seu avatar
  const assign = peds.map((p, i) => { const a = i % AVATARS.length, own = groups.filter((g) => g.avatar === a); const g = p.v === 0 ? own.find((x) => x.idle) : own.filter((x) => !x.idle)[Math.floor(i / AVATARS.length) % 2]; if (!g.idle) p.v = g.speed * (0.96 + (i % 5) * .02); return g; });
  for (const g of groups){ g.rig.updateMatrixWorld(true); for (const m of g.meshes) m.userData.inv = m.matrixWorld.clone().invert(); }
  const L = new THREE.Matrix4();
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), pos = new THREE.Vector3(), sc = new THREE.Vector3();
  return {
    groups,
    update(dt){
      for (const g of groups){ g.mixer.update(dt); g.n = 0; }
      peds.forEach((p, i) => {
        const g = assign[i]; if (g.n >= 24) return;
        const face = g.idle ? (p.z > 0 ? Math.PI : 0) : (p.dir > 0 ? Math.PI / 2 : -Math.PI / 2);      // parado olha para a rua; andando, para onde vai
        q.setFromAxisAngle(up, face); M.compose(pos.set(p.x, groundH(p.x, p.z), p.z), q, sc.set(p.sc, p.sc, p.sc));
        // a malha do avatar tem a própria orientação (altura no eixo z); a posição do pedestre é convertida para esse espaço
        for (const m of g.meshes){ L.multiplyMatrices(m.userData.inv, M).multiply(m.matrixWorld); L.toArray(m.instanceMatrix.array, g.n * 16); } g.n++;
      });
      for (const g of groups) for (const m of g.meshes){ m.count = g.n; m.instanceMatrix.needsUpdate = true; }
    },
  };
}
