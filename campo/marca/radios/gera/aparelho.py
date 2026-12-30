# frente do toca-fita da Dirce, em mm: 178 x 50, uma altura. Sai em SVG sem o visor, com a medida de cada peça
import json,os,sys,base64,subprocess,asyncio,random
from logos import *
from logos2 import rr,pal
O='../tor-quintal/';os.makedirs(O,exist_ok=True)
M='MARITACA' # marca de rádio nossa
B=[];o=''
def bt(id,x,y,w,h,r=1.1,cor='#2b2d30',tipo='aperta 0,8 mm'):
    global o
    B.append(dict(id=id,x=x,y=y,w=w,h=h,movimento=tipo));o+=f'<rect x="{x}" y="{y+.35}" width="{w}" height="{h}" rx="{r}" fill="#08090a"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{cor}"/><rect x="{x+.35}" y="{y+.3}" width="{w-.7}" height="{h*.42}" rx="{r*.7}" fill="#fff" opacity=".075"/>'
def tx(s,x,y,h,cor='#d9d6cc',f='archivo-700-normal',al='m',esp=.04):
    global o
    L,w=letras(s,f,h,esp);o+=f'<g transform="translate({x-(w/2 if al=="m" else w if al=="d" else 0):.2f} {y})">'+''.join(P(l,cor) for l in L if not l.is_empty)+'</g>'
def tri(x,y,s,d,cor='#d9d6cc'): return f'<path d="M{x-s*d:.2f} {y-s}L{x+s*d:.2f} {y}L{x-s*d:.2f} {y+s}Z" fill="{cor}"/>'
o+='<defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#1d1f21"/><stop offset="1" stop-color="#121314"/></linearGradient><radialGradient id="k" cx=".38" cy=".3"><stop stop-color="#4a4d52"/><stop offset=".7" stop-color="#26282b"/><stop offset="1" stop-color="#151617"/></radialGradient></defs><rect width="178" height="50" rx="1.6" fill="url(#a)"/><rect x=".25" y=".25" width="177.5" height="49.5" rx="1.4" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width=".3"/>'
# boca da fita
o+='<rect x="38" y="4" width="112" height="12.6" rx="1.4" fill="#050505"/><rect x="39.2" y="4.6" width="109.6" height="6.2" rx=".8" fill="#191a1c"/><path d="M39.2 10.8h109.6" stroke="#000" stroke-width=".5"/>';B.append(dict(id='tampa_fita',x=39.2,y=4.6,w=109.6,h=12,movimento='abre para dentro 70 graus, eixo em cima'))
tx('MARITACA',44,8.6,1.9,'#8fd9b6',al='e',esp=.22);tx('TOCA-FITA ESTÉREO',144,8.45,1.35,'#8b8d8f',al='d',esp=.12)
bt('ejetar',153,4.6,18,6.4);o+=f'<path d="M160 8.5h4l-2 -2.4Z M160 9.1h4v.6h-4Z" fill="#d9d6cc"/>';bt('avanca',153,12.2,18,5.4);o+=tri(160.6,14.9,1.1,1)+tri(162.8,14.9,1.1,1)
# visor 118 x 23,05: mesma proporção de 1024 x 200
V=dict(x=33,y=18.6,w=118,h=23.05);o+=f'<rect x="{V["x"]-1.4}" y="{V["y"]-1.2}" width="{V["w"]+2.8}" height="{V["h"]+2.4}" rx="1.2" fill="#030303"/><!--VISOR-->'
# volume
o+='<circle cx="16.5" cy="28" r="12.2" fill="#070808"/>'+''.join(f'<path d="M16.5 14.3v1.3" stroke="#8b8d8f" stroke-width=".35" transform="rotate({q} 16.5 28)"/>' for q in range(-135,136,27))+'<circle cx="16.5" cy="28" r="11" fill="url(#k)"/>'+''.join(f'<path d="M16.5 17.15v2" stroke="#000" stroke-opacity=".6" stroke-width=".45" transform="rotate({q} 16.5 28)"/>' for q in range(0,360,8))+'<circle cx="16.5" cy="28" r="8.1" fill="#2c2f32"/><path d="M16.5 20.6v3.4" stroke="#8fd9b6" stroke-width=".8" stroke-linecap="round"/>';B.append(dict(id='volume',x=5.5,y=17,w=22,h=22,movimento='gira 270 graus, pivô no centro; apertar liga'))
tx('LIGA',16.5,46.6,1.9);tx('VOLUME',16.5,8.6,1.6,'#8b8d8f')
bt('sintonia_mais',155,20,16,9.6,1.6);bt('sintonia_menos',155,31.2,16,9.6,1.6);o+=tri(163,24.8,1.9,1)+tri(163,36,1.9,-1)
for i in range(6): x=33+i*19.9;bt(f'memoria_{i+1}',round(x,1),43.6,18.5,4.8,1);tx(str(i+1),x+9.25,47.1,2.3,'#d9d6cc' if i!=2 else '#77786f')
bt('hora',155,43.6,16,4.8,1);tx('HORA',163,46.9,1.7)
base=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 178 50" width="178mm" height="50mm">{o}</svg>';open(O+'frente.svg','w').write(base)
json.dump(dict(unidade='mm',origem='canto de cima, à esquerda, de frente',frente=[178,50],visor=V,visor_px=[1024,200],pecas=B),open(O+'medidas.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    from PIL import Image,ImageFilter
    from playwright.async_api import async_playwright
    async def main():
        async with async_playwright() as p:
            b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page();await g.goto('file://'+os.path.abspath('../visores.html'));await g.wait_for_function('window.pronto');await g.wait_for_timeout(600);await g.evaluate('window.parado=1')
            for n,js,H in [('ligado',"desenha(c,'cristal','verde','sempressa',1.37)",200),('sem-memoria',"semMemoria(c,'cristal','verde',.2)",200),('ligando',"liga(c,'cristal','verde','sempressa',.5)",200)]:
                d=await g.evaluate("([s,H])=>{const k=document.createElement('canvas');k.width=1024;k.height=H;new Function('c',s)(k.getContext('2d'));return k.toDataURL()}",[js,H]);open(O+f'visor-{n}.png','wb').write(base64.b64decode(d.split(',')[1]))
            await b.close()
    asyncio.run(main());I=[]
    for n in('ligado','sem-memoria'):
        v=base64.b64encode(open(O+f'visor-{n}.png','rb').read()).decode();open('/tmp/fr.svg','w').write(base.replace('<!--VISOR-->',f'<image href="data:image/png;base64,{v}" x="{V["x"]}" y="{V["y"]}" width="{V["w"]}" height="{V["h"]}" preserveAspectRatio="none"/>'));subprocess.run(['rsvg-convert','-w','1500','/tmp/fr.svg','-o',f'/tmp/fr_{n}.png'],check=True);I.append(Image.open(f'/tmp/fr_{n}.png').convert('RGB'))
    # a 70 cm, num monitor de 1920 e câmera de 75 graus, o visor tem 247 px de largura; o Cidadão, 440
    f=I[0].resize((373,105),Image.LANCZOS);c=Image.new('RGB',(1540,1210),'#4a4b4d');c.paste(I[0],(20,20));c.paste(I[1],(20,460));c.paste(f,(20,910));t=Image.open('../cidadao/T_cid_tela_luz.jpg').crop((0,0,1024,576)).resize((440,247),Image.LANCZOS);c.paste(t,(430,910));z=I[0].resize((373,105),Image.LANCZOS).resize((620,175),Image.NEAREST);c.paste(z,(900,910));c.save('/tmp/ap.png');I[0].save(O+'prova.jpg',quality=92)
