// Luz rebatida assada fora do jogo (prova/assa.py), em partes: céu, sol em algumas alturas do dia e lâmpadas.
// O jogo soma as partes com a cor real do momento, então vale para qualquer hora e para dia nublado, sem salto entre uma hora e outra.
import { THREE, passe, pinta } from './base.js?v=2612282040';
const F = `varying vec2 vUv; precision highp sampler3D; uniform sampler3D tP[4]; uniform vec3 uC[4]; uniform float uZ, uNy; uniform vec2 uT;
void main(){ ivec3 q = ivec3(ivec2(vUv*uT), int(uZ)); int b = int(uZ/uNy); vec4 s = vec4(0.); s += texelFetch(tP[0], q, 0)*uC[0][b]; s += texelFetch(tP[1], q, 0)*uC[1][b]; s += texelFetch(tP[2], q, 0)*uC[2][b]; s += texelFetch(tP[3], q, 0)*uC[3][b]; gl_FragColor = s; }`;
export class Assado {
  // devolve null se a placa não aceitar escrever em textura 3D
  static async abre(renderer, url){
    const [j, d] = await Promise.all([fetch(url + '.json').then((r) => { if (!r.ok) throw new Error('sem ' + url); return r.json(); }), fetch(url + '.bin').then((r) => r.arrayBuffer())]); if (!j.partes) throw new Error('assado de formato antigo: ' + url);
    const a = new Assado(); a.r = renderer; a.j = j; a.nz = j.ny * 3; const n = j.nx * j.nz * a.nz * 4, tudo = new Uint16Array(d); if (tudo.length !== n * j.partes) throw new Error('assado incompleto: ' + url);
    a.partes = Array.from({ length: j.partes }, (_, i) => { const t = new THREE.Data3DTexture(tudo.subarray(i * n, (i + 1) * n), j.nx, j.nz, a.nz); Object.assign(t, { format: THREE.RGBAFormat, type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false, unpackAlignment: 1 }); t.needsUpdate = true; return t; });
    a.sois = j.sois.map((s) => new THREE.Vector3(...s)); a.rt = new THREE.WebGL3DRenderTarget(j.nx, j.nz, a.nz, { depthBuffer: false }); Object.assign(a.rt.texture, { type: THREE.HalfFloatType, format: THREE.RGBAFormat, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: false });
    a.m = passe({ tP: { value: [a.partes[0], a.partes[0], a.partes[0], a.partes[0]] }, uC: { value: [0, 1, 2, 3].map(() => new THREE.Vector3()) }, uZ: { value: 0 }, uNy: { value: j.ny }, uT: { value: new THREE.Vector2(j.nx, j.nz) } }, F); a.chave = null; a.fila = 0; return a; }
  liga(u){ const j = this.j; u.tAssa.value = this.rt.texture; u.uAs0.value.set(j.x0, j.y0 - .5 * j.dy, j.z0, 0); u.uAs1.value.set(j.nx * j.dx, j.ny * j.dy, j.nz * j.dz, j.ny); }
  // as duas posições assadas mais perto do sol de agora, com peso pela distância
  peso(sol){ const d = this.sois.map((s, i) => [Math.acos(Math.max(-1, Math.min(1, s.dot(sol)))), i]).sort((a, b) => a[0] - b[0]), [a, b] = d, k = a[0] / Math.max(1e-4, a[0] + b[0]); return [[a[1], 1 - k], [b[1], k]]; }
  // chamar por quadro: só refaz quando a luz mudou de verdade, e então em 3 quadros (9 camadas cada). tudo = na hora
  passo(sol, corSol, amb, noite, tudo){
    const M = this.m.uniforms, nova = [sol.x, sol.y, sol.z, corSol.r, corSol.g, corSol.b, amb.r, amb.g, amb.b, noite], muda = !this.chave || nova.some((v, i) => Math.abs(v - this.chave[i]) > .004 + Math.abs(this.chave[i]) * .012);
    if (!this.fila && (muda || tudo)){ this.chave = nova; const [p, q] = this.peso(sol), C = M.uC.value, L = this.j.lampadas ? this.partes[this.partes.length - 1] : this.partes[0], dia = sol.y > -.02 ? 1 : 0; M.tP.value = [this.partes[0], this.partes[1 + p[0]], this.partes[1 + q[0]], L]; C[0].set(amb.r, amb.g, amb.b); C[1].set(corSol.r, corSol.g, corSol.b).multiplyScalar(p[1] * dia); C[2].set(corSol.r, corSol.g, corSol.b).multiplyScalar(q[1] * dia); C[3].setScalar(this.j.lampadas ? noite : 0); this.fila = this.nz; }
    if (!this.fila) return; const n = tudo || !this.cheio ? this.nz : Math.ceil(this.nz / 3); for (let i = 0; i < n && this.fila; i++){ this.fila--; M.uZ.value = this.fila; pinta(this.r, this.m, this.rt, this.fila); } if (!this.fila) this.cheio = true; }
  solta(){ for (const t of this.partes) t.dispose(); this.rt.dispose(); this.m.dispose(); }
}
