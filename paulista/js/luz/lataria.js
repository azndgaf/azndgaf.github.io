// Reflexo de verdade na lataria: uma sonda acompanha a câmera e fotografa a rua e o céu em volta (sem carro, gente nem chuva), uma face por quadro.
// A direção do reflexo é corrigida pela distância: o carro a 15 m da sonda espelha o prédio que está na frente DELE. Vale para tinta, cromo e vidro de carro.
import { THREE } from './base.js?v=67';
import { TX } from './noite.js?v=67';
const FORA = new Set(['carros', 'pedestres', 'chuva', 'halos']);
export class Lataria {
  constructor({ renderer, scene, U, lado = 256 }){
    this.r = renderer; this.s = scene; this.U = U; this.cubo = new THREE.WebGLCubeRenderTarget(lado, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); this.cam = new THREE.CubeCamera(.4, 1200, this.cubo); for (const c of this.cam.children) c.layers.mask = 0b1101; this.pm = new THREE.PMREMGenerator(renderer); this.rt = null; this.face = -1; this.centro = new THREE.Vector3(1e9, 0, 0); this.novo = new THREE.Vector3(); this.t = -1e9; this.vistos = new Set(); this.u = { uLtC: { value: new THREE.Vector3() }, uLtK: { value: 0 }, uLtR: { value: 26 }, uQmN: { value: 0 }, uQmP: { value: [0, 1].map(() => new THREE.Vector4()) }, uQmD: { value: [0, 1].map(() => new THREE.Vector4()) } }; this.chave = ''; this.marca = 0; }
  veste(m){ if (this.vistos.has(m) || !m.isMeshStandardMaterial || m.userData.semRua) return; this.vistos.add(m); const velho = m.onBeforeCompile, ch = m.customProgramCacheKey.bind(m), u = this.u; if (this.rt) m.envMap = this.rt.texture; m.envMapIntensity = m.transparent ? 1.9 : 1.1;      // o vidro tem duas faces que espelham
   
    m.onBeforeCompile = (s, r) => { velho.call(m, s, r); Object.assign(s.uniforms, u); if (s.fragmentShader.includes('uniform vec3 uLtC')) return; /* copia de material ja vestido */ let f = s.fragmentShader; const ck = THREE.ShaderChunk.envmap_physical_pars_fragment.replace('reflectVec = inverseTransformDirection( reflectVec, viewMatrix );', `reflectVec = inverseTransformDirection( reflectVec, viewMatrix ); if(uLtK > .5){ vec3 pw = cameraPosition + (vec4(-vViewPosition, 0.)*viewMatrix).xyz - uLtC; float bq = dot(pw, reflectVec), cq = dot(pw, pw) - uLtR*uLtR; reflectVec = cq < 0. ? normalize(pw + reflectVec*(-bq + sqrt(bq*bq - cq))) : reflectVec; }`);
      f = f.replace('#include <envmap_physical_pars_fragment>', 'uniform vec3 uLtC; uniform float uLtK, uLtR;\n' + ck).replace('reflectedLight.indirectSpecular *= oE;', 'reflectedLight.indirectSpecular *= mix(oE, 1., uLtK);').replace('clearcoatSpecularIndirect *= oE;', 'clearcoatSpecularIndirect *= mix(oE, 1., uLtK);'); if (!m.transparent) f = f.replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n{ float mxA = max(diffuseColor.r, max(diffuseColor.g, diffuseColor.b)); if(mxA > .55) diffuseColor.rgb *= (.55 + (mxA - .55)*.42)/mxA; }');      // tinta branca de verdade devolve uns 65% da luz: acima disso o reflexo some no estouro
      // o Materiais tem um reflexo de rua inventada (campo/carros/texturas/jogo/lataria.js): fica de reserva até a sonda ter a rua de verdade
      f = f.replace('if (uRefLiga > .5) { vec3 Vw', 'if (uRefLiga > .5 && uLtK < .5) { vec3 Vw');
      // embaixo do carro o asfalto está na sombra dele: o reflexo que aponta para o chão bem perto escurece
      if (f.includes('varying vec3 vLW')) f = f.replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>
        if(uLtK > .5){ vec3 vD = normalize(vLW - cameraPosition); vec3 rD = reflect(vD, inverseTransformDirection(normal, viewMatrix)); float pertoD = mix(.3, 1., smoothstep(0., 1.4, max(vLW.y, .05)/max(-rD.y, .02)*length(rD.xz))); if(rD.y < 0.){ radiance *= pertoD;
          #ifdef USE_CLEARCOAT
          clearcoatRadiance *= pertoD;
          #endif
        } }`);
      // à noite cada poste, farol e vitrine da grade vira uma mancha de brilho no verniz: é ela que corre pela chapa e dá volume ao carro
      if (f.includes('vec3 luzes(vec3 P') && f.includes('varying vec3 vLW')) f = f.replace('void main() {', `vec3 brilhoLuzes(vec3 P, vec3 N, vec3 V, float a){ vec2 q = (P.xz - uG.xy)/8.; vec3 s = vec3(0.); if(uNoiteOn < .004 || q.x < 0. || q.y < 0. || q.x >= uG.z || q.y >= uG.w) return s; 
        for(int k = 0; k < 2; k++){ vec4 v = lz((int(q.y)*int(uG.z) + int(q.x))*TX_LUZ + k, 0.); for(int e = 0; e < 4; e++){ if(v[e] < 0.) return s*uNoiteOn; int id = int(v[e]); vec3 l = normalize(lz(id*3, uGl.x).xyz - P + 1e-5), h = normalize(l + V + 1e-5); float nh = max(dot(N, h), 0.), nl = max(dot(N, l), 0.); if(nl < .01 || nh < .8) continue; float a2 = a*a, d = nh*nh*(a2 - 1.) + 1.; float D = a2/(d*d); if(D < .02) continue;
          float nv = max(dot(N, V), .05), g = .5/max(mix(2.*nl*nv, nl + nv, a), .01), F = .04 + .96*pow(1. - max(dot(V, h), 0.), 5.); s += min(umaLuz(id, P, N, 1.)*.44*D*g*F, vec3(24.)); } } return s*uNoiteOn; }
      void main() {`.replace('TX_LUZ', TX)).replace('#include <aomap_fragment>', `#include <aomap_fragment>
        #ifdef USE_CLEARCOAT
        clearcoatSpecularDirect += brilhoLuzes(vLW, inverseTransformDirection(geometryClearcoatNormal, viewMatrix), normalize(cameraPosition - vLW), max(material.clearcoatRoughness*material.clearcoatRoughness, .05));
        #else
        reflectedLight.directSpecular += brilhoLuzes(vLW, inverseTransformDirection(geometryNormal, viewMatrix), normalize(cameraPosition - vLW), max(material.roughness*material.roughness, .05));
        #endif`);
      // tinta em cima do fogo: amarela, escurece, empola em bolhas e descasca até a chapa (a partir de cima do motor)
      if (!m.transparent && f.includes('varying vec3 vLW')) f = f.replace('void main() {', `uniform int uQmN; uniform vec4 uQmP[2], uQmD[2]; float qmK = 0., qmH = 0.; float hq(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7)))*43758.5453); } float nq(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3. - 2.*f); return mix(mix(hq(i), hq(i + vec2(1., 0.)), f.x), mix(hq(i + vec2(0., 1.)), hq(i + vec2(1.)), f.x), f.y); }
      float bolha(vec2 p){ vec2 i = floor(p), f = fract(p); float d = 1.; for(int y = -1; y <= 1; y++) for(int x = -1; x <= 1; x++){ vec2 g = vec2(float(x), float(y)); vec2 o = vec2(hq(i + g), hq(i + g + 17.)); d = min(d, length(g + o - f)/(.35 + .5*hq(i + g + 5.))); } return smoothstep(1., .25, d); }
      void main() {
        for(int i = 0; i < 2; i++){ if(i >= uQmN) break; vec3 e = vLW - uQmP[i].xyz; vec2 a = vec2(dot(e.xz, uQmD[i].xy), dot(e.xz, vec2(-uQmD[i].y, uQmD[i].x))); vec2 r = a/uQmD[i].zw; if(max(abs(r.x), abs(r.y)) > 1.5 || abs(e.y) > .75) continue; float n = nq(a*5.) *.6 + nq(a*17.)*.28 + nq(a*49.)*.12; float k = uQmP[i].w*1.75 - length(r)*.95 + (n - .5)*.75 - 1.6*smoothstep(.20, .33, -e.y) - 1.4*smoothstep(.93, 1.02, abs(r.y))*step(.06, -e.y); if(k > qmK){ qmK = clamp(k, 0., 1.); qmH = bolha(a*34.)*smoothstep(.18, .42, k)*(1. - smoothstep(.62, .85, k)) - smoothstep(.70, .74, k)*.5; } }`)
        .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
        if(qmK > .001){ float cz = smoothstep(.66, .80, qmK); diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb*vec3(.62, .44, .24), smoothstep(0., .22, qmK)); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.012, .010, .009), smoothstep(.12, .45, qmK)*.96); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.10, .075, .062)*(.6 + .8*nq(vLW.xz*60.)), cz*.8); roughnessFactor = mix(roughnessFactor, .92, smoothstep(.05, .4, qmK)); metalnessFactor *= 1. - smoothstep(.05, .3, qmK); }`)
        .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if(qmK > .1){ vec3 sX = dFdx(-vViewPosition), sY = dFdy(-vViewPosition); vec2 dH = vec2(dFdx(qmH), dFdy(qmH))*.0035; vec3 R1 = cross(sY, normal), R2 = cross(normal, sX); float dt = dot(sX, R1)*faceDirection; vec3 g = sign(dt)*(dH.x*R1 + dH.y*R2); vec3 nn = abs(dt)*normal - g; if(dot(nn, nn) > 1e-14) normal = normalize(mix(normal, normalize(nn), smoothstep(6., 2., length(vViewPosition)))); }`)
        .replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>
        #ifdef USE_CLEARCOAT
        material.clearcoat *= 1. - smoothstep(.04, .3, qmK);
        #endif`);
      s.fragmentShader = f; }; m.customProgramCacheKey = () => ch() + 'rua'; m.needsUpdate = true; }
  // carros com a tinta queimada: os que ardem agora e os que o Dano guardou em luz.fumaca.guardados ({ x, y, z, dx, dz, capo, k })
  queima(F){ const Q = F.queimados.concat(F.guardados || []), u = this.u; const n = u.uQmN.value = Math.min(2, Q.length); for (let i = 0; i < n; i++){ const q = Q[i], K = q.capo, a = K.x + K.comp * .42; u.uQmP.value[i].set(q.x + q.dx * a, q.y + K.y, q.z + q.dz * a, q.k); u.uQmD.value[i].set(q.dx, q.dz, K.comp * .62, K.larg * .56); } }
  varre(){ this.some = []; this.espelhos = []; this.s.traverse((o) => { const p = o.userData.part; if (o.isReflector || o.type === 'Reflector' || (o.isMesh && o.getRenderTarget)) this.espelhos.push(o); if (FORA.has(p) || o.isPoints || o.userData.vivo){ this.some.push(o); if (p === 'carros') o.traverse((q) => { for (const m of [].concat(q.material || [])) this.veste(m); }); } }); }
  // chamar por quadro, depois da sombra. tudo = as seis faces de uma vez (foto, teleporte)
  passo(cam, t, tudo, ceuU){
    if (tudo || t - this.marca > 1.5 || t < this.marca || !this.some){ this.marca = t; this.varre(); } if (!this.vistos.size) return; const P = cam.position, U = this.U, ch = [U.sunCol.value.r, U.sunCol.value.b, U.amb.value.g * 4, U.lampOn.value * 2].map((v) => v.toFixed(1)).join() + U.sunDir.value.toArray().map((v) => v.toFixed(2)).join();
    if (this.face < 0){ const d = this.centro.distanceTo(P); if (!(tudo || d > 9 || (ch !== this.chave && t - this.t > .8) || t - this.t > 12 || t < this.t)) return; this.face = 0; this.chave = ch; this.t = t; this.novo.set(P.x, Math.max(P.y > 6 ? 2 : P.y, 1), P.z); if (P.y > 6) this.novo.y = 2; }
    const R = this.r, antes = R.getRenderTarget(), vis = this.some.map((o) => o.visible), esp = this.espelhos.map((o) => o.onBeforeRender), disco = ceuU && ceuU.uDiscoSol.value; for (const o of this.some) o.visible = false; for (const o of this.espelhos) o.onBeforeRender = () => {}; if (ceuU) ceuU.uDiscoSol.value = 0; this.cam.position.copy(this.novo); this.cam.updateMatrixWorld(true); if (this.cam.coordinateSystem !== R.coordinateSystem){ this.cam.coordinateSystem = R.coordinateSystem; this.cam.updateCoordinateSystem(); this.cam.updateMatrixWorld(true); } const autoU = this.s.matrixWorldAutoUpdate; this.s.matrixWorldAutoUpdate = false;
    try { const n = tudo ? 6 : 1; for (let i = 0; i < n && this.face < 6; i++, this.face++){ this.cubo.texture.generateMipmaps = this.face === 5; R.setRenderTarget(this.cubo, this.face); R.clear(); R.render(this.s, this.cam.children[this.face]); } }
    finally { this.s.matrixWorldAutoUpdate = autoU; this.some.forEach((o, i) => { o.visible = vis[i]; }); this.espelhos.forEach((o, i) => { o.onBeforeRender = esp[i]; }); if (ceuU) ceuU.uDiscoSol.value = disco; R.setRenderTarget(antes); }
    if (this.face >= 6){ const era = this.rt; this.cubo.texture.needsPMREMUpdate = true; this.rt = this.pm.fromCubemap(this.cubo.texture, this.rt); R.setRenderTarget(antes); this.u.uLtC.value.copy(this.novo); this.centro.copy(this.novo); this.u.uLtK.value = 1; this.face = -1; if (!era) for (const m of this.vistos){ m.envMap = this.rt.texture; m.needsUpdate = true; } } }
}
