"Os tres escolhidos, desenho definitivo. Cada funcao devolve um dicionario de camadas em vetor."
from traco import *; import tabaxixe as T, zeroacem as Z, matadouro as M
def tabaxixe():
    "TABA em cima de XIXE. A perna de baixo do primeiro X estica, vira ponta de cigarro e sobe em fumaca pela esquerda"
    A=T.barriga(2.4); a=T.linha(A[:4],T.LARG[:4],gap=-8,pos=[(0,-3,1),(3,3,1),(-2,-2,1),(2,3,1)]); b=T.linha(A[4:],T.LARG[4:],gap=-6,pos=[(0,2,1),(4,-3,1),(-2,-3,1),(2,2,1)])
    k=(U(a).bounds[2]-U(a).bounds[0])/(U(b).bounds[2]-U(b).bounds[0]); b=[mv(g,-8,92,k,k*1.12) for g in b]
    q=b[0].bounds; X,Y=q[0],q[3]; L=T.empilha(a+b,4.5)
    fio=[(34,-24,36),(8,-13,31),(-22,-9,26),(-50,-24,25),(-64,-62,29),(-64,-108,37),(-54,-156,45),(-34,-206,54),(6,-246,58),(66,-264,52),(130,-262,44),(196,-272,40),(252,-264,30),(306,-250,20),(352,-262,13),(374,-290,7),(362,-308,1)]
    has=risco([(X+x,Y+y,w) for x,y,w in fio])
    # rolos so do lado de fora, onde o ar puxa; crescem ate a curva e morrem no fim
    c=[(-82,-96,15),(-92,-132,29),(-84,-176,20),(-86,-214,36),(-50,-262,30),(2,-290,44),(56,-300,25),(100,-296,34),(142,-292,20),(184,-300,31),(222,-292,18),(256,-286,22),(290,-268,12),(-30,-122,15),(-16,-176,24),(26,-222,16),(104,-240,17),(170,-250,15),(232,-248,13)]
    fu=U(has,[Point(X+x,Y+y).buffer(r) for x,y,r in c]).buffer(5).buffer(-5)
    fio2=risco([(X+60,Y-318,10),(X+96,Y-344,13),(X+140,Y-346,11),(X+166,Y-330,6),(X+160,Y-316,1)]); pass
    # tres rolos grandes que giram de verdade e uns cortes soltos: nada em fila
    co=[[(-60,-116,1),(-62,-140,8),(-84,-152,8),(-104,-140,5),(-102,-124,2)],[(-40,-196,1),(-46,-222,9),(-70,-238,10),(-98,-228,8),(-104,-206,5),(-90,-196,2)],[(44,-262,1),(40,-290,10),(18,-310,10),(-12,-306,8),(-24,-286,6),(-12,-272,3),(0,-276,1)],[(126,-266,1),(126,-288,7),(108,-304,7),(86,-298,3)],[(-24,-150,1),(-34,-166,5),(-50,-168,2)],[(206,-270,1),(210,-290,7),(194,-306,6),(174,-302,2)],[(60,-250,1),(76,-258,5),(92,-252,1)],[(268,-262,1),(264,-276,4),(250,-280,1)]]
    fu=fu.difference(U([risco([(X+x,Y+y,w) for x,y,w in s]) for s in co]))
    pe=Point(X+20,Y-16).buffer(62) # onde a tinta quente vira fumaca
    outros=U(L[:4]+L[5:]).buffer(4.5); fu=fu.difference(outros); perna=L[4]
    return dict(letras=L,fumaca=fu,pe=(X+8,Y-14),brasa=U(fu.difference(perna)),k=k)
