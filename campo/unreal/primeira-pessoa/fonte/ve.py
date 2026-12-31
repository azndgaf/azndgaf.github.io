import asyncio,sys,base64
from playwright.async_api import async_playwright
async def m(rot):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
        g=await b.new_page(viewport={'width':1200,'height':720}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:700])); g.on('console',lambda c: er.append(c.text[:1200]) if c.type in('error','warning') and 'GPU stall' not in c.text and 'GL Driver' not in c.text else 0)
        await g.goto('file:///home/claude/pov/dist/index.html?foto=1',wait_until='domcontentloaded',timeout=90000)
        try: await g.wait_for_function('window.pronto',timeout=150000)
        except Exception as e: print('nao abriu',er[:6]); await b.close(); return
        async def foto(n):
            d=await g.evaluate("(()=>{G.desenha();return G.R.domElement.toDataURL('image/jpeg',.93)})()"); open(f'/tmp/g/v_{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        anda=lambda t,h=.0083:g.evaluate(f"(()=>{{for(let t=0;t<{t};t+={h})G.passo({h})}})()")
        try: await rot(g,anda,foto)
        finally: print('erros',er[:6])
        await b.close()
