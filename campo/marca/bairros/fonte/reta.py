# A LETRA RETA, terceira versao. Uma regra so: tudo que e em pe e reto, tudo que e deitado sobe a MESMA ladeira, e a cintura fica na mesma altura na palavra inteira.
# O "rolo" e um losango inclinado na ladeira: a ponta de cada haste ja sai cortada. Desenho nosso, do zero.
import math
K=.60; V=250; R=K*V     # inclinacao, distancia entre hastes, subida
H=1000; T=H-R           # teto da esquerda
def L(c):               # c = altura da cintura na haste da esquerda
    m=c+R; f=lambda x:c+K*x
    return {
'A':(V,[[(0,0),(0,T),(V,H),(V,0)],[(0,c),(V,m)]]),
'B':(V,[[(0,H),(0,0)],[(0,T),(V-14,H-9),(V-14,m+118),(150,f(150))],[(0,c),(V,m),(V,R),(0,0)]]),
'C':(V-14,[[(V-14,H-9),(0,T),(0,0),(V-14,R-9)]]),
'D':(V,[[(0,H),(0,0)],[(0,H-10),(V,T+40),(V,R),(0,0)]]),
'E':(V-24,[[(V-24,H-14),(0,T),(0,0),(V-24,R-14)],[(0,c),(V-60,f(V-60))]]),
'F':(V-24,[[(V-24,H-14),(0,T),(0,0)],[(0,c),(V-56,f(V-56))]]),
'G':(V,[[(V-6,H-4),(0,T),(0,0),(V,R),(V,m-120),(168,f(168)-120)]]),
'H':(V,[[(0,H),(0,0)],[(V,H),(V,0)],[(0,c),(V,m)]]),
'I':(0,[[(0,H),(0,0)]]),
'J':(V-30,[[(V-30,H),(V-30,R-18),(0,0)]]),
'K':(V,[[(0,H),(0,0)],[(V,H),(V,H-150),(0,c)],[(70,c+80),(V,c-190),(V,0)]]),
'L':(V-30,[[(0,H),(0,0),(V-30,R-18)]]),
'M':(V*1.72,[[(0,0),(0,H),(V*.86,c),(V*1.72,H),(V*1.72,0)]]),
'N':(V,[[(0,0),(0,H),(V,0),(V,H)]]),
'O':(V,[[(0,0),(0,T),(V,H),(V,R),(0,0)]]),
'P':(V,[[(0,H),(0,0)],[(0,T),(V,H),(V,m),(0,c)]]),
'Q':(V,[[(0,0),(0,T),(V,H),(V,R),(0,0)],[(V-84,230),(V-84,-120)]]),
'R':(V,[[(0,H),(0,0)],[(0,T),(V,H),(V,m),(0,c)],[(96,f(96)),(V,c-150),(V,0)]]),
'S':(V,[[(V,H),(0,T),(0,c+90),(V,c+10),(V,R),(0,0)]]),
'T':(V+44,[[(V/2+22,H-100),(V/2+22,0)],[(0,H-160),(V+44,H+16)]]),
'U':(V,[[(0,H),(0,0),(V,R),(V,H)]]),
'V':(V,[[(0,H),(0,R+70),(V/2,0),(V,R+70),(V,H)]]),
'W':(V*1.72,[[(0,H),(0,0),(V*.86,m-40),(V*1.72,0),(V*1.72,H)]]),
'X':(V,[[(0,H),(0,H-190),(V,190),(V,0)],[(V,H),(V,H-190),(0,190),(0,0)]]),
'Y':(V,[[(0,H),(0,c),(V,m)],[(V,H),(V,R),(0,0)]]),
'Z':(V,[[(0,T),(V,H),(V,H-150),(0,150),(0,0),(V,R)]]),
'0':(V,[[(0,0),(0,T),(V,H),(V,R),(0,0)]]),
'1':(120,[[(0,H-150),(120,H-10),(120,0)]]),
'2':(V,[[(0,T),(V,H),(V,m),(0,c-40),(0,0),(V,R)]]),
'3':(V,[[(0,T),(V,H),(V,m+70),(96,f(96)),(V,c-10),(V,R),(0,0)]]),
'4':(V,[[(0,H),(0,c),(V+30,c+K*(V+30))],[(V-40,H-170),(V-40,0)]]),
'5':(V,[[(V,H),(0,T),(0,c),(V,m),(V,R),(0,0)]]),
'6':(V,[[(V,H),(0,T),(0,0),(V,R),(V,m),(0,c)]]),
'7':(V,[[(0,T),(V,H),(V,H-170),(90,c),(90,0)]]),
'8':(V,[[(0,0),(0,T),(V,H),(V,R),(0,0)],[(0,c),(V,m)]]),
'9':(V,[[(V,m),(0,c),(0,T),(V,H),(V,R),(0,0)]]),
'.':(0,[[(0,52),(0,0)]]),',':(20,[[(20,52),(0,-90)]]),':':(0,[[(0,c+40),(0,c-12)],[(0,52),(0,0)]]),'!':(0,[[(0,H),(0,300)],[(0,52),(0,0)]]),
'?':(V,[[(0,T),(V,H),(V,m),(110,f(110)),(110,290)],[(110,52),(110,0)]]),'-':(170,[[(0,c-60),(170,c-60+K*170)]]),'–':(260,[[(0,c-80),(260,c-80+K*260)]]),
'“':(120,[[(0,H),(0,H-120)],[(120,H),(120,H-120)]]),'”':(120,[[(0,H),(0,H-120)],[(120,H),(120,H-120)]]),'"':(120,[[(0,H),(0,H-120)],[(120,H),(120,H-120)]]),"'":(0,[[(0,H),(0,H-120)]]),'’':(0,[[(0,H),(0,H-120)]]),
'/':(230,[[(0,-40),(230,H+40)]]),'·':(0,[[(0,c+60),(0,c+8)]]),'+':(200,[[(100,c+190),(100,c-90)],[(0,c-10),(200,c+110)]])}
AC={'acute':[[(-30,0),(70,130)]],'grave':[[(-70,130),(30,0)]],'circ':[[(-100,0),(0,112),(100,40)]],'tilde':[[(-125,0),(-40,95),(40,30),(125,125)]],'ced':[[(0,-20),(0,-120),(-80,-168)]]}
COMP={'Á':('A','acute'),'À':('A','grave'),'Â':('A','circ'),'Ã':('A','tilde'),'É':('E','acute'),'Ê':('E','circ'),'Í':('I','acute'),'Ó':('O','acute'),'Ô':('O','circ'),'Õ':('O','tilde'),'Ú':('U','acute'),'Ç':('C','ced')}
def seg(a,b,w,t):       # losango varrido
    q=[(-w/2,-K*w/2-t/2),(w/2,K*w/2-t/2),(w/2,K*w/2+t/2),(-w/2,-K*w/2+t/2)]; P=[(p[0]+x,p[1]+y) for p in(a,b) for x,y in q]; return casco(P)
