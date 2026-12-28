// Texturas fotográficas e céus HDRI baixados pelo workflow para assets/ (Poly Haven e ambientCG, CC0; ver CREDITOS.md).
import { THREE, U } from './shared.js?v=60';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';

let falhou = false;
const man = new THREE.LoadingManager();
// resolve quando tudo o que foi pedido terminou de carregar; só então os shaders passam a usar as fotos
export const assetsReady = new Promise((res) => {
  man.onLoad = () => { if (!falhou) U.tex.value = 1; if (window.__carga) window.__carga('cenario', 1, 1); res(!falhou); };
  man.onProgress = (u, feito, total) => { if (window.__carga) window.__carga('cenario', feito, total); };
  man.onError = (u) => { falhou = true; console.warn('Não carregou: ' + u + ' (a cena segue com os materiais gerados por código)'); };
});
// imagens em WebP (metade do peso do JPG); estas ficaram em JPG porque a conversão perdia relevo ou não diminuía (medido em tools/webp.py)
const EM_JPG = new Set(['acg/fachada_a/normal.jpg', 'acg/fachada_b/normal.jpg', 'acg/vidro_fachada/normal.jpg', 'tex/asfalto/arm.jpg', 'tex/asfalto/normal.jpg', 'tex/casca/normal.jpg', 'tex/concreto_piso/normal.jpg', 'tex/paralelepipedo/normal.jpg']);
const IL = new THREE.ImageLoader(), cache = {};
// ordem da carga: primeiro os carros e a gente (o que faz dar para jogar), depois as fotos dos materiais; enquanto elas não chegam, a cena usa os materiais feitos por código
let abre = null; const vezDasFotos = new Promise((ok) => { abre = ok; }); export const liberaFotos = () => abre(); if (window.__STILL__) abre(); else setTimeout(abre, 12000);
// modelo 3D guardado comprimido (.glbz = o mesmo .glb em gzip, sem perda nenhuma): o próprio navegador abre. Sem suporte ou sem o arquivo, baixa o .glb inteiro
export async function glb(loader, url, adiantado){
  if (typeof DecompressionStream !== 'undefined') try { const r0 = (await adiantado) || await fetch(url + 'z'); if (r0.ok){ let b = await r0.arrayBuffer(); const h = new Uint8Array(b, 0, 2); if (h[0] === 0x1f && h[1] === 0x8b) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return await loader.parseAsync(b, url.slice(0, url.lastIndexOf('/') + 1)); } } catch (e) { console.warn('Modelo comprimido não abriu, vai o inteiro: ' + url, e); }
  return loader.loadAsync(url);
}
export function tex(path, srgb = false){
  if (cache[path]) return cache[path];
  const u = 'assets/' + (EM_JPG.has(path) ? path : path.replace(/\.jpg$/, '.webp')), t = new THREE.Texture(); man.itemStart(u); vezDasFotos.then(() => IL.load(u, (im) => { t.image = im; t.needsUpdate = true; man.itemEnd(u); }, undefined, () => { man.itemError(u); man.itemEnd(u); })); t.wrapS = t.wrapT = THREE.RepeatWrapping; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.userData.foto = true;
  return (cache[path] = t);
}
// conjunto PBR do Poly Haven: cor, normal (OpenGL) e arm (R oclusão, G rugosidade, B metal)
export const pbr = (dir) => ({ c: tex(dir + '/cor.jpg', true), n: tex(dir + '/normal.jpg'), a: tex(dir + '/arm.jpg') });
// céus fotografados (HDRI): cada um só baixa quando a hora e o tempo da cena precisam dele; os outros chegam depois que tudo já está de pé
const ceus = {}; export const hdrs = { n: 0 };
export function hdr(path){
  if (ceus[path]) return ceus[path].t;
  const t = new THREE.DataTexture(new Uint16Array([0, 0, 0, 15360]), 1, 1, THREE.RGBAFormat, THREE.HalfFloatType); t.needsUpdate = true; ceus[path] = { t, pedido: false }; return t;
}
function baixaCeu(path, loader){ const c = ceus[path]; if (!c || c.pedido) return; c.pedido = true;
  new RGBELoader(loader).load('assets/' + path, (h) => { const t = c.t; t.dispose(); t.image = h.image; t.type = h.type; t.format = h.format; t.colorSpace = h.colorSpace; t.wrapS = THREE.RepeatWrapping; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.flipY = h.flipY; t.needsUpdate = true; hdrs.n++; }, undefined, () => { c.pedido = false; }); }
export function pedeCeus(dia, nuvem){ const l = hdrs.n ? undefined : man; if (dia < .99) baixaCeu('hdri/noite_urbana/hdri.hdr', l); if (dia > .01 && nuvem < .99) baixaCeu('hdri/dia_sol/hdri.hdr', l); if (dia > .01 && nuvem > .01) baixaCeu('hdri/dia_nublado/hdri.hdr', l); }
export const pedeTodosCeus = () => Object.keys(ceus).forEach((p) => baixaCeu(p));
// direção -> coordenada num panorama equirretangular
export const EQUI = /* glsl */`vec2 equi(vec3 d){ return vec2(atan(d.z, d.x)*.15915494 + .5, asin(clamp(d.y,-1.,1.))*.31830989 + .5); }`;
