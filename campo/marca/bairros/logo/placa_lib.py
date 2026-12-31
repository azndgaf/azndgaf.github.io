# Liberdade: a tabua do poste da rua É o letreiro. Um objeto so: tabua pintada com o nome, lanternas penduradas, uma falhando
from seco import *
import logos as LG
def sobe(x,k=17,cx=310,hw=268): return k*np.abs((np.asarray(x)-cx)/hw)**3.0
def madeira(t,g,y0,y1,luzx=(),c1=(214,34,28),c2=(150,14,18),des=.715):
    m=ras(g); fora=np.clip((suave(dil(m,1.3),1.6)-.5)*2.6+.5,0,1); t.poe(cor(0,0,0)*np.ones((3,1,1)),suave(mov(fora,1.5,6),3*S)*.42); lado=corpo(fora,1.0,6.5); t.poe(cor(38,7,9)*np.ones((3,1,1)),suave(lado,1))
    li=corpo(m,.8,5.2); t.poe(cor(104,14,16)*(.75+.4*rui(111,(2,1),(1,.5),ax=14)),li)
    ve=rui(101,(2.4,1),(1.1,.7),(5,.6),ax=18,ay=.9); no_=rui(104,(40,1),(16,.6),ax=2.6); n=relevo(m,2.4,extra=ve*.8+no_*3); df,sp=luz(n,esp=26); d=rui(102,(30,1),(10,.9),(3.5,.6),(1.4,.35),ax=2.0); bd=np.clip(1-nd.distance_transform_edt(m>.5)/(7*S),0,1); ds=forca(d+bd*.20,des,des+.045)
    c=lerp(cor(*c1),cor(*c2),np.clip((Y/S-y0)/(y1-y0),0,1))*(.90+.17*ve); md=lerp(cor(92,58,40),cor(158,112,78),ve); bo=np.clip(suave(ds,2.2)*1.6,0,1)*(1-ds); c=lerp(c,cor(78,8,10),bo*.55); c=lerp(c,md,ds*.92); suj=forca(rui(105,(26,1),(8,.6),ax=.6,ay=3.4),.55,.75); c=c*(1-.13*suj)
    L_=0
    for x,y,o in luzx: L_=L_+o*np.exp(-(((X/S-x)/58)**2+((Y/S-y)/46)**2))
    c=c*(.50+.66*df)*(.86+.55*L_)+cor(255,150,70)*L_*.13+sp*.30; t.poe(np.clip(c,0,1),m); return m,ds,L_,df
def lanternas(t,P,esc,liga):
    for i,(x,y) in enumerate(P):
        q=LG.lanterna(liga[i]).img().crop([int(v*4) for v in(280,52,340,110)]); q=q.resize((int(q.width*esc),int(q.height*esc)),Image.LANCZOS); a=np.zeros((4,H,W),'f4'); r=np.asarray(q,'f4').transpose(2,0,1)/255; x0,y0=int((x-30*esc)*S),int((y-6*esc)*S); hh=min(r.shape[1],H-y0); a[:,y0:y0+hh,x0:x0+r.shape[2]]=r[:,:hh]; m=a[3]
        if liga[i]>.3: t.poe(cor(255,156,74)*np.ones((3,1,1)),np.clip(suave(m,10*S/2)*.44+suave(m,24*S/2)*.34,0,1)*liga[i])
        sombra(t,m,1.5,4,4,.4); t.poe(a[:3],m)
def kanban(nl=3,fonte='Reg',liga=None):
    t=Tela(); n=120; cx,hw=310,268; xs=[cx-hw+2*hw*k/n for k in range(n+1)]; T0,B0=58,134
    top=[(x,T0-float(sobe(x,30))) for x in xs]; bot=[(cx+(x-cx)*.955,B0-float(sobe(x,17))) for x in xs[::-1]]; g=Polygon(top+bot).buffer(0)
    esp_=150 if nl==3 else 98; esc=1.34 if nl==3 else 1.06; px=[cx+esp_*(i-(nl-1)/2) for i in range(nl)]; P=[(x,B0-float(sobe(x,17))+9) for x in px]; liga=liga or [1]*nl
    for (x,y),l in zip(P,liga): t.poe(cor(22,18,18)*np.ones((3,1,1)),ras(box(x-1.5,y-12,x+1.5,y+4)))
    lanternas(t,P,esc,liga); m,ds,L_,df=madeira(t,g,T0-14,B0,[(x,y+22,l) for (x,y),l in zip(P,liga)])
    # nome pintado a mao na madeira, acompanhando a curva, gasto junto com a tinta de baixo
    L=nome(fonte,'LIBERDADE',462,122,1.0 if fonte=='Reg' else .98,4,par=PAR if fonte=='Reg' else KP); b=unary_union(L).bounds; hl=b[3]-b[1]; al=57; f=lambda x,y:(x,(122-(122-y)*(al/hl)*(1+.17*abs((x-cx)/hw)**2.4))-float(sobe(x,23))); G=unary_union([R5.dobra(q,f) for q in L]); mg=ras(G)
    k=np.clip(suave(mg,1.0)+(rui(131,(1.6,1),(3,.5))-.5)*.16,0,1); k=np.clip((k-.5)*7+.5,0,1); ga=forca(rui(132,(16,1),(5,.9),(1.8,.6),ax=2.2),.735,.79); a=k*(1-.8*ga)*(1-ds*.8); t.poe(cor(70,6,8)*np.ones((3,1,1)),suave(mov(k,1.0,1.8),1.6)*.62*m); vc=rui(101,(2.4,1),(1.1,.7),(5,.6),ax=18,ay=.9); n_=relevo(k,1.1,extra=vc*.7,forte=.75); d2,s2=luz(n_); c=lerp(cor(250,238,206),cor(236,206,152),np.clip((Y/S-60)/66,0,1))*(.95+.08*vc)*(.56+.56*d2)*(.94+.26*L_)+cor(255,176,96)*L_*.10; t.poe(np.clip(c,0,1),a)
    for x in(cx-hw+15,cx+hw-15):   # parafuso
        y=95-float(sobe(x,23)); q=ras(Point(x,y).buffer(3.1)); n_=relevo(q,2.4); d2,s2=luz(n_); t.poe(cor(26,8,8)*np.ones((3,1,1)),dil(q,.8)*.8); t.poe(np.clip(cor(120,104,92)*(.35+.9*d2)+s2*.4,0,1),q); t.poe(cor(40,24,20)*np.ones((3,1,1)),ras(AF.rotate(box(x-2.4,y-.5,x+2.4,y+.5),35))*.8)
    return t
if __name__=='__main__':
    w,h=1240,520; n=Image.new('RGB',(w,900)); g=np.linspace(0,1,n.height)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(n.height,w,3)).astype('u1').copy())
    for i,(a,f,l) in enumerate(((3,'Reg',[1,1,1]),(5,'Reg',[1,1,1,0,1]))): q=kanban(a,f,l).img().resize((w,h),Image.LANCZOS); n.paste(q,(0,i*430+5),q); q.save(f'kanban_{i}.png')
    n.save('q.jpg',quality=93)