def casco(P):
    P=sorted(set((round(x,3),round(y,3)) for x,y in P)); cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); lo=[]; up=[]
    for p in P:
        while len(lo)>1 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in P[::-1]:
        while len(up)>1 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
def ponta(p,q,w,t,k):   # a lasca: haste em pe termina em faca; barra termina em bico
    dx,dy=p[0]-q[0],p[1]-q[1]; x,y=p; u=dx/dy if dy else 0
    if abs(dy)>1.4*abs(dx):
        s=1 if dy>0 else -1; g=lambda X,Y:(x+s*X+u*s*Y,y+s*Y); return [g(-w/2,-K*w/2-t/2-w*.5),g(w/2,-w*.5),g(w/2,K*w/2+t/2-1),g(w/2+w*.10,K*w/2+t/2+w*.95*k),g(-w/2,-K*w/2+t/2-2)]
    s=1 if dx>0 else -1; m=dy/dx
    if abs(m-K)>.25: return None
    e=w*.62*k; f=lambda X,Y:(x+s*X,y+s*Y); return [f(w/2-2,K*w/2-t/2),f(w/2+e*.25,K*(w/2+e*.25)-t/2),f(w/2+e,K*(w/2+e)+t/2),f(w/2-2,K*w/2+t/2)]
def encosta(p,tr,eu):      # a ponta morre numa haste vizinha? entao nao leva bico
    return any(i!=eu and abs(a[0]-b[0])<3 and abs(p[0]-a[0])<4 and min(a[1],b[1])-20<=p[1]<=max(a[1],b[1])+20 for i,l in enumerate(tr) for a,b in zip(l[:-1],l[1:]))
