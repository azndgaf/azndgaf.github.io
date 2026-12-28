// Pele, cabelo em cartões e pano molhado para as pessoas do jogo. Veste POR CIMA do material da Gente (personagem/jogo.js) e do lit() do jogo.
//   vestePeleJogo(THREE, malhaDaCabeca, { mapa: textura, chuva, suor, tempo })      chame depois de lit(); serve também fora do jogo
//   vesteCabelo(THREE, malhaDoCabelo, { chuva, perto })      perto: uniformes da sombra de perto da pessoa; com ele a luz é feita por vértice e custa uma fração. Malha chamada 'pelo' (ou pelo: true) vira cílio, sobrancelha e barba
// mapa: _pele.webp de ferramentas/assa_pele.py (R espessura, G oleosidade, B oclusão). Uma textura a mais. Sem mapa, usa valores médios.
import { AGUA } from '../../carros/texturas/agua.js';
import { SEGURO, limpaShader } from '../../carros/texturas/limpo.js';
const GOTAS = AGUA.slice(AGUA.indexOf('float agH(')).replace(/\buChuva\b/g, 'agChuva').replace(/\buTempo\b/g, 'pelT');

const PARS = SEGURO + /* glsl */`
uniform sampler2D tPele; uniform float pelTem, pelSuor, pelT, pelLiga, pelFundo; varying vec3 vPl, vPn; varying float vPalp;
float agChuva = 0.; ${GOTAS}
// o que a pele guarda deste ponto: espessura em mm, oleosidade, oclusão, umidade, normal macia (tela)
float pEsp = 40., pOle = .3, pOcl = 1., pUmi = 0., pGota = 0., pFina = 0.; vec3 pNs = vec3(0., 0., 1.);
// quanto da luz que bate de lado ainda sai: vermelho anda perto de 3 mm por dentro, verde 1, azul meio
vec3 peEspalha(vec3 nd){ vec3 w = vec3(.20, .125, .085)*pelFundo; return pOk(clamp((nd + w)/(1. + w), 0., 1.), 1. + w); }
vec3 peAtras(float lib){ return exp(-pEsp*vec3(.52, 1.0, 1.4))*lib; }       // sangue e cartilagem comem o azul primeiro
vec3 peSombra(float s){ return pOk(vec3(clamp(s, 0., 1.)), vec3(.90, .99, 1.03)); }       // beira da sombra: o vermelho chega um fio antes
float pCav = 0.;      // quanto este ponto está no fundo de um poro: o brilho quebra aí
// ladrilho de poros (poroTex): RG inclinação, B buraco, A ruído macio. 32 casas de lado. Vem filtrado por mip: longe ele se apaga sozinho
uniform sampler2D tPoro; uniform float pelPerto; varying vec2 vPq; varying vec4 vPs; varying vec3 vPa, vP0, vP1;
vec3 pePoro(vec2 q, float s, float fundo){ vec3 t = texture2D(tPoro, q/(s*32.)).xyz; return vec3((t.xy - .50196)*16.*fundo/s, t.z); }
float peN(vec2 p){ return texture2D(tPoro, p/32.).a; }
`;
// luz direta do three: difuso espalhado por cor, dois brilhos, penugem e luz que atravessa
const DIRETA = /* glsl */`
void RE_Pele(const in IncidentLight L, const in vec3 gP, const in vec3 gN, const in vec3 V, const in vec3 gC, const in PhysicalMaterial material, inout ReflectedLight r){
  vec3 l = L.direction; float a = dot(gN, l), b = dot(pNs, l); vec3 dif = peEspalha(vec3(mix(a, b, .85), mix(a, b, .55), mix(a, b, .35)));
  r.directDiffuse += L.color*RECIPROCAL_PI*material.diffuseColor*(dif + peAtras(clamp(.35 - b*.65, 0., 1.))*.9);
  float nl = clamp(a, 0., 1.); if (nl > 0.){ PhysicalMaterial m2 = material; m2.roughness = clamp(material.roughness*1.12, .30, 1.); vec3 e = BRDF_GGX(l, V, gN, m2)*mix(.85, .55, pUmi); m2.roughness = clamp(material.roughness*mix(.62, .22, pUmi), .07, 1.); e += BRDF_GGX(l, V, gN, m2)*mix(.10 + .32*pOle, 1.1, pUmi); r.directSpecular += L.color*nl*e*mix(.45, 1., pOcl)*(1. - .80*pCav); }
  float f = 1. - clamp(dot(pNs, V), 0., 1.), tr = pOk(clamp(dot(-l, V), 0., 1.), 3.); r.directSpecular += L.color*pOk(f, 5.)*(.012 + .30*tr)*smoothstep(-.35, .25, b)*(1. - .8*pUmi); }
#undef RE_Direct
#define RE_Direct RE_Pele
`;
// a luz do jogo (sol com sombra, poste, vitrine, rebatida) entra pelo mesmo caminho
const JOGO = /* glsl */`{ vec3 Nm = nOk(vLN), Nd = nOk((vec4(normal, 0.)*viewMatrix).xyz, Nm), Nv = nOk(mix(Nd, Nm, .55)), Vp = nOk(cameraPosition - vLW); if (dot(Nm, Vp) < -.2) Nm = -Nm;
    shSunL = sunShadow(vLW, Nm); float sa = dot(Nd, uSunDir), sb = dot(Nm, uSunDir); vec3 sol = uSunCol*uDay, oc = pOk(vec3(pOcl), vec3(.55, .85, 1.));
    float pelTras = vPs.y; vec3 lz0 = vP0, lz1 = vP1, lzA = vPa; if (pelPerto < .5){ pelTras = shSunL; lz0 = luzes(vLW, Nm, 0.); lz1 = lampLight(vLW, Nm) + (vitrineLight(vLW, Nm) + parkLight(vLW)*.5 + ledLight(vLW, Nm))/.44; lzA = ambiente(vLW, Nm); }
    vec3 e = sol*.7*(1. - .42*vPalp)*(peEspalha(vec3(mix(sa, sb, .85), mix(sa, sb, .55), mix(sa, sb, .35)))*peSombra(shSunL)*mix(vec3(1.), oc, .5) + peAtras(clamp(.35 - sb*.65, 0., 1.))*pelTras);
    float dy = Nv.y - Nm.y; vec3 lp = lz1*max(1. + .8*dy, 0.), l0 = lz0; e += (lp*.44 + max(l0*.44 - lp*.44, vec3(0.))*vec3(.09, .035, .02))*mix(vec3(1.), oc, .6);
    vec3 am = lzA*max(1. + .45*dy, 0.); e += am*mix(.7, 1., uDay)*oc;
    totalEmissiveRadiance += diffuseColor.rgb*e;
    float fz = pOk(1. - clamp(abs(dot(Nm, Vp)), 0., 1.), 3.2), cs = pOk(clamp(dot(-uSunDir, Vp)*.75 + .25, 0., 1.), 2.2); float fio = .35 + 1.3*peN(vPq*vec2(2600., 900.));
    totalEmissiveRadiance += (am*.09 + sol*.62*cs*smoothstep(-.30, .15, dot(uSunDir, Nm))*mix(shSunL, 1., .25) + l0*.05)*fz*fio*(1. - .8*pUmi)*vec3(1., .93, .84);       // penugem: acende com a luz ATRÁS
}`;
const guarda = (m, ob, ck, nome, faz) => { m.onBeforeCompile = (s, r) => { ob.call(m, s, r); faz(s); limpaShader(s); }; m.customProgramCacheKey = () => nome + '|' + ck; m.needsUpdate = true; return m; };
const chaveDe = (m) => { const ck = m.customProgramCacheKey; return typeof ck === 'function' ? ck.call(m) : ''; };

