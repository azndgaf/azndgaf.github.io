// Foco de cinema: o desfoque sai da lente de verdade (distância focal, abertura, distância de foco), num sensor Super 35. Só para cena filmada (abertura, conversa); jogando fica desligado.
//   luz.foco = { d: 4.2, f: 2 };   d = metros até o que está nítido, f = abertura (1.4 desfoca muito, 8 quase nada). null desliga
import { THREE, passe, pinta, alvo } from './base.js?v=2612282018';
const G = `varying vec2 vUv; uniform sampler2D tC; uniform highp sampler2D tProf; uniform vec2 uNF; uniform vec3 uK;      // uK: tamanho do círculo no infinito (pixels da imagem cheia), distância do foco, teto
float lin(vec2 u){ float z = textureLod(tProf, u, 0.).r; return uNF.x*uNF.y/(uNF.y - z*(uNF.y - uNF.x)); }
float circ(float z){ return min(uK.x*abs(z - uK.y)/max(z, .05), uK.z); }`;
const U = () => ({ tC: { value: null }, tProf: { value: null }, uNF: { value: new THREE.Vector2() }, uK: { value: new THREE.Vector3() } });
export class Foco {
  // primeiro o borrão, a meia resolução (alfa = quanto a frente desfocada invade); depois a mistura, na resolução cheia, só onde está fora de foco
  constructor(){ this.a = passe(U(), G + /* glsl */`
void main(){ vec2 px = 1./vec2(textureSize(tC, 0)); float z = lin(vUv), c = circ(z); vec3 s = min(textureLod(tC, vUv, 0.).rgb, vec3(24.)); float n = 1., inv = 0., j = fract(52.9829189*fract(dot(floor(gl_FragCoord.xy), vec2(.06711056, .00583715))))*6.2832, R = uK.z;
  for(int i = 0; i < 40; i++){ float r = sqrt((float(i) + .5)/40.)*R, a = float(i)*2.3999632 + j, p = 6.2832/7., k = cos(p*.5)/cos(mod(a - j, p) - p*.5); vec2 u = vUv + vec2(cos(a), sin(a))*r*mix(1., k, .5)*px; float zs = lin(u), cs = circ(zs); bool fr = zs < uK.y*.92; if(zs > z) cs = min(cs, c*1.6 + .5); float w = smoothstep(r - 2., r + 2., cs); inv += fr ? w : 0.; w /= 1. + max(cs - 1., 0.)*max(cs - 1., 0.)*.012; s += min(textureLod(tC, u, 0.).rgb, vec3(24.))*w; n += w; }
  gl_FragColor = vec4(s/n, min(inv/12., 1.)); }`); const u = U(); u.tB = { value: null }; this.b = passe(u, G + /* glsl */` uniform sampler2D tB;
void main(){ vec3 c = textureLod(tC, vUv, 0.).rgb; vec2 q = .75/vec2(textureSize(tB, 0)); vec4 b = (textureLod(tB, vUv + q*vec2(-1., -1.), 0.) + textureLod(tB, vUv + q*vec2(1., -1.), 0.) + textureLod(tB, vUv + q*vec2(-1., 1.), 0.) + textureLod(tB, vUv + q*vec2(1., 1.), 0.))*.25; gl_FragColor = vec4(mix(c, b.rgb, max(smoothstep(.7, 2.6, circ(lin(vUv))), b.a)), 1.); }`); }
  pinta(r, img, prof, cam, op){ if (!this.rt || this.rt.width !== img.width || this.rt.height !== img.height){ this.rt?.dispose(); this.m?.dispose(); this.rt = alvo(img.width, img.height); this.m = alvo(Math.ceil(img.width / 2), Math.ceil(img.height / 2)); } const S = .0187, f = S / 2 * cam.projectionMatrix.elements[5], d = Math.max(op.d, f * 3);
    for (const m of [this.a, this.b]){ const u = m.uniforms; u.tC.value = img.texture; u.tProf.value = prof; u.uNF.value.set(cam.near, cam.far); u.uK.value.set(f * f / (op.f * (d - f)) / S * img.height * .5, d, img.height * .022); } this.b.uniforms.tB.value = this.m.texture; pinta(r, this.a, this.m); pinta(r, this.b, this.rt); return this.rt; }
}
