// Pedestres: avatares com esqueleto do Microsoft Rocketbox (MIT, ver CREDITOS.md) com animação de caminhada e de espera.
// De perto, cada pessoa tem o próprio esqueleto; de longe, a mesma caminhada vem assada em textura (js/gente.js), na mesma fase do passo.
import { pede } from './placa.js?v=69';
import { THREE, U, std, groundH, LAMP, LEDG, FOGU, ENVU } from './shared.js?v=69';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { glb } from './assets.js?v=69';
import { fazGente, ANDA, RAPIDO, PARADO } from './gente.js?v=69';
import { alcanca } from './motoristas.js?v=69';
import { idadeDe } from './gerador.js?v=69';
import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';

// animação nova (campo/anima): só com ?anima=nova
const ANIMA_M = pede('anima') ? await import('./anima/jogo.js?v=69').catch((e) => { console.warn('Animação nova não abriu, segue a de antes:', e); return null; }) : null; let ANIMA = null;
const DIR = 'assets/pessoas/', q = new THREE.Quaternion(), qCai = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), eixoX = new THREE.Vector3(1, 0, 0);
const PERTO = 12, SAIDA = 14.5, TROCA = 25, LONGE = 300;   // até 12 m: avatar completo com esqueleto; daí a 25 m: versão leve com a caminhada assada (js/gente.js); até 300 m: a mais leve. Ninguém é foto parada
const MAXPELE = 16;               // no máximo 16 avatares completos por quadro, os mais próximos que estão na frente da câmera; os outros usam a versão leve
const ABRE = .27, CAMADA_PELE = 1;            // camada 1: a câmera do reflexo do chão não enxerga (lá entra a versão mais leve no lugar)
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
    case 'tradicional': w = .03; break;      // traje tradicional ou religioso: raro na avenida (recado DG; partida de 1 em 300, a calibrar). Só a roupa entra na conta.
    default: w = 1;
  }
  if (x.clima === 'leve') w *= c.temp < 16 ? .25 : c.temp > 26 ? 1.5 : (c.chuva > .3 ? .6 : 1);
  else if (x.clima === 'agasalho') w *= c.temp < 16 ? 1.7 : c.temp > 26 ? .3 : (c.chuva > .3 ? 1.3 : 1);
  return w;
}
const CLIPS0 = { m: ['m_walk_neutral_01', 'm_walk_cool_01', 'm_idle_neutral_01'], f: ['f_walk_neutral_01', 'f_walk_fast_01', 'f_idle_neutral_01'] };
const CLIPS = ANIMA_M ? ANIMA_M.CLIPS : CLIPS0;

