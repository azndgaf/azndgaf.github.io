# v69: um programa por material de carro. Os materiais sao divididos pelos catorze: a cada carro que carregava, o limpa() entrava de novo por cima da Luz e o mesmo material passava por tres programas
import sys; D=sys.argv[1]+'/'
def ed(p,l):
    s=open(D+p).read()
    for a,b in l:
        assert s.count(a)==1,(p,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+p,'w').write(s)
ed('js/limpo.js',[("export function limpa(m){","const JA = new WeakSet();      // a trava e a ultima linha do shader: quem veste depois mexe acima dela, entao uma vez basta (copia de material nao herda)\nexport function limpa(m){"),
("|| m.onBeforeCompile._limpo) return m;","|| m.onBeforeCompile._limpo || JA.has(m)) return m; JA.add(m);")])
ed('js/cheio.js',[("await vez(1); const vagas = [vaga()]; await vez(1); vagas.push(vaga()); await vez(1);","/* vestido ja ao nascer, antes de alguem compilar */ const vestida = (S) => { const lat = window.__luz && window.__luz.lataria; S.raiz.traverse((o) => { if (o.isMesh) for (const m of [].concat(o.material)){ limpa(m); if (lat) lat.veste(m); } }); return S; }; await vez(1); const vagas = [vestida(vaga())]; await vez(1); vagas.push(vestida(vaga())); await vez(1);"),
("S.raiz.visible = false; for (const o of L){ await vez(1);","S.raiz.visible = false; { const lat = window.__luz && window.__luz.lataria; for (const o of L) for (const m of [].concat(o.material)){ limpa(m); if (lat) lat.veste(m); } } for (const o of L){ await vez(1);")])
# a ordem entre a trava e a Luz nao muda o shader: a chave tambem nao pode mudar
ed('js/limpo.js',[("m.customProgramCacheKey = () => (propria ? ck.call(m) : chave) + '|limpo';","m.customProgramCacheKey = () => { const k = propria ? ck.call(m) : chave; return k.endsWith('rua') && k !== 'rua' ? k.slice(0, -3) + '|limporua' : k + '|limpo'; };")])
