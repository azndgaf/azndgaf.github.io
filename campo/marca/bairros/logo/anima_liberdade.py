# 4,2 s: o nome acende em silencio, uma petala cai, UM corte, meio segundo de nada, a metade de cima escorrega. Lasca de laca e fio de ouro caindo
import logos as L, motor as Mo, numpy as np, math, os, shutil
from PIL import Image
E=2; OY=70; w,h=620*E,400*E; N=126; FPS=30
def red(t): i=Image.new('RGBA',(w,h)); i.paste(t.img().resize((w,260*E),Image.LANCZOS),(0,OY*E)); return i
I,B,C=red(L.liberdade('inteiro')),red(L.liberdade('baixo')),red(L.liberdade('cima')); K=L.CAM; f0=K['f']; ux,uy=K['u']; fc=lambda x:f0(x)+OY; Y,X=np.mgrid[0:h,0:w].astype('f4'); X/=E; Y/=E
CO=1.42; ES=2.02; rg=np.random.default_rng(12); A=lambda i:np.asarray(i,'f4')/255
def mex(im,dx,dy,rot=0,al=1,c=(310,200),s=1):
    co,se=math.cos(-rot)/s,math.sin(-rot)/s; px,py=(c[0]+dx)*E,(c[1]+dy)*E; o=im.transform((w,h),Image.AFFINE,(co,-se,c[0]*E-co*px+se*py,se,co,c[1]*E-se*px-co*py),Image.BICUBIC)
    if al<1: o.putalpha(o.getchannel('A').point(lambda v:int(v*max(0,al))))
    return o
# petala: inteira e as duas metades
def pet(m):
    g='<defs><linearGradient id="a" x1="0" y1="0" x2=".3" y2="1"><stop offset="0" stop-color="#fff2f4"/><stop offset=".6" stop-color="#f7bccb"/><stop offset="1" stop-color="#e07a98"/></linearGradient><clipPath id="c"><path d="%s"/></clipPath></defs><g clip-path="url(#c)"><path d="M50 92C22 76 12 44 26 20C33 9 43 8 49 18C55 7 66 8 74 20C88 44 78 76 50 92Z" fill="url(#a)"/><path d="M50 90Q47 54 49 22M49 86Q36 62 33 32M51 86Q64 62 67 32" stroke="#d9708f" stroke-width="1.1" opacity=".5" fill="none"/></g>'%{0:'M0 0H100V100H0Z',1:'M0 0H100V38L0 62Z',2:'M0 62L100 38V100H0Z'}[m]
    import cairosvg,io; return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="200" height="200">{g}</svg>'.encode()))).convert('RGBA')
PE=[pet(k) for k in range(3)]
def poe_pet(im,k,x,y,tam,rot,vira,al=1):
    p=PE[k].resize((max(2,int(tam*E*max(.12,abs(vira)))),int(tam*E)),Image.LANCZOS).rotate(rot,Image.BICUBIC,expand=True)
    if vira<0: p=Image.eval(p.convert('RGB'),lambda v:int(v*.84)).convert('RGBA') if 0 else p
    if al<1: p.putalpha(p.getchannel('A').point(lambda v:int(v*max(0,al))))
    x0,y0=int(x*E-p.width/2),int(y*E-p.height/2); so=Image.new('RGBA',p.size); so.putalpha(p.getchannel('A').point(lambda v:int(v*.30)))
    for q,a,b in((so,x0+4,y0+8),(p,x0,y0)):
        if -q.width<a<w and -q.height<b<h: im.alpha_composite(q,(max(0,a),max(0,b)),(max(0,-a),max(0,-b)))
