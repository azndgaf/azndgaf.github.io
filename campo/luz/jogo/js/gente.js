// Gente que anda a qualquer distância (recado DZ): a caminhada de cada avatar fica assada em textura (posição e normal de cada vértice em 32 linhas por movimento) e o shader lê a linha certa por pessoa.
// Uma versão leve (~1500 triângulos) e uma mais leve (~420) com os mesmos vértices: todo mundo sai em duas chamadas de desenho, sem esqueleto no processador.
// O pé não escorrega por construção: as linhas da caminhada são espaçadas pela distância que o pé de apoio percorre, e a fase de cada pessoa vem dos metros andados.
import { THREE, U, LAMP, LEDG, FOGU, ENVU } from './shared.js?v=62';
export const NF = 32, ANDA = 0, RAPIDO = 1, PARADO = 2;
const DIR = 'assets/pessoas/';
async function abre(url){ const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); let b = await r.arrayBuffer(); const g = new Uint8Array(b, 0, 2); if (g[0] === 0x1f && g[1] === 0x8b) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const n = new DataView(b).getUint32(4, true), cab = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, n))), T = { Uint16Array, Int16Array, Uint8Array, Int8Array, Float32Array }; for (const k in cab.b){ const [o, q, t] = cab.b[k]; cab.b[k] = new T[t](b, 8 + n + o, q); } return cab; }
// a cozinha: recebe os avatares leves e devolve as tabelas prontas. Função pura, sem nada de fora, porque roda num processo à parte (Worker) para não travar a imagem
function cozinha({ levs, andar, clipes, LV, NF, PARADO }){
  const PES = [['Bip01 L Foot', 'Bip01 L Toe0'], ['Bip01 R Foot', 'Bip01 R Toe0']], A = levs.length, H = NF * 3, dPos = new Uint16Array(LV * H * A * 4), dNor = new Uint8Array(LV * H * A * 4), dUv = new Uint16Array(LV * A * 2), tabs = [];
  const f32 = new Float32Array(1), u32 = new Uint32Array(f32.buffer), meio = (v) => { f32[0] = v; const x = u32[0], s = (x >>> 16) & 32768, e = ((x >>> 23) & 255) - 112; if (e <= 0) return e < -10 ? s : s | (((x & 8388607) | 8388608) >> (14 - e)); if (e >= 31) return s | 31743; return s + (e << 10) + (((x & 8388607) + 4096) >> 13); };
  function trs(m, o, p, q, s){ const x = q[0], y = q[1], z = q[2], w = q[3], xx = x * x, yy = y * y, zz = z * z, xy = x * y, xz = x * z, yz = y * z, wx = w * x, wy = w * y, wz = w * z;
    m[o] = (1 - 2 * (yy + zz)) * s[0]; m[o + 1] = 2 * (xy + wz) * s[0]; m[o + 2] = 2 * (xz - wy) * s[0]; m[o + 3] = 0; m[o + 4] = 2 * (xy - wz) * s[1]; m[o + 5] = (1 - 2 * (xx + zz)) * s[1]; m[o + 6] = 2 * (yz + wx) * s[1]; m[o + 7] = 0;
    m[o + 8] = 2 * (xz + wy) * s[2]; m[o + 9] = 2 * (yz - wx) * s[2]; m[o + 10] = (1 - 2 * (xx + yy)) * s[2]; m[o + 11] = 0; m[o + 12] = p[0]; m[o + 13] = p[1]; m[o + 14] = p[2]; m[o + 15] = 1; }
  function mul(r, ro, a, ao, b, bo){ for (let c = 0; c < 4; c++) for (let l = 0; l < 4; l++) r[ro + c * 4 + l] = a[ao + l] * b[bo + c * 4] + a[ao + 4 + l] * b[bo + c * 4 + 1] + a[ao + 8 + l] * b[bo + c * 4 + 2] + a[ao + 12 + l] * b[bo + c * 4 + 3]; }
  // ---------- pose do esqueleto num instante t (0 a 1 do ciclo): devolve a matriz de cada osso
  function pose(l, cl, t, G, loc){ const c = andar.clipes[cl], q = andar.b[cl], f = ((t % 1) + 1) % 1 * NF, k0 = Math.floor(f) % NF, k1 = (k0 + 1) % NF, u = f - Math.floor(f), Q = [0, 0, 0, 1];
    l.ossos.forEach(([nome, pai, p, r, s], i) => { const j = c.ix ? c.ix[nome] : (c.ix = Object.fromEntries(c.nomes.map((n, k) => [n, k])))[nome]; let P = p, R = r;
      if (j !== undefined){ const a = (j * NF + k0) * 4, b = (j * NF + k1) * 4; let d = 0; for (let e = 0; e < 4; e++) d += q[a + e] * q[b + e]; const sg = d < 0 ? -1 : 1; let n = 0; for (let e = 0; e < 4; e++){ Q[e] = q[a + e] * (1 - u) + q[b + e] * sg * u; n += Q[e] * Q[e]; } n = 1 / Math.sqrt(n); R = [Q[0] * n, Q[1] * n, Q[2] * n, Q[3] * n]; }
      if (c.alt && c.alt[nome]){ const a = c.alt[nome]; P = [a[0][0], a[k0][1] * (1 - u) + a[k1][1] * u, a[0][2]]; }      // só a altura da bacia sobe e desce; nada de deslocamento no chão
      trs(loc, 0, P, R, s); if (pai < 0) G.set(loc.subarray(0, 16), i * 16); else mul(G, i * 16, G, pai * 16, loc, 0); }); }
  for (let a = 0; a < A; a++){
    const l = levs[a], b = l.b, nv = l.nv, G = new Float32Array(l.ossos.length * 16), loc = new Float32Array(16), S = new Float32Array(l.juntas.length * 16), nomes = clipes[a], pes = PES.map((d) => d.map((n) => l.ossos.findIndex((o) => o[0].replace(/_/g, ' ') === n))), tb = tabs[a] = [];
    const px = new Float32Array(nv), py = new Float32Array(nv), pz = new Float32Array(nv); for (let v = 0; v < nv; v++){ px[v] = l.lo[0] + b.p[v * 3] / 65535 * (l.hi[0] - l.lo[0]); py[v] = l.lo[1] + b.p[v * 3 + 1] / 65535 * (l.hi[1] - l.lo[1]); pz[v] = l.lo[2] + b.p[v * 3 + 2] / 65535 * (l.hi[2] - l.lo[2]); dUv[(a * LV + v) * 2] = meio((b.k[v] + Math.min(.998, Math.max(.002, b.u[v * 2] / 65535))) / 3); dUv[(a * LV + v) * 2 + 1] = meio(b.u[v * 2 + 1] / 65535); }
    // quanto cada vértice acompanha o pé esquerdo (+) ou direito (-) quando ele está travado no chão: tudo na sola, nada no quadril
    const px0 = (v, c) => (c === 0 ? px : c === 1 ? py : pz)[v], lado = new Uint8Array(nv), alt = new Float32Array(nv); { pose(l, nomes[PARADO], 0, G, loc); const perna = l.juntas.map((o) => { const n = l.ossos[o][0].replace(/_/g, ' '); return /(Thigh|Calf|Foot|Toe)/.test(n) ? (/ L /.test(n) ? 1 : -1) : 0; });
      for (let v = 0; v < nv; v++){ let y = 0, s = 0, sw = 0; for (let e = 0; e < 4; e++){ const w = b.w[v * 4 + e]; if (!w) continue; const j = b.j[v * 4 + e]; mul(S, 0, G, l.juntas[j] * 16, b.inv, j * 16); y += w * (S[1] * px0(v, 0) + S[5] * px0(v, 1) + S[9] * px0(v, 2) + S[13]); s += w * perna[j]; sw += w; } y /= sw; s /= sw; let t = Math.max(0, Math.min(1, (y - .08) / .76)); t = 1 - t * t * (3 - 2 * t); lado[v] = Math.round(128 + 127 * Math.max(-1, Math.min(1, s * 1.3)) * t); alt[v] = y; } }
    // três pontos de verdade da sola de cada pé (calcanhar, planta e ponta), escolhidos na malha: 0 a 2 esquerdo, 3 a 5 direito
    const ponto = (v, o) => { let x = 0, y = 0, z = 0, sw = 0; for (let e = 0; e < 4; e++){ const w = b.w[v * 4 + e]; if (!w) continue; const j = b.j[v * 4 + e]; mul(S, 0, G, l.juntas[j] * 16, b.inv, j * 16); const X = px[v], Y = py[v], Z = pz[v]; x += w * (S[0] * X + S[4] * Y + S[8] * Z + S[12]); y += w * (S[1] * X + S[5] * Y + S[9] * Z + S[13]); z += w * (S[2] * X + S[6] * Y + S[10] * Z + S[14]); sw += w; } o[0] = x / sw; o[1] = y / sw; o[2] = z / sw; return o; };
    const sola = [], tmp = [0, 0, 0]; for (const sg of [1, -1]){ let mn = 9; const c = []; for (let v = 0; v < nv; v++) if ((lado[v] - 128) * sg > 120) mn = Math.min(mn, alt[v]); for (let v = 0; v < nv; v++) if ((lado[v] - 128) * sg > 120 && alt[v] < mn + .025) c.push([ponto(v, tmp)[2], v]); c.sort((q, w) => q[0] - w[0]); const z0 = c[0][0], z1 = c[c.length - 1][0], perto = (z) => c.reduce((q, w) => Math.abs(w[0] - z) < Math.abs(q[0] - z) ? w : q)[1]; sola.push(c[0][1], perto(z0 + (z1 - z0) * .68), c[c.length - 1][1]); }
    for (let k = 0; k < 3; k++){ const cl = nomes[k], dur = andar.clipes[cl].dur, T = new Float32Array(NF + 1); let D = 0, minY = null;
      if (k < PARADO){      // quanto o pé de apoio anda para trás em cada pedaço do ciclo: o ponto mais baixo (calcanhar ou ponta, esquerdo ou direito) é o que está no chão
        const M = 96, Y = [], Z = []; for (let m = 0; m < M; m++){ pose(l, cl, m / M, G, loc); for (const v of sola){ ponto(v, tmp); (Y[m] ||= []).push(tmp[1]); (Z[m] ||= []).push(tmp[2]); } }
        const mn = [0, 1, 2, 3, 4, 5].map((c) => Math.min(...Y.map((y) => y[c]))), ac = [0], qual = []; for (let m = 0; m < M; m++){ const n = (m + 1) % M; let best = 0, bh = 1e9; for (let c = 0; c < 6; c++){ const h = (Y[m][c] + Y[n][c]) / 2 - mn[c]; if (h < bh){ bh = h; best = c; } } qual.push(best); ac.push(ac[m] + Math.max(1e-5, Z[m][best] - Z[n][best])); }
        D = ac[M]; minY = mn; let ini = 0; for (let m = 0; m < M; m++) if (qual[m] < 3 && qual[(m + M - 1) % M] >= 3){ ini = m; break; }      // o ciclo começa quando o pé esquerdo pisa: trocar de caminhada não troca de perna
        for (let r = 0; r <= NF; r++){ let alvo = ac[ini] + D * r / NF, volta = 0; if (alvo >= D){ alvo -= D; volta = 1; } let m = 0; while (m < M - 1 && ac[m + 1] <= alvo) m++; T[r] = (m + (alvo - ac[m]) / (ac[m + 1] - ac[m])) / M + volta; } }
      else for (let r = 0; r <= NF; r++) T[r] = r / NF;
      // onde estão os pontos da sola de cada pé em cada linha, e qual ponto de cada pé está no chão (0 a 2 esquerdo, 3 a 5 direito; -1 = pé no ar ou pessoa parada). No instante em que os dois pés tocam o chão, os dois valem
      const C = new Float32Array(NF * 12), ap = new Int8Array(NF * 2).fill(-1); for (let r = 0; r < NF; r++){ pose(l, cl, T[r], G, loc); const bh = [.022, .022]; sola.forEach((v, c) => { ponto(v, tmp); C[r * 12 + c * 2] = tmp[0]; C[r * 12 + c * 2 + 1] = tmp[2]; if (minY){ const h = tmp[1] - minY[c], s = c < 3 ? 0 : 1; if (h < bh[s]){ bh[s] = h; ap[r * 2 + s] = c; } } }); }
      tb.push({ clipe: cl, dur, D, T, v: D / dur, C, ap });
      for (let r = 0; r < NF; r++){ pose(l, cl, T[r], G, loc); l.juntas.forEach((o, j) => mul(S, j * 16, G, o * 16, b.inv, j * 16)); const lin = (a * H + k * NF + r) * LV * 4;
        for (let v = 0; v < nv; v++){ let x = 0, y = 0, z = 0, nx = 0, ny = 0, nz = 0, sw = 0; const X = px[v], Y = py[v], Z = pz[v], n0 = b.n[v * 3], n1 = b.n[v * 3 + 1], n2 = b.n[v * 3 + 2];
          for (let e = 0; e < 4; e++){ const w = b.w[v * 4 + e]; if (!w) continue; const m = b.j[v * 4 + e] * 16; sw += w; x += w * (S[m] * X + S[m + 4] * Y + S[m + 8] * Z + S[m + 12]); y += w * (S[m + 1] * X + S[m + 5] * Y + S[m + 9] * Z + S[m + 13]); z += w * (S[m + 2] * X + S[m + 6] * Y + S[m + 10] * Z + S[m + 14]); nx += w * (S[m] * n0 + S[m + 4] * n1 + S[m + 8] * n2); ny += w * (S[m + 1] * n0 + S[m + 5] * n1 + S[m + 9] * n2); nz += w * (S[m + 2] * n0 + S[m + 6] * n1 + S[m + 10] * n2); }
          const o = lin + v * 4, i = 1 / sw, nl = 127 / (Math.hypot(nx, ny, nz) || 1); dPos[o] = meio(x * i); dPos[o + 1] = meio(y * i); dPos[o + 2] = meio(z * i); dNor[o] = nx * nl + 128; dNor[o + 1] = ny * nl + 128; dNor[o + 2] = nz * nl + 128; dNor[o + 3] = lado[v]; }
      } } }
  return { dPos, dNor, dUv, tabs };
}
const noWorker = (d) => new Promise((ok) => { try { const url = URL.createObjectURL(new Blob([`onmessage = (e) => { const r = (${cozinha.toString()})(e.data); postMessage(r, [r.dPos.buffer, r.dNor.buffer, r.dUv.buffer]); }`], { type: 'text/javascript' })), w = new Worker(url), fim = (r) => { w.terminate(); URL.revokeObjectURL(url); ok(r); }; w.onmessage = (e) => fim(e.data); w.onerror = (e) => { console.warn('Processo à parte falhou, monto aqui mesmo:', e.message); fim(cozinha(d)); }; w.postMessage(d); } catch (e) { ok(cozinha(d)); } });

