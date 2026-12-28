#!/bin/bash
# v66: copia de trabalho (v65) + receita da Direcao + ajustes do dev
set -e; D=$1; C=/home/claude/campo2/campo; rm -rf $D; mkdir -p $D; cp -r /home/claude/base65/paulista/. $D/; rm -rf $D/tools $D/campo; cp /home/claude/azndgaf.github.io/paulista/CREDITOS.md $D/CREDITOS.md
for p in "luz/ligar-obra.mjs $D" "letreiros/chao/ligar-chao.mjs $D" "luz/ligar-nitidez.mjs $D" "sistemas/ligar-rua.mjs $D --padrao" "sistemas/ligar-ciclo.mjs $D --padrao" "anima/ligar-anima.mjs $D" "vozes/ligar-vozes.mjs $D" "carros/visor/jogo/encaixa.mjs $D/js" "carros/ligar-frota.mjs $D" "carros/texturas/jogo/ligar-lataria.mjs $D" "fisica/ligar-fisica.mjs $D" "luz/ligar-fogo.mjs $D" ${SOM:+"som/ligar-som.mjs $D"} ${INT:+"interiores/ligar-interiores.mjs $D --padrao"} "marca/ligar-interface.mjs $D"; do echo "== $p"; node $C/$p 2>&1 | tail -4 | cut -c1-400; done
ln -sfn /home/claude/paulista/node_modules $D/node_modules
python3 - "$D" <<'PY'
import re,sys,glob; D=sys.argv[1]+'/'
def ed(p,l):
    s=open(D+p).read()
    for a,b in l:
        assert s.count(a)==1,(p,s.count(a),a[:110]); s=s.replace(a,b)
    open(D+p,'w').write(s)
for f in glob.glob(D+'js/**/*.js',recursive=True)+glob.glob(D+'obra/**/*.js',recursive=True)+glob.glob(D+'letreiros/**/*.js',recursive=True):
    s=open(f).read(); t=re.sub(r"((?:from |import\(|new URL\()'\.\.?/[\w/-]+\.js)\?v=\d*'",r"\1'",s); (t!=s) and open(f,'w').write(t)
open(D+'js/placa.js','w').write("""// a placa aguenta o conjunto novo (rua viva, animação nova)? Celular, placa integrada e desenho por processador ficam com o de antes. O endereço sempre manda (?rua=, ?anima=)
export const FORTE = (() => { try { if (matchMedia('(pointer:coarse)').matches) return false; const g = document.createElement('canvas').getContext('webgl2'), e = g.getExtension('WEBGL_debug_renderer_info'), n = String(g.getParameter(e ? e.UNMASKED_RENDERER_WEBGL : g.RENDERER) || ''), l = g.getExtension('WEBGL_lose_context'); if (l) l.loseContext();
  if (/SwiftShader|llvmpipe|Software|Basic Render/i.test(n)) return false; return /NVIDIA|GeForce|RTX|GTX|Quadro|Radeon (RX|Pro)|Radeon\\s+\\w*\\s*\\d{4}|Arc(\\(TM\\))? [AB]\\d{3}/i.test(n) || !/Intel|Iris|UHD|HD Graphics|Arc|Radeon\\(TM\\) Graphics|Vega|Adreno|Mali|PowerVR|Apple/i.test(n); } catch (e){ return false; } })();
const q = new URLSearchParams(location.search); export const pede = (n) => { const v = q.get(n); return v ? v === 'nova' : FORTE; };
""")
ed('js/life.js',[("const RUA_M = new URLSearchParams(location.search).get('rua') !== 'velha' ? await","const RUA_M = (pede('rua') || new URLSearchParams(location.search).get('missao') === '1') ? await")])
ed('js/people.js',[("const ANIMA_M = new URLSearchParams(location.search).get('anima') === 'nova' ? await","const ANIMA_M = pede('anima') ? await")])
for f in ('js/life.js','js/people.js'):
    s=open(D+f).read(); i=s.index("import "); open(D+f,'w').write(s[:i]+"import { pede } from './placa.js';\n"+s[i:])
