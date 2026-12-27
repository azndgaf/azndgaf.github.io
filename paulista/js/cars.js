// Carros de verdade no lugar dos blocos: modelos CC BY da biblioteca pedrosoandre/carros (autores em CREDITOS.md), sem emblema nem placa.
// Cada modelo vem em duas versões: "perto" (até 30 m) e "longe". Tudo desenhado por instância: 3 chamadas de desenho por modelo.
import { THREE, U, lit } from './shared.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const BASE = 'assets/carros/', PERTO2 = 30 * 30;
const CLS = { pintura: 0, luz: 1, resto: 2, vidro: 3 };

function junta(node, nomes, n){
  const gs = [];
  node.traverse((o) => { if (!o.isMesh || !nomes.includes(o.material.name)) return; const g = new THREE.BufferGeometry(); g.setIndex(new THREE.BufferAttribute(new Uint32Array(o.geometry.index.array), 1));
    for (const k of ['position', 'normal', 'color']){ const a = o.geometry.attributes[k], f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++){ f[i * 3] = a.getX(i); f[i * 3 + 1] = a.getY(i); f[i * 3 + 2] = a.getZ(i); } g.setAttribute(k, new THREE.BufferAttribute(f, 3)); }   // o arquivo vem intercalado
    g.setAttribute('aCls', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count).fill(CLS[o.material.name]), 1)); gs.push(g); });
  if (!gs.length) return null;
  const g = mergeGeometries(gs); g.setAttribute('aInst', new THREE.InstancedBufferAttribute(new Float32Array(n * 2), 2)); return g;
}

// lataria, luzes e o resto num material só: a classe de cada vértice decide verniz, metal, brilho e emissão
function matCarro(){
  const m = new THREE.MeshPhysicalMaterial({ vertexColors: true, metalness: .55, roughness: .36, clearcoat: 1, clearcoatRoughness: .05, envMapIntensity: 1.0 });
  return lit(m, (s) => {
    s.uniforms.uWetC = U.wet;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aCls; attribute vec2 aInst; varying float vCls; varying vec2 vInst; varying vec3 vLP;')
      .replace('#include <color_vertex>', `#include <color_vertex>
        vCls = aCls; vInst = aInst; vLP = position;
        if (aCls > .5) vColor = color.rgb; else vColor *= .66;  // só a lataria recebe a cor do carro
        if (aCls > 2.5) vColor = vec3(.015, .02, .024);          // vidro da versão de longe`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vCls; varying vec2 vInst; varying vec3 vLP; uniform float uWetC;')
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        float lumC = dot(vColor, vec3(.333)), satC = max(max(vColor.r, vColor.g), vColor.b) - min(min(vColor.r, vColor.g), vColor.b);
        bool cromo = vCls > 1.5 && vCls < 2.5 && lumC > .72 && satC < .08, liga = vCls > 1.5 && vCls < 2.5 && lumC > .28 && satC < .08 && !cromo;
        if (vCls > .5) roughnessFactor = cromo ? .14 : liga ? .42 : (vCls > 2.5 ? .04 : mix(.78, .5, smoothstep(.02, .3, lumC)));
        roughnessFactor *= mix(1., .6, uWetC);`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
        if (vCls < .5) metalnessFactor = mix(.0, .62, vInst.y);   // pintura sólida ou metálica
        else metalnessFactor = cromo ? .95 : liga ? .75 : (vCls > 2.5 ? .9 : .05);
        if (liga) diffuseColor.rgb *= .62;`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if (vCls < .5){                                           // flocos da tinta metálica, só de perto
          vec3 fp = floor(vLP * 1400.); vec3 fh = fract(sin(vec3(dot(fp, vec3(12.9, 78.2, 37.7)), dot(fp, vec3(39.3, 11.1, 83.2)), dot(fp, vec3(73.1, 52.2, 9.4)))) * 43758.5) - .5;
          normal = normalize(normal + fh * .09 * vInst.y * smoothstep(9., 1.5, length(vViewPosition)));
        }`)
      .replace('#include <clearcoat_normal_fragment_maps>', `#include <clearcoat_normal_fragment_maps>
        #ifdef USE_CLEARCOAT
          clearcoatNormal = normalize(clearcoatNormal + sin(vLP.yzx * 210.) * sin(vLP.zxy * 170.) * .006);   // casca de laranja leve no verniz
        #endif`)
      .replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>
        #ifdef USE_CLEARCOAT
          if (vCls > .5) material.clearcoat = 0.;
        #endif`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        if (vCls > .5 && vCls < 1.5){                              // faróis brancos na frente, lanternas vermelhas atrás, freio mais forte
          float aceso = max(uLampOn, .25);
          if (vLP.x > 0.) totalEmissiveRadiance += mix(vec3(1.), vColor, .25) * vec3(1., .96, .88) * 2.6 * aceso * smoothstep(.12, .5, lumC);
          else totalEmissiveRadiance += vec3(1., .04, .02) * (.5 * aceso + 2.4 * vInst.x) * smoothstep(.02, .2, vColor.r);
        }`);
  });
}

function matVidro(){
  const m = new THREE.MeshPhysicalMaterial({ color: 0x0a1013, metalness: 0, roughness: .03, transparent: true, opacity: .5, depthWrite: false, envMapIntensity: 1.6 });
  return lit(m, (s) => {
    s.fragmentShader = s.fragmentShader.replace('#include <dithering_fragment>', `#include <dithering_fragment>
      float frV = pow(1. - abs(dot(normalize(vViewPosition), normal)), 3.);
      gl_FragColor.a = mix(.42, .96, frV);                         // de frente deixa ver o interior; de lado vira espelho do céu`);
  });
}

