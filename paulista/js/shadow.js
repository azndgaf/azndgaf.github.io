// Sombra do sol em duas cascatas (perto: 110 m de lado; longe: 520 m), só com o mundo parado.
// Os mapas ficam guardados e só são redesenhados quando a câmera anda alguns metros ou o sol muda: no quadro comum o custo é só a leitura.
// Carros e pessoas não entram nos mapas (custaria desenhar tudo de novo): o carro tem sombra calculada no chão e a pessoa tem sombra de contato.
import { THREE, U } from './shared.js?v=23';

const TAM = 2048, R_PERTO = 55, R_LONGE = 260, DIST = 300;
const FORA = new Set(['ceu', 'halos', 'chuva', 'folhas', 'pedestres', 'carros']);

export function makeSunShadow(renderer, scene){
  const alvo = () => { const t = new THREE.WebGLRenderTarget(TAM, TAM); t.depthTexture = new THREE.DepthTexture(TAM, TAM); t.depthTexture.type = THREE.UnsignedIntType; t.depthTexture.minFilter = t.depthTexture.magFilter = THREE.NearestFilter; t.texture.generateMipmaps = false; return t; };
  const casc = [{ rt: alvo(), R: R_PERTO, passo: 5, cam: null, c: new THREE.Vector3(1e9, 0, 0), M: U.shMN.value }, { rt: alvo(), R: R_LONGE, passo: 40, cam: null, c: new THREE.Vector3(1e9, 0, 0), M: U.shMF.value }];
  for (const k of casc){ k.cam = new THREE.OrthographicCamera(-k.R, k.R, k.R, -k.R, 1, DIST * 2); }
  U.shN.value = casc[0].rt.depthTexture; U.shF.value = casc[1].rt.depthTexture;
  const prof = new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide }), solUsado = new THREE.Vector3(), alvoC = new THREE.Vector3(), escondidos = [];
  let vez = 0, desenhos = 0;
  function desenha(k, centro, sol){
    // centro preso a uma grade, para a sombra não tremer quando a câmera anda
    alvoC.set(Math.round(centro.x / k.passo) * k.passo, 0, Math.round(centro.z / k.passo) * k.passo); k.c.copy(alvoC);
    k.cam.up.set(0, Math.abs(sol.y) > .98 ? 0 : 1, Math.abs(sol.y) > .98 ? 1 : 0); k.cam.position.copy(alvoC).addScaledVector(sol, DIST); k.cam.lookAt(alvoC); k.cam.updateMatrixWorld(true); k.cam.updateProjectionMatrix();
    k.M.multiplyMatrices(k.cam.projectionMatrix, k.cam.matrixWorldInverse);
    escondidos.length = 0;
    scene.traverse((o) => { if (!o.visible || !(o.isMesh || o.isPoints || o.isLine || o.isSprite)) return; const m = Array.isArray(o.material) ? o.material[0] : o.material;
      if (FORA.has(o.userData.part) || o.type === 'Reflector' || !o.isMesh || o.isSkinnedMesh || !m || m.transparent || m.depthWrite === false || m.colorWrite === false || m.blending === THREE.AdditiveBlending){ escondidos.push(o); o.visible = false; } });
    const rtAntes = renderer.getRenderTarget(), ovAntes = scene.overrideMaterial, bgAntes = scene.background, envAntes = scene.environment, auto = renderer.autoClear;
    scene.overrideMaterial = prof; scene.background = null; renderer.autoClear = true; renderer.setRenderTarget(k.rt); renderer.clear(); renderer.render(scene, k.cam);
    renderer.setRenderTarget(rtAntes); scene.overrideMaterial = ovAntes; scene.background = bgAntes; scene.environment = envAntes; renderer.autoClear = auto;
    for (const o of escondidos) o.visible = true; desenhos++;
  }
  return {
    get desenhos(){ return desenhos; },
    update(cam){
      const sol = U.sunDir.value, forca = Math.min(1, Math.max(0, U.day.value * (1 - U.cloud.value * .8))) * THREE.MathUtils.smoothstep(sol.y, .03, .16);
      if (window.__semSombra){ U.shOn.value = 0; return; }   // só para medir o custo da leitura
      U.shOn.value = forca; if (forca < .04) return;
      const solMudou = solUsado.dot(sol) < .99996;
      // no máximo um mapa por quadro; se o sol mudou, os dois são refeitos em quadros seguidos
      for (let i = 0; i < 2; i++){ const k = casc[(vez + i) % 2];
        if (solMudou || Math.abs(cam.position.x - k.c.x) > k.passo * 1.2 || Math.abs(cam.position.z - k.c.z) > k.passo * 1.2 || k.sol !== solUsado.x + solUsado.y * 7){
          if (solMudou && i === 0) solUsado.copy(sol);
          k.sol = solUsado.x + solUsado.y * 7; desenha(k, cam.position, solUsado); vez++; break; } }
    },
  };
}
