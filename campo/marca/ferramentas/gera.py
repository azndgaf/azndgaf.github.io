"""Lê dados.py e o catálogo; escreve nomes.json, placas/<id>.svg, candidatos.md e ver.html. Para com erro se uma plaquinha bater em lanterna, vidro ou placa."""
import json,os,re,html,sys
from shapely.geometry import box,Polygon
import letras as L, dados
from dados import C
M=os.path.normpath(os.path.join(L.AQUI,'..')); CAT=os.path.join(M,'..','carros','catalogo')
cat=json.load(open(CAT+'/carros.json')); mont={m['id']:m for m in json.load(open(CAT+'/montadoras.json'))}
import confere as CF
TEM=os.path.exists(CF.D+'senatran.tsv')
antes={c['id']:c for c in json.load(open(M+'/nomes.json'))['carros']} if os.path.exists(M+'/nomes.json') else {}
RELEVO={'cromo':3.0,'preto brilhante':2.5,'adesivo':.15,'relevo na chapa':4.0}
COR={'cromo':'url(#cr)','preto brilhante':'#121315','vermelho esmalte':'#C4161C','azul esmalte':'#2B6FB3','adesivo':'#2b2b2b'}
erros=[];avisos=[]
def num(t):
    m=re.search(r'centro a (\d+)',t or ''); return int(m.group(1)) if m else None
def geom(p): 
    if p['faz']: return p['faz']()
    return L.escreve(p['partes'] or p['texto'],p['letra'],p['alt'])
def monta(car,f):
    m=car['medidas_mm']; la=car['traseira']['lanterna']['limites_mm']; zp=num(car['traseira']['placa']); meia=m['largura']/2; out=[]
    vid=car['silhueta']['base_vidro_tras']['z']; tipo=car['carroceria']; bau=any(k in tipo for k in('furgão','van','caminhão')); pic='picape' in tipo
    lant=[box(s*la['y_dentro'] if s>0 else -la['y_fora'],la['z_baixo'],la['y_fora'] if s>0 else -la['y_dentro'],la['z_alto']) for s in(1,-1)]
    pl=box(-200,zp-65,200,zp+65) if zp else None; usadas=[]
    for i,p in enumerate(f['plac']):
        d=geom(p); a=L.caixa(d); w,h=a[2]-a[0],a[3]-a[1]; tras=p['onde'] in('tampa','para-choque','vidro','folha','baú')
        dentro=la['z_baixo']-12<p['z']<la['z_alto']+12; lim=(la['y_dentro']-20) if dentro else meia-120
        c=p['alt']/2
        if tras:
            x0={'esquerda':(p['y'] if p['y'] is not None else -lim),'direita':(p['y'] if p['y'] is not None else lim)-w,'centro':(p['y'] or 0)-w/2}[p['lado']]
        else: x0=(p['y'] or 0)-w/2 if p['lado']=='frente' else 0
        ab=(x0+w/2, p['z']-c+(a[1]+a[3])/2); g={k:L.af.translate(v,x0-a[0],p['z']-c) for k,v in d.items()}
        if tras:
            q=box(x0-4,ab[1]-h/2-3,x0+w+4,ab[1]+h/2+3); quem=f"{car['id']} {p['texto']}"
            for l in lant:
                if q.intersects(l): erros.append(quem+' bate na lanterna')
            if pl is not None and q.intersects(pl.buffer(8)): erros.append(quem+' bate na placa')
            if not bau and not pic and p['onde']=='tampa' and q.bounds[3]>vid-6: erros.append(f'{quem} sobe no vidro ({q.bounds[3]:.0f} de {vid})')
            if abs(x0)>meia-40 or abs(x0+w)>meia-40: erros.append(quem+' sai da tampa')
            for u,n in usadas:
                if q.intersects(u): erros.append(quem+' bate em '+n)
            usadas.append((q.buffer(-3),p['texto']))
        letra=d.get('letra'); tr=min(L.traco_min(v) for k,v in d.items() if k in('letra','detalhe') and not(k=='detalhe' and 'base' in d))
        cores={'letra':p['mat'] if not p['cor'] else p['cor']}; cores.update(p['cores'] or {}); cores={k:v for k,v in cores.items() if k in d}
        if tr<1 and p['mat']!='adesivo': avisos.append(f"{car['id']} {p['texto']} traço {tr}")
        out.append(dict(g=g,d=d,p=p,w=w,h=h,ctr=ab,traco=tr,cores=cores,tras=tras))
    return out
def pinta(v,car): 
    return COR.get(v,v) if v!='relevo na chapa' else 'none'
