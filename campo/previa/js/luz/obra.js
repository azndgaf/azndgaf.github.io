// Encaixe da Obra (campo/obra) na luz do jogo. Uso, no lugar das linhas soltas que estavam em masp.html:
//   const obra = await criaObra({ THREE, scene, base, dados, lit });   vesteLuz(THREE, obra);            // antes do obra.aquece()
//   ... quando obra.pronta(camera.position): const lo = ligaObra(luz, obra, luzes); luz.assa(); await luz.assado(url de dados/masp)
//   por quadro, depois de obra.atualiza(): lo.passo();
// luzes: dados/masp-luzes.json (postes, spots do vão e vitrines da Obra), para acenderem e rebaterem à noite.
// chao (opcional): o ground e o GU do jogo. Com eles a pista e a calçada da Obra leem o mesmo reflexo plano do asfalto antigo, com poça, pingo e borrão.
const MOLHA = /* glsl */`
uniform sampler2D tEsp; uniform mat4 uEspM; uniform float uEspelho, uWetE, uChuE;
vec2 pingos(vec2 p, float t){ vec2 a = vec2(0.); for(int k = 0; k < 2; k++){ vec2 q = p*(k == 0 ? 1.7 : 2.9) + float(k)*13.7, id = floor(q), f = fract(q); float h = oh(id); vec2 c = vec2(oh(id + 1.7), oh(id + 5.3))*.6 + .2, d = f - c; float v = fract(t*(.9 + h*.7) + h*9.), r = length(d); a += d/(r + 1e-4)*sin(42.*(r - v*.45))*smoothstep(.07, 0., abs(r - v*.45))*(1. - v); } return a; }
vec4 espelhoPlano(vec3 P, vec3 Nf, float poca, float d, float cosT){ vec2 g = vec2(on2(P.xz*9.), on2(P.xz*9. + 31.)) - .5, rip = vec2(0.); if(d < 60. && uChuE > .03) rip = pingos(P.xz, obTempo)*(.25 + .75*poca)*smoothstep(60., 15., d)*smoothstep(0., .4, uChuE);
  float wr = mix(.62, .05, poca), jit = .35 + .3*fract(52.9829189*fract(dot(gl_FragCoord.xy, vec2(.06711056, .00583715)))); vec4 e = uEspM*vec4(P, 1.); vec2 uv = e.xy/e.w + g*wr*.03 + rip*.014 + Nf.xz*.03*(1. - poca); vec3 s = vec3(0.); float n = 0.;
  for(int i = 0; i < 8; i++){ float o = (float(i) + jit)/4. - 1., w = exp(-o*o*2.4); s += min(texture2D(tEsp, uv + vec2(o*.1, o)*wr*.1).rgb, vec3(6.))*w; n += w; } return vec4(s/n, mix(.1, 1., pow(1. - cosT, 3.))*mix(.55, 1., poca)*uWetE*uEspelho); }
`;
export function vesteLuz(THREE, obra, chao){
  const E = chao && { tEsp: { value: null }, uEspM: { value: new THREE.Matrix4() }, uEspelho: chao.GU.uEspelho, uWetE: chao.GU.uWet, uChuE: chao.GU.uRain }; if (E){ const g = chao.ground, inv = new THREE.Matrix4().copy(g.matrixWorld).invert(), nada = new THREE.DataTexture(new Uint8Array(4), 1, 1); nada.needsUpdate = true; E.tEsp.value = nada; const base = g.onBeforeRender; let dentro = false;
    // o espelho é desenhado no meio do quadro: enquanto isso a Obra não pode ler a textura em que está sendo desenhada
    g.onBeforeRender = function (...a){ if (dentro) return; dentro = true; E.tEsp.value = nada; try { base.apply(this, a); } finally { dentro = false; } if (E.uEspelho.value > .002){ E.tEsp.value = g.getRenderTarget().texture; E.uEspM.value.copy(chao.GU.textureMatrix.value).multiply(inv); } }; }
  for (const m of [obra.mat.opaco, obra.mat.recorte]){ const velho = m.onBeforeCompile, chave = m.customProgramCacheKey.bind(m);
    m.onBeforeCompile = (s, r) => { velho.call(m, s, r); let f = s.fragmentShader; const troca = (a, b) => { if (!f.includes(a)) console.warn('Luz x Obra: trecho mudou: ' + a.slice(0, 40)); f = f.replace(a, b); };
      // canto e dobra: a sombra de perto que a Obra calcula também escurece a luz rebatida
      troca('ambiente(vLW, normalize(vLN))*mix(.7,1.,uDay)', 'ambiente(vLW, normalize(vLN))*mix(.7,1.,uDay)*mix(1., oAO, .85)');
      // folha: menos amarelo e menos saturada, mais escura por dentro da copa (vOA.z = 0 no miolo)
      troca('diffuseColor.rgb = oAlb;', 'if(int(vOM.x + .5) == 8 && oAlb.g > oAlb.r*1.02 && oAlb.g > oAlb.b*1.5){ float lf = dot(oAlb, vec3(.25, .65, .1)); oAlb = mix(vec3(lf)*vec3(.9, 1.04, .8), oAlb, .62)*vec3(.74, .88, .92)*mix(.5, 1., clamp(vOA.z, 0., 1.)); oEmi *= vec3(.55, .62, .8); } diffuseColor.rgb = oAlb;');
      // à noite quem ilumina é a grade de luzes do jogo; a conta própria da Obra sai para não somar em dobro. Janela, vitrine e lâmpada continuam acesas por obra.ambiente({ noite })
      troca('L = L*obNoite;', 'L = vec3(0.);');
      if (E){ Object.assign(s.uniforms, E); troca('vec3 oluz(', MOLHA.replace(/\$/g, '$$$$') + 'vec3 oluz(');
        troca('#include <opaque_fragment>', 'if(uEspelho > .002 && vLN.y > .8 && vLW.y < .5 && vOM.x > 1.5 && vOM.x < 6.5){ vec3 vq = cameraPosition - vLW; float dq = length(vq); vec4 es = espelhoPlano(vLW, normalize((vec4(normal, 0.)*viewMatrix).xyz), clamp(oPoca, 0., 1.), dq, clamp(vq.y/dq, 0., 1.)); outgoingLight = max(outgoingLight - reflectedLight.indirectSpecular*.8*uEspelho, vec3(0.))*mix(1., mix(.62, .38, clamp(oPoca, 0., 1.)), uWetE*uEspelho) + es.rgb*es.a;      /* asfalto molhado escurece */ }\n#include <opaque_fragment>'); }
      s.fragmentShader = f; }; m.customProgramCacheKey = () => chave() + 'luz'; m.needsUpdate = true; } }
export function ligaObra(luz, obra, luzes){
  const corte = obra.mat.sombraRecorte.clone(); corte.uniforms = obra.mat.sombraRecorte.uniforms; corte.colorWrite = false; let trocas = -1, filhos = -1; if (luzes) luz.fixa('obra', luzes);
  return { passo(){ const g = obra.grupo; if (g.children.length !== filhos){ filhos = g.children.length; g.traverse((o) => { if (o.material === obra.mat.recorte) o.userData.matSombra = corte; if (o.isMesh && (o.material === obra.mat.recorte || o.material === obra.mat.opaco)) o.layers.enable(0); }); luz.sombra.varre(); }
    if (obra.medidas.trocas !== trocas){ trocas = obra.medidas.trocas; for (const c of luz.sombra.casc) if (!c.vivo) c.pronto = false; } }, solta(){ luz.fixa('obra', []); } }; }