# lascas: saem da linha do corte quando a metade anda
LA=[dict(x=rg.uniform(60,560),v=(rg.uniform(-60,-5),rg.uniform(-70,10)),t=rg.uniform(0,.16),s=rg.uniform(1.2,4.2),w=rg.uniform(-14,14),o=rg.random()<.45,r=rg.uniform(0,6)) for _ in range(74)]
al0=A(I)[...,3]; sob=[x for x in LA if al0[min(h-1,int(fc(x['x'])*E)),int(x['x']*E)]>.4]
from PIL import ImageDraw
shutil.rmtree('liberdade_q',ignore_errors=True); os.makedirs('liberdade_q')
xl=[]; 
for f in range(N):
    t=f/FPS; dc=t-CO; de=t-ES; im=Image.new('RGBA',(w,h)); zo=1.035-.035*min(1,t/CO)
    if de<0:
        a=A(I).copy(); fr=np.clip((t*1.0-X/620*.62-.05)/.42,0,1); fr=fr*fr*(3-2*fr); bri=np.exp(-((t*1.0-X/620*.62-.33)/.10)**2)*.55; a[...,:3]=np.clip(a[...,:3]*(.12+.88*fr[...,None])+bri[...,None]*np.array([1,.86,.6])*a[...,:3].max(-1,keepdims=True),0,1); a[...,3]*=np.clip(fr*2.2,0,1); im=mex(Image.fromarray((a*255).astype('u1'),'RGBA'),0,0,s=zo)
    else:
        q=min(1,de/.20); q=q*q*(1.6-.6*q) if q<1 else 1; tr=math.exp(-max(0,de-.20)*13)*math.sin(max(0,de-.20)*46)*1.5 if de>.2 else 0; d=15*q; sa=np.clip((t-3.80)/.36,0,1); sa=sa*sa
        im.alpha_composite(mex(B,6*q+90*sa*ux,(6*uy+1.4)*q+90*sa*uy+tr*.3,al=1-sa)); im.alpha_composite(mex(C,-d*ux-90*sa*ux+tr*ux,-d*uy-2.2*q-90*sa*uy+tr*.5,al=1-sa))
    # petala: cai em silencio e passa pela linha bem na hora
    px=356+26*math.sin(t*2.6)+0; tp=t/CO; py=20+(fc(356)-20)*tp**1.12
    if dc<.045: poe_pet(im,0,px,py,33,28*math.sin(t*3.1)+14,math.cos(t*3.7+.5),min(1,t/.25))
    else:
        x0=356+26*math.sin(CO*2.6); y0=fc(356); g=max(0,dc-.10); r0=28*math.sin(CO*3.1)+14; v0=math.cos(CO*3.7+.5); al=1-np.clip((t-3.3)/.5,0,1)
        poe_pet(im,1,x0-15*g-13*math.sin(g*2.4),y0-5*min(1,(dc-.045)/.1)+34*g*g*.5+10*g,33,r0+60*g,math.cos(math.acos(np.clip(v0,-1,1))+g*2.4),al); poe_pet(im,2,x0+17*g+11*math.sin(g*2.1),y0+4*min(1,(dc-.045)/.1)+52*g*g*.5+20*g,33,r0-85*g,math.cos(math.acos(np.clip(v0,-1,1))-g*2.9),al)
    # o fio da lamina: 3 quadros para cruzar, some por tras
    if 0<=dc<.60:
        a=np.zeros((h,w),'f4'); hd=np.clip(dc/.075,0,1)*860-110; ta=np.clip((dc-.05)/.34,0,1)*900-160; ds=np.abs((Y-fc(X))/math.hypot(1,uy/ux)); esp=2.2*math.exp(-dc*7)+.42; ca=np.clip((hd-X)/24,0,1)*np.clip((X-ta)/150,0,1); a=np.exp(-(ds/esp)**2)*ca; gl=np.exp(-ds/(9*math.exp(-dc*6)+.8))*ca*.5*math.exp(-dc*7); z=np.clip(a+gl,0,1); im.alpha_composite(Image.fromarray(np.dstack([np.full((h,w),v,'u1') for v in(255,250,238)]+[(z*255).astype('u1')]),'RGBA'))
    if .033<=dc<.115:   # um piscar em preto e branco
        a=np.asarray(im,'f4').copy(); g=a[...,:3].mean(-1); g=np.where(g>96,255,12); a[...,:3]=g[...,None]; im=Image.fromarray(a.astype('u1'),'RGBA')
    if de>0:
        dr=ImageDraw.Draw(im)
        for x in sob:
            g=de-x['t']; 
            if g<0 or g>1.5: continue
            cx=x['x']+x['v'][0]*g; cy=fc(x['x'])+x['v'][1]*g+330*g*g; s=x['s']*(1-g/1.9); an=x['r']+x['w']*g; vi=abs(math.cos(an*1.7)); P=[(cx+s*(math.cos(an)*p*vi-math.sin(an)*q),cy+s*(math.sin(an)*p*vi+math.cos(an)*q)) for p,q in((-1,-.5),(.8,-.7),(1.1,.4),(-.6,.7))]; c=(250,214,128) if x['o'] else (208,26,32); br=.55+.45*vi; dr.polygon([(a*E,b*E) for a,b in P],fill=tuple(int(v*br) for v in c)+(int(255*min(1,(1.5-g)*2)),))
    im.save(f'liberdade_q/{f:03d}.png')
