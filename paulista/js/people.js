// Pedestres: avatares com esqueleto do Microsoft Rocketbox (MIT, ver CREDITOS.md) com animação de caminhada e de espera.
// Cada grupo (avatar + animação) tem um esqueleto animado só, desenhado uma vez para todos os pedestres do grupo.
import { THREE, U, std, groundH, LAMP, LEDG, FOGU, ENVU } from './shared.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';

const DIR = 'assets/pessoas/';
const PERTO = 34, PERTO2 = PERTO * PERTO, LONGE2 = 300 * 300;   // até 34 m: avatar com esqueleto; daí até 300 m: figura plana (impostor) com o retrato do mesmo avatar
const CARREGADOS = 16;            // quantos avatares diferentes ficam na memória por vez (cada um ocupa cerca de 13 MB de textura)
// peso de cada tipo no sorteio dos avatares da sessão (estimado; a mistura por dia e hora virá de um JSON)
const PESO = { adulto: 1, 'negócios': 1.1, obra: .5, 'saúde': .55, esporte: .6, entrega: 1.5, 'segurança': .9, festa: .4, cozinha: .5, jardinagem: .4, oficina: .4 };
const CLIPS = { m: ['m_walk_neutral_01', 'm_walk_cool_01', 'm_idle_neutral_01'], f: ['f_walk_neutral_01', 'f_walk_fast_01', 'f_idle_neutral_01'] };