def svg_placas(id,f,pp):
    x,y=10,10; W=0; G=[]
    for i,q in enumerate(pp):
        a=L.caixa(q['d']); ox=x-a[0]; oy=y+a[3]; q['svg']=dict(grupo=f'p{i+1}',caixa_mm=[round(v,2) for v in(x,y,q['w'],q['h'])],linha_de_base_y=round(oy,2))
        t=''.join(f'<path id="p{i+1}-{k}" class="{k}" data-material="{html.escape(q["cores"].get(k,q["p"]["mat"]))}" fill="{cor_svg(q["cores"].get(k,q["p"]["mat"]))}" fill-rule="evenodd" d="{L.d_svg(q["d"][k],ox,oy)}"/>\n' for k in('base','moldura','letra','detalhe') if k in q['d'])
        G.append(f'<g id="p{i+1}" data-texto="{html.escape(q["p"]["texto"])}" data-lado="{q["p"]["lado"]}" data-onde="{q["p"]["onde"]}" data-altura-mm="{q["p"]["alt"]}" data-relevo-mm="{RELEVO[q["p"]["mat"]]}">\n{t}</g>'); W=max(W,q['w']); y+=q['h']+14
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+20:.1f}mm" height="{y:.1f}mm" viewBox="0 0 {W+20:.1f} {y:.1f}">\n<title>{html.escape(f["nome"])}</title>\n'+'\n'.join(G)+'\n</svg>\n'
    open(f'{M}/placas/{id}.svg','w').write(s)
def cor_svg(m): return {'cromo':'#8d9296','preto brilhante':'#121315','relevo na chapa':'#6b6f73','vermelho esmalte':'#C4161C','azul esmalte':'#2B6FB3'}.get(m,m)
def traseira(car,f,pp):
    m=car['medidas_mm'];h=m['largura']/2;H=m['altura'];s=car['silhueta'];tipo=car['carroceria'];la=car['traseira']['lanterna']['limites_mm'];zp=num(car['traseira']['placa']);cor=car['cores'][f.get('cor',0)]['hex'];vz=s['base_vidro_tras']['z'];vt=min(s['topo_vidro_tras']['z'],H-55);pc=s['topo_parachoque_tras']['z']
    bau=any(k in tipo for k in('furgão','van','caminhão'));pic='picape' in tipo
    e=lambda P,c,x='':'<path d="M'+'L'.join(f'{a:.0f} {-b:.0f}' for a,b in P)+f'Z" fill="{c}" {x}/>'
    sim=lambda P:P+[(-a,b) for a,b in P[::-1]]
    o=[f'<rect x="{-h+90:.0f}" y="{-330}" width="{185 if not bau else 230}" height="330" rx="22" fill="#17181a"/><rect x="{h-90-(185 if not bau else 230):.0f}" y="-330" width="{185 if not bau else 230}" height="330" rx="22" fill="#17181a"/>']
    if bau: corpo=sim([(h-30,250),(h,300),(h,H*.80),(h-70,H-25),(h-160,H)]);v=None
    else: corpo=sim([(h-60,215),(h-8,300),(h,560),(h-10,min(vz,1000)-30),(h-70,vz+10),(h*.70,vt+15),(h*.60,H-10),(h*.45,H)]);v=sim([(h-135,vz+8),(h*.70-45,vt)])
    o.append(e(corpo,cor,'stroke="#0006" stroke-width="3"')); 
    if v: o.append(e(v,'#1b1f24')+e([(-h*.5,vz+30),(-h*.15,vz+30),(-h*.02,vt-10),(-h*.33,vt-10)],'#fff','opacity=".07"'))
    if bau and 'caminhão' not in tipo: o.append(f'<path d="M0 {-280}V{-H+60}" stroke="#0007" stroke-width="6"/>'+(e([(-h+130,vz+250 if vz<1000 else vz),(-40,vz+250 if vz<1000 else vz),(-40,H-160),(-h+190,H-160)],'#1b1f24')+e([(h-130,vz+250 if vz<1000 else vz),(40,vz+250 if vz<1000 else vz),(40,H-160),(h-190,H-160)],'#1b1f24')))
    if pic: o.append(e([(-h+20,la['z_alto']+45),(h-20,la['z_alto']+45),(h-20,la['z_alto']+20),(-h+20,la['z_alto']+20)],'#0005'))
    o.append(e(sim([(h-60,215),(h-8,300),(h-2,pc)]),'#00000024' if car['ano']>1996 else '#1c1d1f'))
    if zp: o.append(f'<rect x="-200" y="{-zp-65}" width="400" height="130" rx="8" fill="#e9eaec" stroke="#0005" stroke-width="2"/><rect x="-200" y="{-zp-65}" width="400" height="28" rx="6" fill="{"#24418f" if car["ano"]>2017 else "#cfd2d5"}"/>')
    for k in(1,-1):
        x=la['y_dentro'] if k>0 else -la['y_fora']; o.append(f'<rect x="{x}" y="{-la["z_alto"]}" width="{la["y_fora"]-la["y_dentro"]}" height="{la["z_alto"]-la["z_baixo"]}" rx="14" fill="#a5141a" stroke="#0006" stroke-width="3"/>')
    for q in pp:
        if q['tras']: o.append(desenha(q,'g',0,0,car,f))
    return f'<svg class="tras" viewBox="{-h-30:.0f} {-min(max(vz,la['z_alto'])+110,H+20):.0f} {2*h+60:.0f} {min(max(vz,la['z_alto'])+110,H+20)-min(pc,(zp or 999)-65,la['z_baixo'])+45:.0f}">'+''.join(o)+'</svg>'
