# v68: medida so com a aba na frente, area da luz, carga que mostra o que falta e abre pela vista. Roda depois do liga.py
import sys,re,shutil; D=sys.argv[1]+'/'
def ed(p,l):
    s=open(D+p).read()
    for a,b in l:
        assert s.count(a)==1,(p,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+p,'w').write(s)
for f in ('naotrava.js','medida.js'): shutil.copy('/home/claude/dev67/'+f,D+'js/'+f)
# area da luz: uma vez so, e com a Augusta ligada por padrao (antes so com ?augusta=nova no endereco)
s=open(D+'js/main.js').read(); s,n=re.subn(r" area: Q\.get\('augusta'\) === 'nova' \? \{ prof: \d+ \} : undefined,","",s); assert n>=1,n
a="const luz = new Luz({"; assert s.count(a)==1; s=s.replace(a,"const luz = new Luz({ area: comAugusta ? { prof: 480 } : undefined,      /* z de -160 a 320: a Augusta vai ate 286 */"); s=re.sub(r"(/\* z de -160 a 320[^\n]*?\*/) ",r"\1 ",s)
i=s.index("import "); s=s[:i]+"import { criaMedida } from './medida.js';\n"+s[i:]; open(D+'js/main.js','w').write(s)
ed('js/main.js',[
("  if (!document.hidden && raw < 1.5){ acc += raw; nfr++;","""  medida.quadro(raw * 1000, seen, now);
  if (!medida.vale){ pesou = good = 0; }
  // voltou para a aba: a imagem volta ao teto desta placa, a medida velha some e tudo é medido de novo
  if (medida.voltou){ gpuAvg = null; acc = nfr = 0; frameMs.length = 0; if (ensaio.ok && !manualQ && fixedRes === null && !touch && PLACA.tipo === 'dedicada' && (quality !== META.teto || resScale < META.resMax || (MSAA && !composer.renderTarget1.samples))){ quality = META.teto; resScale = META.resMax; raised = false; if (MSAA) for (const k of ['renderTarget1', 'renderTarget2']){ composer[k].samples = MSAA; composer[k].dispose(); } resize(); } }
  if (!document.hidden && raw < 1.5){ acc += raw; nfr++;"""),
("      if (pesou >= 2 && calmo){\n","      if (pesou >= 2 && calmo && medida.podeBaixar){\n"),
("let tDes = 0, sombraFalta = false;","let tDes = 0, sombraFalta = false; const medida = criaMedida(), MSAA = composer.renderTarget1.samples || 0;"),
("window.__ensaio = ensaio.andamento; if (ensaio.ok){ window.__placaOk = true;","window.__ensaio = ensaio.andamento; if (ensaio.ok){ window.__placaOk = true; if (window.__folego) window.__folego.desliga();"),
("coberto = () => ABRE.abre.ativa ||","""faltaCarga = window.__falta = () => { const c = window.__cargaTotal || 0; if (!window.__jogavel) return document.getElementById('cargaTxt')?.textContent || 'Baixando a cidade'; if ($('vela')) return 'Erguendo o MASP'; if (!tudoPronto) return c < 1 ? `Chegando gente e carros, ${Math.round(c * 100)}%` : 'Erguendo a Rua Augusta'; const n = guarda.fila; return n ? `Preparando a imagem: ${n === 1 ? 'falta 1 material' : `faltam ${n} materiais`}` : 'Acendendo as luzes'; };
const coberto = () => ABRE.abre.ativa ||"""),
])
s=open(D+'js/main.js').read(); s=s.replace("; const coberto = () => ABRE",";\nconst coberto = () => ABRE") if "; const coberto = () => ABRE" in s else s
s=s.replace("const faltaCarga = window.__falta","const faltaCarga = window.__falta"); open(D+'js/main.js','w').write(s)
# a tela de carga diz o que falta
ed('js/interface/ponte.js',[("if (ui.tela === 'carga' && carregando) ui.progresso(pCarga);","if (ui.tela === 'carga' && carregando){ ui.progresso(pCarga); const b = ui.el.querySelector('.t-carga .b'); if (b){ let f = b.querySelector('.falta'); if (!f){ f = document.createElement('p'); f.className = 'falta'; f.style.cssText = 'opacity:.72;font-size:calc(var(--u)*18)'; f.setAttribute('role', 'status'); b.append(f); } const x = (window.__falta ? window.__falta() : 'Carregando') + '.'; if (f.textContent !== x) f.textContent = x; } }")])
# folego: antes de tudo
s=open(D+'index.html').read(); a='<script type="importmap">'; assert s.count(a)==1; s=s.replace(a,'<script>\n'+open('/home/claude/dev67/folego.js').read()+'</script>\n'+a); s=re.sub(r'__VERSAO__ = \d+','__VERSAO__ = '+sys.argv[2],s); open(D+'index.html','w').write(s)
