import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { carrega, abre, Carro, inteiro } from './carro.js';
import { criaMateriais, materialUnico, CORES } from './materiais.js';
import { biblioteca } from './biblioteca.js';
import { criaAmbiente, AMBIENTES } from './ambiente.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], Q = new URLSearchParams(location.search);
const V = window.VISOR = { THREE, parado: Q.has('parado') };
const tela = $('#tela'), renderer = new THREE.WebGLRenderer({ canvas: tela, antialias: true, powerPreference: 'high-performance', preserveDrawingBuffer: V.parado }); renderer.setPixelRatio(Math.min(devicePixelRatio, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.info.autoReset = false;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(32, 1, .03, 300), orb = new OrbitControls(cam, tela); orb.enableDamping = true; orb.maxPolarAngle = 1.56; orb.minDistance = .6; orb.maxDistance = 22; orb.target.set(0, .62, 0);
const amb = criaAmbiente(renderer, scene); Object.assign(V, { renderer, scene, cam, orb, amb });
export const avisa = (t) => { const a = $('#aviso'); a.textContent = t; a.classList.add('on'); clearTimeout(avisa.t); avisa.t = setTimeout(() => a.classList.remove('on'), 3200); };

let base = Q.get('carro') || '../prontos/tor-quintal', nivel = '0', modo = 'orbita', velo = 0, est = 0, cor = '#ab1a18', floco = 0; const L = { farol: 0, freio: 0, re: 0, seta: 0, milha: 0 }, aberto = {}, alvo = {};
let mats = criaMateriais({ cor, floco }), carro = null, extras = []; V.mats = mats;
const semTex = Q.has('liso'), bib = V.bib = semTex ? null : await biblioteca(); if (!semTex) await mats.texturas('../texturas/');
const url = (k) => /\.glb$/.test(base) ? base : `${base}-l${k}.glb`;
function envia(){ const e = AMBIENTES[amb.atual || 'estudio'].env; scene.traverse((o) => { const m = o.material; if (m && m.envMapIntensity !== undefined && o !== amb.chao) m.envMapIntensity = (m.userData.ficha ? (m.userData.ficha.env ?? (m.userData.ficha.dentro ? .55 : 1)) : 1) * e; }); }
V.envia = envia;
async function monta(){
  const u = $('#unico').checked; for (const x of [carro && carro.raiz, ...extras]) if (x) scene.remove(x); extras = []; mats = V.mats = mats || criaMateriais({ cor, floco });
  const ks = nivel === 'todos' ? [0, 1, 2, 3] : [+nivel]; let mods; try { mods = await Promise.all(ks.map((k) => carrega(url(k)))); } catch (e){ avisa('Não consegui abrir ' + url(ks[0])); throw e; }
  let mu = null; if (u){ mu = materialUnico({ instanciado: false }); mu.userData.U.uCor.value.set(cor); mu.userData.U.uInst.value.w = floco; V.mu = mu; } else V.mu = null;
  mods.forEach((m, i) => { const c = new Carro(m, { materiais: mats, unico: mu, completo: !mu && ks.length === 1 && !Q.has('separado'), bib }); if (ks.length > 1){ c.raiz.position.x = (i - 1.5) * -2.5; extras.push(c.raiz); } if (i === 0) carro = V.carro = c; (c.outros = []); if (i) carro.outros.push(c); scene.add(c.raiz); });
  if (ks.length > 1) extras.shift(); else if (!u) carro.poeFachos(); const F = carro.F; amb.contato.scale.set((F.larg + .5), 1, F.comp + .5); amb.contato.position.z = (F.frente + F.tras) / 2; amb.contato.visible = ks.length === 1;
  $('#abrir').innerHTML = ''; const nomes = { porta_f_e: 'Porta diant. esq.', porta_f_d: 'Porta diant. dir.', porta_t_e: 'Porta tras. esq.', porta_t_d: 'Porta tras. dir.', capo: 'Capô', tampa: 'Tampa' };
  for (const n in nomes) if (F.dobra[n]){ const b = document.createElement('button'); b.textContent = nomes[n]; b.className = alvo[n] ? 'on' : ''; b.onclick = () => { alvo[n] = alvo[n] ? 0 : 1; b.classList.toggle('on', !!alvo[n]); }; $('#abrir').append(b); }
  todosC().forEach((c) => { c.dirige(est); for (const n in aberto) c.abrir(n, aberto[n]); }); envia(); V.pronto = true; V.dano = null; if (V.aoMontar) V.aoMontar(carro); }
const todosC = () => carro ? [carro, ...carro.outros] : [];
V.monta = monta;
// ---------- câmera
const VISTA = { fq: [[3.9, 1.35, 5.2], [0, .62, .1]], l: [[7.6, 1.0, .05], [0, .66, .05]], tq: [[-3.9, 1.5, -5.2], [0, .66, -.1]], cima: [[.01, 8.6, .2], [0, .3, 0]], farol: [[1.7, .95, 3.15], [.52, .62, 1.7]], roda: [[2.2, .55, 1.95], [.7, .32, 1.22]] };
function vista(k){ modoCam('orbita'); const v = VISTA[k]; cam.position.set(...v[0]); orb.target.set(...v[1]); if (nivel === 'todos') cam.position.multiplyScalar(2.1); orb.update(); } V.vista = vista;
let olhaY = 0, olhaX = -.05; function modoCam(m){ modo = m; orb.enabled = m === 'orbita'; cam.fov = m === 'motorista' ? 68 : 32; cam.near = m === 'motorista' ? .05 : .03; cam.updateProjectionMatrix(); marca('#cam', m); if (m === 'motorista'){ olhaY = 0; olhaX = -.09; } } V.modoCam = modoCam;
let arr = null; tela.addEventListener('pointerdown', (e) => { arr = [e.clientX, e.clientY]; }); addEventListener('pointerup', () => { arr = null; }); addEventListener('pointermove', (e) => { if (!arr || modo !== 'motorista') return; olhaY -= (e.clientX - arr[0]) * .0035; olhaX = Math.max(-1.1, Math.min(.9, olhaX - (e.clientY - arr[1]) * .0035)); olhaY = Math.max(-2.7, Math.min(2.7, olhaY)); arr = [e.clientX, e.clientY]; });
const olho = new THREE.Vector3(), eul = new THREE.Euler(0, 0, 0, 'YXZ'), qR = new THREE.Quaternion();
function poeOlho(){ olho.set(...carro.F.olho); carro.raiz.localToWorld(olho); cam.position.copy(olho); eul.set(olhaX, Math.PI + olhaY, 0); carro.raiz.getWorldQuaternion(qR); cam.quaternion.setFromEuler(eul).premultiply(qR); }
// ---------- painel
const marca = (sel, v) => $$(sel + ' button').forEach((b) => b.classList.toggle('on', b.dataset.v === v));
async function luz(k){ await amb.usa(k); marca('#luz', k); envia(); V.luz = k; if (k === 'noite' && !L.farol){ L.farol = 1; pintaLuz(); } } V.poeLuz = luz;
$('#luz').onclick = (e) => e.target.dataset.v && luz(e.target.dataset.v); $('#cam').onclick = (e) => { const v = e.target.dataset.v; if (v === 'motorista') modoCam(v); else if (v) vista('fq'); }; $('#vistas').onclick = (e) => e.target.dataset.v && vista(e.target.dataset.v);
function pinta(h, f){ cor = h; floco = f; mats.pinta(h, f); if (V.mu){ V.mu.userData.U.uCor.value.set(h); V.mu.userData.U.uInst.value.w = f; } } V.pinta = pinta;
for (const [n, [h, f]] of Object.entries(CORES)){ const b = document.createElement('button'); b.title = n; b.setAttribute('aria-label', n); b.style.background = `linear-gradient(135deg,color-mix(in srgb,${h} 70%,#fff),${h} 45%,color-mix(in srgb,${h} 80%,#000))`; b.onclick = () => { pinta(h, f); $$('#cores button').forEach((x) => x.classList.toggle('on', x === b)); }; if (h === cor) b.className = 'on'; $('#cores').append(b); }
{ const i = document.createElement('input'); i.type = 'color'; i.value = cor; i.title = 'Outra cor'; i.oninput = () => pinta(i.value, floco); $('#cores').append(i); }
$('#est').oninput = (e) => { est = -e.target.value * .61; todosC().forEach((c) => c.dirige(est)); e.target.nextElementSibling.textContent = Math.round(Math.abs(est) * 57.3) + '° ' + (est > .01 ? 'esq' : est < -.01 ? 'dir' : ''); }; $('#vel').oninput = (e) => { velo = +e.target.value; e.target.nextElementSibling.textContent = velo + ' km/h'; };
const pintaLuz = () => $$('#luzes button').forEach((b) => { const k = b.dataset.l; b.classList.toggle('on', !!(k === 'farol' ? L.farol : k === 'alto' ? L.farol === 2 : k === 'setaE' ? L.seta === 1 : k === 'setaD' ? L.seta === -1 : k === 'alerta' ? L.seta === 2 : L[k])); });
$('#luzes').onclick = (e) => { const k = e.target.dataset.l; if (!k) return; if (k === 'farol') L.farol = L.farol ? 0 : 1; else if (k === 'alto') L.farol = L.farol === 2 ? 1 : 2; else if (k.startsWith('seta') || k === 'alerta'){ const s = k === 'setaE' ? 1 : k === 'setaD' ? -1 : 2; L.seta = L.seta === s ? 0 : s; } else L[k] = L[k] ? 0 : 1; pintaLuz(); }; V.L = L;
$('#lod').onclick = (e) => { if (!e.target.dataset.v) return; nivel = e.target.dataset.v; marca('#lod', nivel); monta(); }; V.lod = (k) => { nivel = String(k); marca('#lod', nivel); return monta(); };
$('#unico').onchange = monta; $('#arame').onchange = (e) => { scene.traverse((o) => { if (o.material && o.material.name && o !== amb.chao) o.material.wireframe = e.target.checked; }); };
$('#recolhe').onclick = () => document.body.classList.toggle('sem'); addEventListener('keydown', (e) => { if (e.key === 'h' && !/INPUT|SELECT/.test(e.target.tagName)) document.body.classList.toggle('sem'); });
$$('nav button').forEach((b) => b.onclick = () => aba(b.dataset.aba)); function aba(k){ $$('nav button').forEach((b) => b.setAttribute('aria-selected', b.dataset.aba === k)); $$('section[data-aba]').forEach((s) => { s.hidden = s.dataset.aba !== k; }); if (V.aoAba) V.aoAba(k); } V.aba = aba;
// lista de carros: ../lista.json quando o ateliê publicar; até lá, o de prova. Formato: [{ "nome": "Hatch 1.0", "base": "prova/hatch" }]
fetch('../lista.json').then((r) => r.ok ? r.json() : []).catch(() => []).then((l) => { const s = $('#modelo'); for (const m of [{ nome: 'Tor Quintal', base: 'prontos/tor-quintal' }, ...l, { nome: 'Hatch de prova', base: 'prova/hatch' }]) s.add(new Option(m.nome, '../' + m.base)); s.value = base; s.onchange = () => { base = s.value; monta(); }; });
const solte = $('#solte'); addEventListener('dragover', (e) => { e.preventDefault(); solte.hidden = false; }); solte.addEventListener('dragleave', () => { solte.hidden = true; }); addEventListener('drop', async (e) => { e.preventDefault(); solte.hidden = true; const f = e.dataTransfer.files[0]; if (!f) return; try { const m = await abre(await f.arrayBuffer()); if (carro) for (const c of todosC()) scene.remove(c.raiz); carro = V.carro = new Carro(m, { materiais: mats, completo: true, bib }); carro.outros = []; carro.poeFachos(); scene.add(carro.raiz); envia(); avisa(f.name + ' aberto'); } catch (er){ avisa('Não consegui ler ' + f.name + ': ' + er.message); } });
// ---------- laço
let tp = 0, giro = 0, nq = 0, tq = 0, relogio = 0; V.quadros = [];      // V.quadros: funções (dt, t) que as outras abas penduram no laço
function desenha(dt){
  relogio += dt; if (carro){ const cs = todosC(), lento = 1 - Math.exp(-dt * 6); if (!V.fisica){ for (const n in alvo){ const a = aberto[n] || 0; if (Math.abs(alvo[n] - a) > .001){ aberto[n] = a + (alvo[n] - a) * lento; cs.forEach((c) => c.abrir(n, aberto[n])); } }
      if (velo){ giro += velo / 3.6 / .29 * dt; cs.forEach((c) => { for (let i = 0; i < 4; i++) c.roda(i, giro); c.poeRodas(); }); } } if (V.mu){ V.mu.userData.U.uInst.value.set(L.freio ? 1 : 0, L.farol ? 1 : 0, L.seta === 2 ? 0 : L.seta * ((relogio * 1.5) % 1 < .5 ? 1 : 0), floco); } cs.forEach((c) => { c.acende(L, relogio); c.atualiza(); }); }
  for (const f of V.quadros) f(dt, relogio); if (V.camera) V.camera(dt); else if (modo === 'motorista' && carro) poeOlho(); else orb.update();
  renderer.info.reset(); renderer.render(scene, cam); }
V.desenha = desenha; V.motorista = (y = 0, x = -.09) => { modoCam('motorista'); olhaY = y; olhaX = x; }; V.abreTudo = (o) => { Object.assign(aberto, o); Object.assign(alvo, o); todosC().forEach((c) => { for (const n in o) c.abrir(n, o[n]); }); };
function laco(t){ if (!V.parado) requestAnimationFrame(laco); const dt = Math.min(.1, (t - tp) / 1000 || .016); tp = t; const c0 = performance.now(); desenha(dt); V.cpu = performance.now() - c0; nq++; if (t - tq > 500){ $('#m-qps').textContent = Math.round(nq * 1000 / (t - tq)); nq = 0; tq = t; if (carro){ const k = V.conta(); $('#m-tri').textContent = k.triangulos.toLocaleString('pt-BR'); $('#m-des').textContent = renderer.info.render.calls; } } }
V.conta = () => { let t = 0, d = 0; for (const c of todosC()){ const k = c.conta(); t += k.triangulos; d += k.desenhos; } return { triangulos: Math.round(t), desenhos: d }; };
function tamanho(){ const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); cam.aspect = w / h; const lado = w > 640 && !document.body.classList.contains('sem') ? 272 : 0; cam.setViewOffset(w, h, -lado / 2, 0, w, h); cam.updateProjectionMatrix(); } addEventListener('resize', tamanho); V.tamanho = tamanho; new MutationObserver(tamanho).observe(document.body, { attributes: true, attributeFilter: ['class'] }); tamanho();
marca('#lod', '0'); V.avisa = avisa; V.troca = (c) => { carro = V.carro = c; }; V.base = () => base; V.luzes = pintaLuz; await luz(Q.get('luz') || 'estudio'); vista('fq'); await monta(); if (!V.parado) requestAnimationFrame(laco); $('#m-ver').textContent = 'v' + (window.__versao || '?');
try { await import('./pista.js'); V.ok = true; } catch (e){ console.error(e); for (const k of ['dano', 'pista']) document.querySelector(`section[data-aba=${k}]`).insertAdjacentHTML('afterbegin', `<p class="dica">Esta aba não abriu: ${String(e.message).replace(/</g, '&lt;')}. Recarregue com Ctrl+Shift+R.</p>`); window.__medida = { estado: 'erro', erro: String(e.message), versao: window.__versao }; throw e; }
if (Q.has('medir')) V.mede(Q.get('medir'));