// pálpebra de cima: quem mexe ao piscar (_pisca) é a pele fina do olho. Vira um valor de 0 a 1 por vértice
function marcaPalpebra(THREE, g){ const a = g.attributes._pisca; if (!a || g.attributes.aPalp) return !!a; const n = a.count, v = new Float32Array(n); let m = 1e-9; for (let i = 0; i < n; i++){ v[i] = Math.hypot(a.getX(i), a.getY(i), a.getZ(i)); if (v[i] > m) m = v[i]; } for (let i = 0; i < n; i++) v[i] = Math.min(1, v[i] / m * 1.6); g.setAttribute('aPalp', new THREE.BufferAttribute(v, 1)); return true; }
// as luzes lentas do jogo, uma vez por vértice: sombra da rua (tem centímetros, a malha tem milímetros), sol por trás da orelha, céu, poste, vitrine
const PELE_V = /* glsl */`{ vec3 nF = normalize(vLN + 1e-6); vPq = vec2(atan(position.x, position.z + .085)*.095, position.y);
#ifdef PELE_JOGO
  vPs = vec4(1.); vP0 = vP1 = vPa = vec3(0.); if (pelPerto > .5){ vPs = vec4(sunShadow(vLW, nF), sunShadow(vLW + uSunDir*.35, uSunDir), 0., 0.); vP0 = luzes(vLW, nF, 0.); vP1 = lampLight(vLW, nF); vPa = ambiente(vLW, nF); vP1 += (vitrineLight(vLW, nF) + parkLight(vLW)*.5 + ledLight(vLW, nF))/.44; }
#endif
}`;
let _poro = null;
/** ladrilho de poros de 512, feito uma vez na carga e dividido por todas as peles */
export function poroTex(THREE){ if (_poro) return _poro; const S = 512, N = 32, C = S / N, D = new Uint8Array(S * S * 4), fr = (x) => x - Math.floor(x), H = new Float32Array(N * N * 4); let a = 9187; const rnd = () => { a = (a * 1664525 + 1013904223) >>> 0; return a / 4294967296; }; for (let i = 0; i < H.length; i++) H[i] = rnd(); const h = (x, y) => (((y % N + N) % N) * N + (x % N + N) % N) * 4;
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++){ const gx = (x + .5) / C, gy = (y + .5) / C, ix = Math.floor(gx), iy = Math.floor(gy), fx = gx - ix, fy = gy - iy; let ox = 0, oy = 0, oz = 0;
    for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++){ const k = h(ix + i, iy + j), rx = i + .12 + .76 * H[k] - fx, ry = (j + .12 + .76 * H[k + 1] - fy) * .82, R = .20 + .22 * H[k + 2], e = Math.exp(-1.5 * (rx * rx + ry * ry) / (R * R)) * (.45 + .55 * fr(H[k + 1] * 5.1)); ox -= e * rx * 3 / (R * R); oy -= e * ry * 3 / (R * R); oz += e; }
    const u = fx * fx * (3 - 2 * fx), v = fy * fy * (3 - 2 * fy), n = (H[h(ix, iy) + 3] * (1 - u) + H[h(ix + 1, iy) + 3] * u) * (1 - v) + (H[h(ix, iy + 1) + 3] * (1 - u) + H[h(ix + 1, iy + 1) + 3] * u) * v, o = (y * S + x) * 4, b = (q) => Math.max(0, Math.min(255, Math.round((q / 16) * 255 + 128)));
    D[o] = b(ox); D[o + 1] = b(oy); D[o + 2] = Math.min(255, oz * 255); D[o + 3] = n * 255; }
  _poro = new THREE.DataTexture(D, S, S, THREE.RGBAFormat); _poro.wrapS = _poro.wrapT = THREE.RepeatWrapping; _poro.magFilter = THREE.LinearFilter; _poro.minFilter = THREE.LinearMipmapLinearFilter; _poro.generateMipmaps = true; _poro.anisotropy = 4; _poro.needsUpdate = true; return _poro; }
