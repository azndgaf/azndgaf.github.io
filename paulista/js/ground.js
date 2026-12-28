// O chão molhado: reflexo plano da cena, distorcido pela rugosidade, com calçadas e canteiro elevados.
import { THREE, L, MUNDO, STREETS, XS, PARK, MASP, NOISE, LAMP, LEDG, FOGU, FOG, U, ENVU } from './shared.js?v=68';
import { Reflector } from 'three/addons/objects/Reflector.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { pbr, tex } from './assets.js?v=68';

export const NCARS = 40;
const NST = STREETS.length;

const FRAG = /* glsl */`#define NCARS ${NCARS}
#define NST ${NST}
#define NXS ${XS.length}
uniform vec3 color; uniform sampler2D tDiffuse; varying vec4 vUv; varying vec3 vW; varying float vNy;
uniform float uTime, uFlash, uWet, uRain; uniform vec3 uCam; uniform vec4 uCars[NCARS]; uniform int uCarCount, uTaps; uniform float uEspelho;
uniform vec3 uSt[NST]; uniform float uXs[NXS];
uniform sampler2D tAsf, tAsfN, tAsfA, tCon, tConN, tConA, tCob, tCobN, tCobA, tPark; uniform float uTex;
${NOISE} ${LAMP} ${LEDG} ${FOGU}
vec2 ripples(vec2 p, float t){
  vec2 acc = vec2(0.);
  for(int k=0;k<2;k++){
    vec2 q = p*(k==0?1.7:2.9)+float(k)*13.7; vec2 id = floor(q), f = fract(q); float h = hash21(id);
    vec2 c = vec2(hash21(id+1.7),hash21(id+5.3))*.6+.2; float life = fract(t*(.9+h*.7)+h*9.);
    vec2 d = f-c; float r = length(d);
    acc += normalize(d+1e-4)*sin(42.*(r-life*.45))*smoothstep(.07,0.,abs(r-life*.45))*(1.-life);
  }
  return acc;
}
void main(){
  float x = vW.x, z = vW.z, az = abs(z);
  float di = 1e9; for(int i=0;i<NXS;i++) di = min(di, abs(x-uXs[i]));     // distância ao cruzamento com semáforo mais próximo
  bool cross = false;
  for(int i=0;i<NST;i++){ vec3 s = uSt[i]; if(abs(x-s.x) < s.y && (s.z == 0. || s.z*z > 0.)) cross = true; }
  bool median = az <= 2.0 && di >= 13.5;
  bool road = !median && (az < 13.8 || cross);
  bool park = x > ${PARK[0].toFixed(1)} && x < ${PARK[1].toFixed(1)} && z < -24.6;
  bool plaza = x > -41. && x < 39.5 && z > 16.5;
  float n1 = vnoise(vW.xz*.9), n2 = fbm(vW.xz*.11), n3 = vnoise(vW.xz*14.);
  vec2 gx = dFdx(vW.xz), gy = dFdy(vW.xz);            // derivadas tiradas aqui, fora dos desvios, para as texturas não criarem costura
  vec3 N = vec3(0.,1.,0.);
  float vao = smoothstep(40.,33.,abs(x))*smoothstep(${(MASP.z0 - 2).toFixed(1)},${(MASP.z0 + 2).toFixed(1)},z)*smoothstep(${(MASP.z1 + 2).toFixed(1)},${(MASP.z1 - 2).toFixed(1)},z);
  float shG = sunShadow(vW, vec3(0.,1.,0.));
  vec3 light = (ambiente(vW, N) + sunLight(N)*shG) + lampLight(vW,N)*.5 + ledLight(vW,N) + vitrineLight(vW, N)*.8;
  light += uLampOn*vec3(1.,.84,.62)*smoothstep(42.,31.,abs(x))*smoothstep(${(MASP.z0 - 3).toFixed(1)},${(MASP.z0 + 3).toFixed(1)},z)*smoothstep(${(MASP.z1 + 4).toFixed(1)},${(MASP.z1 - 2).toFixed(1)},z);
  // faróis, lanternas e a sombra de contato debaixo de cada veículo (só na pista e perto dela)
  float occ = 0., shCar = 0.;
  if(az < 17.){
    vec3 hl = vec3(0.); vec2 sunOff = uSunDir.xz/max(uSunDir.y,.22)*.7;      // onde o meio da altura do carro cai no chão, vindo do sol
    for(int i=0;i<NCARS;i++){ if(i>=uCarCount) break;
      vec4 c = uCars[i]; vec2 d = vW.xz - c.xy; float lat = d.y; if(abs(lat) > 9.) continue;
      float fw = d.x*c.z, len = c.w; if(fw > 75. || fw < -len-7.) continue;
      float bk = fw + len + 1.2; hl += vec3(1.,.05,.02)*exp(-(bk*bk*.22+lat*lat*.4))*.22;
      float lc = fw + len*.5; occ = max(occ, smoothstep(1.15,.55,max(abs(lc)/(len*.5+.25), abs(lat)/1.05)));
      vec2 dq = d + sunOff; float lq = dq.x*c.z + len*.5;                    // sombra do carro projetada pelo sol
      shCar = max(shCar, smoothstep(1.1,.82,max(abs(lq)/(len*.5+.3+abs(sunOff.x)*.5), abs(dq.y)/(.95+abs(sunOff.y)*.5))));
    }
    light -= sunLight(N)*shG*shCar*uShOn*.88;
    light += hl*1.7*mix(1.,.2,uDay);
  }
  light += uFlash*vec3(.5,.56,.72)*.5 + parkLight(vW);
  vec3 Vv = uCam - vW; float dist = length(Vv); Vv /= dist; float cosT = max(Vv.y, .001);
  if(vNy < .5){
    // face do meio-fio
    vec3 cb = vec3(.2,.2,.205)*(.6+.5*n3)*mix(.5,1.,smoothstep(0.,.12,vW.y));
    cb = mix(cb, cb*textureLod(tCon, vec2(vW.x+vW.z, vW.y*3.)/2.4, 1.).rgb*4.2, uTex);      // meio-fio de concreto
    gl_FragColor = vec4(mix(cb*light*.7, uFogColor, fogAmt(dist)), 1.); return;
  }
  vec3 alb; float rough = 1., pud = 0., rk = 1.; vec2 flow = vec2(0.);
  if(road){
    alb = vec3(.05,.051,.056)*(.72+.5*n1)*(.85+.3*n3);
    alb *= 1. - .25*smoothstep(.45,.6,vnoise(vW.xz*vec2(.05,.9)+40.));
    rough = .5; pud = smoothstep(.5,.6,n2+(uWet-1.)*.35);
    if(az < 13.8 && di > 13.5){
      // remendos, rachaduras, trilhas de roda com água e tampas de bueiro
      vec2 pc = floor(vec2(x/9., az/2.95)); vec2 pf = fract(vec2(x/9., az/2.95));
      float patch_ = step(.86,hash21(pc+3.))*step(.08,pf.x)*step(pf.x,.92)*step(.1,pf.y)*step(pf.y,.9);
      alb *= 1.-.28*patch_; rough = mix(rough,.8,patch_); pud *= 1.-.7*patch_;
      alb *= 1.-.55*smoothstep(.014,0.,abs(fbm(vW.xz*.33)-.5))*step(.45,vnoise(vW.xz*.05));
      float lane = (fract((az-2.)/2.95)-.5)*2.95, trk = smoothstep(.36,.1,abs(abs(lane)-.82));
      pud = max(pud, trk*smoothstep(.4,.62,vnoise(vec2(x*.06,az*2.)+7.))*.85); rough *= mix(1.,.6,trk);
      vec2 mc = vec2(floor(x/23.), floor((az-2.)/2.95)); vec2 mo = vec2((mc.x+.25+.5*hash21(mc))*23., 2.+(mc.y+.5)*2.95);
      float md = length(vec2(x,az)-mo);
      if(hash21(mc+9.) > .55 && md < .4){ alb = vec3(.06,.055,.05)*(.6+.6*step(.5,fract(md*13.))); rough = .25; pud = 0.; }
      // sarjeta com enxurrada e bocas de lobo
      if(!cross){
        float gz = smoothstep(12.9,13.7,az);
        pud = max(pud, gz*smoothstep(.25,.5,vnoise(vW.xz*vec2(.07,.5))));
        flow = vec2(vnoise(vec2(x*2.-uTime*1.6, az*9.))-.5, 0.)*gz*uRain;
        if(az > 13.5 && abs(mod(x+18.,36.)-18.) < .45) alb = vec3(.004);
      }
      float mark = 0.;
      for(int k=0;k<2;k++){ float lz = 4.95+2.95*float(k); mark = max(mark, smoothstep(.09,.055,abs(az-lz))*step(fract(x/12.),.34)); }
      mark = max(mark, smoothstep(.12,.08,abs(az-10.85)));
      if(!cross) mark = max(mark, smoothstep(.09,.055,abs(az-13.45)));
      alb = mix(alb, vec3(.5,.36,.04), smoothstep(.09,.055,abs(az-2.3))*.85);
      mark *= .45+.55*smoothstep(.2,.6,vnoise(vW.xz*3.));
      alb = mix(alb, vec3(.52), mark);
    } else if(az < 13.8){
      // faixa de pedestres e linha de retenção
      float mark = 0.;
      if(az < 13.6 && abs(di-10.) < 2.2) mark = step(fract(az),.5);
      if(az > 2.2 && az < 13.6 && abs(di-13.2) < .2) mark = 1.;
      mark *= .4+.6*smoothstep(.25,.6,vnoise(vW.xz*2.5));
      alb = mix(alb, vec3(.52), mark);
    }
  } else if(median){
    if(az < 1.5){
      alb = vec3(.34,.045,.035)*(.8+.4*n1);
      alb = mix(alb, vec3(.5), smoothstep(.06,.03,abs(az-1.32)));
      alb = mix(alb, vec3(.5,.4,.05), smoothstep(.06,.03,az)*step(fract(x/4.),.5));
    } else alb = vec3(.2)*(.8+.3*n3);
    rough = .55; pud = smoothstep(.57,.65,n2);
  } else if(park){
    alb = vec3(.04,.045,.028)*(.5+.9*n1); rough = 2.5; pud = smoothstep(.6,.68,n2)*.7; rk = .3;
    alb = mix(alb, vec3(.08,.05,.02)*(.5+hash21(floor(vW.xz*9.))), step(.72,vnoise(vW.xz*8.)));
  } else {
    // calçada: placas grandes de concreto moldado no local, com junta de dilatação em filete de latão
    vec2 sl = vW.xz/vec2(3.6,2.4); vec2 sf = fract(sl); float seam = smoothstep(.007,0.,min(min(sf.x,1.-sf.x)*3.6,min(sf.y,1.-sf.y)*2.4)/3.);
    alb = vec3(.15,.15,.155)*(.86+.2*hash21(floor(sl)))*(.9+.2*n3);
    alb *= 1.-.3*smoothstep(.5,.7,fbm(vW.xz*.5+3.));            // manchas escuras de uso
    if(plaza){
      // paralelepípedos de 11 cm em fiadas desencontradas, com tons e desgaste que não se repetem
      vec2 q = vW.xz/vec2(.2,.11); q.x += .5*mod(floor(q.y),2.) + .2*hash21(vec2(floor(q.y),3.)); vec2 qi = floor(q), qf = fract(q);
      float s2 = smoothstep(.1,0.,min(min(qf.x,1.-qf.x)*1.8,min(qf.y,1.-qf.y)))*(1.-clamp(fwidth(q.y)*1.6,0.,1.));
      float big = fbm(vW.xz*.09+9.), tone = hash21(qi);
      alb = mix(vec3(.062,.06,.062), vec3(.105,.1,.094), tone*tone)*(.7+.5*big)*(1.-.55*s2)*(.9+.2*n3);
      alb *= 1.-.3*smoothstep(.5,.75,fbm(vW.xz*.4+21.)); seam = 0.; rough = .6;
      // grandes desenhos curvos claros no piso do vão
      float arc = smoothstep(.1,.05,abs(fract(length(vW.xz-vec2(-8.,74.))/11.)-.5)) + smoothstep(.1,.05,abs(fract(length(vW.xz-vec2(30.,-8.))/13.)-.5));
      alb = mix(alb, alb*2.1+.02, clamp(arc,0.,1.)*.75*uTex);
    }
    alb = mix(alb, mix(alb*.45, vec3(.26,.19,.075), uTex), seam);
    if(az < 24. && !plaza){
      alb = mix(alb, vec3(.4,.31,.05), smoothstep(.22,.17,abs(az-19.6))*(.6+.4*step(.3,fract(x*4.)))*.8);
      // folhas caídas perto das árvores e da grade do parque
      bool pf2 = z < 0. && x > ${PARK[0].toFixed(1)} && x < ${PARK[1].toFixed(1)};
      float tx_ = abs(mod(x+16.,32.)-16.); float near = smoothstep(4.5,1.,length(vec2(tx_, az-21.))) + (pf2 ? step(z,-21.5)*.8 : 0.);
      float leaf = step(.86-.2*clamp(near,0.,1.), vnoise(vW.xz*11.))*clamp(near,0.,1.);
      alb = mix(alb, vec3(.085,.055,.02)*(.5+hash21(floor(vW.xz*11.))), leaf);
      if(!pf2) light *= mix(.6,1.,smoothstep(24.,21.6,az));      // sombra sob as marquises
    }
    rough = plaza ? .6 : .85; pud = smoothstep(.55,.63,n2)*.9;
  }
  pud *= smoothstep(.08,.6,uWet);
  // ---------- texturas fotográficas (Poly Haven, CC0): asfalto, concreto da calçada, pedra do vão, chão da mata ----------
  float tk = 1.;
  if(uTex > .5){
    vec3 tc, tn, ta;
    if(road || median){
      vec2 u1 = vW.xz/2.2, u2 = vec2(vW.z, -vW.x)/5.7 + 3.3; float bl = smoothstep(.35,.65,vnoise(vW.xz*.23));
      tc = mix(textureGrad(tAsf, u1, gx/2.2, gy/2.2).rgb, textureGrad(tAsf, u2, gx.yx/5.7, gy.yx/5.7).rgb, bl*.6)*9.6;      // duas escalas misturadas quebram a repetição
      tn = textureGrad(tAsfN, u1, gx/2.2, gy/2.2).rgb; ta = textureGrad(tAsfA, u1, gx/2.2, gy/2.2).rgb;
    } else if(park){
      tc = textureGrad(tPark, vW.xz/3., gx/3., gy/3.).rgb*vec3(3.3,3.9,5.5); tn = vec3(.5,.5,1.); ta = vec3(1.,1.,0.);
    } else if(plaza){
      tc = textureGrad(tCob, vW.xz/1.5, gx/1.5, gy/1.5).rgb*3.7; tn = textureGrad(tCobN, vW.xz/1.5, gx/1.5, gy/1.5).rgb; ta = textureGrad(tCobA, vW.xz/1.5, gx/1.5, gy/1.5).rgb;
    } else {
      vec2 u1 = vW.xz/2.6; vec3 c1 = textureGrad(tCon, u1, gx/2.6, gy/2.6).rgb;
      tc = vec3(dot(c1, vec3(.33,.45,.22)))*vec3(1.,1.,1.03)*4.3; tc = mix(tc, c1*4.3, .25);        // concreto cinza, só um resto do tom da foto
      tn = textureGrad(tConN, u1, gx/2.6, gy/2.6).rgb; ta = textureGrad(tConA, u1, gx/2.6, gy/2.6).rgb;
    }
    alb *= tc*mix(.6, 1., ta.r);
    vec3 nn = tn*2.-1.; N = normalize(vec3(nn.x*1.25, nn.z, nn.y*1.25));
    tk = .55 + ta.g*.75;
    // o relevo da foto pega a luz dos postes e do sol
    light += (lampLight(vW,N) - lampLight(vW,vec3(0.,1.,0.)))*.5 + (sunLight(N) - sunLight(vec3(0.,1.,0.)))*shG;
  }
  light *= 1.-.8*occ;
  vec2 micro = vec2(vnoise(vW.xz*9.), vnoise(vW.xz*9.+31.)) - .5;
  vec2 rip = flow*.6; if(dist < 70. && uRain > .03) rip += ripples(vW.xz, uTime)*pud*smoothstep(70.,15.,dist)*smoothstep(0.,.4,uRain);
  float wr = mix(rough*tk*mix(1.9,1.,uWet), .03, pud);
  vec2 uv = vUv.xy/vUv.w + micro*wr*.03 + rip*.014 + N.xz*(.03*(1.-pud)*uTex);      // o grão do asfalto quebra o reflexo, como no asfalto molhado de verdade
  float jit = .35 + .3*fract(52.9829189*fract(dot(floor(gl_FragCoord.xy), vec2(.06711056,.00583715))));
  float spread = wr*.1;
  vec3 seco = ambiente(vW, normalize(vec3(-Vv.x, max(Vv.y, .05), -Vv.z)))*1.05, refl = seco; float ws = 0.;      // no seco o asfalto só pega a claridade do horizonte
  if(uEspelho > .002){ refl = vec3(0.);
  for(int i=0;i<12;i++){ if(i>=uTaps) break;
    float o = (float(i)+jit)/float(uTaps)*2.-1.; float w = exp(-o*o*2.4);
    refl += min(texture2D(tDiffuse, uv + vec2(o*spread*.1, o*spread)).rgb, vec3(6.))*w; ws += w;
  }
  refl = mix(seco, refl/ws, uEspelho); }
  float fres = mix(.1, 1., pow(1.-cosT, 3.));
  float rs = fres*mix(.55, 1., pud)*rk*(1.-.6*occ)*mix(.1,1.,uWet);
  alb *= mix(1.25, mix(.7, .42, pud), uWet);
  vec3 col = alb*light + refl*rs;
  gl_FragColor = vec4(mix(col, uFogColor, fogAmt(dist)), 1.);
}`;

