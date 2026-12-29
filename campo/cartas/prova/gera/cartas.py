from pinta import *
from craque import imprime
from PIL import Image,ImageDraw,ImageFont
CW,CH=1512,2112
F=lambda n,s:ImageFont.truetype(f'/tmp/ct/f/{n}.ttf',int(s))
Y,X=np.mgrid[0:CH,0:CW].astype(np.float32)
def texto(t,x,y,f,s,ang=0,anc='mm',al='center',sp=6,sx=1.,larg=None,cis=0):
    """máscara de texto na carta; larg ajusta à largura pedida; cis inclina"""
    fo=F(f,s);d0=ImageDraw.Draw(Image.new('L',(8,8)));bb=d0.multiline_textbbox((0,0),t,font=fo,spacing=sp,align=al);w,h=int(bb[2]-bb[0]+80),int(bb[3]-bb[1]+80);im=Image.new('L',(w,h),0);ImageDraw.Draw(im).multiline_text((40-bb[0],40-bb[1]),t,font=fo,fill=255,spacing=sp,align=al);a=np.asarray(im).astype(np.float32)/255
    if larg: sx=larg/(w-80)
    c,s_=np.cos(np.radians(ang)),np.sin(np.radians(ang));ax={'l':40,'m':w/2,'r':w-40}[anc[0]];ay={'t':40,'m':h/2,'b':h-40}[anc[1]]
    M=np.array([[c*sx,c*cis+s_,0],[-s_*sx,-s_*cis+c,0]],np.float32);M[:,2]=[x-M[0,0]*ax-M[0,1]*ay,y-M[1,0]*ax-M[1,1]*ay];return cv2.warpAffine(a,M,(CW,CH),flags=cv2.INTER_AREA if sx<1 else cv2.INTER_LINEAR)
def contorno(m,r): return np.clip(r+.5-cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5),0,1)
def desenha(fn): s,c=tela(CW,CH);fn(c);return arr(s)[...,3]
def guarda(c,x,y,e,ang=.35,cheio=True):
    """guarda-chuva virado pelo vento: a marca da Garoa e a medida de perigo"""
    c.save();c.translate(x,y);c.rotate(ang);c.scale(e,e);c.set_line_join(1);c.set_line_cap(1)
    c.new_path();c.move_to(-50,-46);c.curve_to(-46,-8,-22,8,0,10);c.curve_to(22,8,46,-8,50,-46);c.curve_to(42,-32,30,-30,25,-41);c.curve_to(18,-26,6,-26,0,-38);c.curve_to(-6,-26,-18,-26,-25,-41);c.curve_to(-30,-30,-42,-32,-50,-46);c.close_path()
    if cheio: c.fill()
    else: c.set_line_width(5);c.stroke()
    c.set_line_width(6);c.move_to(0,8);c.line_to(0,56);c.curve_to(0,74,22,74,22,57);c.stroke();c.restore()
def asfalto(sd=1):
    a=np.ones((CH,CW,3),np.float32)*hx('3c3b45');g=ruido(CH,CW,3.2,sd);g2=ruido(CH,CW,7,sd+1);a=a*(1+.13*g+.10*g2+.07*ruido(CH,CW,120,sd+2))[...,None];pe=np.clip((ruido(CH,CW,5,sd+3)-1.35)*2.2,0,1);a=sup(a,hx('8d8a92'),pe*.75);es_=np.clip((-ruido(CH,CW,6,sd+4)-1.2)*2,0,1);a=sup(a,hx('16151d'),es_*.8)
    r=np.random.default_rng(sd+9);s,c=tela(CW,CH)
    for q in range(7):
        x,y,an=r.uniform(0,CW),r.uniform(0,CH),r.uniform(0,6.3);c.set_line_width(r.uniform(2,5));c.move_to(x,y)
        for k in range(26): an+=r.normal(0,.45);x+=np.cos(an)*26;y+=np.sin(an)*26;c.line_to(x,y)
        c.set_source_rgba(0,0,0,1);c.stroke()
    t=arr(s)[...,3];a=sup(a,hx('121118'),t*.9);return sup(a,hx('77757f'),np.roll(t,(3,3),(0,1))*(1-t)*.5)
def gasta(m,sd=3,q=1.): return m*np.clip(1.12-q*np.clip(ruido(CH,CW,4,sd)*.5+ruido(CH,CW,26,sd+1)*.55-.25,0,1),0,1)
def tampa(cx,cy,R,sd=5):
    """tampa de ferro com o guarda-chuva virado"""
    D=np.hypot(X-cx,Y-cy);an=np.arctan2(Y-cy,X-cx);h=np.zeros((CH,CW),np.float32);an_=lambda r0,w:np.clip(1.5-np.abs(D-r0*R)/(w*R)*1.5,0,1).clip(0,1)
    h=np.maximum.reduce([an_(.96,.045),an_(.70,.025),((np.sin(an*36)>.1)&(D>.76*R)&(D<.87*R)).astype(np.float32)]);u_=desenha(lambda c:(c.set_source_rgba(1,1,1,1),guarda(c,cx,cy+.04*R,R/118.,.35)));h=np.maximum(h,u_*(D<.66*R));h=bl(h,1.6);gx=np.roll(h,2,1)-np.roll(h,-2,1);gy=np.roll(h,2,0)-np.roll(h,-2,0);l=.36+.20*h+(gx+gy)*.34;c=np.ones((CH,CW,3),np.float32)*l[...,None]*np.array([1.0,.93,.88])*(1+.08*ruido(CH,CW,5,sd))[...,None];c=sup(c,hx('8a4a26'),np.clip(ruido(CH,CW,24,sd+1)*.4-.05,0,.5));return c,np.clip(R-D+.5,0,1)
