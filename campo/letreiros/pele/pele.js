// Pele, cabelo em cartões e pano molhado para as pessoas do jogo. Veste POR CIMA do material da Gente (personagem/jogo.js) e do lit() do jogo.
//   vestePeleJogo(THREE, malhaDaCabeca, { mapa: textura, chuva, suor, tempo })      chame depois de lit(); serve também fora do jogo
//   vesteCabelo(THREE, malhaDoCabelo, { chuva })
// mapa: _pele.webp de ferramentas/assa_pele.py (R espessura, G oleosidade, B oclusão). Uma textura a mais. Sem mapa, usa valores médios.
import { AGUA } from '../../carros/texturas/agua.js';
import { SEGURO, limpaShader } from '../../carros/texturas/limpo.js';
const GOTAS = AGUA.slice(AGUA.indexOf('float agH(')).replace(/\buChuva\b/g, 'agChuva').replace(/\buTempo\b/g, 'pelT');

const PARS = SEGURO + /* glsl */`
uniform sampler2D tPele; uniform float pelTem, pelSuor, pelT, pelLiga, pelFundo; varying vec3 vPl, vPn;
float agChuva = 0.; ${GOTAS}
// o que a pele guarda deste ponto: espessura em mm, oleosidade, oclusão, umidade, normal macia (tela)
float pEsp = 40., pOle = .3, pOcl = 1., pUmi = 0., pGota = 0., pFina = 0.; vec3 pNs = vec3(0., 0., 1.);
// quanto da luz que bate de lado ainda sai: vermelho anda perto de 3 mm por dentro, verde 1, azul meio
vec3 peEspalha(vec3 nd){ vec3 w = vec3(.30, .13, .08)*pelFundo; return pOk(clamp((nd + w)/(1. + w), 0., 1.), 1. + w); }
vec3 peAtras(float lib){ return exp(-pEsp*vec3(.34, .95, 1.5))*lib; }       // sangue e cartilagem comem o azul primeiro
vec3 peSombra(float s){ return pOk(vec3(clamp(s, 0., 1.)), vec3(.55, .95, 1.10)); }       // beira da sombra: o vermelho chega antes
`;
// luz direta do three: difuso espalhado por cor, dois brilhos, penugem e luz que atravessa
const DIRETA = /* glsl */`
void RE_Pele(const in IncidentLight L, const in vec3 gP, const in vec3 gN, const in vec3 V, const in vec3 gC, const in PhysicalMaterial material, inout ReflectedLight r){
  vec3 l = L.direction; float a = dot(gN, l), b = dot(pNs, l); vec3 dif = peEspalha(vec3(mix(a, b, .85), mix(a, b, .55), mix(a, b, .35)));
  r.directDiffuse += L.color*RECIPROCAL_PI*material.diffuseColor*(dif + peAtras(clamp(.35 - b*.65, 0., 1.))*.9);
  float nl = clamp(a, 0., 1.); if (nl > 0.){ PhysicalMaterial m2 = material; m2.roughness = clamp(material.roughness*1.12, .30, 1.); vec3 e = BRDF_GGX(l, V, gN, m2)*mix(.85, .55, pUmi); m2.roughness = clamp(material.roughness*mix(.62, .22, pUmi), .07, 1.); e += BRDF_GGX(l, V, gN, m2)*mix(.10 + .32*pOle, 1.1, pUmi); r.directSpecular += L.color*nl*e*mix(.45, 1., pOcl); }
  float f = 1. - clamp(dot(pNs, V), 0., 1.), tr = pOk(clamp(dot(-l, V), 0., 1.), 3.); r.directSpecular += L.color*pOk(f, 5.)*(.012 + .10*tr)*smoothstep(-.35, .25, b)*(1. - .8*pUmi); }
#undef RE_Direct
#define RE_Direct RE_Pele
`;
// a luz do jogo (sol com sombra, poste, vitrine, rebatida) entra pelo mesmo caminho
const JOGO = /* glsl */`{ vec3 Nm = nOk(vLN), Nd = nOk((vec4(normal, 0.)*viewMatrix).xyz, Nm), Nv = nOk(mix(Nd, Nm, .55)), Vp = nOk(cameraPosition - vLW); if (dot(Nm, Vp) < -.2) Nm = -Nm;
    shSunL = sunShadow(vLW, Nm); float sa = dot(Nd, uSunDir), sb = dot(Nm, uSunDir); vec3 sol = uSunCol*uDay, oc = pOk(vec3(pOcl), vec3(.55, .85, 1.));
    vec3 e = sol*.7*(peEspalha(vec3(mix(sa, sb, .85), mix(sa, sb, .55), mix(sa, sb, .35)))*peSombra(shSunL)*mix(vec3(1.), oc, .5) + peAtras(clamp(.35 - sb*.65, 0., 1.))*sunShadow(vLW + uSunDir*.35, uSunDir)*1.6);
    vec3 lp = lampLight(vLW, Nv), l0 = luzes(vLW, Nv, 0.); e += (lp*.44 + max(l0*.44 - lp*.44, vec3(0.))*vec3(.09, .035, .02))*mix(vec3(1.), oc, .6);
    e += (vitrineLight(vLW, Nv) + parkLight(vLW)*.5 + ledLight(vLW, Nv))*oc; vec3 am = ambiente(vLW, Nv); e += am*mix(.7, 1., uDay)*oc;
    totalEmissiveRadiance += diffuseColor.rgb*e;
    float fz = pOk(1. - clamp(abs(dot(Nm, Vp)), 0., 1.), 4.), cs = pOk(clamp(dot(-uSunDir, Vp)*-1., 0., 1.), 2.); totalEmissiveRadiance += (am*.10 + sol*.10*cs*shSunL + l0*.05)*fz*(1. - .8*pUmi)*vec3(1., .93, .86);       // penugem
}`;
const guarda = (m, ob, ck, nome, faz) => { m.onBeforeCompile = (s, r) => { ob.call(m, s, r); faz(s); limpaShader(s); }; m.customProgramCacheKey = () => nome + '|' + ck; m.needsUpdate = true; return m; };
const chaveDe = (m) => { const ck = m.customProgramCacheKey; return typeof ck === 'function' ? ck.call(m) : ''; };

