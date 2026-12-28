// Foco de cinema: o desfoque sai da lente de verdade (distância focal, abertura, distância de foco), num sensor Super 35. Só para cena filmada (abertura, conversa); jogando fica desligado.
//   luz.foco = { d: 4.2, f: 2 };   d = metros até o que está nítido, f = abertura (1.4 desfoca muito, 8 quase nada). null desliga
import { THREE, passe, pinta, alvo } from './base.js?v=2612281647';
export class Foco {
  constructor(){ this.m = passe({ tC: { value: null }, tProf: { value: null }, uNF: { value: new THREE.Vector2() }, uK: { value: new THREE.Vector3() } }, /* glsl */`varying vec2 vUv; uniform sampler2D tC; uniform highp sampler2D tProf; uniform vec2 uNF; uniform vec3 uK;      // uK: tamanho do círculo no infinito (pixels), distância do foco, teto
float lin(vec2 u){ float z = textureLod(tProf, u, 0.).r; return uNF.x*uNF.y/(uNF.y - z*(uNF.y - uNF.x)); }
float circ(float z){ return min(uK.x*abs(z - uK.y)/max(z, .05), uK.z); }
void main(){ vec2 px = 1./vec2(textureSize(tC, 0)); float z = lin(vUv), c = circ(z); vec3 s = textureLod(tC, vUv, 0.).rgb; float n = 1., j = fract(52.9829189*fract(dot(floor(gl_FragCoord.xy), vec2(.06711056, .00583715))))*6.2832, R = uK.z;
  for(int i = 0; i < 72; i++){ float r = sqrt((float(i) + .5)/72.)*R, a = float(i)*2.3999632 + j; float p = 6.2832/7., k = cos(p*.5)/cos(mod(a - j, p) - p*.5); vec2 u = vUv + vec2(cos(a), sin(a))*r*mix(1., k, .5)*px; float zs = lin(u), cs = circ(zs); if(zs > z) cs = min(cs, c*1.6 + .5); float w = smoothstep(r - 1.2, r + 1.2, cs)*(1. + .0*r); vec3 q = min(textureLod(tC, u, 0.).rgb, vec3(24.)); w *= 1./(1. + max(cs - 1., 0.)*max(cs - 1., 0.)*.012); s += q*w; n += w; }
  gl_FragColor = vec4(s/n, 1.); }`); }
  pinta(r, img, prof, cam, op){ if (!this.rt || this.rt.width !== img.width || this.rt.height !== img.height){ this.rt?.dispose(); this.rt = alvo(img.width, img.height); } const S = .0187, f = S / 2 * cam.projectionMatrix.elements[5], d = Math.max(op.d, f * 3), u = this.m.uniforms; u.tC.value = img.texture; u.tProf.value = prof; u.uNF.value.set(cam.near, cam.far); u.uK.value.set(f * f / (op.f * (d - f)) / S * img.height * .5, d, img.height * .022); pinta(r, this.m, this.rt); return this.rt; }
}
