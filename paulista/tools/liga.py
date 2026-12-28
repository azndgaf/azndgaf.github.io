
import sys; D=sys.argv[1]+'/'
def ed(p,l):
    s=open(D+p).read()
    for a,b in l:
        assert s.count(a)==1,(p,s.count(a),a[:110]); s=s.replace(a,b)
    open(D+p,'w').write(s)
import shutil; shutil.copy('/home/claude/dev67/naotrava.js',D+'js/naotrava.js')
s=open(D+'js/main.js').read(); i=s.index("import "); s=s[:i]+"import { criaGuarda, criaEnsaio } from './naotrava.js';\n"+s[i:]; open(D+'js/main.js','w').write(s)
import re
_m=re.search(r'const c0 = performance\.now\(\); if \(!UI\.pausa\) update\(dt, t\);(.*?) ?const c1 = performance\.now\(\); gpuBegin\(\);',open(D+'js/main.js').read()); assert _m; MEIO=_m.group(0); EXTRA=_m.group(1).strip(); EXTRA=EXTRA and ' '+EXTRA
ed('js/main.js',[
("function loop(now){\n","""// a placa nunca faz a página esperar (js/naotrava.js): o que ainda está sendo compilado fica de fora do quadro e entra quando estiver pronto
const guarda = window.__naoTrava = criaGuarda(renderer), ensaio = criaEnsaio(guarda, { luz }); let tDes = 0, sombraFalta = false; guarda.cenas.add(scene).add(luz.sombra.palco).add(luz.sombra.vivos); window.__placaOk = STILL;
const coberto = () => ABRE.abre.ativa || !!$('vela') || (UI.ui && UI.ui.tela === 'carga');
function loop(now){
"""),
("if (tudoPronto && !prontoJa && calmo && now - tAquece > 220){ tAquece = now; if (++aquece >= 6){","if (tudoPronto && !prontoJa && calmo && now - tAquece > 40){ tAquece = now; if (ensaio.ok && ++aquece >= 6){"),
("  const t = now / 1000, raw = t - last, dt = Math.min(.05, raw || .016); last = t;\n","  const cob = !ensaio.ok && coberto(); if (cob && !tudoPronto && now - tDes < 200){ requestAnimationFrame(loop); return; } tDes = now;      // coberta e ainda baixando: só o bastante para a placa ir compilando\n  const t = now / 1000, raw = t - last, dt = Math.min(.05, raw || .016); last = t;\n"),
(MEIO,"const c0 = performance.now(), yaw0 = yaw, giro = cob ? ensaio.giro() : 0; guarda.abre(ensaio.ok ? 1 : 2); let c1; try { if (giro) yaw = lastYaw = yaw0 + giro; if (!UI.pausa) update(dt, t); if (giro) yaw = lastYaw = yaw0;@@EXTRA@@ c1 = performance.now();\n  if (guarda.pulos) sombraFalta = true; else if (sombraFalta){ sombraFalta = false; for (const c of luz.sombra.casc) c.pronto = false; }      // sombra guardada com alguém faltando: refaz\n  gpuBegin();"),
("else composer.render(); gpuEnd();","else composer.render(); gpuEnd(); } finally { guarda.fecha(); }\n  if (!ensaio.ok){ ensaio.passo(!!tudoPronto && window.__jogavel && !$('vela'), guarda.pulos); window.__ensaio = ensaio.andamento; if (ensaio.ok){ window.__placaOk = true; window.__ensaioMs = Math.round(ensaio.ms); } }\n "),
])
_s=open(D+'js/main.js').read(); assert _s.count('@@EXTRA@@')==1; open(D+'js/main.js','w').write(_s.replace('@@EXTRA@@',EXTRA))
ed('js/interface/ponte.js',[
("firme = () => !!window.__jogavel && !$('vela');","firme = () => !!window.__jogavel && !$('vela') && window.__placaOk !== false;      // e a fila da placa zerada (js/naotrava.js)"),
("($('vela') ? 0 : .2 * (window.__jogavel ? 1 : 0))","($('vela') ? 0 : .2 * (window.__jogavel ? .3 + .7 * (window.__ensaio || 0) : 0))"),
])

ed('obra/js/carga.js',[("for (const x of Object.values(tex)) renderer.initTexture(x);","for (const x of Object.values(tex)){ await new Promise((r) => setTimeout(r, 0)); renderer.initTexture(x); }      /* uma por vez, deixando a página respirar (js/naotrava.js) */")])

# material copiado de outro ja vestido ganhava a mesma funcao duas vezes e nao compilava (achado na v67)
ed('js/luz/lataria.js',[("m.onBeforeCompile = (s, r) => { velho.call(m, s, r); Object.assign(s.uniforms, u);","m.onBeforeCompile = (s, r) => { velho.call(m, s, r); Object.assign(s.uniforms, u); if (s.fragmentShader.includes('uniform vec3 uLtC')) return; /* copia de material ja vestido */")])
