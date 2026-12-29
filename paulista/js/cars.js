// Carros de verdade no lugar dos blocos: modelos CC BY da biblioteca pedrosoandre/carros (autores em CREDITOS.md), sem emblema nem placa.
// Cada modelo vem em duas versões: "perto" (até 20 m) e "longe". Tudo desenhado por instância: 3 chamadas de desenho por modelo.
import { fazCheio } from './cheio.js?v=72';
import { casca, resumo, campo, GLSL_DANO } from './dano.js?v=72';
import { limpaShader, refleteRua, arrumaNormais, baseParabrisa, UPEL, PELE_DEF, VERT_PARS, VERT, FRAG_PARS, FRAG_COR, FRAG_LUZ, ligaPeliculas, vestePelicula, vesteFrota } from './lataria.js?v=72';
import { classifica } from './pecas.js?v=72';
import { matrizPeca, chaveDe } from './solta.js?v=72';
import { THREE, U, lit, JAN } from './shared.js?v=72';
import { banco } from './motoristas.js?v=72';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { liberaFotos } from './assets.js?v=72';
import { abrePac } from './pac.js?v=72';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const BASE = 'assets/carros/', NIVEIS = ['perto', 'medio', 'longe', 'minimo'], DEGRAU = [26, 80, 240], FAIXA = 8, SOME = [312, 344];      // troca de degrau a 45, 120 e 350 m, ao longo de 10 m em que os dois modelos aparecem juntos, pontilhados; na ponta do trecho o carro se desfaz entre x 312 e 344
// os modelos começam a baixar assim que o código chega, antes de a cidade ser montada: são eles que faltam para dar para jogar
const ADIANTE = fetch(BASE + 'carros.json').then((r) => r.json()).then((lista) => ({ lista, brutos: lista.map((m) => fetch(BASE + m.id + '.a.pac')) }));
const CLS = { pintura: 0, luz: 1, resto: 2, vidro: 3 };
const IDADE = { 'fiat-uno': .55, 'vw-voyage': .7, 'honda-civic': .5, 'hyundai-hb20': .1, 'renault-logan': .28, 'toyota-corolla-cross': .06, 'hyundai-creta': .08, 'tor-quintal': .3, 'tor-caixote': .62, 'tor-terceirao': .38, 'druida': .3, 'racha': .22, '421': .1, 'bijuteria': .08, 'chaveco': .68, 'fiasco-um': .55, 'grisalho': .07, 'cidadao': .1, '48x': .14 };   // estimado: o quanto o modelo costuma estar gasto

// inv = o arquivo do modelo veio com a frente virada para trás: gira meia volta em torno do eixo vertical (x e z trocam de sinal), inclusive o centro de cada roda
function junta(node, nomes, n, inv){
  const gs = []; let nomesP = null;
  node.traverse((o) => { if (!o.isMesh || !nomes.includes(o.material.name)) return; const g = new THREE.BufferGeometry(); g.setIndex(new THREE.BufferAttribute(new Uint32Array(o.geometry.index.array), 1));
    for (const k of ['position', 'normal', 'color']){ const a = o.geometry.attributes[k], f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++){ f[i * 3] = a.getX(i); f[i * 3 + 1] = a.getY(i); f[i * 3 + 2] = a.getZ(i); } if (inv && k !== 'color') for (let i = 0; i < a.count; i++){ f[i * 3] = -f[i * 3]; f[i * 3 + 2] = -f[i * 3 + 2]; } g.setAttribute(k, new THREE.BufferAttribute(f, 3)); }   // o arquivo vem intercalado
    g.setAttribute('aCls', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count).fill(CLS[o.material.name]), 1));
    const rd = o.geometry.attributes._roda, fr = new Float32Array(g.attributes.position.count * 4); if (rd) for (let i = 0; i < rd.count; i++){ fr[i * 4] = rd.getX(i); fr[i * 4 + 1] = rd.getY(i); fr[i * 4 + 2] = rd.getZ(i); fr[i * 4 + 3] = rd.getW(i); if (inv){ fr[i * 4] = -fr[i * 4]; fr[i * 4 + 3] = -fr[i * 4 + 3]; } }
    g.setAttribute('aRoda', new THREE.BufferAttribute(fr, 4)); if (o.geometry.attributes.aPeca){ g.setAttribute('aPeca', o.geometry.attributes.aPeca); nomesP = o.geometry.userData.pecas; } gs.push(g); });   // aRoda: centro x, centro y, raio e centro z da roda a que o vértice pertence (raio 0 = não é roda)
  if (!gs.length) return null;
  const g = mergeGeometries(gs); if (nomesP){ g.userData.peca = g.attributes.aPeca.array; g.userData.pecas = nomesP; g.deleteAttribute('aPeca'); } if (nomes.includes('pintura')) arrumaNormais(g);
  g.setAttribute('aInst', new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4)); g.setAttribute('aMov', new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4));
  // carro levado pela física: ângulo de giro e curso da suspensão de cada roda (frente esquerda, frente direita, trás esquerda, trás direita)
  g.setAttribute('aRod4', new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4)); g.setAttribute('aSus4', new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4));
  g.setAttribute('aDano', new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4)); return g;      // amassado: ponto (x, z no eixo do carro), fundura e raio   // aMov: metros rodados, ângulo do volante, mergulho da carroceria
}

const T_DANO = { value: null };      // textura de dados com os amassados de cada carro (js/dano.js)
// lataria, luzes e o resto num material só: a classe de cada vértice decide verniz, metal, brilho e emissão.
// aInst por carro: x = freio, y = tinta metálica (0 sólida, 1 metálica), z = sujeira (0 a 1), w = idade (0 novo, 1 velho e maltratado)
// pontilhado da troca de degrau: aMov.w = e. e > 0: some a fração e dos pontos; e < 0: aparece só a fração -e (o complemento exato do outro modelo); 0 = inteiro
const PONTOS = /* glsl */`
  { float nP = fract(52.9829189 * fract(dot(floor(gl_FragCoord.xy), vec2(.06711056, .00583715)))); if (vFade > 0. ? nP < vFade : (vFade < 0. && nP >= -vFade)) discard; }`;
