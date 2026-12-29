// Último passe: a cidade é desenhada menor que a tela (75% na RTX 2060) e ampliada aqui até a resolução cheia, com filtro bicúbico e nitidez que se adapta ao contraste.
// O navegador ampliava com filtro borrado. Custa um desenho de tela cheia com cinco leituras; o que se poupa é todo o resto, que é quase só pixel (medida da Direção, 28/12/2026).
import { Pass, FullScreenQuad } from 'three/addons/postprocessing/Pass.js';
import { THREE } from './shared.js?v=72';
export class Amplia extends Pass {
  constructor(){ super(); this.enabled = false; this.needsSwap = true; this.m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, toneMapped: false, uniforms: { tDiffuse: { value: null }, uS: { value: new THREE.Vector2(4, 4) }, uK: { value: .55 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }',
    fragmentShader: `varying vec2 vUv; uniform sampler2D tDiffuse; uniform vec2 uS; uniform float uK;
      vec3 T(float x, float y){ return textureLod(tDiffuse, vec2(x, y), 0.).rgb; }
      void main(){ vec2 p = vUv*uS, c = floor(p - .5) + .5, f = p - c, w0 = f*(-.5 + f*(1. - .5*f)), w1 = 1. + f*f*(-2.5 + 1.5*f), w2 = f*(.5 + f*(2. - 1.5*f)), w3 = f*f*(-.5 + .5*f), w = w1 + w2, a = (c - 1.)/uS, m = (c + w2/w)/uS, z = (c + 2.)/uS;
        vec3 n = T(m.x, a.y), o = T(a.x, m.y), x = T(m.x, m.y), l = T(z.x, m.y), s = T(m.x, z.y); float kn = w.x*w0.y, ko = w0.x*w.y, kx = w.x*w.y, kl = w3.x*w.y, ks = w.x*w3.y;
        vec3 q = (n*kn + o*ko + x*kx + l*kl + s*ks)/(kn + ko + kx + kl + ks), lo = min(x, min(min(n, o), min(l, s))), hi = max(x, max(max(n, o), max(l, s)));
        // no contorno já forte a nitidez se recolhe: sem halo em volta de fio, letreiro e poste
        float g = clamp(min(lo.g, 1. - hi.g)/max(hi.g, .02), 0., 1.); q += (q - (n + o + l + s)*.25)*uK*sqrt(g); gl_FragColor = vec4(clamp(q, lo - .02, hi + .02), 1.); }` }); this.q = new FullScreenQuad(this.m); }
  setSize(w, h){ this.m.uniforms.uS.value.set(w, h); }
  render(r, escreve, le){ this.m.uniforms.tDiffuse.value = le.texture; r.setRenderTarget(this.renderToScreen ? null : escreve); this.q.render(r); }
}