def poligonos(tr,w,t,ex=1.,ey=1.,k=1.):
    R_=[]
    for eu,l0 in enumerate(tr):
        l=[(x*ex,y*ey) for x,y in l0]; fe=l0[0]==l0[-1]; R_+=[seg(a,b,w,t) for a,b in zip(l[:-1],l[1:])]
        if not fe:
            for i,j in((0,1),(-1,-2)):
                if encosta(l0[i],tr,eu): continue
                kk=k*min(1,math.hypot(l0[i][0]-l0[j][0],l0[i][1]-l0[j][1])/150); 
                r=ponta(l[i],l[j],w,t,kk*(1 if kk>.8 else .4)); r and R_.append(r)
    return R_
def letra(ch,c=420):
    bc,ac=COMP.get(ch,(ch,None)); l,tr=L(c)[bc]; return l,tr,ac
def linha(txt,c=420,w=100,t=66,ex=1.,esp=92,espaco=230,larg=None,k=1.,alt=1.):
    """Palavra inteira, mesma regra. larg = largura exata pedida (o espaco entre hastes abre, o rolo nao engorda). Devolve [(letra,[poligonos])], largura; y para cima."""
    its=[letra(ch,c) if ch!=' ' else None for ch in txt.upper()]; n=sum(1 for i in its if i); nat=sum(i[0] for i in its if i); fixo=n*w+(n-1)*esp+sum(espaco for i in its if not i)
    if larg: ex=(larg-fixo)/nat
    x=0; S=[]
    for ch,i in zip(txt.upper(),its):
        if i is None: x+=espaco; continue
        l,tr,ac=i; P=poligonos(tr,w,t,ex,alt,k)
        if ac: m=.8; A=[[(l/2*ex+a*m,((H*alt+w*.95 if bool(1) else 0) if ac!='ced' else 0)+b*m) for a,b in q] for q in AC[ac]]; P+=[p for q in A for p in [seg(a,b,w*.74,t*.74) for a,b in zip(q[:-1],q[1:])]]
        dl={'T':-40,'J':-24}.get(ch,0)*1.; S.append((ch,[[(a+x+w/2+dl,b) for a,b in p] for p in P])); x+=l*ex+w+esp+{'T':-52,'L':-30,'F':-34,'E':-6,'C':-6}.get(COMP.get(ch,(ch,))[0],0)+dl
    return S,x-esp
def svg(txt,**kw):
    S,l=linha(txt,**kw); return ' '.join('M'+'L'.join(f'{a:.0f} {-b:.0f}' for a,b in (p if sum(u[0]*v[1]-v[0]*u[1] for u,v in zip(p,p[1:]+p[:1]))>0 else p[::-1]))+'Z' for _,P in S for p in P),l
if __name__=='__main__':
    o=[]; y=170
    def poe(txt,h=100,x=40,cor='#111',**kw):
        global y; d,l=svg(txt,**kw); s=h/1000; al=kw.get('alt',1); y+=h*al; o.append(f'<path transform="translate({x} {y}) scale({s})" d="{d}" fill="{cor}"/>'); y+=62
    poe('ABCDEFGHIJKLM'); poe('NOPQRSTUVWXYZ'); poe('0123456789 ÁÃÇÊÕ?!'); poe('GRAJAÚ',190); poe('NINGUÉM É REPETIDO',130); poe('ESSE MAPA TÁ MUITO TOSCO',90,c=600); poe('CR1ME HED1ONDO',90,alt=2.2); poe('CAPÃO REDONDO',90,larg=9000); poe('LETRA',150,w=150,t=100,esp=70)
    open('p.html','w').write(f'<body style="margin:0;background:#efece3"><svg width="1300" height="{y+40}">'+''.join(o)+'</svg>'); print(y)
