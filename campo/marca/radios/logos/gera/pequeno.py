"""Versoes de uma cor (vetor) e a pequena, de 40 px, REDESENHADA: outra letra, menos coisa, na grade do pixel.
A pequena e desenhada em 40 unidades de largura; cada traco tem no minimo 2 px e cada vao no minimo 1 px."""
from traco import *; import finais as Fi, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','finais')
def P(*p): return Polygon(p)
def tabaxixe40():
    "so o X, a perna que vira fumaca e tres rolos. 40 x 34"
    X=forma([(13,12,'c'),(21,11,'c'),(25.5,17.5,'c'),(30,11,'c'),(39,12,'c'),(31,22,'c'),(40,33,'c'),(30.5,34,'c'),(25.5,27,'c'),(21,33.6,'c'),(14,34,'c'),(20,22,'c')],mole=.5)
    f=U(risco([(20,31.5,5),(13,33,4.6),(6.5,30.5,4.4),(4.5,24,4.6),(5.5,17,6)]),Point(5.6,14).buffer(5),Point(10,7.2).buffer(5.6),Point(18.5,4.6).buffer(4.4),risco([(18,5,7),(26,5.4,4.6),(33,6.2,3),(38.5,3.4,1)]))
    f=f.buffer(.8).buffer(-.8).difference(U(risco([(7.4,11.2,.4),(8.4,7.2,1.5),(12,6.4,1.4),(13,9.2,.6)]),risco([(3.4,18.6,.6),(5.4,16.4,1.3),(8,18,.6)])))
    return [X.difference(risco([(9,30,1),(16,30,1)]).buffer(0)) ,f.difference(X.buffer(1.0).intersection(box(0,0,40,29)))]
def zero40():
    "so CEM, subindo, com a borracha saindo de tras. 40 x 30"
    c=P((9.4,30),(8,27.6),(9.4,17.6),(12.4,14.8),(17.4,12.8),(16.6,17.2),(13,18.6),(12.2,25.6),(16.4,25.6),(15.6,30))
    e=P((17.4,30),(19.4,12),(26.6,8.6),(26,13),(22.8,14.4),(22.4,17.6),(25.4,16.6),(25,20.4),(22,21.2),(21.6,25.6),(25,25.6),(24.4,30))
    m=P((26,30),(28.2,8),(32,5.6),(33,15.6),(36.4,2.6),(40,0),(40,30),(36.6,30),(36.8,13),(34,23.6),(32,23.6),(30.6,13.4),(29.4,30))
    r=[P((0,30),(6.8,28),(7,30)),P((2.4,26),(7.2,24),(7,26)),P((4.4,22),(7.9,20),(7.6,22))]
    return [c,e,m]+r
def matadouro40():
    "chifre em lira, orelha caida, cara cheia com o M na testa e dois talhos de olho. Sem galho, sem 666. 40 x 38"
    e=risco([(15,18.6,2.6),(8,18.8,4.4),(2.8,13.8,4.6),(3.2,7,3.6),(8,2.4,2.4),(13.4,1.2,.8)]); o=forma([(12.6,21.4,'c'),(7,22),(1.6,25.4),(2,30,'c'),(8,27.6),(12.6,25,'c')])
    c=forma([(11.6,20,'c'),(13.4,10,'c'),(16.2,13,'c'),(20,18,'c'),(20,38,'c'),(17,37.2,'c'),(15.4,31),(12.6,25,'c')]).difference(P((13.6,21.6),(18.6,25.6),(18.2,27.2),(14.6,25)))
    c=c.difference(P((17.2,32),(18.6,32),(18.6,35.6),(17.8,35.4))); h=U(e,o,c); return [U(h,af.scale(h,-1,1,origin=(20,0)).buffer(.02))]
