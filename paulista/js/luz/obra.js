// Encaixe da Obra (campo/obra) na luz do jogo. Uso, no lugar das linhas soltas que estavam em masp.html:
//   const obra = await criaObra({ THREE, scene, base, dados, lit });   vesteLuz(THREE, obra);            // antes do obra.aquece()
//   ... quando obra.pronta(camera.position): const lo = ligaObra(luz, obra, luzes); luz.assa(); await luz.assado(url de dados/masp)
//   por quadro, depois de obra.atualiza(): lo.passo();
// luzes: dados/masp-luzes.json (postes, spots do vão e vitrines da Obra), para acenderem e rebaterem à noite.
export function vesteLuz(THREE, obra){
  for (const m of [obra.mat.opaco, obra.mat.recorte]){ const velho = m.onBeforeCompile, chave = m.customProgramCacheKey.bind(m);
    m.onBeforeCompile = (s, r) => { velho.call(m, s, r); let f = s.fragmentShader; const troca = (a, b) => { if (!f.includes(a)) console.warn('Luz x Obra: trecho mudou: ' + a.slice(0, 40)); f = f.replace(a, b); };
      // canto e dobra: a sombra de perto que a Obra calcula também escurece a luz rebatida
      troca('ambiente(vLW, normalize(vLN))*mix(.7,1.,uDay)', 'ambiente(vLW, normalize(vLN))*mix(.7,1.,uDay)*mix(1., oAO, .85)');
      // folha: menos amarelo e menos saturada, mais escura por dentro da copa (vOA.z = 0 no miolo)
      troca('diffuseColor.rgb = oAlb;', 'if(int(vOM.x + .5) == 8 && oAlb.g > oAlb.r*1.02 && oAlb.g > oAlb.b*1.5){ float lf = dot(oAlb, vec3(.25, .65, .1)); oAlb = mix(vec3(lf)*vec3(.9, 1.04, .8), oAlb, .62)*vec3(.74, .88, .92)*mix(.5, 1., clamp(vOA.z, 0., 1.)); oEmi *= vec3(.55, .62, .8); } { int tE = int(vOM.x + .5); if(tE == 1 || tE == 5) oEmi *= mix(1., .4, uDay); } diffuseColor.rgb = oAlb;      // de dia a sala acesa perde para a rua: a câmera é uma só');
      // à noite quem ilumina é a grade de luzes do jogo; a conta própria da Obra sai para não somar em dobro. Janela, vitrine e lâmpada continuam acesas por obra.ambiente({ noite })
      troca('L = L*obNoite;', 'L = vec3(0.);');
      s.fragmentShader = f; }; m.customProgramCacheKey = () => chave() + 'luz'; m.needsUpdate = true; } }
export function ligaObra(luz, obra, luzes){
  const corte = obra.mat.sombraRecorte.clone(); corte.uniforms = obra.mat.sombraRecorte.uniforms; corte.colorWrite = false; let trocas = -1, filhos = -1; if (luzes) luz.fixa('obra', luzes);
  return { passo(){ const g = obra.grupo; if (g.children.length !== filhos){ filhos = g.children.length; g.traverse((o) => { if (o.material === obra.mat.recorte) o.userData.matSombra = corte; }); luz.sombra.varre(); }
    if (obra.medidas.trocas !== trocas){ trocas = obra.medidas.trocas; for (const c of luz.sombra.casc) if (!c.vivo) c.pronto = false; } }, solta(){ luz.fixa('obra', []); } }; }