export function vestePeleJogo(THREE, malha, { mapa = null, chuva = { value: 0 }, suor = { value: 0 }, tempo = { value: 0 }, liga = { value: 1 }, fundo = 1 } = {}){
  const m = malha.material, ob = m.onBeforeCompile, ck = chaveDe(m); if (m.userData._pele) return m; m.userData._pele = true; if (mapa){ mapa.flipY = false; mapa.colorSpace = THREE.NoColorSpace; mapa.anisotropy = 4; }
  const u = { tPele: { value: mapa }, pelTem: { value: mapa ? 1 : 0 }, pelSuor: suor, pelT: tempo, pelLiga: liga, pelFundo: { value: fundo } };
  return guarda(m, ob, ck, 'pele2', (s) => { Object.assign(s.uniforms, u); if (!s.uniforms.uChuva) s.uniforms.uChuva = chuva;
    const tem = /uniform float[^;]*\buChuva\b/.test(s.fragmentShader), jogo = s.fragmentShader.includes('varying vec3 vLW');
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPl, vPn;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPl = position; vPn = normal;');
    let f = s.fragmentShader; f = f.replace('void main() {', (tem ? '' : 'uniform float uChuva;\n') + '#ifndef RE_Direct\n#endif\nvoid main() {'); f = f.replace('#include <common>', '#include <common>\n' + PARS);
    // oleosidade, lábio, poro, suor e chuva, antes da aspereza virar material
    f = f.replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n/*PELE_N*/').replace('/*PELE_N*/', '');
    f = f.replace('#include <emissivemap_fragment>', `{ vec4 pm = pelTem > .5 ? texture2D(tPele, vMapUv) : vec4(1., .3, 1., 1.); { float lu = dot(diffuseColor.rgb, vec3(.2126, .7152, .0722)); diffuseColor.rgb = max(mix(vec3(lu), diffuseColor.rgb, .80), vec3(0.))*vec3(.82, .885, .92); } pEsp = pm.r*pm.r*40.; pOle = pm.g; pOcl = pm.b; pNs = nOk(vNormal)*faceDirection;
      float labio = smoothstep(.13, .24, (diffuseColor.r - diffuseColor.g*1.02)/max(diffuseColor.r, .02) - .42)*step(.25, pOcl); pOle = max(pOle, labio*.75);
      float px = length(fwidth(vPl)), mo = max(uChuva, pelSuor*pOle*1.3); float lav = 0., fil = 0.; vec4 ag = vec4(0.); agChuva = max(uChuva, 0.); if (agChuva > .01) ag = agua(vPl, nOk(vPn), px, lav, fil);
      if (pelSuor > .01){ float pr = 1. - smoothstep(.0007, .0022, px); if (pr > 0.){ vec3 g = agGota(abs(vPn.z) > abs(vPn.x) ? vPl.xy : vPl.zy, .0030, clamp(pelSuor*pOle*1.15, 0., .85), 41.); vec2 q = g.xy*.7*pr; ag.xyz += abs(vPn.z) > abs(vPn.x) ? vec3(q, 0.) : vec3(0., q.y, q.x); ag.w = max(ag.w, g.z*pr); } }
      pUmi = clamp(mo*.62 + lav*.5 + ag.w, 0., 1.); pGota = ag.w; if (ag.w > .001){ vec3 dn = (viewMatrix*vec4(nOk(vPn), 0.)).xyz; normal = nOk(normal + (normalMatrixP*ag.xyz)*.55, normal); }
      roughnessFactor = clamp(mix(roughnessFactor, roughnessFactor*.72, pOle), .16, 1.); diffuseColor.rgb *= 1. - .10*pUmi*(1. - .5*pOle); }
      #include <emissivemap_fragment>`.replace('normalMatrixP*ag.xyz', 'pNM*ag.xyz').replace('vec3 dn = (viewMatrix*vec4(nOk(vPn), 0.)).xyz; ', 'vec3 q0 = dFdx(-vViewPosition), q1 = dFdy(-vViewPosition), p0 = dFdx(vPl), p1 = dFdy(vPl); vec3 nr = nOk(cross(p0, p1)), nt = nOk(cross(q0, q1)); mat3 A = mat3(nOk(p0), nOk(cross(nr, p0)), nr), Bm = mat3(nOk(q0), nOk(cross(nt, q0)), nt); mat3 pNM = Bm*transpose(A); '));       // do repouso para a tela, pelo próprio triângulo: vale com o osso dobrado
    if (jogo){ const n = f; f = f.replace(/totalEmissiveRadiance \+= diffuseColor\.rgb \* \(lampLight\([\s\S]*?uDay\)\);/, () => JOGO); if (f === n) console.warn('pele: a luz do jogo não encaixou'); }

    // o brilho do céu também é duplo, e some nas dobras
    f = f.replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>
      #if defined(USE_ENVMAP) && defined(STANDARD)
      { vec3 r2 = getIBLRadiance(geometryViewDir, geometryNormal, clamp(material.roughness*mix(.62, .22, pUmi), .06, 1.)); radiance = mix(radiance, r2, mix(.10 + .25*pOle, .75, pUmi))*mix(.35, 1., pOcl); }
      #endif`);
    f = f.replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.specularColor = mix(vec3(.028), vec3(.024), pUmi);');
    s.fragmentShader = f.replace('#include <lights_physical_pars_fragment>', '#include <lights_physical_pars_fragment>\n/*PELE_RE*/');
    // a definição tem de vir depois de qualquer outra troca de RE_Direct
    const i = s.fragmentShader.lastIndexOf('void main() {'); s.fragmentShader = s.fragmentShader.slice(0, i).replace('/*PELE_RE*/', '') + DIRETA + s.fragmentShader.slice(i); }); }