PEQ=dict(tabaxixe=(tabaxixe40,40,36),zeroacem=(zero40,40,30),matadouro=(matadouro40,40,38))
def cheio():
    t=Fi.tabaxixe(); L=t['letras']; fu=t['fumaca'].difference(U(L).buffer(4.5)); fu=t['fumaca'].difference(U(L[:4]+L[5:]).buffer(4.5))
    m=Fi.matadouro(); mt=U(m['nome'],m['chifre'],m['espinho'],m['orelha'],m['cara'],m['seis'],m['avesso'].difference(m['nome'].buffer(3.2)))
    return dict(tabaxixe=U(L,fu),zeroacem=U(Z4()),matadouro=mt.buffer(1.0).buffer(-1.0))
def Z4(): 
    L=Fi.zero()['letras']; o=[]
    for i,g in enumerate(L): 
        for h in L[i+1:]: g=g.difference(h.buffer(2.6))
        o.append(g)
    # borracha em uma cor: feixe de riscos secos embaixo
    b=U(L).bounds; r=np.random.RandomState(3)
    for i in range(5):
        y=b[3]+15+i*8.4; x0=b[0]-60+i*44+24*r.rand(); x1=b[2]+26-i*70-40*r.rand(); g=risco([(x0,y+16,.4),((x0*2+x1)/3,y+8,4.2),((x0+x1*2)/3,y+2.4,5.4),(x1,y,1)])
        for q in range(3): h=x0+(x1-x0)*(.2+.6*r.rand()); g=g.difference(risco([(h,y+12,.3),(h+40,y+5,2),(h+90,y+3,.3)]))
        o.append(g)
    return o
def svg(g,nome,cor='#000000',folga=.04):
    b=g.bounds; f=folga*(b[2]-b[0]); open(nome,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{b[0]-f:.2f} {b[1]-f:.2f} {b[2]-b[0]+2*f:.2f} {b[3]-b[1]+2*f:.2f}"><path fill="{cor}" fill-rule="evenodd" d="{svgd(g.simplify(.12)) if b[2]-b[0]>100 else svgd2(g)}"/></svg>')
def svgd2(g): return ''.join('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y,*_ in r.coords[:-1])+'Z' for q in getattr(g,'geoms',[g]) for r in [q.exterior,*q.interiors])
def png(g,w,h,nome,k,cor='#000000',bg=None):
    F=Folha(int(w*k),int(h*k),bg); F.c.scale(k,k); F.poe(g,cor); F.S.makeImageSnapshot().save(nome,skia.kPNG)
if __name__=='__main__':
    os.makedirs(D,exist_ok=True)
    for n,g in cheio().items():
        svg(g,f'{D}/{n}-uma-cor.svg'); q=encaixa([g],100,100,3800,2400 if n!='zeroacem' else 2400)[0]; b=q.bounds; q=af.translate(q,60-b[0],60-b[1]); png(q,b[2]-b[0]+120,b[3]-b[1]+120,f'{D}/{n}-uma-cor.png',1)
    for n,(f,w,h) in PEQ.items():
        g=U(f()); svg(g,f'{D}/{n}-40px.svg',folga=0); png(g,w,h,f'{D}/{n}-40px.png',1,'#ffffff'); png(g,w,h,f'{D}/{n}-80px.png',2,'#ffffff')
    # conferencia
    from PIL import Image
    S=Image.new('RGB',(1500,1000),'#0b0f0c'); x=20
    for n in PEQ:
        a=Image.open(f'{D}/{n}-40px.png'); S.paste(Image.new('RGB',a.size,'#7fe07a'),(x,20),a); b=a.resize((a.width*11,a.height*11),0); S.paste(Image.new('RGB',b.size,'#7fe07a'),(x,90),b)
        c=Image.open(f'{D}/{n}-uma-cor.png'); c.thumbnail((450,420),Image.LANCZOS); S.paste(Image.new('RGB',c.size,'#f2efe6'),(x,540),c); x+=490
    S.save('/home/claude/out/peq.png')