export function vestePeleJogo(THREE, malha, { mapa = null, chuva = { value: 0 }, suor = { value: 0 }, tempo = { value: 0 }, liga = { value: 1 }, fundo = 1 } = {}){
  const palp = marcaPalpebra(THREE, malha.geometry), m = malha.material, ob = m.onBeforeCompile, ck = chaveDe(m); if (m.userData._pele) return m; m.userData._pele = true; if (mapa){ mapa.flipY = false; mapa.colorSpace = THREE.NoColorSpace; mapa.anisotropy = 4; }
  const u = { tPoro: { value: poroTex(THREE) }, tPele: { value: mapa }, pelTem: { value: mapa ? 1 : 0 }, pelSuor: suor, pelT: tempo, pelLiga: liga, pelFundo: { value: fundo }, pelPerto: { value: 1 } };
  // de perto a luz lenta sai por vértice; quando o rosto fica pequeno na tela, por ponto sai mais barato. A troca é por pontos por metro, com folga para não ficar indo e voltando
  { const ob0 = malha.onBeforeRender, c = new THREE.Vector3(), z = new THREE.Vector2(); malha.onBeforeRender = function (R, S, cam, ...r){ ob0 && ob0.call(this, R, S, cam, ...r); if (!cam.isPerspectiveCamera) return; const g = malha.geometry; if (!g.boundingSphere) g.computeBoundingSphere(); c.copy(g.boundingSphere.center).applyMatrix4(malha.matrixWorld); const e = cam.matrixWorld.elements, d = Math.max(.05, Math.hypot(c.x - e[12], c.y - e[13], c.z - e[14])), h = R.getRenderTarget() ? R.getRenderTarget().height : R.getDrawingBufferSize(z).y, pm = h * cam.projectionMatrix.elements[5] * .5 / d, v = u.pelPerto; v.value = pm > (v.value > .5 ? 950 : 1200) ? 1 : 0; }; }
  return guarda(m, ob, ck, palp ? 'pele4p' : 'pele4', (s) => { Object.assign(s.uniforms, u); if (!s.uniforms.uChuva) s.uniforms.uChuva = chuva;
    const tem = /uniform float[^;]*\buChuva\b/.test(s.fragmentShader), jogo = s.fragmentShader.includes('varying vec3 vLW'), i0 = s.fragmentShader.indexOf('#include <common>') + 17, i1 = s.fragmentShader.indexOf('#include <packing>'), luz = jogo ? '#define PELE_JOGO 1\n' + s.fragmentShader.slice(i0, i1).replace(/\bvarying [^;]+;/g, '').replace(/#include <[^>]+>/g, '') : '';
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPl, vPn; varying float vPalp;' + (palp ? ' attribute float aPalp;' : '')).replace('#include <begin_vertex>', '#include <begin_vertex>\nvPl = position; vPn = normal; vPalp = ' + (palp ? 'aPalp' : '0.') + ';');
    { const v = s.vertexShader, k = v.indexOf('void main() {'), j = v.lastIndexOf('}'); s.vertexShader = v.slice(0, k) + luz + '\nuniform float pelPerto; varying vec2 vPq; varying vec4 vPs; varying vec3 vPa, vP0, vP1;\n' + v.slice(k, j) + PELE_V + v.slice(j); }
    let f = s.fragmentShader; f = f.replace('void main() {', (tem ? '' : 'uniform float uChuva;\n') + '#ifndef RE_Direct\n#endif\nvoid main() {'); f = f.replace('#include <common>', '#include <common>\n' + PARS);
    // oleosidade, lábio, poro, suor e chuva, antes da aspereza virar material
    f = f.replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n/*PELE_N*/').replace('/*PELE_N*/', '');
    f = f.replace('#include <emissivemap_fragment>', `{ vec4 pm = pelTem > .5 ? texture2D(tPele, vMapUv) : vec4(1., .3, 1., 1.); { float lu = dot(diffuseColor.rgb, vec3(.2126, .7152, .0722)); diffuseColor.rgb = max(mix(vec3(lu), diffuseColor.rgb, .80), vec3(0.))*vec3(.82, .885, .92); } pEsp = pm.r*pm.r*40.; pOle = pm.g; pOcl = pm.b; pNs = nOk(vNormal)*faceDirection;
      float labio = smoothstep(.13, .24, (diffuseColor.r - diffuseColor.g*1.02)/max(diffuseColor.r, .02) - .42)*step(.25, pOcl); pOle = max(pOle, labio*.75);
      float px = length(fwidth(vPl)), mo = max(uChuva, pelSuor*pOle*1.3); float lav = 0., fil = 0.; vec4 ag = vec4(0.); agChuva = max(uChuva, 0.); if (agChuva > .01) ag = agua(vPl, nOk(vPn), px, lav, fil);
      if (pelSuor > .01){ float pr = 1. - smoothstep(.0007, .0022, px); if (pr > 0.){ vec3 g = agGota(abs(vPn.z) > abs(vPn.x) ? vPl.xy : vPl.zy, .0030, clamp(pelSuor*pOle*1.15, 0., .85), 41.); vec2 q = g.xy*.7*pr; ag.xyz += abs(vPn.z) > abs(vPn.x) ? vec3(q, 0.) : vec3(0., q.y, q.x); ag.w = max(ag.w, g.z*pr); } }
      pUmi = clamp(mo*.62 + lav*.5 + ag.w, 0., 1.); pGota = ag.w; if (ag.w > .001){ vec3 dn = (viewMatrix*vec4(nOk(vPn), 0.)).xyz; normal = nOk(normal + (normalMatrixP*ag.xyz)*.55, normal); }
      // poro, linha fina e ondinha, em metros. O que é menor que o ponto da tela vira aspereza, para não piscar
      { vec2 q = vPq; float a1 = 1. - smoothstep(.0005, .0013, px), a2 = 1. - smoothstep(.00020, .00055, px), a3 = 1. - smoothstep(.0012, .0030, px), qt = (.40 + .95*pOle)*(1. - labio)*(1. - .7*vPalp)*(.45 + .95*peN(q/.0062 + 13.))*mix(1., .35, pUmi)*smoothstep(.18, .5, pm.r + .2); vec3 g1 = pePoro(q, .00145, .000056), g2 = pePoro(q*mat2(.8, .6, -.6, .8) + .31, .00072, .000020); float n0 = peN(q/.0034)*.000085*a3*(1. - labio); vec2 gr = g1.xy*a1*qt + g2.xy*a2*(.5 + .5*qt); pCav = clamp(g1.z*a1*qt*.9 + g2.z*a2*.30, 0., 1.);
        vec3 p0 = dFdx(-vViewPosition), p1 = dFdy(-vViewPosition), k0 = cross(p1, normal), k1 = cross(normal, p0); float det = dot(p0, k0); vec2 dq0 = dFdx(q), dq1 = dFdy(q); if (abs(dq0.x) + abs(dq1.x) < .02) normal = nOk(abs(det)*normal - sign(det)*((dot(gr, dq0) + dFdx(n0))*k0 + (dot(gr, dq1) + dFdy(n0))*k1), normal);
        roughnessFactor = sqrt(roughnessFactor*roughnessFactor + .018*qt*(1. - a1) + .008*(1. - a2)); float ma = peN(q/.0085 + 3.)*.6 + peN(q/.0023 + 9.)*.4 - .5; diffuseColor.rgb *= 1. + ma*vec3(.05, .13, .12)*(1. - labio); diffuseColor.rgb *= 1. - pCav*vec3(.13, .20, .22);
        // pálpebra: fina e rosada, veia fria por baixo, prega miúda na horizontal
        if (vPalp > .01){ float vz = peN(q/.0045 + 21.), pr = 1. - abs(2.*peN(q*vec2(420., 2300.) + 5.) - 1.); diffuseColor.rgb *= mix(vec3(1.), mix(vec3(.88, .74, .74), vec3(.76, .68, .75), smoothstep(.5, .85, vz))*(.88 + .16*pr), vPalp); } }
      roughnessFactor = clamp(mix(roughnessFactor, roughnessFactor*.72, pOle), .16, 1.); diffuseColor.rgb *= 1. - .10*pUmi*(1. - .5*pOle); }
      #include <emissivemap_fragment>`.replace('normalMatrixP*ag.xyz', 'pNM*ag.xyz').replace('vec3 dn = (viewMatrix*vec4(nOk(vPn), 0.)).xyz; ', 'vec3 q0 = dFdx(-vViewPosition), q1 = dFdy(-vViewPosition), p0 = dFdx(vPl), p1 = dFdy(vPl); vec3 nr = nOk(cross(p0, p1)), nt = nOk(cross(q0, q1)); mat3 A = mat3(nOk(p0), nOk(cross(nr, p0)), nr), Bm = mat3(nOk(q0), nOk(cross(nt, q0)), nt); mat3 pNM = Bm*transpose(A); '));       // do repouso para a tela, pelo próprio triângulo: vale com o osso dobrado
    if (jogo){ const n = f; f = f.replace(/totalEmissiveRadiance \+= diffuseColor\.rgb \* \(lampLight\([\s\S]*?uDay\)\);/, () => JOGO); if (f === n) console.warn('pele: a luz do jogo não encaixou'); }

    // o brilho do céu também é duplo, e some nas dobras
    f = f.replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>
      #if defined(USE_ENVMAP) && defined(STANDARD)
      { if (pUmi > .03){ vec3 r2 = getIBLRadiance(geometryViewDir, geometryNormal, clamp(material.roughness*mix(.62, .22, pUmi), .06, 1.)); radiance = mix(radiance, r2, mix(.10 + .25*pOle, .75, pUmi)); } radiance *= mix(.35, 1., pOcl)*(1. - .55*pCav); }      // o segundo brilho do céu só existe na pele molhada
      #endif`);
    f = f.replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.specularColor = mix(vec3(.028), vec3(.024), pUmi);');
    s.fragmentShader = f.replace('#include <lights_physical_pars_fragment>', '#include <lights_physical_pars_fragment>\n/*PELE_RE*/');
    // a definição tem de vir depois de qualquer outra troca de RE_Direct
    const i = s.fragmentShader.lastIndexOf('void main() {'); s.fragmentShader = s.fragmentShader.slice(0, i).replace('/*PELE_RE*/', '') + DIRETA + (jogo ? 'float solRua(vec3 w, vec3 n){ if (pelPerto > .5) return vPs.x; return sunShadow(w, n); }\n#define sunShadow solRua\n' : '') + s.fragmentShader.slice(i); }); }


// cabelo: dois brilhos pela direção do fio (branco na superfície, da cor do fio por dentro, deslocados em sentidos contrários), luz que atravessa a mecha, raiz escura, molhado em mecha.
// Traz a mesma conta para o sol e os postes do jogo, que antes entravam lisos. Alfa afiado para o alpha-to-coverage do MSAA.
const FIO_JOGO = /* glsl */`{ vec3 Nm = nOk(vLN), Vp = nOk(cameraPosition - vLW), Tw = nOk((vec4(gTf, 0.)*viewMatrix).xyz, vec3(0., 1., 0.)); if (dot(Nm, Vp) < 0.) Nm = -Nm; shSunL = sunShadow(vLW, Nm); vec3 c = diffuseColor.rgb, sol = uSunCol*uDay*shSunL;
    totalEmissiveRadiance += fiLuz(Tw, Nm, Vp, uSunDir, c)*sol*.7; vec3 l0 = luzes(vLW, Nm, 0.), lp = lampLight(vLW, Nm); totalEmissiveRadiance += c*(lp*.30 + l0*.08) + fiLuz(Tw, Nm, Vp, nOk(vec3(Nm.x*.35, 1., Nm.z*.35)), c)*l0*.30;
    vec3 am = ambiente(vLW, nOk(Nm + vec3(0., .25, 0.))); totalEmissiveRadiance += c*(am*mix(.7, 1., uDay)*.85*fiO + (vitrineLight(vLW, Nm) + ledLight(vLW, Nm) + parkLight(vLW)*.5)*.8); vec3 H = nOk(Vp + vec3(0., 1., 0.)); float a = dot(nOk(Tw + Nm*.12), H); totalEmissiveRadiance += am*pOk(max(0., 1. - a*a), 22.)*(.030 + .25*sqrt(max(c, vec3(0.))))*.30*fiO*FI_CEU; }`;
const FIO_PARS = SEGURO + /* glsl */`uniform float fiMol; float fiO = 1., fiRaiz = 0., fiS = 0., fiT = 1.; varying vec3 vPl;
#ifdef FIO_PELO
#define FI_CEU .10
#else
#define FI_CEU 1.
#endif
vec3 fiLuz(vec3 T, vec3 N, vec3 V, vec3 L, vec3 c){
  #ifdef FIO_PELO      // cílio, sobrancelha, barba: fio grosso e escuro. A luz não atravessa e o brilho é só um risco sem cor
  { vec3 Hp = nOk(L + V); float n1 = dot(N, L), ap = dot(T, Hp); return c*smoothstep(-.30, .95, n1)*.62 + vec3(.010)*pOk(max(0., 1. - ap*ap), 60.)*smoothstep(0., .4, n1)*fiT; }
  #endif
  vec3 H = nOk(L + V); float nl = dot(N, L), tl = dot(T, L), sL = rOk(1. - tl*tl), at = smoothstep(-.18, .40, nl); vec3 o = c*smoothstep(-.55, .95, nl)*sL*.62;       // fio de lado recebe mais que fio de ponta
  float a = dot(nOk(T + N*(.11 + fiS*.30)), H), b = dot(nOk(T - N*(.17 - fiS*.42)), H), F = .045 + .5*pOk(1. - clamp(dot(V, H), 0., 1.), 5.); float p1 = mix(70., 130., fiMol), p2 = mix(12., 30., fiMol); o += at*fiO*(pOk(max(0., 1. - a*a), p1)*F*mix(.62, 3.2, fiMol)*fiT + pOk(max(0., 1. - b*b), p2)*sqrt(max(c, vec3(0.)))*.12*fiT);
  float tr = pOk(clamp(dot(-L, V), 0., 1.), 6.); o += sqrt(max(c, vec3(0.)))*c*tr*1.1*sL; return o; }
`;
// ---------- cabelo leve: a luz lenta (sol com sombra, céu, poste, vitrine) é feita por vértice; no ponto ficam só o fio, o alfa e o brilho
// perto: os uniformes da sombra de perto da pessoa (SombraPerto.u, da Gente): tPerto, uPM, uPR, uPS
const LEVE_V = /* glsl */`
uniform highp sampler2D tPerto; uniform mat4 uPM; uniform vec4 uPR;
float fiPerto(vec3 w, vec3 n){ if (uPR.z < .5) return 1.; vec3 p = (uPM*vec4(w + n*.003, 1.)).xyz; vec2 q = (p.xy/uPR.x*.5 + .5)*uPR.y; float z = -p.z, s = 0.; if (q.x < 8. || q.y < 8. || q.x > uPR.y - 8. || q.y > uPR.y - 8.) return 1.; for (int i = 0; i < 9; i++){ float d = texelFetch(tPerto, ivec2(q + (vec2(float(i%3), float(i/3)) - 1.)*5.), 0).r; s += d > 0. ? 1. - smoothstep(.0045, .013, z - d) : 1.; } return s/9.; }
varying vec4 vFs; varying vec3 vFa, vFb;`;
const LEVE_M = /* glsl */`{ vec3 nF = normalize(vLN + 1e-6); if (dot(nF, cameraPosition - vLW) < 0.) nF = -nF; vec3 a = ambiente(vLW, normalize(nF + vec3(0., .25, 0.))); a = mix(a, vec3(dot(a, vec3(.333)))*vec3(1.08, 1., .90), .75); vec3 l0 = luzes(vLW, nF, 0.);
  vFs = vec4(l0, sunShadow( vLW, nF )*fiPerto(vLW, nF)); vFa = a; vFb = a*mix(1.05, 1., uDay)*.85 + lampLight(vLW, nF)*.30 + l0*.08 + (vitrineLight(vLW, nF) + ledLight(vLW, nF) + parkLight(vLW)*.5)*.8; }`;
const LEVE_F = /* glsl */`{ vec3 Nm = normalize(vLN), Vp = normalize(cameraPosition - vLW), Tw = nOk((vec4(gTf, 0.)*viewMatrix).xyz, vec3(0., 1., 0.)); if (dot(Nm, Vp) < 0.) Nm = -Nm; shSunL = clamp(vFs.w, 0., 1.); vec3 c = diffuseColor.rgb;
  totalEmissiveRadiance += fiLuz(Tw, Nm, Vp, uSunDir, c)*uSunCol*(uDay*shSunL*.7); if (vFs.x + vFs.y + vFs.z > .004) totalEmissiveRadiance += fiLuz(Tw, Nm, Vp, normalize(vec3(Nm.x*.35, 1., Nm.z*.35)), c)*vFs.rgb*.30;
  float a = dot(normalize(Tw + Nm*.12), normalize(Vp + vec3(0., 1., 0.))); totalEmissiveRadiance += c*vFb*mix(1., fiO, .75) + mix(vFa, vec3(dot(vFa, vec3(.333)))*vec3(1.06, 1., .92), .8)*pow(max(1e-5, 1. - a*a), 22.)*(.010 + .15*sqrt(max(c, vec3(0.))))*.30*fiO*FI_CEU; }`;
/** cartões de fora primeiro: a placa recusa os de dentro antes de pintar. Vale de qualquer ângulo; faz uma vez, na carga */
export function ordenaCartoes(g, centro = [0, .02, -.07]){ if (g.userData.deFora || !g.index) return; g.userData.deFora = true; const I = g.index.array, P = g.attributes.position, n = P.count, pai = new Uint32Array(n); for (let i = 0; i < n; i++) pai[i] = i; const raiz = (a) => { while (pai[a] !== a) a = pai[a] = pai[pai[a]]; return a; };
  for (let i = 0; i < I.length; i += 3){ const a = raiz(I[i]), b = raiz(I[i + 1]); pai[b] = a; pai[raiz(I[i + 2])] = a; } const soma = new Float64Array(n), q = new Uint32Array(n); for (let i = 0; i < n; i++){ const r = raiz(i); soma[r] += Math.hypot(P.getX(i) - centro[0], P.getY(i) - centro[1], P.getZ(i) - centro[2]); q[r]++; }
  const T = I.length / 3, ch = new Float64Array(T), o = new Uint32Array(T); for (let t = 0; t < T; t++){ const r = raiz(I[t * 3]); ch[t] = -soma[r] / q[r] + r * 1e-12; o[t] = t; } o.sort((a, b) => ch[a] - ch[b] || a - b); const J = new I.constructor(I.length); for (let t = 0; t < T; t++) for (let e = 0; e < 3; e++) J[t * 3 + e] = I[o[t] * 3 + e]; g.index.array.set(J); g.index.needsUpdate = true; }
export function vesteCabelo(THREE, malha, { chuva = { value: 0 }, pelo = malha.name === 'pelo', perto = null, corte = .25 } = {}){
  const m = malha.material, ob = m.onBeforeCompile, ck = chaveDe(m); if (m.userData._cabelo) return m; m.userData._cabelo = true; m.alphaToCoverage = true; if (perto && !pelo) ordenaCartoes(malha.geometry);
  return guarda(m, ob, ck, (pelo ? 'pelo3' : 'fio3') + (perto ? 'L' + corte : ''), (s) => { s.uniforms.fiMol = chuva; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPl;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPl = position;');
    const f0 = s.fragmentShader, i0 = f0.indexOf('#include <common>') + 17, i1 = f0.indexOf('#include <packing>'), leve = perto && i1 > i0 && f0.includes('vec3 ambiente(') && f0.includes('varying vec3 vLW'), jogo = leve ? f0.slice(i0, i1).replace(/\bvarying [^;]+;/g, '').replace(/#include <[^>]+>/g, '') : '';
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + (pelo ? '#define FIO_PELO 1\n' : '') + FIO_PARS);
    // raiz escura e oclusão: v perto de 0 é o couro; a mecha de dentro vê menos céu. Alfa: afia na borda, sem sumir de longe
    f = f.replace('#include <alphatest_fragment>', `#include <alphatest_fragment>
      { float u = vMapUv.x*float(textureSize(map, 0).x), fu = 1. - smoothstep(.5, 1.6, fwidth(u)/2.6), h1 = fract(sin(floor(u/2.6)*12.9898)*43758.5453), h2 = fract(sin(floor(u/17.)*78.233)*24634.6345); fiS = ((h1 - .5)*fu + (h2 - .5)*.8); fiT = mix(1., .35 + 1.3*h1, fu)*(.6 + .8*h2); diffuseColor.rgb *= (.80 + .40*mix(.5, h1, fu))*(.82 + .36*h2);       // fio a fio, e mecha a mecha
        fiRaiz = smoothstep(.0, .30, vMapUv.y);${pelo ? ' diffuseColor.rgb *= .58;' : ''} fiO = mix(.42, 1., fiRaiz); diffuseColor.rgb *= mix(.55, 1., fiRaiz)*mix(1., .62, fiMol); vec2 tx = vec2(textureSize(map, 0)); vec2 gx = dFdx(vMapUv)*tx, gy = dFdy(vMapUv)*tx; float mip = max(0., .5*log2(max(max(dot(gx, gx), dot(gy, gy)), 1e-6))); float al = diffuseColor.a*(1. + mip*.22); diffuseColor.a = clamp((al - .42)/max(fwidth(al), .06) + .5, 0., 1.); if (diffuseColor.a < .02) discard; }`);
    if (f.includes('varying vec3 vLW')){ const n = f; f = f.replace(/totalEmissiveRadiance \+= diffuseColor\.rgb \* \(lampLight\([\s\S]*?uDay\)\);/, () => leve ? LEVE_F : FIO_JOGO); if (f === n) console.warn('cabelo: a luz do jogo não encaixou'); }
    if (leve){ Object.assign(s.uniforms, perto); const v = s.vertexShader, j = v.lastIndexOf('}'), k = v.indexOf('void main() {'); s.vertexShader = v.slice(0, k) + jogo + LEVE_V + '\n' + v.slice(k, j) + LEVE_M + v.slice(j); f = f.replace('#include <common>', '#include <common>\nvarying vec4 vFs; varying vec3 vFa, vFb;').replace('#include <lights_fragment_maps>', '').replace('if (diffuseColor.a < .02) discard;', `if (diffuseColor.a < ${corte.toFixed(2)}) discard;`); }
    if (pelo) f = f.replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.specularColor = vec3(.006); material.specularF90 = .10;');
    // o mesmo fio para a luz direta do three
    const i = f.lastIndexOf('void main() {'); s.fragmentShader = f.slice(0, i) + `void RE_Fio2(const in IncidentLight L, const in vec3 gP, const in vec3 gN, const in vec3 V, const in vec3 gC, const in PhysicalMaterial material, inout ReflectedLight r){ r.directDiffuse += L.color*fiLuz(gTf, gN, V, L.direction, material.diffuseColor)*RECIPROCAL_PI; }
#undef RE_Direct
#define RE_Direct RE_Fio2
` + f.slice(i); }); }