// cabelo: dois brilhos pela direção do fio (branco na superfície, da cor do fio por dentro, deslocados em sentidos contrários), luz que atravessa a mecha, raiz escura, molhado em mecha.
// Traz a mesma conta para o sol e os postes do jogo, que antes entravam lisos. Alfa afiado para o alpha-to-coverage do MSAA.
const FIO_JOGO = /* glsl */`{ vec3 Nm = nOk(vLN), Vp = nOk(cameraPosition - vLW), Tw = nOk((vec4(gTf, 0.)*viewMatrix).xyz, vec3(0., 1., 0.)); if (dot(Nm, Vp) < 0.) Nm = -Nm; shSunL = sunShadow(vLW, Nm); vec3 c = diffuseColor.rgb, sol = uSunCol*uDay*shSunL;
    totalEmissiveRadiance += fiLuz(Tw, Nm, Vp, uSunDir, c)*sol*.7; vec3 l0 = luzes(vLW, Nm, 0.), lp = lampLight(vLW, Nm); totalEmissiveRadiance += c*(lp*.30 + l0*.08) + fiLuz(Tw, Nm, Vp, nOk(vec3(Nm.x*.35, 1., Nm.z*.35)), c)*l0*.30;
    vec3 am = ambiente(vLW, nOk(Nm + vec3(0., .25, 0.))); totalEmissiveRadiance += c*(am*mix(.7, 1., uDay)*.85*fiO + (vitrineLight(vLW, Nm) + ledLight(vLW, Nm) + parkLight(vLW)*.5)*.8); vec3 H = nOk(Vp + vec3(0., 1., 0.)); float a = dot(nOk(Tw + Nm*.12), H); totalEmissiveRadiance += am*pOk(max(0., 1. - a*a), 22.)*(.030 + .25*sqrt(max(c, vec3(0.))))*.30*fiO; }`;
