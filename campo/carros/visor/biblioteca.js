// biblioteca.js: todas as texturas de carro empilhadas em quatro texturas de camadas, divididas por TODOS os carros da rua.
// Carga única: uns 45 MB na placa, seja 1 carro ou 40. Chapa e tecido: 512 x 512 por camada. Pneu e disco: 2048 x 256.
//   A = cor (sRGB) + sombra de contato no alfa        B = normal x, normal y, rugosidade, metal
import * as THREE from 'three';
import { VESTE_PADRAO } from './materiais.js';
const pronta = new Map();
export function biblioteca(base = '../texturas/', veste = VESTE_PADRAO){ if (!pronta.has(base)) pronta.set(base, monta(base, veste)); return pronta.get(base); }
async function monta(base, veste){
  const r = await fetch(base + 'indice.json').catch(() => null); if (!r || !r.ok) return null; const ind = await r.json(), planas = [], voltas = [];
  for (const d of Object.values(veste)) if (ind[d.t]){ const L = d.uv ? voltas : planas; if (!L.includes(d.t)) L.push(d.t); }
  const junta = async (nomes, W, H) => { const n = nomes.length, A = new Uint8Array(W * H * 4 * n), B = new Uint8Array(W * H * 4 * n), cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d', { willReadFrequently: true });
    const le = async (u) => { const b = await (await fetch(u)).blob(), im = await createImageBitmap(b, { resizeWidth: W, resizeHeight: H, resizeQuality: 'high', colorSpaceConversion: 'none' }); return im; }, px = (im) => { x.drawImage(im, 0, 0); im.close(); return x.getImageData(0, 0, W, H).data; };
    await Promise.all(nomes.map(async (nm, k) => { const [c, nr, o] = await Promise.all(['cor', 'normal', 'orm'].map((s) => le(base + nm + '_' + s + '.webp'))); const dc = px(c).slice(), dn = px(nr).slice(), d3 = px(o), q = W * H * 4 * k; for (let i = 0; i < W * H * 4; i += 4){ A[q + i] = dc[i]; A[q + i + 1] = dc[i + 1]; A[q + i + 2] = dc[i + 2]; A[q + i + 3] = d3[i]; B[q + i] = dn[i]; B[q + i + 1] = dn[i + 1]; B[q + i + 2] = d3[i + 1]; B[q + i + 3] = d3[i + 2]; } }));
    return [A, B].map((d, i) => { const t = new THREE.DataArrayTexture(d, W, H, n); t.format = THREE.RGBAFormat; t.type = THREE.UnsignedByteType; t.colorSpace = i ? THREE.NoColorSpace : THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t; }); };
  const [pA, pB] = await junta(planas, 512, 512), [vA, vB] = await junta(voltas, 2048, 256), camada = {}; for (const [m, d] of Object.entries(veste)) if (ind[d.t]) camada[m] = { c: d.uv ? 100 + voltas.indexOf(d.t) : planas.indexOf(d.t), escala: d.uv ? 1 : 1 / ind[d.t].metros[0], cor: d.cor || [1, 1, 1], metal: d.metal ?? 1 };
  return { pA, pB, vA, vB, camada, camadas: planas.length + voltas.length }; }