export async function makeCars(scene, veh){
  const lista = await (await fetch(BASE + 'carros.json')).json(), ld = new GLTFLoader(), carros = veh.filter((v) => v.type < 3);
  const glbs = await Promise.all(lista.map((m) => ld.loadAsync(BASE + m.id + '.glb')));
  // cada carro do trânsito recebe um modelo do seu tipo (hatch, sedã, SUV); se o tipo não tiver modelo, qualquer um
  carros.forEach((c, i) => { const ops = lista.map((m, k) => k).filter((k) => lista[k].tipo === c.type), todos = ops.length ? ops : lista.map((m, k) => k); c.model = todos[(i * 7 + (i >> 2)) % todos.length]; c.len = lista[c.model].len;
    const cc = new THREE.Color(c.col), mx = Math.max(cc.r, cc.g, cc.b), mn = Math.min(cc.r, cc.g, cc.b); c.metal = (mn > .75 || (mx - mn > .35 && cc.r === mx)) ? 0 : 1; });   // branco e vermelho sólidos; o resto metálico
  const mOp = matCarro(), mVi = matVidro(), M = new THREE.Matrix4(), col = new THREE.Color();
  const modelos = lista.map((m, k) => {
    const n = Math.max(1, carros.filter((c) => c.model === k).length), raiz = glbs[k].scene, perto = raiz.getObjectByName('perto'), longe = raiz.getObjectByName('longe');
    const mk = (g, mat) => { if (!g) return null; const im = new THREE.InstancedMesh(g, mat, n); im.frustumCulled = false; im.userData.part = 'carros'; im.count = 0; im.setColorAt(0, col.set(1, 1, 1)); scene.add(im); return im; };
    const vid = mk(junta(perto, ['vidro'], n), mVi); if (vid) vid.renderOrder = 3;
    return { info: m, perto: mk(junta(perto, ['pintura', 'luz', 'resto'], n), mOp), vidro: vid, longe: mk(junta(longe, ['pintura', 'luz', 'resto', 'vidro'], n), mOp), np: 0, nl: 0 };
  });
  const tris = (im) => im ? im.geometry.index.count / 3 : 0;
  return {
    modelos: lista, total: carros.length,
    // matriz de cada carro já vem pronta de quem move o trânsito
    update(cam, matriz){
      for (const m of modelos){ m.np = 0; m.nl = 0; }
      for (const c of carros){
        const m = modelos[c.model], dx = c.x - cam.position.x, dz = c.z - cam.position.z, dy = cam.position.y, perto = dx * dx + dz * dz + dy * dy < PERTO2;
        matriz(c, M); col.setHex(c.col);
        const alvo = perto ? [m.perto, m.vidro] : [m.longe], k = perto ? m.np++ : m.nl++;
        for (const im of alvo){ if (!im) continue; im.setMatrixAt(k, M); im.setColorAt(k, col); const a = im.geometry.attributes.aInst; a.array[k * 2] = c.brake || c.v < .5 ? 1 : 0; a.array[k * 2 + 1] = c.metal; }
      }
      for (const m of modelos) for (const [im, n] of [[m.perto, m.np], [m.vidro, m.np], [m.longe, m.nl]]){ if (!im) continue; im.count = n; im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; im.geometry.attributes.aInst.needsUpdate = true; }
    },
    stats(){ let p = 0, l = 0, t = 0; for (const m of modelos){ p += m.np; l += m.nl; t += m.np * (tris(m.perto) + tris(m.vidro)) + m.nl * tris(m.longe); } return { perto: p, longe: l, tris: Math.round(t) }; },
  };
}
