# Tira do visor.js da Marca (campo/marca/radios) o desenho aceso e o apagado, separados, 2048 x 400. python3 camadas.py
import asyncio,base64,os,cv2,numpy as np; from playwright.async_api import async_playwright
A=os.path.dirname(os.path.abspath(__file__)); M=os.path.abspath(A+'/../../../../../marca/radios'); S=A+'/..'
# fundo branco, segmento aceso preto, apagado cinza; a sombra pintada sai, porque agora há vão de verdade
JS='''([s])=>{CORES.mascara=['#000000','#ffffff','#ffffff'];const T0=CanvasRenderingContext2D.prototype,k=document.createElement('canvas');k.width=2048;k.height=400;const c=k.getContext('2d');c.scale(2,2);const at=T0.translate,sv=T0.save,re=T0.restore;let d=0,q=99;c.save=function(){d++;sv.call(this)};c.translate=function(x,y){if(x===3&&y===4)q=d;at.call(this,x,y)};c.restore=function(){d--;if(d<q)q=99;re.call(this)};for(const n of['fillRect','fill','stroke','fillText','strokeText']){const f=T0[n];c[n]=function(...a){if(q===99)f.apply(this,a)}};const cg=T0.createLinearGradient;c.createLinearGradient=function(...a){const g=cg.apply(this,a);if(a[2]===1024&&a[3]===200){g.addColorStop=()=>0;CanvasGradient.prototype.addColorStop.call(g,0,'#ffffff')}return g};new Function('c',s)(c);return k.toDataURL()}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=await b.new_page(); await g.goto(f'file://{M}/visores.html'); await g.wait_for_function('window.pronto'); await g.wait_for_timeout(600); await g.evaluate('window.parado=1')
        for n,s in(('ligado',"desenha(c,'cristal','mascara','sempressa',1.37)"),('ligando',"liga(c,'cristal','mascara','sempressa',.5)"),('sem_memoria',"semMemoria(c,'cristal','mascara',.2)")):
            d=await g.evaluate(JS,[s]); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1).astype(np.float32)[...,1]/255; t=1-a; on=np.clip((t-.20)/.6,0,1); ap=np.clip(t/.06,0,1)*(1-np.clip((t-.12)/.10,0,1)); ap=ap*(cv2.erode(1-on,np.ones((3,3)))>.95); cv2.imwrite(f'{S}/M_visor_{n}.png',np.dstack([0*on,ap*255,on*255]).astype(np.uint8),[9][:0]); print(n,round(float(on.mean()),3),round(float(ap.mean()),3))
        await b.close()
asyncio.run(main())
