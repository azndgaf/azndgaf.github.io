import asyncio,sys,base64,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page(viewport=dict(width=1500,height=1500));er=[];g.on('pageerror',lambda e:er.append(str(e)))
        await g.goto('file://'+os.path.abspath('../visores.html'));await g.wait_for_function('window.pronto');await g.wait_for_timeout(900)
        J=lambda l,c,e,t,f='image/webp':g.evaluate("([l,c,e,t,f])=>{const k=document.createElement('canvas');k.width=1024;k.height=MEDIDA[l];desenha(k.getContext('2d'),l,c,e,t);return k.toDataURL(f,.9)}",[l,c,e,t,f])
        if sys.argv[1]=='ver':
            os.makedirs('/tmp/v',exist_ok=True)
            for l,c,e in[('ponteiro','ambar','subsolo'),('cristal','verde','zero'),('pontos','gelo','subsolo'),('tunel','violeta','zero'),('bala','rosa','ultima'),('ponteiro','gelo','ultima'),('central','azul','zero'),('fabrica','ambar','subsolo'),('cartaz','branco','subsolo'),('cartaz','branco','zero'),('cartaz','branco','ultima'),('fabrica','violeta','ultima')]:
                open(f'/tmp/v/{l}-{e}.png','wb').write(base64.b64decode((await J(l,c,e,1.37,'image/png')).split(',')[1]))
            await g.screenshot(path='/tmp/v/_pag.png');await g.set_viewport_size(dict(width=390,height=844));await g.wait_for_timeout(300);await g.screenshot(path='/tmp/v/_cel.png');print(await g.evaluate('document.documentElement.scrollWidth'))
        else:
            os.makedirs('../telas',exist_ok=True);n=0
            for l in['ponteiro','cristal','pontos','tunel','bala','central','fabrica','cartaz']:
                for c in(await g.evaluate('Object.keys(CORES)') if l!='cartaz' else ['branco']):
                    for e in['zero','ultima','grave','passaporte','sudor','sempressa','teto','tres15','matadouro','luto','franja','boato'] if l=='cartaz' else ['ultima']:
                        open(f'../telas/{l}_{e}'+('' if l=='cartaz' else '_'+c)+'.webp','wb').write(base64.b64decode((await J(l,c,e,1.37)).split(',')[1]));n+=1
            print(n)
        print(er);await b.close()
asyncio.run(main())
