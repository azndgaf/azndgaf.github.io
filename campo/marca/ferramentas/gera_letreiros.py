"""letreiros.py -> letreiros/<loja>.svg, letreiros.json e letreiros.html"""
import json,os,html,sys
from oficina import *; from letreiros3 import LO,TEC
from shapely.ops import linemerge
M=os.path.normpath(os.path.join(L.AQUI,'..')); O=M+'/letreiros'
lot={l['id']:l for l in json.load(open(M+'/../obra/dados/augusta.json'))['lotes']}
e=html.escape
def bb(p):
    B=[c['g'].bounds for c in p['cam']]; r=max([c.get('d',0) for c in p['cam']])/2; return min(b[0] for b in B)-r,min(b[1] for b in B)-r,max(b[2] for b in B)+r,max(b[3] for b in B)+r
def traco(c,ox,oy,fab=False):
    if c['mat'] in('tubo','led'): return f'<path class="{c["mat"]}" id="%s" d="{d_linha(c["g"],ox,oy)}" fill="none" stroke="{c["cor"]}" stroke-width="{c["d"]}" stroke-linecap="round" stroke-linejoin="round" data-tubo-mm="{c["d"]}"/>'
    return f'<path class="{c["mat"]}" id="%s" d="{L.d_svg(c["g"],ox,oy).replace("Z","Z ")}" fill="{c["cor"]}" fill-rule="evenodd"/>'
def pt(q): return [round(q[0]),round(q[1])]
def montagem(p):
    """pontos de fábrica na própria peça: x à direita, y para cima, mm, a partir do centro"""
    a=bb(p); w,h=a[2]-a[0],a[3]-a[1]; o={}; T=[c for c in p['cam'] if c['mat'] in('tubo','led')]
    if T:
        S=[];n=0
        for c in T:
            g=linemerge(c['g']) if len(c['g'].geoms)>1 else c['g']
            for l in getattr(g,'geoms',[g]):
                if l.length<30: continue
                k=max(1,round(l.length/260)); e_=min(18,l.length*.2); S+=[pt(l.interpolate(e_+(l.length-2*e_)*i/k).coords[0]) for i in range(k+1)]; n+=1
        U_=[]
        for q in S:
            if all(math.dist(q,r)>45 for r in U_): U_.append(q)
        o.update(suportes=U_,saida_do_cabo=pt((a[2]-60,a[3]-30)),alimentacao='transformador de alta tensão' if any(c['mat']=='tubo' for c in T) else 'fonte de 12 V')
    cx=[c for c in p['cam'] if c['mat'] in('caixa','caixa_acesa')]
    if cx:
        F=[]
        for c in cx:
            for g in getattr(c['g'],'geoms',[c['g']]):
                if g.area<900: continue
                b=g.bounds; d=max(b[2]-b[0],b[3]-b[1]); r=g.buffer(-min(14,math.sqrt(g.area)*.06)); r=g if r.is_empty else r
                F+=[pt(r.representative_point().coords[0])] if d<70 else [pt(nearest(r,q)) for q in((b[0],b[3]),(b[2],b[1]))]
        o['pinos']=F
    if p['tec']==1 and any(c['mat']=='acrilico' for c in p['cam']):
        k=max(2,round(h/165)) if w>=h else 1; o['tubos_de_luz']=[[pt((a[0]+w*.04,y)),pt((a[2]-w*.04,y))] for y in(a[1]+h*(i+.5)/k for i in range(k))] if w>=h else [[pt((0,a[1]+h*.1)),pt((0,a[3]-h*.1))]]; 
        if w>2400: o['emenda_do_acrilico_x']=[0]
    if p['tec']==2: q=[*[(x,y) for x in np.linspace(a[0]+30,a[2]-30,round(w/250)+1) for y in(a[1]+30,a[3]-30)],*[(x,y) for y in np.linspace(a[1]+30,a[3]-30,round(h/250)+1)[1:-1] for x in(a[0]+30,a[2]-30)]]; o['ilhos']=[pt(i) for i in q]
    if p['cam'][0]['mat'] in('chapa','madeira') and p['tec'] in(1,3,5,8) and not cx or p['id']=='fachada': k=max(2,round(w/900)+1); o['parafusos']=[pt((x,y)) for x in np.linspace(a[0]+min(60,w*.1),a[2]-min(60,w*.1),k) for y in(a[1]+min(50,h*.14),a[3]-min(50,h*.14))]
    if p['tec']==11: o['bracos_x']=[round(x) for x in np.linspace(a[0]+80,a[2]-80,max(2,round(w/1100)+1))]
    if p['tec']==10: o['bracos_y']=[round(a[3]-40),round(a[3]-40-min(300,h*.4))]
    return o
