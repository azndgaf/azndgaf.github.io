// Monta tudo: renderizador, pós-processamento, qualidade dinâmica, jogador (a pé e drone), som e o laço principal.
import { Amplia } from './amplia.js?v=71';
import { criaMedida } from './medida.js?v=71';
import { criaGuarda, criaEnsaio } from './naotrava.js?v=71';
import { Luz, postesTravessa, poste, lampada, farol, giroflex } from './luz/luz.js?v=71';
import { PANO } from './city.js?v=71';
import { halos, lamps, STREETS, glow, inStreet } from './shared.js?v=71';
import { QUADRAS } from './quadras.js?v=71';
import { ligaLuz } from './env.js?v=71';
import { criaFila } from './luz/fila.js?v=71';
import { makeSunShadow } from './shadow.js?v=71';
import { THREE, L, PARK, METRO, NOISE, FOG, U, boxes, trees, groundH, std, vendedores, JAN, MUNDO } from './shared.js?v=71';
import { makeEnv, MODES } from './env.js?v=71';
import { pedeTodosCeus, assetsReady, pbr } from './assets.js?v=71';
import { buildCity, vents, updateTrees, atualizaBlocos, BLOCOS } from './city.js?v=71';
import { makeGround } from './ground.js?v=71';
import { makeAtmosphere } from './atmos.js?v=71';
import { makeLife } from './life.js?v=71';
import { fazMotoristas } from './motoristas.js?v=71';
import { fazVozes } from './vozes.js?v=71';
import { fazCorpo, LIGADA as ANIMA_LIGADA } from './anima/jogador.js?v=71';
import { livre as raioLivre, braco, PE, semGente, medeCarro } from './camera3.js?v=71';
import * as ABRE from './abertura.js?v=71';
import { fazDica } from './dica.js?v=71';
import { UI } from './interface/ponte.js?v=71'; window.__UI = UI;
import { fazDialogo } from './dialogo.js?v=71';
import { MOTOR } from './motor.js?v=71';
import { fazFalas, NOMES } from './falas.js?v=71';
import { fazCampo } from './vozes_campo.js?v=71';
import { fazDirigir } from './dirigir.js?v=71';
import { montaRua } from './som_carro.js?v=71';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { SMAAPass } from 'three/addons/postprocessing/SMAAPass.js';

const T0 = performance.now();
const STILL = !!window.__STILL__;
const SEMDESENHO = new URLSearchParams(location.search).has('semdesenho');
const $ = (id) => document.getElementById(id);
const clamp = THREE.MathUtils.clamp;
// parâmetros de teste no endereço: ?ir= ?x= ?y= ?z= ?yaw= ?pitch= ?drone= ?modo= ?hora= ?q= ?res= ?auto= ?entrar= ?hud= ?debug= ?bench= ?mouse=livre
const Q = new URLSearchParams(location.search), qn = (k) => (Q.get(k) !== null && Q.get(k) !== '' && isFinite(+Q.get(k)) ? +Q.get(k) : null);
const mouseFree = Q.get('mouse') === 'livre';
let toastT = 0;
function toast(msg, sec = 4){ const el = $('toast'); el.textContent = msg; el.style.opacity = 1; clearTimeout(toastT); toastT = setTimeout(() => { el.style.opacity = 0; }, sec * 1000); }

/* ---------- renderizador e cena ---------- */
const canvas = $('c');
let renderer;
try { renderer = new THREE.WebGLRenderer({ canvas, antialias: false, powerPreference: 'high-performance' }); }
catch (e) { $('err').style.display = 'block'; $('go').disabled = true; throw e; }
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.info.autoReset = false;        // contagem de draw calls somada entre todas as passadas do quadro
const scene = new THREE.Scene();
// a cena em si nunca se move: sem isto, three.js recalcula a posição de TODOS os objetos (inclusive os 3.800 ossos dos avatares) a cada passada de desenho
scene.matrixAutoUpdate = false;
scene.fog = new THREE.FogExp2(FOG.clone(), U.fogDensity.value);
const camera = new THREE.PerspectiveCamera(62, 1, 0.15, 3200);
camera.layers.enable(1); camera.layers.enable(2); camera.layers.enable(3);
const hemi = new THREE.HemisphereLight(new THREE.Color(0.34, 0.25, 0.27), new THREE.Color(0.05, 0.05, 0.07), 0.5);
scene.add(hemi);
const bolt = new THREE.DirectionalLight(new THREE.Color(0.7, 0.78, 1.0), 0);
bolt.position.set(-120, 300, 80); scene.add(bolt);
const sun = new THREE.DirectionalLight(0xffffff, 0); scene.add(sun);
const sombra = { update(){}, desenhos: 0 };       // só para brilho especular de dia (lataria, vidro)

buildCity(scene, camera);
const { ground, GU } = makeGround(scene);
const PLACA = (() => { let nome = ''; try { const gl = renderer.getContext(), e = gl.getExtension('WEBGL_debug_renderer_info'); nome = String(gl.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : gl.RENDERER) || ''); } catch (err) { /* sem nome */ }
  const forcada = new URLSearchParams(location.search).get('placa');       // só para teste: ?placa=integrada ou ?placa=dedicada
  const tipo = forcada || (/SwiftShader|llvmpipe|Software|Basic Render/i.test(nome) ? 'software' : /NVIDIA|GeForce|RTX|GTX|Quadro|Radeon (RX|Pro)|Radeon\s+\w*\s*\d{4}|Arc(\(TM\))? [AB]\d{3}/i.test(nome) ? 'dedicada' : /Intel|Iris|UHD|HD Graphics|Arc|Radeon\(TM\) Graphics|Vega|Adreno|Mali|PowerVR|Apple/i.test(nome) ? 'integrada' : 'desconhecida');
  const partes = nome.replace(/^ANGLE \((.*)\)$/, '$1').split(/,\s+/), curto = (partes[1] || partes[0] || '').replace(/\s*\(0x[0-9A-Fa-f]+\)/g, '').replace(/\s+(Direct3D|D3D|OpenGL|vs_\d).*$/i, '').trim().slice(0, 90) || 'não informada pelo navegador';
  return { nome, curto, tipo, integrada: tipo === 'integrada' }; })();
const comMasp = Q.get('masp') === 'novo' || (Q.get('masp') !== 'antigo' && !matchMedia('(pointer:coarse)').matches && (PLACA.tipo === 'dedicada' || PLACA.tipo === 'desconhecida'));
// o museu novo leva alguns segundos para ser montado: até lá um véu cobre o buraco. Se falhar, a página volta com o antigo
const VELA = comMasp && !window.__STILL__ ? (() => { const e = document.createElement('div'); e.id = 'vela'; const artes = ['metro', 'elevado', 'farol', 'boteco', 'feirante', 'rio']; e.style.backgroundImage = `linear-gradient(0deg, rgba(10,12,15,.82), rgba(10,12,15,.12) 55%), url(assets/abertura/arte-${artes[Math.floor(Math.random() * artes.length)]}.webp)`; e.innerHTML = '<span>Montando a avenida</span><i><b></b></i>'; e.dataset.p = 0; e.vai = (p) => { p = Math.max(+e.dataset.p, Math.min(1, p)); e.dataset.p = p; e.querySelector('b').style.transform = `scaleX(${p})`; }; document.body.prepend(e); return e; })() : null;
// ---------- Augusta nova (campo/obra), atrás de ?augusta=nova: a primeira quadra, da Paulista à Luís Coelho ----------
const comAugusta = Q.get('augusta') === 'nova' || (Q.get('augusta') !== 'antiga' && comMasp);      // v66: padrão junto com o MASP novo; ?augusta=antiga volta
const augusta = comAugusta ? await (await import('../obra/js/augusta.js?v=71')).prepara({ THREE, scene, S: await import('./shared.js?v=71') }) : null; window.__augusta = augusta;
// ---------- MASP novo (campo/obra), atrás de ?masp=novo: tira da cena o trecho antigo antes de o resto ler colisão e luzes ----------
const maspNovo = comMasp ? await import('../obra/js/encaixe.js?v=71') : null; let obra = null, obraTrocas = -1, obraFirme = false, luzObra = null;
if (maspNovo){ const S = await import('./shared.js?v=71'); window.__limpou = maspNovo.limpa({ THREE, scene, boxes: S.boxes, trees: S.trees, halos: S.halos, caixas: await (await fetch('obra/dados/masp-caixas.json')).json() }); for (let i = lamps.length - 1; i >= 0; i--) if (lamps[i][0] > -112 && lamps[i][0] < 200) lamps.splice(i, 1); for (const l of await (await fetch(new URL('./luz/masp-luzes.json', import.meta.url))).json()) if (l.dir && l.y > 8.5) S.halos.push(Object.assign([l.x, l.y - .12, l.z, 1, .97, .9, 2.6, 0], { semLuz: true })); }
// física do MASP novo (campo/fisica/masp.js): só quando o MASP novo está ligado
if (window.__limpou){ const [F, S] = await Promise.all([import('./f_masp.js?v=71'), import('./shared.js?v=71')]); S.boxes.push(...F.caixasDoMasp([])); S.ligaAltura(F.alturaMasp); window.__maspFisica = F; }
const atmos = makeAtmosphere(scene, vents);
const life = makeLife(scene, GU, atmos);

/* ---------- luz (js/luz/, do diretor de iluminação) ---------- */
const filaGL = criaFila(renderer);
const BRILHO_LOJA = { lojas: 1, departamento: 1, lobby: .45, classica: .2, pilotis: .25, cego: .04, tapume: .03, casa: .12 };
const luzTrav = postesTravessa(scene, STREETS, { material: std({ color: 0x55585c, roughness: .6, metalness: .5 }), vidro: glow(9, 4.4, 1.3) });
const luz = new Luz({ area: comAugusta ? { prof: 480 } : undefined,      /* z de -160 a 320: a Augusta vai ate 286 */ renderer, scene, camera, U, qualidade: touch0() ? 'baixa' : 'alta',
  pegaLuzes(){ const l = lamps.map(([x, z]) => poste(x, z)).concat(luzTrav); for (const h of halos){ const [x, y, z, r, g, b, t, pisca] = h; if (h.semLuz || pisca || y > 12 || Math.abs(y - 10.22) < .01 || z < -110 || z > 66 || x < -345 || x > 950) continue; const m = Math.max(r, g, b), f = t * .9; l.push(lampada(x, Math.max(y - .2, .6), z, [r * f, g * f, b * f], Math.min(13, 4 + t * 2.2))); } return l; },
  loja(x, s){ for (const q of QUADRAS) if ((q.lado > 0) === (s > 0) && x >= q.x0 && x < q.x1) return BRILHO_LOJA[q.tipo] ?? .8; return .8; } });
ligaLuz(luz); PANO.value = luz.ceu.pano.texture; U.shOn.value = 0; scene.updateMatrixWorld(true); luz.assa(); window.__luz = luz; luz.assado(new URL(maspNovo ? './luz/masp-15' : './luz/vao-15', import.meta.url).href).catch((e) => console.warn('Luz: ' + e.message));
// ---------- Interiores (campo/interiores), com ?interior=novo ----------
const INT = maspNovo && Q.get('interior') !== 'nao' ? await import('../interiores/jogo/vao.js?v=71') : null; let interior = null;      // o resto só baixa depois que o jogo abre
if (maspNovo) window.__obraPronta = (async () => { const [{ criaObra }, { lit }, dados] = await Promise.all([import('../obra/js/carga.js?v=71'), import('./shared.js?v=71'), fetch('obra/dados/masp.json').then((r) => r.json())]);
  const o = await criaObra({ THREE, scene, base: 'obra/', dados: maspNovo.recorta(dados), lit, tam: 1024, camada: 2, espelho: { tex: GU.tDiffuse, matriz: GU.textureMatrix, inversa: ground.matrixWorld.clone().invert(), forca: GU.uEspelho, carros: GU.uCars, nCarros: GU.uCarCount, camera } }); o.mat.recorte.userData.sombra = 1; const corte = o.mat.sombraRecorte.clone(); corte.uniforms = o.mat.sombraRecorte.uniforms; corte.colorWrite = false; o.sombraFolha = corte;
  try { const { vesteObra } = await import('../letreiros/masp/obra.js?v=71'); await vesteObra(THREE, o); } catch (e){ console.warn('vesteObra', e); } try { const { vesteFolha } = await import('../letreiros/folha/folha.js?v=71'); await vesteFolha(THREE, o); } catch (e){ console.warn('vesteFolha', e); } (await import('./luz/obra.js?v=71')).vesteLuz(THREE, o, { ground, GU }); luzObra = await (await fetch(new URL('./luz/masp-luzes.json', import.meta.url))).json(); if (INT) INT.fura(o); try { await o.aquece(renderer, camera); } catch {} obra = window.__obra = o; return o; })();
if (augusta) window.__augustaPronta = (async () => { const irma = await Promise.resolve(window.__obraPronta).catch(() => null), { lit } = await import('./shared.js?v=71'); return augusta.monta({ lit, renderer, camera, U, irma, luz }); })();
if (maspNovo){ const t0 = performance.now(), tira = () => { if (VELA){ VELA.classList.add('sai'); setTimeout(() => VELA.remove(), 900); } window.__maspMs = Math.round(performance.now() - t0); };
  const anda = VELA && setInterval(() => VELA.isConnected ? VELA.vai(+VELA.dataset.p + (.9 - VELA.dataset.p) * .012) : clearInterval(anda), 120);      // barra: anda sozinha até 90% e fecha quando o museu existe
  window.__obraPronta.then((o) => { let firme = 0; if (VELA) VELA.vai(.55); const id = setInterval(() => { try { o.atualiza(camera.position, .1); if (o.pronta(camera.position)){ firme++; if (VELA) VELA.vai(.9 + firme / 240); } if (firme > 24 || performance.now() - t0 > 90000){ clearInterval(id); requestAnimationFrame(() => requestAnimationFrame(tira)); } } catch (e){ clearInterval(id); console.error('MASP', e); tira(); } }, 60); })
    .catch((e) => { console.error('O MASP novo não montou; volto com o antigo:', e); const u = new URL(location.href); u.searchParams.set('masp', 'antigo'); location.replace(u); }); }
function touch0(){ return matchMedia('(pointer:coarse)').matches; }
function luzesDoTransito(){ const L = luz.vivas; L.length = 0; if (U.lampOn.value < .02) return; for (const c of life.vehicles){ let x = c.x, z = c.z, dx, dz, y = 0; if (c.din && c.fis){ const e = c.fis.elements; x = e[12]; z = e[14]; y = Math.max(0, e[13] - .6); dx = e[0]; dz = e[2]; const g = Math.hypot(dx, dz) || 1; dx /= g; dz /= g; } else { if (c.fora) continue; dx = c.ux !== undefined ? c.ux * (c.dir || 1) : (c.dir || 1); dz = c.uz !== undefined ? c.uz * (c.dir || 1) : 0; } const lon = Math.hypot(x - camera.position.x, z - camera.position.z); if (lon > 230) continue; const m = (c.len || 4) / 2 + .06;
  if (lon < 34 && (c.len || 4) > 3) for (const s of [-.6, .6]) L.push(farol(x + dx * m - dz * s, .7 + y, z + dz * m + dx * s, dx, dz, .55)); else L.push(farol(x + dx * m, .72 + y, z + dz * m, dx, dz)); if (lon < 60) L.push(farol(x - dx * m, .8 + y, z - dz * m, -dx, -dz, (c.v ?? 5) < 1.5 || c.brake ? 1 : .35, true)); } }

