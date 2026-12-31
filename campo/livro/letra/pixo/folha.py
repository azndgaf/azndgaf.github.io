from playwright.sync_api import sync_playwright
K=['grajau','jardins','bras','capao','paulista','farialima','augusta','centro','liberdade','perdizes','pinheiros','ibirapuera','morumbi','paraisopolis','heliopolis','ipiranga','mooca','santo_amaro','interlagos','santana','diadema','baixada']
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); g=b.new_page(viewport=dict(width=1440,height=810),device_scale_factor=1.5); g.goto('file:///home/claude/letra3/pg2/index.html'); g.wait_for_timeout(900); g.evaluate("()=>{document.querySelector('#p').click();clearTimeout(vai.m);document.querySelectorAll('.f,.s,nav,#p').forEach(e=>e.style.display='none');document.body.style.background='#2a2d31'}")
    S=Image.new('RGB',(4*600,6*262),(42,45,49))
    for i,k in enumerate(K): g.evaluate("k=>{document.querySelectorAll('.lt').forEach(e=>e.classList.remove('on'));limpa();mostra(k)}",k); g.wait_for_timeout(5200); g.screenshot(path='/tmp/x.png',clip=dict(x=520,y=28,width=400,height=175)); c=i if i<20 else i+1; S.paste(Image.open('/tmp/x.png').convert('RGB'),((c%4)*600,(c//4)*262))
    S.save('/home/claude/livro/img/bairros.png'); b.close()