export async function fazGente(scene, AVATARS, CLIPS, NMAX){
  const A = AVATARS.length;
  const [andar, levs, ims] = await Promise.all([abre(DIR + 'andar.lev'), Promise.all(AVATARS.map((x) => abre(DIR + x.nome + '.lev'))), Promise.all(AVATARS.map((x) => new Promise((ok, no) => { const im = new Image(); im.onload = () => ok(im); im.onerror = () => no(new Error('textura ' + x.nome)); im.src = DIR + x.nome + '_lev.webp'; })))]);
  const LV = Math.max(...levs.map((l) => l.nv)), H = NF * 3, N0 = Math.max(...levs.map((l) => l.b.i0.length)), N1 = Math.max(...levs.map((l) => l.b.i1.length)), W = 256;
  const dPos = new Uint16Array(LV * H * A * 4), dNor = new Uint8Array(LV * H * A * 4), dUv = new Uint16Array(LV * A * 2), h0 = Math.ceil(N0 / W), h1 = Math.ceil(N1 / W), dI0 = new Uint16Array(W * h0 * A), dI1 = new Uint16Array(W * h1 * A), tabs = [];
  for (let a = 0; a < A; a++){ dI0.set(levs[a].b.i0, a * W * h0); dI1.set(levs[a].b.i1, a * W * h1); }
  // três processos em paralelo, cada um com uma parte dos avatares
  const P = Math.min(3, A), partes = await Promise.all([...Array(P).keys()].map(async (k) => { const de = Math.floor(A * k / P), ate = Math.floor(A * (k + 1) / P); return { de, r: await noWorker({ levs: levs.slice(de, ate), andar, clipes: AVATARS.slice(de, ate).map((x) => CLIPS[x.sexo]), LV, NF, PARADO }) }; }));
  for (const { de, r } of partes){ dPos.set(r.dPos, de * LV * H * 4); dNor.set(r.dNor, de * LV * H * 4); dUv.set(r.dUv, de * LV * 2); tabs.push(...r.tabs); }
  const tela = document.createElement('canvas'); tela.width = 768; tela.height = 256 * A; const tx = tela.getContext('2d', { willReadFrequently: true }); ims.forEach((im, a) => tx.drawImage(im, 0, a * 256)); const dCor = new Uint8Array(tx.getImageData(0, 0, 768, 256 * A).data.buffer);
  const vet = (d, w, h, f, t, o = {}) => { const x = new THREE.DataArrayTexture(d, w, h, A); x.format = f; x.type = t; x.minFilter = x.magFilter = THREE.NearestFilter; x.generateMipmaps = false; x.unpackAlignment = 1; Object.assign(x, o); x.needsUpdate = true; return x; };
  const inteiro = { internalFormat: 'R16UI' }, tI0 = vet(dI0, W, h0, THREE.RedIntegerFormat, THREE.UnsignedShortType, inteiro), tI1 = vet(dI1, W, h1, THREE.RedIntegerFormat, THREE.UnsignedShortType, inteiro);
  const comum = { tPos: { value: vet(dPos, LV, H, THREE.RGBAFormat, THREE.HalfFloatType) }, tNor: { value: vet(dNor, LV, H, THREE.RGBAFormat, THREE.UnsignedByteType) }, tUv: { value: vet(dUv, LV, 1, THREE.RGFormat, THREE.HalfFloatType) },
    tCor: { value: vet(dCor, 768, 256, THREE.RGBAFormat, THREE.UnsignedByteType, { colorSpace: THREE.SRGBColorSpace, minFilter: THREE.LinearMipmapLinearFilter, magFilter: THREE.LinearFilter, generateMipmaps: true, anisotropy: 4 }) }, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, ...ENVU() };
  const VERT = `precision highp sampler2DArray; precision highp usampler2DArray;
    uniform sampler2DArray tPos, tNor, tUv; uniform usampler2DArray tInd; attribute vec4 iOnde, iPose; attribute vec4 iMais, iQueda, iPe; varying vec3 vUv; varying vec3 vL; varying float vF, vE;
    ` + LAMP + LEDG + FOGU + `
    void linha(int v, int a, float base, float f, out vec3 p, out vec3 n){ float r = f*${NF}.; int r0 = int(floor(r)), l0 = int(base)*${NF}; ivec3 A = ivec3(v, l0 + r0%${NF}, a), B = ivec3(v, l0 + (r0 + 1)%${NF}, a); float u = fract(r);
      p = mix(texelFetch(tPos, A, 0).xyz, texelFetch(tPos, B, 0).xyz, u); n = mix(texelFetch(tNor, A, 0).xyz, texelFetch(tNor, B, 0).xyz, u)*2. - 1.; }
    void main(){ int a = int(iMais.y + .5), v = int(texelFetch(tInd, ivec3(gl_VertexID%${W}, gl_VertexID/${W}, a), 0).r); vec3 p, n; linha(v, a, iPose.x, iPose.y, p, n);
      if(iMais.x > .004){ vec3 p2, n2; linha(v, a, iPose.z, iPose.w, p2, n2); p = mix(p, p2, iMais.x); n = mix(n, n2, iMais.x); }
      p *= iMais.z; float ang = iOnde.w; float ld = texelFetch(tNor, ivec3(v, 0, a), 0).a*2.0079 - 1.0079; p.xz += ld > 0. ? (iPe.xy + iQueda.z*vec2(p.z, -p.x))*ld : -(iPe.zw + iQueda.w*vec2(p.z, -p.x))*ld;      // o pé de apoio fica travado no chão
      if(iQueda.x > 0.){ float g = iQueda.x*1.5708, c = cos(g), s = sin(g); p.yz = vec2(c*p.y - s*p.z, s*p.y + c*p.z); n.yz = vec2(c*n.y - s*n.z, s*n.y + c*n.z); p.y += .14*iQueda.x; ang = iQueda.y; }
      float cy = cos(ang), sy = sin(ang); p.xz = vec2(cy*p.x + sy*p.z, -sy*p.x + cy*p.z); n.xz = vec2(cy*n.x + sy*n.z, -sy*n.x + cy*n.z);
      vec3 w = iOnde.xyz + p; n = normalize(n); vUv = vec3(texelFetch(tUv, ivec3(v, 0, a), 0).xy, float(a)); vE = iMais.w;
      float sh = uDay > .01 ? sunShadow(iOnde.xyz + vec3(0., 1.1, 0.)) : 1.;
      vL = lampLight(w, n)*.44 + vitrineLight(w, n) + parkLight(w)*.5 + ledLight(w, n) + sunLight(n)*sh*uDay + ambiente(w, n)*mix(.5, 1.05, uDay) + vec3(.05, .047, .055)*(1. - uDay);
      vF = fogAmt(length(cameraPosition - w)); gl_Position = projectionMatrix*viewMatrix*vec4(w, 1.); }`;
  const FRAG = `precision highp sampler2DArray; uniform sampler2DArray tCor; uniform vec3 uFogColor; varying vec3 vUv; varying vec3 vL; varying float vF, vE;
    void main(){ float q = fract(52.9829189*fract(dot(floor(gl_FragCoord.xy), vec2(.06711056, .00583715)))); if(vE > 0. ? q < vE : (vE < 0. && q >= -vE)) discard;
      vec4 t = texture(tCor, vUv); if(vUv.x > .6667 && t.a < .4) discard; gl_FragColor = vec4(mix(t.rgb*vL, uFogColor, vF), 1.); }`;
  const cria = (tInd, nVert) => { const g = new THREE.InstancedBufferGeometry(), at = {}; g.setAttribute('position', new THREE.BufferAttribute(new Uint8Array(nVert * 3), 3)); for (const k of ['iOnde', 'iPose', 'iMais', 'iQueda', 'iPe']) g.setAttribute(k, at[k] = new THREE.InstancedBufferAttribute(new Float32Array(NMAX * 4), 4).setUsage(THREE.DynamicDrawUsage)); g.instanceCount = 0;
    const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: { ...comum, tInd: { value: tInd } }, vertexShader: VERT, fragmentShader: FRAG, side: THREE.DoubleSide })); m.userData.matSombra = new THREE.ShaderMaterial({ uniforms: { ...comum, tInd: { value: tInd } }, vertexShader: VERT.replace(/float sh = [\s\S]*?vF = [^;]*; gl_Position/, 'vL = vec3(0.); vF = 0.; gl_Position'), fragmentShader: 'void main(){ gl_FragColor = vec4(1.); }', side: THREE.DoubleSide, colorWrite: false }); m.frustumCulled = false; m.userData.part = 'pedestres'; m.visible = false; scene.add(m); return { m, g, at, n: 0, nr: 0 }; };
  const niveis = [cria(tI0, N0), cria(tI1, N1)];
  const poe = (L, x, y, z, ang, e, a, sc, fade, cai, caiYaw, pe, gi) => { const k = L.n++; if (k >= NMAX) return; const o = k * 4, { iOnde, iPose, iMais, iQueda, iPe } = L.at; iOnde.array[o] = x; iOnde.array[o + 1] = y; iOnde.array[o + 2] = z; iOnde.array[o + 3] = ang; iPose.array[o] = e.a; iPose.array[o + 1] = e.fa; iPose.array[o + 2] = e.b; iPose.array[o + 3] = e.fb; iMais.array[o] = e.w; iMais.array[o + 1] = a; iMais.array[o + 2] = sc; iMais.array[o + 3] = fade; iQueda.array[o] = cai; iQueda.array[o + 1] = caiYaw; iPe.array[o] = pe[0]; iPe.array[o + 1] = pe[1]; iPe.array[o + 2] = pe[2]; iPe.array[o + 3] = pe[3]; iQueda.array[o + 2] = gi[0]; iQueda.array[o + 3] = gi[1]; };
  return { tabs, niveis, poe, tela, LV, tri: [N0 / 3, N1 / 3], levs,
    // instante do clipe (segundos) para a fase f: o esqueleto de perto usa exatamente a mesma pose
    instante(a, k, f){ const t = tabs[a][k], r = f * NF, i = Math.min(NF - 1, Math.floor(r)), v = t.T[i] + (t.T[i + 1] - t.T[i]) * (r - i); return (v % 1) * t.dur; },
    // posição de um vértice assado (para medir o escorregão do pé nos testes)
    vertice(a, k, f, v){ const r = f * NF, i = Math.floor(r) % NF, j = (i + 1) % NF, u = r - Math.floor(r), de = THREE.DataUtils.fromHalfFloat, o = (l) => ((a * H + k * NF + l) * LV + v) * 4; return [0, 1, 2].map((c) => de(dPos[o(i) + c]) * (1 - u) + de(dPos[o(j) + c]) * u); },
    // posição (x, z no corpo) do ponto c do pé na fase f, e qual ponto é o apoio nessa fase
    ponto(a, k, f, c, out){ const t = tabs[a][k], r = f * NF, i = Math.floor(r) % NF, j = (i + 1) % NF, u = r - Math.floor(r); out[0] = t.C[i * 12 + c * 2] * (1 - u) + t.C[j * 12 + c * 2] * u; out[1] = t.C[i * 12 + c * 2 + 1] * (1 - u) + t.C[j * 12 + c * 2 + 1] * u; }, apoio(a, k, f, s){ return tabs[a][k].ap[Math.floor(f * NF) % NF * 2 + s]; },
    lado(a, v){ return dNor[(a * H * LV + v) * 4 + 3] / 127 - 128 / 127; },
    comeca(){ for (const L of niveis) L.n = 0; },
    // fecha a lista normal e, depois, a do reflexo (todos no nível mais leve)
    fecha(){ for (const L of niveis) L.vis = L.n; }, termina(){ for (const L of niveis){ L.nr = L.n; L.g.instanceCount = L.vis; L.m.visible = L.nr > 0; for (const k in L.at) L.at[k].needsUpdate = true; } },
    reflexo(dentro){ niveis[0].g.instanceCount = dentro ? 0 : niveis[0].vis; niveis[1].g.instanceCount = dentro ? niveis[1].nr : niveis[1].vis; } };
}
