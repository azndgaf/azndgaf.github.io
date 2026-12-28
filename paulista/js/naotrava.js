// Não trava: nenhum desenho espera a placa de vídeo. Todo desenho do three passa por renderBufferDirect; aqui, se o programa (shader) ainda está sendo compilado,
// aquele objeto fica de fora DESTE quadro e volta quando a placa avisar (KHR_parallel_shader_compile). Textura nova sobe com teto de tempo por quadro.
// Sem isto o navegador para na primeira vez que cada material aparece: na RTX 2060 com Direct3D eram 20 s num bloco só (v67, 28/12/2026).
const AINDA = { ainda: true }, FIM = 0x91B1;      // COMPLETION_STATUS_KHR
export function criaGuarda(renderer){
  const gl = renderer.getContext(), ext = gl.getExtension('KHR_parallel_shader_compile'), props = renderer.properties, base = renderer.renderBufferDirect;
  const liga = gl.linkProgram.bind(gl), log = gl.getProgramInfoLog.bind(gl), par = gl.getProgramParameter.bind(gl), pend = new Map(), visto = new WeakSet();
  let modo = 0, dentro = false, gasto = 0, quadro = 0, seguidos = 0;      // modo 0: desligado (captura única, teste); 1: só a cena; 2: tudo (tela de carga na frente)
  const G = { cenas: new Set(), pulos: 0, novos: 0, total: 0, bloqueio: 0, pior: 0, texturas: 0, teto: 8, tem: !!ext, get modo(){ return modo; }, get fila(){ return pend.size; } };
  gl.linkProgram = (p) => { G.novos++; liga(p); pend.set(p, { t: performance.now(), q: -1 }); };
  // o three só pergunta algo ao programa na primeira vez que o usa: é essa pergunta que para a página
  const porta = (p) => { const e = pend.get(p); if (!e) return;
    if (dentro){ if (ext){ if (e.q !== quadro){ e.q = quadro; e.ok = par(p, FIM); } if (!e.ok) throw AINDA; } else if (performance.now() - e.t < 200 || gasto > G.teto) throw AINDA; }
    pend.delete(p); const t0 = performance.now(); par(p, gl.LINK_STATUS); const d = performance.now() - t0; gasto += d; G.bloqueio += d; if (d > G.pior) G.pior = d; };
  gl.getProgramInfoLog = (p) => { porta(p); return log(p); }; gl.getProgramParameter = (p, q) => { if (q !== FIM) porta(p); return par(p, q); };
  // texturas de um material que ainda não subiram
  const falta = (t) => t && t.isTexture && t.version > 0 && !t.isRenderTargetTexture && props.get(t).__version !== t.version && t.image && (t.image.complete !== false);
  const sobe = (m) => { const u = props.get(m).uniforms || m.uniforms || {}; for (const k in u){ const v = u[k] && u[k].value, L = Array.isArray(v) ? v : [v]; for (const t of L) if (falta(t)){ if (gasto > G.teto) return false; const t0 = performance.now(); renderer.initTexture(t); gasto += performance.now() - t0; G.texturas++; } } return true; };
  renderer.renderBufferDirect = function (camera, scene, geo, mat, obj, grupo){
    if (!modo || (modo === 1 && !G.cenas.has(scene))) return base.call(this, camera, scene, geo, mat, obj, grupo);
    const P = props.get(mat), novo = !P.currentProgram || (P.__version !== mat.version && !visto.has(mat));      // vidro de dois lados troca de versão a cada quadro no three: não é novidade
    if (novo && gasto > G.teto){ G.pulos++; G.novos++; return; }      // criar o programa também custa: o resto fica para o próximo quadro
    if (!novo && !visto.has(mat)){ if (!sobe(mat)){ G.pulos++; return; } visto.add(mat); }
    const t0 = novo ? performance.now() : 0; dentro = true;
    try { base.call(this, camera, scene, geo, mat, obj, grupo); } catch (e){ if (e !== AINDA) throw e; G.pulos++; } finally { dentro = false; if (novo) gasto += performance.now() - t0; } };
  // em volta de um quadro do jogo. m: 1 ou 2
  G.abre = (m) => { modo = m; gasto = 0; quadro++; G.pulos = G.novos = 0; G.teto = m === 2 ? 40 : 8; };      // com a tela de carga na frente cabe mais por quadro
  G.fecha = () => { modo = 0; G.total += G.pulos; seguidos = G.pulos ? 0 : seguidos + 1; return G.pulos; };
  // tudo o que se vê neste grupo já tem programa e textura na placa?
  G.prontos = (raiz) => { let ok = true; const olha = (o) => { if (!ok || !o.visible) return; if (o.material && (o.isMesh || o.isPoints || o.isLine) && (!o.isInstancedMesh || o.count > 0)) for (const m of [].concat(o.material)){ if (m.visible === false) continue; const P = props.get(m), g = P.currentProgram; if (!g || pend.has(g.program) || !visto.has(m)){ ok = false; return; } } for (const f of o.children) olha(f); }; olha(raiz); return ok; };
  Object.defineProperty(G, 'limpos', { get: () => seguidos });
  G.relato = () => ({ paralelo: !!ext, pulados: G.total, naFila: pend.size, texturasEmFatias: G.texturas, msParado: Math.round(G.bloqueio), piorPrograma: Math.round(G.pior) });
  return G;
}

// Ensaio: com a tela de carga na frente, primeiro pede à placa tudo o que se vê em seis direções (só pede, não espera); depois espera zerar o que está à vista.
// Aí a Luz refaz as capturas e a tela sai. O que está atrás do jogador já foi pedido e entra sozinho, sem parar a página
export function criaEnsaio(guarda, { luz, limite = 45000 }){
  let fase = 0, lado = 0, volta = 0, pediu = 0, limpo = 0, t0 = 0; const E = { ok: false, ms: 0,
    giro: () => fase === 1 ? lado * Math.PI / 3 : 0,      // quanto virar a câmera neste quadro (só coberta)
    // depois de cada quadro. pronto: tudo o que a carga pede já chegou
    passo(pronto, pulos){ if (E.ok) return; const agora = performance.now(); if (!fase){ if (!pronto) return; fase = 1; t0 = agora; }
      if (agora - t0 > limite){ E.ok = true; E.ms = agora - t0; console.warn('Carga: abri com', guarda.fila, 'programas na fila'); return; }
      if (fase === 1){ pediu += guarda.novos; if (++lado >= 6){ lado = 0; if (!pediu || ++volta >= 4) fase = 2; pediu = 0; } return; }
      if (pulos){ limpo = 0; return; } if (fase === 2){ fase = 3; luz.agora(); } else if (++limpo >= 2){ E.ok = true; E.ms = agora - t0; } },
    get andamento(){ return E.ok ? 1 : fase === 3 ? .95 : fase === 2 ? .5 : fase ? .1 : 0; }, get fase(){ return fase; } };
  return E;
}