/* ---------- pós-processamento ---------- */
const touch = matchMedia('(pointer:coarse)').matches;
const composer = new EffectComposer(renderer, Object.assign(new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: PLACA.tipo === 'dedicada' && new URLSearchParams(location.search).get('msaa') !== '0' ? 4 : 0 }), { depthTexture: new THREE.DepthTexture(4, 4, THREE.UnsignedIntType) }));      // sem MSAA: no teste real ele custava 12 dos 20 ms; o serrilhado é tratado pelo SMAA no fim
composer.addPass(new RenderPass(scene, camera));
// limita o brilho máximo antes do bloom, para um farol colado na câmera não estourar a tela inteira
composer.addPass(new ShaderPass({ uniforms: { tDiffuse: { value: null } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `uniform sampler2D tDiffuse; varying vec2 vUv;
    // ponto inválido (NaN ou infinito) em QUALQUER canal: olha os bits, porque no Direct3D max() devolve o canal válido e o ponto ruim passava, o bloom espalhava e a tela apagava (v63, achado pela Direção na RTX 2060)
    bool ruim(vec3 c){ return any(greaterThanEqual(floatBitsToUint(c) & 0x7fffffffu, uvec3(0x7f800000u))); }
    void main(){ ivec2 p = ivec2(gl_FragCoord.xy), T = textureSize(tDiffuse, 0) - 1; vec3 c = texelFetch(tDiffuse, clamp(p, ivec2(0), T), 0).rgb;
      if(ruim(c)){ vec3 s = vec3(0.); float n = 0.; for(int k = 0; k < 4; k++){ ivec2 d = k == 0 ? ivec2(2,0) : k == 1 ? ivec2(-2,0) : k == 2 ? ivec2(0,2) : ivec2(0,-2); vec3 v = texelFetch(tDiffuse, clamp(p + d, ivec2(0), T), 0).rgb; if(!ruim(v)){ s += v; n += 1.; } } c = n > 0. ? s/n : vec3(0.); }
      c = clamp(c, vec3(0.), vec3(1e4)); float m = max(c.r,max(c.g,c.b)); gl_FragColor = vec4(m > 5. ? c*(5./m) : c, 1.); }` }));
const bloomPass = new UnrealBloomPass(new THREE.Vector2(256, 256), 0.42, 0.75, 1.0); composer.addPass(bloomPass);
const fx = new ShaderPass({
  uniforms: { tDiffuse: { value: null }, uTime: { value: 0 }, uAspect: { value: 1 }, uDrops: { value: 1 }, uRes: { value: new THREE.Vector2(1, 1) }, uBlur: { value: new THREE.Vector2() }, uSharp: { value: .2 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: NOISE + `uniform sampler2D tDiffuse; uniform float uTime, uAspect, uDrops, uSharp; uniform vec2 uRes, uBlur; varying vec2 vUv;
    vec2 drop(vec2 uv, float sc, float t){
      vec2 g = uv*vec2(uAspect,1.)*sc; vec2 id = floor(g), f = fract(g)-.5; float n = hash21(id);
      if(n < .82) return vec2(0.);
      float life = fract(t*.06*(.5+n)+n*7.); vec2 c = (vec2(hash21(id+3.1),hash21(id+7.7))-.5)*.5; c.y -= life*life*.3;
      float r = mix(.07,.15,hash21(id+1.3)); vec2 d = f-c; d.y *= .85;
      return d*vec2(1./uAspect,1.)/sc*.85*smoothstep(r,r*.3,length(d))*smoothstep(1.,.8,life)*smoothstep(0.,.04,life);
    }
    void main(){
      vec2 uv = vUv - (drop(vUv,6.,uTime) + drop(vUv+3.7,11.,uTime*1.3))*uDrops;
      vec2 c = uv-.5; float r2 = dot(c,c); vec2 ca = c*r2*.0007;
      vec3 col = vec3(texture2D(tDiffuse,uv-ca).r, texture2D(tDiffuse,uv).g, texture2D(tDiffuse,uv+ca).b);
      // nitidez: realça a diferença para os quatro vizinhos, sem passar do mais claro nem do mais escuro deles
      vec2 px = 1./uRes; vec3 a = texture2D(tDiffuse,uv+vec2(px.x,0.)).rgb, b = texture2D(tDiffuse,uv-vec2(px.x,0.)).rgb, c2 = texture2D(tDiffuse,uv+vec2(0.,px.y)).rgb, d2 = texture2D(tDiffuse,uv-vec2(0.,px.y)).rgb;
      col = clamp(col + (col*4.-a-b-c2-d2)*uSharp, min(col,min(min(a,b),min(c2,d2))), max(col,max(max(a,b),max(c2,d2))));
      // borrão de movimento da câmera, só quando ligado nas opções
      vec2 mb = uBlur;
      if(dot(mb,mb) > 1e-7) col = (col + texture2D(tDiffuse,uv+mb).rgb + texture2D(tDiffuse,uv-mb).rgb + texture2D(tDiffuse,uv+mb*.5).rgb + texture2D(tDiffuse,uv-mb*.5).rgb)*.2;
      float l = dot(col, vec3(.2126,.7152,.0722));
      col = mix(col*vec3(.9,1.,1.1), col*vec3(1.03,.995,.98), smoothstep(.04,.7,l));   // sombras frias, luzes quase neutras
      col *= 1.-r2*.8;
      col += (hash21(vUv*uRes+fract(uTime)*37.)-.5)*.009;
      gl_FragColor = vec4(max(col,0.),1.);
    }`,
});
composer.addPass(fx);
composer.addPass(new OutputPass());
for (const p of composer.passes.slice(1)) p.enabled = false; composer.insertPass(luz.revela, 1);      // limitador, bloom, efeitos e saída antigos dão lugar à revelação
const smaa = new SMAAPass(4, 4); composer.addPass(smaa); const amplia = new Amplia(), AMPLIA = PLACA.tipo === 'dedicada' ? new URLSearchParams(location.search).get('amplia') !== '0' : new URLSearchParams(location.search).get('amplia') === '1'; composer.addPass(amplia); let prInt = 1;
// o MSAA serve só ao desenho da cena, que cai sempre em renderTarget2 (a troca volta ao começo a cada quadro): os efeitos de tela cheia não pagam por ele
composer.renderTarget1.samples = 0; { const base = composer.render.bind(composer); composer.render = (dt) => { composer.writeBuffer = composer.renderTarget1; composer.readBuffer = composer.renderTarget2; base(dt); }; }
                       // anti-serrilhado sobre a imagem final

/* ---------- hora e tempo: Noite de chuva, Ao vivo e modos de teste ---------- */
const env = makeEnv({ renderer, scene, hemi, sun, bloom: bloomPass, onText(o){
  $('wx-t').textContent = o.titulo; $('wx-l').textContent = o.linha; $('wx-f').textContent = o.fonte;
  if (o.mudou && entered && !UI.quieto) toast(`Mudando para ${MODES[o.mode].nome}: a luz muda aos poucos, em alguns segundos`, 4);
  document.querySelectorAll('#modes [data-m]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.m === o.mode)));
  const sel = $('teste'); sel.value = o.mode in MODES && o.mode !== 'noite' && o.mode !== 'vivo' ? o.mode : '';
} });
document.querySelectorAll('#modes [data-m]').forEach((b) => b.addEventListener('click', () => env.setMode(b.dataset.m)));
$('teste').addEventListener('change', (e) => { env.setMode(e.target.value || 'noite'); e.target.blur(); });

/* ---------- qualidade e resolução dinâmica ---------- */
// budget = pixels da imagem interna a 100%. O teto é 1080p (2,07 megapixels) mesmo em monitor de alta densidade:
// acima disso a imagem é ampliada pelo navegador, com um filtro de nitidez no último passe.
const QUAL = { low: { budget: 0.95e6, refl: 512, rs: .33, aa: 0, taps: 4, rain: .3, drops: 0, cars: 16, trees: 26 }, med: { budget: 1.45e6, refl: 768, rs: .4, aa: 1, taps: 6, rain: .6, drops: 1, cars: 34, trees: 36 }, ultra: { budget: 2.07e6, refl: 896, rs: .38, aa: 1, taps: 9, rain: 1, drops: 1, cars: 34, trees: 46 } };
// placa de vídeo detectada (recado CQ): toda medição passa a vir com a máquina junto, e a placa integrada entra em Média com a resolução limitada (meta: 30 quadros estáveis);
// a dedicada entra em Ultra (meta: 12 ms de GPU). O nome vem do próprio navegador; a classificação é pelo nome, então placa que eu não reconheço fica como antes (Ultra, com a qualidade automática cuidando)
const META = PLACA.integrada ? { gpuPesado: 31, gpuFolgado: 24, gpuAlvo: 26, fpsPesado: 27, fpsFolgado: 40, teto: 'med', resMax: .8, texto: 'meta: 30 quadros estáveis em Média, resolução até 80%' }
  : { gpuPesado: 14, gpuFolgado: 10.5, gpuAlvo: 12, fpsPesado: 57, fpsFolgado: 59, teto: 'ultra', resMax: 1, resIni: PLACA.tipo === 'dedicada' ? .75 : 1, texto: 'meta: GPU até 12 ms no Ultra' };
if (PLACA.tipo === 'dedicada'){ QUAL.ultra.budget = 4.9e6; QUAL.ultra.refl = 1280; } window.__placa = PLACA; const RES_MIN = PLACA.integrada ? .6 : PLACA.tipo === 'dedicada' ? .66 : .78;      // piso da resolução automática: abaixo disso a imagem embaça mais do que a troca de qualidade
let quality = touch ? 'low' : META.teto, resScale = META.resIni ?? META.resMax, manualQ = false, fixedRes = null;
const QNAME = { low: 'Baixa', med: 'Média', ultra: 'Ultra' };
function resize(){
  const w = Math.max(innerWidth, 2), h = Math.max(innerHeight, 2), q = QUAL[quality];
  const pr = Math.min(devicePixelRatio || 1, Math.sqrt(q.budget / (w * h))) * resScale;
  const prT = Math.min(devicePixelRatio || 1, Math.sqrt(8.3e6 / (w * h))), amp = AMPLIA && pr < prT * .97, prC = amp ? prT : pr; prInt = pr; amplia.enabled = amp; const cv = renderer.domElement;      // a tela fica na resolução cheia; o que muda é a imagem de dentro
  if (Math.abs(renderer.getPixelRatio() - prC) > 1e-4 || cv.width !== Math.floor(w * prC) || cv.height !== Math.floor(h * prC)){ renderer.setPixelRatio(prC); renderer.setSize(w, h, false); } composer.setPixelRatio(pr); composer.setSize(w, h);
  bloomPass.setSize(Math.round(w * pr / 2), Math.round(h * pr / 2));       // brilho em meia resolução
  luz.qualidade(window.__luzQ || quality);
  smaa.enabled = !!q.aa && !desligadas.includes('aa');
  camera.aspect = w / h; camera.updateProjectionMatrix();
  // reflexo em meia resolução da tela: o borrão do asfalto esconde a diferença e o custo cai pela metade
  const rw = Math.max(256, Math.min(q.refl, Math.round(w * pr * q.rs))); ground.getRenderTarget().setSize(rw, Math.max(128, Math.round(rw * Math.min(1, h / w))));
  U.pscale.value = h * pr / (2 * Math.tan(camera.fov * Math.PI / 360));
  fx.uniforms.uAspect.value = w / h; fx.uniforms.uRes.value.set(w * pr, h * pr);
  fx.uniforms.uSharp.value = .16 + .3 * clamp(1 - pr / (devicePixelRatio || 1), 0, 1);       // mais nitidez quanto mais a imagem é ampliada
  GU.uTaps.value = q.taps; GU.uCarCount.value = q.cars; applyRain();
  document.querySelectorAll('#tools [data-q]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.q === quality)));
  $('auto').setAttribute('aria-pressed', String(!manualQ)); $('auto').textContent = manualQ ? 'Travado' : 'Auto';
}
// chuva: a quantidade de riscos e as gotas na lente seguem a intensidade do tempo atual
let rainShown = -1;
function applyRain(){ const q = QUAL[quality], r = U.rain.value; rainShown = r; atmos.setRain(q.rain, r); fx.uniforms.uDrops.value = q.drops * THREE.MathUtils.smoothstep(r, .05, .4); }
addEventListener('resize', resize);
// clicar num preset trava a qualidade nele; "Auto" devolve o ajuste automático (que sempre avisa na tela quando muda)
function setQuality(q, lock){ if (!QUAL[q]) return; quality = q; if (lock !== undefined) manualQ = lock; resScale = fixedRes ?? (manualQ ? 1 : META.resIni ?? META.resMax); resize(); }
document.querySelectorAll('#tools [data-q]').forEach((b) => b.addEventListener('click', () => { setQuality(b.dataset.q, true); toast(`Qualidade travada em ${QNAME[quality]}`); }));
$('auto').addEventListener('click', () => { manualQ = !manualQ; resize(); toast(manualQ ? `Qualidade travada em ${QNAME[quality]}` : 'Qualidade automática ligada: se o fps cair, ela baixa e avisa aqui'); });

/* ---------- jogador ---------- */
const EYE = 1.6;
// pontos de teleporte (teclas 1 a 5 ou os botões do topo)
const SPOTS = {
  masp: [-16, EYE + L.SWH, -19.5, -2.72, .12, 0], vao: [-30, EYE + L.SWH, 30, -1.75, .1, 0], fiesp: [-246, EYE + L.SWH, 19, .35, .5, 0],
  trianon: [8, EYE + L.SWH, -19, .35, .1, 0], aerea: [160, 150, -70, 1.2, -.6, 1], augusta: augusta ? [577.4, EYE + L.SWH, 21.5, 2.98, -.02, 0] : [552, EYE + L.SWH, -18.5, -2.2, .1, 0],
};
const P = new THREE.Vector3(...SPOTS.masp.slice(0, 3)); let yaw = SPOTS.masp[3], pitch = SPOTS.masp[4], roll = 0, fly = false, entered = false;
const keys = {}, vel = new THREE.Vector3(); let yawRate = 0, lastYaw = yaw;
if (INT){ INT.seca(THREE, scene); INT.depois(async () => ({ THREE, scene, camera, renderer, composer, S: await import('./shared.js?v=71'), U, env, luz, fx, P, vel, som: () => (AC && soundOn && AC.state === 'running' ? { AC, saida: geral } : null), vista: { get yaw(){ return yaw; }, set yaw(k){ yaw = lastYaw = k; }, get pitch(){ return pitch; }, set pitch(k){ pitch = k; }, get voa(){ return fly; } } })).then((q) => { interior = q; }).catch((e) => console.error('Interiores não carregaram:', e)); }
function collide(p, flying){
  if (interior && !flying && interior.empurra(p)) return;      // dentro de um interior quem empurra é a planta dele
  const r = flying ? 1.1 : .42;
  for (const b of boxes){
    if (!flying && (b[5] || 0) > 2) continue;
    if (flying && (p.y > b[4] + .8 || p.y < (b[5] || 0) - .8)) continue;
    if (p.x > b[0] - r && p.x < b[1] + r && p.z > b[2] - r && p.z < b[3] + r){
      const d = [p.x - (b[0] - r), (b[1] + r) - p.x, p.z - (b[2] - r), (b[3] + r) - p.z], top = flying ? b[4] + .8 - p.y : 1e9, m = Math.min(...d, top);
      if (m === top){ p.y = b[4] + .8; if (vel.y < 0) vel.y = 0; }
      else if (m === d[0]){ p.x = b[0] - r; vel.x = Math.min(vel.x, 0); } else if (m === d[1]){ p.x = b[1] + r; vel.x = Math.max(vel.x, 0); }
      else if (m === d[2]){ p.z = b[2] - r; vel.z = Math.min(vel.z, 0); } else { p.z = b[3] + r; vel.z = Math.max(vel.z, 0); }
    }
  }
  // árvores: a pé bate no tronco; o drone é empurrado para fora da copa
  for (const t of trees){
    const dx = p.x - t[0], dz = p.z - t[1], rr = flying ? t[2] + .7 : .5; if (Math.abs(dx) > rr || Math.abs(dz) > rr) continue;
    if (flying && (p.y < t[3] - .8 || p.y > t[4] + .8)){
      if (p.y < t[3] - .8 && Math.hypot(dx, dz) < .9){ const d = Math.hypot(dx, dz) || 1e-3; p.x = t[0] + dx / d * .9; p.z = t[1] + dz / d * .9; }
      continue;
    }
    const d = Math.hypot(dx, dz); if (d >= rr) continue;
    if (flying && t[4] + .8 - p.y < rr - d){ p.y = t[4] + .8; if (vel.y < 0) vel.y = 0; }
    else { const k = d || 1e-3; p.x = t[0] + dx / k * rr; p.z = t[1] + dz / k * rr; if (flying) vel.multiplyScalar(.6); }
  }
}
function goTo(name){ const s = SPOTS[name]; if (!s) return; if (dirigir.dirigindo){ toast('Saia do carro (F, com ele parado) para usar o teleporte.', 3); return; } P.set(s[0], s[1], s[2]); yaw = lastYaw = s[3]; pitch = s[4]; fly = !!s[5]; vel.set(0, 0, 0); roll = 0; canvas.focus(); }
const stick = { id: -1, x: 0, y: 0, ox: 0, oy: 0 }, look = { id: -1, x: 0, y: 0 };
/* ---------- tecla I (recado DC 3): mostra, em cima da cabeça das 24 pessoas mais próximas, a intenção de cada uma e o que ela está fazendo agora ---------- */
let pensaOn = false; const pensaEls = [], pensaV = new THREE.Vector3();
function trocaPensa(){ pensaOn = !pensaOn; if (!pensaOn) for (const e of pensaEls) e.style.display = 'none'; toast(pensaOn ? 'Pensamentos ligados: em cima de cada pessoa, a intenção e o que ela faz agora (I desliga)' : 'Pensamentos desligados', 3); return pensaOn; }
function desenhaPensa(){
  if (!pensaOn) return; const L2 = life.pensamentos(camera, 24), w = innerWidth, h = innerHeight; let k = 0;
  for (const t of L2){ pensaV.set(t.x, t.y, t.z).project(camera); if (pensaV.z > 1 || Math.abs(pensaV.x) > 1.05 || Math.abs(pensaV.y) > 1.05) continue;
    let e = pensaEls[k]; if (!e){ e = document.createElement('div'); e.style.cssText = 'position:fixed;left:0;top:0;z-index:3;pointer-events:none;white-space:nowrap;font:500 12px/1.25 Barlow,system-ui,sans-serif;color:#fff;background:rgba(7,9,14,.74);border:1px solid rgba(255,255,255,.22);border-radius:6px;padding:2px 7px;will-change:transform'; document.body.appendChild(e); pensaEls.push(e); }
    if (e.textContent !== t.txt) e.textContent = t.txt; e.style.display = 'block'; e.style.transform = `translate(${((pensaV.x * .5 + .5) * w).toFixed(0)}px, ${((-pensaV.y * .5 + .5) * h).toFixed(0)}px) translate(-50%, -100%)`; k++; }
  for (; k < pensaEls.length; k++) pensaEls[k].style.display = 'none';
}
window.__pensa = { troca: trocaPensa, get ligado(){ return pensaOn; }, get visiveis(){ return pensaEls.filter((e) => e.style.display === 'block').map((e) => e.textContent); } };
/* ---------- câmeras (recado EG 1): V alterna 1ª pessoa, 3ª perto (atrás do ombro direito) e 3ª longe (corpo inteiro). A escolha fica guardada, uma para quando está a pé e outra para o carro ---------- */
const NOMECAM = ['Primeira pessoa', 'Terceira pessoa, perto', 'Terceira pessoa, longe'], leCam = (k, d) => { try { const v = localStorage.getItem(k); return v === null ? d : +v; } catch (_) { return d; } }, gravaCam = (k, v) => { try { localStorage.setItem(k, v); } catch (_) { /* vale só nesta visita */ } };
let camPe = Q.get('camera') !== null ? clamp(+Q.get('camera') || 0, 0, 2) : clamp(leCam('paulista-cam-pe', 0), 0, 2), corpo = null, abreCampo = 0, corpoErro = ''; const bracoPe = braco(), FOV0 = camera.fov;
const corpos = {}; function carregaCorpo(){ const q = dialogo.est.personagem === 'jogadora' ? 'jogadora' : 'jogador'; if (corpos[q]){ if (corpos[q] !== corpo && corpos[q].passo){ if (corpo) corpo.mostra(false); corpo = corpos[q]; corpo.est.rumo = yaw + Math.PI; } return; } corpos[q] = {}; fazCorpo(scene, q).then((c) => { corpos[q] = c; }).catch((e) => { corpoErro = e.message; console.warn('O corpo do jogador não carregou:', e); }); }
function trocaCamera(){ if (dirigir.dirigindo){ const m = dirigir.trocaCamera(); gravaCam('paulista-cam-carro', m); toast(m === 1 ? 'Câmera: no banco' : m === 2 ? 'Câmera: perto do carro' : 'Câmera: longe do carro', 1.6); return; }
  if (fly) return; camPe = (camPe + 1) % 3; gravaCam('paulista-cam-pe', camPe); bracoPe.zera(); toast('Câmera: ' + NOMECAM[camPe].toLowerCase(), 1.6); }
// a pé: anda o corpo e, em terceira pessoa, põe a câmera no fim do braço
const camOk = new THREE.Vector3(), pOk = new THREE.Vector3(); let invalidas = 0;
function confereCam(){ if (!Number.isFinite(P.x + P.y + P.z)){ P.copy(pOk); vel.set(0, 0, 0); invalidas++; } else pOk.copy(P); if (!Number.isFinite(camera.position.x + camera.position.y + camera.position.z)){ camera.position.copy(camOk); if (++invalidas < 5) console.error('câmera em posição inválida; volto à última boa', window.__invalidas = invalidas); } else camOk.copy(camera.position);
  const d = dirigir.dirigindo; if (fly || !entered || (d ? dirigir.camModo === 1 : !camPe || !corpo)) return; const c = d ? dirigir.meu : null, i = c && life.cars.modelos[c.model], x = c ? c.x : P.x, z = c ? c.z : P.z, y = c ? (c.yF || 0) + ((i.info || i).alt || 1.45) * .62 + .4 : P.y - .04, p = camera.position, dx = p.x - x, dy = p.y - y, dz = p.z - z, comp = Math.hypot(dx, dy, dz); if (!(comp > .3)) return;
  const l = raioLivre(x, y, z, dx, dy, dz, life.vehicles, c), f = semGente(x, y, z, dx, dy, dz, Math.min(1, l + .045 / comp), life.peds, groundH); if (f < 1){ p.set(x + dx * f, y + dy * f, z + dz * f); U.cam.value.copy(p); GU.uCam.value.copy(p); } }
medeCarro((c) => { const m = life.cars && life.cars.modelos[c.model]; return m && (m.info || m); });
const pAnt = { x: 0, z: 0 }; function passoCorpo(dt){
  const pe = entered && !fly && !dirigir.dirigindo; if (pe && window.__jogavel) carregaCorpo();
  if (corpo){ const conversa = !!(dialogo.aberto !== undefined && dialogo.aberto !== null && dialogo.aberto >= 0); let rx = (P.x - pAnt.x) / dt, rz = (P.z - pAnt.z) / dt; if (!(Math.hypot(rx, rz) < 9)){ rx = vel.x; rz = vel.z; } pAnt.x = P.x; pAnt.z = P.z;      // as pernas seguem o que o corpo andou de verdade: esbarrando em gente, a tecla pede mais do que ele anda
    if (pe) corpo.passo(dt, P.x, groundH(P.x, P.z), P.z, rx, rz, conversa, yaw, !camPe); }
  let perto1 = false;
  if (pe && camPe && corpo){ const c = camPe === 1 ? PE.perto : PE.longe, sy = Math.sin(yaw), cy = Math.cos(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch), y0 = P.y - .04, dx = sy * cp * c.atras + cy * c.lado, dz = cy * cp * c.atras - sy * c.lado; let dy = -sp * c.atras + c.sobe;
    dy = Math.max(dy, groundH(P.x + dx, P.z + dz) + .25 - y0); const comp = Math.hypot(dx, dy, dz), f = semGente(P.x, y0, P.z, dx, dy, dz, bracoPe.passo(dt, Math.min(1, raioLivre(P.x, y0, P.z, dx, dy, dz, life.vehicles)), comp), life.peds, groundH);
    camera.position.set(P.x + dx * f, y0 + dy * f, P.z + dz * f); perto1 = comp * f < .55; }      // encostado na parede a câmera entra na cabeça: aí o corpo some
  if (corpo) corpo.mostra(pe && !perto1, !camPe);
  const alvoF = FOV0 + abreCampo; if (Math.abs(camera.fov - alvoF) > .02){ camera.fov += (alvoF - camera.fov) * Math.min(1, dt * 4); camera.updateProjectionMatrix(); }
}
window.__cam3 = { troca: trocaCamera, get pe(){ return camPe; }, get corpo(){ return corpo; }, get braco(){ return bracoPe.f; }, get erro(){ return corpoErro; } };
/* ---------- dirigir (recado DC 1): F entra no carro mais próximo e sai; a física do carro é do motor Jolt (js/dirigir.js e js/veiculo.js) ---------- */
let medeDeriva = false; const dirigir = fazDirigir(life, scene, U); dirigir.trocaCamera(clamp(leCam('paulista-cam-carro', 0), 0, 2)); let avisouFalha = false, yawD = 0, pitchD = 0, carroT = 0, velTxt = '';
function entraNoCarro(c){
  if (!dirigir.entra(c)) return false; fly = false; fechaFala(); vel.set(0, 0, 0); roll = 0; yawD = yaw; pitchD = pitch; MOTOR.mostra($('motorSup')); sdAntes = dirigir.saude; MOTOR.saude(sdAntes, true);
  return true;
}
function saiDoCarro(){
  const r = dirigir.sai(); if (!r){ toast('Pare o carro para sair (abaixo de 7 km/h).', 2.5); return false; }
  // desce no primeiro lugar em que ninguém é empurrado de volta por parede, poste ou banca
  let ok = null; for (const l of r.lugares){ P.x = l[0]; P.z = l[1]; collide(P, false); if (Math.hypot(P.x - l[0], P.z - l[1]) < .3){ ok = l; break; } } if (!ok){ P.x = r.lugares[0][0]; P.z = r.lugares[0][1]; }
  P.y = groundH(P.x, P.z) + EYE; yaw = lastYaw = r.rumo - Math.PI / 2; pitch = 0; vel.set(0, 0, 0); roll = 0; UI.carro(null); MOTOR.esconde(); if (window.__tomar) window.__tomar.saiu(dirigir.meu); return true;
}
function teclaF(){ if (window.__tomar && window.__tomar.tecla()) return; if (MISSAO) return MISSAO.f();
  if (dirigir.dirigindo){ saiDoCarro(); return; }
  if (fly){ toast('O drone agora é a tecla Z. F entra em carro, a pé.', 3); return; }
  const c = dirigir.maisPerto(P.x, P.z); if (!c){ toast('Nenhum carro ao alcance: chegue a menos de 3,5 m de um carro de passeio e aperte F. (O drone agora é a tecla Z.)', 4); return; }
  if (dirigir.pronto) entraNoCarro(c); else { toast('Carregando a física do carro…', 3); dirigir.carregar().then((ok) => { if (!ok){ toast('A física do carro não carregou: ' + dirigir.erro, 6); return; } const c2 = dirigir.maisPerto(P.x, P.z); if (c2) entraNoCarro(c2); else toast('Física pronta. Chegue perto de um carro e aperte F.', 3); }); }
}
// tomar o carro com a animação nova (campo/anima/jogo/tomar.js): F ao lado do carro; ?teste=tomar
if (ANIMA_LIGADA) import('./anima/tomar.js?v=71').then((M) => { window.__tomar = M.criaTomar({ life, scene, P, camera, dirigir, entra: (c) => entraNoCarro(c), corpo: () => corpo, cam: () => camPe, rumo: () => yaw, poeRumo: (y, p, k = 1) => { yaw = lastYaw = y; if (p !== undefined) pitch += (p - pitch) * Math.min(1, k); }, olho: EYE, toast, teste: Q.get('teste') === 'tomar' }); }).catch((e) => console.warn('Tomar o carro não abriu:', e));
let sdAntes = 1, painelT = 0;
// uma vez por quadro, antes de desenhar: anda a física e, dirigindo, põe a câmera no carro
function passoDirigir(dt){
  if (!dirigir.ativo) return; dirigir.passo(dt, keys);
  if (dirigir.falha && !avisouFalha){ avisouFalha = true; toast('A física do carro parou por um erro interno (' + dirigir.falha.slice(0, 60) + '). O jogo continua; F sai do carro. Recarregue a página para dirigir de novo.', 12); }
  if (!dirigir.dirigindo || dirigir.falha) return;
  const lk = (keys.ArrowLeft ? 1 : 0) - (keys.ArrowRight ? 1 : 0), lp = (keys.ArrowUp ? 1 : 0) - (keys.ArrowDown ? 1 : 0), w = 1.5 * dt;
  const r = dirigir.camera(camera, dt, (yaw - yawD) + lk * w, (pitch - pitchD) + lp * w * .7), c = dirigir.meu;
  if (!Number.isFinite(r.yaw + r.pitch + camera.position.x + camera.position.y + camera.position.z + c.x + c.z)){ camera.position.copy(P); camera.rotation.set(0, yawD, 0, 'YXZ'); return; }
  abreCampo = r.abre || 0; yaw = lastYaw = yawD = r.yaw; pitch = pitchD = r.pitch; P.set(c.x, (c.yF || 0) + 1.2, c.z);
  const e = dirigir.estado, txt = `${Math.round(Math.abs(e.v) * 3.6)}|${e.marcha}|${Math.round(e.rpm / 100)}`;
  // medidor do motor e o painel de verdade dentro do carro (ponteiros, luzes de aviso), umas 15 vezes por segundo
  const sd = dirigir.saude; if (Math.abs(sd - sdAntes) > .004 || (sd === 0 && sdAntes)){ sdAntes = sd; MOTOR.saude(sd); }
  if (life.cars && life.cars.cheios.length && (painelT -= dt) <= 0){ painelT = dirigir.camModo === 1 ? .07 : 1.5; const m = dirigir.mec, q = m && m.est, av = []; if (q) av.push(...m.luzes()); for (const X of life.cars.cheios) if (X.donos.includes(c)) X.t.painel({ kmh: Math.abs(e.v) * 3.6, rpm: m && m.efeito.apagado ? 0 : e.rpm, comb: q ? q.combustivel * .7 : .7, temp: q ? clamp((q.temp - 40) / 90, 0, 1) : .5, avisos: av, noite: U.day.value < .35 }); }
  if (txt !== velTxt){ velTxt = txt; const f = life.rua && life.rua.fichaDe && life.rua.fichaDe(c), q = dirigir.mec && dirigir.mec.est; UI.carro({ kmh: e.v * 3.6, marcha: e.marcha, giro: Math.min(1, e.rpm / 6500), nome: medeDeriva ? Math.abs(Math.round(dirigir.deriva)) + '° de deriva' : f && f.nome && f.nome !== 'Carro' ? f.nome + (f.ano ? ', ' + f.ano : '') : '', combustivel: q && q.combustivel !== undefined ? q.combustivel : 1, motor: 1, pneu: !!(q && q.pneu && Math.min(...q.pneu) < .35), farol: !(q && q.farol && Math.max(...q.farol) < .1) }); }
}
/* ---------- comandos na tela (recado EF 3): começam escondidos; H mostra e esconde; uma mensagem de celular avisa 4 s depois de dar para andar ---------- */
const DICA = window.DICA = fazDica(() => (AC && soundOn && AC.state === 'running' ? { AC, saida: geral } : null));
if (life.rua) life.rua.audio = () => (AC && soundOn && AC.state === 'running' ? { AC, saida: master || geral } : null);
function trocaComandos(on){ document.body.classList.remove('nohud'); const v = document.body.classList.toggle('cmd', on); DICA.fecha(); return v; }
let andaDesde = 0, avisouH = false;
function avisaH(){ if (avisouH || !entered || !window.__jogavel) return; if (document.body.classList.contains('cmd')){ avisouH = true; return; } if (!andaDesde) andaDesde = performance.now(); if (performance.now() - andaDesde < 4000) return; avisouH = true;
  DICA.mostra({ de: 'Número desconhecido', html: touch ? 'Tá perdido? Toca no <kbd>?</kbd> que eu te mostro os comandos.' : 'Tá perdido? Aperta <kbd>H</kbd> que eu te mostro os comandos.', seg: 10 }); }
if (Q.get('cmd') === '1') trocaComandos(true); $('ajuda').addEventListener('click', () => trocaComandos()); if (!Q.get('teste')) setInterval(avisaH, 250);
{ const m = $('missao'); if (m){ if (life.rua && Q.get('missao') !== '1'){ m.hidden = false; const u = new URL(location.href); for (const k of ['teste', 'hora', 'modo', 'ir', 'num']) u.searchParams.delete(k); u.searchParams.set('missao', '1'); u.searchParams.set('entrar', '1'); m.href = u; } else m.remove(); } }
window.__abre = ABRE; ABRE.terminou.then(() => { last = performance.now() / 1000; const g = $('go'); if (!entered && g && !UI.ui) g.focus({ preventScroll: true }); });
let MISSAO = null; { const q = new URLSearchParams(location.search); let pede = null; window.__abreMissao = () => { if (MISSAO || !life.rua) return Promise.resolve(MISSAO); return pede ||= import('./rua/missao.js?v=71').then((M) => M.criaMissao({ life, P, dirigir, entra: (c) => entraNoCarro(c), sai: () => saiDoCarro(), relogio: (h) => env.setClock(String(h | 0).padStart(2, '0') + ':' + String((h % 1) * 60 | 0).padStart(2, '0')), toast, scene, chao: groundH, bate: (v) => collide(v, false), corta: () => { env.update(0, performance.now() / 1000, true); luz.agora(); }, vira: (y) => { yaw = lastYaw = y; pitch = 0; vel.set(0, 0, 0); }, olhar: () => [yaw, pitch], teclas: () => keys, corpo: () => corpo, primeira: () => !camPe, gira: (y, p) => { yaw += y; pitch = clamp(pitch + p, -1.45, 1.45); }, molhado: () => U.wet.value })).then((m) => MISSAO = window.__missao = m).catch((e) => { console.error('Missão:', e); toast('A missão não abriu: ' + e.message, 8); }).finally(() => { pede = null; }); }; window.__fechaMissao = () => { if (MISSAO){ MISSAO.fecha(); MISSAO = window.__missao = null; } }; if (q.get('missao') === '1') window.__abreMissao(); }
window.__dirigir = { get d(){ return dirigir; }, entra(c){ return entraNoCarro(c || dirigir.maisPerto(P.x, P.z)); }, sai: saiDoCarro, f: teclaF, tecla(k, on){ keys[k] = !!on; }, get P(){ return [P.x, P.y, P.z, yaw, pitch]; } };
function movePlayer(dt){ if (window.__tomar && window.__tomar.ativo){ vel.set(0, 0, 0); return; }
  const f = (keys.KeyW ? 1 : 0) - (keys.KeyS ? 1 : 0) - stick.y, s = (keys.KeyD ? 1 : 0) - (keys.KeyA ? 1 : 0) + stick.x;
  // setas giram a câmera (para testar sem mouse)
  const lk = (keys.ArrowLeft ? 1 : 0) - (keys.ArrowRight ? 1 : 0), lp = (keys.ArrowUp ? 1 : 0) - (keys.ArrowDown ? 1 : 0);
  if (lk || lp){ const w = (keys.ShiftLeft || keys.ShiftRight ? 2.6 : 1.3) * dt; yaw += lk * w; pitch = clamp(pitch + lp * w * .7, -1.45, 1.45); }
  const run = keys.ShiftLeft || keys.ShiftRight, sy = Math.sin(yaw), cy = Math.cos(yaw);
  if (fly){
    // drone: aceleração com inércia e arrasto
    const acc = run ? 70 : 26, up = (keys.KeyE || keys.Space ? 1 : 0) - (keys.KeyQ ? 1 : 0);
    vel.x += (-sy * f + cy * s) * acc * dt; vel.z += (-cy * f - sy * s) * acc * dt; vel.y += (up + Math.sin(pitch) * f * .6) * acc * .7 * dt;
    const drag = Math.exp(-dt * 1.5); vel.multiplyScalar(drag);
    P.addScaledVector(vel, dt); P.y = clamp(P.y, (Q.get('carro') !== null ? .25 : 1.3) + (augusta ? Math.min(0, groundH(P.x, P.z)) : 0), 260); P.x = clamp(P.x, -325, 930); P.z = clamp(P.z, -140, augusta ? 450 : 96);
    collide(P, true);
  } else {
    const sp = run ? 7.5 : 3.2, k = 1 - Math.exp(-dt * 10);
    vel.x += ((-sy * f + cy * s) * sp - vel.x) * k; vel.z += ((-cy * f - sy * s) * sp - vel.z) * k; vel.y = 0;
    P.x += vel.x * dt; P.z += vel.z * dt; collide(P, false); if (augusta && !fly) augusta.empurra(P);
    { const q = life.esbarra(P, Math.hypot(vel.x, vel.z) < .5); if (q >= 0){ collide(P, false); if (esbT <= 0 && Math.hypot(vel.x, vel.z) > 2.4 && !life.peds[q].parado){ esbT = 3; if (!(soundOn && falas.diz(q, Math.hypot(vel.x, vel.z) > 5 ? 'esbarrao_forte' : 'esbarrao', { sempre: true })) && !(vozes && soundOn && vozes.esbarrao(q))) dialogo.acontece('esbarrao', .8, 120); } } }      // não atravessa ninguém; quem leva o esbarrão reclama (voz gravada, com legenda)
    P.x = clamp(P.x, -300, 928); P.z = clamp(P.z, -109.5, augusta ? augusta.fim(P.x, P.z) : 60.4);
    P.y += (groundH(P.x, P.z) + EYE - P.y) * Math.min(1, dt * (P.y > 4 ? 2.5 : 9));      // pouso suave ao sair do drone, degrau do meio-fio
  }
}
/* ---------- conversa com quem passa (tecla E) e esbarrão. As falas são nossas (data/interacao.json), gravadas em voz de homem e de mulher (assets/voz).
   Nada de balão: a fala é para ouvir e, com a legenda ligada (tecla K), aparece como legenda de filme embaixo, com o tipo de quem fala antes do texto ---------- */
let legOn = true, legT = 0, legTxt = ''; try { legOn = localStorage.getItem('paulista-legendas') !== '0'; } catch (e) { /* sem armazenamento: fica ligada */ }
function legenda(rotulo, texto, seg = 4){
  legTxt = (rotulo ? rotulo + ': ' : '') + texto; legT = Math.max(1.8, seg + .5); if (!legOn) return;
  UI.legenda({ quem: rotulo, texto, pensa: !rotulo, dura: legT });
}
function trocaLegendas(){ legOn = !legOn; try { localStorage.setItem('paulista-legendas', legOn ? '1' : '0'); } catch (e) { /* tudo bem */ } if (!legOn) UI.legenda(null); toast(legOn ? 'Legendas ligadas (tecla K desliga)' : 'Legendas desligadas (tecla K liga)', 2.5); }
let menuFala = -1, pertoT = 0, esbT = 0;
const pertoAgora = () => life.perto(P.x, P.z, -Math.sin(yaw), -Math.cos(yaw));
const quemE = (i) => life.peds[i].vendedor ? 'Ambulante' : (life.people && life.people.sexo(i) === 'f' ? 'Mulher' : 'Homem');
// diálogo em até três etapas (js/dialogo.js): o menu mostra as opções do momento nas teclas 1 a 4
let escolheMenu = null, paradoT = 0, batidasAntes = 0, atrAntes = 0, volanteT = 0, presoT = 0, farolT = 0;
const PERSONAGEM = (() => { let q = Q.get('personagem'); if (q === 'ela') q = 'jogadora'; if (q === 'ele') q = 'jogador'; if (q !== 'jogador' && q !== 'jogadora'){ try { q = localStorage.getItem('paulista-personagem'); } catch (e) { q = ''; } } return q === 'jogadora' ? 'jogadora' : 'jogador'; })();
function menuDialogo(rotulos, cb){ const el = $('fala'); escolheMenu = rotulos ? cb : null; if (!rotulos){ el.style.display = 'none'; menuFala = -1; return; } el.textContent = ''; rotulos.forEach(([num, r]) => { const b = document.createElement('button'), n = document.createElement('b'); b.type = 'button'; b.id = 'fala' + num; n.textContent = num; b.append(n, r); b.addEventListener('click', () => { escolheFala(num); canvas.focus(); }); el.append(b); }); const sm = document.createElement('small'), n = document.createElement('b'); n.textContent = 'E'; sm.append(n, 'encerra'); el.append(sm); el.style.display = 'block'; }
function situacao(){ const c = env.horaCena(), e = env.state || {}; return { h: c.h, dia: c.dia, mes: new Date().getMonth() + 1, temp: env.temperatura(), chuva: e.rain || 0, sol: e.day > .5 && e.cloud < .6, x: P.x, z: P.z }; }
// todas as vozes passam por um limitador: a tabela de ganhos iguala o volume e o pico não estoura
let semRua = false, limV = null, limG = null; const limita = (AC, para) => { const c = AC.createDynamicsCompressor(); c.threshold.value = -4; c.knee.value = 3; c.ratio.value = 16; c.attack.value = .002; c.release.value = .12; c.connect(para); return c; };
const saidas = () => { if (AC && master && !limV){ limV = limita(AC, master); limG = limita(AC, geral); } return { voz: limV, lim: limG }; };
const falas = fazFalas({ life, sit: () => situacao(), legenda: (...a) => legenda(...a), personagem: () => PERSONAGEM, ocupado: () => dialogo.aberto !== null && dialogo.aberto !== undefined, som: () => ({ AC, ...saidas(), ligado: !!AC && soundOn && AC.state === 'running' }), jogador: () => ({ x: P.x, z: P.z, fx: -Math.sin(yaw), fz: -Math.cos(yaw), ape: !fly && !dirigir.dirigindo }) }); window.__falas = falas; const vozCampo = fazCampo({ life, falas, sit: () => situacao(), ligado: () => !!AC && soundOn && AC.state === 'running', ocupado: () => dialogo.aberto !== null && dialogo.aberto !== undefined, jogador: () => ({ x: P.x, z: P.z, fx: -Math.sin(yaw), fz: -Math.cos(yaw), ape: !fly && !dirigir.dirigindo }), carros: () => dirigir.batidos.map((m) => m.c).concat(dirigir.meu || []), sexoJogador: () => dialogo.est.personagem === 'jogadora' ? 'f' : 'm' }); window.__vozCampo = vozCampo; let falasB = [], falasA = 0;
const dialogo = fazDialogo({ life, jeito: falas, som: () => ({ AC, geral, rua: master, ...saidas(), boca: (no, p, d) => falas.boca(AC, no, p, d), ligado: !!AC && soundOn && AC.state === 'running' }), sit: situacao, legenda, menu: menuDialogo, personagem: PERSONAGEM }); window.__dialogo = dialogo;
function fechaFala(){ dialogo.acaba(); menuFala = -1; $('fala').style.display = 'none'; }
function abreFala(){
  if (!entered || fly || dirigir.dirigindo) return -1; if (dialogo.aberto !== null && dialogo.aberto !== undefined){ fechaFala(); return -1; }
  const i = pertoAgora(); if (i < 0){ toast('Ninguém perto o bastante: chegue a menos de 2,4 m de alguém e olhe para a pessoa.', 3); return -1; }
  if (!dialogo.abre(i)) return -1; menuFala = i; return i;
}
function escolheFala(n){ return escolheMenu ? escolheMenu(n) : null; }
function conversa(dt){
  const ape = entered && !fly && !dirigir.dirigindo, j = life.jogador; j.on = ape; j.x = P.x; j.z = P.z; if (esbT > 0) esbT -= dt;
  if ((pertoT -= dt) <= 0){ pertoT = .15; const gente = ape && dialogo.fase === '' && pertoAgora() >= 0; UI.dicas(gente, !!(ape && dialogo.fase === '' && dirigir.maisPerto(P.x, P.z))); }
  // pensamentos: o que está acontecendo com o personagem agora
  const st = situacao(), anda = Math.hypot(vel.x, vel.z) > .3, d = dirigir; paradoT = ape && !anda && dialogo.fase === '' ? paradoT + dt : 0; st.ape = ape; st.dentro = entered && !fly; st.paradoT = paradoT;
  st.lugar = Math.abs(P.x) < 42 && P.z > 13 && P.z < 56 ? 'museu' : P.x > PARK[0] && P.x < PARK[1] && P.z < -24.6 ? 'parque' : ''; st.vendedorPerto = vendedores.some(([x, z]) => Math.hypot(x - P.x, z - P.z) < 7); st.genteOlhando = ape && !anda && pertoT > .1 && Math.random() < .004 && pertoAgora() >= 0;
  if (d.dirigindo && d.estado){ const kmh = d.estado.v * 3.6, forca = keys.KeyW || keys.KeyS; volanteT += dt; if (volanteT > 2 && volanteT - dt <= 2) dialogo.acontece('volante', .1, 600); if (kmh > 95) dialogo.acontece('velocidade', .2, 240); presoT = forca && kmh < 1.5 ? presoT + dt : 0; if (presoT > 3.5){ presoT = 0; dialogo.acontece('entalado', .1, 90); } farolT = !forca && kmh < 1 && volanteT > 12 ? farolT + dt : 0; if (farolT > 14){ farolT = 0; dialogo.acontece('transito', .1, 180); }
    if (d.batidas > batidasAntes && d.maiorBatida > 3) dialogo.acontece('batida', 1.6, 70); } else { volanteT = presoT = farolT = 0; }
  batidasAntes = d.batidas || 0; const at = life.atropelados || 0; if (at > atrAntes && d.ativo) dialogo.acontece('atropelo', 1.9, 90); atrAntes = at;
  falas.atualiza(dt, entered && !semRua); vozCampo.atualiza(dt, entered && !semRua); dialogo.atualiza(dt, st); if (dialogo.aberto === null || dialogo.aberto === undefined) menuFala = -1;
  if (legT > 0 && (legT -= dt) <= 0){ UI.legenda(null); legTxt = ''; }
}
window.__camPos = () => camera.position.clone(); window.__cam = camera;
window.__medida = () => ({ chamadas: dbgCalls, triangulos: dbgTris, blocos: BLOCOS.map((b) => [b.k, Math.round(b.geo.index ? b.geo.index.count / 3 : 0), b.na ? 1 : 0]) });
window.__fala = { passos(n, dt = 1 / 60, cada){ let t = U.time.value; for (let k = 0; k < n; k++){ t += dt; update(dt, t); if (cada) cada(k); } }, vai(x, z, y){ P.x = x; P.z = z; P.y = groundH(x, z) + EYE; yaw = lastYaw = y; pitch = 0; vel.set(0, 0, 0); }, get pos(){ return [P.x, P.z, yaw]; }, perto: pertoAgora, abre: abreFala, escolhe: escolheFala,
  get menu(){ return menuFala; }, get legenda(){ return { texto: legTxt, ligada: legOn, visivel: UI.legendaVisivel, resta: +legT.toFixed(2) }; }, mostra: legenda, troca: trocaLegendas };
function place(){
  let n = 'Avenida Paulista', s = `Altura do nº ${Math.round((1578 + P.x) / 2) * 2 + (P.z < 0 ? 1 : 0)} · lado ${P.z < 0 ? 'ímpar (Trianon)' : 'par (MASP)'}`;
  if (Math.abs(P.x) < 42 && P.z > 13 && P.z < 56){ n = 'MASP'; s = 'Av. Paulista, 1578 · vão livre de 74 m'; }
  else if (Math.abs(P.x) < 42 && P.z > -24 && P.z <= 13 && !(Math.abs(P.x) < 6 && P.z < -17)){ s = 'Em frente ao MASP, nº 1578'; }
  else if (P.x > -78 && P.x < -59 && P.z > 14){ n = 'Edifício Pietro Maria Bardi'; s = 'Av. Paulista, 1510 · a torre nova do MASP'; }
  else if (P.x > PARK[0] && P.x < PARK[1] && (P.z < -24.6 || (Math.abs(P.x) < 6 && P.z < -17))){ n = 'Parque Trianon'; s = 'Mata atlântica no meio da avenida'; }
  else if (P.x > -288 && P.x < -238 && P.z < 24){ n = 'FIESP'; s = 'Av. Paulista, 1313 · centro cultural e teatro'; }
  else if (METRO.some(([mx, ms]) => Math.abs(P.x - mx) < 8 && ms * P.z > 13)){ n = P.x > 400 ? 'Metrô Consolação' : 'Metrô Trianon-MASP'; s = 'Linha 2-Verde · entrada da estação'; }
  else if (P.x > 335){ const RUAS = [[401, 1, 'Rua Frei Caneca'], [433.5, -1, 'Rua Padre João Manuel'], [571, 0, 'Rua Augusta'], [695, 0, 'Rua Haddock Lobo'], [825, 0, 'Rua Bela Cintra'], [958, 0, 'Rua da Consolação']], r = RUAS.find(([x, sd]) => Math.abs(P.x - x) < 26 && (sd === 0 || sd * P.z > 0)); if (r){ n = 'Avenida Paulista'; s = 'Esquina com a ' + r[2]; } }
  if (augusta && augusta.casas && P.z > 118 && P.x > 632 && P.x < 748){ n = 'Rua Jatobá-Mirim'; s = 'Casas e sobrados'; } else if (augusta && P.z > 165 && P.z < 192 && P.x > 600 && P.x < 632){ n = 'Rua Luís Coelho'; s = 'Travessa da Augusta'; } else if (augusta && P.z > 27 && P.x > 545 && P.x < 600){ n = 'Rua Augusta'; s = P.z < 176 ? 'Da Paulista à Luís Coelho' : P.z < 284 ? 'Da Luís Coelho à Antônio Carlos' : 'Da Antônio Carlos à Matias Aires'; }
  if (interior && interior.lugar) [n, s] = interior.lugar;
  UI.lugar(n, s);
  modeTxt = dirigir.dirigindo ? 'Dirigindo' : (fly ? 'Drone' : 'A pé');
}
const TESTES = ['sol', 'nublado', 'garoa', 'temporal', 'tarde', 'seca', 'neblina'];
addEventListener('keydown', (e) => {
  if (e.target && /^(SELECT|INPUT|TEXTAREA)$/.test(e.target.tagName)) return;
  keys[e.code] = true; if (e.ctrlKey || e.metaKey || e.altKey) return;
  if (e.code === 'KeyZ' && entered && !e.repeat && !dirigir.dirigindo){ fly = !fly; if (fly){ vel.y = 6; } }
  if (e.code === 'KeyF' && entered && !e.repeat) teclaF();
  if (escolheMenu && !e.repeat && /^Digit[1-5]$/.test(e.code)){ escolheFala(+e.code[5]); return; }
  if (e.code === 'KeyE' && entered && !fly && !e.repeat) abreFala();
  if (e.code === 'Escape') fechaFala();
  if (entered && /^Digit[1-6]$/.test(e.code)) goTo(Object.keys(SPOTS)[+e.code[5] - 1]);
  if (!e.repeat && entered){
    // atalhos de teste: tudo o que os botões fazem, sem precisar do mouse
    if (e.code === 'KeyM' && document.pointerLockElement){ UI.vaiSoltar(); document.exitPointerLock(); }
    else if (e.code === 'KeyN') env.setMode('noite');
    else if (e.code === 'KeyL') env.setMode('vivo');
    else if (e.code === 'KeyC') env.setMode(TESTES[(TESTES.indexOf(env.mode) + 1) % TESTES.length]);
    else if (e.code === 'KeyO') env.shiftClock(-1); else if (e.code === 'KeyP') env.shiftClock(1);
    else if (e.code === 'KeyT'){ manualQ = !manualQ; resize(); toast(manualQ ? `Qualidade travada em ${QNAME[quality]}` : 'Qualidade automática ligada'); }
    else if (e.code === 'Digit7') { setQuality('low', true); toast('Qualidade travada em Baixa'); } else if (e.code === 'Digit8') { setQuality('med', true); toast('Qualidade travada em Média'); } else if (e.code === 'Digit9') { setQuality('ultra', true); toast('Qualidade travada em Ultra'); }
    else if (e.code === 'KeyV') trocaCamera();
    else if (e.code === 'KeyK') trocaLegendas();
    else if (e.code === 'KeyG') setDebug(!debugOn);
    else if (e.code === 'KeyR') mostraAtlas();
    else if (e.code === 'KeyI') trocaPensa();
    else if (e.code === 'KeyH'){ if (e.shiftKey) document.body.classList.toggle('nohud'); else trocaComandos(); }
    else if (e.code === 'KeyB'){ if (e.shiftKey) runDiag(); else runBench(); }
    else if (e.code === 'KeyU'){ history.replaceState(null, '', viewURL()); toast('Endereço desta vista gravado na barra do navegador'); }
  }
  if (['Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(e.code)) e.preventDefault();
});
const deg = (r) => Math.round(r * 1800 / Math.PI) / 10;
function viewURL(){ return `?x=${P.x.toFixed(1)}&y=${P.y.toFixed(1)}&z=${P.z.toFixed(1)}&yaw=${deg(yaw)}&pitch=${deg(pitch)}${fly ? '&drone=1' : ''}&modo=${env.mode}${env.clockOff ? '&hora=' + env.horaTxt() : ''}&q=${quality}&entrar=1`; }
document.addEventListener('pointerlockchange', () => { if (document.pointerLockElement !== canvas){ look.id = -1; if (entered) UI.soltouMouse(); } });
addEventListener('keyup', (e) => { keys[e.code] = false; });
addEventListener('blur', () => { for (const k in keys) keys[k] = false; });
const turn = (dx, dy, k) => { yaw -= dx * k; pitch = clamp(pitch - dy * k, -1.45, 1.45); };
canvas.addEventListener('pointerdown', (e) => {
  if (!entered) return;
  if (e.pointerType === 'touch'){
    if (e.clientX < innerWidth * .45 && stick.id < 0){ Object.assign(stick, { id: e.pointerId, ox: e.clientX, oy: e.clientY, x: 0, y: 0 }); const el = $('stick'); el.style.display = 'block'; el.style.left = e.clientX - 48 + 'px'; el.style.top = e.clientY - 48 + 'px'; }
    else if (look.id < 0) Object.assign(look, { id: e.pointerId, x: e.clientX, y: e.clientY });
  } else {
    look.id = e.pointerId; look.x = e.clientX; look.y = e.clientY;
    if (!mouseFree && document.pointerLockElement !== canvas){ try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (_) {} }
  }
  try { canvas.setPointerCapture(e.pointerId); } catch (_) {}
});
canvas.addEventListener('pointermove', (e) => {
  if (document.pointerLockElement === canvas){ turn(e.movementX, e.movementY, .0022); return; }
  if (e.pointerId === stick.id){ const dx = (e.clientX - stick.ox) / 48, dy = (e.clientY - stick.oy) / 48, l = Math.max(1, Math.hypot(dx, dy)); stick.x = dx / l; stick.y = dy / l; $('stick').firstElementChild.style.transform = `translate(${stick.x * 30}px,${stick.y * 30}px)`; }
  else if (e.pointerId === look.id){ turn(e.clientX - look.x, e.clientY - look.y, e.pointerType === 'touch' ? .005 : .0035); look.x = e.clientX; look.y = e.clientY; }
});
const up = (e) => { if (e.pointerId === stick.id){ stick.id = -1; stick.x = stick.y = 0; $('stick').style.display = 'none'; } if (e.pointerId === look.id) look.id = -1; };
canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);

/* ---------- som (sintetizado, sem arquivos) ---------- */
let volume = .8, AC = null, master = null, geral = null, rua = null, soundOn = true, vozes = null; const snd = {};
// som novo (campo/som): módulo e arquivos só descem com a chave ligada. Até ele ficar pronto, ou se falhar, toca o de antes
let SOM = null; const SOM_M = !STILL && new URLSearchParams(location.search).get('som') === 'novo' ? import('./som/jogo.js?v=71') : null; if (SOM_M) SOM_M.catch(() => {});
let somNovo = false; const quadroSom = () => { somNovo = !!SOM && SOM.quadro({ fly }); };
function noiseBuf(sec, brown){ const b = AC.createBuffer(1, AC.sampleRate * sec, AC.sampleRate), d = b.getChannelData(0); let l = 0; for (let i = 0; i < d.length; i++){ const w = Math.random() * 2 - 1; if (brown){ l = (l + .02 * w) / 1.02; d[i] = l * 3.5; } else d[i] = w; } return b; }
function loopNoise(buf, type, freq, q, gain){ const s = AC.createBufferSource(); s.buffer = buf; s.loop = true; const f = AC.createBiquadFilter(); f.type = type; f.frequency.value = freq; f.Q.value = q; const g = AC.createGain(); g.gain.value = gain; s.connect(f).connect(g).connect(master); s.start(); return g; }
function startAudio(){
  if (AC || STILL) return;
  try {
    AC = new (window.AudioContext || window.webkitAudioContext)(); geral = AC.createGain(); geral.gain.value = soundOn ? volume : 0; geral.connect(AC.destination); rua = montaRua(AC, geral); master = rua.entrada;
    if (SOM_M) SOM_M.then((M) => { SOM = window.__som = M.criaSomDoJogo({ AC, destino: geral, voz: saidas().voz, life, dirigir, camera, P, U, situacao, PARK, vendedores, chaoEm: (x, z) => { for (const o of [typeof obra !== 'undefined' && obra, typeof augusta !== 'undefined' && augusta]){ const q = o && o.chao && o.chao.piso && o.chao.piso(x, z); if (q) return q; } return null; }, leve: matchMedia('(pointer: coarse)').matches }); }).catch((e) => console.warn('O som novo não abriu; fica o de antes:', e));
    const white = noiseBuf(3, false), brown = noiseBuf(4, true);
    snd.rainHi = loopNoise(white, 'highpass', 1800, .3, .1); snd.rainMid = loopNoise(white, 'bandpass', 700, .6, .13); snd.city = loopNoise(brown, 'lowpass', 160, .4, .5);
    snd.tires = loopNoise(white, 'bandpass', 1300, .8, 0);          // pneus no asfalto molhado, conforme os carros passam
    snd.wind = loopNoise(white, 'bandpass', 420, .5, 0);            // vento no drone
    const og = AC.createGain(); og.gain.value = 0; const lp = AC.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 900; lp.connect(og).connect(master);
    snd.props = [92, 93.5, 185, 277].map((f) => { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = f; o.connect(lp); o.start(); return o; }); snd.propGain = og;
  } catch (_) { AC = null; }
}
function updateAudio(){
  if (AC && master && !vozes){ vozes = fazVozes(AC, saidas().voz, life, env, legenda, (...a) => falas.boca(...a)); window.__vozes = vozes; }
  if (vozes && soundOn) vozes.update(camera); { const antes = falasB; falasB = dirigir.batidos.filter((m) => m.estado === 'batido').map((m) => m.c); for (const c of falasB) if (!antes.includes(c)) setTimeout(() => { if (Math.hypot(c.x - P.x, c.z - P.z) < 14) vozCampo.motorista(c) || falas.motorista(c); }, 900 + Math.random() * 700); if (life.atropelados > falasA){ falasA = life.atropelados; const c = dirigir.meu; if (c) setTimeout(() => vozCampo.viu(c.x, c.z) || falas.viu(c.x, c.z), 1300); } }
  if (!AC) return;
  rua.poe(dirigir.noBanco, AC.currentTime); if (somNovo){ if (SOM.calando){ dirigir.audio(AC, master, false, geral, camera.position); for (const k of ['rainHi', 'rainMid', 'city', 'tires', 'wind', 'propGain']) snd[k].gain.setTargetAtTime(0, AC.currentTime, .3); } return; }
  snd.city.gain.setTargetAtTime(.5, AC.currentTime, .3); dirigir.audio(AC, master, soundOn, geral, camera.position);
  let near = 0; for (const c of life.vehicles){ const d = Math.hypot(c.x - P.x, c.z - P.z, P.y - 1); near = Math.max(near, (1 - Math.min(d / 38, 1)) * Math.min(c.v / 11, 1)); }
  const t = AC.currentTime, sp = vel.length();
  snd.tires.gain.setTargetAtTime(near * near * .22, t, .15);
  snd.wind.gain.setTargetAtTime(fly ? Math.min(sp / 40, 1) * .25 + .03 : 0, t, .2);
  snd.propGain.gain.setTargetAtTime(fly ? .028 + Math.min(sp / 50, 1) * .02 : 0, t, .25);
  snd.props.forEach((o, i) => o.frequency.setTargetAtTime([92, 93.5, 185, 277][i] * (1 + Math.min(sp / 60, 1) * .25), t, .2));
  const under = Math.abs(P.x) < 35 && P.z > 17 && P.z < 47 && P.y < 8 ? .55 : 1;                  // debaixo do vão a chuva abafa
  const rk = U.rain.value / .85;                                                             // som da chuva acompanha a intensidade
  snd.rainHi.gain.setTargetAtTime(.1 * under * rk, t, .3); snd.rainMid.gain.setTargetAtTime(.13 * under * rk, t, .3);
}
function thunder(){
  if (!AC) return; if (SOM && SOM.trovao(U.time.value - boltT)) return;
  const s = AC.createBufferSource(); s.buffer = noiseBuf(5, true); const f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.setValueAtTime(500, AC.currentTime); f.frequency.exponentialRampToValueAtTime(50, AC.currentTime + 4.5);
  const g = AC.createGain(); g.gain.setValueAtTime(0, AC.currentTime); g.gain.linearRampToValueAtTime(1.6, AC.currentTime + .12); g.gain.exponentialRampToValueAtTime(.01, AC.currentTime + 4.8);
  s.connect(f).connect(g).connect(master); s.start(); s.stop(AC.currentTime + 5);
}
$('snd').addEventListener('click', () => { soundOn = !soundOn; $('snd').setAttribute('aria-pressed', String(soundOn)); if (geral) geral.gain.value = soundOn ? volume : 0; });

/* ---------- relâmpago ---------- */
let nextBolt = STILL ? (window.__BOLT__ ?? 1e9) : 9 + Math.random() * 10, boltT = -10;
function lightning(t){
  if (t > nextBolt){ nextBolt = t + 14 + Math.random() * 22; if (env.state && env.state.storm){ boltT = t; setTimeout(thunder, 900 + Math.random() * 1800); } }
  const d = t - boltT; let f = 0;
  if (d >= 0 && d < 1.2) f = Math.max(Math.exp(-d * 14), d > .13 ? Math.exp(-(d - .13) * 9) * .8 : 0, d > .34 ? Math.exp(-(d - .34) * 6) * .45 : 0);
  U.flash.value = f; bolt.intensity = f * 2.2; hemi.intensity = .16 + f * 5;
}

/* ---------- laço principal ---------- */
const ledC = new THREE.Color();
function update(dt, t){
  U.time.value = t; env.update(dt, t, STILL); lightning(t);
  if (Math.abs(U.rain.value - rainShown) > .02) applyRain();
  if (entered && !dirigir.dirigindo && !(MISSAO && MISSAO.fechada)) movePlayer(dt);
  conversa(dt);
  // o drone inclina ao virar e ao acelerar de lado
  yawRate += ((yaw - lastYaw) / Math.max(dt, 1e-3) - yawRate) * Math.min(1, dt * 6); lastYaw = yaw;
  const side = vel.x * Math.cos(yaw) - vel.z * Math.sin(yaw);
  roll += ((fly ? clamp(-side * .012 + yawRate * .07, -.4, .4) : 0) - roll) * Math.min(1, dt * 5);
  camera.position.copy(P); camera.rotation.set(pitch, yaw, roll, 'YXZ'); abreCampo = 0;
  passoDirigir(dt); passoCorpo(dt); if (window.__tomar) window.__tomar.passo(dt); if (MISSAO) MISSAO.filma(camera, dt);
  if (!fly && entered && !dirigir.dirigindo && !camPe){ const v = Math.hypot(vel.x, vel.z); camera.position.y += Math.sin(t * (v > 5 ? 12 : 8.5)) * Math.min(v, 5) * .007; }
  U.cam.value.copy(camera.position);
  // cor média do painel da FIESP, para tingir o entorno
  ledC.setRGB(.25 + .2 * Math.sin(t * .5), .22 + .12 * Math.sin(t * .37 + 2), .5 + .25 * Math.sin(t * .29 + 4)); U.led.value.copy(ledC).multiplyScalar(.55 * U.lampOn.value);   // o telão da FIESP só acende quando os postes acendem
  GU.uTime.value = t; GU.uCam.value.copy(camera.position); GU.uFlash.value = U.flash.value;
  fx.uniforms.uTime.value = t;
  const sp = fly ? vel.length() : 0; 
  // borrão de movimento: desligado, a não ser que o jogador peça. Em 15%, o rastro tem 15% do que a câmera girou neste quadro
  { let dy = yaw - borrao.y; dy -= Math.round(dy / 6.28318) * 6.28318; const vf = camera.fov * Math.PI / 180, hf = 2 * Math.atan(Math.tan(vf / 2) * camera.aspect), k = borrao.f * .5; if (k && !dirigir.dirigindo) fx.uniforms.uBlur.value.set(clamp(dy / hf * k, -.012, .012), clamp((pitch - borrao.p) / vf * k, -.012, .012)); else fx.uniforms.uBlur.value.set(0, 0); borrao.y = yaw; borrao.p = pitch; }
  const a0 = performance.now(); JAN.segue(camera.position.x); atualizaBlocos(camera.position.x); life.update(dt, t, camera); confereCam(); if (MISSAO) MISSAO.passo(dt); const a1 = performance.now(); desenhaPensa(); atmos.update(camera); luzesDoTransito(); if (obra){ obra.tela(camera, composer.renderTarget2.height); obra.vida?.hora(env.horaCena?.().h); obra.atualiza(camera.position, dt); obra.ambiente({ noite: U.lampOn.value, molha: U.wet.value, chuva: U.rain.value, acesas: .4, rebate: 0 }); if (obra.medidas.trocas !== obraTrocas){ obraTrocas = obra.medidas.trocas; obra.grupo.traverse((o) => { if (o.material === obra.mat.recorte) o.userData.matSombra = obra.sombraFolha; }); for (const c of luz.sombra.casc) if (!c.vivo) c.pronto = false; } if (!obraFirme && obra.pronta(camera.position)){ obraFirme = true; luz.fixa('obra', luzObra); scene.updateMatrixWorld(true); luz.assa(); window.__obraFirme = true; } } if (augusta && augusta.passo(camera, dt, renderer.domElement.height, env.horaCena?.().h)) for (const c of luz.sombra.casc) if (!c.vivo) c.pronto = false; luz.gente = (life.peds || []).filter((p) => !p.fora && Math.abs(p.x - camera.position.x) < 48).map((p) => ({ x: p.x, z: p.z, y: groundH(p.x, p.z), r: .26 * (p.sc || 1) })); luz.carros = (life.vehicles || []).filter((c) => !c.fora && Math.abs(c.x - camera.position.x) < 64).map((c) => { const e = c.fis && c.fis.elements, x = e ? e[12] : c.x, z = e ? e[14] : c.z, g = (c.dir > 0 ? 0 : Math.PI) + (c.rumo || 0), k = e ? Math.hypot(e[0], e[2]) || 1 : 1, dx = e ? e[0] / k : Math.cos(g), dz = e ? e[2] / k : -Math.sin(g), n = c.len || 4, m = n < 3, b = n > 7, f = groundH(x + dx * n * .4, z + dz * n * .4), r = groundH(x - dx * n * .4, z - dz * n * .4); return { x, z, dx, dz, y: (f + r) / 2, cai: (f - r) / (n * .8), c: n, l: m ? .5 : b ? 2.6 : 1.68, h: m ? 1.2 : b ? 3.1 : 1.45, vao: m ? .3 : b ? .34 : .2, _e: e ? e[13] : 0 }; }); if (interior) interior.passo(dt); luz.update(dt, t); const a2 = performance.now(); updateTrees(camera.position, QUAL[quality].trees);
  tp.vida += (a1 - a0 - tp.vida) * .1; tp.sombra += (a2 - a1 - tp.sombra) * .1;
}
// tempo de processador por parte, em ms (média móvel): lógica (trânsito e pessoas, sombras) e envio do desenho (reflexo, cena, pós)
const tp = { vida: 0, sombra: 0, refl: 0, cena: 0, pos: 0 }; let tReflQ = 0, tCenaQ = 0;
{ const rp = composer.passes[0], base = rp.render.bind(rp); rp.render = (...a) => { const t0 = performance.now(); base(...a); tCenaQ = performance.now() - t0; }; }
let last = 0, hudT = 0, acc = 0, nfr = 0, good = 0, fpsShown = 0, modeTxt = 'A pé', loadTxt = '', raised = false, tudoPronto = 0, erroPessoas = '', limiteExt = false;
let resolvePronto; const PRONTO = new Promise((ok) => { resolvePronto = ok; });
/* ---------- medição: tempo de quadro, tempo de GPU, painel de depuração e benchmark ---------- */
const gl = renderer.getContext(), tq = gl.getExtension && gl.getExtension('EXT_disjoint_timer_query_webgl2');
let gpuPula = 0, pesou = 0, debugOn = false, gpuQ = null, gpuAvg = null, cpuUpd = 0, cpuDraw = 0, direto = false; const gpuPend = [], frameMs = [], bench = { on: false, dts: null, gpu: null, cpu: null, lost: false }, desligadas = [];
// diagnóstico: desliga uma parte da cena ou do pós-processamento para medir quanto ela custa (?sem=a,b ou Shift+B)
const PARTES = ['reflexo', 'bloom', 'efeitos', 'aa', 'pos', 'chuva', 'halos', 'ceu', 'folhas', 'troncos', 'fachadas', 'carros', 'pedestres'];
// passada do reflexo do chão: os avatares completos não entram (ficam na camada 1); no lugar vai a versão mais leve de cada um
const mirrorBase = ground.onBeforeRender;
// abaixo de 6% de água o reflexo quase não aparece no asfalto e custava um terço do quadro: some aos poucos entre 14% e 6% e deixa de ser desenhado
const mirrorRender = function (r, sc, cam){ const esp = clamp((U.wet.value - .06) / .08, 0, 1); GU.uEspelho.value = esp; if (esp <= .002){ tReflQ = 0; return; } const pp = life.people, cc = life.cars, t0 = performance.now(); if (pp) pp.reflexo(true); if (cc) cc.reflexo(true); if (corpo) corpo.reflexo(true); try { mirrorBase.call(this, r, sc, cam); } finally { if (pp) pp.reflexo(false); if (cc) cc.reflexo(false); if (corpo) corpo.reflexo(false); tReflQ = performance.now() - t0; } };
ground.onBeforeRender = mirrorRender;
function parte(nome, ligada){
  const i = desligadas.indexOf(nome); if (ligada && i >= 0) desligadas.splice(i, 1); else if (!ligada && i < 0) desligadas.push(nome);
  if (nome === 'reflexo') ground.onBeforeRender = ligada ? mirrorRender : () => {};
  else if (nome === 'bloom') bloomPass.enabled = ligada;
  else if (nome === 'efeitos') fx.enabled = ligada;
  else if (nome === 'aa') smaa.enabled = ligada && !!QUAL[quality].aa;
  else if (nome === 'pos') direto = !ligada;
  else scene.traverse((o) => { if (o.userData.part === nome){ if (!ligada){ if (o.userData.mask === undefined) o.userData.mask = o.layers.mask; o.layers.mask = 0; } else if (o.userData.mask !== undefined){ o.layers.mask = o.userData.mask; delete o.userData.mask; } } });
}
window.__parte = parte;
const borrao = { f: 0, y: 0, p: 0 }; try { if (localStorage.getItem('paulista-borrao') === '15') borrao.f = .15; } catch (e) { /* tudo bem */ } window.__borrao = borrao; window.__fx = fx; window.__gira = (v) => { yaw += v; };
{ const b = $('borrao'), ve = () => { b.textContent = borrao.f ? 'Borrão 15%' : 'Sem borrão'; b.setAttribute('aria-pressed', String(!!borrao.f)); }; b.addEventListener('click', () => { borrao.f = borrao.f ? 0 : .15; try { localStorage.setItem('paulista-borrao', borrao.f ? '15' : '0'); } catch (e) { /* tudo bem */ } ve(); b.blur(); }); ve(); }
async function medir(ms){ bench.dts = []; bench.gpu = []; bench.cpu = []; await wait(ms); const d = bench.dts.sort((a, b) => a - b), g = bench.gpu, c = bench.cpu; bench.dts = bench.gpu = bench.cpu = null;
  const sum = d.reduce((a, b) => a + b, 0) || 1, avg = (v) => v.length ? v.reduce((a, b) => a + b, 0) / v.length : null;
  return { fps: d.length / sum, min: 1 / (d[Math.min(d.length - 1, Math.floor(d.length * .99))] || 1), med: (d[Math.floor(d.length / 2)] || 0) * 1000, gpu: avg(g), cpu: avg(c) }; }
async function runDiag(){
  if (bench.on || STILL) return; if (!entered) $('go').click();
  const saved = { manualQ, resScale, fixedRes, p: P.toArray(), yaw, pitch, fly }, rows = [], el = $('bench'), quem = (r) => !r.gpu ? 'este navegador não mede a placa' : r.gpu > r.med * .8 ? 'quem segura é a PLACA DE VÍDEO' : r.cpu > r.med * .8 ? 'quem segura é o PROCESSADOR' : 'o quadro sobra: quem segura é o navegador, o monitor ou o sistema (aba, economia de energia, outra janela)', f = (v, n = 1) => v === null ? '   —' : v.toFixed(n).padStart(6);
  el.style.display = 'block'; el.style.pointerEvents = 'auto'; el.style.userSelect = 'text'; el.textContent = 'Medindo o jogo como ele está, por 5 segundos. Não troque de aba.'; bench.on = true; const antes = { ...(await medir(5000)), q: QNAME[quality], res: Math.round(resScale * 100) }; bench.lost = false; fixedRes = 1; manualQ = true; resScale = 1; resize(); el.style.display = 'block';
  for (const pt of ['masp', 'trianon']){
    goTo(pt);
    // a linha "(imagem em 30%)" não desliga nada: desenha tudo igual com menos pontos. Se o envio do desenho cair junto, ele estava esperando a placa de vídeo, e não fazendo conta
    for (const nome of ['(tudo ligado)', '(imagem em 30%)', ...PARTES]){
      el.textContent = `Diagnóstico em andamento: ${pt} · sem ${nome} (${rows.length + 1} de ${2 * (PARTES.length + 2)}). Não troque de aba.`;
      const r30 = nome === '(imagem em 30%)'; if (r30){ fixedRes = resScale = .3; resize(); }
      if (nome[0] !== '(') parte(nome, false); await wait(900); const r = await medir(2200); if (nome[0] !== '(') parte(nome, true);
      if (r30){ fixedRes = resScale = 1; resize(); }
      rows.push({ ponto: pt, sem: nome, ...r });
    }
  }
  window.__diag = { rows, antes, placa: PLACA.nome, tipoDePlaca: PLACA.tipo, janela: [innerWidth, innerHeight], dpr: devicePixelRatio, preset: quality, focoPerdido: bench.lost };
  manualQ = saved.manualQ; fixedRes = saved.fixedRes; resScale = saved.resScale; P.fromArray(saved.p); yaw = lastYaw = saved.yaw; pitch = saved.pitch; fly = saved.fly; resize(); bench.on = false;
  const sz = new THREE.Vector2(composer.renderTarget2.width, composer.renderTarget2.height);
  const lines = [`DIAGNÓSTICO · placa ${PLACA.curto} (${PLACA.tipo}) · preset ${QNAME[quality]} · imagem ${sz.x}×${sz.y} · janela ${innerWidth}×${innerHeight} · dpr ${devicePixelRatio}`,
    bench.lost ? 'ATENÇÃO: a aba perdeu o foco durante o teste. Estes números NÃO valem.' : 'Aba em foco durante todo o teste. Cada linha desliga UMA parte; quanto mais o tempo cai, mais ela custa.',
    `Como estava: ${antes.q}, imagem a ${antes.res}%, ${antes.fps.toFixed(0)} fps, quadro ${antes.med.toFixed(1)} ms, placa ${antes.gpu ? antes.gpu.toFixed(1) : '?'} ms, processador ${antes.cpu ? antes.cpu.toFixed(1) : '?'} ms: ${quem(antes)}.`,
    ...['masp', 'trianon'].map((p) => { const L = rows.filter((r) => r.ponto === p), t = L[0], g = t.gpu ? 'gpu' : 'med'; return `Mais pesados em ${p}: ` + L.slice(2).map((r) => [r.sem, t[g] - r[g]]).sort((a, b) => b[1] - a[1]).slice(0, 5).map(([n, v]) => n + ' ' + v.toFixed(1) + ' ms').join(', '); }),
    `Tempo: ${env.mode}, chão molhado ${Math.round(U.wet.value * 100)}%, versão ${window.__VERSAO__}.`,
    'ponto    sem              fps   intervalo ms   GPU ms   CPU ms'];
  for (const r of rows) lines.push(`${r.ponto.padEnd(8)} ${r.sem.padEnd(14)} ${f(r.fps)}   ${f(r.med)}       ${f(r.gpu)}   ${f(r.cpu)}`);
  lines.push('pos = todo o pós-processamento; efeitos = último passe (gotas, nitidez, cor). Os mesmos números ficam em window.__diag.');
  el.textContent = lines.join('\n');
}
function gpuBegin(){ if (!tq || gpuQ || gpuPend.length > 8 || (!(debugOn || bench.on) && ++gpuPula % 6)) return; gpuQ = gl.createQuery(); gl.beginQuery(tq.TIME_ELAPSED_EXT, gpuQ); }
function gpuEnd(){
  if (gpuQ){ gl.endQuery(tq.TIME_ELAPSED_EXT); gpuPend.push(gpuQ); gpuQ = null; }
  while (gpuPend.length && gl.getQueryParameter(gpuPend[0], gl.QUERY_RESULT_AVAILABLE)){
    const q = gpuPend.shift(), bad = gl.getParameter(tq.GPU_DISJOINT_EXT), ms = gl.getQueryParameter(q, gl.QUERY_RESULT) / 1e6; gl.deleteQuery(q);
    if (!bad && ms > 0 && ms < 60){ gpuAvg = gpuAvg === null ? ms : gpuAvg + (ms - gpuAvg) * (debugOn || bench.on ? .08 : .2); if (bench.gpu) bench.gpu.push(ms); }
  }
}
function setDebug(on){ debugOn = on; $('dbg').style.display = on ? 'block' : 'none'; }
// memória de textura em uso (estimada) e quantos materiais ainda não usam textura fotográfica (regra: tem de chegar a zero)
let tex = { bytes: 0, flat: 0, total: 0 }, texAt = -1e9;
function texStats(){
  const seen = new Set(), mats = new Set(); let bytes = 0, flat = 0;
  scene.traverse((o) => {
    if (!o.isMesh) return;
    for (const m of (Array.isArray(o.material) ? o.material : [o.material])){
      if (!m || mats.has(m) || m.colorWrite === false) continue; mats.add(m); let foto = false;
      const add = (t) => { if (!t || !t.isTexture) return; if (t.userData.foto) foto = true; if (seen.has(t)) return; seen.add(t); const im = t.image || {}; bytes += (im.width || 0) * (im.height || 0) * 4 * (t.generateMipmaps ? 1.33 : 1); };
      for (const k in m){ const v = m[k]; if (v && v.isTexture) add(v); } if (m.uniforms) for (const k in m.uniforms) add(m.uniforms[k].value);
      if (!foto) flat++;
    }
  });
  tex = { bytes, flat, total: mats.size };
}
function debugText(){
  if (performance.now() - texAt > 2000){ texAt = performance.now(); texStats(); }
  const i = renderer.info, sz = new THREE.Vector2(composer.renderTarget2.width, composer.renderTarget2.height), sorted = frameMs.slice().sort((a, b) => a - b), n = sorted.length || 1;
  const avg = sorted.reduce((a, b) => a + b, 0) / n, p99 = sorted[Math.min(n - 1, Math.floor(n * .99))] || 0, med = sorted[Math.floor(n / 2)] || 0;
  $('dbg').textContent = [
    `placa de vídeo: ${PLACA.curto} (${PLACA.tipo}; ${META.texto})`,
    `cérebro (tecla I mostra): ${life.cerebro.compras} compras no ambulante · ${life.cerebro.encontros} encontros de conhecidos · ${life.cerebro.olharam} pararam para olhar batida`,
    ...(dirigir.ativo ? [`bonecos físicos: ${dirigir.bonecos.length}/8 agora · ${dirigir.bonecosFeitos} até aqui · ${dirigir.bonecoMs.toFixed(2)} ms por quadro para vestir a pele`] : []),
    ...(dirigir.ativo ? [`batidas ${dirigir.batidas} (a mais forte: ${dirigir.maiorBatida.toFixed(1)} m/s) · carros batidos com peso ${dirigir.batidos.length}/8 · pessoas: ${life.atropelados} derrubadas, ${life.fugas} fugiram, ${life.caidos} no chão`] : []),
    ...(dirigir.ativo && dirigir.estado ? [`carro: ${(dirigir.estado.v * 3.6).toFixed(0)} km/h · marcha ${dirigir.estado.marcha} · ${Math.round(dirigir.estado.rpm)} rpm · molas ${dirigir.meu.sus4.map((v) => (v * 100).toFixed(0)).join(' ')} cm · rodas no chão ${dirigir.estado.rodas.filter((r) => r.chao).length}/4 · física ${dirigir.passoMs.toFixed(2)} ms por quadro · ${dirigir.corposParados} corpos parados`] : []),
    `fps ${fpsShown.toFixed(1)} · quadro ${avg.toFixed(1)} ms (pior 1%: ${p99.toFixed(1)} ms)`,
    `GPU ${gpuAvg === null ? 'sem medição neste navegador' : gpuAvg.toFixed(1) + ' ms'} · CPU ${(cpuUpd + cpuDraw).toFixed(1)} ms (lógica ${cpuUpd.toFixed(1)} + envio do desenho ${cpuDraw.toFixed(1)})`,
    `por partes · lógica: trânsito e pessoas ${tp.vida.toFixed(1)} + sombras ${tp.sombra.toFixed(1)} · envio: reflexo ${tp.refl.toFixed(1)} + cena ${tp.cena.toFixed(1)} + pós ${tp.pos.toFixed(1)} ms`,
    `pessoas na rua ${life.pessoasNaRua}${life.people && life.people.retratos ? ' · com esqueleto ' + life.people.stats.perto + (life.people.temPele ? '' : ' (modelos ainda chegando)') + ' · versão leve ' + life.people.stats.longe : (erroPessoas ? ' · AVATARES FALHARAM: ' + erroPessoas : (life.people ? ' (montando os retratos de longe)' : ' (avatares ainda carregando; por enquanto bonecos simples)'))} · veículos ${life.vehicles.length}`,
    `intervalo entre quadros: mediana ${med.toFixed(1)} ms${desligadas.length ? ' · DESLIGADO: ' + desligadas.join(', ') : ''}`,
    `draw calls ${dbgCalls} · triângulos ${(dbgTris / 1e6).toFixed(2)} mi`,
    `geometrias ${i.memory.geometries} · texturas ${i.memory.textures} · programas ${i.programs ? i.programs.length : '?'}`,
    `memória de textura ≈ ${(tex.bytes / 1048576).toFixed(0)} MB (estimativa, sem os alvos de renderização) · materiais sem textura fotográfica: ${tex.flat} de ${tex.total}`,
    `imagem ${sz.x}×${sz.y} (${Math.round(resScale * 100)}%) · janela ${innerWidth}×${innerHeight} · dpr ${devicePixelRatio}`,
    `preset ${QNAME[quality]} ${manualQ ? 'travado' : 'auto'} · modo ${env.mode}`,
    `x ${P.x.toFixed(1)} · y ${P.y.toFixed(1)} · z ${P.z.toFixed(1)} · yaw ${deg(yaw)}° · pitch ${deg(pitch)}° · altura do nº ${Math.round(1578 + P.x)}`,
    `aba ${document.hidden ? 'oculta' : 'visível'} · ${document.hasFocus() ? 'com foco' : 'SEM FOCO (fps pode estar limitado pelo navegador)'}`,
  ].join('\n');
}
let dbgCalls = 0, dbgTris = 0;
// tecla R: mostra na tela o atlas de retratos das pessoas de longe, como está na placa de vídeo, com a conta de células vazias
function mostraAtlas(){
  let c = document.getElementById('atlasVer'); if (c){ c.remove(); return; }
  const pp = life.people; c = document.createElement('div'); c.id = 'atlasVer'; c.style.cssText = 'position:fixed;right:12px;bottom:12px;z-index:70;background:#000c;border:1px solid #fff4;border-radius:8px;padding:8px;color:#ddd;font:12px system-ui;max-width:min(70vw,720px)';
  if (!pp || !pp.retratos){ c.textContent = pp ? 'Retratos ainda sendo montados. Aperte R de novo em alguns segundos.' : 'Os avatares ainda não chegaram. Aperte R de novo em alguns segundos.'; document.body.appendChild(c); return; }
  const cv = document.createElement('canvas'), g = cv.getContext('2d'), n = pp.avatares.length; cv.width = 768 * 2; cv.height = 256 * Math.ceil(n / 2); cv.style.cssText = 'display:block;width:100%;height:auto;max-height:70vh;background:repeating-conic-gradient(#333 0 25%,#555 0 50%) 0 0/16px 16px';
  for (let a = 0; a < n; a++) g.drawImage(pp.leve.tela, 0, a * 256, 768, 256, (a % 2) * 768, Math.floor(a / 2) * 256, 768, 256);
  const t = document.createElement('div'); t.id = 'atlasTxt'; t.textContent = `Gente ao longe: ${n} avatares desta visita, versão leve de ${pp.leve.tri.map((x) => Math.round(x)).join(' e ')} triângulos, caminhada assada em 32 passos · corpo, rosto e cabelo de cada um · R fecha`;
  c.appendChild(t); c.appendChild(cv); document.body.appendChild(c);
}
window.__atlas = mostraAtlas;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
// benchmark: percorre os cinco pontos de teleporte em cada preset, com resolução travada em 100%, e mostra fps médio e mínimo
async function runBench(){
  if (bench.on || STILL) return; if (!entered) $('go').click();
  const saved = { quality, manualQ, resScale, fixedRes, p: P.toArray(), yaw, pitch, fly }, rows = [], el = $('bench');
  bench.on = true; bench.lost = false; fixedRes = 1; manualQ = true; el.style.display = 'block';
  const pts = Object.keys(SPOTS), seq = ['ultra', 'med', 'low'];
  for (const q of seq){
    setQuality(q, true);
    for (const pt of pts){
      goTo(pt); el.textContent = `Benchmark em andamento: ${QNAME[q]} · ${pt} (${rows.length + 1} de ${seq.length * pts.length}). Não troque de aba.`;
      await wait(1300); const r = await medir(3600);
      rows.push({ preset: QNAME[q], ponto: pt, ...r, mp: new THREE.Vector2(composer.renderTarget2.width, composer.renderTarget2.height) });
    }
  }
  Object.assign(window, { __bench: { rows, placa: PLACA.nome, tipoDePlaca: PLACA.tipo, janela: [innerWidth, innerHeight], dpr: devicePixelRatio, modo: env.mode, focoPerdido: bench.lost } });
  quality = saved.quality; manualQ = saved.manualQ; fixedRes = saved.fixedRes; resScale = saved.resScale; P.fromArray(saved.p); yaw = lastYaw = saved.yaw; pitch = saved.pitch; fly = saved.fly; resize(); bench.on = false;
  const lines = [`BENCHMARK · placa ${PLACA.curto} (${PLACA.tipo}) · janela ${innerWidth}×${innerHeight} · dpr ${devicePixelRatio} · modo ${env.mode} · resolução travada em 100% (teto de 1080p no Ultra)`,
    bench.lost ? 'ATENÇÃO: a aba perdeu o foco ou ficou oculta durante o teste. Estes números NÃO valem; repita com a aba na frente.' : 'Aba em foco durante todo o teste.',
    'preset   ponto     imagem       fps médio   fps mínimo   intervalo   GPU       CPU'];
  for (const r of rows) lines.push(`${r.preset.padEnd(8)} ${r.ponto.padEnd(9)} ${(r.mp.x + '×' + r.mp.y).padEnd(11)} ${r.fps.toFixed(1).padStart(7)}     ${r.min.toFixed(1).padStart(7)}     ${r.med.toFixed(1).padStart(5)} ms   ${r.gpu === null ? '   —   ' : r.gpu.toFixed(1).padStart(5) + ' ms'}   ${r.cpu === null ? '—' : r.cpu.toFixed(1) + ' ms'}`);
  // limite externo: o navegador segura a animação em cerca de 30 quadros quando a aba não é a que está de fato na tela, mesmo dizendo que tem foco
  const ext = rows.filter((r) => r.med > 30 && r.med < 37 && (r.gpu ?? 99) + (r.cpu ?? 99) < 20).length;
  if (ext >= rows.length / 2) lines.splice(2, 0, 'AVISO: LIMITE EXTERNO DE CERCA DE 30 FPS. O intervalo entre quadros ficou em 33 ms com GPU + CPU abaixo de 20 ms: o navegador está segurando a animação (aba fora da tela). O fps desta rodada não vale; julgue por GPU + CPU.');
  window.__bench.limiteExterno = ext >= rows.length / 2;
  lines.push('O fps nunca passa da taxa do monitor; quando ele encosta nela, compare pelo tempo de GPU (16,6 ms = 60 fps).', 'Tecla B repete. Tecla H esconde os painéis. Os mesmos números ficam em window.__bench.');
  el.textContent = lines.join('\n');
}
// enquanto a abertura passa, a cidade não é desenhada a 60 quadros: só alguns quadros de aquecimento, em momento sem filme (ver js/abertura.js)
let aquece = 0, tAquece = 0, prontoJa = false;
function seguraAbertura(now){
  if (!ABRE.abre.ativa) return false; ABRE.progresso(Math.min(.99, window.__cargaTotal || 0)); const f = ABRE.fase(), calmo = f === 'espera' || f === 'letras' || f === 'artes';
  // tudo carregado: seis quadros espaçados (compila, envia texturas e assenta a cena) e aí o título pode entrar
  if (tudoPronto && !prontoJa && calmo && now - tAquece > 40){ tAquece = now; if (ensaio.ok && ++aquece >= 6){ prontoJa = true; setTimeout(() => ABRE.pronto(), 60); } last = now / 1000 - .016; return false; }
  // um quadro antes, assim que os carros chegam, para dividir o trabalho
  if (!tudoPronto && window.__jogavel && aquece === 0 && calmo){ aquece = 1; last = now / 1000 - .016; return false; }
  return true;
}
// a placa nunca faz a página esperar (js/naotrava.js): o que ainda está sendo compilado fica de fora do quadro e entra quando estiver pronto
const guarda = window.__naoTrava = criaGuarda(renderer), ensaio = criaEnsaio(guarda, { luz }); let tDes = 0, sombraFalta = false; const medida = criaMedida(), MSAA = composer.renderTarget2.samples || 0; guarda.cenas.add(scene).add(luz.sombra.palco).add(luz.sombra.vivos); window.__placaOk = STILL;
const faltaCarga = window.__falta = () => { const c = window.__cargaTotal || 0; if (!window.__jogavel) return document.getElementById('cargaTxt')?.textContent || 'Baixando a cidade'; if ($('vela')) return 'Erguendo o MASP'; if (!tudoPronto) return c < 1 ? `Chegando gente e carros, ${Math.round(c * 100)}%` : 'Erguendo a Rua Augusta'; const n = guarda.fila; return n ? `Preparando a imagem: ${n === 1 ? 'falta 1 material' : `faltam ${n} materiais`}` : 'Acendendo as luzes'; };
const coberto = () => ABRE.abre.ativa || !!$('vela') || (UI.ui && UI.ui.tela === 'carga');
let falhas = 0; function loop(now){ try { quadro(now); } catch (e){ falhas++; window.__falhas = falhas; if (falhas < 6 || falhas % 600 === 0) console.error('quadro pulado', falhas, e); U.time.value += 1 / 60; requestAnimationFrame(loop); } }
function quadro(now){
  if (seguraAbertura(now)){ setTimeout(() => requestAnimationFrame(loop), 90); return; }
  if (!filaGL.cabe()){ requestAnimationFrame(loop); return; }      // a placa ainda tem dois quadros na fila: esperar evita a travada de 36 a 48 ms (js/luz/fila.js)
  const cob = !ensaio.ok && coberto(); if (cob && !tudoPronto && now - tDes < 200){ requestAnimationFrame(loop); return; } tDes = now;      // coberta e ainda baixando: só o bastante para a placa ir compilando
  const t = now / 1000, raw = t - last, dt = raw > .001 ? Math.min(.05, raw) : .001; last = t;
  renderer.info.reset();
  tReflQ = tCenaQ = 0;
  const c0 = performance.now(), yaw0 = yaw, giro = cob ? ensaio.giro() : 0; guarda.abre(ensaio.ok ? 1 : 2); let c1; try { if (giro) yaw = lastYaw = yaw0 + giro; if (!UI.pausa) update(dt, t); if (giro) yaw = lastYaw = yaw0; if (SOM) quadroSom(); c1 = performance.now();
  if (guarda.pulos) sombraFalta = true; else if (sombraFalta){ sombraFalta = false; for (const c of luz.sombra.casc) c.pronto = false; }      // sombra guardada com alguém faltando: refaz
  gpuBegin(); if (SEMDESENHO){ /* só para o teste da entrada: mede o JavaScript sem o custo do desenho */ } else if (direto) renderer.render(scene, camera); else composer.render(); gpuEnd(); } finally { guarda.fecha(); }
  if (!ensaio.ok){ ensaio.passo(!!tudoPronto && window.__jogavel && !$('vela'), guarda.pulos); window.__ensaio = ensaio.andamento; if (ensaio.ok){ window.__placaOk = true; if (window.__folego) window.__folego.desliga(); window.__ensaioMs = Math.round(ensaio.ms); } }
  UI.quadro(canvas, dt); const c2 = performance.now();
  if (direto) tCenaQ = c2 - c1; tp.refl += (tReflQ - tp.refl) * .1; tp.cena += (tCenaQ - tReflQ - tp.cena) * .1; tp.pos += (c2 - c1 - tCenaQ - tp.pos) * .1;
  cpuUpd += (c1 - c0 - cpuUpd) * .1; cpuDraw += (c2 - c1 - cpuDraw) * .1; if (bench.cpu) bench.cpu.push(c2 - c0);
  dbgCalls = renderer.info.render.calls; dbgTris = renderer.info.render.triangles;
  const seen = !document.hidden && document.hasFocus();
  medida.quadro(raw * 1000, seen, now);
  if (!medida.vale){ pesou = good = 0; }
  // voltou para a aba: a imagem volta ao teto desta placa, a medida velha some e tudo é medido de novo
  if (medida.voltou){ gpuAvg = null; acc = nfr = 0; frameMs.length = 0; if (ensaio.ok && !manualQ && fixedRes === null && !touch && PLACA.tipo === 'dedicada' && (quality !== META.teto || resScale < (META.resIni ?? META.resMax) || (MSAA && !composer.renderTarget2.samples))){ quality = META.teto; resScale = META.resIni ?? META.resMax; raised = false; if (MSAA) for (const k of ['renderTarget2']){ composer[k].samples = MSAA; composer[k].dispose(); } resize(); } }
  if (!document.hidden && raw < 1.5){ acc += raw; nfr++; frameMs.push(raw * 1000); if (frameMs.length > 240) frameMs.shift(); if (bench.dts) bench.dts.push(raw); }
  if (bench.on && !seen) bench.lost = true;
  if (acc > 1.2){
    const fps = nfr / acc; acc = nfr = 0; fpsShown = fps;
    // qualidade automática: só com a aba visível e em foco (aba em segundo plano tem o fps cortado pelo navegador) e sempre com aviso
    // enquanto a carga não termina (e nos 4 s seguintes) os engasgos são da carga, não da cena: a resolução não desce por causa deles
    const calmo = tudoPronto && performance.now() - tudoPronto > 4000;
    // limite externo: o navegador segura a animação em cerca de 30 quadros (intervalo de 33 ms) com GPU e CPU folgados. Aí o fps não diz nada sobre a cena
    { const sm = frameMs.slice().sort((a, b) => a - b), med = sm[Math.floor(sm.length / 2)] || 0; limiteExt = med > 31 && med < 36 && (gpuAvg ?? 0) + cpuUpd + cpuDraw < 22; }
    if (entered && !STILL && !bench.on && !document.hidden && fixedRes === null){
      // com medição de GPU, quem decide é o tempo da placa de vídeo (meta: 12 ms). Sem ela, o fps, e nunca quando o limite é externo
      // quadro lento por causa do processador não melhora com menos pontos na tela: só embaça. Então a imagem só cai quando é a placa que está lenta, por duas medições seguidas e com a aba na frente
      const pesado = seen && (gpuAvg !== null ? gpuAvg > META.gpuPesado : (fps < META.fpsPesado && !limiteExt && cpuUpd + cpuDraw < 550 / fps)), folgado = gpuAvg !== null ? gpuAvg < META.gpuFolgado : fps > META.fpsFolgado, resTeto = manualQ ? 1 : (gpuAvg !== null && gpuAvg < 6.5 && !PLACA.integrada && quality === 'ultra' && prInt < (devicePixelRatio || 1) - .01) ? 1.25 : Math.max(META.resMax, resScale);      // placa muito livre em tela densa: mais pontos, imagem mais nítida
      pesou = pesado ? pesou + 1 : 0;
      if (pesou >= 2 && calmo && medida.podeBaixar){
        good = pesou = 0;
        if (resScale > RES_MIN){ resScale = Math.max(RES_MIN, resScale * (gpuAvg !== null ? clamp(Math.sqrt((META.gpuAlvo + .5) / gpuAvg), .8, .95) : .88)); resize(); }
        else if (composer.renderTarget2.samples){ for (const k of ['renderTarget2']){ composer[k].samples = 0; composer[k].dispose(); } }
        else if (!manualQ && quality !== 'low' && PLACA.tipo !== 'dedicada'){      // na placa dedicada o Ultra não troca sozinho no meio do jogo: a pessoa vê a imagem mudar
          const from = quality; quality = quality === 'ultra' ? 'med' : 'low'; resScale = META.resMax; resize(); toast(`Placa de vídeo no limite: qualidade automática passou de ${QNAME[from]} para ${QNAME[quality]}. Clique num preset (ou tecla T) para travar.`, 7); }
      } else if (folgado && ++good >= 2){
        // sobe de uma vez o quanto a folga permite (o custo cresce com o número de pontos, então o passo é a raiz da folga), até 30% por vez
        if (resScale < resTeto){ good = 0; resScale = Math.min(resTeto, resScale * (gpuAvg !== null ? clamp(Math.sqrt((META.gpuAlvo - .5) / Math.max(gpuAvg, 1)), 1.05, 1.3) : clamp(Math.sqrt(fps / 62), 1.07, 1.25))); resize(); }
        else if (!manualQ && !raised && good >= 8 && quality !== META.teto && quality !== 'ultra' && !touch){ good = 0; raised = true; const from = quality; quality = quality === 'low' ? 'med' : 'ultra'; resize(); toast(`Placa de vídeo com folga: qualidade automática subiu de ${QNAME[from]} para ${QNAME[quality]}.`, 6); }
      }
    }
  }
  if (t - hudT > .25){
    hudT = t; place();
    $('stats').textContent = `${modeTxt} · ${Math.round(fpsShown)} fps · resolução ${Math.round(resScale * 100)}% · ${QNAME[quality]} ${manualQ ? 'travado' : 'auto'}${seen ? '' : ' · aba sem foco'}${limiteExt ? ' · LIMITE EXTERNO de 30 quadros (o navegador está segurando; o fps não vale, veja GPU e CPU)' : ''}${loadTxt}`;
    if (debugOn) debugText(); updateAudio();
  }
  filaGL.mandou(); requestAnimationFrame(loop);
}

function start(d){
  if (d && d.p){ P.fromArray(d.p); yaw = lastYaw = d.yaw; pitch = d.pitch; fly = !!d.fly; if (QUAL[d.q]) quality = d.q; if (d.in){ entered = true; $('start').style.display = 'none'; document.body.classList.add('in'); } }
  window.claude?.hot?.snapshot?.(() => ({ p: P.toArray(), yaw, pitch, fly, q: quality, in: entered, m: env.mode }));
  // ?modo= aceita os nomes do menu e apelidos (aovivo, dia); ?hora= aceita 14 ou 14:00. O que vem no endereço vale mais que o último modo usado.
  const APELIDO = { aovivo: 'vivo', 'ao-vivo': 'vivo', live: 'vivo', dia: 'sol', ensolarado: 'sol', chuva: 'noite' };
  let mq = (Q.get('modo') || '').toLowerCase().replace(/[\s_]/g, ''); mq = APELIDO[mq] || mq;
  let m0 = mq || (d && d.m); try { m0 = m0 || localStorage.getItem('paulista-modo'); } catch (_) {}
  if (Q.get('hora') && !mq){ const h = parseFloat(Q.get('hora')); m0 = h >= 6 && h < 18.5 ? 'sol' : 'seca'; }      // só a hora no endereço: tempo aberto naquela hora, e não a noite de chuva
  if (Q.get('hora')){ const h = Q.get('hora').trim(); env.setClock(/^\d{1,2}$/.test(h) ? h.padStart(2, '0') + ':00' : h); }
  env.setMode(STILL ? (window.__MODE__ || 'noite') : (m0 || 'noite')); env.update(0, 0, true);
  // parâmetros de teste do endereço
  if (SPOTS[Q.get('ir')]) goTo(Q.get('ir'));
  // ?carro=0..4 (ou parte do nome: uno, civic, hb20, voyage, logan) para o trânsito e leva a câmera a 0,5 m de um carro desse modelo.
  // &parte=pintura | farol | roda | interior | geral | capo escolhe o que olhar; &estado=limpo | sujo | velho força o estado daquele carro.
  const poseCarro = (k, parte, estado) => { const cars = life.cars; if (!cars) return null; const m = cars.modelos[k], c = life.vehicles.find((v) => v.model === k && Math.abs(v.x) < 260) || life.vehicles.find((v) => v.model === k); if (!m || !c) return null;
    const hw = m.larg / 2 - .1, V = { pintura: [.1, 1.05, hw + .5, .1, .85, 0], farol: [m.len / 2 + .5, .75, .35, m.len / 2 - .1, .66, .45], roda: (() => { const rr = (m.rodas || []).filter((r) => r[0] > 0 && r[2] > 0)[0] || [m.len * .3, .3, hw - .1, .3]; return [rr[0] + .35, .5, Math.max(rr[2], m.larg / 2) + .85, rr[0], rr[1], rr[2]]; })(), interior: [.15, 1.15, hw + .3, 0, .95, 0], geral: [m.len * .62, 1.3, hw + 2.1, 0, .68, 0], capo: [m.len * .3, 1.35, hw + .35, m.len * .3, .95, 0] }[parte] || null; if (!V) return null;
    const E = { limpo: [0, 0], sujo: [.9, .15], velho: [.5, 1] }[estado]; if (E){ c.dirt = E[0]; c.age = E[1]; }
    const px = c.x + c.dir * V[0], pz = c.z + c.dir * V[2], dx = c.x + c.dir * V[3] - px, dz = c.z + c.dir * V[5] - pz, dy = V[4] - V[1]; return [px, V[1], pz, Math.atan2(-dx, -dz), Math.atan2(dy, Math.hypot(dx, dz))]; };
  window.__carroPose = poseCarro;
  // a física do carro (3 MB) chega em segundo plano, depois do cenário, para o F responder na hora
  Promise.all([assetsReady, life.carsReady]).then(() => setTimeout(() => dirigir.carregar(), STILL ? 0 : 2500));
  // ?teste=atropelo: você fica a pé na esquina; um carro vem sozinho pela travessa e atinge um adulto parado na frente dele (boneco físico). Depois o carro é seu (F).
  if (Q.get('teste') === 'atropelo') life.carsReady.then(() => dirigir.carregar()).then(async (ok) => { if (!ok || !life.cars) return;
    for (let k = 0; k < 240 && !(life.people && life.people.temPele); k++) await new Promise((r) => setTimeout(r, 250));
    const cand = life.vehicles.filter((v) => { const m = life.cars.modelos[v.model]; return m && m.tipo < 3 && m.rodas; }), c = cand.find((v) => life.cars.modelos[v.model].id === 'hyundai-hb20') || cand[0]; if (!c) return;
    P.set(-45.5, groundH(-45.5, -20.5) + EYE, -20.5); yaw = lastYaw = 1.084; pitch = -.12; fly = false; vel.set(0, 0, 0);
    dirigir.estaciona(c, -54, -44, -Math.PI / 2); const quem = life.plantar(-54, -30, 40); window.__atropelo = { quem };
    toast('Teste do boneco físico: o carro branco vem sozinho pela travessa e atinge a pessoa parada. I mostra o que ela pensa; depois, F entra no carro.', 9);
    setTimeout(() => dirigir.demo(3.4), STILL ? 0 : 2500); });
  // ?teste=drift (&tracao=t põe o motor nas rodas de trás): pátio vazio de asfalto com cones e a leitura da deriva
  if (Q.get('teste') === 'drift') life.carsReady.then(() => dirigir.carregar()).then((ok) => { if (!ok || !life.cars) return; const tras = Q.get('tracao') === 't', cq = (Q.get('modelo') || (tras ? 'voyage' : 'hb20')).toLowerCase(), k = Math.max(0, life.cars.modelos.findIndex((m) => m.id.includes(cq))), c = life.vehicles.find((v) => v.model === k); if (!c) return;
    const X = -2540, Z = 0, CX = -2000, MX = 600, MZ = 160, A = pbr('tex/asfalto'), g = new THREE.PlaneGeometry(MX * 2, MZ * 2);      // 1,2 km de reta (recado EH); X = começo
    g.rotateX(-Math.PI / 2); const uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) * MX / 2, uv.getY(i) * MZ / 2); for (const t of [A.c, A.n]){ t.wrapS = t.wrapT = THREE.RepeatWrapping; }
    const chaoM = std({ map: A.c, normalMap: A.n, roughness: .92, metalness: 0 }); chaoM.polygonOffset = true; chaoM.polygonOffsetFactor = -2; chaoM.polygonOffsetUnits = -8; const chao = new THREE.Mesh(g, chaoM); chao.position.set(CX, .012, Z); scene.add(chao); dirigir.patio(CX, Z, MX, MZ, tras ? { tracao: 't', torque: 210 } : null);
    for (let i = 0; i < 8; i++) dirigir.cone(X + 20 + i * 12, Z + 12); for (let i = 0; i < 12; i++){ const a = i / 12 * Math.PI * 2; dirigir.cone(X + 60 + Math.cos(a) * 14, Z - 45 + Math.sin(a) * 14); }
    dirigir.estaciona(c, X, Z, 0); entraNoCarro(c); medeDeriva = true;
    setInterval(() => { const m = dirigir.meu; if (m && (m.x > CX + MX - 12 || m.x < CX - MX + 6 || Math.abs(m.z - Z) > MZ - 6)){ dirigir.estaciona(m, X, Z, 0); toast('Fim do pátio: de volta ao começo', 2.5); } }, 100); toast('Pátio do drift: ganhe 50 km/h, vire o volante e segure Espaço. O número ao lado da velocidade é a deriva em graus. &tracao=t no endereço troca para tração traseira.', 10); });
  // ?teste=distancia&modelo=voyage: um carro parado na avenida e a câmera se afastando dele, de 5 a 400 m, indo e voltando, com a distância na tela
  if (Q.get('teste') === 'distancia') life.carsReady.then(() => { if (!life.cars) return; const cq = (Q.get('modelo') || 'voyage').toLowerCase(), k = Math.max(0, life.cars.modelos.findIndex((m) => m.id.includes(cq))), c = life.vehicles.find((v) => v.model === k); if (!c) return;
    life.congela = true; for (const v of life.vehicles) if (v !== c) v.x = 900; life.tomar(c); c.x = -290; c.z = 6.4; c.v = 0; c.ux = 1; c.uz = 0; c.fis = new THREE.Matrix4().makeTranslation(-290, 0, 6.4); fly = true;
    let d = 5, s = 1; const vai = (m) => { P.set(-290 + m, 2.2, 6.4 + 2.6); yaw = lastYaw = Math.atan2(m, 2.6); pitch = -Math.atan2(1.45, m); vel.set(0, 0, 0); }; vai(5); window.__distancia = { vai }; if (Q.get('parado') !== null) return;
    setInterval(() => { d += s * .25; if (d > 400) s = -1; if (d < 5) s = 1; vai(d); toast(`${life.cars.modelos[k].id} a ${Math.round(d)} m · degraus: 45, 120 e 350 m`, 2); }, 33); });
  // ?teste=dirigir: abre a pé ao lado de um carro parado na travessa do nº 1525 (fora do trânsito), de frente para a avenida. F entra.
  // ?teste=divisa: a câmera corre a 80 km/h pelo canteiro, de +240 a +925, cruzando as divisas dos blocos de 230 m, e mostra o pior quadro de cada trecho (critério: nenhum acima de 50 ms)
  if (Q.get('teste') === 'divisa') PRONTO.then(() => setTimeout(() => { fly = false; let x = 240, ant = performance.now(); const q = [], div = [345, 575, 805]; window.__divisa = { q, fim: false };
    const anda = (t) => { const ms = t - ant; ant = t; if (x > 242) q.push([x, ms]); x += 80 / 3.6 * Math.min(ms, 200) / 1000; P.set(x, 1.75, 0); yaw = lastYaw = -Math.PI / 2; pitch = .04; vel.set(0, 0, 0);
      if (x < 925){ requestAnimationFrame(anda); return; } const pior = (a, b) => Math.max(0, ...q.filter(([u]) => u >= a && u < b).map((v) => v[1])); window.__divisa.fim = true;
      toast('Divisas dos blocos a 80 km/h, pior quadro: ' + div.map((d) => `+${d}: ${pior(d - 30, d + 30).toFixed(0)} ms`).join(' · ') + ` · corrida inteira: ${pior(0, 999).toFixed(0)} ms · acima de 50 ms: ${q.filter((v) => v[1] > 50).length} de ${q.length} quadros`, 60); };
    requestAnimationFrame((t) => { ant = t; requestAnimationFrame(anda); }); }, 4000));
  // ?teste=gente&dist=80: uma pessoa vem andando na sua direção a partir dessa distância, em volta sem fim; a tela diz a distância e qual versão está sendo desenhada
  // ?teste=npc&n=24: gente em grade debaixo do vão do museu, com a ficha de cada um. Sortear troca as sementes; clicar numa pessoa faz ela falar
  if (Q.get('teste') === 'npc') Promise.all([life.peopleReady, falas.pronto]).then(() => { const n = clamp(+(Q.get('n') || 24), 1, 40), W = Math.ceil(n / 4), quem = [], cx = document.createElement('div'), SIT = Object.keys(falas.dados.jeitos.clt.falas); semRua = true;
    cx.innerHTML = '<div style="position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:60;display:flex;gap:8px;font:600 14px system-ui"><button id="npcS" style="padding:9px 14px">Sortear</button><button id="npcT" style="padding:9px 14px">Uma cena</button><select id="npcF" style="padding:8px"></select><select id="npcH" style="padding:8px"><option value="">hora do jogo</option><option value="13">13 h</option><option value="22">22 h</option></select></div>'; document.body.append(cx);
    const sel = cx.querySelector('#npcF'); for (const x of SIT){ const o = document.createElement('option'); o.value = x; o.textContent = x.replace('_', ' '); sel.append(o); } const hr = cx.querySelector('#npcH');
    P.set(0, 4.6, 20.6); yaw = lastYaw = Math.PI; pitch = -.36; fly = true; vel.set(0, 0, 0); let d = 0; for (let k = 0; k < n; k++){ const i = life.plantar((k % W - (W - 1) / 2) * 2.1 + (Math.floor(k / W) % 2 ? 1.05 : 0), 26 + Math.floor(k / W) * 2.3, 1e6, d); if (i < 0) break; d = i + 1; quem.push(i); life.peds[i].teste = 1; }
    const tags = quem.map(() => { const e = document.createElement('div'); e.style.cssText = 'position:fixed;z-index:50;transform:translate(-50%,-100%);background:#0b0d12cc;color:#eee;font:11px/1.25 system-ui;padding:3px 6px;border-radius:5px;white-space:nowrap;cursor:pointer;text-align:center'; cx.append(e); return e; });
    const sorteia = () => { for (const i of quem){ const p = life.peds[i]; p.semente = Math.floor(Math.random() * 4e9); p.npc = null; if (hr.value){ const f = life.people.ficha(i); p.npc = falas.gera(i, +hr.value); } } escreve(); }, escreve = () => quem.forEach((i, k) => { const g = falas.dele(i); tags[k].innerHTML = '<b>' + NOMES[g.jeito] + '</b><br>' + g.anos + ' anos, ' + g.temperamento + '<br>' + g.passo; });
    tags.forEach((e, k) => e.addEventListener('click', () => { const t = falas.diz(quem[k], sel.value, { sempre: true }); if (!t) toast(soundOn && AC ? 'Todas as falas dessa situação já tocaram nos últimos 12 minutos.' : 'Clique uma vez na cena e ligue o som.', 3); })); cx.querySelector('#npcS').onclick = sorteia; hr.onchange = sorteia;
    cx.querySelector('#npcT').onclick = () => { for (const i of quem) life.peds[i].paraT = 0; const c = falas.cena(); for (const i of quem) life.peds[i].paraT = 1e6; toast(c ? 'Conversa ' + c : 'Ninguém aqui combina com uma cena inédita. Sorteie de novo.', 3); }; escreve();
    const v = new THREE.Vector3(); const poe = () => { quem.forEach((i, k) => { const p = life.peds[i]; v.set(p.x, groundH(p.x, p.z) + 1.86 * p.sc + .06, p.z).project(camera); const on = v.z < 1; tags[k].style.display = on ? 'block' : 'none'; tags[k].style.left = (v.x * .5 + .5) * innerWidth + 'px'; tags[k].style.top = (-v.y * .5 + .5) * innerHeight + 'px'; tags[k].style.zIndex = 50 - Math.floor(p.z - 26); }); requestAnimationFrame(poe); }; poe(); window.__npc = { quem, sorteia }; });
  if (Q.get('teste') === 'gente') life.peopleReady.then(() => { const D = clamp(+(Q.get('dist') || 80), 4, 280), L = life.peds, i = L.findIndex((p, k) => k > 40 && p.v > 0 && p.lider === undefined && p.seg === undefined), p = L[i]; P.set(290, 1.78, .5); yaw = lastYaw = -Math.PI / 2; pitch = 0; window.__gente = { i, D }; const volta = () => { p.x = P.x + D; p.z = p.z0 = -.4; p.dir = -1; };
    volta(); let ant = ''; setInterval(() => { if (p.dir !== -1 || p.x < P.x + 2.6 || p.x > P.x + D + 2) volta(); p.z0 = -.4; const m = life.people.mov[i], d = p.x - P.x, txt = `${Math.round(d / 2) * 2} m · ${m.slot ? (m.pele < 1 ? 'trocando para o avatar completo' : 'avatar completo') : d < 25 ? 'versão leve, 1.500 triângulos' : 'versão mais leve, 420 triângulos'}`; if (txt !== ant){ ant = txt; toast(txt, 3); } }, 100); });
  if (['dirigir', 'carro', 'nan'].includes(Q.get('teste'))) life.carsReady.then(() => dirigir.carregar()).then((ok) => { if (!ok || !life.cars) return;
    const ids = ['hyundai-hb20', 'vw-voyage', 'fiat-uno'], cand = life.vehicles.filter((v) => { const m = life.cars.modelos[v.model]; return m && m.tipo < 3 && m.rodas; }), c = cand.find((v) => life.cars.modelos[v.model].id === (Q.get('modelo') || Q.get('teste') !== 'dirigir' ? life.cars.modelos.find((m) => m.id.includes(Q.get('modelo') || 'tor-quintal'))?.id : ids[0])) || cand[0]; if (!c) return;
    dirigir.estaciona(c, -54, -27, -Math.PI / 2); P.set(-51.6, groundH(-51.6, -27) + EYE, -26.2); yaw = lastYaw = Math.PI / 2; pitch = -.08; fly = false; vel.set(0, 0, 0);
    toast('Teste de dirigir: o carro parado à sua frente é seu. F entra · W S A D · Espaço freio de mão · V câmera · F sai (parado). Qualquer outro carro de passeio também serve.', 9); });
  if (Q.get('carro') !== null) life.carsReady.then(() => { const cq = Q.get('carro'), k = /^\d+$/.test(cq) ? +cq : (life.cars ? life.cars.modelos.findIndex((m) => m.id.includes(cq.toLowerCase())) : -1);
    life.congela = true; const ps = poseCarro(k, Q.get('parte') || 'pintura', Q.get('estado')); if (!ps) return; P.set(ps[0], ps[1], ps[2]); yaw = lastYaw = ps[3]; pitch = ps[4]; fly = true; });
  // ?num=1811 leva à calçada em frente a esse número, olhando para a fachada
  if (qn('num') !== null){ const nn = qn('num'), odd = Math.round(nn) % 2 === 1; P.set(clamp(nn - 1578, -300, 925), EYE + L.SWH, odd ? -17.5 : 17.5); yaw = lastYaw = odd ? 0 : Math.PI; pitch = .08; fly = false; }
  for (const nome of (Q.get('sem') || '').split(',').filter((v) => PARTES.includes(v))) parte(nome, false);
  if (qn('x') !== null && qn('z') !== null){ P.set(qn('x'), qn('y') ?? EYE + L.SWH, qn('z')); fly = Q.get('drone') === '1' || P.y > 3; }
  if (qn('yaw') !== null) yaw = lastYaw = qn('yaw') * Math.PI / 180; if (qn('pitch') !== null) pitch = clamp(qn('pitch') * Math.PI / 180, -1.45, 1.45);
  if (QUAL[Q.get('q')]){ quality = Q.get('q'); manualQ = true; resScale = 1; } if (Q.get('auto') === '0') manualQ = true;
  if (qn('res') !== null){ fixedRes = clamp(qn('res') / 100, .3, 1); resScale = fixedRes; }
  if (Q.get('hud') === '0') document.body.classList.add('nohud');
  resize();
  document.querySelectorAll('#nav [data-go]').forEach((b) => b.addEventListener('click', () => { if (!entered) $('go').click(); goTo(b.dataset.go); }));
  { const solta = () => { for (const k in keys) keys[k] = false; }, tomaMouse = () => { canvas.focus(); if (!touch && !mouseFree) try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (_) { /* o clique na cena prende */ } };
    const AJ = { qualidade: [() => !manualQ ? 0 : { low: 1, med: 2, ultra: 3 }[quality] || 0, (i) => { if (i) setQuality(['', 'low', 'med', 'ultra'][i], true); else { manualQ = false; resize(); } }], borrao: [() => borrao.f ? 1 : 0, () => $('borrao').click()], camPe: [() => camPe, (i) => { camPe = i; gravaCam('paulista-cam-pe', i); bracoPe.zera(); }], camCarro: [() => dirigir.camModo, (i) => { dirigir.trocaCamera(i); gravaCam('paulista-cam-carro', i); }], legenda: [() => legOn ? 1 : 0, () => trocaLegendas()] };
    const rua = () => life.rua && life.rua.rua; UI.liga({ dentro: () => entered, dirigindo: () => dirigir.dirigindo, voando: () => fly, conversando: () => !!escolheMenu || dialogo.aberto !== null && dialogo.aberto !== undefined, falando: () => legT > 0,
      pose: () => ({ x: P.x, y: P.y, z: P.z, yaw, pitch }), quem: () => dialogo.est.personagem, troca: (q) => { dialogo.troca(q); try { localStorage.setItem('paulista-personagem', q); } catch (e) { /* vale só agora */ } },
      policia: () => MISSAO && rua() ? rua().policia : null, viaturas: () => rua() ? rua().cidade.policia.unidades.map((u) => u.veic).filter(Boolean) : [], saude: () => { const j = MISSAO && rua() && rua().jogador; return j ? { saude: j.saude.sangue / 100, colete: (MISSAO.ciclo.porte.colete || 0) / 100 } : null; },
      relogio: () => { const c = MISSAO && rua() ? { h: rua().hora, dia: rua().dia } : env.horaCena(); return { h: c.h, dia: c.dia, modo: env.mode }; }, missao: () => MISSAO, temRua: () => !!life.rua, fechaMissao: () => window.__fechaMissao && window.__fechaMissao(), async abreMissao(){ if (!Q.get('modo') && env.mode === 'noite'){ UI.quieto = true; env.setMode('sol'); env.setClock('18:18'); env.update(0, 0, true); UI.quieto = false; } if (life.rua) await life.carsReady; return window.__abreMissao ? window.__abreMissao() : null; },
      entra: () => $('go').click(), poe: (p, j) => { fly = false; P.set(p.x, groundH(p.x, p.z) + EYE, p.z); yaw = lastYaw = p.yaw; pitch = p.pitch; vel.set(0, 0, 0); roll = 0; UI.quieto = true; if (j.modo) env.setMode(j.modo); if (j.modo !== 'vivo') env.setClock(String(Math.floor(j.h)).padStart(2, '0') + ':' + String(Math.floor(j.h % 1 * 60)).padStart(2, '0')); env.update(0, 0, true); UI.quieto = false; if (rua()) rua().pula(j.h, j.dia); },
      tiraDoCarro: () => { if (dirigir.dirigindo){ dirigir.meu.v = 0; saiDoCarro(); } }, solta, prende: tomaMouse, livraMouse: () => { solta(); if (document.pointerLockElement){ UI.vaiSoltar(); document.exitPointerLock(); } }, foco: () => canvas.focus(), som: (on) => { if (AC) on ? AC.resume() : AC.suspend(); }, volume: (x) => { volume = x; if (geral) geral.gain.value = soundOn ? volume : 0; },
      ajuste: (k, i) => { if (i === undefined) return AJ[k][0](); if (AJ[k][0]() !== i) AJ[k][1](i); }, acao: (t) => { if (t === 'E') abreFala(); else if (t === 'F') teclaF(); canvas.focus(); } }); }
  for (const b of document.querySelectorAll('[data-quem]')){ const marca = () => { for (const x of document.querySelectorAll('[data-quem]')) x.setAttribute('aria-pressed', String(x.dataset.quem === dialogo.est.personagem)); }; marca(); b.addEventListener('click', () => { dialogo.troca(b.dataset.quem); try { localStorage.setItem('paulista-personagem', b.dataset.quem); } catch (e) { /* vale só agora */ } marca(); }); }
  $('go').addEventListener('click', () => { ABRE.cala(); entered = true; document.body.classList.add('in'); $('start').style.display = 'none'; startAudio(); canvas.focus(); if (!touch && !mouseFree){ try { const p = canvas.requestPointerLock(); if (p && p.catch) p.catch(() => {}); } catch (_) {} } });
  if (touch) $('keys').textContent = 'Arraste à esquerda para andar e à direita para olhar';
  if (Q.get('debug') === '1') setDebug(true);
  if ((Q.get('entrar') === '1' || Q.get('bench') === '1' || Q.get('teste')) && !entered){ entered = true; document.body.classList.add('in'); $('start').style.display = 'none'; }
  if (Q.get('bench') === '1' && !STILL) setTimeout(runBench, 2500);
  if ((Q.get('diag') === '1' || Q.get('teste') === 'peso') && !STILL) PRONTO.then(() => setTimeout(runDiag, 6000));
  life.horaCena = () => env.horaCena(); life.temperatura = () => env.temperatura();
  // ordem da carga: cenário primeiro; as pessoas só começam a baixar depois dele (no teste parado, na hora)
  life.carsReady.then(() => { if (window.__carga) window.__carga('carros', 1, 1); });
  // pessoas em duas etapas (defeito 56, travada da entrada): a lista e os retratos prontos chegam já (são leves) e todo mundo aparece como figura plana;
  // os modelos com esqueleto só começam a baixar depois do cenário, e entram com as texturas enviadas uma por quadro e os materiais compilados sem bloquear
  life.carregarPessoas(); if (STILL) life.liberarPele(); else assetsReady.then(() => setTimeout(() => life.liberarPele(), 300));
  life.peopleReady.then(() => { if (life.people) life.people.usar(renderer, camera); });
  // dá para jogar quando os carros e as pessoas (ainda como figuras planas) chegaram; texturas finas, modelos com esqueleto e os outros céus entram depois, sem parar o jogo
  Promise.all([life.carsReady, life.peopleReady]).then(() => { if (window.__podeJogar) window.__podeJogar(); window.__jogavel = true; });
  PRONTO.then(() => { setTimeout(pedeTodosCeus, 1500); if (window.__carga) window.__carga('pessoas', 1, 1); tudoPronto = performance.now(); window.__tudoPronto = tudoPronto; const t0 = performance.now(); if (life.cars && !STILL && Q.get('cheio') !== '0') life.cars.ligaCheio(renderer, camera).then(() => { window.__cheio = Math.round(performance.now() - t0); }).catch((e) => console.error('O modelo cheio do carro não ficou pronto:', e)); });
  // retratos dos pedestres de longe: nos dois modos (jogo e teste). Sem eles, todo pedestre seria desenhado com esqueleto, a qualquer distância
  const retratos = life.peopleReady.then(async () => { try { if (life.people){ await life.people.pele; await life.people.assar(renderer); } } catch (e) { erroPessoas = String(e && e.message || e); console.warn('Retratos dos pedestres de longe não ficaram prontos:', e); } });
  // motoristas e pilotos: montados quando os carros e as pessoas já chegaram
  const sentados = Promise.all([retratos, life.carsReady]).then(() => { try { if (life.cars && life.people) life.cars.setMotoristas(fazMotoristas(life.people)); } catch (e) { console.warn('Motoristas não ficaram prontos:', e); } });
  resolvePronto(Promise.all([window.__obraPronta || window.__augustaPronta ? import('../obra/js/espera.js?v=71').then((m) => m.espera([window.__obraPronta, window.__augustaPronta], () => camera.position)) : null, assetsReady, retratos, life.carsReady, sentados, life.carsReady.then(() => life.cars && life.cars.perto)]));
  if (STILL){
    window.__frame = (t, pose) => { if (pose){ P.set(pose[0], pose[1], pose[2]); yaw = lastYaw = pose[3]; pitch = pose[4]; fly = pose[1] > 2.2; } for (let i = 0; i < 3; i++) update(.016, t + i * .016); composer.render(); place(); };
    window.__dbg = { U, cam: camera, scene, ground, composer, renderer, THREE, env, life, sombra, tp };
    Promise.all([assetsReady, retratos, life.carsReady, sentados]).then(() => { window.__ready = true; });
  } else {
    window.__dbg = { U, cam: camera, scene, ground, composer, renderer, THREE, env, life, sombra, tp };
    requestAnimationFrame((now) => { loop(now); loadTxt = ` · carregou em ${((performance.now() - T0) / 1000).toFixed(1).replace('.', ',')} s`; });
  }
}
if (window.claude?.hot?.ready) window.claude.hot.ready(start); else start(window.claude?.hot?.data ?? {});