function matCarro(){
  const m = new THREE.MeshPhysicalMaterial({ vertexColors: true, metalness: .55, roughness: .3, clearcoat: 1, clearcoatRoughness: .03, envMapIntensity: 1.15 });
  return lit(m, (s) => {
    s.uniforms.uWetC = U.wet; s.uniforms.uTimeC = U.time; s.uniforms.tDano = T_DANO; s.uniforms.tPele = UPEL.tPele; s.uniforms.uPelE = UPEL.uPelE;
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + VERT_PARS + 'attribute float aCls; attribute vec4 aInst; attribute vec4 aRoda; attribute vec4 aMov; varying float vFade; attribute vec4 aRod4; attribute vec4 aSus4; attribute vec4 aDano; ' + GLSL_DANO + ' varying float vDano; varying float vReZ; varying float vCls; varying vec4 vInst; varying vec3 vLP; varying vec3 vLNl;')
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
        int rodaI = (aRoda.x > 0. ? 0 : 2) + (aRoda.w > 0. ? 1 : 0);
        float rodaA = aRoda.z > 0. ? aMov.x / aRoda.z + aRod4[rodaI] : 0., rodaS = sin(rodaA), rodaC = cos(rodaA);
        if (aRoda.z > 0.) objectNormal.xy = vec2(rodaC*objectNormal.x + rodaS*objectNormal.y, -rodaS*objectNormal.x + rodaC*objectNormal.y);`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        if (aRoda.z > 0.){                                                 // roda: gira no eixo com o que o carro andou; as dianteiras esterçam
          vec2 rd = transformed.xy - aRoda.xy; transformed.xy = aRoda.xy + vec2(rodaC*rd.x + rodaS*rd.y, -rodaS*rd.x + rodaC*rd.y);
          if (aRoda.x > 0. && abs(aMov.y) > .001){ float es = sin(aMov.y), ec = cos(aMov.y); vec2 re = transformed.xz - vec2(aRoda.x, aRoda.w); transformed.xz = vec2(aRoda.x, aRoda.w) + vec2(ec*re.x + es*re.y, -es*re.x + ec*re.y); }
          transformed.y += aSus4[rodaI];                                  // a roda sobe e desce com a suspensão, a carroceria não
        } else {                                                           // carroceria: mergulha na freada e levanta na arrancada
          float pa = aMov.z; vec2 pd = transformed.xy - vec2(0., .32); transformed.xy = vec2(0., .32) + vec2(cos(pa)*pd.x - sin(pa)*pd.y, sin(pa)*pd.x + cos(pa)*pd.y);
        }
        vDano = 0.; vReZ = aDano.w; vFade = aMov.w;
        if (aDano.x > .5 && aRoda.z <= 0.){ float tD; transformed += danoD(position, aDano.x, aDano.yz, tD); vDano = tD; }      // longe: a soma dos amassados vem da textura de dados
        { float cF = floor(aCls + .5); vDano = max(vDano, (aCls - cF) / .45); }                                          // perto: a lataria própria traz a tinta machucada na parte quebrada da classe`)
      .replace('#include <color_vertex>', `#include <color_vertex>
        vCls = floor(aCls + .5); vInst = aInst; vLP = position; vLNl = normal; ${VERT}
        if (aCls > .5) vColor = color.rgb; else vColor *= .66;   // só a lataria recebe a cor do carro
        if (aCls > 2.5) vColor = vec3(.015, .02, .024);          // vidro da versão de longe`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
        varying float vCls; varying vec4 vInst; varying vec3 vLP; varying vec3 vLNl; varying float vDano; varying float vReZ; varying float vFade; uniform float uWetC, uTimeC;
        float hC(vec3 p){ return fract(sin(dot(p, vec3(12.9898, 78.233, 37.719))) * 43758.5453); }
        float nC(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
          return mix(mix(mix(hC(i), hC(i+vec3(1,0,0)), f.x), mix(hC(i+vec3(0,1,0)), hC(i+vec3(1,1,0)), f.x), f.y), mix(mix(hC(i+vec3(0,0,1)), hC(i+vec3(1,0,1)), f.x), mix(hC(i+vec3(0,1,1)), hC(i+vec3(1,1,1)), f.x), f.y), f.z); }
        float dustC = 0., rustC = 0., fadeC = 0., upC = 0., nearC = 0.;
${PELE_DEF}${FRAG_PARS}`)
      .replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>' + PONTOS)
      .replace('#include <color_fragment>', `#include <color_fragment>
        ${FRAG_COR}`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        float lumC = dot(vColor, vec3(.333)), satC = max(max(vColor.r, vColor.g), vColor.b) - min(min(vColor.r, vColor.g), vColor.b);
        bool cromo = vCls > 1.5 && vCls < 2.5 && lumC > .72 && satC < .08, liga = vCls > 1.5 && vCls < 2.5 && lumC > .28 && satC < .08 && !cromo;
        if (vCls > .5) roughnessFactor = cromo ? .14 : liga ? .42 + freC*.4 : (vCls > 2.5 ? .04 : mix(.8, .52, smoothstep(.02, .3, lumC)));
        roughnessFactor *= mix(1., .6, uWetC);
        roughnessFactor = mix(roughnessFactor, .93, max(dustC, rustC));`)
      .replace('#include <metalnessmap_fragment>', `#include <metalnessmap_fragment>
        if (vCls < .5) metalnessFactor = mix(.0, .62, vInst.y);   // pintura sólida ou metálica
        else metalnessFactor = cromo ? .95 : liga ? .75 : (vCls > 2.5 ? .9 : .05);
        if (liga) diffuseColor.rgb *= .62;
        metalnessFactor *= (1. - max(dustC * .9, rustC))*(1. - .8*freC)*(1. - pelA)*(1. - risC);`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if (vCls < .5 && vInst.y > .01){                          // flocos da tinta metálica: dois tamanhos, só de perto
          vec3 f1 = floor(vLP * 900.), f2 = floor(vLP * 2300.);
          vec3 fh = vec3(hC(f1), hC(f1 + 3.1), hC(f1 + 7.7)) - .5 + (vec3(hC(f2), hC(f2 + 3.1), hC(f2 + 7.7)) - .5) * .6;
          normal = normalize(normal + fh * .13 * vInst.y * nearC * (1. - dustC));
        }`)
      .replace('#include <clearcoat_normal_fragment_maps>', `#include <clearcoat_normal_fragment_maps>
        #ifdef USE_CLEARCOAT
          clearcoatNormal = normalize(clearcoatNormal + (vec3(nC(vLP*95.), nC(vLP*95. + 31.), nC(vLP*95. + 77.)) - .5)*.007*smoothstep(.006, .0015, length(fwidth(vLP))));   // casca de laranja leve no verniz
          vec3 spC = floor(vLP * 2600.);                                                                    // micro riscos, mais fortes no carro velho
          clearcoatNormal = normalize(clearcoatNormal + (vec3(hC(spC), hC(spC + 7.), hC(spC + 13.)) - .5) * (.012 + .06 * vInst.w) * nearC);
          if (uWetC > .03 && vCls < .5){                                                                    // gotas paradas em cima, filetes que descem nos lados
            bool cima = upC > .5; float colC = floor((vLP.x + vLP.z) * 60.);
            vec2 qC = cima ? vLP.xz * 60. : vec2((vLP.x + vLP.z) * 60., vLP.y * 22. + uTimeC * (.5 + hC(vec3(colC, 1., 2.)) * 1.3));
            vec2 ciC = floor(qC), cfC = fract(qC) - .5;
            if (hC(vec3(ciC, 3.)) < uWetC * .75){
              vec2 ddC = cfC - (vec2(hC(vec3(ciC, 5.)), hC(vec3(ciC, 9.))) - .5) * .5; float rC = .18 + .2 * hC(vec3(ciC, 11.)), bC = smoothstep(rC, rC * .35, length(ddC));
              vec3 t1C = cima ? vec3(1., 0., 0.) : vec3(.707, 0., .707), t2C = cima ? vec3(0., 0., 1.) : vec3(0., 1., 0.);
              clearcoatNormal = normalize(clearcoatNormal + (viewMatrix * vec4(t1C * ddC.x + t2C * ddC.y, 0.)).xyz * bC * 1.5 * nearC);
            }
          }
        #endif`)
      .replace('#include <lights_physical_fragment>', `#include <lights_physical_fragment>
        vec3 geometryNormalC = normal; ${FRAG_LUZ}
        float metalD = 0., semV = 0.;
        if (vDano > .02 && vCls < .5){                                 // pintura em camadas: verniz, tinta, fundo cinza e metal. O risco corre no sentido do contato: ao longo do carro nos lados, atravessado na frente e atrás
          bool lado = abs(vLNl.z) > abs(vLNl.x); vec2 pR = lado ? vec2(vLP.x, vLP.y) : vec2(vLP.z, vLP.y);
          float torto = nC(vLP * 5.) * .05, r1 = nC(vec3(pR.x * 5., (pR.y + torto) * 260., 1.)), r2 = nC(vec3(pR.x * 11. + 4., (pR.y - torto * .6) * 520., 5.)), lasca = nC(vLP * 42.) * .6 + nC(vLP * 110.) * .4;      // riscos finos e compridos (2 a 4 mm) e lascas de 1 a 2 cm
          float fino = smoothstep(.72, .9, max(r1, r2 * .96)) * smoothstep(.04, .3, vDano), q = vDano * .78 + (lasca - .5) * .5;      // o miolo da pancada descasca; em volta ficam só riscos
          semV = clamp(smoothstep(.12, .6, vDano) * .75 + fino, 0., 1.); float fundoD = max(smoothstep(.62, .7, q), fino * smoothstep(.2, .55, vDano) * .75); metalD = max(smoothstep(.78, .84, q), fino * smoothstep(.55, .85, vDano) * .7);
          material.diffuseColor *= 1. - .18 * semV; material.diffuseColor = mix(material.diffuseColor, vec3(.15, .152, .155), fundoD); material.diffuseColor = mix(material.diffuseColor, vec3(.03), metalD); material.specularColor = mix(material.specularColor, vec3(.33, .335, .34), metalD); material.roughness = mix(material.roughness, mix(.62, .46, metalD), max(semV * .8, fundoD));
        } else if (vDano > .1 && vCls > .5) { material.diffuseColor *= 1. - .35 * vDano; material.roughness = mix(material.roughness, .8, vDano); }
        #ifdef USE_CLEARCOAT
          if (vCls > .5) material.clearcoat = 0.;
          material.clearcoat *= (1. - max(dustC, rustC)) * (1. - fadeC * .88) * (1. - semV) * (1. - .85*risC) * (1. - .55*pelA) * (1. - .92*smoothstep(35., 130., length(fwidth(vLNl))/(length(fwidth(vLP)) + 1e-5)));
          material.clearcoatRoughness = mix(material.clearcoatRoughness, .4, max(fadeC, vInst.w * .12));
        #endif`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        if (vCls > .5 && vCls < 1.5){                              // faróis brancos na frente, lanternas vermelhas atrás, freio mais forte
          float aceso = max(uLampOn, .25) * (1. - smoothstep(.45, .7, vDano)); bool re = vInst.x > 1.5; float pisa = re ? vInst.x - 2. : vInst.x;      // lâmpada quebrada não acende; vInst.x: 1 = freio, 2 = ré, 3 = os dois
          if (vLP.x > 0.) totalEmissiveRadiance += mix(vec3(1.), vColor, .25) * vec3(1., .96, .88) * 2.6 * aceso * smoothstep(.12, .5, lumC);
          else if (re && abs(vLP.z) < vReZ){ diffuseColor.rgb = vec3(.5); totalEmissiveRadiance += vec3(1., .97, .9) * 2.4 * (1. - smoothstep(.45, .7, vDano)); }      // luz de ré: a parte de dentro da lanterna
          else totalEmissiveRadiance += vec3(1., .04, .02) * (.5 * aceso + 2.4 * pisa * (1. - smoothstep(.45, .7, vDano))) * smoothstep(.02, .2, vColor.r);
        }`); refleteRua(s); limpaShader(s);
  });
}

// minA = quanto o vidro esconde quando visto de frente (carro .42; ônibus, de vidro fumê, .68); de lado sempre vira espelho
function matVidro(minA = .42, cor = 0x0a1013, env = 1.6){
  const m = new THREE.MeshPhysicalMaterial({ color: cor, metalness: 0, roughness: .03, transparent: true, opacity: .5, depthWrite: false, envMapIntensity: env });
  return lit(m, (s) => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aMov; attribute vec4 aDano; attribute vec4 aInst; attribute float aCls; ' + GLSL_DANO + ' varying float vFade; varying float vTr; varying vec3 vLV; varying vec3 vPB;').replace('#include <begin_vertex>', `#include <begin_vertex>
      vFade = aMov.w;
      { float pa = aMov.z; vec2 pd = transformed.xy - vec2(0., .32); transformed.xy = vec2(0., .32) + vec2(cos(pa)*pd.x - sin(pa)*pd.y, sin(pa)*pd.x + cos(pa)*pd.y); }
      vLV = position; vPB = vec3(aDano.w, aInst.z, aDano.y); vTr = (aCls - floor(aCls + .5)) / .45; if (aDano.x > .5){ float tD; transformed += danoD(position, aDano.x, aDano.yz, tD); vTr = max(vTr, tD); }`);
    s.uniforms.tDano = T_DANO; s.uniforms.uWetV = U.wet; refleteRua(s, { verniz: false });
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying float vFade; varying float vTr; varying vec3 vLV; varying vec3 vPB;
  vec2 hV(vec2 p){ return fract(sin(vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)))) * 43758.5453); }
  uniform float uWetV; float trinca(vec2 p){ vec2 i = floor(p), f = fract(p); float a = 9., b = 9.; for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++){ vec2 g = vec2(x, y), o = hV(i + g); float d = length(g + o - f); if (d < a){ b = a; a = d; } else if (d < b) b = d; } return b - a; }      // distância até a borda da célula: a linha da trinca`).replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>' + PONTOS).replace('#include <dithering_fragment>', `#include <dithering_fragment>
      float frV = pow(1. - abs(dot(normalize(vViewPosition), normal)), 3.);
      gl_FragColor.a = mix(${minA.toFixed(2)}, .97, frV);
      { vec3 nL = nOk(cross(dFdx(vLV), dFdy(vLV))*1e6, vec3(0., 1., 0.)); nL *= sign(nL.y + 1e-6); float suj = .10 + .5*vPB.y, pa = 0., orla = 0.; vec2 g1 = vLV.zy*vec2(9., 13.); float man = hV(floor(vLV.xz*37. + vLV.y*23.)).x*.15 + .85;
        if (vPB.x > .2 && vLV.x > 0. && nL.x > .25 && abs(nL.z) < .5 && vLV.y > vPB.x - .03){ vec2 s = vec2(vLV.z, (vLV.y - vPB.x)/max(nL.x, .3)); float d1 = length(s - vec2(-.06, -.03)), d2 = length(s - vec2(.52, -.03)); d2 = s.x > .56 ? 9. : d2; d1 = s.x > .0 ? 9. : d1; float m = min(max(d1 - .56, .09 - d1), max(d2 - .52, .09 - d2)); pa = smoothstep(.006, -.006, m); orla = smoothstep(.022, .0, abs(m - .004)); suj *= 1.35; }          // duas palhetas em paralelo
        float f = suj*man*(.45 + .55*smoothstep(1.35, .8, vLV.y))*(1. - .88*pa) + suj*.55*orla; f *= 1. - .75*uWetV; vec3 po = vec3(.30, .27, .225)*(uAmb*.9*max(uDay, .25) + uSunCol*.45*uDay*shSunL + vec3(.05)*uLampOn); gl_FragColor.rgb = mix(gl_FragColor.rgb, po, f*.62); gl_FragColor.a = max(gl_FragColor.a, gl_FragColor.a + (1. - gl_FragColor.a)*f*.55); }
      if (vTr > .12){ vec2 pV = vec2(vLV.z + vLV.x * .6, vLV.y) ; float l1 = smoothstep(.06, .0, trinca(pV * 9.)), l2 = smoothstep(.09, .0, trinca(pV * 34. + 3.)) * smoothstep(.35, .75, vTr), tV = max(l1, l2) * smoothstep(.12, .3, vTr); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(.62, .68, .7) * (dot(gl_FragColor.rgb, vec3(.33)) * 1.4 + .12), tV); gl_FragColor.a = max(gl_FragColor.a, tV * .85); }      // vidro trincado perto da pancada
      //                         // de frente deixa ver o interior; de lado vira espelho do céu`);
  });
}

