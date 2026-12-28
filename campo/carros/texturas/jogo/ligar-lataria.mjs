// node campo/carros/texturas/jogo/ligar-lataria.mjs PASTA/paulista [--confere]
// Põe a lataria nova no jogo: reflexo da rua, tinta que não lava, poeira até a maçaneta, pó de freio, arco do limpador, um em cada cinco riscado, normais refeitas e película de frota.
// Funciona antes ou depois do encaixe do Dano. Se um trecho mudou, avisa e não grava nada.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const aqui = path.dirname(fileURLToPath(import.meta.url)), raiz = process.argv[2]; if (!raiz) throw new Error('diga a pasta do jogo: PASTA/paulista'); const J = path.join(raiz, 'js'), F = {}, le = (n) => F[n] ??= fs.readFileSync(path.join(J, n), 'utf8'), erros = [];
const V = (le('cars.js').match(/\?v=(\w+)/) || [])[1], q = V ? `?v=${V}` : ''; if (le('cars.js').includes('lataria.js')) { console.log('lataria: já estava ligada'); process.exit(0); }
const troca = (n, a, b, nome = a) => { const s = le(n), k = s.split(a).length - 1; if (k !== 1) erros.push(`${n}: "${nome.slice(0, 90)}" achado ${k} vezes, esperava 1`); else F[n] = s.replace(a, () => b); };
const entre = (n, a, b, novo) => { const s = le(n), i = s.indexOf(a), j = s.indexOf(b, i); if (i < 0 || j < 0 || s.indexOf(a, i + 1) >= 0) erros.push(`${n}: trecho entre "${a.slice(0, 60)}" e "${b.slice(0, 60)}" não achado`); else F[n] = s.slice(0, i) + novo + s.slice(j); };
const C = 'cars.js';
troca(C, "import { classifica } from", `import { limpaShader, refleteRua, arrumaNormais, baseParabrisa, UPEL, PELE_DEF, VERT_PARS, VERT, FRAG_PARS, FRAG_COR, FRAG_LUZ, ligaPeliculas, vestePelicula, vesteFrota } from './lataria.js${q}';\nimport { classifica } from`);
troca(C, 's.uniforms.tDano = T_DANO;\n    s.vertexShader = s.vertexShader.replace(\'#include <common>\', \'#include <common>\\nattribute float aCls;', 's.uniforms.tDano = T_DANO; s.uniforms.tPele = UPEL.tPele; s.uniforms.uPelE = UPEL.uPelE;\n    s.vertexShader = s.vertexShader.replace(\'#include <common>\', \'#include <common>\\n\' + VERT_PARS + \'attribute float aCls;', 'matCarro, varyings');
troca(C, 'vCls = floor(aCls + .5); vInst = aInst; vLP = position; vLNl = normal;', 'vCls = floor(aCls + .5); vInst = aInst; vLP = position; vLNl = normal; ${VERT}');
troca(C, 'float dustC = 0., rustC = 0., fadeC = 0., upC = 0., nearC = 0.;`)', 'float dustC = 0., rustC = 0., fadeC = 0., upC = 0., nearC = 0.;\n${PELE_DEF}${FRAG_PARS}`)');
entre(C, 'upC = smoothstep(.45, .95, vLNl.y); nearC', "`)\n      .replace('#include <roughnessmap_fragment>'", '${FRAG_COR}');
troca(C, 'if (vCls > .5) roughnessFactor = cromo ? .14 : liga ? .42', 'if (vCls > .5) roughnessFactor = cromo ? .14 : liga ? .42 + freC*.4');
troca(C, 'metalnessFactor *= 1. - max(dustC * .9, rustC);', 'metalnessFactor *= (1. - max(dustC * .9, rustC))*(1. - .8*freC)*(1. - pelA)*(1. - risC);');
troca(C, "sin(vLP.yzx * 210.) * sin(vLP.zxy * 170.) * .006);", "(vec3(nC(vLP*95.), nC(vLP*95. + 31.), nC(vLP*95. + 77.)) - .5)*.007*smoothstep(.006, .0015, length(fwidth(vLP))));", 'casca de laranja');
troca(C, "#include <lights_physical_fragment>\n        float metalD", "#include <lights_physical_fragment>\n        vec3 geometryNormalC = normal; ${FRAG_LUZ}\n        float metalD", 'brilho da tinta');
troca(C, '(1. - fadeC * .88) * (1. - semV);', '(1. - fadeC * .88) * (1. - semV) * (1. - .85*risC) * (1. - .55*pelA) * (1. - .92*smoothstep(35., 130., length(fwidth(vLNl))/(length(fwidth(vLP)) + 1e-5)));');
troca(C, "* smoothstep(.02, .2, vColor.r);\n        }`);\n  });", "* smoothstep(.02, .2, vColor.r);\n        }`); refleteRua(s); limpaShader(s);\n  });", 'fim de matCarro');
// vidro: reflexo da rua, película de poeira e o arco do limpador
troca(C, "attribute vec4 aMov; attribute vec4 aDano; attribute float aCls; ' + GLSL_DANO + ' varying float vFade; varying float vTr; varying vec3 vLV;')", "attribute vec4 aMov; attribute vec4 aDano; attribute vec4 aInst; attribute float aCls; ' + GLSL_DANO + ' varying float vFade; varying float vTr; varying vec3 vLV; varying vec3 vPB;')");
troca(C, 'vLV = position; vTr =', 'vLV = position; vPB = vec3(aDano.w, aInst.z, aDano.y); vTr =');
troca(C, 'varying float vFade; varying float vTr; varying vec3 vLV;\n', 'varying float vFade; varying float vTr; varying vec3 vLV; varying vec3 vPB;\n');
troca(C, "gl_FragColor.a = mix(${minA.toFixed(2)}, .97, frV);", `gl_FragColor.a = mix(\${minA.toFixed(2)}, .97, frV);
      { vec3 nL = nOk(cross(dFdx(vLV), dFdy(vLV))*1e6, vec3(0., 1., 0.)); nL *= sign(nL.y + 1e-6); float suj = .10 + .5*vPB.y, pa = 0., orla = 0.; vec2 g1 = vLV.zy*vec2(9., 13.); float man = hV(floor(vLV.xz*37. + vLV.y*23.)).x*.15 + .85;
        if (vPB.x > .2 && vLV.x > 0. && nL.x > .25 && abs(nL.z) < .5 && vLV.y > vPB.x - .03){ vec2 s = vec2(vLV.z, (vLV.y - vPB.x)/max(nL.x, .3)); float d1 = length(s - vec2(-.06, -.03)), d2 = length(s - vec2(.52, -.03)); d2 = s.x > .56 ? 9. : d2; d1 = s.x > .0 ? 9. : d1; float m = min(max(d1 - .56, .09 - d1), max(d2 - .52, .09 - d2)); pa = smoothstep(.006, -.006, m); orla = smoothstep(.022, .0, abs(m - .004)); suj *= 1.35; }          // duas palhetas em paralelo
        float f = suj*man*(.45 + .55*smoothstep(1.35, .8, vLV.y))*(1. - .88*pa) + suj*.55*orla; f *= 1. - .75*uWetV; vec3 po = vec3(.30, .27, .225)*(uAmb*.9*max(uDay, .25) + uSunCol*.45*uDay*shSunL + vec3(.05)*uLampOn); gl_FragColor.rgb = mix(gl_FragColor.rgb, po, f*.62); gl_FragColor.a = max(gl_FragColor.a, gl_FragColor.a + (1. - gl_FragColor.a)*f*.55); }`);
