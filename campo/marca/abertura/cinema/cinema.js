// Abertura de Cr1me Hed1ondo rodando dentro do jogo, ao vivo. Entra pelo ligar-abertura.mjs, só com ?abertura=nova e placa dedicada.
//   const C = criaCinema(op); C.filma(dt) todo quadro, logo depois de o jogo pôr a câmera; C.acabou (promessa); C.cala() quando o jogador entra na rua
//   C.vai(id, segundos) põe um plano na tela sem tocar nada (foto e teste)
import { criaPecas } from './pecas.js';
import { criaPlanos, TEMPO, VERSOES, FORTE, batida } from './planos.js';
import { criaSom } from './som.js';
const AQUI = new URL('./', import.meta.url).href, lim = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));

export function criaCinema(op){
  const { THREE: T, scene, camera, life, luz, env, U } = op, Q = new URLSearchParams(location.search), JOGO = op.jogo || './', el = op.tela, $ = (s) => el && el.querySelector(s);
  op.grupo = new T.Group(); op.grupo.name = 'abertura'; scene.add(op.grupo);
  // corpos dos vultos: gente do jogo, roupa quase preta. O pulo é o da Animação, a decisão é da Física
  op.corpos = async (lista, G) => { const { GLTFLoader } = await import('three/addons/loaders/GLTFLoader.js'), [An, base, Pk, De, F] = await Promise.all([op.anima(), op.banco(), import('../../../anima/parkour.js'), import('../../../parkour/decide.js'), fetch(new URL('../../../anima/clipes/clipes.json', import.meta.url)).then((r) => r.json())]);
    const gl = new GLTFLoader(), banco = { m: { ...base.m }, f: { ...base.f }, fichas: F }, tx = (u) => new Promise((ok) => new T.TextureLoader().load(u, (t) => { t.colorSpace = T.SRGBColorSpace; t.flipY = false; ok(t); }, undefined, () => ok(null)));
    { const { MeshoptDecoder } = await import('three/addons/libs/meshopt_decoder.module.js'); gl.setMeshoptDecoder(MeshoptDecoder); }
    await Promise.all(['m', 'f'].map(async (s) => { const g = await gl.loadAsync(new URL(`../../../anima/clipes/parkour-${s}.glb`, import.meta.url).href), f = F['parkour-' + s]; for (const c of g.animations) banco[s][c.name] = new An.Clipe(c, f[c.name]); }));
    const atores = await Promise.all(lista.map(async (o, i) => { const P = `${JOGO}assets/pessoas/${o.corpo}`, [g, b, h] = await Promise.all([gl.loadAsync(P + '.glb'), tx(P + '_body.webp'), tx(P + '_head.webp')]); g.scene.traverse((m) => { if (!m.isSkinnedMesh) return; const k = /head/i.test(m.material.name) ? h : b; m.frustumCulled = false; m.castShadow = true; if (/opacity/i.test(m.material.name)){ m.visible = false; return; } m.material = op.S.std({ map: k, color: 0x141416, roughness: .8 }); }); g.scene.updateMatrixWorld(true); G.add(g.scene); return new An.Ator(g.scene, banco, { sexo: o.sexo, jeito: 'firme', idade: 29, semente: 21 - i * 14 }); }));
    return { banco, atores, decide: De.decide, porque: () => De.ultimo.porque, novo: (o) => Pk.novoParkour(banco, o) }; };

  const pecas = criaPecas({ THREE: T, S: op.S, renderer: op.renderer, jogo: JOGO, aqui: AQUI }), { planos, soltaCarro } = criaPlanos(op, pecas), de = Object.fromEntries(planos.map((p) => [p.id, p]));
  const montou = Promise.all(planos.map((p) => Promise.resolve(p.monta()).catch((e) => { console.error('Abertura, plano ' + p.id, e); p.falhou = true; }))).then(() => { op.grupo.updateMatrixWorld(true); });
  // qual das três: nunca a da última vez. ?versao=chuva|seca|fimdetarde escolhe
  const nomes = Object.keys(VERSOES); let versao = Q.get('versao'); if (!VERSOES[versao]){ let ult = null; try { ult = localStorage.getItem('ch-abertura'); } catch (e){ /* sem memória, sorteia entre as três */ } const l = nomes.filter((n) => n !== ult); versao = l[Math.floor(Math.random() * l.length)]; } try { localStorage.setItem('ch-abertura', versao); } catch (e){ /* segue */ }

  // ---------- luz e tempo de cada plano: troca seca no corte
  const antes = { modo: env.mode, foco: luz.foco, fixa: null, luzUpdate: null }; let atual = null, tPlano = 0, ligado = false, ceuAgora = '';
  { const c = env.horaCena(); antes.hora = env.clockOff ? `${String(c.h | 0).padStart(2, '0')}:${String((c.h % 1) * 60 | 0).padStart(2, '0')}` : null; try { antes.gravado = localStorage.getItem('paulista-modo'); } catch (e){ /* sem memória */ } }
  const horaDe = env.horaCena; life.horaCena = () => ({ h: 19.5, dia: 3 }); function ceu(v, p){ env.horaCena = p.hora ? () => ({ h: p.hora, dia: 3 }) : horaDe; const k = v.join() + (p.chave || 1); if (k === ceuAgora) return; ceuAgora = k; op.quieto && op.quieto(true); env.setMode(v[0]); env.setClock(v[1] || null); env.update(0, op.agora(), true); op.quieto && op.quieto(false); if (p.chave && luz.tom) luz.tom = { ...luz.tom, chave: luz.tom.chave * p.chave, max: luz.tom.max * p.chave, min: luz.tom.min * p.chave }; luz.agora(); if (luz.revela) luz.revela.zera = true; }
  // a Luz escreve a neblina e a cor do horizonte todo quadro; estes dois ajustes entram depois dela
  function abraca(){ const L = luz, ceuU = L.ceu.update.bind(L.ceu), carros = life.cars.update.bind(life.cars), D = {}; D.ceu = L.ceu.update; D.carros = life.cars.update; antes.D = D;
    L.ceu.update = (...a) => { const r = ceuU(...a); if (ligado && atual && atual.ceuNeblina) L.ceu.mCeu.uniforms.uNebl.value.setRGB(...atual.ceuNeblina); return r; };
    // quem passaria na frente da lente some pelo mesmo tempo
    if (life.people){ const gente = life.people.update; D.gente = gente; life.people.update = function (...a){ const z = ligado && atual && atual.gente, s = []; if (z) for (const p of life.peds) if (p.x > z[0] && p.x < z[1] && p.z > z[2] && p.z < z[3]){ s.push([p, p.x]); p.x = 5000; } const r = gente.apply(this, a); for (const [p, x] of s) p.x = x; return r; }; }
    // tráfego que passaria por dentro da cena fica escondido enquanto o plano dura
    life.cars.update = (cam, ...a) => { if (ligado) some(); const r = carros(cam, ...a); for (const [c, g] of fora) c.oculto = g.oculto; return r; }; }
  // o carro escondido leva junto quem dirige: marcado como vazio, ninguém nasce ao volante; no fim do plano tudo volta
  const fora = new Map(); function some(){ const z = atual && atual.zona || [], meu = atual && atual.meu && atual.meu(); for (const c of life.vehicles){ const e = c !== meu && z.some((q) => c.x > q[0] && c.x < q[1] && c.z > q[2] && c.z < q[3]); if (e && !fora.has(c)){ op.larga && op.larga(c); fora.set(c, { oculto: c.oculto, vazio: c.vazio, sem: c.semMotorista, din: c.din }); c.vazio = c.semMotorista = true; c.din = false; } else if (!e && fora.has(c)){ const g = fora.get(c); c.oculto = g.oculto; c.vazio = g.vazio; c.semMotorista = g.sem; c.din = g.din; fora.delete(c); } } for (const c of fora.keys()) c.oculto = true; }
  function desabraca(){ if (!antes.D) return; atual = null; some(); delete luz.ceu.update; life.cars.update = antes.D.carros; if (antes.D.gente) life.people.update = antes.D.gente; antes.D = null; }

  function entra(p){ if (p === atual) return; if (atual){ atual.sai(); atual.G.visible = false; } atual = p; if (!p) return; p.G.visible = !p.falhou; ceu(VERSOES[versao][p.id], p); p.entra(); if (luz.revela) luz.revela.zera = true; }
  const v1 = new T.Vector3();
  function poe(p, t){ const c = p.cam(lim(t / (p.ate - p.de)), t); camera.position.set(...c.p); v1.set(...c.a).sub(camera.position); camera.rotation.set(Math.atan2(v1.y, Math.hypot(v1.x, v1.z)), Math.atan2(-v1.x, -v1.z), 0, 'YXZ'); if (Math.abs(camera.fov - c.fov) > 1e-3){ camera.fov = c.fov; } camera.updateProjectionMatrix(); camera.updateMatrixWorld(true); luz.foco = c.foco; op.P && op.P.copy(camera.position);
    if (p.neblina){ const k = p.neblina; U.fogDensity.value *= k; if (scene.fog) scene.fog.density *= k; p._d = 1; } }

  // ---------- andamento: carrega, ensaia cada plano com a tela coberta, espera o clique, toca
  let fase = 'monta', iE = 0, nE = 0, tE = 0, resolve, som = null, filme = null, t0 = 0, tAnt = 0, pulou = false; const acabou = new Promise((ok) => { resolve = ok; });
  montou.then(() => { if (fase === 'monta') fase = 'espera'; });
  function filmaLata(t){ if (!filme) return; const v = filme, [a, b] = TEMPO.lata, on = t >= a - .02 && t < b, alvo = t - 14.4; if (t > a - 1.2 && t < a && v.paused && Math.abs(v.currentTime - (a - 14.4)) > .02 && !v.seeking) v.currentTime = a - 14.4; if (on){ if (v.paused) v.play().catch(() => {}); const e = alvo - v.currentTime; if (Math.abs(e) > .25 && !v.seeking) v.currentTime = alvo; else v.playbackRate = lim(1 + e * 1.4, .85, 1.18); } else if (!v.paused) v.pause(); const o = on ? 1 : 0; if (v._o !== o){ v._o = o; v.style.opacity = o; } }
  function preto(k){ const e = $('.preto'); if (e && Math.abs((e._k ?? -1) - k) > .004){ e._k = k; e.style.opacity = k; e.style.visibility = k > 0 ? 'visible' : 'hidden'; } }
  function fim(){ if (fase === 'fim') return; fase = 'fim'; preto(1); if (filme) filme.pause(); if (som) som.fim(pulou); setTimeout(() => { entra(null); ligado = false; luz.foco = antes.foco || null; soltaCarro(); desabraca(); ceuAgora = ''; env.horaCena = horaDe; life.horaCena = () => env.horaCena(); op.quieto && op.quieto(true); env.setMode(antes.modo); env.setClock(antes.hora); env.update(0, op.agora(), true); op.quieto && op.quieto(false); try { if (antes.gravado === null) localStorage.removeItem('paulista-modo'); else localStorage.setItem('paulista-modo', antes.gravado); } catch (e){ /* segue */ }
      scene.remove(op.grupo); op.grupo.traverse((o) => { if (o.geometry) o.geometry.dispose(); }); op.volta && op.volta(); luz.agora(); if (luz.revela) luz.revela.zera = true; resolve('título'); if (el){ el.classList.add('some'); setTimeout(() => el.remove(), 1300); } }, 420); }
  async function toca(){ if (fase !== 'pronta') return; fase = 'abre'; el.classList.remove('carga'); el.classList.add('toca'); som = som || criaSom(JOGO); await som.liga(); filme = $('video'); tAnt = -.001; t0 = performance.now(); $('.pula').hidden = false; $('.pula').focus({ preventScroll: true }); fase = 'toca'; }
  const relogio = () => som && som.t !== null ? som.t : (performance.now() - t0) / 1000;

  // no lugar da câmera do jogo
  function filma(dt){
    if (fase === 'fim') { if (atual){ poe(atual, tPlano); } return; }
    if (fase === 'monta'){ if (el) carga(0); return; }
    if (fase === 'espera'){ carga(0); if (!op.pronto()) return; fase = 'ensaia'; antes.pose = op.guardaPose && op.guardaPose(); ligado = true; abraca(); iE = 0; nE = 0; tE = performance.now(); som = criaSom(JOGO); }
    if (fase === 'ensaia'){ const p = planos[iE]; entra(p); tPlano = (p.ate - p.de) * (nE % 3 === 0 ? .08 : nE % 3 === 1 ? .5 : .95); p.passo(tPlano, 1 / 60); poe(p, tPlano); nE++; if (nE >= 9 && op.limpos() >= 4 && op.firme(p.id) || performance.now() - tE > (p.id === 'padaria' ? 30000 : 9000)){ iE++; nE = 0; tE = performance.now(); if (iE >= planos.length){ fase = 'pronta'; entra(planos[0]); carga(1); pede(); } } else carga((iE + Math.min(1, nE / 14)) / planos.length); return; }
    if (fase === 'pronta' || fase === 'abre'){ entra(planos[0]); planos[0].passo(0, dt); poe(planos[0], 0); return; }
    const t = relogio(); filmaLata(t); if (t >= TEMPO.titulo[1]){ fim(); poe(atual, atual.ate - atual.de); return; }
    // durante o filme da lata a cidade já espera na Augusta, com a câmera no lugar: quando a música entra, a rua está viva
    let p = planos.find((q) => t >= q.de && t < q.ate); const naLata = t >= TEMPO.lata[0] && t < TEMPO.lata[1]; if (naLata) p = de.augusta; if (!p) p = planos[0]; const novo = p !== atual; if (novo && !naLata) entra(p); else if (naLata && atual !== p && t > TEMPO.lata[0] + .3) entra(p);
    if (atual !== p) p = atual; tPlano = naLata ? 0 : t - p.de; p.passo(tPlano, novo ? 1 / 60 : lim(t - tAnt, 0, .2)); tAnt = t; poe(p, tPlano); preto(t < .9 ? 1 - lim(t / .9) : t > TEMPO.titulo[1] - .5 ? lim((t - TEMPO.titulo[1] + .5) / .45) : 0); }

  // ---------- a tela por cima: arte e barra enquanto carrega, um botão, o Pular
  function carga(k){ const b = $('.barra i'); if (!b) return; const p = op.progresso ? op.progresso() : 1, v = fase === 'ensaia' ? .82 + .18 * k : fase === 'pronta' ? 1 : .82 * p; if (v > (b._v || 0)){ b._v = v; b.style.transform = `scaleX(${v.toFixed(3)})`; } }
  function pede(){ const b = $('.comeca'); b.hidden = false; b.focus({ preventScroll: true }); el.classList.add('pronta'); }
  if (el){ $('.comeca').onclick = toca; $('.pula').onclick = () => { pulou = true; fim(); }; addEventListener('keydown', (e) => { if (fase === 'pronta' && (e.code === 'Enter' || e.code === 'Space')){ e.preventDefault(); e.stopPropagation(); toca(); } else if (fase === 'toca' && (e.code === 'Escape' || e.code === 'Enter' || e.code === 'Space')){ e.preventDefault(); e.stopPropagation(); pulou = true; fim(); } }, true); }

  return { filma, acabou, montou, planos, versao, TEMPO, toca, cala: () => som && som.cala(), get fase(){ return fase; }, get plano(){ return atual && atual.id; }, get t(){ return fase === 'toca' ? relogio() : 0; },
    // foto e teste: um plano parado num instante; os vultos andam até lá
    foto(id, t, v){ if (v) versao = v; if (!ligado){ ligado = true; abraca(); } fase = 'foto'; const p = de[id]; if (atual === p && p.entra) atual = null; entra(p); let a = 0; if (id === 'vultos') while (a < t){ p.passo(a, 1 / 60); a += 1 / 60; } C_foto = { p, t }; }, quadroFoto(dt){ const { p, t } = C_foto; tPlano = t; p.passo(t, 0); poe(p, t); } };
}
let C_foto = null;