def nearest(g,q):
    from shapely.ops import nearest_points; from shapely.geometry import Point as Q
    return nearest_points(g,Q(q))[0].coords[0]
ACESO={'acrilico','lona_luz','led_ponto','caixa_acesa'}
def luzes(p,on):
    o=[]
    for c in p['cam']:
        t=traco(c,0,0)%''; t=t.replace(' id=""','')
        if c['mat'] in('tubo','led'):
            d=c['d']
            if on: o.append(f'<g filter="url(#g3)" opacity=".55">{t.replace(f"stroke-width=\"{d}\"",f"stroke-width=\"{d*7}\"")}</g><g filter="url(#g1)">{t.replace(f"stroke-width=\"{d}\"",f"stroke-width=\"{d*2.2}\"")}</g>'+t.replace(f'stroke="{c["cor"]}"','stroke="#fff6ee"').replace(f'stroke-width="{d}"',f'stroke-width="{d*.62}"'))
            else: o.append('<g transform="translate(9 14)" opacity=".45">'+t.replace(f'stroke="{c["cor"]}"','stroke="#000"')+'</g>'+t.replace(f'stroke="{c["cor"]}"','stroke="#e9e2da"' if c['mat']=='tubo' else f'stroke="{c["cor"]}" stroke-opacity=".75"'))
        elif c['mat'] in ('caixa','caixa_acesa'):
            f=min(p['fundo'],70); hal=p['luz'] and p['luz'].get('tipo')=='halo'
            if on and hal: o.append(f'<g filter="url(#g3)">{t.replace(c["cor"],p["luz"]["cor"])}</g>'*2+t.replace(c['cor'],'#2a2318'))
            elif on and c['mat']=='caixa_acesa': o.append(f'<g filter="url(#g3)" opacity=".7">{t}</g>{t}<g opacity=".2">{t.replace(c["cor"],"#fff")}</g>')
            else:
                o.append(f'<g transform="translate({f*.5+12:.0f} {f*.7+16:.0f})" opacity=".38" filter="url(#g0)">{t.replace(c["cor"],"#000")}</g>'+''.join(f'<g transform="translate({f*.22*k/4:.1f} {f*.32*k/4:.1f})">{t.replace(c["cor"],escuro(c["cor"],.5))}</g>' for k in(4,2))+t+('' if on else f'<g opacity=".28">{t.replace(c["cor"],"url(#ch)")}</g>'))
        elif on and c['mat'] in ACESO: o.append(f'<g filter="url(#g3)" opacity=".5">{t}</g>{t}<g opacity=".07">{t.replace(c["cor"],"#fff")}</g>')
        else: o.append(t)
    return ''.join(o)