export async function makePeople(scene, peds){
  const gl = new GLTFLoader(), tl = new THREE.TextureLoader();
  // sorteio dos avatares desta sessão entre todos os convertidos (pessoas.json), metade homens e metade mulheres quando dá
  const todos = (await (await fetch(DIR + 'pessoas.json')).json()).avatares, rnd = window.__STILL__ ? ((s) => () => (s = (s * 16807) % 2147483647) / 2147483647)(12345) : Math.random;
  const sorteia = (lista, n) => { const fora = [], resto = lista.slice(); while (fora.length < n && resto.length){ const tot = resto.reduce((a, x) => a + (PESO[x.tipo] || .5), 0); let r = rnd() * tot, k = 0; while (k < resto.length - 1 && (r -= (PESO[resto[k].tipo] || .5)) > 0) k++; fora.push(resto.splice(k, 1)[0]); } return fora; };
  const escolhidos = [...sorteia(todos.filter((x) => x.sexo === 'f'), CARREGADOS / 2), ...sorteia(todos.filter((x) => x.sexo === 'm'), CARREGADOS / 2)];
  const AVATARS = []; for (let i = 0; i < escolhidos.length / 2; i++){ AVATARS.push(escolhidos[i], escolhidos[i + escolhidos.length / 2]); }      // alterna mulher e homem
  const T = (name, srgb) => new Promise((res) => tl.load(DIR + name, (t) => { t.flipY = false; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData.foto = true; res(t); }, undefined, () => res(null)));
  const clipNames = [...new Set([...CLIPS.m, ...CLIPS.f])];
  const [models, clips] = await Promise.all([
    Promise.all(AVATARS.map((x) => gl.loadAsync(DIR + x.nome + '.glb'))),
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
    const name = AVATARS[a].nome, sex = AVATARS[a].sexo;
    const [body, head, opa] = await Promise.all([T(name + '_body.jpg', true), T(name + '_head.jpg', true), AVATARS[a].cabelo_a_parte ? T(name + '_opacity.png', true) : null]);
    const mats = {
      body: std({ map: body, roughness: .66 }), head: std({ map: head, roughness: .52 }),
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
  // quem está lado a lado na calçada nunca recebe o mesmo avatar: a ordem ao longo de cada calçada decide o avatar, em rodízio
  const ordem = peds.map((p, i) => i).sort((a, b) => (Math.sign(peds[a].z) - Math.sign(peds[b].z)) || (peds[a].x - peds[b].x)), avatarDe = new Array(peds.length);
  ordem.forEach((i, k) => { avatarDe[i] = (k * 3) % AVATARS.length; });      // passo 3 em 8: os dois vizinhos de cada lado são sempre diferentes
  const assign = peds.map((p, i) => { const a = avatarDe[i], own = groups.filter((g) => g.avatar === a); const g = p.v === 0 ? own.find((x) => x.idle) : own.filter((x) => !x.idle)[i % 2]; if (!g.idle) p.v = g.speed * (0.96 + (i % 5) * .02); return g; });
  for (const g of groups){ g.rig.updateMatrixWorld(true); for (const m of g.meshes) m.userData.inv = m.matrixWorld.clone().invert(); }
  const L = new THREE.Matrix4();
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), pos = new THREE.Vector3(), sc = new THREE.Vector3();
  // ---------- figuras planas para quem está longe: um retrato de cada avatar em 4 direções, todos numa textura só, 1 chamada de desenho
  const CW = 128, CH = 256, COLS = 8, linhas = Math.ceil(AVATARS.length * 4 / COLS), atlas = new THREE.WebGLRenderTarget(CW * COLS, CH * linhas, { depthBuffer: true });
  atlas.texture.colorSpace = THREE.SRGBColorSpace; atlas.texture.generateMipmaps = false; atlas.texture.minFilter = THREE.LinearFilter;
  const geoI = new THREE.PlaneGeometry(1, 2).translate(0, 1, 0), aCel = new THREE.InstancedBufferAttribute(new Float32Array(peds.length * 4), 4); geoI.setAttribute('aCel', aCel);   // x, z, célula, altura
  const posI = new THREE.InstancedBufferAttribute(new Float32Array(peds.length * 3), 3); geoI.setAttribute('aPos', posI);
  const matI = new THREE.ShaderMaterial({ uniforms: { tAtlas: { value: atlas.texture }, uGrade: { value: new THREE.Vector2(COLS, linhas) }, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, ...ENVU() },
    vertexShader: LAMP + LEDG + FOGU + `attribute vec4 aCel; attribute vec3 aPos; uniform vec2 uGrade; varying vec2 vUv; varying vec3 vL; varying float vF;
      void main(){ vec3 c = aPos; vec3 paraCam = cameraPosition - c; paraCam.y = 0.; paraCam = normalize(paraCam); vec3 lado = vec3(paraCam.z, 0., -paraCam.x);
        vec3 w = c + lado*position.x*aCel.w*.5 + vec3(0., position.y*aCel.w*.5, 0.);                        // sempre de frente para a câmera, em pé
        float col = mod(aCel.z, uGrade.x), lin = floor(aCel.z/uGrade.x); vUv = (vec2(col, uGrade.y - 1. - lin) + vec2(uv.x, uv.y))/uGrade;
        vec3 N = normalize(paraCam + vec3(0., .35, 0.)), meio = c + vec3(0., 1., 0.);
        vL = uAmb*mix(.62, .8, uDay) + sunLight(N)*.7*sunShadow(meio)*uDay + lampLight(meio, N)*.32 + parkLight(meio)*.5 + ledLight(meio, N);
        vF = fogAmt(length(cameraPosition - w)); gl_Position = projectionMatrix*viewMatrix*vec4(w, 1.); }`,
    fragmentShader: `uniform sampler2D tAtlas; uniform vec3 uFogColor; varying vec2 vUv; varying vec3 vL; varying float vF;
      void main(){ vec4 t = texture2D(tAtlas, vUv); if(t.a < .5) discard; gl_FragColor = vec4(mix(t.rgb*vL, uFogColor, vF), 1.); }` });
  const imp = new THREE.InstancedMesh(geoI, matI, peds.length); imp.frustumCulled = false; imp.count = 0; imp.userData.part = 'pedestres'; scene.add(imp);
  let assado = false;
  function assar(renderer){
    // cada avatar é desenhado sozinho, só com a cor das texturas (sem luz), de frente, de lado, de costas e do outro lado
    const cena = new THREE.Scene(), cam = new THREE.OrthographicCamera(-.5, .5, 2, 0, .1, 10), rtAntes = renderer.getRenderTarget(), corAntes = renderer.getClearColor(new THREE.Color()), aAntes = renderer.getClearAlpha(), auto = renderer.autoClear;
    renderer.setRenderTarget(atlas); renderer.setClearColor(0x000000, 0); renderer.autoClear = false; renderer.setScissorTest(true);
    renderer.setViewport(0, 0, atlas.width, atlas.height); renderer.setScissor(0, 0, atlas.width, atlas.height); renderer.clear();
    const I = new THREE.Matrix4();
    for (let a = 0; a < AVATARS.length; a++){
      const g = groups.find((x) => x.avatar === a && !x.idle), pai = g.rig.parent, guardados = [];
      g.mixer.setTime(g.clip.duration * .28); cena.add(g.rig); g.rig.updateMatrixWorld(true);
      for (const m of g.meshes){ guardados.push([m, m.material, m.count]); const mm = m.material; m.material = new THREE.MeshBasicMaterial({ map: mm.map, alphaTest: mm.alphaTest || 0, side: mm.side });
        L.multiplyMatrices(m.userData.inv, I).multiply(m.matrixWorld); L.toArray(m.instanceMatrix.array, 0); m.instanceMatrix.needsUpdate = true; m.count = 1; }
      for (let k = 0; k < 4; k++){ const ang = k * Math.PI / 2, cel = a * 4 + k, x = (cel % COLS) * CW, y = atlas.height - (Math.floor(cel / COLS) + 1) * CH;
        cam.position.set(Math.sin(ang) * 4, 0, Math.cos(ang) * 4); cam.lookAt(0, 0, 0); cam.position.y = 0; cam.up.set(0, 1, 0); cam.updateMatrixWorld(true);
        renderer.setViewport(x, y, CW, CH); renderer.setScissor(x, y, CW, CH); renderer.render(cena, cam); }
      for (const [m, mat, n] of guardados){ m.material.dispose(); m.material = mat; m.count = n; }
      pai.add(g.rig); g.mixer.setTime(0);
    }
    renderer.setScissorTest(false); renderer.setRenderTarget(rtAntes); renderer.setClearColor(corAntes, aAntes); renderer.autoClear = auto; assado = true;
  }
  const stats = { perto: 0, longe: 0 };
  return {
    groups, assar, stats, avatares: AVATARS, total: todos.length, atlas,
    update(dt, cam){
      for (const g of groups){ if (g.n > 0 || !cam) g.mixer.update(dt); g.n = 0; }       // esqueleto parado para grupo que ninguém está vendo de perto
      let ni = 0; const cx = cam ? cam.position.x : 0, cz = cam ? cam.position.z : 0;
      peds.forEach((p, i) => {
        const g = assign[i], dx = p.x - cx, dz = p.z - cz, d2 = dx * dx + dz * dz;
        const face = g.idle ? (p.z > 0 ? Math.PI : 0) : (p.dir > 0 ? Math.PI / 2 : -Math.PI / 2);      // parado olha para a rua; andando, para onde vai
        if (cam && assado && (d2 > PERTO2 || g.n >= 24)){
          if (d2 > LONGE2) return;
          // qual dos 4 retratos: o ângulo de onde a câmera vê a pessoa, no referencial dela
          const k = ((Math.round((Math.atan2(-dx, -dz) - face) / (Math.PI / 2)) % 4) + 4) % 4;
          posI.array[ni * 3] = p.x; posI.array[ni * 3 + 1] = groundH(p.x, p.z); posI.array[ni * 3 + 2] = p.z; aCel.array[ni * 4 + 2] = g.avatar * 4 + k; aCel.array[ni * 4 + 3] = 2 * p.sc; ni++; return;
        }
        if (g.n >= 24) return;
        q.setFromAxisAngle(up, face); M.compose(pos.set(p.x, groundH(p.x, p.z), p.z), q, sc.set(p.sc, p.sc, p.sc));
        // a malha do avatar tem a própria orientação (altura no eixo z); a posição do pedestre é convertida para esse espaço
        for (const m of g.meshes){ L.multiplyMatrices(m.userData.inv, M).multiply(m.matrixWorld); L.toArray(m.instanceMatrix.array, g.n * 16); } g.n++;
      });
      let np = 0; for (const g of groups){ np += g.n; for (const m of g.meshes){ m.count = g.n; m.instanceMatrix.needsUpdate = true; } }
      imp.count = ni; posI.needsUpdate = true; aCel.needsUpdate = true; stats.perto = np; stats.longe = ni;
    },
  };
}
