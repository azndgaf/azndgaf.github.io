# sinalização da Farmácia Anchieta: tudo o que é da casa, em mm
import json
from artes import *
from farmacia import P
PE,GE,CO,AG='#0B4F6C','#E8F4F2','#F0694B','#A9D6DB';N='archivo-black-400';NP={'cor':(GE,PE,CO,'#FFFFFF'),'sim':'selo'}
sel=lambda x,y,s,a=CO,f='#FFFFFF',b=AG:fig(dict(sim='selo',cor=0),x,y,s,(f,PE,a,b))
A=[]
def a(id,W,H,h): A.append((id,W,H,h))
a('letreiro-fundo',3600,560,ret(0,0,3600,560,PE)+ret(0,520,3600,40,CO)) if 0 else None
a('sacola',280,380,ret(0,0,280,380,GE)+''.join(ret(0,y,280,3,AG) for y in range(300,380,9))+sel(140,118,130)+tx('Farmácia','barlow-condensed-700',26,140,196,220,PE,'center')+tx('Anchieta',N,46,140,218,232,PE,'center')+tx('Dói onde?','caveat-brush-400',20,140,274,200,CO,'center'))
a('sacola-verso',280,380,ret(0,0,280,380,GE)+''.join(ret(0,y,280,3,AG) for y in range(300,380,9))+tx('Dói onde?','caveat-brush-400',92,140,120,240,CO,'center')+tx('Desde 1958 perguntando.',BASE,12,140,226,220,PE,'center'))
a('bordado',90,42,ret(0,0,90,42,'#F7F8F6')+sel(15,21,22)+tx('Farmácia Anchieta',BC,9,29,10,57,PE)+tx('Dói onde?','caveat-brush-400',10,29,22,57,CO))
a('camiseta-costas',300,200,ret(0,0,300,200,PE)+tx('Dói onde?','caveat-brush-400',92,150,40,270,'#FFFFFF','center')+tx('Farmácia Anchieta',BC,20,150,150,240,AG,'center'))
for i,(n,c) in enumerate((('Dona Neide','farmacêutica'),('Wesley','balcão'),('Rosângela','caixa'))): a(f'cracha-{i+1}',54,86,ret(0,0,54,86,'#FFFFFF')+ret(0,0,54,40,PE)+sel(27,21,28)+tx(n,N,7,27,48,46,PE,'center')+tx(c,BC,6,27,59,46,CO,'center')+tx('Farmácia Anchieta',BASE,3,27,76,46,PE,'center'))
for id,t,s in (('dor','Dor','cabeça, corpo e segunda-feira'),('barriga','Barriga','entrada e saída'),('gripe','Gripe e garganta','leve lenço'),('casa','Pele e banho','do couro ao cabelo'),('boca','Boca','escove antes de perguntar'),('energia','Energia','para subir a Augusta')): a('testeira-'+id,1000,150,ret(0,0,1000,150,PE)+ret(0,138,1000,12,CO)+tx(t,N,82,36,28,560,'#FFFFFF')+tx(s,'caveat-brush-400',52,960,46,400,AG,'right'))
def placa(id,W,H,t,s,c=PE,f='#FFFFFF'): a(id,W,H,ret(0,0,W,H,c)+ret(4,4,W-8,H-8,'none',f'border:{u(1.2)} solid {f}')+tx(t,N,H*.34,W/2,H*.16,W*.86,f,'center')+tx(s,'barlow-600',H*.13,W/2,H*.62,W*.82,f,'center'))
placa('placa-balcao',400,160,'Balcão','Pode falar baixo. A gente escuta.');placa('placa-caixa',400,160,'Caixa','Nota no CPF e melhoras.',CO);placa('placa-pressao',300,220,'Pressão','Sente, respire e pare de discutir.');placa('placa-geladeira',220,110,'Não abra','A chave está com a dona Neide.','#FFFFFF',CO);placa('placa-empurre',160,80,'Empurre','',PE)
a('placa-horario',220,260,ret(0,0,220,260,GE)+sel(110,46,58)+tx('Aberta',N,30,110,86,180,PE,'center')+tx('Seg. a sáb.<br>7h às 23h',BC,56,110,126,180,PE,'center',extra='line-height:1.05;')+tx('Dom. 8h às 20h',BC,20,110,196,180,PE,'center')+tx('Dor não marca hora. A gente, sim.','caveat-brush-400',18,110,224,196,CO,'center'))
PX={i['id']:i['preco'] for i in json.load(open(AQ+'/../../../economia/precos.json'))['itens']}
rs=lambda v:f'{v:.2f}'.split('.')
for p in P:
    v=PX.get(p['preco']);W,H=82,38;nm=p['nome']+(' '+p['sub'].split(',')[-1].strip() if p['nome']=='Suor' else '')
    h=ret(0,0,W,H,'#FFFFFF')+ret(0,0,W,3,PE)+tx(nm,BC,7.5,3,5,W-6,PE,max=7.5)+tx(p['qtd'],BASE,3.2,3,14,34,PE,max=3.2)+barras(3,22,30,8,p['id'])
    if v: x,y=rs(v);h+=tx(f"<span style='font-size:.42em;vertical-align:.75em'>R$ </span>{x}<span style='font-size:.52em;vertical-align:.62em'>,{y}</span>",N,20,W-3,14,42,CO,'right')
    else: h+=tx('preço<br>no balcão','caveat-brush-400',19,W-5,14.5,36,CO,'right',extra='line-height:.95;')
    a('etiqueta-'+p['id'],W,H,h)
