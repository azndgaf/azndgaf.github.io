# v70: o que podia matar o laco do jogo, e a qualidade que nao muda sozinha na placa dedicada
import sys,re; D=sys.argv[1]+'/'
def ed(p,l):
    s=open(D+p).read()
    for a,b in l:
        assert s.count(a)==1,(p,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+p,'w').write(s)
ed('js/rua/jogo.js',[("c.sim = 0; c.golpes = null; c.ficha = null;","c.sim = 0; if (c.golpes && c.golpes.length){ c.golpes = []; c.danoV = (c.danoV || 0) + 1; } c.ficha = null;")])
ed('js/cars.js',[("resumo(c.golpes, dadosD, c.iDano * 64)","resumo(c.golpes || [], dadosD, c.iDano * 64)")])
ed('js/main.js',[("else if (!manualQ && quality !== 'low'){","else if (!manualQ && quality !== 'low' && PLACA.tipo !== 'dedicada'){      // na placa dedicada o Ultra não troca sozinho no meio do jogo: a pessoa vê a imagem mudar\n         "),
("PLACA.tipo === 'dedicada' ? .55 : .78;","PLACA.tipo === 'dedicada' ? .66 : .78;")])
s=open(D+'index.html').read(); open(D+'index.html','w').write(re.sub(r'__VERSAO__ = \d+','__VERSAO__ = 70',s))