export async function makePeople(scene, peds, contexto, liberaPele, rua = null){
  // avisa a barra de carga da página a cada arquivo que chega
  let feitos = 0, totalArq = 1; const conta = (x) => { feitos++; if (window.__carga) window.__carga('pessoas', feitos, totalArq); return x; };
  const man = new THREE.LoadingManager(); const gl = new GLTFLoader(man), tl = new THREE.TextureLoader(man);
  // sorteio dos avatares desta sessão entre todos os convertidos (pessoas.json), metade homens e metade mulheres quando dá
  const todos = (await (await fetch(DIR + 'pessoas.json')).json()).avatares, rnd = window.__STILL__ ? ((s) => () => (s = (s * 16807) % 2147483647) / 2147483647)(12345) : Math.random;
  const ctx = { h: 13, dia: 3, chuva: 0, temp: 22, ...(contexto ? contexto() : {}) }, peso = (x) => pesoRoupa(x, ctx);       // hora, dia da semana, chuva e temperatura do momento em que as pessoas são sorteadas
  const sorteia = (lista, n) => { const fora = [], resto = lista.filter((x) => peso(x) > 0); while (fora.length < n && resto.length){ const tot = resto.reduce((a, x) => a + peso(x), 0); let r = rnd() * tot, k = 0; while (k < resto.length - 1 && (r -= peso(resto[k])) > 0) k++; fora.push(resto.splice(k, 1)[0]); } return fora; };
  const lote0 = +(new URLSearchParams(location.search).get('lote') ?? -1), escolhidos = [...sorteia(todos.filter((x) => x.sexo === 'f'), CARREGADOS / 2), ...sorteia(todos.filter((x) => x.sexo === 'm'), CARREGADOS / 2)];
  // sempre há pelo menos uma pessoa mais velha de cada sexo (pela idade, nada mais): sem isso o tio do balcão e a dona do bairro quase não existiam
  if (lote0 < 0) for (const [sx, de] of [['f', 0], ['m', CARREGADOS / 2]]){ if (escolhidos.slice(de, de + CARREGADOS / 2).some((x) => idadeDe(x.nome) !== 'adulto')) continue; const v = sorteia(todos.filter((x) => x.sexo === sx && idadeDe(x.nome) !== 'adulto' && x.uso !== 'tradicional'), 1)[0]; if (v) escolhidos[de + CARREGADOS / 2 - 1] = v; }
  const AVATARS = []; for (let i = 0; i < escolhidos.length / 2; i++){ AVATARS.push(escolhidos[i], escolhidos[i + escolhidos.length / 2]); }      // alterna mulher e homem
  // só para a ferramenta que gera os retratos (tools/retratos.mjs): ?lote=N carrega o N-ésimo grupo de 16 da lista inteira e monta os retratos na hora, do jeito antigo
  const par = new URLSearchParams(location.search), lote = par.has('lote') ? +par.get('lote') : -1; if (lote >= 0){ AVATARS.length = 0; AVATARS.push(...todos.slice(lote * CARREGADOS, (lote + 1) * CARREGADOS)); }
  // ================= ETAPA 1 (leve, logo na entrada): quem é cada pessoa e o retrato de longe de cada avatar, que já vem pronto do repositório =================
  // quem está lado a lado na calçada nunca recebe o mesmo avatar: andando ao longo de cada calçada, ninguém repete o avatar dos dois vizinhos de cada lado nem o do par
  const avatarDe = new Array(peds.length).fill(-1); let raros = 0;      // traje tradicional: no máximo 1 pessoa em 300, mesmo na sessão em que esse avatar é sorteado
  for (const lado of [1, -1]){ const ordem = []; peds.forEach((p, i) => { if ((p.z > 0 ? 1 : -1) === lado) ordem.push(i); }); ordem.sort((a, b) => peds[a].x - peds[b].x);
    ordem.forEach((i, k) => { const usados = new Set(); for (const d of [-2, -1, 1, 2]){ const j = ordem[k + d]; if (j !== undefined && avatarDe[j] >= 0) usados.add(avatarDe[j]); }
      const pr = peds[i].lider !== undefined ? avatarDe[peds[i].lider] : (peds[i].seg !== undefined ? avatarDe[peds[i].seg] : -1); if (pr >= 0) usados.add(pr);
      let a = (i * 5) % AVATARS.length, g = 0; while ((usados.has(a) || (AVATARS[a].uso === 'tradicional' && ++raros > 1)) && g++ < AVATARS.length) a = (a + 1) % AVATARS.length; avatarDe[i] = a; }); }
  // passo natural de cada caminhada (m/s), medido uma vez pela ferramenta e guardado em pessoas.json: assim ninguém muda de velocidade quando o esqueleto chega
  const passoDe = (a, k) => (AVATARS[a].passo || [])[k] || 0;
  const andar = (i) => { const a = avatarDe[i], v = passoDe(a, i % 2); if (peds[i].v > 0 && v > 0) peds[i].v = v * (0.96 + (i % 5) * .02); };
  peds.forEach((p, i) => andar(i));
  let temPele = false, leve = null, usar = null; const comRenderizador = new Promise((ok) => { usar = ok; });       // main.js entrega o renderizador e a câmera
  const quadroLivre = () => new Promise((r) => (window.__STILL__ ? setTimeout(r, 0) : requestAnimationFrame(() => r())));
  // a versão leve chega antes de tudo (uns 40 KB por avatar): ninguém aparece na rua até ela estar pronta, e quem aparece já anda
  leve = await fazGente(scene, AVATARS, CLIPS, peds.length * 2 + 40);
  peds.forEach((p, i) => { if (p.v > 0){ const v = leve.tabs[avatarDe[i]][i % 2].v; if (v > .4) p.v = v * p.sc * (0.96 + (i % 5) * .02); } });      // velocidade natural de cada caminhada, medida no pé de apoio
  // ================= ETAPA 2 (em segundo plano): os avatares completos, com esqueleto, para quem está a menos de 12 m =================
  const groups = [], fabricaRig = {}, soltos = {};
  const chegaPele = (async () => {
    if (liberaPele) await liberaPele;       // só começa a baixar os modelos depois do cenário, para não disputar a rede com a primeira imagem
    const T = (name, srgb) => new Promise((res) => tl.load(DIR + name, (t) => { t.flipY = false; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; t.userData.foto = true; conta(); res(t); }, undefined, () => { conta(); res(null); }));
    const clipNames = [...new Set([...CLIPS0.m, ...CLIPS0.f])]; if (ANIMA) await ANIMA.prontos.catch((e) => console.warn("clipes de perto:", e));
    totalArq = AVATARS.length + clipNames.length + AVATARS.reduce((n, x) => n + 2 + (x.cabelo_a_parte ? 1 : 0), 0);
    const [models, clips] = await Promise.all([
      Promise.all(AVATARS.map((x) => glb(gl, DIR + x.nome + '.glb').then(conta))),
      Promise.all(clipNames.map((n) => glb(gl, DIR + 'anim_' + n + '.glb').then(conta).then((g) => {
        const c = g.animations[0];
        // só rotações (os ossos de cada avatar têm comprimentos próprios) e a altura da bacia; nada de deslocamento no chão
        c.tracks = c.tracks.filter((t) => t.name.endsWith('.quaternion') || /^Bip01(_Pelvis)?\.position$/.test(t.name));
        for (const t of c.tracks) if (t.name.endsWith('.position')){ const v = t.values, x0 = v[0], z0 = v[2]; for (let i = 0; i < v.length; i += 3){ v[i] = x0; v[i + 2] = z0; } }
        return c;
      }))),
    ]);
    const clipBy = Object.fromEntries(clipNames.map((n, i) => [n, clips[i]]));
    const texDe = await Promise.all(AVATARS.map((x) => Promise.all([T(x.nome + '_body.webp', true), T(x.nome + '_head.webp', true), x.cabelo_a_parte ? T(x.nome + '_opacity.webp', true) : null])));
    // troca pontilhada de 0,3 s entre a versão leve e a completa: a fração que aparece vai na cor da instância
    const pontos = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <color_fragment>', `{ float qP = fract(52.9829189*fract(dot(floor(gl_FragCoord.xy), vec2(.06711056, .00583715)))); \n#ifdef USE_COLOR\n if(qP >= vColor.r) discard;\n#endif\n }`); };
    for (let a = 0; a < AVATARS.length; a++){
      const sex = AVATARS[a].sexo, [body, head, opa] = texDe[a];
      await new Promise((r) => setTimeout(r, 0));       // devolve a vez ao navegador entre um avatar e outro: a montagem não trava a imagem
      const mats = { body: std({ map: body, roughness: .66 }, pontos), head: std({ map: head, roughness: .52 }, pontos), opacity: std({ map: opa, alphaTest: .45, side: THREE.DoubleSide, roughness: .6 }, pontos) };
      // um esqueleto por pessoa: o de quem está perto (com as três animações) e o de quem virou boneco físico (js/dirigir.js), cujos ossos passam a seguir as peças do motor de física
      const monta = () => { const rig = SkeletonUtils.clone(models[a].scene), meshes = [];
        rig.traverse((o) => { if (!o.isSkinnedMesh) return; const key = /head/i.test(o.material.name) ? 'head' : /opacity/i.test(o.material.name) ? 'opacity' : 'body'; if (key === 'opacity' && !opa){ o.visible = false; return; }
          o.material = mats[key]; o.frustumCulled = false; o.userData.part = 'pedestres'; o.layers.set(CAMADA_PELE); o.isInstancedMesh = true; o.instanceMatrix = new THREE.InstancedBufferAttribute(new Float32Array(16), 16); o.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array([1, 1, 1]), 3); o.count = 1; new THREE.Matrix4().toArray(o.instanceMatrix.array, 0); meshes.push(o); });
        scene.add(rig); rig.updateMatrixWorld(true); return { rig, meshes, avatar: a }; };
      fabricaRig[a] = monta;
      const g = monta(), idle = clipBy[CLIPS0[sex][PARADO]]; g.idle = true; g.clip = idle; g.mixer = new THREE.AnimationMixer(g.rig); g.mixer.clipAction(idle).play(); groups.push(g);       // modelo de cada avatar: compila os materiais e serve aos motoristas
      soltos[a] = []; soltos[a].nova = () => { const s = monta(); s.mixer = new THREE.AnimationMixer(s.rig); s.acoes = CLIPS0[sex].map((cn) => { const c = s.mixer.clipAction(clipBy[cn]); c.play(); c.setEffectiveWeight(0); return c; }); s.pernas = ['L', 'R'].map((L) => ['Thigh', 'Calf', 'Foot'].map((n) => s.rig.getObjectByName(`Bip01_${L}_${n}`))); s.queixo = s.rig.getObjectByName('Bip01_MJaw'); s.queixo0 = s.queixo && s.queixo.quaternion.clone(); s.braco = ['UpperArm', 'Forearm', 'Hand'].map((n) => s.rig.getObjectByName('Bip01_R_' + n)); s.cab = s.rig.getObjectByName('Bip01_Head'); s.rig.matrixWorldAutoUpdate = false; s.rig.visible = false; return s; };
      for (let k = 0; k < 2; k++) soltos[a].push(soltos[a].nova());
    }
    // texturas: decodificadas fora do laço do jogo e enviadas à placa uma por quadro; materiais: compilados sem bloquear (a placa avisa quando termina)
    const { renderer, camera } = await comRenderizador, texs = texDe.flat().filter(Boolean);
    for (const t of texs){ try { if (t.image && t.image.decode) await t.image.decode(); } catch (e) { /* segue: a placa decodifica na hora */ } await quadroLivre(); renderer.initTexture(t); }
    { const rt = new THREE.WebGLRenderTarget(4, 4), avisa = !!(renderer.compileAsync && renderer.extensions.has('KHR_parallel_shader_compile'));       // compila como se fosse para a imagem interna do jogo (alvo de desenho, sem conversão de cor), que é onde as pessoas são desenhadas
      for (const g of groups){ const antes = renderer.getRenderTarget(); let pr = null;
        try { renderer.setRenderTarget(rt); if (avisa) pr = renderer.compileAsync(g.rig, camera, scene); else renderer.compile(g.rig, camera, scene); } catch (e) { pr = null; } finally { renderer.setRenderTarget(antes); }
        if (pr) await Promise.race([pr.catch(() => {}), new Promise((r) => setTimeout(r, 4000))]); else await quadroLivre(); }
      if (!avisa && !window.__STILL__) await new Promise((r) => setTimeout(r, 600));       // navegador que não avisa quando a compilação termina: os materiais foram pedidos antes e a placa ganha um instante para terminar longe do primeiro desenho
      rt.dispose(); }
    for (const g of groups){ g.rig.matrixWorldAutoUpdate = false; g.rig.visible = false; }
    temPele = true;
  })();
  chegaPele.catch((e) => console.warn('Avatares completos não ficaram prontos; as pessoas seguem na versão leve:', e));
  const stats = { perto: 0, longe: 0, grupos: 0, ossos: 0, naTela: 0 };
  const fr = new THREE.Frustum(), pv = new THREE.Matrix4(), esf = new THREE.Sphere(new THREE.Vector3(), 1.6), cand = [], quer = new Uint8Array(peds.length);
  const rosto = (p) => p.olha !== undefined ? p.olha : (p.v === 0 ? (p.z > 0 ? Math.PI : 0) : (p.vz ? Math.atan2(p.dir * Math.max(p.va || p.v, .5), p.vz) : (p.dir > 0 ? Math.PI / 2 : -Math.PI / 2)));      // parado olha para a rua; andando, para onde vai; falando com o jogador, para ele
  // movimento de cada pessoa: fase da caminhada (ciclos, pelos metros andados), relógio de quem está parado, movimento atual e o anterior (mistura de 0,3 s ao mudar) e o esqueleto, quando tem
  const mov = peds.map((p, i) => ({ f: (i * .6180339) % 1, t: (i * .381966) % 1, k: p.v > 0 ? ANDA : PARADO, k0: PARADO, w: 0, x: p.x, z: p.z, pele: 0, slot: null, gira: rosto(p), vx: 0, vz: 0, tr: [{ c: -1, x: 0, z: 0, g: 0 }, { c: -1, x: 0, z: 0, g: 0 }], pe: [0, 0, 0, 0], gi: [0, 0] })), c0 = [0, 0], c1 = [0, 0];
  const rap = leve.tabs.map((t) => t[RAPIDO].v >= t[ANDA].v ? RAPIDO : ANDA);
  const est = { a: 0, fa: 0, b: 0, fb: 0, w: 0 };
  if (ANIMA_M) ANIMA = ANIMA_M.ligaAnima({ scene, leve, peds, mov, avatarDe, AVATARS, rosto, ctx });
  function anda(p, i, dt, cl){
    if (ANIMA) return ANIMA.anda(p, i, dt);
    const m = mov[i], a = avatarDe[i], T = leve.tabs[a], dx = p.x - m.x, dz = p.z - m.z; let d = Math.hypot(dx, dz); m.x = p.x; m.z = p.z; if (d > 1.2) d = 0;      // deu a volta ou foi teleportado: não conta como passo
    const v = dt > 0 ? d / dt : 0, passeia = p.v > 0 && !(p.cai > 0) && (m.k !== PARADO ? v > .06 : v > .16), k = passeia ? (p.pressaT > 0 ? rap[a] : cl) : PARADO;
    if (k !== m.k){ m.k0 = m.k; m.w = m.w > .5 ? 1 - m.w * .5 : 1; m.k = k; } if (m.w > 0) m.w = Math.max(0, m.w - dt / .3);
    if (m.k !== PARADO) m.f = (m.f + d / (T[m.k].D * p.sc)) % 1; else if (m.w > 0) m.f = (m.f + d / (T[m.k0 === PARADO ? ANDA : m.k0].D * p.sc)) % 1;
    m.t = (m.t + dt / T[PARADO].dur) % 1;
    // o corpo gira para o rumo novo sem estalo: no meio da caminhada vira devagar (o desvio é passo de lado); meia-volta e virar para falar são rápidos
    // andando, o corpo aponta para onde ele anda de fato (inclusive no desvio); parado, para onde a pessoa olha
    const kv = Math.min(1, dt * 7), livreA = p.dir > 0 ? Math.PI / 2 : -Math.PI / 2, volta2 = (x) => x - Math.round(x / 6.283185) * 6.283185; if (d > 0 && dt > 0){ m.vx += (dx / dt - m.vx) * kv; m.vz += (dz / dt - m.vz) * kv; } const alvo = m.k !== PARADO && p.olha === undefined && Math.hypot(m.vx, m.vz) > .25 ? livreA + Math.max(-.3, Math.min(.3, volta2(Math.atan2(m.vx, m.vz) - livreA))) : rosto(p); let g = alvo - m.gira; g -= Math.round(g / 6.283185) * 6.283185; const mx = (m.k !== PARADO && Math.abs(g) < 1.2 ? 1.6 : 6) * dt; m.gira = Math.abs(g) <= mx || Math.abs(d) > 1.2 ? alvo : m.gira + Math.sign(g) * mx;
    trava(p, m, a, dt); return m; }
  // o pé de apoio fica onde pisou: a perna compensa o que o corpo andou de lado ou girou. O outro pé, no ar, volta ao natural
  function trava(p, m, a, dt){
    // cada perna guarda um deslocamento (pe) e um giro (gi), no referencial do corpo: ponto da sola = q + pe + gi·(q.z, -q.x)
    const pe = m.pe, gi = m.gi, solto = Math.exp(-dt * 11), anda = m.k !== PARADO && !(p.cai > 0), co = Math.cos(m.gira), sn = Math.sin(m.gira);
    for (let L = 0; L < 2; L++){ const c = anda ? leve.apoio(a, m.k, m.f, L) : -1, t = m.tr[L], u = L * 2; if (c < 0){ pe[u] *= solto; pe[u + 1] *= solto; gi[L] *= solto; t.c = -1; continue; }
      leve.ponto(a, m.k, m.f, c, c0); if (m.w > 0){ leve.ponto(a, m.k0, m.k0 === PARADO ? m.t : m.f, c, c1); c0[0] += (c1[0] - c0[0]) * m.w; c0[1] += (c1[1] - c0[1]) * m.w; }
      const X = c0[0] * p.sc, Z = c0[1] * p.sc, planta = () => { const x = X + pe[u] + gi[L] * Z, z = Z + pe[u + 1] - gi[L] * X; t.c = c; t.x = p.x + co * x + sn * z; t.z = p.z - sn * x + co * z; t.g = m.gira + gi[L]; };
      if (t.c !== c || Math.abs(t.x - p.x) > 1.5){ planta(); continue; }
      const wx = t.x - p.x, wz = t.z - p.z; let ox = co * wx - sn * wz - X, oz = sn * wx + co * wz - Z, g = t.g - m.gira; g -= Math.round(g / 6.283185) * 6.283185; const h = Math.hypot(ox, oz), solta = h > .32 || Math.abs(g) > .5; if (h > .32){ ox *= .32 / h; oz *= .32 / h; } gi[L] = Math.max(-.5, Math.min(.5, g));
      pe[u] = ox - gi[L] * Z; pe[u + 1] = oz + gi[L] * X; if (solta) planta(); } }
  const pT = new THREE.Vector3(), pA = new THREE.Vector3(), qF = new THREE.Quaternion(), qG = new THREE.Quaternion(), qP = new THREE.Quaternion();
  // no avatar completo, a mesma trava com coxa e canela dobrando até o pé
  function travaRig(s, m, p){ const co = Math.cos(m.gira), sn = Math.sin(m.gira); ['L', 'R'].forEach((L, k) => { const o = s.pernas[k], g = m.gi[k]; if (Math.abs(m.pe[k * 2]) + Math.abs(m.pe[k * 2 + 1]) + Math.abs(g) < .003) return; o[2].getWorldPosition(pT); o[2].getWorldQuaternion(qF); const wx = pT.x - p.x, wz = pT.z - p.z, qx = co * wx - sn * wz, qz = sn * wx + co * wz, x = m.pe[k * 2] + g * qz, z = m.pe[k * 2 + 1] - g * qx;
    pT.x += co * x + sn * z; pT.z += -sn * x + co * z; alcanca(o[0], o[1], o[2], pT, pA.set(sn, .15, co)); o[1].getWorldQuaternion(qP); qF.premultiply(qG.setFromAxisAngle(up, g)); o[2].quaternion.copy(qP.invert().multiply(qF)); o[2].updateMatrixWorld(true); }); }
  // boca que abre com o volume da voz e telefone na orelha direita (js/falas.js manda em p.boca e p.telefone)
  const qB = new THREE.Quaternion(), eixoB = new THREE.Vector3(0, 0, 1), pO = new THREE.Vector3(), pM = new THREE.Vector3(), MC = new THREE.Matrix4(), eC = new THREE.Euler(), celular = new THREE.InstancedMesh(new THREE.BoxGeometry(.009, .148, .07), std({ color: 0x0b0c0e, roughness: .22, metalness: .3 }), 4); celular.count = 0; celular.frustumCulled = false; celular.layers.set(CAMADA_PELE); scene.add(celular); let nCel = 0;
  function expressa(s, m, p, dt){
    m.boca = (m.boca || 0) + ((p.boca || 0) - (m.boca || 0)) * Math.min(1, dt * 22); if (s.queixo && (m.boca > .004 || s.abriu)){ s.queixo.quaternion.copy(s.queixo0).multiply(qB.setFromAxisAngle(eixoB, ABRE * m.boca)); s.queixo.updateMatrixWorld(true); s.abriu = m.boca > .004; }
    m.tel = Math.max(0, Math.min(1, (m.tel || 0) + (p.telefone ? dt : -dt) / .55)); if (m.tel <= 0 || !s.cab || p.cai > 0) return; const w = m.tel * m.tel * (3 - 2 * m.tel), sn = Math.sin(m.gira), co = Math.cos(m.gira);
    s.cab.getWorldPosition(pO); const orelha = pO.clone().add(pM.set(-co * .085 + sn * .02, .075, sn * .085 + co * .02)); s.braco[2].getWorldPosition(pM); const mao = pM.clone().lerp(orelha.clone().add(pO.set(-co * .055 + sn * .045, -.075, sn * .055 + co * .045)), w);
    alcanca(s.braco[0], s.braco[1], s.braco[2], mao, new THREE.Vector3(-co * .55 + sn * .35, -1, sn * .55 + co * .35)); if (w > .35 && nCel < 4){ MC.makeRotationFromEuler(eC.set(-.35, m.gira, .06, 'YXZ')).setPosition(orelha.x - co * .012, orelha.y - .035, orelha.z + sn * .012); celular.setMatrixAt(nCel++, MC); } }
  const poeEst = (m) => { if (ANIMA) return ANIMA.est(m, est); est.a = m.k; est.fa = m.k === PARADO ? m.t : m.f; est.b = m.k0; est.fb = m.k0 === PARADO ? m.t : m.f; est.w = m.w; return est; };
  function solta(m){ if (!m.slot) return; const s = m.slot; s.rig.visible = false; soltos[s.avatar].push(s); m.slot = null; m.pele = 0; }
  return {
    get anima(){ return ANIMA; },
    get groups(){ return groups; }, stats, avatares: AVATARS, contexto: ctx, total: todos.length, leve, mov, avatarDe,
    // pronta: a gente já pode aparecer (cedo). temPele: os avatares completos chegaram. assado: as duas coisas (é o "pronto" que os testes esperam)
    get retratos(){ return !!leve; }, get temPele(){ return temPele; }, get assado(){ return !!leve && temPele; }, pele: chegaPele, assar: async () => {}, celulasVazias: () => 0, usar(renderer, camera){ if (rua) rua.placa(renderer, camera, scene, THREE.WebGLRenderTarget); usar({ renderer, camera }); },
    sexo(i){ return AVATARS[avatarDe[i]].sexo; }, ficha(i){ return AVATARS[avatarDe[i]]; }, comPele(i){ return !!mov[i].slot && mov[i].pele > .5; }, slotDe(i){ return mov[i].slot; }, avatar(i){ return AVATARS[avatarDe[i]].nome; },
    rigBoneco(i){ const a = avatarDe[i]; if (!temPele || !fabricaRig[a]) return null; const r = fabricaRig[a](), ossos = {}; r.rig.traverse((o) => { if (o.isBone) ossos[o.name] = o; }); return { rig: r.rig, meshes: r.meshes, ossos, face: rosto(peds[i]) }; },
    soltaRig(r){ scene.remove(r.rig); for (const m of r.meshes) if (m.skeleton) m.skeleton.dispose(); },
    vRapida(i){ return Math.max(leve.tabs[avatarDe[i]][RAPIDO].v, leve.tabs[avatarDe[i]][ANDA].v) * peds[i].sc; }, altura(i){ return 1.78 * peds[i].sc; },
    passos(){ return AVATARS.map((x, a) => ({ nome: x.nome, passo: leve.tabs[a].slice(0, 2).map((t) => +t.v.toFixed(3)) })); },
    // na passada do reflexo do chão não há avatar completo (camada 1): todo mundo entra na versão mais leve, só ali
    reflexo(dentro){ leve.reflexo(dentro); },
    update(dt, cam, nAtivos){
      const n = Math.min(nAtivos ?? peds.length, peds.length), cx = cam ? cam.position.x : 0, cz = cam ? cam.position.z : 0, cy = cam ? cam.position.y : 0;
      if (cam){ pv.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); fr.setFromProjectionMatrix(pv); }
      // 1) quem tem direito ao avatar completo: até 12 m (sai aos 14,5 m) e no campo de visão; ficam os 16 mais próximos
      cand.length = 0; quer.fill(0);
      if (temPele && cam && cy < 30){ for (let i = 0; i < n; i++){ const p = peds[i], dx = p.x - cx, dz = p.z - cz, d2 = (dx * dx + dz * dz) * (p.gente && p.gente.policial ? .16 : 1), lim = mov[i].slot ? SAIDA : PERTO; if (d2 > lim * lim || p.boneco) continue; esf.center.set(p.x, groundH(p.x, p.z) + 1, p.z); if (!fr.intersectsSphere(esf)) continue; cand.push([d2 * (mov[i].slot ? .72 : 1), i]); }
        cand.sort((a, b) => a[0] - b[0]); for (let k = 0; k < Math.min(MAXPELE, cand.length); k++) quer[cand[k][1]] = 1; }
      nCel = 0; leve.comeca(); const [L0, L1] = leve.niveis; let np = 0, naTela = 0;
      for (let i = 0; i < n; i++){
        const p = peds[i], m = anda(p, i, dt, i % 2); if (p.boneco){ solta(m); continue; }
        const dx = p.x - cx, dz = p.z - cz, d = Math.hypot(dx, dz), y = groundH(p.x, p.z), a = avatarDe[i]; if (d > LONGE && !m.slot) continue;
        if (quer[i] && !m.slot && soltos[a]) m.slot = soltos[a].pop() || soltos[a].nova();
        if (m.slot){ m.pele = Math.max(0, Math.min(1, m.pele + (quer[i] ? dt : -dt) / .3)); if (m.pele <= 0 && !quer[i]) solta(m); }
        const e = poeEst(m);
        if (m.slot && m.pele > 0){ const s = m.slot, w1 = e.w, pesos = [0, 0, 0], q3 = s.rig; np++; const novo = ANIMA && ANIMA.perto(s, m, p, i, dt, y, a, cam);
          if (!novo){ if (ANIMA) e.a = e.b = PARADO; pesos[e.a] += 1 - w1; pesos[e.b] += w1; for (let k = 0; k < 3; k++){ s.acoes[k].setEffectiveWeight(pesos[k]); if (pesos[k] > 0) s.acoes[k].time = leve.instante(a, k, k === PARADO ? m.t : m.f); } s.mixer.update(0); }
          if (p.cai > 0){ q.setFromAxisAngle(up, p.caiYaw || 0); q3.quaternion.copy(q.multiply(qCai.setFromAxisAngle(eixoX, p.cai * 1.5708))); q3.position.set(p.x, y + .14 * p.cai, p.z); }      // caído: deitado no rumo da pancada (queda simples)
          else if (!novo){ q3.quaternion.setFromAxisAngle(up, m.gira); q3.position.set(p.x, y, p.z); }
          q3.scale.setScalar(p.sc); q3.visible = true; q3.updateMatrix(); q3.updateMatrixWorld(true); if (!novo && !(p.cai > 0)) travaRig(s, m, p); expressa(s, m, p, dt); for (const o of s.meshes) if (o.instanceColor.array[0] !== m.pele){ o.instanceColor.array.fill(m.pele); o.instanceColor.needsUpdate = true; } }
        if (cam){ esf.center.set(p.x, y + 1, p.z); esf.radius = 3; const fora = !fr.intersectsSphere(esf); esf.radius = 1.6; if (fora) continue; }      // fora da câmera: a vida continua, o desenho não
        if (m.pele < 1){ const cai = p.cai || 0, cy2 = p.caiYaw || 0, some = d > LONGE - 12 ? Math.min(.98, (d - LONGE + 12) / 12) : m.pele; naTela++;
          const w = (d - TROCA + 2.5) / 5;      // entre os dois níveis leves, 5 m com os dois pontilhados
          if (w <= 0) leve.poe(L0, p.x, y, p.z, m.gira, e, a, p.sc, some, cai, cy2, m.pe, m.gi); else if (w >= 1) leve.poe(L1, p.x, y, p.z, m.gira, e, a, p.sc, some, cai, cy2, m.pe, m.gi);
          else { leve.poe(L0, p.x, y, p.z, m.gira, e, a, p.sc, w, cai, cy2, m.pe, m.gi); leve.poe(L1, p.x, y, p.z, m.gira, e, a, p.sc, -w, cai, cy2, m.pe, m.gi); } }
      }
      for (let i = n; i < peds.length; i++) if (mov[i].slot) solta(mov[i]);
      if (ANIMA) ANIMA.depois(n, dt, cam);
      leve.fecha(); celular.count = nCel; celular.instanceMatrix.needsUpdate = true;
      // quem está perto entra de novo no fim da lista, na versão mais leve, só para o reflexo do chão
      for (let i = 0; i < n; i++){ const p = peds[i], m = mov[i]; if (p.boneco) continue; const d = Math.hypot(p.x - cx, p.z - cz); if (d < TROCA + 2.5){ if (cam){ esf.center.set(p.x, 1, p.z); esf.radius = 3; const fora = !fr.intersectsSphere(esf); esf.radius = 1.6; if (fora) continue; } } if (d < TROCA + 2.5) leve.poe(L1, p.x, groundH(p.x, p.z), p.z, m.gira, poeEst(m), avatarDe[i], p.sc, 0, p.cai || 0, p.caiYaw || 0, m.pe, m.gi); }
      leve.termina(); stats.perto = np; stats.longe = naTela; stats.grupos = np; stats.ossos = np; stats.naTela = naTela;
    },
  };
}
