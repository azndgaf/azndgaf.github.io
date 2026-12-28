// ambiente.js: luz de estúdio e de rua. HDRIs da Poly Haven (CC0), lista em CREDITOS.md
import * as THREE from 'three';
import { RGBELoader } from 'three/addons/loaders/RGBELoader.js';
import { EXRLoader } from 'three/addons/loaders/EXRLoader.js';
export const AMBIENTES = {
  estudio: { nome: 'Estúdio', exr: 'hdri/estudio.exr', caixas: 1, fundo: '#17181b', chao: '#1c1d20', rug: .5, env: .62, sol: [2.5, 7, 3.5], solI: 1.1, solCor: '#fff4e8', exp: 1.0 },
  rua: { nome: 'Rua, dia', hdr: 'hdri/rua-dia.hdr', fundo: null, desfoque: .12, chao: '#4a4947', rug: .93, env: .85, sol: [-6, 5.2, 3.2], solI: 3.2, solCor: '#ffe9c8', exp: .78, gira: 0 },
  noite: { nome: 'Rua, noite', hdr: 'hdri/rua-noite.hdr', fundo: null, desfoque: .1, chao: '#1d1e20', rug: .55, env: .55, sol: [4, 7, -3], solI: .9, solCor: '#ffc98a', exp: 1.0 },
};
export function criaAmbiente(renderer, scene, base = ''){
  const pm = new THREE.PMREMGenerator(renderer), feitos = {}, sol = new THREE.DirectionalLight(0xffffff, 1); sol.castShadow = true; sol.shadow.mapSize.set(2048, 2048); const sc = sol.shadow.camera; sc.left = sc.bottom = -4.5; sc.right = sc.top = 4.5; sc.near = 1; sc.far = 24; sol.shadow.bias = -.0002; sol.shadow.normalBias = .018; sol.shadow.radius = 5; scene.add(sol, sol.target);
  const mc = new THREE.MeshStandardMaterial({ color: 0x333333, roughness: .5 }), chao = new THREE.Mesh(new THREE.CircleGeometry(60, 64).rotateX(-Math.PI / 2), mc); chao.receiveShadow = true; scene.add(chao);
  // chão que some no fundo, com grão de asfalto barato
  const uF = { value: new THREE.Color() }, uS = { value: 1 };
  mc.onBeforeCompile = (s) => { s.uniforms.uFundo = uF; s.uniforms.uSome = uS; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n varying vec3 vMu;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vMu = (modelMatrix*vec4(position, 1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n varying vec3 vMu; uniform vec3 uFundo; uniform float uSome; float hG(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7)))*43758.5453); } float nG(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(hG(i), hG(i+vec2(1,0)), f.x), mix(hG(i+vec2(0,1)), hG(i+vec2(1,1)), f.x), f.y); }')
      .replace('#include <color_fragment>', '#include <color_fragment>\n { float l = length(fwidth(vMu.xz)); float g = mix(nG(vMu.xz*140.)*.6 + nG(vMu.xz*47.)*.4, .5, smoothstep(.002, .012, l)); diffuseColor.rgb *= .72 + .42*g + .16*(nG(vMu.xz*.9) - .5); }')
      .replace('#include <opaque_fragment>', '#include <opaque_fragment>\n gl_FragColor.rgb = mix(gl_FragColor.rgb, uFundo, uSome*smoothstep(6., 19., length(vMu.xz - cameraPosition.xz)));'); };
  // sombra de contato: mancha macia embaixo do carro
  const cv = document.createElement('canvas'); cv.width = 128; cv.height = 256; const x = cv.getContext('2d'), im = x.createImageData(128, 256); for (let j = 0; j < 256; j++) for (let i = 0; i < 128; i++){ const a = Math.max(0, Math.abs(i - 63.5) / 64 - .56) / .44, b = Math.max(0, Math.abs(j - 127.5) / 128 - .74) / .26, d = Math.min(1, Math.hypot(a, b)); im.data[(j * 128 + i) * 4 + 3] = 235 * Math.pow(1 - d, 1.7); } x.putImageData(im, 0, 0);
  const contato = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(cv), transparent: true, depthWrite: false, color: 0x000000 })); contato.position.y = .004; contato.renderOrder = -1; scene.add(contato);
  async function env(k){ if (feitos[k]) return feitos[k]; const A = AMBIENTES[k], t = await (A.hdr ? new RGBELoader() : new EXRLoader()).loadAsync(base + (A.hdr || A.exr)); t.mapping = THREE.EquirectangularReflectionMapping; let rt;
    if (A.caixas){ // estúdio: a foto do estúdio em volta, mais as caixas de luz compridas que desenham a linha da lataria
      const s = new THREE.Scene(); s.background = t; s.backgroundIntensity = .55; const cx = (px, py, pz, sx, sy, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(sx, sy), new THREE.MeshBasicMaterial({ color: new THREE.Color(i, i, i * 1.02), side: 2 })); m.position.set(px, py, pz); m.lookAt(0, .8, 0); s.add(m); };
      cx(0, 6, 0, 1.7, 9, 7); cx(6, 3.2, 0, 10, 1.0, 7); cx(-6, 3.2, 0, 10, 1.0, 7); cx(0, 2.6, 8, 6, .9, 5); cx(0, 2.6, -8, 6, .9, 4); const ch = new THREE.Mesh(new THREE.CircleGeometry(30, 32).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: 0x0c0c0d })); ch.position.y = -.8; s.add(ch); rt = pm.fromScene(s, .012, .1, 100); }
    else rt = pm.fromEquirectangular(t); return feitos[k] = { env: rt.texture, fundo: t }; }
  return { sol, chao, contato, async usa(k, carro){ const A = AMBIENTES[k], e = await env(k); scene.environment = e.env; if (A.fundo){ scene.background = new THREE.Color(A.fundo); } else { scene.background = e.fundo; scene.backgroundBlurriness = A.desfoque; }
      const fI = A.env; scene.userData.env = fI; mc.color.set(A.chao); mc.roughness = A.rug; mc.envMapIntensity = A.fundo ? .22 : .9; sol.position.set(...A.sol).multiplyScalar(1.6); sol.intensity = A.solI; sol.color.set(A.solCor); renderer.toneMappingExposure = A.exp; uF.value.set(A.fundo || '#000'); uS.value = A.fundo ? 1 : 0; this.atual = k; return A; } };
}
