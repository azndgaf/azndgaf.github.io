// Mapa de alturas da cidade, tirado da própria cena: para cada metro quadrado, a altura do topo e, se houver vão embaixo (MASP, marquise), a altura do teto do vão.
// É com ele que a luz sabe onde há parede (noite.js) e quanto céu cada lugar enxerga (rebatida.js).
import { THREE } from './base.js?v=2612281930';

export class Mapa {
  constructor({ x0 = -360, z0 = -160, larg = 1320, prof = 240 } = {}){ Object.assign(this, { x0, z0, w: larg, h: prof }); this.topo = new Float32Array(larg * prof); this.vao = new Float32Array(larg * prof); this.pronto = false; }
  // desenha a cena de cima e de baixo, uma vez, e traz os números para a memória
  captura(renderer, palco){
    const { w, h, x0, z0 } = this, rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.FloatType, format: THREE.RGBAFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter }), cam = new THREE.OrthographicCamera(-w / 2, w / 2, h / 2, -h / 2, 0, 400), buf = new Float32Array(w * h * 4);
    const mat = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }); mat.onBeforeCompile = (s) => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying float vYm;').replace('#include <project_vertex>', '#include <project_vertex>\n vec4 wm = vec4(transformed, 1.);\n#ifdef USE_INSTANCING\n wm = instanceMatrix*wm;\n#endif\n vYm = (modelMatrix*wm).y;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vYm;').replace('#include <opaque_fragment>', 'gl_FragColor = vec4(vYm, gl_FrontFacing ? 1. : 0., 0., 1.);').replace('#include <tonemapping_fragment>', '').replace('#include <colorspace_fragment>', '').replace('#include <fog_fragment>', ''); };
    const antes = renderer.getRenderTarget(), auto = renderer.autoClear, cc = renderer.getClearColor(new THREE.Color()), ca = renderer.getClearAlpha(), ov = palco.overrideMaterial; cam.layers.enableAll(); palco.overrideMaterial = mat; renderer.autoClear = false; renderer.setRenderTarget(rt); renderer.setClearColor(0, 0);
    const cx = x0 + w / 2, cz = z0 + h / 2, tira = () => { cam.updateMatrixWorld(true); cam.updateProjectionMatrix(); renderer.clear(); renderer.render(palco, cam); renderer.readRenderTargetPixels(rt, 0, 0, w, h, buf); };
    cam.up.set(0, 0, -1); cam.position.set(cx, 300, cz); cam.lookAt(cx, 0, cz); tira(); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.topo[j * w + i] = Math.max(0, buf[((h - 1 - j) * w + i) * 4]);
    // olhando para cima a partir de 2,4 m: se a primeira coisa é a face de baixo de alguma peça, há vão; se é o lado de dentro do telhado, é prédio maciço
    cam.up.set(0, 0, 1); cam.position.set(cx, 2.4, cz); cam.lookAt(cx, 300, cz); tira(); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++){ const k = (j * w + i) * 4; this.vao[j * w + i] = buf[k + 3] > .5 && buf[k + 1] > .5 ? buf[k] : 0; }
    renderer.setRenderTarget(antes); renderer.autoClear = auto; renderer.setClearColor(cc, ca); palco.overrideMaterial = ov; rt.dispose(); mat.dispose();
    // poste, fio e galho não são parede: some o que é alto e tem só um metro de largura
    const T = this.topo.slice(); for (let j = 1; j < h - 1; j++) for (let i = 1; i < w - 1; i++){ const k = j * w + i, a = Math.max(T[k - 1], T[k + 1]), b = Math.max(T[k - w], T[k + w]), m = Math.min(a, b); if (T[k] > 3 && m < T[k] * .5) this.topo[k] = m; }
    this.pronto = true;
  }
  idx(x, z){ const i = Math.floor(x - this.x0), j = Math.floor(z - this.z0); return i < 0 || j < 0 || i >= this.w || j >= this.h ? -1 : j * this.w + i; }
  // há matéria nesse ponto?
  cheio(k, y){ return k >= 0 && y < this.topo[k] && (this.vao[k] === 0 || y > this.vao[k]); }
}
