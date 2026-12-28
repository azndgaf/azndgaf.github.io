// Peças montadas só para a abertura: pixo que se escreve, barreira de obra, porta da padaria, vapor, título e balas. Recebem o THREE e o shared.js do jogo.
export function criaPecas({ THREE: T, S, renderer, jogo, aqui }){
  const tl = new T.TextureLoader(), tx = (u, cor = true) => new Promise((ok) => tl.load(u, (t) => { if (cor) t.colorSpace = T.SRGBColorSpace; t.anisotropy = 16; ok(t); }, undefined, () => { console.warn('Abertura: faltou', u); ok(null); }));
  const rep = async (p, a, b) => { const [map, normalMap] = await Promise.all([tx(`${jogo}assets/tex/${p}/cor.webp`), tx(`${jogo}assets/tex/${p}/normal.jpg`, false)]); for (const t of [map, normalMap]) if (t){ t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(a, b); } return { map, normalMap }; };

  // ---------- pixo: a segunda imagem diz em que instante a tinta chega em cada ponto; `escrito` vai de 0 a 1
  async function pixo(id, w, h, afasta = -4){
    const [cor, tempo] = await Promise.all([tx(`${aqui}../pixo/${id}.webp`), tx(`${aqui}../pixo/${id}-tempo.webp`, false)]), u = { uEsc: { value: 0 }, tEsc: { value: tempo } };
    if (tempo){ tempo.generateMipmaps = false; tempo.minFilter = T.LinearFilter; tempo.anisotropy = 1; }
    const m = S.std({ map: cor, transparent: true, roughness: .42, metalness: 0, polygonOffset: true, polygonOffsetFactor: afasta, polygonOffsetUnits: afasta, depthWrite: false }), antes = m.onBeforeCompile, chave = m.customProgramCacheKey;
    m.onBeforeCompile = function (s, r){ antes.call(this, s, r); Object.assign(s.uniforms, u); s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform float uEsc; uniform sampler2D tEsc;\nvoid main() {').replace('#include <map_fragment>', '#include <map_fragment>\n  { float q = texture2D(tEsc, vMapUv).r; diffuseColor.a *= smoothstep(q - .004, q + .012, uEsc*1.02); }'); };
    m.customProgramCacheKey = function (){ return (chave ? chave.call(this) : '') + '|pixo'; };
    const q = new T.Mesh(new T.PlaneGeometry(w, h), m); q.renderOrder = 3; q.escreve = (k) => { u.uEsc.value = k; q.visible = k > 0; }; q.escreve(0); return q; }

  // ---------- barreira de concreto de obra, 3 m, perfil de verdade (0,81 m de altura)
  async function barreira(){
    const F = [[0, 0], [.61, 0], [.61, .075], [.43, .33], [.38, .81], [.23, .81], [.18, .33], [0, .075]], g = new T.ExtrudeGeometry(new T.Shape(F.map((p) => new T.Vector2(p[0] - .305, p[1]))), { depth: 3, bevelEnabled: true, bevelThickness: .012, bevelSize: .012, bevelSegments: 2, steps: 1 }); g.translate(0, 0, -1.5);
    const uv = g.attributes.uv, p = g.attributes.position, n = g.attributes.normal; for (let i = 0; i < uv.count; i++) Math.abs(n.getZ(i)) > .7 ? uv.setXY(i, p.getX(i), p.getY(i)) : uv.setXY(i, p.getZ(i), p.getY(i) + p.getX(i) * .3);
    const b = new T.Mesh(g, S.std({ ...(await rep('concreto', .7, .7)), color: '#b4b8bf', roughness: .86 })); b.castShadow = b.receiveShadow = true; return b; }

  // ---------- porta de aço: sobe de verdade, a chapa some atrás da verga (nada de esticar)
  async function porta(W, H){
    const N = 68, g = new T.PlaneGeometry(W, H, 1, N * 4), p = g.attributes.position, y0 = new Float32Array(p.count); for (let i = 0; i < p.count; i++){ y0[i] = p.getY(i) + H / 2; p.setZ(i, .011 * Math.sin(y0[i] / H * N * Math.PI * 2)); } g.computeVertexNormals(); g.boundingSphere = new T.Sphere(new T.Vector3(0, H / 2, 0), 4);
    const G = new T.Group(), f = new T.Mesh(g, S.std({ ...(await rep('porta_aco', 2.2, 1.35)), color: '#d3dae2', roughness: .5, metalness: .5 })), ba = new T.Mesh(new T.BoxGeometry(W, .09, .05), S.std({ color: '#4a4d52', roughness: .6, metalness: .6 })); f.position.z = -.035; G.add(f, ba);
    G.sobe = (a) => { for (let i = 0; i < p.count; i++) p.setY(i, Math.min(H, y0[i] + a)); p.needsUpdate = true; ba.position.set(0, a + .03, -.015); };
    // o ar quente de dentro, aceso, no vão que abre
    const c = document.createElement('canvas'); c.width = 128; c.height = 32; const x = c.getContext('2d'), gx = x.createLinearGradient(0, 0, 128, 0); for (const [p0, a0] of [[0, 0], [.1, .75], [.45, 1], [.9, .7], [1, 0]]) gx.addColorStop(p0, `rgba(255,186,108,${a0})`); x.fillStyle = gx; x.fillRect(0, 0, 128, 32); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; const q = new T.Mesh(new T.PlaneGeometry(1, 1), new T.MeshBasicMaterial({ map: t, transparent: true, opacity: .34, blending: T.AdditiveBlending, depthWrite: false })); q.position.z = -.2; q.renderOrder = 2; G.add(q); G.brilha = (a) => { q.visible = a > .02; q.scale.set(W * .98, Math.max(a, .01), 1); q.position.y = a / 2; }; G.brilha(0);
    G.sobe(0); return G; }

  // ---------- luz quente que vaza por baixo da porta e molha a calçada
  function vazaLuz(){
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'), im = x.createImageData(256, 256); for (let j = 0; j < 256; j++) for (let i = 0; i < 256; i++){ const u = i / 255 * 2 - 1, v = j / 255, w = .62 + .36 * v, a = Math.max(0, 1 - (Math.abs(u) / w) ** 4) * Math.exp(-v * 3.1) * (1 - Math.exp(-(1 - v) * 6)), k = (j * 256 + i) * 4; im.data[k] = 255 * a; im.data[k + 1] = 172 * a; im.data[k + 2] = 92 * a; im.data[k + 3] = 255; } x.putImageData(im, 0, 0);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; const m = new T.Mesh(new T.PlaneGeometry(6.4, 4.6), new T.MeshBasicMaterial({ map: t, transparent: true, blending: T.AdditiveBlending, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -8, polygonOffsetUnits: -8 })); m.rotation.x = -Math.PI / 2; m.position.z = 2.32; m.renderOrder = 4;
    const G = new T.Group(); G.position.y = -.118; G.rotation.z = -.0545; G.add(m); G.forca = (k) => { m.material.color.setScalar(k); m.visible = k > .002; }; G.forca(0); return G; }

  // ---------- vapor do café: novelos que sobem, giram e somem. A imagem morre antes da borda, para nunca aparecer o recorte do quadrado
  function vapor(n = 16){
    const L = 256, c = document.createElement('canvas'); c.width = c.height = L; const x = c.getContext('2d'); let s = 7; const R = () => (s = s * 16807 % 2147483647) / 2147483647;
    for (let i = 0; i < 90; i++){ const a = R() * 6.283, d = Math.sqrt(R()) * 62, X = 128 + Math.cos(a) * d, Y = 128 + Math.sin(a) * d, q = 12 + R() * 34, g = x.createRadialGradient(X, Y, 0, X, Y, q); g.addColorStop(0, 'rgba(255,255,255,.075)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, L, L); }
    x.globalCompositeOperation = 'destination-in'; const j = x.createRadialGradient(128, 128, 20, 128, 128, 122); j.addColorStop(0, '#000'); j.addColorStop(.55, 'rgba(0,0,0,.62)'); j.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = j; x.fillRect(0, 0, L, L);
    const t = new T.CanvasTexture(c), G = new T.Group(), P = []; for (let i = 0; i < n; i++){ const q = new T.Sprite(new T.SpriteMaterial({ map: t, color: '#ffd9ae', transparent: true, depthWrite: false, opacity: 0 })); q.renderOrder = 6; G.add(q); P.push({ q, x: (R() - .5) * 3.2, a: R(), g: R() * 6, w: (R() - .5) * .35, z: R() }); }
    G.passo = (t, k) => { for (const o of P){ const u = (t * .21 + o.a) % 1; o.q.position.set(o.x + Math.sin(u * 3 + o.g) * .14, .16 + u * 1.25, .42 + o.z * .35 + u * .55); o.q.scale.setScalar(.75 + u * 1.15); o.q.material.rotation = o.g + t * o.w; o.q.material.opacity = k * .17 * Math.sin(Math.PI * Math.min(1, u * 1.04)) ** 1.3; o.q.visible = o.q.material.opacity > .003; } }; G.passo(0, 0); return G; }

  // ---------- título: letra de concreto de 40 cm de pé no asfalto e, no lugar de cada I, uma bala
  async function titulo(){
    const H = .40, L = await (await fetch(`${aqui}letras.json`)).json(), k = H / L.cap;
    // o que o concreto e o latão refletem: postes atrás, a luz da frente, vitrine quente, o vermelho do MASP e o chão molhado
    const s = new T.Scene(), cx = (c, i, w, h, d, x, y, z) => { const m = new T.Mesh(new T.BoxGeometry(w, h, d), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(i) })); m.position.set(x, y, z); s.add(m); };
    s.background = new T.Color(0x07090c); cx('#eaf0ff', 26, 1.6, .5, 1.6, -4, 6, -7); cx('#eaf0ff', 22, 1.6, .5, 1.6, 5, 6.5, -6); cx('#f4f6ff', 118, 3, 1.8, .4, -4, 4.6, 6.5); cx('#ffb36b', 7, .5, 2.2, 2.4, 8, 1.8, 3); cx('#e0201a', 3.2, .5, 5, 2.5, -8, 2.6, -1); cx('#b7c6de', 2.6, 14, 3, .3, 0, 2.5, 9); cx('#101317', 1, 20, .2, 20, 0, -1, 0); cx('#cfd9f2', 3, .25, 3.5, .25, 3, 2, 7.5);
    const pm = new T.PMREMGenerator(renderer), e = pm.fromScene(s, .015).texture; pm.dispose();
    const concreto = new T.MeshStandardMaterial({ ...(await rep('concreto', 3.2, 3.2)), color: '#f0f2f4', roughness: .66, envMap: e, envMapIntensity: 1.95 }); concreto.normalScale.set(1.7, 1.7);
    const latao = new T.MeshStandardMaterial({ color: '#b8873a', roughness: .2, metalness: 1, envMap: e, envMapIntensity: 1.3 }), cobre = new T.MeshStandardMaterial({ color: '#a2502c', roughness: .27, metalness: 1, envMap: e, envMapIntensity: 1.2 });
    const forma = (c) => { const p = new T.ShapePath(), v = (q) => [q[0] * k, q[1] * k]; for (const [o, a] of L[c].c){ if (o === 'moveTo') p.moveTo(...v(a[0])); else if (o === 'lineTo') p.lineTo(...v(a[0])); else if (o === 'qCurveTo') for (let i = 0; i < a.length - 1; i++){ const q = a[i], n = i === a.length - 2 ? a[a.length - 1] : [(a[i][0] + a[i + 1][0]) / 2, (a[i][1] + a[i + 1][1]) / 2]; p.quadraticCurveTo(...v(q), ...v(n)); } else if (o === 'curveTo') p.bezierCurveTo(...v(a[0]), ...v(a[1]), ...v(a[2])); } return p.toShapes(false); };
    const q = H * 1.17 / 56, V = (l) => l.map(([r, y]) => new T.Vector2(r * q, y * q)), gE = new T.LatheGeometry(V([[0, 0], [5.4, 0], [5.7, .4], [5.7, 1.4], [5.2, 1.7], [4.9, 2.2], [4.9, 3], [5.65, 3.9], [5.65, 30.5], [5.05, 32.6], [4.35, 33.6], [4.3, 38.7], [3.95, 38.7]]), 64), gP = new T.LatheGeometry(V([[3.95, 38.2], [3.95, 42], [3.8, 45], [3.35, 48.5], [2.6, 51.8], [1.6, 54.6], [.7, 55.9], [0, 56]]), 64);
    const G = new T.Group(), balas = []; let x = 0; for (const c of 'CR1ME HED1ONDO'){ if (c === ' '){ x += .115; continue; } if (c === '1'){ x += .052; const b = new T.Group(); for (const [g, m] of [[gE, latao], [gP, cobre]]){ const o = new T.Mesh(g, m); o.castShadow = true; b.add(o); } b.position.x = x; x += .052; G.add(b); balas.push(b); continue; }
      const g = new T.ExtrudeGeometry(forma(c), { depth: .12, bevelEnabled: true, bevelThickness: .006, bevelSize: .005, bevelSegments: 2, curveSegments: 14 }), m = new T.Mesh(g, concreto); m.position.set(x, .005, -.06); m.rotation.y = Math.sin(x * 77) * .02; m.castShadow = m.receiveShadow = true; G.add(m); x += L[c].w * k; }
    for (const o of G.children) o.position.x -= x / 2;
    // a bala cai de meio metro acima, bate, sobe um dedo e balança até parar de pé. d: segundos desde que soltou
    G.bala = (i, d) => { const b = balas[i], q = .40; b.visible = d >= 0; if (d < 0) return; let y = 0, r = 0; if (d < q) { y = 4.905 * (q * q - d * d); r = .22 * (1 - d / q); } else { const e = d - q, v = .62, n = 2 * v / 9.81; if (e < n) y = v * e - 4.905 * e * e; r = .085 * Math.exp(-e * 3.4) * Math.sin(e * 17); } b.position.y = y + Math.abs(Math.sin(r)) * .0476; b.rotation.set(r * .55, 0, r * (i ? -1 : 1)); };
    return G; }
  return { pixo, barreira, porta, vazaLuz, vapor, titulo, tx, rep }; }
