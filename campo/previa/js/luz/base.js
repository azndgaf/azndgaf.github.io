// Peças comuns da luz: qualidades, triângulo de tela cheia, relógio de placa de vídeo.
import * as THREE from 'three';
export { THREE };

// Quatro qualidades. Tudo que custa por quadro está aqui, com teto fixo.
export const QUALIDADES = {
  baixa: { sombra: 1024, cascatas: 3, vivos: false, nucleo: 0, luzesVivas: 0, tela: 0, taps: 0, raios: 0, ssr: 0, domo: 768, passosNuvem: 18, ladrilhos: 64, brilho: 4 },
  media: { sombra: 1024, cascatas: 4, vivos: true, nucleo: 1, luzesVivas: 12, tela: .5, taps: 8, raios: 0, ssr: 0, lataria: 128, domo: 1024, passosNuvem: 22, ladrilhos: 64, brilho: 5 },
  alta: { sombra: 1536, cascatas: 4, vivos: true, nucleo: 1, luzesVivas: 44, tela: .5, taps: 16, raios: 14, ssr: 20, taa: true, lataria: 256, domo: 1536, passosNuvem: 28, ladrilhos: 64, brilho: 5 },
  ultra: { sombra: 2048, cascatas: 4, vivos: true, nucleo: 1, luzesVivas: 60, tela: .5, taps: 20, raios: 20, ssr: 28, taa: true, lataria: 256, domo: 2048, passosNuvem: 36, ladrilhos: 64, brilho: 6 },
};
export const APELIDO_Q = { low: 'baixa', med: 'media', ultra: 'alta' };       // nomes de hoje no jogo

export const VERT_TELA = `varying vec2 vUv; void main(){ vUv = position.xy*.5+.5; gl_Position = vec4(position.xy, 0., 1.); }`;
const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), tri = new THREE.BufferGeometry();
tri.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
const malha = new THREE.Mesh(tri); malha.frustumCulled = false; const palco = new THREE.Scene(); palco.add(malha); palco.matrixWorldAutoUpdate = false;
export const passe = (uniforms, fragmentShader, extra = {}) => new THREE.ShaderMaterial({ uniforms, vertexShader: VERT_TELA, fragmentShader, depthTest: false, depthWrite: false, toneMapped: false, ...extra });
// desenha um material em tela cheia num alvo, sem mexer no estado de quem chamou
export function pinta(renderer, material, alvo, camada = 0){
  const antes = renderer.getRenderTarget(), auto = renderer.autoClear, sh = renderer.shadowMap.autoUpdate; renderer.autoClear = false; renderer.shadowMap.autoUpdate = false;
  malha.material = material; renderer.setRenderTarget(alvo, camada); renderer.render(palco, cam); renderer.setRenderTarget(antes); renderer.autoClear = auto; renderer.shadowMap.autoUpdate = sh;
}
export const alvo = (w, h, o = {}) => { const t = new THREE.WebGLRenderTarget(w, h, { type: THREE.HalfFloatType, format: THREE.RGBAFormat, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, depthBuffer: false, stencilBuffer: false, generateMipmaps: false, ...o }); return t; };

// Relógio da placa de vídeo por etapa (EXT_disjoint_timer_query_webgl2). Uma etapa por quadro, em rodízio, para não pesar nem aninhar consulta.
export function relogio(renderer){
  const gl = renderer.getContext(), ext = gl.getExtension && gl.getExtension('EXT_disjoint_timer_query_webgl2'), ms = {}, pend = []; let nomes = [], vez = 0, aberto = null, ligado = false;
  return { ms, tem: !!ext, liga(v){ v = !!v && !!ext; if (v && !ligado){ for (const p of pend) gl.deleteQuery(p.q); pend.length = 0; for (const k in ms) delete ms[k]; } ligado = v; },
    quadro(){ vez++; for (let i = pend.length - 1; i >= 0; i--){ const p = pend[i]; if (gl.getQueryParameter(p.q, gl.QUERY_RESULT_AVAILABLE)){ if (!gl.getParameter(ext.GPU_DISJOINT_EXT)){ const v = gl.getQueryParameter(p.q, gl.QUERY_RESULT) / 1e6; ms[p.n] = ms[p.n] === undefined ? v : ms[p.n] + (v - ms[p.n]) * .15; } gl.deleteQuery(p.q); pend.splice(i, 1); } } },
    mede(nome, f){ if (!ligado){ f(); return; } if (!nomes.includes(nome)) nomes.push(nome); if (aberto || nomes[vez % nomes.length] !== nome || pend.length > 12){ f(); return; } const q = gl.createQuery(); gl.beginQuery(ext.TIME_ELAPSED_EXT, q); aberto = q; try { f(); } finally { gl.endQuery(ext.TIME_ELAPSED_EXT); aberto = null; pend.push({ q, n: nome }); } },
  };
}
