# peso na placa: 75% com ampliacao nitida, MSAA so na cena, e a imagem cai antes do engasgo
import sys,re,shutil; D=sys.argv[1]+'/'; shutil.copy('/home/claude/dev67/amplia.js',D+'js/amplia.js')
def ed(p,l):
    s=open(D+p).read()
    for a,b,*n in l:
        k=n[0] if n else 1; assert s.count(a)==k,(p,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+p,'w').write(s)
s=open(D+'js/main.js').read(); i=s.index("import "); open(D+'js/main.js','w').write(s[:i]+"import { Amplia } from './amplia.js';\n"+s[i:])
ed('js/main.js',[
("const smaa = new SMAAPass(4, 4); composer.addPass(smaa);","const smaa = new SMAAPass(4, 4); composer.addPass(smaa); const amplia = new Amplia(), AMPLIA = PLACA.tipo === 'dedicada' ? new URLSearchParams(location.search).get('amplia') !== '0' : new URLSearchParams(location.search).get('amplia') === '1'; composer.addPass(amplia); let prInt = 1;\n// o MSAA serve só ao desenho da cena, que cai sempre em renderTarget2 (a troca volta ao começo a cada quadro): os efeitos de tela cheia não pagam por ele\ncomposer.renderTarget1.samples = 0; { const base = composer.render.bind(composer); composer.render = (dt) => { composer.writeBuffer = composer.renderTarget1; composer.readBuffer = composer.renderTarget2; base(dt); }; }\n"),
("{ gpuPesado: 15.5, gpuFolgado: 11, gpuAlvo: 12.5, fpsPesado: 52, fpsFolgado: 58.5, teto: 'ultra', resMax: 1,","{ gpuPesado: 14, gpuFolgado: 10.5, gpuAlvo: 12, fpsPesado: 57, fpsFolgado: 59, teto: 'ultra', resMax: 1, resIni: PLACA.tipo === 'dedicada' ? .75 : 1,"),
("PLACA.tipo === 'dedicada' ? .66 : .78;","PLACA.tipo === 'dedicada' ? .55 : .78;"),
("let quality = touch ? 'low' : META.teto, resScale = META.resMax,","let quality = touch ? 'low' : META.teto, resScale = META.resIni ?? META.resMax,"),
("  renderer.setPixelRatio(pr); renderer.setSize(w, h, false); composer.setPixelRatio(pr);","  const prT = Math.min(devicePixelRatio || 1, Math.sqrt(8.3e6 / (w * h))), amp = AMPLIA && pr < prT * .97, prC = amp ? prT : pr; prInt = pr; amplia.enabled = amp; const cv = renderer.domElement;      // a tela fica na resolução cheia; o que muda é a imagem de dentro\n  if (Math.abs(renderer.getPixelRatio() - prC) > 1e-4 || cv.width !== Math.floor(w * prC) || cv.height !== Math.floor(h * prC)){ renderer.setPixelRatio(prC); renderer.setSize(w, h, false); } composer.setPixelRatio(pr);"),
("resScale = fixedRes ?? (manualQ ? 1 : META.resMax);","resScale = fixedRes ?? (manualQ ? 1 : META.resIni ?? META.resMax);"),
("renderer.getPixelRatio() < (devicePixelRatio || 1) - .01","prInt < (devicePixelRatio || 1) - .01"),
("renderer.getDrawingBufferSize(new THREE.Vector2())","new THREE.Vector2(composer.renderTarget2.width, composer.renderTarget2.height)",3),
("obra.tela(camera, renderer.domElement.height);","obra.tela(camera, composer.renderTarget2.height);"),
("MSAA = composer.renderTarget1.samples || 0;","MSAA = composer.renderTarget2.samples || 0;"),
("(MSAA && !composer.renderTarget1.samples)","(MSAA && !composer.renderTarget2.samples)"),
("resScale < META.resMax ||","resScale < (META.resIni ?? META.resMax) ||"),
("quality = META.teto; resScale = META.resMax; raised = false;","quality = META.teto; resScale = META.resIni ?? META.resMax; raised = false;"),
("if (MSAA) for (const k of ['renderTarget1', 'renderTarget2']){","if (MSAA) for (const k of ['renderTarget2']){"),
("else if (composer.renderTarget1.samples){ for (const k of ['renderTarget1', 'renderTarget2']){","else if (composer.renderTarget2.samples){ for (const k of ['renderTarget2']){"),
])
