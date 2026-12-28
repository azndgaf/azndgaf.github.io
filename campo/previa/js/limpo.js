// Trava contra ponto inválido. Um ponto NaN, infinito ou gigante vira um quadrado preto depois do brilho (na v63 apagou a tela).
// SEGURO: funções que nunca devolvem inválido. limpaShader / limpa: última linha do material, tira o inválido e corta o gigante, que o filtro antigo deixava passar
// e virava infinito na imagem de meia precisão. ?teste=nan pinta de rosa o que foi pego.
export const SEGURO = /* glsl */`
#ifndef SEGURO_OK
#define SEGURO_OK
vec3 nOk(vec3 v){ float l = dot(v, v); return l > 1e-20 && l < 1e20 ? v*inversesqrt(l) : vec3(0., 0., 1.); }
vec3 nOk(vec3 v, vec3 r){ float l = dot(v, v); return l > 1e-20 && l < 1e20 ? v*inversesqrt(l) : r; }
float pOk(float x, float k){ return pow(clamp(x, 1e-6, 1e6), k); }
vec3 pOk(vec3 x, vec3 k){ return pow(clamp(x, vec3(1e-6), vec3(1e6)), k); }
float rOk(float x){ return sqrt(max(x, 0.)); }
#endif
`;
const VE = typeof location !== 'undefined' && new URLSearchParams(location.search).get('teste') === 'nan';
const FIM = `{ uvec4 btL = floatBitsToUint(gl_FragColor) & 0x7fffffffu; bvec4 rL = greaterThanEqual(btL, uvec4(0x7f800000u)); if (any(rL)) gl_FragColor = vec4(${VE ? '50., 0., 50.' : '.03, .032, .035'}, 1.); gl_FragColor = clamp(gl_FragColor, vec4(0.), vec4(60., 60., 60., 1.)); }\n`;
export function limpaShader(s){ const f = s.fragmentShader, i = f.lastIndexOf('}'); s.fragmentShader = f.slice(0, i) + '\n' + FIM + f.slice(i); }
/** veste o material por fora de tudo o que já foi posto nele. Chame depois de todos os outros; repetir não faz mal enquanto ninguém vestir por cima */
const JA = new WeakSet();      // a trava e a ultima linha do shader: quem veste depois mexe acima dela, entao uma vez basta (copia de material nao herda)
export function limpa(m){ if (Array.isArray(m)) return m.map(limpa); if (!m || m.isShaderMaterial || m.isRawShaderMaterial || m.onBeforeCompile._limpo || JA.has(m)) return m; JA.add(m); const ob = m.onBeforeCompile, ck = m.customProgramCacheKey, propria = Object.prototype.hasOwnProperty.call(m, 'customProgramCacheKey'), chave = propria ? null : ob.toString();
  m.onBeforeCompile = function (s, r){ ob.call(m, s, r); limpaShader(s); }; m.onBeforeCompile._limpo = true; m.customProgramCacheKey = () => { const k = propria ? ck.call(m) : chave; return k.endsWith('rua') && k !== 'rua' ? k.slice(0, -3) + '|limporua' : k + '|limpo'; }; m.needsUpdate = true; return m; }
