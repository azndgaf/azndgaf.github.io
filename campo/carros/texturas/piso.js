// Asfalto das páginas de teste. Usa o material escaneado, se já estiver na pasta.
import * as THREE from 'three';
export async function pisoDeTeste(base, molhado) {
  const m = new THREE.MeshStandardMaterial({ color: molhado ? 0x202022 : 0x3a3a3c, roughness: molhado ? .32 : .92, envMapIntensity: molhado ? 1 : .8 }); const r = await fetch(base + 'indice.json').then(r => r.json()), d = r['rua/asfalto']; if (!d) return m;
  const t = (s) => { const x = new THREE.TextureLoader().load(base + 'rua/asfalto_' + s + '.webp'); x.wrapS = x.wrapT = THREE.RepeatWrapping; x.repeat.set(120 / d.metros[0], 120 / d.metros[1]); x.anisotropy = 16; if (s === 'cor') x.colorSpace = THREE.SRGBColorSpace; return x; };
  m.map = t('cor'); m.normalMap = t('normal'); m.roughnessMap = t('orm'); m.color.set(molhado ? 0x6c6c70 : 0xffffff); m.roughness = 1; if (molhado) m.normalScale.set(.4, .4);
  if (molhado) m.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
    { vec2 q=vMapUv*.09; float p=sin(q.x*3.1+sin(q.y*2.3)*1.4)*sin(q.y*3.7+sin(q.x*1.9)*1.7); float poca=smoothstep(.15,.45,p); roughnessFactor=mix(.38,.05,poca); vPoca=poca; }`).replace('#include <common>', '#include <common>\nfloat vPoca=0.;').replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal=normalize(mix(normal,normalize(vNormal),vPoca*.96));'); }; return m; }