def escuro(h,k): return '#'+''.join(f'{int(int(h[i:i+2],16)*k):02x}' for i in(1,3,5))
FECHA={'papelaria-borrao','33-rotacoes','galeria-zodiaco','casa-do-trinca-ferro','chaves-piratininga','livraria-colofao','salao-ideal','quitanda-do-nelson','trapo','otica-meio-grau','farmacia-dona-cotinha','salao-dona-iracy','casa-nanquim','grao-de-sal','chaveiro-volta-e-meia','lavanderia-varal','sapataria-cadarco'}   # à noite, loja fechada
LIVRE={'esfiha-do-beco','chaveiro-volta-e-meia','sorvetes-itauna','flor-da-augusta','inferninho-de-bolso','bar-do-tio-nercio','bar-quixada','estacionamento-1577','quitanda-do-nelson','chaves-piratininga','chaveiro-gira-mundo'}   # vão aberto ou porta única: sem montante no meio
FRENTE=('chapinha','calçada','mureta','barra','colado na parede','parede da entrada','de aço','cilindro')
def fachada(l,on):
    W=l['larg']+500; topo=max(p['z']+bb(p)[3] for p in l['pecas'])+330; pe=min(p['z']+bb(p)[1] for p in l['pecas'])-60; base=max(0,min(pe,topo-W*.62)); H=topo-base; X=-W/2; v=l['larg']-500; dentro=('vidro','vitrine','porta','papelão','calçada','por dentro','entrada','balcão')
    ret=lambda f,x='': f'<rect x="{X}" y="{-topo:.0f}" width="{W}" height="{H:.0f}" fill="{f}" {x}/>'
    s=f'<svg viewBox="{X} {-topo:.0f} {W} {H:.0f}" class="f">'+ret(l['parede'])+ret('url(#pa)'); aberta=on and l['id'] not in FECHA
    def vao(c,x=''): return f'<rect x="{-v/2}" y="-2500" width="{v}" height="2500" fill="{c}" {x}/>'
    bat=f'<path d="M{-v/2} -2500H{v/2}'+('' if l['id'] in LIVRE else f'M{-v/6} -2500V0M{v/6} -2500V0')+f'M{-v/2} -2500V0M{v/2} -2500V0" stroke="#17191a" stroke-width="55" fill="none"/>'
    noite=ret('#05070f','opacity=".72" style="mix-blend-mode:multiply"') if on else ''; der='';fr='';ap='';vd='';ac=''
    for p in l['pecas']:
        u=f'<g transform="translate({p["x"]} {-p["z"]})">'
        if on and p['luz']:
            ac+=u+luzes(p,True)+'</g>'; b=bb(p); der+=f'<ellipse cx="{p["x"]}" cy="{-p["z"]}" rx="{(b[2]-b[0])*.62+350}" ry="{(b[3]-b[1])*.6+520}" fill="{p["luz"]["cor"]}" opacity="{.34*p["luz"]["forca"]:.2f}" filter="url(#g4)"/>'
        else:
            t=u+f'<use href="#{l["id"]}-{p["id"]}"/></g>'
            if any(k in p['onde'] for k in FRENTE) and not (p['id']=='porta' or 'emergência' in p['onde']): fr+=t
            elif any(k in p['onde'] for k in dentro) and 'de aço' not in p['onde'] and 'ferro' not in p['onde']: vd+=t
            elif 'de aço' in p['onde'] or 'azulejo' in p['onde']: vd+='' 
            else: ap+=t
    if aberta: return s+ap+noite+vao('#c9923f')+vao('url(#in)')+vd+bat+fr+f'<g style="mix-blend-mode:screen">{der}</g>'+ac+'</svg>'
    return s+vao('#23292c')+vao('url(#vi)')+vd+bat+ap+fr+noite+f'<g style="mix-blend-mode:screen">{der}</g>'+ac+'</svg>'
def perto(l):
    o=''
    for p in l['pecas']:
        a=bb(p);mx=max(a[2]-a[0],a[3]-a[1])*.05+15; f='#e9ebe6' if 'azulejo' in p['onde'] else '#262c2f' if p['tec'] in(9,6) and 'dourado' not in p['onde'] else ('#1f2527' if p['tec']==9 else l['parede'])
        w,h=a[2]-a[0]+2*mx,a[3]-a[1]+2*mx; o+=f'<svg viewBox="{a[0]-mx:.0f} {-a[3]-mx:.0f} {w:.0f} {h:.0f}" style="height:{150 if w/h<5 else 110}px;aspect-ratio:{w:.0f}/{h:.0f};background:{f}"><title>{e(p["id"])}</title><g id="{l["id"]}-{p["id"]}">{luzes(p,False)}</g></svg>'
    return f'<div class="p">{o}</div>'