export function makeGround(scene){
  const ground = new Reflector(new THREE.PlaneGeometry(1460, 216), {
    textureWidth: 1024, textureHeight: 512, clipBias: 0.003,
    shader: {
      uniforms: {
        color: { value: null }, tDiffuse: { value: null }, textureMatrix: { value: null },
        uTime: { value: 0 }, uCam: { value: new THREE.Vector3() }, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uWet: U.wet, uRain: U.rain, ...ENVU(),
        uCars: { value: Array.from({ length: NCARS }, () => new THREE.Vector4()) }, uCarCount: { value: NCARS }, uTaps: { value: 8 }, uEspelho: { value: 1 }, uFlash: { value: 0 },
        uLed: { value: new THREE.Color() },
        uSt: { value: STREETS.map(([x, hw, sd]) => new THREE.Vector3(x, hw, sd)) }, uXs: { value: XS },
      },
      vertexShader: `uniform mat4 textureMatrix; varying vec4 vUv; varying vec3 vW; varying float vNy;
        void main(){ vUv = textureMatrix*vec4(position,1.); vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vNy = 1.; gl_Position = projectionMatrix*viewMatrix*w; }`,
      fragmentShader: FRAG,
    },
  });
  // desenhado por último entre os opacos: o que estiver escondido por prédios e calçadas nem chega a ser sombreado
  ground.rotateX(-Math.PI / 2); ground.position.set(370, 0, -38); ground.frustumCulled = false; ground.renderOrder = 9; ground.updateMatrixWorld(); scene.add(ground);
  const GU = ground.material.uniforms; GU.uLed = U.led; Object.assign(GU, { uFogColor: U.fogColor, uFogDensity: U.fogDensity, uWet: U.wet, uRain: U.rain }, ENVU());
  { const A = pbr('tex/asfalto'), C = pbr('tex/concreto'), K = pbr('tex/paralelepipedo');
    Object.assign(GU, { tAsf: { value: A.c }, tAsfN: { value: A.n }, tAsfA: { value: A.a }, tCon: { value: C.c }, tConN: { value: C.n }, tConA: { value: C.a }, tCob: { value: K.c }, tCobN: { value: K.n }, tCobA: { value: K.a }, tPark: { value: tex('tex/folhagem/cor.jpg', true) }, uTex: U.tex }); }

  // Calçadas (15 cm) e canteiro com ciclovia (18 cm): lajes de verdade que usam o mesmo reflexo do asfalto.
  // Ficam na camada 2 para não entrarem na imagem refletida. As ruas transversais interrompem as lajes.
  const slabs = [];
  const slab = (x0, x1, z0, z1, h) => { if (x1 - x0 < .5) return; const g = new THREE.BoxGeometry(x1 - x0, h, z1 - z0); g.translate((x0 + x1) / 2, h / 2, (z0 + z1) / 2); slabs.push(g); };
  const segments = (cuts) => { const out = []; let a = -360, fim = 1100; for (const [c0, c1] of cuts.sort((p, q) => p[0] - q[0])){ out.push([a, c0]); a = c1; } out.push([a, fim]); return out; };
  for (const s of [-1, 1]){
    const cuts = STREETS.filter(([, , sd]) => sd === 0 || sd === s).map(([x, hw]) => [x - hw, x + hw]);
    for (const [a, b] of segments(cuts)) s > 0 ? slab(a, b, L.CURB, 70, L.SWH) : slab(a, b, -146, -L.CURB, L.SWH);
  }
  for (const [a, b] of segments(XS.map((X) => [X - 13.5, X + 13.5]))) slab(a, b, -L.MED, L.MED, L.MEDH);
  const slabMat = new THREE.ShaderMaterial({
    uniforms: Object.assign({}, GU, { uGroundInv: { value: ground.matrixWorld.clone().invert() } }),
    vertexShader: `uniform mat4 textureMatrix, uGroundInv; varying vec4 vUv; varying vec3 vW; varying float vNy;
      void main(){ vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vNy = normal.y; vUv = textureMatrix*(uGroundInv*vec4(w.x,0.,w.z,1.)); gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: FRAG,
  });
  const sm = new THREE.Mesh(mergeGeometries(slabs), slabMat); sm.layers.set(2); sm.frustumCulled = false; sm.matrixAutoUpdate = false; sm.renderOrder = 8; scene.add(sm);
  return { ground, GU };
}
