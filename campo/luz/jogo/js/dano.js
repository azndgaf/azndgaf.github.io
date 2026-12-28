// Dano permanente (recado EI 1). Cada pancada entra em c.golpes e nunca sai de lá. O campo de deformação é a soma de todas, com teto por zona do carro; por isso amassar de um lado nunca desamassa o outro.
// Perto, o carro batido tem lataria própria: cada pancada desloca os vértices uma vez, para sempre. Longe, os 8 amassados mais fundos vão numa textura de dados (GLSL_DANO, js/cars.js).
// golpe: { x, y, z (ponto no eixo do carro), dx, dy, dz (para onde a chapa foi empurrada), fundo (m), raio (m), s (semente do vinco), tinta (0 a 1) }
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), sm = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const TETO = { ponta: .35, porta: .18, cabine: .08 };
// quanto a chapa pode ceder neste ponto: para-choque, capô e porta-malas 35 cm; portas 18; colunas e teto 8
export function teto(x, y, info){ const p = sm(info.len * .22, info.len * .36, Math.abs(x)), alto = sm(info.alt * .62, info.alt * .74, y), b = TETO.porta + (TETO.ponta - TETO.porta) * p; return b + (TETO.cabine - b) * alto * (1 - .4 * p); }
// peso de uma pancada num ponto: 1 no centro, 0 na borda; na direção da pancada alcança 40% mais longe (a chapa de trás vai junto)
function peso(g, x, y, z){ const ax = x - g.x, ay = y - g.y, az = z - g.z, al = ax * g.dx + ay * g.dy + az * g.dz, p2 = ax * ax + ay * ay + az * az - al * al, d = Math.sqrt(p2 + al * al / 1.96) / g.raio; return d >= 1 ? 0 : 1 - sm(.12, 1, d); }
// vinco: dobras de 3 a 8 cm, em duas escalas, que só existem onde a chapa cedeu
function vinco(g, x, y, z){ const s = g.s, a = Math.sin(x * 23 + z * 17 + s) * Math.sin(y * 29 - z * 11 + s * 1.7), b = Math.sin(x * 47 - y * 41 + z * 37 + s * 2.3); return (1 - 2 * Math.abs(a)) * .7 + b * .3; }
export function campo(golpes, x, y, z, info, o){
  let ux = 0, uy = 0, uz = 0; for (const g of golpes){ if (g.fundo <= 0) continue; const w = peso(g, x, y, z); if (w <= 0) continue; const f = g.fundo * w + Math.min(.08, g.fundo * .3) * vinco(g, x, y, z) * w * (1 - w * .5); ux += g.dx * f; uy += g.dy * f - g.fundo * w * w * .1; uz += g.dz * f; }
  const n = Math.hypot(ux, uy, uz), t = teto(x, y, info); if (n > t){ const k = t / n; ux *= k; uy *= k; uz *= k; } o[0] = ux; o[1] = uy; o[2] = uz; return o; }