def zero(): return dict(letras=Z.r4())
def matadouro():
    """O nome e a testa. M e O viram chifre em lira, de guzera, que fecha para dentro. Orelha caida de zebu feita de galho. 666 e a venta.
    Diferente de proposito do cranio do festival Wacken: aquele e macico, partido ao meio e de chifre aberto."""
    galho=M.galho; T_=M.nome(1)[1]; cx=T_/2
    f=lambda x,y:(lambda u:(cx+(x-cx)*(1.0-.0014*(y-50)*(1-u*u)),y*(1.95-.80*u*u)+46*u*u-52*(1-u*u)))((x-cx)/cx)
    grosso,fino=M.nome(1,1,14,1.42)[0],M.nome(1,1,12,1.08)[0]; g=[warp(q,f) for q in [fino[0]]+grosso[1:8]+[M.nome(1,1,12,1.22)[0][8]]]; av=[warp(q,f) for q in M.nome(1,1,14,.32,3)[0]]
    eixo=[(52,66,8),(6,82,28),(-52,76,44),(-112,36,49),(-146,-34,45),(-150,-112,38),(-122,-188,30),(-68,-250,21),(6,-294,12),(70,-314,0)]
    ch=risco(eixo); esp=U([risco([(x,y,9),(x+dx*.55,y+dy*.4,5),(x+dx,y+dy,.1)]) for x,y,dx,dy in ((-150,16,-34,-26),(-164,-60,-32,-34),(-160,-140,-22,-40),(-120,-206,-10,-42),(-60,-262,4,-38))])
    ore=U(risco([(84,120,10),(20,122,16),(-52,150,17),(-104,200,15),(-128,262,10),(-126,300,0)]),risco([(92,152,8),(50,176,12),(-6,212,12),(-64,254,10),(-126,300,0)]),
          galho(24,146,2.75,96,8,4,2),galho(-40,186,2.5,74,7,7,1),galho(-60,160,3.4,54,8,5,1),galho(-108,214,3.0,56,7,9,1),galho(-40,238,1.9,60,7,3,1),galho(20,200,1.7,54,7,8,1))
    cara=U(risco([(78,116,10),(100,176,25),(136,246,28),(168,322,26),(196,398,23),(222,458,19),(252,500,13),(cx-34,520,6),(cx-20,500,0)]),
          risco([(96,182,0),(140,170,14),(196,178,19),(238,214,9),(cx-32,266,0)]),risco([(116,202,0),(154,236,10),(204,246,14),(238,216,6)]),
          risco([(cx-12,186,0),(cx-20,226,9),(cx-46,262,12),(cx-90,280,0)]),
          risco([(cx-8,548,0),(cx-13,512,8),(cx-8,470,9),(cx-16,436,0)]),risco([(cx-54,452,0),(cx-46,486,7),(cx-22,476,0)]),
          galho(126,236,2.7,92,10,4,2),galho(160,308,2.7,80,9,7,2),galho(190,384,2.6,70,8,3,2),galho(216,446,2.3,60,8,8,1),galho(250,502,1.9,46,7,5,1))
    raiz=U(galho(-70,92,2.2,90,11,4,2),galho(-128,50,2.8,70,9,6,1),galho(30,84,1.9,60,9,5,1))
    cara=cara.buffer(1.7); ore=ore.buffer(1.5); s6=[q.buffer(1.2) for q in M.tres(cx,306,1.02,60,1.18,peso=1.15)]
    return dict(nome=U(g),avesso=M.dupla(av,cx),chifre=M.dupla([ch],cx),espinho=M.dupla([esp],cx),orelha=M.dupla([ore],cx),cara=M.dupla([cara,raiz],cx),seis=U(s6),eixo=eixo,cx=cx)
def poe(d,x,y,w,h):
    "encaixa todas as camadas juntas; devolve o dicionario na escala nova e (escala, ox, oy)"
    pl=[]; 
    for v in d.values():
        for g in (v if isinstance(v,list) else [v]):
            if hasattr(g,'geom_type'): pl.append(g)
    b=U(pl).bounds; k=min(w/(b[2]-b[0]),h/(b[3]-b[1])); ox=x+(w-k*(b[2]-b[0]))/2-b[0]*k; oy=y+(h-k*(b[3]-b[1]))/2-b[1]*k
    t=lambda g: af.affine_transform(g,[k,0,0,k,ox,oy]) if hasattr(g,'geom_type') else g
    return {n:([t(g) for g in v] if isinstance(v,list) else t(v)) for n,v in d.items()},(k,ox,oy)
if __name__=='__main__':
    from PIL import Image
    F=Folha(1800,760,'#efece4')
    for i,(d,ks) in enumerate(((tabaxixe(),('letras','fumaca')),(zero(),('letras',)),(matadouro(),('nome','avesso','chifre','espinho','orelha','cara','seis')))):
        d,_=poe(d,i*600+20,20,560,720)
        for n in ks:
            for g in (d[n] if isinstance(d[n],list) else [d[n]]): F.poe(g,'#15130f')
    Image.fromarray(F.np()).convert('RGB').save('/home/claude/out/finais-pb.png')