troca(C, 'float trinca(vec2 p){', 'uniform float uWetV; float trinca(vec2 p){');
troca(C, "s.uniforms.tDano = T_DANO;\n    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying float vFade;", "s.uniforms.tDano = T_DANO; s.uniforms.uWetV = U.wet; refleteRua(s, { verniz: false });\n    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying float vFade;", 'vidro, uniforms');
// malha: normais refeitas; atributos por carro
troca(C, "g.userData.pecas = nomesP; g.deleteAttribute('aPeca'); }", "g.userData.pecas = nomesP; g.deleteAttribute('aPeca'); } if (nomes.includes('pintura')) arrumaNormais(g);");
troca(C, 'let z0 = 9, z1 = 0;', 'const pbV = m.tipo < 3 ? baseParabrisa((niveis[1].vi || niveis[0].vi || {}).geometry, m) : -9; let z0 = 9, z1 = 0;');
troca(C, 'reZ: z1 > 0 ?', 'pbV, reZ: z1 > 0 ?');
troca(C, '+ 1] = c.metal;', '+ 1] = c.metal + (c.pel && c.pelM === c.model ? c.pel : 0) * 2;');
troca(C, 'dn.array[k * 4 + 3] = modelos[c.model].reZ;', 'dn.array[k * 4 + 3] = im.material !== mOp ? modelos[c.model].pbV : modelos[c.model].reZ;');
troca(C, 'const cheios = [];', 'const cheios = []; const vestida = perto.then(() => vesteFrota(carros, lista));', 'frota vestida');
troca(C, 'get temMotoristas(){', 'vestida, ligaPeliculas, vestePelicula, get temMotoristas(){');
// o carro inteiro (cheio.js): o mesmo reflexo
troca('cheio.js', "import { criaPintura, texturasPintura } from", `import { refleteRua, UPEL, limpaShader, limpa } from './lataria.js${q}';\nimport { criaPintura, texturasPintura, PADRAO } from`);
troca('cheio.js', "s.fragmentShader = s.fragmentShader.replace('#include <dithering_fragment>', '#include <dithering_fragment>\\n' + LIMPO); });", "s.fragmentShader = s.fragmentShader.replace('#include <dithering_fragment>', '#include <dithering_fragment>\\n' + LIMPO); if (m.clearcoat > 0 || m.userData._reflete) refleteRua(s); limpaShader(s); });", 'naRua');
troca('cheio.js', 'async function aquece(renderer, camera){', 'async function aquece(renderer, camera){ for (const S of vagas) S.raiz.traverse((o) => { if (o.isMesh) limpa(o.material); });', 'filtro por último, depois da teia do Dano');
troca('cheio.js', "const TEX = 'assets/carros/tex/'", "PADRAO.pelicula = UPEL;\nconst TEX = 'assets/carros/tex/'", 'pintura do carro inteiro');
troca('cheio.js', 'P.sujeira.value = c.dirt * .32; P.poeira.value = c.dirt * .3;', 'P.pelicula.value = c.pel && c.pelM === c.model ? c.pel : 0; P.sujeira.value = .10 + c.dirt * .72; P.poeira.value = .06 + c.dirt * .34;', 'sujeira do carro inteiro');
F['pintura.js'] = fs.readFileSync(path.join(aqui, '../pintura.js'), 'utf8').replace(/from '(\.\/[a-z]+\.js)'/g, `from '$1${q}'`); F['limpo.js'] = fs.readFileSync(path.join(aqui, '../limpo.js'), 'utf8'); F['pelicula.js'] = fs.readFileSync(path.join(aqui, '../pelicula.js'), 'utf8');
troca('cheio.js', 'P.risco.value = c.age * .18;', 'P.risco.value = c.age * .045;', 'risco em teia, mais fraco');
for (const n of ['agua.js', 'vidro.js']) F[n] = fs.readFileSync(path.join(aqui, '..', n), 'utf8').replace(/from '(\.\/[a-z]+\.js)'/g, `from '$1${q}'`);
if (erros.length){ console.error('lataria: nada foi gravado.\n' + erros.join('\n')); process.exit(1); }
if (process.argv.includes('--confere')){ console.log('lataria: todos os trechos conferem'); process.exit(0); }
F['lataria.js'] = fs.readFileSync(path.join(aqui, 'lataria.js'), 'utf8').replace(/from '(\.\/[a-z]+\.js)'/g, `from '$1${q}'`); for (const n in F) fs.writeFileSync(path.join(J, n), F[n]);
const art = path.join(aqui, '../../peliculas'), pel = path.join(raiz, 'assets/carros/peliculas'); for (const d of fs.readdirSync(art)) if (fs.existsSync(path.join(art, d, 'pelicula.json'))) fs.cpSync(path.join(art, d), path.join(pel, d), { recursive: true });
console.log('lataria: ligada em', Object.keys(F).join(', '));
