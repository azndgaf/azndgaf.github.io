// Marca de pneu no asfalto, fumaça no seco e leque de água no molhado (recado DR 3): saem do escorregamento de cada roda, calculado pela física.
import { THREE, U, FOGU, groundH } from './shared.js?v=65';
const NQ = 1400, NF = 700;
export function fazMarcas(scene){
  const pos = new Float32Array(NQ * 12), cor = new Float32Array(NQ * 16), idx = new Uint32Array(NQ * 6); for (let i = 0; i < NQ; i++) idx.set([i * 4, i * 4 + 2, i * 4 + 1, i * 4 + 1, i * 4 + 2, i * 4 + 3], i * 6);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('color', new THREE.BufferAttribute(cor, 4).setUsage(THREE.DynamicDrawUsage)); g.setIndex(new THREE.BufferAttribute(idx, 1)); g.setDrawRange(0, 0);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: 0x050505, vertexColors: true, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 })); m.frustumCulled = false; m.renderOrder = 1; m.layers.set(1); scene.add(m);
  let q = 0, cheio = 0; const ult = [null, null, null, null], tEsc = [0, 0, 0, 0];      // tEsc: há quanto tempo a roda escorrega (s)
  const fp = new Float32Array(NF * 3).fill(-99), fa = new Float32Array(NF * 3), vel = new Float32Array(NF * 3), vida = new Float32Array(NF); let fi = 0, vivos = 0;       // fa: opacidade, tamanho, água
  const fg = new THREE.BufferGeometry(); fg.setAttribute('position', new THREE.BufferAttribute(fp, 3).setUsage(THREE.DynamicDrawUsage)); fg.setAttribute('aF', new THREE.BufferAttribute(fa, 3).setUsage(THREE.DynamicDrawUsage));
  const fm = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uAmb: U.amb, uDia: U.day, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uAlt: { value: 700 } },
    vertexShader: `attribute vec3 aF; uniform float uAlt; varying vec3 vF; varying float vD; void main(){ vF = aF; vec4 p = viewMatrix * vec4(position, 1.); vD = -p.z; gl_Position = projectionMatrix * p; gl_PointSize = min(260., aF.y * uAlt * projectionMatrix[1][1] / max(.3, vD)); }`,
    fragmentShader: `varying vec3 vF; varying float vD; uniform vec3 uAmb, uFogColor; uniform float uDia, uFogDensity; void main(){ vec2 c = gl_PointCoord * 2. - 1.; float r = dot(c, c); if (r > 1.) discard; float a = vF.x * pow(1. - r, 1.4); vec3 cor = mix(vec3(.62), vec3(.5, .55, .6), vF.z) * (uAmb * .9 + vec3(.10 + .75 * uDia)); cor = mix(cor, uFogColor, 1. - exp(-uFogDensity * uFogDensity * vD * vD)); gl_FragColor = vec4(cor, a); }` });
  const pts = new THREE.Points(fg, fm); pts.frustumCulled = false; pts.renderOrder = 5; pts.layers.set(1); pts.visible = false; scene.add(pts);
  const solta = (x, y, z, vx, vy, vz, op, tam, agua) => { const i = fi; fi = (fi + 1) % NF; fp.set([x, y, z], i * 3); fa.set([op, tam, agua], i * 3); vel.set([vx, vy, vz], i * 3); vida[i] = agua ? .55 : 1.5; };
  return {
    get quads(){ return cheio; }, get vivos(){ return vivos; }, limpa(){ q = 0; cheio = 0; g.setDrawRange(0, 0); },
    // rodas: [{ x, z, forca (0 a 1), dx, dz }] = ponto de contato, quanto escorrega e direção do movimento
    passo(dt, rodas, molhado, largura, altPx){
      let mudou = false; rodas.forEach((r, i) => { const u = ult[i];
        if (r.forca < .12){ ult[i] = null; tEsc[i] = Math.max(0, tEsc[i] - dt * 3); return; } tEsc[i] += dt;
        // com ABS a roda solta e aperta: a marca sai em traços de uns 35 cm e bem mais fraca (recado ED)
        const passo = r.abs ? Math.floor(Math.hypot(r.x, r.z) / .35) % 2 : 0;
        const n = Math.hypot(r.dx, r.dz) || 1, px = -r.dz / n * largura / 2, pz = r.dx / n * largura / 2, y = groundH(r.x, r.z) + .012, op = Math.min(.75, r.forca * .8) * (1 - .75 * molhado) * (r.abs ? (passo ? 0 : .4) : 1) * (.7 + .3 * Math.min(1.4, r.peso ?? 1)), novo = { x: r.x, z: r.z, a: [r.x + px, y, r.z + pz], b: [r.x - px, y, r.z - pz], op };
        if (u && Math.hypot(r.x - u.x, r.z - u.z) < .12) return;
        if (u && Math.hypot(r.x - u.x, r.z - u.z) < 2.5 && op > .03){ pos.set([...u.a, ...u.b, ...novo.a, ...novo.b], q * 12); for (let k = 0; k < 4; k++) cor.set([1, 1, 1, k < 2 ? u.op : op], q * 16 + k * 4); q = (q + 1) % NQ; cheio = Math.min(NQ, cheio + 1); mudou = true; }
        ult[i] = novo; const v = Math.hypot(r.dx, r.dz);
        if (Math.random() < dt * (molhado > .4 ? 70 : 34) * r.forca){ const ax = (Math.random() - .5), az = (Math.random() - .5); if (molhado > .4) for (let k = 0; k < 4; k++){ const s = Math.random() < .5 ? -1 : 1, ab = .8 + Math.random() * 1.9; solta(r.x - r.dz / n * s * .08, y + .04, r.z + r.dx / n * s * .08, r.dx * (.25 + Math.random() * .3) - r.dz / n * s * ab, 1.1 + Math.random() * 2.1, r.dz * (.25 + Math.random() * .3) + r.dx / n * s * ab, .5, .035 + Math.random() * .05, 1); }      // leque: gotas pequenas para os dois lados da roda; nenhuma fumaça no molhado
         else if (tEsc[i] > .25 && !r.abs) solta(r.x + ax * .2, y + .16, r.z + az * .2, r.dx * .12 + ax * .8, .5 + Math.random() * .5, r.dz * .12 + az * .8, .13 + .2 * r.forca * Math.min(1, v / 8), .7, 0); } });
      if (mudou){ g.setDrawRange(0, cheio * 6); g.attributes.position.needsUpdate = true; g.attributes.color.needsUpdate = true; }
      vivos = 0; for (let i = 0; i < NF; i++){ if (vida[i] <= 0) continue; vida[i] -= dt; if (vida[i] <= 0){ fp[i * 3 + 1] = -99; fa[i * 3] = 0; continue; } vivos++; const w = fa[i * 3 + 2]; vel[i * 3 + 1] += (w ? -7 : -.1) * dt; for (let k = 0; k < 3; k++) fp[i * 3 + k] += vel[i * 3 + k] * dt; vel[i * 3] *= 1 - dt * 1.2; vel[i * 3 + 2] *= 1 - dt * 1.2; fa[i * 3] *= 1 - dt * (w ? 2.4 : 1.7); fa[i * 3 + 1] += dt * (w ? 0 : 1.5); }
      pts.visible = vivos > 0; fm.uniforms.uAlt.value = altPx / 2; if (vivos){ fg.attributes.position.needsUpdate = true; fg.attributes.aF.needsUpdate = true; }
    } };
}