s=open(D+'js/env.js').read(); a="titulo: MODES[mode].nome,"; assert s.count(a)==1; open(D+'js/env.js','w').write(s.replace(a,"titulo: clockOff && mode !== 'noite' ? 'Teste: ' + ({ sol: 'tempo aberto', seca: 'tempo aberto', tarde: 'tempo aberto', nublado: 'nublado', garoa: 'garoa', temporal: 'temporal', neblina: 'neblina' })[mode] + ', ' + hhmm(agora()) : MODES[mode].nome,"))
ed('js/main.js',[
("  if (Q.get('hora')){ const h = Q.get('hora').trim(); env.setClock(","  if (Q.get('hora') && !mq){ const h = parseFloat(Q.get('hora')); m0 = h >= 6 && h < 18.5 ? 'sol' : 'seca'; }      // só a hora no endereço: tempo aberto naquela hora, e não a noite de chuva\n  if (Q.get('hora')){ const h = Q.get('hora').trim(); env.setClock("),
("e.innerHTML = '<span>Montando a avenida</span>';","const artes = ['metro', 'elevado', 'farol', 'boteco', 'feirante', 'rio']; e.style.backgroundImage = `linear-gradient(0deg, rgba(10,12,15,.82), rgba(10,12,15,.12) 55%), url(assets/abertura/arte-${artes[Math.floor(Math.random() * artes.length)]}.webp)`; e.innerHTML = '<span>Montando a avenida</span><i><b></b></i>'; e.dataset.p = 0; e.vai = (p) => { p = Math.max(+e.dataset.p, Math.min(1, p)); e.dataset.p = p; e.querySelector('b').style.transform = `scaleX(${p})`; };"),
("  window.__obraPronta.then((o) => { let firme = 0;","  const anda = VELA && setInterval(() => VELA.isConnected ? VELA.vai(+VELA.dataset.p + (.9 - VELA.dataset.p) * .012) : clearInterval(anda), 120);      // barra: anda sozinha até 90% e fecha quando o museu existe\n  window.__obraPronta.then((o) => { let firme = 0; if (VELA) VELA.vai(.55);"),
("if (o.pronta(camera.position)) firme++;","if (o.pronta(camera.position)){ firme++; if (VELA) VELA.vai(.9 + firme / 240); }"),
("const augusta = Q.get('augusta') === 'nova' ? await","const comAugusta = Q.get('augusta') === 'nova' || (Q.get('augusta') !== 'antiga' && comMasp);      // v66: padrão junto com o MASP novo; ?augusta=antiga volta\nconst augusta = comAugusta ? await"),
("augusta: Q.get('augusta') === 'nova' ? [577.4","augusta: augusta ? [577.4"),
("window.__abre = ABRE; ABRE.terminou","{ const m = $('missao'); if (m){ if (life.rua && Q.get('missao') !== '1'){ m.hidden = false; const u = new URL(location.href); for (const k of ['teste', 'hora', 'modo', 'ir', 'num']) u.searchParams.delete(k); u.searchParams.set('missao', '1'); u.searchParams.set('entrar', '1'); m.href = u; } else m.remove(); } }\nwindow.__abre = ABRE; ABRE.terminou"),
])
s=open(D+'js/main.js').read(); i=s.index("const PLACA = (() =>"); j=s.index("// ---------- MASP novo (campo/obra)"); bloco=s[i:j]; s=s[:i]+s[j:]; k=s.index("// ---------- Augusta nova (campo/obra)"); s=s[:k]+bloco+s[k:]; assert s.index('const comMasp')<s.index('const comAugusta')<s.index('const maspNovo'); open(D+'js/main.js','w').write(s)
s=open(D+'index.html').read()
a="""<button type="button" id="go"><i aria-hidden="true"></i>Entrar na rua</button>"""; assert s.count(a)==1; s=s.replace(a,a+"""\n    <a id="missao" hidden>Jogar a primeira missão <small>em teste</small></a>""")
a="#go:hover,#go:focus-visible{transform:translateX(12px)}"; assert s.count(a)==1; s=s.replace(a,a+"#missao{display:block;width:max-content;margin:4px 0 0 56px;padding:8px 0;font:600 clamp(18px,2.7vh,23px)/1.1 var(--display);letter-spacing:.02em;color:#f4f2ec;text-decoration:none;opacity:.82;transition:transform .22s cubic-bezier(.22,.8,.24,1),opacity .2s}#missao[hidden]{display:none}#missao small{font-size:.72em;opacity:.7;margin-left:6px}#missao:hover,#missao:focus-visible{transform:translateX(8px);opacity:1}#missao:focus-visible{outline:2px solid #f5b800;outline-offset:4px}")
i=s.index("#vela{position:fixed"); j=s.index("\n",i)
s=s[:i]+"#vela{position:fixed;inset:0;z-index:2;background:#14171b center/cover no-repeat;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start;padding:clamp(22px,5vw,64px) clamp(22px,5vw,64px) clamp(70px,12vh,120px);box-sizing:border-box;transition:opacity .8s;pointer-events:none}#vela.sai{opacity:0}#vela span{font:600 clamp(18px,2vw,26px)/1.2 var(--display),system-ui,sans-serif;color:#f1eee6}#vela i{display:block;width:min(320px,60vw);height:3px;margin-top:12px;background:rgba(255,255,255,.22);overflow:hidden}#vela b{display:block;height:100%;background:#f2c230;transform:scaleX(0);transform-origin:0 50%;transition:transform .25s linear}"+s[j:]
s=s.replace('__VERSAO__ = 65','__VERSAO__ = 69'); open(D+'index.html','w').write(s)
s=open(D+'js/pintura.js').read(); i=s.index("  // beira da chapa: a quina de 1 mm"); j=s.index("#endif",i)
s=s[:i]+"""  // beira da chapa: a quina de 1 mm pegava o céu e virava tracinho claro. Fio escuro de uns 3,5 mm de cada lado; quando o ponto da tela é maior que isso, o fio fica mais fraco em vez de mais grosso
  { float px = max(fwidth(vBorda), 1e-5), lb = max(.0032, px*1.5), forca = min(1., .0085/(px*1.5 + .0052)), fr = (1. - smoothstep(0., lb, vBorda))*forca; diffuseColor.rgb *= 1. - .78*fr; pinVerniz *= 1. - .95*fr; pinF0 *= 1. - .9*fr; roughnessFactor = mix(roughnessFactor, .95, fr); }
  """+s[j:]; open(D+'js/pintura.js','w').write(s)
