import anima_liberdade as A, logos as L, numpy as np; from PIL import Image,ImageFilter,ImageDraw; import sys
E=2; w,h=A.w,A.h
t=L.tigela(); im0=t.img(); im0.save('tigela.png'); YB=im0.resize((620*E,260*E),Image.LANCZOS); pu=L.puxado().img(); pu.save('puxado.png'); PU=pu.resize((620*E,260*E),Image.LANCZOS)
def cena():
    im=Image.new('RGBA',(w,h)); P=Image.new('RGBA',(w,h)); k=.62
    lu=Image.new('L',(w,h)); d=ImageDraw.Draw(lu)
    for p in A.PO: P.alpha_composite(p)
    for x,v,i in A.GA: q,ax,ay=A.gira(A.LA1,30,7.5,0); A.cola(P,q,x*E-ax,(A.OY+L.LY)*E-ay)
    for j,(x,c) in enumerate([(L.esp(a,v),(i+(3 if v>0 else 0))%6) for v in(-1,1) for i,a in enumerate((126,172,212))]): q,ax,ay=A.gira(A.TI[c],20,6,0,1.1); A.cola(P,q,x*E-ax,(A.OY+36)*E-ay)
    H2=P.crop((0,60*E,310*E,325*E)); D2=P.crop((310*E,60*E,620*E,325*E)); r=lambda q:q.resize((int(q.width*k),int(q.height*k)),Image.LANCZOS); H2,D2=r(H2),r(D2); y=150*E
    for xx in(-4,): A.cola(im,H2,xx*E,y); A.cola(im,D2,w-D2.width-xx*E,y)
    hl=Image.new('L',(w,h)); d=ImageDraw.Draw(hl)
    for x,v,i in A.GA: X=(x*k-4) if v<0 else 620-((620-x)*k-4); Y=150+(A.OY+66-60)*k; d.ellipse([(X-20)*E,(Y-20)*E,(X+20)*E,(Y+20)*E],fill=120)
    g=Image.new('RGBA',(w,h),(255,168,78,0)); g.putalpha(hl.filter(ImageFilter.GaussianBlur(30))); b=Image.new('RGBA',(w,h)); b.alpha_composite(g); b.alpha_composite(im); im=b
    fr=YB.copy(); ma=Image.new('L',YB.size); ImageDraw.Draw(ma).rectangle([0,0,YB.width,int(150*E)],fill=255); A.cola(im,YB,0,40*E); m2=np.asarray(PU,'f4').copy(); yy=np.arange(PU.height)[:,None]/E; m2[...,3]*=np.clip((122-yy)/9,0,1); A.cola(im,Image.fromarray(m2.astype('u1'),'RGBA'),0,40*E)
    N=A.I.crop((90*E,150*E,530*E,275*E)); N=N.resize((int(N.width*1.22),int(N.height*1.22)),Image.LANCZOS); s=Image.new('RGBA',N.size); s.putalpha(N.getchannel('A').point(lambda v:int(v*.75))); so=Image.new('RGBA',(w,h)); A.cola(so,s,(w-N.width)//2+4,212*E+10); im.alpha_composite(so.filter(ImageFilter.GaussianBlur(9))); A.cola(im,N,(w-N.width)//2,212*E); return im
B=cena(); a=A.quadro(1.45); W2,H2=1040,671; n=Image.new('RGB',(1550,1000),(54,50,60)); q=B.resize((1550,1000),Image.LANCZOS); n.paste(q,(0,0),q)
n.save('q.jpg',quality=90); B.save('liberdade_b.png')
