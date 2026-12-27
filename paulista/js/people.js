// Pedestres: avatares com esqueleto do Microsoft Rocketbox (MIT, ver CREDITOS.md) com animação de caminhada e de espera.
// Cada grupo (avatar + animação) tem um esqueleto animado só, desenhado uma vez para todos os pedestres do grupo.
import { THREE, U, std, groundH, LAMP, LEDG, FOGU, ENVU } from './shared.js?v=36';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';

const DIR = 'assets/pessoas/';
const PERTO = 34, PERTO2 = PERTO * PERTO, LONGE2 = 300 * 300;   // até 34 m: avatar com esqueleto; daí até 300 m: figura plana (impostor) com o retrato do mesmo avatar
const MAXPELE = 8;                // no máximo 8 avatares com esqueleto por quadro, os mais próximos que estão na frente da câmera; os outros viram figura plana
const CAMADA_PELE = 1;            // camada 1: a câmera do reflexo do chão não enxerga (lá entra a figura plana no lugar)
const CARREGADOS = 16;            // quantos avatares diferentes ficam na memória por vez (cada um ocupa cerca de 13 MB de textura)
// peso de cada tipo no sorteio dos avatares da sessão (estimado; a mistura por dia e hora virá de um JSON)
// Roupa que faça sentido (recado CH): o peso de cada avatar no sorteio vem do uso da roupa (campo uso de pessoas.json), da hora, do dia da semana e do tempo.
// Só a roupa entra na conta; rosto, pele e cabelo não. Uniforme aparece pouco; "fora" e "reservado" nunca.
export function pesoRoupa(x, c){
  const h = c.h, util = c.dia >= 1 && c.dia <= 5, noite = h >= 20 || h < 4, dia = h >= 6 && h < 18; let w;
  switch (x.uso){
    case 'fora': case 'reservado': return 0;
    case 'social': w = util && h >= 7 && h < 20 ? 1.6 : .25; break;
    case 'esporte': w = (h >= 5 && h < 9) || c.dia === 0 ? 1.2 : .3; if (c.chuva > .3 || c.temp < 15) w *= .2; break;
    case 'festa': w = noite ? (c.dia === 5 || c.dia === 6 || (c.dia === 0 && h < 4) ? 1.3 : .7) : .25; break;
    case 'saúde': w = util && dia ? .15 : .04; break;
    case 'obra': w = util && dia ? .1 : .01; break;
    case 'cozinha': w = h >= 10 && h < 23 ? .12 : .02; break;
    case 'jardinagem': w = dia ? .1 : .01; break;
    default: w = 1;
  }
  if (x.clima === 'leve') w *= c.temp < 16 ? .25 : c.temp > 26 ? 1.5 : (c.chuva > .3 ? .6 : 1);
  else if (x.clima === 'agasalho') w *= c.temp < 16 ? 1.7 : c.temp > 26 ? .3 : (c.chuva > .3 ? 1.3 : 1);
  return w;
}
const CLIPS = { m: ['m_walk_neutral_01', 'm_walk_cool_01', 'm_idle_neutral_01'], f: ['f_walk_neutral_01', 'f_walk_fast_01', 'f_idle_neutral_01'] };