const FIO_PARS = SEGURO + /* glsl */`uniform float fiMol; float fiO = 1., fiRaiz = 0., fiS = 0., fiT = 1.; varying vec3 vPl;
vec3 fiLuz(vec3 T, vec3 N, vec3 V, vec3 L, vec3 c){ vec3 H = nOk(L + V); float nl = dot(N, L), tl = dot(T, L), sL = rOk(1. - tl*tl), at = smoothstep(-.18, .40, nl); vec3 o = c*smoothstep(-.55, .95, nl)*sL*.62;       // fio de lado recebe mais que fio de ponta
  float a = dot(nOk(T + N*(.11 + fiS*.30)), H), b = dot(nOk(T - N*(.17 - fiS*.42)), H), F = .045 + .5*pOk(1. - clamp(dot(V, H), 0., 1.), 5.); float p1 = mix(70., 130., fiMol), p2 = mix(12., 30., fiMol); o += at*fiO*(pOk(max(0., 1. - a*a), p1)*F*mix(.62, 3.2, fiMol)*fiT + pOk(max(0., 1. - b*b), p2)*sqrt(max(c, vec3(0.)))*.12*fiT);
  float tr = pOk(clamp(dot(-L, V), 0., 1.), 6.); o += sqrt(max(c, vec3(0.)))*c*tr*1.1*sL; return o; }
`;
export function vesteCabelo(THREE, malha, { chuva = { value: 0 }, raiz = null, liga = { value: 1 } } = {}){
  const m = malha.material, ob = m.onBeforeCompile, ck = chaveDe(m); if (m.userData._cabelo) return m; m.userData._cabelo = true; m.alphaToCoverage = true;
  return guarda(m, ob, ck, 'fio2', (s) => { s.uniforms.fiMol = chuva; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPl;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPl = position;');
    let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + FIO_PARS);
    // raiz escura e oclusão: v perto de 0 é o couro; a mecha de dentro vê menos céu. Alfa: afia na borda, sem sumir de longe
    f = f.replace('#include <alphatest_fragment>', `#include <alphatest_fragment>
      { float u = vMapUv.x*float(textureSize(map, 0).x), fu = 1. - smoothstep(.5, 1.6, fwidth(u)/2.6), h1 = fract(sin(floor(u/2.6)*12.9898)*43758.5453), h2 = fract(sin(floor(u/17.)*78.233)*24634.6345); fiS = ((h1 - .5)*fu + (h2 - .5)*.8); fiT = mix(1., .35 + 1.3*h1, fu)*(.6 + .8*h2); diffuseColor.rgb *= (.80 + .40*mix(.5, h1, fu))*(.82 + .36*h2);       // fio a fio, e mecha a mecha
        fiRaiz = smoothstep(.0, .30, vMapUv.y); fiO = mix(.42, 1., fiRaiz); diffuseColor.rgb *= mix(.55, 1., fiRaiz)*mix(1., .62, fiMol); vec2 tx = vec2(textureSize(map, 0)); vec2 gx = dFdx(vMapUv)*tx, gy = dFdy(vMapUv)*tx; float mip = max(0., .5*log2(max(max(dot(gx, gx), dot(gy, gy)), 1e-6))); float al = diffuseColor.a*(1. + mip*.22); diffuseColor.a = clamp((al - .42)/max(fwidth(al), .06) + .5, 0., 1.); if (diffuseColor.a < .02) discard; }`);
    if (f.includes('varying vec3 vLW')){ const n = f; f = f.replace(/totalEmissiveRadiance \+= diffuseColor\.rgb \* \(lampLight\([\s\S]*?uDay\)\);/, () => FIO_JOGO); if (f === n) console.warn('cabelo: a luz do jogo não encaixou'); }
    // o mesmo fio para a luz direta do three
    const i = f.lastIndexOf('void main() {'); s.fragmentShader = f.slice(0, i) + `void RE_Fio2(const in IncidentLight L, const in vec3 gP, const in vec3 gN, const in vec3 V, const in vec3 gC, const in PhysicalMaterial material, inout ReflectedLight r){ r.directDiffuse += L.color*fiLuz(gTf, gN, V, L.direction, material.diffuseColor)*RECIPROCAL_PI; }
#undef RE_Direct
#define RE_Direct RE_Fio2
` + f.slice(i); }); }
