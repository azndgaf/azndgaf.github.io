// Lê os carros empacotados por tools/carros/empacota.py (posição com menos de 0,1 mm de erro) e devolve os degraus como grupos do three, do jeito que js/cars.js espera.
import { THREE } from './shared.js?v=63';
export async function abrePac(resposta){
  let b = await resposta.arrayBuffer(); const g = new Uint8Array(b, 0, 2); if (g[0] === 0x1f && g[1] === 0x8b) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const v = new DataView(b), nh = v.getUint32(4, true), cab = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, nh))), base = 8 + nh, raiz = new THREE.Group();
  for (const nome in cab.niveis){ const no = new THREE.Group(); no.name = nome; raiz.add(no);
    for (const m of cab.niveis[nome]){ const n = m.n, P = new Float32Array(n * 3), N = new Float32Array(n * 3), C = new Float32Array(n * 3), W = new Float32Array(n * 4), I = new Uint32Array(m.ni);
      const qp = new Uint16Array(b, base + m.p, n * 3), qo = new Int16Array(b, base + m.o, n * 2), qc = new Uint8Array(b, base + m.c, n * 3), qw = new Uint8Array(b, base + m.w, n), qi = new Int16Array(b, base + m.i, m.ni);
      for (let k = 0; k < 3; k++){ let a = 0, c = 0; for (let i = 0; i < n; i++){ a = (a + qp[k * n + i]) & 65535; P[i * 3 + k] = m.lo[k] + a / 65535 * m.tam[k]; c = (c + qc[k * n + i]) & 255; C[i * 3 + k] = (c / 255) ** 2; } }
      let ox = 0, oy = 0; for (let i = 0; i < n; i++){ ox = ((ox + qo[i]) << 16) >> 16; oy = ((oy + qo[n + i]) << 16) >> 16; let x = ox / 2047, y = oy / 2047; const z = 1 - Math.abs(x) - Math.abs(y), t = Math.max(-z, 0); x += x >= 0 ? -t : t; y += y >= 0 ? -t : t; const l = 1 / Math.hypot(x, y, z); N[i * 3] = x * l; N[i * 3 + 1] = y * l; N[i * 3 + 2] = z * l; W.set(m.rodas[qw[i]], i * 4); }
      let q = 0; for (let i = 0; i < m.ni; i++){ q = (q + qi[i]) & 65535; I[i] = q; }
      const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(P, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(N, 3)); geo.setAttribute('color', new THREE.BufferAttribute(C, 3)); geo.setAttribute('_roda', new THREE.BufferAttribute(W, 4)); geo.setIndex(new THREE.BufferAttribute(I, 1));
      if (m.k !== undefined){ geo.setAttribute('aPeca', new THREE.BufferAttribute(Float32Array.from(new Uint8Array(b, base + m.k, n)), 1)); geo.userData.pecas = m.pecas; }      // carro nosso: cada vértice sabe de que peça é
      const mat = new THREE.MeshBasicMaterial(); mat.name = m.mat; no.add(new THREE.Mesh(geo, mat)); } }
  return raiz;
}
