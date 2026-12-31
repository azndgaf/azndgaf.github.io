# Grava cada letreiro com fundo transparente, quadro a quadro, com relogio falso (nao depende da maquina). python3 grava.py saida [quadros/s] [largura] bairro...
import sys,os,zipfile,io,json,time
from playwright.sync_api import sync_playwright
sai,fps,larg=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); quais=sys.argv[4:]; AQ=os.path.dirname(os.path.abspath(__file__)); PG=os.environ.get('PAGINA',AQ+'/pg2/index.html'); os.makedirs(sai,exist_ok=True)
REL="""(()=>{let T=0,id=1;const F=new Map();window.setTimeout=(f,t=0)=>{F.set(id,{f,q:T+Math.max(0,t)});return id++};window.setInterval=(f,t)=>{F.set(id,{f,q:T+t,p:Math.max(1,t)});return id++};window.clearTimeout=window.clearInterval=i=>{F.delete(i)};
const A=[],o=Element.prototype.animate;Element.prototype.animate=function(k,p){const a=o.call(this,k,p);a.pause();a.currentTime=0;A.push({a,n:T});return a};
window.__vai=ms=>{const alvo=T+ms;for(;;){let m=null,mi=0;for(const [i,x] of F)if(x.q<=alvo&&(!m||x.q<m.q)){m=x;mi=i}if(!m)break;T=m.q;if(m.p)m.q+=m.p;else F.delete(mi);m.f()}T=alvo;for(const x of A){try{x.a.currentTime=T-x.n}catch(e){}}};window.__zera=()=>{A.length=0;F.clear()}})()"""
DUR=dict(perdizes=6.,grajau=5.,capao=5.2,ibirapuera=5.,bras=4.8)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'),args=['--no-sandbox','--allow-file-access-from-files']); w=larg; esc=2; W,H=w//esc,int(w//esc*.46)
    for k in quais:
        t0=time.time(); g=b.new_page(viewport=dict(width=W,height=H),device_scale_factor=esc); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.add_init_script(REL); g.goto('file://'+PG); g.evaluate("()=>document.fonts.ready.then(()=>1)")
        g.add_style_tag(content=f"html,body{{background:transparent!important}}.f,.s,nav,#p{{display:none!important}}.lt{{width:{W*.80:.0f}px!important;top:{H*.10:.0f}px!important}}")
        g.evaluate("k=>{anda=false;for(const q of O)document.querySelector('#l-'+q).classList.remove('on');__zera();mostra(k);__vai(0)}",k); n=int(DUR.get(k,4.6)*fps); z=zipfile.ZipFile(f'{sai}/{k}.zip','w',zipfile.ZIP_STORED)
        for i in range(n): z.writestr(f'{k}/{k}_{i:04d}.png',g.screenshot(omit_background=True)); g.evaluate('ms=>__vai(ms)',1000/fps)
        z.close(); g.close(); print(k,n,'quadros',round(os.path.getsize(f'{sai}/{k}.zip')/1e6,1),'MB',round(time.time()-t0),'s',er)
    b.close()