def desenha(q,qual,ox,oy,car,f):
    s=''
    for k in('base','moldura','letra','detalhe'):
        if k in q[qual]:
            m=q['cores'].get(k,q['p']['mat']); d=L.d_svg(q[qual][k],ox,oy)
            if m=='relevo na chapa': s+=f'<path d="{d}" fill="{car["cores"][f.get("cor",0)]["hex"]}" stroke="#0009" stroke-width="1.6" fill-rule="evenodd"/>'
            elif m=='cromo' : s+=f'<path d="{d}" fill="#0007" fill-rule="evenodd" transform="translate(1 1.6)"/><path d="{d}" fill="url(#cr)" fill-rule="evenodd"/>'
            else: s+=f'<path d="{d}" fill="{pinta(m,car)}" fill-rule="evenodd"/>'
    return s
def zoom(car,f,pp):
    o=[];cor=car['cores'][f.get('cor',0)]['hex']
    for q in pp:
        a=L.caixa(q['d']);mx=14;fundo='#1a1b1d' if q['p']['onde']=='grade' else cor
        o.append(f'<figure><svg viewBox="{a[0]-mx:.1f} {-a[3]-mx:.1f} {q["w"]+2*mx:.1f} {q["h"]+2*mx:.1f}" style="--w:{q["w"]+2*mx:.0f};background:{fundo}">{desenha(q,"d",0,0,car,f)}</svg><figcaption>{html.escape(q["p"]["onde"])}, {q["p"]["lado"]} · {q["p"]["alt"]} mm · {q["p"]["mat"]}</figcaption></figure>')
    return ''.join(o)
saida=[];cart=[];cand=[]
ordem=[c['id'] for c in cat if c['id'] in C]
for id in ordem:
    f=C[id]; f['cor']=dados.COR.get(id,0); car=next(c for c in cat if c['id']==id); pp=monta(car,f); svg_placas(id,f,pp)
    if TEM:
        cf={'bases':{'nome':CF.confere(f['nome'].replace('Tor ',''))},'web':dados.WEB.get(id,'não buscado na web')}
        for s in f.get('siglas',[]) or dados.SIGLAS.get(id,[]): cf['bases'][s]=CF.confere(s)
        cf['bases']={k:(v or 'nada igual') for k,v in cf['bases'].items()}; cf['data']='2026-12-28'
    else: cf=antes.get(id,{}).get('conferido')
    saida.append(dict(id=id,montadora=car['montadora'],nome=f['nome'],versao=f['versao'],nome_antigo=f"{car['nome']} {car['versao']}" if car['nome']!=f['nome'] or id not in antes else antes[id]['nome_antigo'],tom=f['tom'],porque=f['porque'],
      plaquinhas=[dict(texto=q['p']['texto'],lado=q['p']['lado'],altura_mm=q['p']['alt'],material=q['p']['mat'],letra=L.E[q['p']['letra']]['desc'],estilo=q['p']['letra'],onde=q['p']['onde'],largura_mm=round(q['w'],1),
        centro_mm=({'y':round(q['ctr'][0]),'z':round(q['ctr'][1])} if q['tras'] or q['p']['lado']=='frente' else {'z':round(q['ctr'][1])}),relevo_mm=RELEVO[q['p']['mat']],traco_min_mm=q['traco'],camadas=q['cores'],svg=q['svg']) for q in pp],conferido=cf,**({'nota':f['nota']} if f['nota'] else {})))
    cart.append((car,f,pp)); cand.append(f"### `{id}`: **{f['nome']}** {f['versao']}\n{', '.join(f['cand'])}\n\nFicaram: "+'; '.join(f"**{k}** ({v})" for k,v in f['ficam'].items())+'.\n')
    if len(set(f['cand']))<20: avisos.append(f'{id}: {len(set(f["cand"]))} candidatos')
json.dump(dict(unidade='mm',eixo='y positivo é à direita de quem olha a traseira (na grade, à direita de quem olha a frente); z a partir do chão; centro_mm é o meio da peça',aviso='Conferência em bases públicas e busca comum. Não é parecer de advogado nem pesquisa no INPI.',carros=saida),open(M+'/nomes.json','w'),ensure_ascii=False,indent=1)
open(M+'/candidatos.md','w').write('# Candidatos\nVinte por carro, três finalistas, um escolhido. Quando o nome já era aprovado, os vinte são para o que faltava (a versão).\n\n'+'\n'.join(cand))
from pagina import pagina
open(M+'/ver.html','w').write(pagina(cart,mont,traseira,zoom,len(cat)))
print(len(saida),'carros;',{t:sum(f['tom']==t for f in C.values()) for t in('sério','malícia','piada')}); print('AVISOS',*avisos,sep='\n '); print('ERROS',*erros,sep='\n '); sys.exit(bool(erros))
