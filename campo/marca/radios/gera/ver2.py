import asyncio,base64,os,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page(viewport=dict(width=1500,height=1400));er=[];g.on('pageerror',lambda e:er.append(str(e)))
        await g.goto('file://'+os.path.abspath('../visores.html'));await g.wait_for_function('window.pronto');await g.wait_for_timeout(600);await g.evaluate('window.parado=1')
        async def f(n,js): 
            d=await g.evaluate("(s)=>{const k=document.createElement('canvas');k.width=1024;const m=s.split('|');k.height=MEDIDA[m[0]];const c=k.getContext('2d');new Function('c',m[1])(c);return k.toDataURL()}",js);open(f'/tmp/v/{n}.png','wb').write(base64.b64decode(d.split(',')[1]))
        os.makedirs('/tmp/v',exist_ok=True)
        for i,(l,c,e) in enumerate([('pontos','gelo','matadouro'),('tunel','rosa','sudor'),('ponteiro','ambar','sempressa'),('cristal','verde','sempressa'),('bala','violeta','franja'),('pontos','vermelho','grave')]): await f(f'a{i}',f"{l}|desenha(c,'{l}','{c}','{e}',1.37)")
        for i,(l,c,e) in enumerate([('fabrica','rosa','passaporte'),('fabrica','verde','teto'),('fabrica','violeta','boato'),('cartaz','branco','matadouro'),('cartaz','branco','sudor'),('cartaz','branco','franja')]): await f(f'b{i}',f"{l}|desenha(c,'{l}','{c}','{e}',1.37)")
        await f('c0',"cristal|semMemoria(c,'cristal','verde',.2)");await f('c1',"cristal|liga(c,'cristal','verde','sempressa',.5)");await f('c2',"fabrica|semMemoria(c,'fabrica','gelo',.2)");await f('c3',"fabrica|liga(c,'fabrica','gelo','ultima',.8)")
        print(er);await b.close()
asyncio.run(main())