Q={p['id']:p for p in P}
def cartaz(id,pid,t1,t2,t3,F,T,V,B,rot=0):
    p=dict(Q[pid]);W,H=297,420;R=700
    raios="<svg style='left:%s;top:%s;width:1px;height:1px'><g transform='scale(4)' opacity='.5'>"%(u(W/2),u(210))+''.join(f"<path d='M0 0L{R*math.cos(q):.1f} {R*math.sin(q):.1f}L{R*math.cos(q+.13):.1f} {R*math.sin(q+.13):.1f}Z' fill='{B}'/>" for q in [i*2*math.pi/24 for i in range(24)])+'</g></svg>'
    o=ret(0,0,W,H,F)+raios+tx(t1,p['fonte'],66,W/2,26,W-36,V,'center')
    W0,H0=p['med'][:2];k=min(210/W0,150/H0);o+=f"<div class='f' style='left:{u(W/2-W0*k/2)};top:{u(208-H0*k/2)};width:{u(W0*k)};height:{u(H0*k)};transform:rotate(-6deg);box-shadow:0 {u(4)} {u(10)} rgba(0,0,0,.35)'><div style='left:0;top:0;width:{u(W0)};height:{u(H0)};transform-origin:0 0;transform:scale({k})'>{frente(p,W0,H0)}</div></div>"
    o+=tx(t2,N,42,W/2,312,W-44,T,'center')+ret(0,372,W,48,PE)+sel(28,396,36)+tx('Farmácia Anchieta',BC,20,54,386,130,'#FFFFFF')+tx(t3,'caveat-brush-400',24,W-14,384,96,AG,'right');a(id,W,H,o)
cartaz('cartaz-tira-zica','tira-zica','Deu ruim?','Leve 3, pague 2.','até a próxima','#FFF4D6','#1D2B53','#F2552C','#FFC21A')
cartaz('cartaz-costas','costas-quentes','Segunda?','Você não está só.','cinco por caixa','#FFF1DA','#8E1F12','#D93A21','#FFB52E')
cartaz('cartaz-ziper','ziper','Zíper','Só no balcão. Com receita.','fale baixo','#F3F1EC','#17181C','#17181C','#E4DED0')
cartaz('cartaz-feijoada','feijoada','Sábado, 17h','O estômago lembra.','estamos abertos','#FFE9C2','#4A130C','#7A2418','#F2A33A')
if __name__=='__main__':
    fotografa(A,'/tmp/x/sinal_farmacia',{p['fonte'] for p in P}|{N,'caveat-brush-400'});print(len(A))