s=open(D+'js/rua/missao.js').read(); a="#mis{position:fixed;left:22px;bottom:92px;"; assert s.count(a)==1; open(D+'js/rua/missao.js','w').write(s.replace(a,"#mis{position:fixed;left:22px;bottom:clamp(120px,19vh,170px);"))
PY
python3 /home/claude/dev67/liga.py $D
python3 /home/claude/dev67/conserta.py $D 69
python3 /home/claude/dev67/v69.py $D
cp $C/menu/abertura/filme.mp4 $D/assets/abertura/filme.mp4
# abertura: filme novo da lata, efeitos casados com ele e a licenca do ICT-FaceKit junto das pessoas
ffmpeg -v error -y -i $C/som/abertura/fx-abertura.flac -c:a libopus -b:a 160k $D/assets/abertura/fx-abertura.opus
python3 - $D <<'PY'
import sys; p=sys.argv[1]+'/assets/abertura/index.html'; s=open(p).read(); a='L2=21.20,L3=21.60'; assert s.count(a)==1; open(p,'w').write(s.replace(a,'L2=22.85,L3=23.15'))
PY
cp $C/personagem/LICENCA-ICT-MIT.txt $C/personagem/CREDITOS.md $D/personagem/; mkdir -p $D/som; cp $C/som/CREDITOS.md $D/som/ 2>/dev/null; cp $C/interiores/CREDITOS.md $D/interiores/
