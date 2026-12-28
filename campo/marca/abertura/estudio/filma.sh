# filma.sh versao passo : estúdio aberto, filme inteiro quadro a quadro em /tmp/filme
mkdir -p /tmp/filme; rm -f /tmp/filme/*.jpg; cd /tmp/pp; sed -i 's#^if (q \&\& q.foto)#&#' estudio.mjs
J=/tmp/base bash abre.sh ${LA:-1280x536} "masp=novo&augusta=nova&rua=nova&anima=nova"; ./e.sh "$(sed 's/^const f0=.*$//; s/^window.FOTO.*$//; s/^return.*$//' cin.js); return 1"
[ -n "$SC" ] && ./e.sh "window.__tt=50;return 1" || ./e.sh 'const L=__dbg.life,M=L.cars.modelos,g=M.map(m=>m.nosso);M.forEach(m=>{if(m.id!=="renegociado")m.nosso=false});const n=await L.cars.ligaCheio(__dbg.renderer,__dbg.cam);M.forEach((m,i)=>m.nosso=g[i]);window.__tt=50;return n'
./e.sh 'const p=__cinema.planos.find(q=>q.id==="augusta");window.__q0=__cinema.filma;__cinema.foto("vultos",.1,"'$1'");__cinema.filma=(dt)=>__cinema.quadroFoto(dt);const t0=performance.now();let k=0;while(!__augusta.firme&&performance.now()-t0<200000){__frame(window.__tt+=.05);k++;await new Promise(r=>setTimeout(r,150))}for(let i=0;i<10;i++){__frame(window.__tt+=.05);await new Promise(r=>setTimeout(r,200))}for(let i=0;i<2;i++)__augusta.padaria.passo(3,__dbg.cam,5.9);__cinema.filma=window.__q0;return [__augusta.firme,k]'
if [ -n "$SO" ]; then bash /tmp/pp/cur.sh; echo FILMADO; exit; fi
python3 - "$1" "$2" <<'P'
import subprocess,sys,json,time,os
v,ps=sys.argv[1],float(sys.argv[2]);t=float(os.environ.get('DE','0'));n=0;F=float(os.environ.get('ATE','45'));T0=time.time()
while t<F:
    if 17.05<=t<25.35: t=25.36; continue
    r=subprocess.run(['curl','-s','-m','120','--noproxy','localhost','localhost:8300','--data-binary',f'__cinema.marca({t:.3f},"{v}");__frame(window.__tt+=.05);await new Promise(r=>setTimeout(r,10));return {{foto:"f",p:__cinema.plano}}'],capture_output=True,text=True).stdout
    if '"foto"' not in r: print('PAROU',t,r[:200],flush=True); break
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/ih/f.png','-q:v','3',f'/tmp/filme/{int(round(t*1000)):05d}.jpg']); n+=1; t+=ps
    if n%10==0: print(n,round(t,2),round(time.time()-T0),flush=True)
print('FILMADO',n)
P
