// Peças compartilhadas: medidas da avenida, ruído, luz dos postes, neblina e ajudantes de geometria.
import * as THREE from 'three';
export { THREE };

export function rng(seed){ return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export const R = rng(1578);
export const pick = (a) => a[Math.floor(R() * a.length)];
export function cv(w, h){ const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
export function tx(c, repeat = true){ const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; }

// Medidas em metros (1 unidade = 1 m). Sentido +x = Paraíso -> Consolação; z<0 = lado ímpar (Jardins).
// Fontes: canteiro central de 4 m com ciclovia elevada 18 cm; 8 faixas, 2 delas de ônibus (Prefeitura de SP, 2015).
export const L = {
  MED: 2.0, CURB: 13.8, BL: 24, LANE: 2.95, LANES: [3.475, 6.425, 9.375, 12.325],
  LAMPZ: 12.0, LAMPH: 10.4, SWH: 0.15, MEDH: 0.18, XMAX: 340, FENCE: -24.6,
};
// Ruas transversais tiradas das lacunas entre os prédios do OpenStreetMap: [x do eixo, meia largura, lado (0 = os dois)]
export const STREETS = [[-52.5, 6.5, 0], [127, 6.5, 0], [261, 8, 0], [-189, 7, -1], [-151, 7, 1], [-238, 5, 1], [45, 6, 1], [319, 8, 1]];
export const XS = [-52.5, 127, 261];              // cruzamentos com semáforo e faixa de pedestres
export const PARK = [-45, 118];                   // frente do Parque Trianon
export const MASP = { x0: -35, x1: 35, z0: 17, z1: 47, f1: 22.5, f2: 40.5 };
export const inStreet = (x, side) => STREETS.some(([sx, hw, sd]) => Math.abs(x - sx) < hw && (sd === 0 || sd === side));
export const crossDist = (x) => Math.min(...XS.map((X) => Math.abs(x - X)));
// altura do piso: pista, calçada ou canteiro
export function groundH(x, z){
  const az = Math.abs(z);
  if (az <= L.MED && crossDist(x) >= 13.5) return L.MEDH;
  if (az > L.CURB && !inStreet(x, Math.sign(z))) return L.SWH;
  return 0;
}

export const NOISE = /* glsl */`
float hash21(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float vnoise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(hash21(i),hash21(i+vec2(1.,0.)),f.x), mix(hash21(i+vec2(0.,1.)),hash21(i+vec2(1.,1.)),f.x), f.y); }
float fbm(vec2 p){ float a=.5, s=0.; for(int i=0;i<4;i++){ s+=a*vnoise(p); p=p*2.03+17.; a*=.5; } return s; }
`;
// Postes a cada 32 m dos dois lados, calculados no shader: luz "infinita" e barata.
export const LAMP = /* glsl */`
const vec3 LAMP_COL = vec3(1.0, 0.9, 0.78);
vec3 lampSide(vec3 P, vec3 N, float side, float useN){
  float lx = floor(P.x/32. + .5)*32.;
  vec3 d = vec3(lx, 10.3, side*12.0) - P; float d2 = dot(d,d); vec3 l = d*inversesqrt(d2);
  float ndl = mix(1.0, max(dot(N,l), 0.0), useN);
  float spot = smoothstep(-0.05, 0.65, l.y);
  return LAMP_COL * (ndl*spot*300.0/(d2+34.0));
}
vec3 lampLight(vec3 P, vec3 N){ return lampSide(P,N,1.,1.) + lampSide(P,N,-1.,1.); }
vec3 lampGlow(vec3 P){ return lampSide(P,vec3(0.,1.,0.),1.,0.) + lampSide(P,vec3(0.,1.,0.),-1.,0.); }
`;
// O painel de LED da FIESP colore o entorno.
export const LEDG = /* glsl */`
uniform vec3 uLed;
vec3 ledLight(vec3 P, vec3 N){
  vec3 d = vec3(-268.5, 50., -43.) - P; float d2 = dot(d,d); vec3 l = d*inversesqrt(d2);
  return uLed * max(dot(N,l), 0.) * smoothstep(-46., -30., P.z) * (2600./(d2+900.));
}
`;
export const FOGU = /* glsl */`
uniform vec3 uFogColor; uniform float uFogDensity;
float fogAmt(float d){ return 1.0 - exp(-uFogDensity*uFogDensity*d*d); }
`;

export const FOG = new THREE.Color(0.145, 0.097, 0.074);
export const U = {
  time: { value: 0 }, fogColor: { value: FOG.clone() }, fogDensity: { value: 0.0046 },
  flash: { value: 0 }, cam: { value: new THREE.Vector3() }, pscale: { value: 600 },
  led: { value: new THREE.Color(0.2, 0.2, 0.6) },
};

// Materiais padrão recebem a luz dos postes, a cor do LED e a neblina por altura.
export function lit(m, hook){
  m.onBeforeCompile = (s) => {
    s.uniforms.uLed = U.led;
    s.vertexShader = s.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vLW; varying vec3 vLN;')
      .replace('#include <project_vertex>', `#include <project_vertex>
        vec4 lw = vec4(transformed,1.0); vec3 ln = objectNormal;
        #ifdef USE_INSTANCING
          lw = instanceMatrix*lw; ln = mat3(instanceMatrix)*ln;
        #endif
        vLW = (modelMatrix*lw).xyz; vLN = normalize(mat3(modelMatrix)*ln);`);
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vLW; varying vec3 vLN;\n' + LAMP + LEDG)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        totalEmissiveRadiance += diffuseColor.rgb * (lampLight(vLW, normalize(vLN))*0.32 + ledLight(vLW, normalize(vLN)));`)
      .replace('#include <fog_fragment>', `#include <fog_fragment>
        #ifdef USE_FOG
          gl_FragColor.rgb = mix(gl_FragColor.rgb, fogColor, smoothstep(115.,205.,vLW.y)*.96);
        #endif`);
    if (hook) hook(s);
  };
  return m;
}
export const std = (o, hook) => lit(new THREE.MeshStandardMaterial(o), hook);
export const glow = (r, g, b, o = {}) => new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b), ...o });

// Listas de geometria por material (poucos draw calls), caixas de colisão e pontos de luz.
export const G = {}, boxes = [], halos = [], trees = [], stops = [], lamps = [];
export function add(key, g, x = 0, y = 0, z = 0, ry = 0){ if (ry) g.rotateY(ry); g.translate(x, y, z); (G[key] ||= []).push(g); return g; }
export const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
export const cyl = (r1, r2, h, n = 8) => new THREE.CylinderGeometry(r1, r2, h, n);
export const halo = (x, y, z, r, g, b, size, blink = 0) => halos.push([x, y, z, r, g, b, size, blink]);