FIL='''<svg width="0" height="0" style="position:absolute"><defs><filter id="g0" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="9"/></filter><filter id="g1" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="7"/></filter><filter id="g3" x="-30%" y="-90%" width="160%" height="280%"><feGaussianBlur stdDeviation="42"/></filter><filter id="g4" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="230"/></filter>
<linearGradient id="ch" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="pa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient><linearGradient id="vi" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".4" stop-color="#fff" stop-opacity=".02"/><stop offset="1" stop-color="#000" stop-opacity=".3"/></linearGradient><linearGradient id="in" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe6ae" stop-opacity=".55"/><stop offset=".45" stop-color="#7a4d1c" stop-opacity=".35"/><stop offset="1" stop-color="#1a0f06" stop-opacity=".85"/></linearGradient></defs></svg>'''
if __name__=='__main__':
    js=[];er=[];cards=[]
    for l in LO:
        y=20;G=[];W=0;pj=[]
        lim=1.5 if not l['lote'] or math.dist(*lot[l['lote']]['frente'])<10 else 4.0; area=0
        for p in l['pecas']:
            a=bb(p);w,h=a[2]-a[0],a[3]-a[1]; ox,oy=20-a[0],y+a[3]
            G.append(f'<g id="{p["id"]}" data-tecnica="{e(TEC[p["tec"]])}" data-origem="{ox:.1f} {oy:.1f}">\n'+'\n'.join(traco(c,ox,oy)%f'{p["id"]}-{c["nome"]}' for c in p['cam'])+'\n</g>'); y+=h+60;W=max(W,w)
            fach=p['tec'] in(1,2,3,4,5,8,10,12) and ('vidro' not in p['onde'] and 'vitrine' not in p['onde'] and 'porta de' not in p['onde'] and 'calçada' not in p['onde'] and 'papel' not in p['onde'] and 'entrada' not in p['onde'] and 'por dentro' not in p['onde'] and 'azulejo' not in p['onde'] and 'cilindro' not in p['onde']) or (p['tec']==11 and any(c['nome']=='nome' for c in p['cam']))
            ar=w*h/1e6 if p['tec']!=11 or not fach else larga([c['g'] for c in p['cam'] if c['nome']=='nome'][0])*300/1e6
            if fach: area+=ar
            topo=p['z']+a[3]
            if topo>5000: er.append(f"{l['id']} {p['id']} passa de 5 m: {topo:.0f}")
            if abs(p['x'])+0>l['larg']/2+400 or a[0]+p['x']<-l['larg']/2-450 or a[2]+p['x']>l['larg']/2+450: er.append(f"{l['id']} {p['id']} sai da frente da loja")
            if not p['nota'] and p['tec']!=12 and p['id'] not in('cartoes',): er.append(f"{l['id']} {p['id']} sem receita")
            pj.append(dict(id=p['id'],tecnica=TEC[p['tec']],tipo=p['tec'],onde=p['onde'],centro_mm=dict(x=p['x'],z=p['z']),largura_mm=round(w),altura_mm=round(h),fundo_mm=p['fundo'],anuncio_na_fachada=bool(fach),luz=p['luz'],idade=p['idade'],defeito=p['defeito'],fabricar=p['nota'],montagem=montagem(p),
              camadas=[dict(id=f'{p["id"]}-{c["nome"]}',material=c['mat'],cor=c['cor'],**({'tubo_mm':c['d'],'comprimento_mm':round(c['g'].length),'trechos':len(c['g'].geoms)} if 'd' in c else {})) for c in p['cam']],svg=dict(grupo=p['id'],origem=[round(ox,1),round(oy,1)])))
        if area>lim*1.02 and not l['irregular']: er.append(f"{l['id']} área {area:.2f} m² passa de {lim}")
        open(f'{O}/{l["id"]}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+40:.0f}mm" height="{y:.0f}mm" viewBox="0 0 {W+40:.0f} {y:.0f}">\n<title>{e(l["nome"])}</title>\n'+'\n'.join(G)+'\n</svg>\n')
        js.append(dict(id=l['id'],nome=l['nome'],ramo=l['ramo'],lote=l['lote'],terreo=l['terreo'],desde=l['desde'],ideia=l['ideia'],nome_no_atlas_de_hoje=l['atual'],frente_mm=l['larg'],anuncio_m2=round(area,2),limite_m2=lim,irregular=l['irregular'],obs=l['obs'],pecas=pj))
        cards.append(f'''<article id="{l['id']}"><header><p>{e(l['ramo'])} · desde {l['desde']}</p><h2>{e(l['nome'])}</h2><p class="id">{e(l['ideia'])}</p></header><div class="d">{fachada(l,False)}{fachada(l,True)}</div>{perto(l)}<ul>{''.join(f"<li><b>{e(TEC[p['tec']])}</b> {e(p['onde'])}{'. '+e(p['defeito'][0].upper()+p['defeito'][1:]) if p['defeito'] else ''}</li>" for p in l['pecas'])}</ul></article>''')
    json.dump(dict(unidade='mm',origem='meio da frente da loja, no chão; x à direita de quem olha da rua, z para cima; centro_mm é a origem da peça, e svg.origem diz onde ela cai no arquivo',lei='Cidade Limpa: 1,5 m² em lote de frente menor que 10 m, 4 m² de 10 a 100 m, topo até 5 m, avanço de 15 cm a partir de 2,20 m',montagem='pontos em mm a partir do centro da peça, x à direita e y para cima: suportes do tubo, pinos da letra, parafusos, ilhós, linhas de luz, braços e saída do cabo',tubo='camada tubo ou led é linha de centro aberta: varra um círculo de tubo_mm; cada trecho é um tubo, com ponta pintada de preto',lojas=js),open(O+'/letreiros.json','w'),ensure_ascii=False,indent=1)
    open(M+'/letreiros.html','w').write(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Letreiros da Augusta</title><style>:root{{color-scheme:dark}}*{{box-sizing:border-box;margin:0;padding:0}}body{{background:#101113;color:#e7e5df;font:15px/1.5 system-ui,sans-serif;padding:28px clamp(16px,4vw,56px) 80px}}h1{{font-size:26px}}.sub{{color:#a3a19b;max-width:70ch;margin:6px 0 26px}}article{{border-top:1px solid #2b2d31;padding:22px 0 30px}}header p{{color:#a3a19b;font-size:13px}}h2{{font-size:26px;line-height:1.2}}header .id{{font-size:15px;color:#cfccc4;margin:2px 0 14px}}.d{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.p{{display:flex;flex-wrap:wrap;gap:12px;margin-top:12px;align-items:flex-end}}.p svg{{max-width:100%;display:block}}.f{{width:100%;height:auto;display:block;isolation:isolate}}ul{{list-style:none;margin-top:12px;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:4px 24px;font-size:13.5px;color:#cfccc4}}b{{color:#d9b36a;font-weight:600}}@media(max-width:760px){{.d{{grid-template-columns:1fr}}}}</style></head><body>{FIL}<h1>Letreiros da primeira quadra da Augusta</h1><p class="sub">Desenho para fabricar, de dia e à noite. Parede e vitrine são só cenário. O brilho aqui é aproximado: matéria e luz de verdade são do Materiais e da Luz.</p>{''.join(cards)}</body></html>''')
    print(len(js),'lojas',sum(len(j['pecas']) for j in js),'peças',{t:sum(p['tipo']==t for j in js for p in j['pecas']) for t in TEC}); print(*[f"{j['id']} {j['anuncio_m2']}/{j['limite_m2']}{' irregular' if j['irregular'] else ''}" for j in js],sep=' · '); print('ERROS',*er,sep='\n '); sys.exit(bool(er))
