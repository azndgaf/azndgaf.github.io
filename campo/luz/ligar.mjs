// Liga a luz no jogo: copia os módulos para paulista/js/luz/ e troca os trechos certos dos arquivos da v60 em diante.
//   node campo/luz/ligar.mjs /caminho/paulista           (muda os arquivos no lugar; --ver só confere)
// Cada troca é por texto. Se a versão nova tiver mudado um trecho, o script diz qual e não grava nada: aí é ajustar à mão aquela linha.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), P = path.resolve(process.argv[2] || 'paulista'), VER = process.argv.includes('--ver');
const T = [
  // ---- shared.js: o GLSL de luz passa a vir de luz.js, com os mesmos nomes de função
  ['shared.js', 'import', "import { QUADRAS } from './quadras.js", (m) => "import { GLSL_LUZ, ULUZ } from './luz/luz.js';\n" + m],
  ['shared.js', 'LAMP', /export const LAMP = \/\* glsl \*\/`[\s\S]*?\n`;\n/, () => 'export const LAMP = GLSL_LUZ;\n'],
  ['shared.js', 'ENVU', /export const ENVU = \(\) => \(\{ [^}]*\}\);/, () => 'export const ENVU = () => ({ uLampOn: U.lampOn, uDay: U.day, uSunDir: U.sunDir, uSunCol: U.sunCol, uAmb: U.amb, uShOn: U.shOn, ...ULUZ });'],
  ['shared.js', 'lit', '(sunLight(normalize(vLN))*.7*(shSunL = sunShadow(vLW)) + uAmb*mix(.35,.9,normalize(vLN).y*.5+.5))*uDay)', () => 'sunLight(normalize(vLN))*.7*(shSunL = sunShadow(vLW, normalize(vLN)))*uDay + ambiente(vLW, normalize(vLN))*mix(.7,1.,uDay))'],
  ['shared.js', 'reflexo e céu só onde se vê o céu', 'reflectedLight.directDiffuse *= shSunL; reflectedLight.directSpecular *= shSunL;', (m) => m + `
        { // o mapa de ambiente do three.js ilumina tudo com o céu inteiro, até embaixo de laje: a parte difusa sai (quem cuida é ambiente()) e o brilho só fica onde o reflexo alcança o céu
          vec3 Vr = normalize(cameraPosition - vLW), Nr = normalize(vLN); if (dot(Vr, Nr) < 0.) Nr = -Nr; float oE = clamp(dot(ambiente(vLW, reflect(-Vr, Nr)), vec3(.333))/(dot(uAmb, vec3(.333))*.8 + .02), .06, 1.);
          reflectedLight.indirectDiffuse = vec3(0.); reflectedLight.indirectSpecular *= oE;
          #ifdef USE_CLEARCOAT
            clearcoatSpecularIndirect *= oE;
          #endif
        }`],
  // ---- city.js: fachadas, folhas e troncos
  ['city.js', 'reflexo do vidro (uniforms)', /    tEnvN: \{ value: hdr\([^\n]*\n/, () => '    tPano: PANO,\n'],
  ['city.js', 'reflexo do vidro (sampler)', 'uniform sampler2D tEnvN, tEnvO, tEnvS, tWcon', () => 'uniform sampler2D tPano, tWcon'],
  ['city.js', 'reflexo do vidro (função)', /    vec3 skyRef\(vec3 r\)\{[\s\S]*?return c; \}\n/, () => `    vec3 skyRef(vec3 r){ vec3 c = min(textureLod(tPano, equi(vec3(r.x, max(r.y, .01), r.z)), 1.5).rgb, vec3(6.)); vec3 rua = uAmb*.22 + uSunCol*max(uSunDir.y, 0.)*.05 + vec3(.07,.074,.082)*uLampOn; return mix(rua, c, smoothstep(-.04, .05, r.y)); }\n`],
  ['city.js', 'PANO', 'const facadeMat = new THREE.ShaderMaterial({', (m) => 'export const PANO = { value: null };      // panorama do céu (js/luz/ceu.js)\n' + m],
  ['city.js', 'luz da fachada', 'uAmb*mix(.5,1.35,N.y*.5+.5) + sunLight(N)*sunShadow(vW + N*.12)', () => 'ambiente(vW, N)*1.1 + sunLight(N)*sunShadow(vW, N)'],
  ['city.js', 'ganho de dia', 'light *= mix(1., 3., uDay);', () => 'light *= mix(1., 1.9, uDay);'],
  ['city.js', 'sol no vidro', 'uSunCol*pow(max(dot(Rg,uSunDir),0.),220.)*1.5', () => 'uSunCol*pow(max(dot(Rg,uSunDir),0.),420.)*3.*sunShadow(vW, N)'],
  ['city.js', 'teto', 'col = vec3(.04,.034,.027)*(.4+.6*exp(-max(vW.y,0.)/6.))*(1.+7.*uDay);', () => 'col = vec3(.3,.29,.27)*light*.5;'],
  ['city.js', 'espelho no alfa', 'gl_FragColor = vec4(mix(col,uFogColor,fg),1.);\n    }`,', () => 'gl_FragColor = vec4(mix(col,uFogColor,fg), 1. - espK*(1. - fg));\n    }`,'],
  ['city.js', 'espelho no alfa (vidro)', 'col = mix(wall, glass, win);', (m) => m + ' espK = win*(1.-kd)*.9;'],
  ['city.js', 'espelho no alfa (começo)', 'vec3 col;\n      if(style == 8){', () => 'vec3 col; float espK = 0.;\n      if(style == 8){'],
  ['city.js', 'folhas', 'vec3 light = uAmb*(.55+.75*max(N.y,0.)) + uSunCol*(max(sn_,0.)*.55 + max(-sn_,0.)*.16)', () => 'float shF = uDay > .01 ? sunShadow(w.xyz + uSunDir*.9, N) : 1.; vec3 light = ambiente(w.xyz, normalize(N + vec3(0.,.6,0.)))*1.25 + uSunCol*shF*(max(sn_,0.)*.62 + max(-sn_,0.)*.3)'],
  ['city.js', 'troncos', 'uAmb*(.5+.6*max(N.y,0.)) + sunLight(N)*.8*sunShadow(w.xyz + N*.3)', () => 'ambiente(w.xyz, N) + sunLight(N)*.8*sunShadow(w.xyz, N)'],
  ['city.js', 'miolo da copa', 'woodMat(.012, .03, .014)', () => 'woodMat(.019, .04, .016)'],
  ['city.js', 'sombra das copas', "    updateTrees({ x: 0, y: 99, z: 0 }, 45);", (m) => "    scene.userData.folhasSombra = { geo: leafG, M: TM, mapa: leafU.uLeaf.value };\n" + m],
  // ---- ground.js
  ['ground.js', 'luz do chão', '(uAmb*mix(.42,1.,uDay) + sunLight(N)*shG)*(1.-.62*vao*uDay*(1.-uShOn))', () => '(ambiente(vW, N) + sunLight(N)*shG)'],
  ['ground.js', 'sombra do sol', 'float shG = sunShadow(vW);', () => 'float shG = sunShadow(vW, vec3(0.,1.,0.));'],
  ['ground.js', 'farol agora é da grade', /      hl \+= vec3\(\.95,\.97,1\.\)\*smoothstep\([^\n]*\n/, () => ''],
  ['ground.js', 'grão que piscava no reflexo', 'hash21(gl_FragCoord.xy + fract(uTime)*91.)', () => '.35 + .3*fract(52.9829189*fract(dot(floor(gl_FragCoord.xy), vec2(.06711056,.00583715))))'],
  ['ground.js', 'reflexo sem pontilhado', 'float w = exp(-o*o*2.4);\n    refl += texture2D(tDiffuse, uv + vec2(o*spread*.1, o*spread)).rgb*w;', () => 'float w = exp(-o*o*2.4);\n    refl += min(texture2D(tDiffuse, uv + vec2(o*spread*.1, o*spread)).rgb, vec3(6.))*w;'],
  ['ground.js', 'brilho do piso seco só do que ele enxerga', 'vec3 refl = uFogColor; float ws = 0.;', () => 'vec3 seco = ambiente(vW, normalize(vec3(-Vv.x, max(Vv.y, .05), -Vv.z)))*1.05, refl = seco; float ws = 0.;'],
  ['ground.js', 'brilho do piso seco (mistura)', 'refl = mix(uFogColor, refl/ws, uEspelho);', () => 'refl = mix(seco, refl/ws, uEspelho);'],
  // ---- gente.js: luz e dublê de sombra
  ['gente.js', 'luz das pessoas', '(sunLight(n)*1.05*sh + uAmb*(mix(.35, .9, n.y*.5 + .5) + .12))*uDay', () => 'sunLight(n)*sh*uDay + ambiente(w, n)*mix(.5, 1.05, uDay)'],
  ['gente.js', 'dublê de sombra', "m.frustumCulled = false; m.userData.part = 'pedestres'; m.visible = false; scene.add(m); return { m, g, at, n: 0, nr: 0 }; };", (m) => "m.userData.matSombra = new THREE.ShaderMaterial({ uniforms: { ...comum, tInd: { value: tInd } }, vertexShader: VERT.replace(/float sh = [\\s\\S]*?vF = [^;]*; gl_Position/, 'vL = vec3(0.); vF = 0.; gl_Position'), fragmentShader: 'void main(){ gl_FragColor = vec4(1.); }', side: THREE.DoubleSide, colorWrite: false }); " + m],
  // ---- atmos.js: o céu antigo sai
  ['atmos.js', 'céu antigo', "sky.userData.part = 'ceu'; scene.add(sky);", () => "sky.userData.part = 'ceu';"],
  // ---- env.js: cores e posição do sol passam por Luz.deriva
  ['env.js', 'gancho', 'function derive(s){', () => 'let LUZ = null, dataCena = null; export const ligaLuz = (l) => { LUZ = l; };\nfunction derive(s){ const o = derive0(s); return LUZ ? LUZ.deriva(s, o, dataCena || new Date()) : o; }\nfunction derive0(s){'],
  ['env.js', 'hora ao vivo', 'function liveTarget(){ const now = agora();', (m) => m + ' dataCena = now;'],
  ['env.js', 'hora fixa', 'function fixedTarget(){', (m) => m + ' dataCena = agora();'],
  ['env.js', 'reflexo da lataria', "if(uHdr > .5){ vec2 q = equi(dn);", () => "{ vec2 q = equi(vec3(dn.x, max(dn.y, .01), dn.z)); vec3 ceu = min(textureLod(tPano, q, 1.).rgb, vec3(20.)); c = mix(uHor*.3*(1.-uNight) + c*uNight, ceu, smoothstep(-.03,.06,h)); c += min(textureLod(tN, equi(dn), 2.).rgb, vec3(6.))*.06*uNight; }\n        if(false){ vec2 q = equi(dn);"],
  ['env.js', 'reflexo da lataria (uniform)', 'uniform sampler2D tN, tO, tS;', () => 'uniform sampler2D tN, tO, tS, tPano;'],
  ['env.js', 'reflexo da lataria (valor)', "uHdr: { value: 0 },", (m) => m + ' tPano: { value: null },'],
  ['env.js', 'reflexo acompanha o céu', 'if (key === pmKey || (!force && t - pmAt < 1.5)) return;', () => 'if (LUZ){ eu.tPano.value = LUZ.ceu.pano.texture; if (force) pmKey = ""; } if ((key === pmKey && !(LUZ && t - pmAt > 20)) || (!force && t - pmAt < 1.5)) return;'],
  ['env.js', 'luz chapada', 'hemi.intensity = .5;', () => 'hemi.intensity = .16;'],
  // ---- main.js
  ['main.js', 'import', "import { makeSunShadow } from './shadow.js", (m) => "import { Luz, postesTravessa, poste, lampada, farol, giroflex } from './luz/luz.js';\nimport { PANO } from './city.js?v=__V__';\nimport { halos, lamps, STREETS, glow, inStreet } from './shared.js?v=__V__';\nimport { QUADRAS } from './quadras.js?v=__V__';\nimport { ligaLuz } from './env.js?v=__V__';\nimport { criaFila } from './luz/fila.js';\n" + m],
  ['main.js', 'sombra antiga', 'const sombra = makeSunShadow(renderer, scene);', () => 'const sombra = { update(){}, desenhos: 0 };'],
  ['main.js', 'cria a luz', "/* ---------- pós-processamento ---------- */", (m) => `/* ---------- luz (js/luz/, do diretor de iluminação) ---------- */
const filaGL = criaFila(renderer);
const BRILHO_LOJA = { lojas: 1, departamento: 1, lobby: .45, classica: .2, pilotis: .25, cego: .04, tapume: .03, casa: .12 };
const luzTrav = postesTravessa(scene, STREETS, { material: std({ color: 0x55585c, roughness: .6, metalness: .5 }), vidro: glow(9, 4.4, 1.3) });
const luz = new Luz({ renderer, scene, camera, U, qualidade: touch0() ? 'baixa' : 'alta', area: Q.get('augusta') === 'nova' ? { prof: 376 } : undefined,
  pegaLuzes(){ const l = lamps.map(([x, z]) => poste(x, z)).concat(luzTrav); for (const h of halos){ const [x, y, z, r, g, b, t, pisca] = h; if (h.semLuz || pisca || y > 12 || Math.abs(y - 10.22) < .01 || z < -110 || z > 66 || x < -345 || x > 950) continue; const m = Math.max(r, g, b), f = t * .9; l.push(lampada(x, Math.max(y - .2, .6), z, [r * f, g * f, b * f], Math.min(13, 4 + t * 2.2))); } return l; },
  loja(x, s){ for (const q of QUADRAS) if ((q.lado > 0) === (s > 0) && x >= q.x0 && x < q.x1) return BRILHO_LOJA[q.tipo] ?? .8; return .8; } });
ligaLuz(luz); PANO.value = luz.ceu.pano.texture; U.shOn.value = 0; scene.updateMatrixWorld(true); luz.assa(); window.__luz = luz; luz.assado(new URL('./luz/vao-15', import.meta.url).href).catch((e) => console.warn('Luz: ' + e.message));
function touch0(){ return matchMedia('(pointer:coarse)').matches; }
function luzesDoTransito(){ const L = luz.vivas; L.length = 0; if (U.lampOn.value < .02) return; for (const c of life.vehicles){ let x = c.x, z = c.z, dx, dz, y = 0; if (c.din && c.fis){ const e = c.fis.elements; x = e[12]; z = e[14]; y = Math.max(0, e[13] - .6); dx = e[0]; dz = e[2]; const g = Math.hypot(dx, dz) || 1; dx /= g; dz /= g; } else { if (c.fora) continue; dx = c.ux !== undefined ? c.ux * (c.dir || 1) : (c.dir || 1); dz = c.uz !== undefined ? c.uz * (c.dir || 1) : 0; } const lon = Math.hypot(x - camera.position.x, z - camera.position.z); if (lon > 230) continue; const m = (c.len || 4) / 2 + .06;
  if (lon < 34 && (c.len || 4) > 3) for (const s of [-.6, .6]) L.push(farol(x + dx * m - dz * s, .7 + y, z + dz * m + dx * s, dx, dz, .55)); else L.push(farol(x + dx * m, .72 + y, z + dz * m, dx, dz)); if (lon < 60) L.push(farol(x - dx * m, .8 + y, z - dz * m, -dx, -dz, (c.v ?? 5) < 1.5 || c.brake ? 1 : .35, true)); } }

` + m],
  ['main.js', 'profundidade', "new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 0 })", () => "Object.assign(new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 0 }), { depthTexture: new THREE.DepthTexture(4, 4, THREE.UnsignedIntType) })"],
  ['main.js', 'revelação', /const smaa = new SMAAPass\(4, 4\); composer\.addPass\(smaa\);/, (m) => 'for (const p of composer.passes.slice(1)) p.enabled = false; composer.insertPass(luz.revela, 1);      // limitador, bloom, efeitos e saída antigos dão lugar à revelação\n' + m],
  ['main.js', 'fila', 'if (seguraAbertura(now)){ setTimeout(() => requestAnimationFrame(loop), 90); return; }', (m) => m + '\n  if (!filaGL.cabe()){ requestAnimationFrame(loop); return; }      // a placa ainda tem dois quadros na fila: esperar evita a travada de 36 a 48 ms (js/luz/fila.js)'],
  ['main.js', 'fila, fim do quadro', /  requestAnimationFrame\(loop\);\n\}/, () => '  filaGL.mandou(); requestAnimationFrame(loop);\n}'],
  ['main.js', 'por quadro', 'sombra.update(camera);', () => 'luzesDoTransito(); luz.update(dt, t);'],
  ['main.js', 'raio e hemisfério', 'hemi.intensity = .5 + f * 5;', () => 'hemi.intensity = .16 + f * 5;'],
  ['main.js', 'qualidade', "  smaa.enabled = !!q.aa && !desligadas.includes('aa');", (m) => "  luz.qualidade(window.__luzQ || quality);\n" + m],
];
const V = (fs.readFileSync(path.join(P, 'js/main.js'), 'utf8').match(/shared\.js\?v=(\d+)/) || [0, '60'])[1], arq = {}, ruins = [];
for (const [f, nome, de, para] of T){ arq[f] ??= fs.readFileSync(path.join(P, 'js', f), 'utf8'); const s = arq[f], m = typeof de === 'string' ? (s.includes(de) ? de : null) : (s.match(de) || [null])[0]; if (m === null){ ruins.push(`${f}: ${nome}`); continue; } arq[f] = s.replace(m, () => para(m).replaceAll('__V__', V)); }
if (ruins.length){ console.error('Não achei estes trechos (a versão mudou?):\n  ' + ruins.join('\n  ')); process.exit(1); }
if (VER){ console.log(`Tudo no lugar: ${T.length} trocas em ${Object.keys(arq).length} arquivos (v${V}).`); process.exit(0); }
fs.mkdirSync(path.join(P, 'js/luz'), { recursive: true }); for (const f of ['base', 'mapa', 'sombra', 'noite', 'rebatida', 'astro', 'ceu', 'cor', 'pedir', 'assado', 'fila', 'obra', 'lataria', 'brasa', 'fumaca', 'foco', 'neblina', 'luz']) fs.copyFileSync(path.join(AQUI, f + '.js'), path.join(P, 'js/luz', f + '.js')); for (const f of fs.readdirSync(path.join(AQUI, 'dados'))) fs.copyFileSync(path.join(AQUI, 'dados', f), path.join(P, 'js/luz', f)); for (const f in arq) fs.writeFileSync(path.join(P, 'js', f), arq[f]);
console.log(`Luz ligada na v${V}: ${T.length} trocas em ${Object.keys(arq).join(', ')}.`);