export async function makePeople(scene, peds, contexto){
  // avisa a barra de carga da página a cada arquivo que chega
  let feitos = 0, totalArq = 1; const conta = (x) => { feitos++; if (window.__carga) window.__carga('pessoas', feitos, totalArq); return x; };
  const man = new THREE.LoadingManager(); const gl = new GLTFLoader(man), tl = new THREE.TextureLoader(man);
  // sorteio dos avatares desta sessão entre todos os convertidos (pessoas.json), metade homens e metade mulheres quando dá
  const todos = (await (await fetch(DIR + 'pessoas.json')).json()).avatares, rnd = window.__STILL__ ? ((s) => () => (s = (s * 16807) % 2147483647) / 2147483647)(12345) : Math.random;
  const ctx = { h: 13, dia: 3, chuva: 0, temp: 22, ...(contexto ? contexto() : {}) }, peso = (x) => pesoRoupa(x, ctx);       // hora, dia da semana, chuva e temperatura do momento em que as pessoas são sorteadas
  const sorteia = (lista, n) => { const fora = [], resto = lista.filter((x) => peso(x) > 0); while (fora.length < n && resto.length){ const tot = resto.reduce((a, x) => a + peso(x), 0); let r = rnd() * tot, k = 0; while (k < resto.length - 1 && (r -= peso(resto[k])) > 0) k++; fora.push(resto.splice(k, 1)[0]); } return fora; };
  const escolhidos = [...sorteia(todos.filter((x) => x.sexo === 'f'), CARREGADOS / 2), ...sorteia(todos.filter((x) => x.sexo === 'm'), CARREGADOS / 2)];
  const AVATARS = []; for (let i = 0; i < escolhidos.length / 2; i++){ AVATARS.push(escolhidos[i], escolhidos[i + escolhidos.length / 2]); }      // alterna mulher e homem
  const T = (name, srgb) => new Promise((res) => tl.load(DIR + name, (t) => { t.flipY = false; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData.foto = true; conta(); res(t); }, undefined, () => { conta(); res(null); }));
  const clipNames = [...new Set([...CLIPS.m, ...CLIPS.f])];
  totalArq = AVATARS.length + clipNames.length + AVATARS.reduce((n, x) => n + 2 + (x.cabelo_a_parte ? 1 : 0), 0);
  const [models, clips] = await Promise.all([
    Promise.all(AVATARS.map((x) => gl.loadAsync(DIR + x.nome + '.glb').then(conta))),
    Promise.all(clipNames.map((n) => gl.loadAsync(DIR + 'anim_' + n + '.glb').then(conta).then((g) => {
      const c = g.animations[0];
      // só rotações (os ossos de cada avatar têm comprimentos próprios) e a altura da bacia; nada de deslocamento no chão
      c.tracks = c.tracks.filter((t) => t.name.endsWith('.quaternion') || /^Bip01(_Pelvis)?\.position$/.test(t.name));
      for (const t of c.tracks) if (t.name.endsWith('.position')){ const v = t.values, x0 = v[0], z0 = v[2]; for (let i = 0; i < v.length; i += 3){ v[i] = x0; v[i + 2] = z0; } }
      return c;
    }))),
  ]);
  const clipBy = Object.fromEntries(clipNames.map((n, i) => [n, clips[i]]));
  const groups = [];
  const texDe = await Promise.all(AVATARS.map((x) => Promise.all([T(x.nome + '_body.jpg', true), T(x.nome + '_head.jpg', true), x.cabelo_a_parte ? T(x.nome + '_opacity.png', true) : null])));
  for (let a = 0; a < AVATARS.length; a++){
    const name = AVATARS[a].nome, sex = AVATARS[a].sexo;
    const [body, head, opa] = texDe[a];
    await new Promise((r) => setTimeout(r, 0));       // devolve a vez ao navegador entre um avatar e outro: a montagem não trava a imagem
    const mats = {
      body: std({ map: body, roughness: .66 }), head: std({ map: head, roughness: .52 }),
      opacity: std({ map: opa, alphaTest: .45, side: THREE.DoubleSide, roughness: .6 }),
    };
    CLIPS[sex].forEach((cn, k) => {
      const rig = SkeletonUtils.clone(models[a].scene), mixer = new THREE.AnimationMixer(rig), act = mixer.clipAction(clipBy[cn]); act.play();
      const meshes = [];
      rig.traverse((o) => { if (!o.isSkinnedMesh) return; const key = /head/i.test(o.material.name) ? 'head' : /opacity/i.test(o.material.name) ? 'opacity' : 'body'; if (key === 'opacity' && !opa){ o.visible = false; return; }
        o.material = mats[key]; o.frustumCulled = false; o.userData.part = 'pedestres'; o.layers.set(CAMADA_PELE);
        // truque de instância: a mesma malha com esqueleto é desenhada várias vezes, uma por pedestre do grupo
        o.isInstancedMesh = true; o.instanceMatrix = new THREE.InstancedBufferAttribute(new Float32Array(16 * 24), 16); o.instanceMatrix.setUsage(THREE.DynamicDrawUsage); o.instanceColor = null; o.count = 0; meshes.push(o); });
      scene.add(rig);
      groups.push({ rig, mixer, meshes, clip: clipBy[cn], idle: /idle/.test(cn), speed: 0, n: 0, avatar: a, phase: Math.random() * 3, ativo: false, acum: 0, dmin: 1e9 });
    });
  }
  // velocidade natural de cada caminhada: quanto o pé anda para trás enquanto está no chão (assim o pé não desliza)
  const foot = new THREE.Vector3(); let medidos = 0;
  for (const g of groups){
    if (g.idle) continue; const d = g.clip.duration, bone = g.rig.getObjectByName('Bip01_L_Foot'); let lo = 1e9, hi = -1e9, fwd = 'z';
    const xs = [], zs = [];
    for (let i = 0; i < 40; i++){ g.mixer.setTime(d * i / 40); g.rig.updateMatrixWorld(true); bone.getWorldPosition(foot); xs.push(foot.x); zs.push(foot.z); }
    const rx = Math.max(...xs) - Math.min(...xs), rz = Math.max(...zs) - Math.min(...zs); g.fwdAxis = rz >= rx ? 'z' : 'x'; g.speed = Math.max(rx, rz) / (d * .62);
    g.mixer.setTime(0); if (++medidos % 4 === 0) await new Promise((r) => setTimeout(r, 0));      // devolve a vez ao navegador a cada 4 grupos
  }
  // distribui os pedestres: quem está parado no ponto de ônibus usa a espera; os outros, uma das três caminhadas do seu avatar
  // quem está lado a lado na calçada nunca recebe o mesmo avatar: a ordem ao longo de cada calçada decide o avatar, em rodízio
  // quem entra depois na rua (ordem do elenco) nunca pega o avatar dos dois vizinhos mais próximos de cada lado que já estavam na mesma calçada
  const avatarDe = new Array(peds.length), jaLado = { 1: [], [-1]: [] };
  peds.forEach((p, i) => { const lado = jaLado[p.z > 0 ? 1 : -1], antes = [], depois = [];
    for (const j of lado){ const d = peds[j].x - p.x; (d < 0 ? antes : depois).push([Math.abs(d), avatarDe[j]]); }
    const usados = new Set([...antes.sort((a, b) => a[0] - b[0]).slice(0, 2), ...depois.sort((a, b) => a[0] - b[0]).slice(0, 2)].map((v) => v[1]));
    if (p.lider !== undefined) usados.add(avatarDe[p.lider]);       // quem anda em dupla nunca é igual ao par
    let a = (i * 5) % AVATARS.length, g = 0; while (usados.has(a) && g++ < AVATARS.length) a = (a + 1) % AVATARS.length;
    avatarDe[i] = a; lado.push(i); });
  const assign = peds.map((p, i) => { const a = avatarDe[i], own = groups.filter((g) => g.avatar === a); const g = p.v === 0 ? own.find((x) => x.idle) : own.filter((x) => !x.idle)[i % 2]; if (!g.idle) p.v = g.speed * (0.96 + (i % 5) * .02); return g; });
  // para a conversa (tecla E): a espera e a caminhada mais rápida de cada pessoa, usadas só enquanto ela está parada falando ou apertando o passo
  const paradoDe = peds.map((p, i) => groups.find((g) => g.avatar === avatarDe[i] && g.idle)), rapidoDe = peds.map((p, i) => groups.filter((g) => g.avatar === avatarDe[i] && !g.idle).sort((x, y) => y.speed - x.speed)[0]);
  const grupoDe = (p, i) => p.parado || p.espera ? paradoDe[i] : (p.pressaT > 0 && !assign[i].idle ? rapidoDe[i] : assign[i]);
  // daqui em diante a cena não percorre mais os ossos sozinha a cada passada: cada esqueleto só é recalculado quando o grupo dele aparece de perto
  for (const g of groups){ g.rig.updateMatrixWorld(true); for (const m of g.meshes) m.userData.inv = m.matrixWorld.clone().invert(); g.rig.matrixWorldAutoUpdate = false; g.rig.visible = false; }
  const L = new THREE.Matrix4();
  const M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), pos = new THREE.Vector3(), sc = new THREE.Vector3();
  // ---------- figuras planas para quem está longe: um retrato de cada avatar em 4 direções, todos numa textura só, 1 chamada de desenho
  const CW = 128, CH = 256, COLS = 8, linhas = Math.ceil(AVATARS.length * 4 / COLS), atlas = new THREE.WebGLRenderTarget(CW * COLS, CH * linhas, { depthBuffer: true });
  atlas.texture.colorSpace = THREE.SRGBColorSpace; atlas.texture.generateMipmaps = false; atlas.texture.minFilter = THREE.LinearFilter;
  const geoI = new THREE.PlaneGeometry(1, 2).translate(0, 1, 0), aCel = new THREE.InstancedBufferAttribute(new Float32Array((peds.length + MAXPELE) * 4), 4); geoI.setAttribute('aCel', aCel);   // x, z, célula, altura
  const posI = new THREE.InstancedBufferAttribute(new Float32Array((peds.length + MAXPELE) * 3), 3); geoI.setAttribute('aPos', posI);
  const matI = new THREE.ShaderMaterial({ uniforms: { tAtlas: { value: atlas.texture }, uGrade: { value: new THREE.Vector2(COLS, linhas) }, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, ...ENVU() },
    vertexShader: LAMP + LEDG + FOGU + `attribute vec4 aCel; attribute vec3 aPos; uniform vec2 uGrade; varying vec2 vUv; varying vec3 vL; varying float vF;
      void main(){ vec3 c = aPos; vec3 paraCam = cameraPosition - c; paraCam.y = 0.; paraCam = normalize(paraCam); vec3 lado = vec3(paraCam.z, 0., -paraCam.x);
        vec3 w = c + lado*position.x*aCel.w*.5 + vec3(0., position.y*aCel.w*.5, 0.);                        // sempre de frente para a câmera, em pé
        float col = mod(aCel.z, uGrade.x), lin = floor(aCel.z/uGrade.x); vUv = (vec2(col, uGrade.y - 1. - lin) + vec2(uv.x, uv.y))/uGrade;
        vec3 N = normalize(paraCam + vec3(0., .35, 0.)), meio = c + vec3(0., 1., 0.);
        vL = uAmb*mix(.62, .8, uDay) + sunLight(N)*.7*sunShadow(meio)*uDay + lampLight(meio, N)*.44 + vitrineLight(meio, vec3(0., 0., meio.z > 0. ? .6 : -.6))*1.0 + parkLight(meio)*.5 + ledLight(meio, N);
        vF = fogAmt(length(cameraPosition - w)); gl_Position = projectionMatrix*viewMatrix*vec4(w, 1.); }`,
    fragmentShader: `uniform sampler2D tAtlas; uniform vec3 uFogColor; varying vec2 vUv; varying vec3 vL; varying float vF;
      void main(){ vec4 t = texture2D(tAtlas, vUv); if(t.a < .5) discard; gl_FragColor = vec4(mix(t.rgb*vL, uFogColor, vF), 1.); }` });
  const imp = new THREE.InstancedMesh(geoI, matI, peds.length + MAXPELE); imp.frustumCulled = false; imp.count = 0; imp.userData.part = 'pedestres'; scene.add(imp);
  let assado = false;
  async function assar(renderer){
    // cada avatar é desenhado sozinho, só com a cor das texturas (sem luz), de frente, de lado, de costas e do outro lado.
    // A área de cada retrato é definida NO ALVO (atlas.viewport), em pontos do atlas. Antes eu usava renderer.setViewport, que multiplica pela
    // proporção de pontos da tela: com ela diferente de 1 (o caso do monitor do Victor, 0,65) os retratos caíam fora do lugar e a pessoa de longe sumia.
    const cena = new THREE.Scene(), cam = new THREE.OrthographicCamera(-.5, .5, 2, 0, .1, 10); cam.layers.enableAll(); const I = new THREE.Matrix4(), cor = new THREE.Color();
    // tudo o que o desenho do retrato mexe no renderizador é guardado antes e devolvido depois, mesmo se der erro no meio: alvo, área e recorte da tela, cor de limpeza, limpeza automática.
    // (v18 a v22 deixavam a área de desenho da tela do tamanho de um retrato: a imagem do jogo aparecia espremida num canto até a janela mudar de tamanho)
    const vpAntes = new THREE.Vector4(), scAntes = new THREE.Vector4();
    const noAtlas = (fn) => { const rtAntes = renderer.getRenderTarget(), aAntes = renderer.getClearAlpha(), auto = renderer.autoClear, stAntes = renderer.getScissorTest(); renderer.getClearColor(cor); renderer.getViewport(vpAntes); renderer.getScissor(scAntes);
      renderer.setClearColor(0x000000, 0); renderer.autoClear = false;
      try { fn(); } finally { atlas.viewport.set(0, 0, atlas.width, atlas.height); atlas.scissor.set(0, 0, atlas.width, atlas.height); atlas.scissorTest = false;
        renderer.setViewport(vpAntes); renderer.setScissor(scAntes); renderer.setScissorTest(stAntes); renderer.setRenderTarget(rtAntes); renderer.setClearColor(cor, aAntes); renderer.autoClear = auto; } };
    noAtlas(() => { atlas.viewport.set(0, 0, atlas.width, atlas.height); atlas.scissorTest = false; renderer.setRenderTarget(atlas); renderer.clear(); });
    for (let a = 0; a < AVATARS.length; a++){
      noAtlas(() => {
        const g = groups.find((x) => x.avatar === a && !x.idle), pai = g.rig.parent, guardados = [];
        const visAntes = g.rig.visible; g.rig.visible = true; g.mixer.setTime(g.clip.duration * .28); cena.add(g.rig); g.rig.updateMatrixWorld(true);
        for (const m of g.meshes){ guardados.push([m, m.material, m.count]); const mm = m.material; m.material = new THREE.MeshBasicMaterial({ map: mm.map, alphaTest: mm.alphaTest || 0, side: mm.side });
          L.multiplyMatrices(m.userData.inv, I).multiply(m.matrixWorld); L.toArray(m.instanceMatrix.array, 0); m.instanceMatrix.needsUpdate = true; m.count = 1; }
        for (let k = 0; k < 4; k++){ const ang = k * Math.PI / 2, cel = a * 4 + k, x = (cel % COLS) * CW, y = atlas.height - (Math.floor(cel / COLS) + 1) * CH;
          cam.position.set(Math.sin(ang) * 4, 0, Math.cos(ang) * 4); cam.lookAt(0, 0, 0); cam.position.y = 0; cam.up.set(0, 1, 0); cam.updateMatrixWorld(true);
          atlas.viewport.set(x, y, CW, CH); atlas.scissor.set(x, y, CW, CH); atlas.scissorTest = true; renderer.setRenderTarget(atlas); renderer.render(cena, cam); }
        for (const [m, mat, n] of guardados){ m.material.dispose(); m.material = mat; m.count = n; }
        pai.add(g.rig); g.mixer.setTime(0); g.rig.updateMatrixWorld(true); g.rig.visible = visAntes; g.ativo = false;
      });
      if (!window.__STILL__) await new Promise((r) => setTimeout(r, 50));      // um avatar por vez, com folga entre eles: a imagem do jogo não congela
    }
    assado = true;
  }
  const stats = { perto: 0, longe: 0, grupos: 0, ossos: 0 };
  const fr = new THREE.Frustum(), pv = new THREE.Matrix4(), esf = new THREE.Sphere(new THREE.Vector3(), 1.6), cand = [], peleAntes = new Uint8Array(peds.length), pele = new Uint8Array(peds.length);
  let quadro = 0, nLonge = 0, nRefl = 0;
  const poeFigura = (k, p, g, dx, dz, face) => {     // qual dos 4 retratos: o ângulo de onde a câmera vê a pessoa, no referencial dela
    const r = ((Math.round((Math.atan2(-dx, -dz) - face) / (Math.PI / 2)) % 4) + 4) % 4;
    posI.array[k * 3] = p.x; posI.array[k * 3 + 1] = groundH(p.x, p.z); posI.array[k * 3 + 2] = p.z; aCel.array[k * 4 + 2] = g.avatar * 4 + r; aCel.array[k * 4 + 3] = 2 * p.sc; };
  const rosto = (p, g) => p.olha !== undefined ? p.olha : (g.idle && p.v === 0 ? (p.z > 0 ? Math.PI : 0) : (p.vz ? Math.atan2(p.dir * Math.max(p.va || p.v, .5), p.vz) : (p.dir > 0 ? Math.PI / 2 : -Math.PI / 2)));      // parado olha para a rua; andando, para onde vai; falando com o jogador, para ele
  return {
    groups, assar, stats, avatares: AVATARS, contexto: ctx, total: todos.length, atlas, get assado(){ return assado; },
    sexo(i){ return AVATARS[assign[i].avatar].sexo; },
    vRapida(i){ return rapidoDe[i].speed; }, altura(i){ return 1.78 * peds[i].sc; },
    // na passada do reflexo do chão não há avatar com esqueleto (camada 1): quem está perto entra como figura plana, só ali
    reflexo(dentro){ imp.count = dentro ? nRefl : nLonge; },
    update(dt, cam, nAtivos){
      quadro++; const n = Math.min(nAtivos ?? peds.length, peds.length);
      const cx = cam ? cam.position.x : 0, cz = cam ? cam.position.z : 0;
      if (cam){ pv.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); fr.setFromProjectionMatrix(pv); }
      // 1) candidatos a avatar com esqueleto: até 34 m e dentro do campo de visão; ficam os MAXPELE mais próximos (quem já estava tem preferência, para não piscar)
      cand.length = 0; pele.fill(0);
      if (!cam || !assado){ for (let i = 0; i < Math.min(n, 60); i++) pele[i] = 1; }       // sem câmera ou sem retratos prontos: tudo com esqueleto (só acontece em teste e nos primeiros instantes)
      else { for (let i = 0; i < n; i++){ const p = peds[i], dx = p.x - cx, dz = p.z - cz, d2 = dx * dx + dz * dz; if (d2 > PERTO2) continue; esf.center.set(p.x, groundH(p.x, p.z) + 1, p.z); if (!fr.intersectsSphere(esf)) continue; cand.push([d2 * (peleAntes[i] ? .72 : 1), i]); }
        cand.sort((a, b) => a[0] - b[0]); for (let k = 0; k < Math.min(MAXPELE, cand.length); k++) pele[cand[k][1]] = 1; }
      peleAntes.set(pele);
      // 2) monta as listas: esqueleto para os escolhidos, figura plana para os outros até 300 m
      for (const g of groups){ g.n = 0; g.dmin = 1e9; }
      let ni = 0;
      for (let i = 0; i < n; i++){
        const p = peds[i], g = grupoDe(p, i), dx = p.x - cx, dz = p.z - cz, d2 = dx * dx + dz * dz, face = rosto(p, g);
        if (!pele[i] || g.n >= 24){ if (cam && assado && d2 <= LONGE2) poeFigura(ni++, p, g, dx, dz, face); continue; }
        q.setFromAxisAngle(up, face); M.compose(pos.set(p.x, groundH(p.x, p.z), p.z), q, sc.set(p.sc, p.sc, p.sc));
        // a malha do avatar tem a própria orientação (altura no eixo z); a posição do pedestre é convertida para esse espaço
        for (const m of g.meshes){ L.multiplyMatrices(m.userData.inv, M).multiply(m.matrixWorld); L.toArray(m.instanceMatrix.array, g.n * 16); } g.n++; if (d2 < g.dmin) g.dmin = d2;
      }
      nLonge = ni;
      // os que estão com esqueleto entram de novo no fim da lista, como figura plana, só para a passada do reflexo
      if (cam && assado) for (let i = 0; i < n; i++){ if (!pele[i]) continue; const p = peds[i], g = grupoDe(p, i); poeFigura(ni++, p, g, p.x - cx, p.z - cz, rosto(p, g)); }
      nRefl = ni;
      // 3) ossos: só dos grupos que alguém está vendo de perto; além de 12 m, um quadro sim e um não (o tempo acumula, o passo não muda)
      let np = 0, ng = 0, no = 0;
      groups.forEach((g, k) => {
        g.acum += dt;
        if (g.n > 0){ ng++; const agora = !g.ativo || g.dmin < 144 || ((quadro + k) & 1) === 0;
          if (agora){ g.mixer.update(g.acum); g.acum = 0; g.rig.updateMatrixWorld(true); no++; } }
        else if (g.acum > 30) g.acum = g.acum % 30;
        g.ativo = g.n > 0; g.rig.visible = g.ativo; np += g.n;
        for (const m of g.meshes){ m.count = g.n; if (g.n) m.instanceMatrix.needsUpdate = true; }
      });
      imp.count = nLonge; posI.needsUpdate = true; aCel.needsUpdate = true; stats.perto = np; stats.longe = nLonge; stats.grupos = ng; stats.ossos = no;
    },
  };
}
