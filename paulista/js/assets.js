// Texturas fotográficas e céus HDRI baixados pelo workflow para assets/ (Poly Haven e ambientCG, CC0; ver CREDITOS.md).
import { THREE, U } from './shared.js?v=25';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';

let falhou = false;
const man = new THREE.LoadingManager();
// resolve quando tudo o que foi pedido terminou de carregar; só então os shaders passam a usar as fotos
export const assetsReady = new Promise((res) => {
  man.onLoad = () => { if (!falhou) U.tex.value = 1; if (window.__carga) window.__carga('cenario', 1, 1); res(!falhou); };
  man.onProgress = (u, feito, total) => { if (window.__carga) window.__carga('cenario', feito, total); };
  man.onError = (u) => { falhou = true; console.warn('Não carregou: ' + u + ' (a cena segue com os materiais gerados por código)'); };
});
const TL = new THREE.TextureLoader(man), cache = {};
export function tex(path, srgb = false){
  if (cache[path]) return cache[path];
  const t = TL.load('assets/' + path); t.wrapS = t.wrapT = THREE.RepeatWrapping; if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.userData.foto = true;
  return (cache[path] = t);
}
// conjunto PBR do Poly Haven: cor, normal (OpenGL) e arm (R oclusão, G rugosidade, B metal)
export const pbr = (dir) => ({ c: tex(dir + '/cor.jpg', true), n: tex(dir + '/normal.jpg'), a: tex(dir + '/arm.jpg') });
export function hdr(path){
  if (cache[path]) return cache[path];
  const t = new RGBELoader(man).load('assets/' + path, (h) => { h.wrapS = THREE.RepeatWrapping; h.generateMipmaps = true; h.minFilter = THREE.LinearMipmapLinearFilter; h.magFilter = THREE.LinearFilter; h.needsUpdate = true; });
  return (cache[path] = t);      // céu de reflexo não conta como textura de superfície no contador do painel
}
// direção -> coordenada num panorama equirretangular
export const EQUI = /* glsl */`vec2 equi(vec3 d){ return vec2(atan(d.z, d.x)*.15915494 + .5, asin(clamp(d.y,-1.,1.))*.31830989 + .5); }`;
