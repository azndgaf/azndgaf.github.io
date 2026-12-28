// Carregador da cidade: células de 128 m em 4 níveis, um único material (texturas em camadas), três chamadas de desenho por célula no pior caso (cor, sombra, reflexo).
// Uso no jogo:  const c = await carregaCidade(THREE, { base: 'campo/cidade/' }); cena.add(c.grupo);  e, a cada quadro, c.atualiza(camera.position)
// c.altura(x, z) devolve o chão da Augusta (pista 0, calçada +0,15) ou null fora dela.
export const NIVEIS = [55, 150, 380];            // até onde vale cada nível, em metros até a borda da célula
const N_CAM = 12;
async function tira(THREE, url, lado, flip){
  const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status);
  const bmp = await createImageBitmap(await r.blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' });
  const n = Math.round(bmp.height / lado), dados = new Uint8Array(lado * lado * 4 * n), cv = document.createElement('canvas'); cv.width = cv.height = lado; const g = cv.getContext('2d', { willReadFrequently: true });
  for (let i = 0; i < n; i++){ g.setTransform(1, 0, 0, -1, 0, lado); g.clearRect(0, 0, lado, lado); g.drawImage(bmp, 0, i * lado, lado, lado, 0, 0, lado, lado); dados.set(g.getImageData(0, 0, lado, lado).data, i * lado * lado * 4); }
  const t = new THREE.DataArrayTexture(dados, lado, lado, n); t.format = THREE.RGBAFormat; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t;
}
const VAR = 'varying vec3 vPw; varying vec3 vNw; varying vec2 vUv2; varying float vSuj; flat varying int vCam;';
const FRAG = /* glsl */`
uniform sampler2DArray tCor, tRel; uniform sampler2D tLet; uniform float uNoite, uMolhado; ${VAR}
float h1(vec2 p){ p = fract(p*vec2(123.34, 456.21)); p += dot(p, p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
vec3 sala(vec2 uv, vec3 d, float vit, out float luz){              // cômodo atrás do vidro, sem geometria
  vec2 id = floor(uv), f = fract(uv); float r = h1(id+.37), r2 = h1(id+7.1), r3 = h1(id+3.7); float prof = mix(1.15, 1.7, r2);
  vec3 inv = 1./max(abs(d), vec3(1e-4))*sign(d + vec3(1e-6)); vec3 pos = vec3(f, 0.); vec3 lim = vec3(d.x>0.?1.:0., d.y>0.?1.:0., prof);
  vec3 t = (lim - pos)*vec3(inv.x, inv.y, 1./max(d.z, 1e-3)); float k = min(t.x, min(t.y, t.z)); vec3 q = pos + d*k;
  vec3 par = mix(vec3(.62,.58,.50), mix(vec3(.50,.56,.58), vec3(.66,.52,.42), step(.6,r3)), step(.35,r));
  vec3 c = k == t.y ? (d.y>0. ? vec3(.72) : mix(vec3(.30,.20,.13), vec3(.42,.40,.37), step(.5,r2))) : par*(k == t.z ? .9 : .72);
  if(k == t.z){ vec2 p = q.xy; float m = step(.12,p.x)*step(p.x,.55)*step(p.y,.42+.25*r3); c = mix(c, vec3(.20,.14,.10)*(.6+.8*r2), m*step(.3,r)); c = mix(c, vec3(.55*r,.42*r2,.35*r3)+.08, step(.62,p.x)*step(p.x,.84)*step(.5,p.y)*step(p.y,.72)); 
    if(vit > .5){ float pr = step(.08, fract(p.y*5.)); vec2 g = floor(vec2(p.x*16., p.y*5.)); c = mix(vec3(.12), vec3(h1(g+id),h1(g+id+3.),h1(g+id+5.))*.7+.08, pr*step(.15,h1(g+9.)));} }
  c *= mix(1., .38, smoothstep(0., prof, q.z));
  float cort = step(.42, r3)*(1.-vit), ab = mix(.12,.5,r); float pano = cort*max(step(f.x,ab*.8), step(1.-ab*.8,f.x)); vec3 cp = mix(vec3(.70,.67,.60), vec3(.52,.50,.46)*(.6+r), step(.5,r2))*(.78+.22*sin(f.x*95.+r*9.));
  float pers = step(.80, r2)*(1.-vit); if(pers > .5 && f.y > .25+.5*r){ pano = 1.; cp = vec3(.66,.65,.60)*(.72+.28*step(.25,fract(f.y*26.))); }
  c = mix(c, cp, pano); luz = vit > .5 ? step(.25, h1(id+2.2)) : step(.58, h1(id+5.5)); return c;
}`;
const COR = /* glsl */`
int cam = vCam; vec3 Ng = normalize(vNw); bool vert = abs(Ng.y) < .7; vec3 Tg = vert ? normalize(vec3(Ng.z, 0., -Ng.x)) : vec3(1,0,0), Bg = vert ? vec3(0,1,0) : vec3(0,0,1);
float rug = .9, met = 0.; vec3 emi = vec3(0.); vec3 relevo = vec3(0,0,1); vec3 tinta = vColor.rgb; float dist = distance(cameraPosition, vPw);
if(cam < 12){
  vec2 u = vUv2; vec3 det = pow(texture(tCor, vec3(u, float(cam))).rgb, vec3(2.2)); vec4 rl = texture(tRel, vec3(u, float(cam)));
  if(cam >= 6 && cam <= 8){                                          // segunda amostra girada, misturada por ruído: a trinca não se repete em fila
    mat2 R = mat2(.788,.616,-.616,.788); vec2 u2 = R*u*.71+vec2(.37,.19); float q = smoothstep(.38,.62,vn(vPw.xz*.23)); if(cam == 7){ det = mix(det, pow(texture(tCor, vec3(u2, 7.)).rgb, vec3(2.2)), q); vec4 r2 = texture(tRel, vec3(u2, 7.)); rl = mix(rl, r2, q); det = mix(vec3(.052,.053,.056), det, .62); }
  } rug = clamp(rl.b*1.05, .25, 1.); relevo = rl.rgb; relevo.b = 1.; relevo.xy = relevo.xy*2.-1.;
  if(cam < 6 || cam == 10) diffuseColor.rgb = tinta*det*2.02; else { float gr = texture(tCor, vec3(u*.137+.31, float(cam))).g; diffuseColor.rgb = tinta*det*mix(.78, 1.22, gr)*(cam == 7 ? 1.05 : 1.); }
  if(cam == 5){ met = .55; rug *= .6; } if(cam == 4) rug *= .7; if(cam == 3) rug *= .55; if(cam == 2) rug *= .6;
  if(cam == 7){ float tr = vn(vPw.xz*vec2(.5,.07)+4.); diffuseColor.rgb *= .82+.3*tr; float ole = smoothstep(.72,.9,vn(vPw.xz*vec2(1.6,.5))); diffuseColor.rgb *= 1.-.35*ole; rug = mix(rug,.45,ole*.6); }
  if(cam == 6 || cam == 8){ float m = vn(vPw.xz*.8)*vn(vPw.xz*2.9+7.); diffuseColor.rgb *= .72+.75*m; float ch = smoothstep(.985,1.,h1(floor(vPw.xz*9.))); diffuseColor.rgb *= 1.-.55*ch*step(dist,30.); }
  if(vert && cam < 6){                                              // mancha de chuva: escorre de cima para baixo e junta embaixo de peitoril e platibanda
    float a = dot(vPw, Tg); float lon = vn(vec2(a*1.1, vPw.y*.10))*.50 + vn(vec2(a*3.7, vPw.y*.22+9.))*.32 + vn(vec2(a*11., vPw.y*.7+5.))*.18; float man = vn(vec2(a*.35, vPw.y*.28)+3.);
    float s = vSuj*vSuj*smoothstep(.46,.92,lon+.20*vSuj)*(.25+.95*man); float pe = smoothstep(.55,1.,vSuj)*man*.35; diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb*vec3(.30,.29,.27), clamp(s*.75+pe,0.,.75)); rug = mix(rug,.95,s);
  }
} else if(cam == 20 || cam == 21){
  vec3 V = normalize(vPw - cameraPosition), d = vec3(dot(V,Tg), dot(V,Bg), max(.02, -dot(V,Ng))); float lz; float vit = cam == 21 ? 1. : 0.; vec2 uv = vUv2; bool gc = cam == 21 && uv.y < -1.;
  if(gc){ diffuseColor.rgb = tinta*.35; rug = .08; met = .4; } else {
    vec3 c = sala(uv, d, vit, lz); float pof = mix(.75, 1., vn(vUv2*vec2(9.,5.))); diffuseColor.rgb = c*tinta*.30*pof*(1.-uNoite*.6); vec3 lq = h1(floor(uv)+1.9) > .35 ? vec3(1.,.74,.44) : vec3(.86,.94,1.);
    emi = c*(.055*(1.-uNoite)*(1.+vit) + uNoite*lz*lq*mix(1.15,1.7,vit)) ; rug = .10; met = .22*(1.-uNoite*.7); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.55,.60,.63), met); }
} else if(cam == 22){ vec4 l = texture2D(tLet, vUv2); diffuseColor.rgb = l.rgb*l.rgb*.9; emi = l.rgb*l.rgb*uNoite*1.1; rug = .45; }
else if(cam == 28){ vec4 l = texture2D(tLet, vUv2); float falha = .55+.45*vn(vPw.xy*14.+vPw.zz*11.); if(l.a*falha < .42) discard; diffuseColor.rgb = tinta; rug = .7; }
else if(cam == 23){ float f = fract(vPw.y/.085); float o = sin(f*6.2832); relevo = vec3(0., dist < 60. ? o*.75 : 0., 1.); vec3 det = pow(texture(tCor, vec3(vUv2*.8, 5.)).rgb, vec3(2.2)); diffuseColor.rgb = tinta*det*2.0*(.80+.20*o*step(dist,60.)); rug = .5; met = .3; float a = dot(vPw, Tg); float s = smoothstep(.35,.9,vSuj*vn(vec2(a*3., vPw.y*.6))+.3*vSuj*vSuj); diffuseColor.rgb *= 1.-.6*s; diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.24,.11,.05), .55*smoothstep(.62,.85,vn(vec2(a*5.,vPw.y*7.)))*smoothstep(.5,1.,vSuj)); }
else if(cam == 24){ float g = vn(vPw.xz*6.)*.6+vn(vPw.xz*23.)*.4; vec3 det = pow(texture(tCor, vec3(vPw.xz/3.2, 7.)).rgb, vec3(2.2)); diffuseColor.rgb = mix(det, tinta*.86, smoothstep(.20,.50,g+.10)); rug = .7; }
else if(cam == 25){ diffuseColor.rgb = vColor.rgb; emi = vColor.rgb*(vColor.r > .8 && vColor.b > .5 ? uNoite*9. : 1.6); }
else if(cam == 26){ diffuseColor.rgb = tinta*(.86+.14*vn(vPw.xy*30.)); rug = .85; }
else { diffuseColor.rgb = tinta*.6; rug = .95; }
if(!vert && Ng.y > .7 && uMolhado > 0. && cam < 12){ diffuseColor.rgb *= 1.-.45*uMolhado; rug = mix(rug, .12, uMolhado*(cam == 7 ? .85 : .6)); }
`;
export function materialCidade(THREE, tex){
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, metalness: 0 }); m.userData.u = { tCor: { value: tex.cor }, tRel: { value: tex.rel }, tLet: { value: tex.let }, uNoite: { value: 0 }, uMolhado: { value: 0 } };
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, m.userData.u);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nattribute float camada; attribute float sujeira; attribute vec2 uvm; uniform float uEsc; ${VAR}`)
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvPw = (modelMatrix*vec4(position,1.)).xyz; vNw = normal; vUv2 = uvm; vSuj = sujeira; vCam = int(camada+.5);')
      .replace('#include <color_vertex>', 'vColor = pow(color, vec3(2.2));');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FRAG).replace('#include <color_fragment>', COR)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = rug;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = met;')
      .replace('#include <normal_fragment_maps>', 'if(cam < 12 || cam == 23){ float kn = clamp(1.6-dist*.02,0.,1.)*(cam == 23 ? 1. : .9); vec3 nw = normalize(Tg*relevo.x*kn + Bg*relevo.y*kn + Ng); if(!vert && Ng.y < 0.) nw = Ng; normal = normalize((viewMatrix*vec4(nw,0.)).xyz); }')
      .replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance = emi;'); };
  m.customProgramCacheKey = () => 'cidade1'; return m;
}
async function lerCelula(THREE, url){
  const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status);
  let ab = await r.arrayBuffer(); if (new Uint8Array(ab, 0, 2)[0] === 0x1f) ab = await new Response(new Blob([ab]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const n = new DataView(ab).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(ab, 4, n))), a = 4 + n, g = new THREE.BufferGeometry();
  const i16 = new THREE.InterleavedBuffer(new Int16Array(ab, a, h.v * 10), 10), u8 = new THREE.InterleavedBuffer(new Uint8Array(ab, a, h.v * 20), 20), i8 = new THREE.InterleavedBuffer(new Int8Array(ab, a, h.v * 20), 20);
  // posição em passos de 5 mm: a escala vai na matriz do nó; o UV vem multiplicado por h.et
  g.setAttribute('position', new THREE.InterleavedBufferAttribute(i16, 3, 0, false)); g.setAttribute('camada', new THREE.InterleavedBufferAttribute(u8, 1, 6, false)); g.setAttribute('sujeira', new THREE.InterleavedBufferAttribute(u8, 1, 7, true));
  g.setAttribute('normal', new THREE.InterleavedBufferAttribute(i8, 3, 8, true)); const uv = new Float32Array(h.v * 2), t = new Int16Array(ab, a, h.v * 10); for (let i = 0; i < h.v; i++){ uv[i * 2] = t[i * 10 + 6] / h.et; uv[i * 2 + 1] = t[i * 10 + 7] / h.et; } g.setAttribute('uvm', new THREE.BufferAttribute(uv, 2));
  g.setAttribute('color', new THREE.InterleavedBufferAttribute(u8, 3, 16, true)); const ib = new Uint32Array(ab, a + h.v * 20, h.i); g.setIndex(new THREE.BufferAttribute(h.v < 65536 ? new Uint16Array(ib) : ib, 1));
  g.boundingBox = new THREE.Box3(new THREE.Vector3(...h.min).sub(new THREE.Vector3(...h.o)).multiplyScalar(200), new THREE.Vector3(...h.max).sub(new THREE.Vector3(...h.o)).multiplyScalar(200)); g.boundingSphere = g.boundingBox.getBoundingSphere(new THREE.Sphere()); return { g, h };
}
export async function carregaCidade(THREE, { base = './', sombra = true, simultaneos = 2 } = {}){
  const [ind, dados, cor, rel, ltb] = await Promise.all([fetch(base + 'dados/celulas/indice.json').then((r) => r.json()), fetch(base + 'dados/augusta.json').then((r) => r.json()), tira(THREE, base + 'texturas/cor.webp', 1024), tira(THREE, base + 'texturas/relevo.webp', 512), new THREE.TextureLoader().loadAsync(base + 'texturas/letreiros.webp')]);
  ltb.colorSpace = THREE.NoColorSpace; ltb.anisotropy = 8; const mat = materialCidade(THREE, { cor, rel, let: ltb }), grupo = new THREE.Group(); grupo.name = 'cidade';
  const cel = Object.entries(ind.celulas).map(([id, c]) => ({ id, ...c, malhas: [], pedido: [], atual: -1 })); let voando = 0; const fila = [];
  const roda = () => { while (voando < simultaneos && fila.length){ fila.sort((a, b) => a.c.d - b.c.d); const { c, l } = fila.shift(); voando++;
    lerCelula(THREE, `${base}dados/celulas/${c.id}-l${l}.bin`).then(({ g, h }) => { const m = new THREE.Mesh(g, mat); m.position.set(...h.o); m.scale.setScalar(1 / 200); m.updateMatrix(); m.matrixAutoUpdate = false; m.castShadow = sombra && l < 3; m.receiveShadow = true; m.visible = false; m.name = `${c.id}-l${l}`; c.malhas[l] = m; grupo.add(m); }).catch((e) => { console.error(e); c.pedido[l] = false; }).finally(() => { voando--; roda(); }); } };
  const api = { grupo, mat, dados, celulas: cel, forca: -1, pendentes: () => voando + fila.length,
    atualiza(p){ for (const c of cel){ const dx = Math.max(c.min[0] - p.x, 0, p.x - c.max[0]), dz = Math.max(c.min[2] - p.z, 0, p.z - c.max[2]), dy = Math.max(0, p.y - c.max[1]); c.d = Math.hypot(dx, dz, dy); let l = NIVEIS.findIndex((v) => c.d < v * (c.atual >= 0 && c.atual <= NIVEIS.indexOf(v) ? 1.12 : 1)); if (l < 0) l = 3; if (api.forca >= 0) l = api.forca;
        for (const k of [3, l]) if (!c.pedido[k]){ c.pedido[k] = true; fila.push({ c, l: k }); }
        let u = l; while (u < 4 && !c.malhas[u]) u++; if (u > 3){ u = l; while (u >= 0 && !c.malhas[u]) u--; } if (u >= 0 && u !== c.atual){ c.malhas.forEach((m, i) => { if (m) m.visible = i === u; }); c.atual = u; } } roda(); },
    altura(x, z){ const E = dados.eixo; if (z < 24 || z > E[E.length - 1].z) return null; let i = 0; while (i < E.length - 2 && E[i + 1].z < z) i++; const a = E[i], b = E[i + 1], L = Math.hypot(b.x - a.x, b.z - a.z), k = ((x - a.x) * (b.x - a.x) + (z - a.z) * (b.z - a.z)) / (L * L), t = ((x - a.x) * (b.z - a.z) - (z - a.z) * (b.x - a.x)) / L, s = a.s + k * (b.s - a.s), S = dados.secao; if (Math.abs(t) > 9) return null; let j = 0; while (j < S.length - 2 && S[j + 1].s < s) j++; const y = a.y + (b.y - a.y) * k; return { y: y + (-t > S[j].guia_impar || -t < S[j].guia_par ? .15 : .055 * Math.max(0, 1 - (t / 5.6) ** 2)), s, t: -t }; } };
  return api;
}
