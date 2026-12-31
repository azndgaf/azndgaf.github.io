# linguagem seca: letra bem desenhada, face quase lisa, contorno fino, sombra curta. No maximo um objeto do tamanho de uma letra
from motor import *; import logos as LG
B_='/home/claude/letra3/f/node_modules/@fontsource/'
for n,a in dict(Reg='reggae-one/files/reggae-one-latin-400-normal',Shi='shippori-mincho-b1/files/shippori-mincho-b1-latin-800-normal').items(): M._F[n]=TTFont(f'{B_}{a}.woff2')
def nome(f,txt,larg,base,sy=1.0,ls=0,cx=310,par={}):   # espacejamento no olho: par corrige cada dupla
    L=[];x=0
    for i,ch in enumerate(txt):
        g=M.palavra(f,ch,100,0,0)[0]; b=g.bounds; L.append(AF.translate(g,x-b[0],0)); x+=b[2]-b[0]+ls+par.get(txt[i:i+2],0)
    b=unary_union(L).bounds; k=larg/(b[2]-b[0]); return [AF.translate(AF.scale(g,k,k*sy,origin=(0,0)),cx-larg/2-b[0]*k,base) for g in L]
def plano(t,g,face,tex=None,cont=(20,12,16),ce=1.5,dy=3.2,dx=1.4,fio=None,fe=1.1):
    m=ras(g); dl=lambda r:np.clip((suave(dil(m,r),1.6)-.5)*2.6+.5,0,1); fora=dl(ce+(fe if fio else 0)); t.poe(cor(0,0,0)*np.ones((3,1,1)),suave(mov(fora,1.2,3.4),2.2*S)*.34); t.poe(cor(*cont)*np.ones((3,1,1)),suave(corpo(fora,dx,dy),1.1))
    if fio: t.poe(cor(*fio)*np.ones((3,1,1)),dl(fe))
    gr=rui(7,(2.2,1),(6,.7),(1,.5)); c=face if hasattr(face,'shape') and face.ndim==3 else cor(*face)*np.ones((3,1,1)); c=c*(.955+.09*gr); lu=np.clip(m-nd.shift(m,(.9*S,.5*S),order=1),0,1); so_=np.clip(m-nd.shift(m,(-.9*S,-.5*S),order=1),0,1); c=c+lu*.10-so_*.09; t.poe(np.clip(c,0,1),m); return m
PAR={'LI':-7,'DA':-7,'AD':-4,'RD':0,'ER':0}
def vidro():   # A: a propria letra é a lanterna: vidro leitoso aceso, aro vermelho
    t=Tela(); L=nome('Reg','LIBERDADE',470,170,1.16,5,par=PAR); g=unary_union(L); m0=ras(g); t.poe(cor(255,150,70)*np.ones((3,1,1)),np.clip(suave(m0,9*S/2)*.40,0,1)); d=np.clip(nd.distance_transform_edt(m0>.5)/(6.5*S),0,1); f=lerp(cor(250,196,132),cor(255,247,226),d**.7); plano(t,g,f,fio=(206,30,30),fe=2.0,ce=1.1,cont=(38,8,12)); return t
KP={'LI':-1,'IB':4,'BE':3,'ER':3,'RD':1,'DA':-4,'AD':-2,'DE':4}
def tabua(face=(248,240,222)):   # a tabua vermelha dos postes virou o telhado do nome. mais nada
    t=Tela(); L=nome('Shi','LIBERDADE',446,186,1.13,3,par=KP); g=unary_union(L); b=g.bounds; n=90; mx=(b[0]+b[2])/2; hw=(b[2]-b[0])/2+30; y0=b[1]-17; cu=lambda k:abs(2*k/n-1)
    ci=[(mx-hw+2*hw*k/n,y0-13*cu(k)**3.2) for k in range(n+1)]; ba=[(mx-hw+9+(2*hw-18)*k/n,y0+9.5-9*cu(k)**3.2) for k in range(n,-1,-1)]; plano(t,Polygon(ci+ba).buffer(0),(204,32,32)); plano(t,g,face); return t
def lanterna_():   # o nome e UMA lanterna da rua, do tamanho de uma letra
    t=Tela(); L=nome('Shi','LIBERDADE',418,178,1.13,3,cx=280,par=KP); g=unary_union(L); b=g.bounds; plano(t,g,(248,240,222)); h_=b[3]-b[1]; cx=b[2]+30; y=b[1]+7; us=np.linspace(0,1,50); w=lambda u:h_*.36*(math.sin(math.pi*min(1,max(0,u*.80+.135)))**.62)*(1-.30*max(0,u-.42)**1.25/.5); hh=h_-15; P=Polygon([(cx-w(u),y+u*hh) for u in us]+[(cx+w(u),y+u*hh) for u in us[::-1]]); m=ras(P); t.poe(cor(255,160,84)*np.ones((3,1,1)),suave(m,7*S/2)*.30)
    f=lerp(cor(252,204,146),cor(255,248,228),np.clip(nd.distance_transform_edt(m>.5)/(11*S),0,1)**.7); plano(t,P,f,fio=(204,32,32),fe=2.3,ce=1.3); [plano(t,box(cx-a,y1,cx+a,y2).buffer(1),c,ce=1.0,dy=1.6,dx=.8) for a,y1,y2,c in((h_*.17,y-6,y+1,(44,36,40)),(h_*.165,y+hh-1,y+hh+6.5,(204,32,32)))]; return t
if __name__=='__main__':
    w,h=1240,520; F_=[tabua,lanterna_]; n=Image.new('RGB',(w,820)); g=np.linspace(0,1,n.height)[:,None,None]; g=np.array([40,48,66])*(1-g)+np.array([150,112,96])*g; n=Image.fromarray(np.broadcast_to(g,(n.height,w,3)).astype('u1').copy())
    for i,f in enumerate(F_): q=f().img().resize((w,h),Image.LANCZOS); q.save(f'seco_{f.__name__.strip("_")}.png'); n.paste(q,(0,i*390-60),q)
    n.save('q.jpg',quality=93)