// lataria própria de um carro, num degrau: base = geometria do modelo (nunca muda). Guarda só o que é dela: posição, normal e classe com a tinta machucada (a parte quebrada de aCls, de 0 a 0,45)
export function casca(THREE, base, info){
  const g = new THREE.BufferGeometry(), P0 = base.attributes.position.array, N0 = base.attributes.normal.array, C0 = base.attributes.aCls.array, R = base.attributes.aRoda.array, nv = C0.length, P = new Float32Array(P0), N = new Float32Array(N0), C = new Float32Array(C0); g.setIndex(base.index);
  for (const [k, a, t] of [['position', P, 3], ['normal', N, 3], ['aCls', C, 1]]) g.setAttribute(k, new THREE.BufferAttribute(a, t).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('color', base.attributes.color); g.setAttribute('aRoda', base.attributes.aRoda);
  for (const k of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) g.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(4), 4));
  const u = [0, 0, 0], a = [0, 0, 0], b = [0, 0, 0];
  // aplica a pancada nova: mexe só nos vértices que ela alcança
  function aplica(golpes, novo){ let mexeu = 0, maior = 0; const e = .012;
    for (let i = 0; i < nv; i++){ if (R[i * 4 + 2] > 0) continue; const x = P0[i * 3], y = P0[i * 3 + 1], z = P0[i * 3 + 2]; if (Math.abs(x - novo.x) > novo.raio * 1.5 || Math.abs(z - novo.z) > novo.raio * 1.5) continue; const w = peso(novo, x, y, z); if (w <= 0) continue; mexeu++;
      if (novo.fundo > 0){ campo(golpes, x, y, z, info, u); maior = Math.max(maior, Math.hypot(u[0], u[1], u[2])); P[i * 3] = x + u[0]; P[i * 3 + 1] = y + u[1]; P[i * 3 + 2] = z + u[2];
        // normal nova: dois pontos vizinhos no plano da chapa passam pela mesma deformação
        const nx = N0[i * 3], ny = N0[i * 3 + 1], nz = N0[i * 3 + 2]; let tx, ty, tz; if (Math.abs(ny) < .9){ const l = Math.hypot(nz, nx) || 1; tx = nz / l; ty = 0; tz = -nx / l; } else { const l = Math.hypot(ny, nz) || 1; tx = 0; ty = nz / l; tz = -ny / l; } const sx = ny * tz - nz * ty, sy = nz * tx - nx * tz, sz = nx * ty - ny * tx;
        campo(golpes, x + tx * e, y + ty * e, z + tz * e, info, a); campo(golpes, x + sx * e, y + sy * e, z + sz * e, info, b);
        const ax = tx * e + a[0] - u[0], ay = ty * e + a[1] - u[1], az = tz * e + a[2] - u[2], bx = sx * e + b[0] - u[0], by = sy * e + b[1] - u[1], bz = sz * e + b[2] - u[2]; let mx = ay * bz - az * by, my = az * bx - ax * bz, mz = ax * by - ay * bx; if (mx * nx + my * ny + mz * nz < 0){ mx = -mx; my = -my; mz = -mz; } const l = Math.hypot(mx, my, mz) || 1; N[i * 3] = mx / l; N[i * 3 + 1] = my / l; N[i * 3 + 2] = mz / l; }
      const c = Math.floor(C0[i] + .5), f = Math.max((C[i] - c) / .45, Math.min(1, novo.tinta * Math.pow(w, 1.15))); C[i] = c + f * .45; }
    if (mexeu){ g.attributes.position.needsUpdate = g.attributes.normal.needsUpdate = g.attributes.aCls.needsUpdate = true; } return { mexeu, maior }; }
  return { g, aplica, feitos: 0, P, P0, C, libera(){ g.dispose(); } };
}
// os 8 amassados mais fundos de um carro, prontos para a textura de dados: 8 x (ponto e raio) e (empurrão e tinta)
export function resumo(golpes, saida, o){ saida.fill(0, o, o + 64); const m = golpes.length <= 8 ? golpes : [...golpes].sort((a, b) => b.fundo - a.fundo || b.tinta - a.tinta).slice(0, 8); m.forEach((g, k) => { const i = o + k * 8; saida[i] = g.x; saida[i + 1] = g.y; saida[i + 2] = g.z; saida[i + 3] = g.raio; saida[i + 4] = g.dx * g.fundo; saida[i + 5] = g.dy * g.fundo; saida[i + 6] = g.dz * g.fundo; saida[i + 7] = g.tinta; }); }
// anota a pancada no carro. Riscos (sem fundura) perto de outro já marcado só aumentam a tinta dele, para a lista não crescer sem necessidade
export function anota(c, g){ const L = c.golpes || (c.golpes = []); if (g.fundo <= 0){ const v = L.find((q) => Math.hypot(q.x - g.x, q.y - g.y, q.z - g.z) < .22 && q.fundo <= 0); if (v){ if (v.tinta >= g.tinta - .02) return false; g = { ...g, x: v.x, y: v.y, z: v.z }; } } L.push(g); c.danoV = (c.danoV || 0) + 1; return true; }
export const GLSL_DANO = /* glsl */`
  uniform sampler2D tDano;                    // cx: comprimento e altura do modelo
  float tetoD(vec3 p, vec2 cx){ float q = smoothstep(cx.x*.22, cx.x*.36, abs(p.x)), a = smoothstep(cx.y*.62, cx.y*.74, p.y), b = mix(.18, .35, q); return mix(b, .08, a*(1. - .4*q)); }
  vec3 danoD(vec3 p, float linha, vec2 cx, out float tinta){ vec3 u = vec3(0.); tinta = 0.; int r = int(linha - .5);
    for (int i = 0; i < 8; i++){ vec4 a = texelFetch(tDano, ivec2(i*2, r), 0); if (a.w <= 0.) break; vec4 b = texelFetch(tDano, ivec2(i*2 + 1, r), 0); float f = length(b.xyz); vec3 d = f > 1e-4 ? b.xyz/f : vec3(1., 0., 0.), e = p - a.xyz; float al = dot(e, d), q = sqrt(max(0., dot(e, e) - al*al) + al*al/1.96)/a.w; if (q >= 1.) continue; float w = 1. - smoothstep(.12, 1., q); u += b.xyz*w; tinta = max(tinta, b.w*pow(w, 1.15)); }
    float n = length(u), t = tetoD(p, cx); return n > t ? u*(t/n) : u; }`;