export async function makeCars(scene, veh){
  const { lista, brutos } = await ADIANTE, tipos = new Set(lista.map((m) => m.tipo)), carros = veh.filter((v) => v.type < 3 || tipos.has(v.type));   // 0 a 2 carros, 3 ônibus, 4 moto
  // pacote (js/pac.js) ou, se ele não abrir neste navegador, o .glb original inteiro
  let inteiro = false; const original = () => { inteiro = true; for (let k = lista.length - 1; k >= 0; k--) if (lista[k].nosso) lista.splice(k, 1); const ld = new GLTFLoader(); return Promise.all(lista.map((m) => ld.loadAsync(BASE + m.id + '.glb').then((g) => g.scene))); };
  const glbs = await Promise.all(brutos.map(async (b) => { const r = await b; if (!r.ok) throw new Error(r.status); return abrePac(r); })).catch((e) => { console.warn('Carros empacotados não abriram, vão os originais:', e); return original(); }); liberaFotos();
  // cada veículo do trânsito recebe um modelo do seu tipo (hatch, sedã, SUV, ônibus, moto); carro sem modelo do tipo (SUV, por enquanto) recebe qualquer carro, nunca ônibus ou moto
  carros.forEach((c, i) => { const ops = lista.map((m, k) => k).filter((k) => lista[k].tipo === c.type), todos = (ops.length ? ops : lista.map((m, k) => k).filter((k) => lista[k].tipo < 3)).flatMap((k) => lista[k].nosso ? [k, k] : [k]); c.model = todos[(i * 7 + (i >> 2)) % todos.length]; if (lista[c.model].cores) c.col = parseInt(lista[c.model].cores[(i * 5 + (i >> 1)) % lista[c.model].cores.length].slice(1), 16);      // carro nosso aparece em dobro e usa a cartela dele
    c.len = lista[c.model].len; if (c.type === 4) c.col = [0x8a1216, 0x101114, 0x1c2e52, 0xe8e8e8, 0x101114, 0x8a1216][i % 6];
    const cc = new THREE.Color(c.col), mx = Math.max(cc.r, cc.g, cc.b), mn = Math.min(cc.r, cc.g, cc.b); c.metal = (mn > .75 || (mx - mn > .35 && cc.r === mx)) ? 0 : 1;   // branco, vermelho e amarelo sólidos; o resto metálico
    // idade e sujeira sorteadas por carro, coerentes com o modelo: Uno, Voyage e Civic antigos tendem a estar mais gastos
    const r1 = Math.abs(Math.sin(i * 12.9898 + 1.3) * 43758.5453) % 1, r2 = Math.abs(Math.sin(i * 78.233 + 4.1) * 43758.5453) % 1, base = IDADE[lista[c.model].id] ?? .2;
    c.age = Math.min(1, Math.max(0, base + (r1 - .5) * .7)); c.dirt = Math.min(1, (r2 < .6 ? r2 * .25 : r2 < .9 ? .3 + (r2 - .6) : .75 + (r2 - .9) * 2.5) + c.age * .15); });
  const mOp = matCarro(), mVi = matVidro(), mViBus = matVidro(.68, 0x05080a, 2.6), M = new THREE.Matrix4(), col = new THREE.Color();
  // letreiro de destino dos ônibus: painel de pontos de luz âmbar, com linha e destino inventados (nenhuma linha ou empresa real)
  const LINHAS = ['P-41 TERMINAL AURORA', 'P-17 JD. DAS ACÁCIAS', 'P-63 VILA DO SOSSEGO', 'P-08 LARGO DO MIRANTE'];
  const texLetreiro = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d'); g.fillStyle = '#050505'; g.fillRect(0, 0, 512, 256);
    g.font = '700 40px "Courier New", monospace'; g.textBaseline = 'middle'; g.fillStyle = '#ffb21f'; LINHAS.forEach((t, i) => { g.fillText(t, 10, i * 64 + 34, 492); });
    g.fillStyle = 'rgba(0,0,0,.55)'; for (let x = 0; x < 512; x += 4) g.fillRect(x, 0, 1, 256); for (let y = 0; y < 256; y += 4) g.fillRect(0, y, 512, 1);       // grade dos pontos de LED
    const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; })();
  const matLetreiro = new THREE.MeshBasicMaterial({ map: texLetreiro });
  matLetreiro.onBeforeCompile = (s) => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aLin;').replace('#include <uv_vertex>', '#include <uv_vertex>\n vMapUv = vec2(vMapUv.x, (vMapUv.y + 3. - aLin)/4.);'); };
  // onde fica o painel na frente de cada ônibus: [x, y, largura, altura] (medido no modelo; ajuste em carros.json com "letreiro")
  const LETREIRO = { 'onibus-ecoss': [5.585, 2.93, 1.75, .28], 'micro-micruss': [3.86, 1.5, 1.0, .17] };
  // sombra do modelo de perto (44 mil triângulos) desenhada com a forma do médio (11 mil), com os dados por carro do de perto
  const sombraLeve = (N) => { const a = N[0].op, b = N[1].op; if (!a || !b) return; const g = new THREE.BufferGeometry(); for (const n in b.geometry.attributes) g.setAttribute(n, b.geometry.attributes[n].isInstancedBufferAttribute ? a.geometry.attributes[n] : b.geometry.attributes[n]); g.setIndex(b.geometry.index); a.userData.geoSombra = g; };
  const modelos = lista.map((m, k) => {
    const n = Math.max(1, carros.filter((c) => c.model === k).length), raiz = glbs[k];
    const mk = (g, mat) => { if (!g) return null; const im = new THREE.InstancedMesh(g, mat, n); im.frustumCulled = false; im.userData.part = 'carros'; im.count = 0; im.setColorAt(0, col.set(1, 1, 1)); scene.add(im); return im; };
    // os dois degraus de perto têm vidro transparente à parte; nos dois de longe o vidro é opaco e vai junto
    const nivel = (nome, d, raiz) => { const no = raiz.getObjectByName(nome); if (!no) return { op: null, vi: null, n: 0 }; const sep = d < 2, op = mk(junta(no, sep ? ['pintura', 'luz', 'resto'] : ['pintura', 'luz', 'resto', 'vidro'], n, m.invertido), mOp), vi = sep ? mk(junta(no, ['vidro'], n, m.invertido), m.tipo === 3 ? mViBus : mVi) : null; if (vi) vi.renderOrder = 3; return { op, vi, n: 0 }; }, niveis = NIVEIS.map((nome, d) => nivel(nome, d, raiz));
    sombraLeve(niveis); let letreiro = null; const lt = m.letreiro || LETREIRO[m.id]; if (m.tipo === 3 && lt){ const g = new THREE.PlaneGeometry(lt[2], lt[3]); g.rotateY(Math.PI / 2); g.translate(lt[0], lt[1], 0); g.setAttribute('aLin', new THREE.InstancedBufferAttribute(new Float32Array(n), 1)); letreiro = new THREE.InstancedMesh(g, matLetreiro, n); letreiro.frustumCulled = false; letreiro.count = 0; letreiro.userData.part = 'carros'; scene.add(letreiro); }
    // onde acaba a parte de dentro da lanterna traseira (um terço da largura dela): é ali que acende a luz de ré
    const pbV = m.tipo < 3 ? baseParabrisa((niveis[1].vi || niveis[0].vi || {}).geometry, m) : -9; let z0 = 9, z1 = 0; { const g = (niveis[1].op || niveis[0].op).geometry, P = g.attributes.position.array, C = g.attributes.aCls.array; for (let i = 0; i < C.length; i++) if (C[i] === 1 && P[i * 3] < -m.len * .36){ const z = Math.abs(P[i * 3 + 2]); z0 = Math.min(z0, z); z1 = Math.max(z1, z); } }
    return { info: m, pbV, reZ: z1 > 0 ? z0 + (z1 - z0) * .34 : 0, niveis, letreiro, chegaPerto(raizB){ niveis[0] = nivel('perto', 0, raizB); sombraLeve(niveis); } };
  });
  // o modelo de perto (o mais pesado) chega depois, um por vez; até lá, quem está a menos de 45 m usa o segundo degrau
  const perto = inteiro ? Promise.resolve() : (async () => { for (const m of modelos){ try { const r = await fetch(BASE + m.info.id + '.b.pac'); if (r.ok) m.chegaPerto(await abrePac(r)); } catch (e) { console.warn('Modelo de perto não chegou: ' + m.info.id, e); } await new Promise((ok) => setTimeout(ok, 60)); } })();
  // ---------- dano permanente: textura dos amassados (todos os carros) e lataria própria dos que estão perto
  const dadosD = new Float32Array(16 * 4 * Math.max(1, carros.length)), texD = new THREE.DataTexture(dadosD, 16, Math.max(1, carros.length), THREE.RGBAFormat, THREE.FloatType); texD.needsUpdate = true; T_DANO.value = texD; carros.forEach((c, i) => { c.iDano = i; });
  const vivas = [], cofres = [], MP = new THREE.Matrix4(), MQ = new THREE.Matrix4(), MR = new THREE.Matrix4(), UC = [0, 0, 0]; let quadroD = 0, obraD = 0;      // vivas: carros com lataria própria montada; obraD: quanto já se trabalhou neste quadro
  const desfaz = (L) => { for (const im of [L.op, L.vi, ...(L.soltas || []).map((s) => s.im)]) if (im){ scene.remove(im); im.geometry.dispose(); im.dispose(); } };
  function solta(c){ for (const L of c.cascas || []) if (L) desfaz(L); c.cascas = null; const k = vivas.indexOf(c); if (k >= 0) vivas.splice(k, 1); }
  // devolve true se a lataria própria deste degrau está em dia; monta ou atualiza aos poucos (uma obra por quadro, menos no carro do jogador, que é na hora)
  function lataria(m, d, c){
    const v = m.niveis[d]; if (!v.op) return false; if (!c.cascas){ if (vivas.length >= 24) solta(vivas.reduce((a, b) => (b.vistoD || 0) < (a.vistoD || 0) ? b : a)); c.cascas = [null, null]; vivas.push(c); } c.vistoD = quadroD;
    let L = c.cascas[d]; if (L && L.de !== v.op.geometry){ desfaz(L); L = c.cascas[d] = null; }      // o modelo de perto chegou depois: refaz em cima dele
    if (L && L.pv !== (c.pecasV || 0)) reparte(m, d, c, L);
    if (L && L.feitos === c.golpes.length) return true; if (obraD && !c.din) return !!L; obraD++;
    if (!L){ const nova = (im0) => { if (!im0) return null; const k = casca(THREE, im0.geometry, m.info), im = new THREE.InstancedMesh(k.g, im0.material, 1); im.setColorAt(0, col); im.frustumCulled = false; im.userData.part = 'carros'; im.renderOrder = im0.renderOrder; im.layers.set(1); im.k = k; scene.add(im); return im; }; L = c.cascas[d] = { op: nova(v.op), vi: nova(v.vi), feitos: 0, de: v.op.geometry }; }
    for (const _t0 = performance.now(); L.feitos < c.golpes.length; L.feitos++){ if (performance.now() - _t0 > 3) break; for (const im of [L.op, L.vi]) if (im) im.k.aplica(c.golpes, c.golpes[L.feitos]); } if (L.pv !== (c.pecasV || 0)) reparte(m, d, c, L); return true; }
  // ---------- peças (js/pecas.js e js/solta.js): a divisão de cada modelo é feita uma vez; o carro que perdeu peça ganha um índice sem ela, e as que balançam viram malhas à parte com os mesmos vértices
  function corte(k, d = 0){ const m = modelos[k], v = m.niveis[d].op ? m.niveis[d] : m.niveis[1]; if (!v.op) return null; const n = v === m.niveis[0] ? 0 : 1; m.cortes = m.cortes || []; const C = m.cortes[n]; if (C && C.de === v.op.geometry) return C; const r = classifica([v.op.geometry, v.vi && v.vi.geometry], m.info); r.de = v.op.geometry; return m.cortes[n] = r; }
  const indice = (g, ids, quer) => { const I = g.index.array, o = []; for (let t = 0; t < ids.length; t++) if (quer(ids[t])) o.push(I[t * 3], I[t * 3 + 1], I[t * 3 + 2]); return new THREE.BufferAttribute(new Uint32Array(o), 1); };
  function reparte(m, d, c, L){ L.pv = c.pecasV || 0; for (const s of L.soltas || []){ scene.remove(s.im); s.im.geometry.dispose(); s.im.dispose(); } L.soltas = []; const K = corte(c.model, d); if (!K || !c.pecas) return; const est = K.pecas.map((p) => (c.pecas[chaveDe(p)] || { est: 0 }).est);
    [L.op, L.vi].forEach((im, k) => { if (!im) return; const g0 = (k ? m.niveis[d].vi : m.niveis[d].op).geometry; im.geometry.setIndex(indice(g0, K.ids[k], (i) => !i || est[i - 1] === 0)); est.forEach((e, i) => { if (e !== 1 && e !== 2) return; const ix = indice(g0, K.ids[k], (q) => q === i + 1); if (!ix.count) return; const g = new THREE.BufferGeometry(); for (const a of ['position', 'normal', 'aCls', 'color', 'aRoda']) g.setAttribute(a, im.geometry.attributes[a]); g.setIndex(ix); for (const a of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) g.setAttribute(a, new THREE.InstancedBufferAttribute(new Float32Array(4), 4)); const s = new THREE.InstancedMesh(g, im.material, 1); s.setColorAt(0, col); s.frustumCulled = false; s.layers.set(1); s.renderOrder = im.renderOrder; s.userData.part = 'carros'; scene.add(s); L.soltas.push({ im: s, chave: chaveDe(K.pecas[i]) }); }); });
    // vidro da porta vai com a porta
    }
  // malha independente de uma peça, já amassada, com a origem no meio dela: é o que voa quando ela é arrancada
  function pecaSolta(c, chave){ for (const X of cheios) if (X.k === c.model){ const r = X.t.peca(c, chave); if (r) return r; } const m = modelos[c.model], d = c.cascas && c.cascas[0] ? 0 : 1; lataria(m, d, c); const L = c.cascas && c.cascas[d]; if (!L) return null; const K = corte(c.model, d), i = K.pecas.findIndex((p) => chaveDe(p) === chave); if (i < 0) return null; const gs = []; let a0 = [1e9, 1e9, 1e9], b0 = [-1e9, -1e9, -1e9];
    const t = K.ids[0], g = L.op.geometry, I = (m.niveis[d].op).geometry.index.array, novo = new Map(), idx = [], de = []; for (let q = 0; q < t.length; q++) if (t[q] === i + 1) for (let e = 0; e < 3; e++){ const v = I[q * 3 + e]; let n = novo.get(v); if (n === undefined){ n = de.length; novo.set(v, n); de.push(v); } idx.push(n); } if (!idx.length) return null;
    const cop = (nome, k) => { const s = g.attributes[nome].array, o = new Float32Array(de.length * k); de.forEach((v, n) => { for (let e = 0; e < k; e++) o[n * k + e] = s[v * k + e]; }); return o; }, P = cop('position', 3); for (let n = 0; n < P.length; n++){ const e = n % 3; a0[e] = Math.min(a0[e], P[n]); b0[e] = Math.max(b0[e], P[n]); } const ce = a0.map((v, e) => (v + b0[e]) / 2), meia = a0.map((v, e) => (b0[e] - v) / 2); for (let n = 0; n < P.length; n++) P[n] -= ce[n % 3];
    const h = new THREE.BufferGeometry(); h.setAttribute('position', new THREE.BufferAttribute(P, 3)); h.setAttribute('normal', new THREE.BufferAttribute(cop('normal', 3), 3)); h.setAttribute('color', new THREE.BufferAttribute(cop('color', 3), 3)); h.setAttribute('aCls', new THREE.BufferAttribute(cop('aCls', 1), 1)); h.setAttribute('aRoda', new THREE.BufferAttribute(new Float32Array(de.length * 4), 4)); h.setIndex(idx); for (const a of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) h.setAttribute(a, new THREE.InstancedBufferAttribute(new Float32Array(4), 4)); h.attributes.aInst.array.set([0, c.metal || 0, c.dirt || 0, c.age || 0]);
    const im = new THREE.InstancedMesh(h, mOp, 1); im.setColorAt(0, new THREE.Color().setHex(c.col)); im.frustumCulled = false; im.layers.set(1); im.userData.part = 'carros'; scene.add(im); const um = new THREE.Vector3(1, 1, 1), mm = new THREE.Matrix4(); return { centro: ce, meia, im, poe(p, q){ im.setMatrixAt(0, mm.compose(p, q, um)); im.instanceMatrix.needsUpdate = true; }, tira(){ scene.remove(im); h.dispose(); im.dispose(); } }; }
  // cofre simples embaixo do capô: fundo, bloco, tampa de válvulas, radiador, bateria, reservatório, filtro e mangueiras (medidas pelo próprio carro)
  function cofre(k){ const m = modelos[k]; if (m.info.nosso) return null; if (m.cofre) return m.cofre; const K = corte(k, 1), q = K.medidas, cap = K.pecas.find((p) => p.t === 'capo'); if (!cap) return null; const x0 = Math.max(cap.a[0] + .1, q.xF - .42), x1 = q.xN - .36, w = Math.min(q.W * .66, Math.abs(cap.b[2]) - .04), topo = cap.a[1] - .02, piso = q.H * .2, gs = []; const cor = (g, r, gg, b, sem = 2) => { const n = g.attributes.position.count, c = new Float32Array(n * 3); for (let i = 0; i < n; i++) c.set([r * .4, gg * .4, b * .4], i * 3); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.deleteAttribute('uv'); g.setAttribute('aCls', new THREE.BufferAttribute(new Float32Array(n).fill(sem), 1)); g.setAttribute('aRoda', new THREE.BufferAttribute(new Float32Array(n * 4), 4)); gs.push(g.index ? g.toNonIndexed() : g); }, cx = (a, b, c, x, y, z, r, g, l) => cor(new THREE.BoxGeometry(a, b, c).translate(x, y, z), r, g, l), cano = (r, h, x, y, z, eixo, a, b, c) => { const g = new THREE.CylinderGeometry(r, r, h, 12); if (eixo === 'x') g.rotateZ(Math.PI / 2); if (eixo === 'z') g.rotateX(Math.PI / 2); g.translate(x, y, z); cor(g, a, b, c); }, L = x1 - x0, xm = (x0 + x1) / 2;
    cx(L, .03, w * 2, xm, piso, 0, .03, .03, .032); cx(.03, topo - piso, w * 2, x0, (topo + piso) / 2, 0, .035, .035, .037); for (const s of [-1, 1]){ cx(L * .55, (topo - piso) * .8, .03, x0 + L * .27, piso + (topo - piso) * .4, s * w, .05, .05, .052); cx(L + .16, .11, .07, xm + .08, piso + .12, s * w * .92, .06, .06, .062); } cx(.07, .1, w * 1.9, x1 + .1, piso + .13, 0, .07, .07, .072); cx(.03, .04, w * 1.9, x1 + .02, topo - .03, 0, .05, .05, .052);
    const by = piso + .08, bh = (topo - by) * .62; cx(L * .42, bh, w * .82, x0 + L * .4, by + bh / 2, w * .08, .2, .2, .205); cx(L * .3, (topo - by) * .2, w * .74, x0 + L * .4, by + bh + (topo - by) * .1, w * .08, .045, .045, .05); cano(.022, .05, x0 + L * .34, topo - .03, w * .3, 'y', .5, .33, .02); for (let i = 0; i < 4; i++) cano(.03, .1, x0 + L * .62, by + bh * .7, w * (-.2 + i * .19), 'x', .26, .25, .24);
    cx(.05, (topo - piso) * .74, w * 1.5, x1 - .02, piso + (topo - piso) * .42, 0, .07, .07, .075); for (let i = 0; i < 9; i++) cx(.056, .008, w * 1.44, x1 - .02, piso + (topo - piso) * (.1 + i * .08), 0, .15, .15, .155); cx(.06, .04, w * 1.52, x1 - .02, topo - .05, 0, .02, .02, .022);
    cx(.2, .17, .16, x0 + L * .2, topo - .14, -w * .76, .025, .025, .03); cx(.21, .02, .17, x0 + L * .2, topo - .045, -w * .76, .09, .09, .1); cano(.014, .03, x0 + L * .13, topo - .025, -w * .72, 'y', .35, .35, .33); cano(.014, .03, x0 + L * .27, topo - .025, -w * .72, 'y', .4, .05, .04); cx(.14, .13, .12, x0 + L * .2, topo - .12, w * .8, .5, .5, .46); cano(.03, .025, x0 + L * .2, topo - .045, w * .8, 'y', .02, .02, .02); cx(.22, .1, .22, x0 + L * .72, topo - .11, -w * .6, .03, .03, .032); cano(.026, L * .42, x0 + L * .62, topo - .09, -w * .18, 'x', .025, .025, .027); cano(.024, L * .4, x0 + L * .7, topo - .12, w * .5, 'x', .02, .02, .022);
    return m.cofre = mergeGeometries(gs); }
  // divide os modelos em peças com calma, um por vez, para a primeira batida não engasgar
  perto.then(async () => { for (let k = 0; k < modelos.length; k++) if (modelos[k].info.tipo < 3) for (const d of [0, 1]){ await new Promise((ok) => setTimeout(ok, 120)); try { corte(k, d); } catch (e) { console.warn('Peças de ' + modelos[k].info.id, e); } } });
  const cheios = []; const vestida = perto.then(() => vesteFrota(carros, lista));
  let motoristas = null; const MB = new THREE.Matrix4();
  const tris = (im) => im ? im.geometry.index.count / 3 : 0;
  return {
    modelos: lista, perto, total: carros.length, tem: (t) => t < 3 || tipos.has(t),
    // matriz de cada carro já vem pronta de quem move o trânsito
    // quem dirige: peças já sentadas (js/motoristas.js), desenhadas por instância só nos veículos a menos de 70 m; camada 1 = fora do reflexo do chão
    setMotoristas(def){ motoristas = {}; for (const k of Object.keys(def)) motoristas[k] = def[k].map((pecas) => pecas.map(({ geo, mat }) => { const im = new THREE.InstancedMesh(geo, mat, 16); im.frustumCulled = false; im.count = 0; im.layers.set(1); im.userData.part = 'carros'; scene.add(im); return im; })); },
    vestida, ligaPeliculas, vestePelicula, get temMotoristas(){ return !!motoristas; }, cheios,
    // main.js entrega o renderizador e a câmera depois que a cidade está pronta: baixa e compila o modelo cheio sem travar
    async ligaCheio(renderer, camera){ const fila = new Set(modelos.map((m, k) => k).filter((k) => modelos[k].info.nosso)), dist = (k) => { let q = 1e9; for (const c of carros) if (c.model === k){ const x = c.x - camera.position.x, z = c.z - camera.position.z; q = Math.min(q, x * x + z * z); } return q; }; while (fila.size){ const k = [...fila].sort((a, b) => dist(a) - dist(b))[0]; fila.delete(k); try { const t = await fazCheio(scene, modelos[k].info, chaveDe); await t.aquece(renderer, camera); cheios.push({ k, t, donos: [] }); } catch (e) { console.warn('Modelo cheio de ' + modelos[k].info.id, e); } await new Promise((ok) => setTimeout(ok, 700)); } return cheios.length; },
    update(cam, matriz){
      if (motoristas){ for (const k in motoristas) for (const v of motoristas[k]) v.n = 0;
        for (const c of carros){ const dx = c.x - cam.position.x, dz = c.z - cam.position.z; if (dx * dx + dz * dz > 13200 || c.semMotorista) continue; const info = modelos[c.model].info, lista = motoristas[info.tipo === 4 ? 'moto' : (info.tipo === 3 ? 'onibus' : 'carro')];
          if (c.quem === undefined) c.quem = Math.floor(Math.random() * 3); const v = lista[c.quem % lista.length]; if (v.n >= 16) continue; const b = banco(info);
          matriz(c, M); MB.makeTranslation(b[0], b[1], b[2]); M.multiply(MB); for (const im of v) im.setMatrixAt(v.n, M); v.n++; }
        for (const k in motoristas) for (const v of motoristas[k]) for (const im of v){ im.count = v.n; if (v.n) im.instanceMatrix.needsUpdate = true; } }
      for (const m of modelos){ for (const v of m.niveis) v.n = 0; m.nt = 0; }
      quadroD++; obraD = 0; for (const c of cofres) c.cofre.visible = false; for (const c of vivas) for (const L of c.cascas) if (L){ for (const im of [L.op, L.vi]) if (im) im.visible = false; for (const s of L.soltas || []) s.im.visible = false; } for (const c of carros) if (c.danoV && c.danoV !== c.danoT){ c.danoT = c.danoV; resumo(c.golpes || [], dadosD, c.iDano * 64); texD.needsUpdate = true; }
      for (const c of carros){ const m = modelos[c.model]; if (!m.letreiro) continue; matriz(c, M); m.letreiro.setMatrixAt(m.nt, M); m.letreiro.geometry.attributes.aLin.array[m.nt] = (c.linha ?? (c.linha = Math.floor(Math.abs(Math.sin(c.x0 ?? (c.x0 = c.x)) * 9973) % 4))); m.nt++; }
      for (const m of modelos) if (m.letreiro){ m.letreiro.count = m.nt; m.letreiro.instanceMatrix.needsUpdate = true; m.letreiro.geometry.attributes.aLin.needsUpdate = true; }
      const grava = (im, k, c, e, proprio) => { if (!im) return; im.setMatrixAt(k, M); im.setColorAt(k, col); const a = im.geometry.attributes.aInst; a.array[k * 4] = (c.brake || (c.v < .5 && !c.re) ? 1 : 0) + (c.re ? 2 : 0); a.array[k * 4 + 1] = c.metal + (c.pel && c.pelM === c.model ? c.pel : 0) * 2; a.array[k * 4 + 2] = c.dirt; a.array[k * 4 + 3] = c.age; const mv = im.geometry.attributes.aMov; mv.array[k * 4] = c.fora ? 0 : (c.rod || 0) % 2000; mv.array[k * 4 + 1] = c.steer || 0; mv.array[k * 4 + 2] = c.pitch || 0; mv.array[k * 4 + 3] = e;
        const r4 = im.geometry.attributes.aRod4, s4 = im.geometry.attributes.aSus4; if (r4){ for (let w = 0; w < 4; w++){ r4.array[k * 4 + w] = c.rod4 ? c.rod4[w] : 0; s4.array[k * 4 + w] = c.sus4 ? c.sus4[w] : 0; } } const dn = im.geometry.attributes.aDano; if (dn){ dn.array[k * 4] = c.golpes && c.golpes.length && !proprio ? c.iDano + 1 : 0; dn.array[k * 4 + 1] = lista[c.model].len; dn.array[k * 4 + 2] = lista[c.model].alt; dn.array[k * 4 + 3] = im.material !== mOp ? modelos[c.model].pbV : modelos[c.model].reZ; } };
      // carro nosso dirigido ou encostado no jogador: entra o modelo cheio, com os materiais de verdade (js/cheio.js), no máximo 2
      if (cheios.length){ cheios[0].t.chuva(Math.min(1, U.rain.value), U.time.value); for (const X of cheios){ const q = []; if (X.t.pronto) for (const c of carros){ if (c.model !== X.k) continue; const dx = c.x - cam.position.x, dz = c.z - cam.position.z, dd = Math.hypot(dx, dz, cam.position.y - .8), eu = c.meu ? -100 : 0; if (dd < (X.donos.includes(c) ? 9.5 : 8) || (c.meu && dd < 40)) q.push([dd + eu, c]); } q.sort((a, b) => a[0] - b[0]); const quer = q.slice(0, X.t.vagas.length).map((v) => v[1]); for (const S of X.t.vagas) if (S.dono && !quer.includes(S.dono)) S.larga(); for (const c of quer) if (!X.t.vagas.some((S) => S.dono === c)){ const S = X.t.vagas.find((v) => !v.dono); if (S) S.novo = c; } X.donos = quer; for (const S of X.t.vagas){ const c = S.novo || S.dono; S.novo = null; if (!c){ S.inteiro = S.ensaia = null; S.some(); continue; } matriz(c, M); const nt = window.__naoTrava;
        // até estar inteiro ele ensaia 80 m abaixo do chão: a placa compila e recebe tudo, e na rua segue o carro simples. A troca é num quadro só
        if (S.inteiro !== c){ if (S.ensaia !== c){ S.ensaia = c; S.nq = 0; } M.elements[13] -= 80; } S.poe(c, M, { noite: U.lampOn.value > .4 ? 1 : 0, t: U.time.value });
        if (S.inteiro !== c){ if (!S.nq) S.raiz.traverse((o) => { o.frustumCulled = false; }); if (++S.nq > 2 && (!nt || nt.prontos(S.raiz)) || S.nq > 900){ S.inteiro = c; matriz(c, M); S.poe(c, M, { noite: U.lampOn.value > .4 ? 1 : 0, t: U.time.value }); } } } } }
      const noCheio = (c) => cheios.some((X) => X.t.vagas.some((S) => S.dono === c && S.inteiro === c)), deperto = [], poe = (m, d, c, e) => { if (d < 2 && c.golpes && (c.golpes.length || c.portaV) && lataria(m, d, c, cam)){ const L = c.cascas[d]; for (const im of [L.op, L.vi]) if (im){ grava(im, 0, c, e, true); im.visible = true; im.count = 1; im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; for (const a of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) im.geometry.attributes[a].needsUpdate = true; }
        if (c.pecas) for (const s of L.soltas || []){ const q = c.pecas[s.chave]; if (!q) continue; const im = s.im; grava(im, 0, c, e, true); im.setMatrixAt(0, MP.copy(M).multiply(matrizPeca(q, m.info, MQ))); im.visible = true; im.count = 1; im.instanceMatrix.needsUpdate = im.instanceColor.needsUpdate = true; for (const a of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) im.geometry.attributes[a].needsUpdate = true; }
        if (c.pecas && c.pecas.capo && c.pecas.capo.est){ if (!c.cofre){ const g0 = cofre(c.model); if (g0){ const g = g0.clone(); for (const a of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) g.setAttribute(a, new THREE.InstancedBufferAttribute(new Float32Array(4), 4)); const im = c.cofre = new THREE.InstancedMesh(g, mOp, 1); im.setColorAt(0, col); im.frustumCulled = false; im.layers.set(1); im.userData.part = 'carros'; scene.add(im); cofres.push(c); } } if (c.cofre){ grava(c.cofre, 0, c, e, true); if (c.cofreV !== c.danoV){ c.cofreV = c.danoV; const K = corte(c.model, 1), md = K.medidas; campo(c.golpes || [], md.xN - .1, md.H * .4, 0, m.info, UC); c.cofreK = [Math.max(.45, 1 + UC[0] / (md.xN - md.xF + .3)), md.xF - .42]; }      // a frente empurrada para trás encurta o cofre
          c.cofre.setMatrixAt(0, MP.copy(M).multiply(MQ.makeTranslation(c.cofreK[1], 0, 0)).multiply(MR.makeScale(c.cofreK[0], 1, 1)).multiply(MQ.makeTranslation(-c.cofreK[1], 0, 0))); c.cofre.visible = true; c.cofre.count = 1; c.cofre.instanceMatrix.needsUpdate = true; for (const a of ['aInst', 'aMov']) c.cofre.geometry.attributes[a].needsUpdate = true; } }
        return; } const v = m.niveis[d], k = v.n++; grava(v.op, k, c, e); grava(v.vi, k, c, e); };
      for (const c of carros){
        const m = modelos[c.model], dx = c.x - cam.position.x, dz = c.z - cam.position.z, dist = Math.sqrt(dx * dx + dz * dz + cam.position.y * cam.position.y);
        // e = 0 inteiro. Na ponta do trecho construído o carro se desfaz em pontos (até a avenida ser estendida)
        const ponta = c.fora ? 0 : Math.max(0, Math.min(1, (Math.abs(c.x - JAN.c) - SOME[0]) / (SOME[1] - SOME[0]))); if (ponta >= 1 || (c.oculto && !c.din)) continue;
        if (cheios.length && noCheio(c)){ deperto.push(c); continue; }
        matriz(c, M); col.setHex(c.col); let d = 0; while (d < 3 && dist > DEGRAU[d] + FAIXA / 2) d++;
        const w = d < 3 && (d > 0 || m.niveis[0].op) ? (dist - DEGRAU[d] + FAIXA / 2) / FAIXA : 0; if (d === 0 && !m.niveis[0].op) d = 1;
        if (w > 0 && ponta === 0){ poe(m, d, c, w); poe(m, d + 1, c, -w); } else poe(m, d, c, ponta);
        if (d < 2 && !(d === 1 && w > 0 && ponta === 0)) deperto.push(c);
      }
      // os carros de perto entram de novo no fim da lista do degrau leve: é ele que aparece no reflexo do chão (ver reflexo())
      for (const m of modelos) m.nr = m.niveis[2].n;
      for (const c of deperto){ const m = modelos[c.model]; matriz(c, M); col.setHex(c.col); grava(m.niveis[2].op, m.nr++, c, 0); }
      for (const m of modelos) for (const v of m.niveis) for (const im of [v.op, v.vi]){ if (!im) continue; im.count = v.n; im.visible = v.n > 0 || (v === m.niveis[2] && m.nr > 0); if (!im.visible) continue; im.instanceMatrix.needsUpdate = true; im.instanceColor.needsUpdate = true; for (const a of ['aInst', 'aMov', 'aRod4', 'aSus4', 'aDano']) im.geometry.attributes[a].needsUpdate = true; }
    },
    // passada do reflexo do chão: nenhum modelo detalhado, todos os carros no modelo leve
reflexo(dentro){ for (const m of modelos){ if (m.nr === undefined) continue; m.niveis.forEach((v, d) => { const n = d === 2 ? (dentro ? m.nr : v.n) : d === 3 ? v.n : (dentro ? 0 : v.n); if (v.op) v.op.count = n; if (v.vi) v.vi.count = n; }); } },
    get latarias(){ return vivas; }, corte, pecaSolta, geometria(k, d){ const v = modelos[k].niveis[d]; return { op: v.op && v.op.geometry, vi: v.vi && v.vi.geometry }; }, stats(){ const q = [0, 0, 0, 0]; let t = 0; for (const m of modelos) m.niveis.forEach((v, d) => { q[d] += v.n; t += v.n * (tris(v.op) + tris(v.vi)); }); return { perto: q[0], longe: q[1] + q[2] + q[3], degraus: q, tris: Math.round(t) }; },
  };
}
