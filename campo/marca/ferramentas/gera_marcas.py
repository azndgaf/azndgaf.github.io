"""marcas.py + embalagens.py -> marcas.json, logos/<id>.svg, embalagens/<id>.svg e marcas.html"""
import json,os,html,sys
from oficina import *; from marcas import MARCAS,NOTAS,PRECO; from embalagens3 import ART
M=os.path.normpath(os.path.join(L.AQUI,'..')); e=html.escape
for d in('logos','embalagens'): os.makedirs(f'{M}/{d}',exist_ok=True)
def lum(h): v=[int(h[i:i+2],16)/255 for i in(1,3,5)]; v=[x/12.92 if x<.03928 else ((x+.055)/1.055)**2.4 for x in v]; return .2126*v[0]+.7152*v[1]+.0722*v[2]
er=[];U_={x['id']:[] for x in MARCAS};arts={}
for a in ART:
    if a['marca'] not in U_: er.append('marca inexistente '+a['marca']); continue
    U_[a['marca']].append(a['id']); w,h=a['w'],a['h']; lim=R(w,h).buffer(.6); P=[]
    for i,(g,cor,ac) in enumerate(a['cam']):
        g=U(*[q for q in getattr(g,'geoms',[g]) if q.geom_type in('Polygon','MultiPolygon')])
        if ac=='sangra': g=U(*[q for q in getattr(g.intersection(R(w,h)),'geoms',[g.intersection(R(w,h))]) if q.geom_type in('Polygon','MultiPolygon')]); ac='dourado' if a['id']=='chocolate' else ''
        if g.is_empty: er.append(f"{a['id']} camada {i} vazia"); continue
        if not lim.contains(g):
            b=g.bounds; er.append(f"{a['id']} camada {i} ({cor}) sai da arte: {[round(v) for v in b]}")
        P.append(f'<path id="c{i}" fill="{cor}" fill-rule="evenodd"'+(f' data-acabamento="{ac}"' if ac else '')+f' d="{L.d_svg(g.simplify(.02),w/2,h/2)}"/>')
    s=''.join(P); fx,fy,fw,fh=a['frente']; arts[a['id']]=(s,a)
    open(f"{M}/embalagens/{a['id']}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">\n<title>{e(a["nome"])}</title>\n'+'\n'.join(P)+'\n</svg>\n')
ids={q['id'] for q in json.load(open(M+'/../economia/precos.json'))['itens']}; nome={x['id']:x['nome'] for x in MARCAS}; inv={}
for k,(mc,p) in PRECO.items():
    if k not in ids or mc not in nome or (p and p not in arts): er.append('preço sem par '+k)
    if p: inv.setdefault(p,[]).append(k)
json.dump(dict(sobre='marca de cada item de campo/economia/precos.json; arte nula = ainda sem embalagem',itens={k:dict(marca=mc,nome=nome[mc],arte=p) for k,(mc,p) in PRECO.items()}),open(M+'/precos-marcas.json','w'),ensure_ascii=False,indent=1)
js=[];lg={}
for x in MARCAS:
    g=T(x['escreve'],x['fonte'],40); b=g.bounds; mx=22; W=b[2]-b[0]+2*mx; H=b[3]-b[1]+2*mx
    a,b_=sorted((lum(x['fundo']),lum(x['tinta']))); ct=(b_+.05)/(a+.05)
    if ct<(2.5 if x['id']=='myfudi' else 3):   # tons do MyFudi são decisão da Direção; a palavra é sempre grande
        er.append(f"{x['id']} contraste {ct:.1f}")
    d=L.d_svg(g.simplify(.04),mx-b[0],mx+b[3]); s=f'<rect width="{W:.1f}" height="{H:.1f}" fill="{x["fundo"]}"/><path fill="{x["tinta"]}" fill-rule="evenodd" d="{d}"/>'
    lg[x['id']]=(s,W,H); open(f"{M}/logos/{x['id']}.svg",'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} {H:.1f}">\n<title>{e(x["nome"])}</title>\n{s}\n</svg>\n')
    js.append(dict(id=x['id'],nome=x['nome'],grupo=x['grupo'],faixa=x['faixa'],lojas=x['lojas'],desde=x['ano'],dono=x['dono'],ideia=x['ideia'],cores=dict(fundo=x['fundo'],tinta=x['tinta']),logo=f"logos/{x['id']}.svg",letreiro=f"letreiros/{x['id']}.svg" if os.path.exists(f"{M}/letreiros/{x['id']}.svg") else None,
      produtos=[dict(id=q['id'],nome=q['nome'],forma=q['forma'],arte=f"embalagens/{q['id']}.svg",arte_mm=[q['w'],q['h']],frente_mm=dict(zip(('x','y','larg','alt'),q['frente'])),material=q['mat'],precos=inv.get(q['id'],[]),**({'obs':q['obs']} if q['obs'] else {})) for q in ART if q['marca']==x['id']],**({'cuidado':NOTAS[x['id']]} if x['id'] in NOTAS else {})))
json.dump(dict(unidade='mm',aviso='Nomes e desenhos nossos. Busca comum só em parte da lista (ver LEIA.md); não é parecer de advogado. O campo `ideia` é nota interna de criação: não vira texto no jogo.',preco='`precos` de cada produto lista os ids em campo/economia/precos.json; lista vazia = o preço ainda não foi pesquisado',marcas=js),open(M+'/marcas.json','w'),ensure_ascii=False,indent=1)
LJ=[('Padaria','padaria'),('Mercadinho','mercadinho'),('Roupa de rua','roupa de rua'),('Farmácia','farmácia'),('Lanchonete','lanchonete'),('Conveniência','conveniência'),('Cantina','restaurante'),('Banco e cartão','banco'),('Celular','celular'),('Roupa de shopping e luxo','shopping'),('','luxo'),('Casa e eletrodoméstico','móveis'),('Posto','posto'),('Academia e escola','academia'),('','escola'),('Aplicativos','app')]
EQ={'cartão':'banco','streaming':'app'}; nm={x['id']:x for x in MARCAS}; vis=set(); S=''
for t,k in LJ:
    q=[(s,a) for s,a in arts.values() if k in [EQ.get(z,z) for z in nm[a['marca']]['lojas']] and a['id'] not in vis]; vis|={a['id'] for _,a in q}
    S=(S+f'<h2>{t}</h2><div class="g">' if t else S[:-6])+''.join(f'<figure><svg viewBox="{a["w"]/2+a["frente"][0]-a["frente"][2]/2 if a["frente"][:2]!=[0,0] else 0:.1f} 0 {a["frente"][2]} {a["h"]}" style="aspect-ratio:{a["frente"][2]}/{a["h"]};width:min(100%,{270*a["frente"][2]/a["h"]:.0f}px)">{s}</svg><figcaption><b>{e(nm[a["marca"]]["nome"])}</b>{e(a["nome"])}</figcaption></figure>' for s,a in q)+'</div>'
G={}
for x in MARCAS: G.setdefault(x['grupo'],[]).append(x)
B=''.join(f'<h3>{e(k.capitalize())}</h3><div class="l">'+''.join(f'<div><svg viewBox="0 0 {lg[x["id"]][1]:.0f} {lg[x["id"]][2]:.0f}">{lg[x["id"]][0]}</svg><p><b>{e(x["nome"])}</b> <i>{x["faixa"]}, {x["ano"]}</i><br>{e(x["ideia"])}</p></div>' for x in v)+'</div>' for k,v in G.items())
open(M+'/marcas.html','w').write(f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Marcas e embalagens</title><style>:root{{color-scheme:dark}}*{{box-sizing:border-box;margin:0;padding:0}}body{{background:#101113;color:#e7e5df;font:14px/1.45 system-ui,sans-serif;padding:28px clamp(16px,4vw,56px) 80px}}h1{{font-size:26px}}h2{{font-size:22px;margin:40px 0 16px;border-top:1px solid #2b2d31;padding-top:22px}}h3{{font-size:16px;margin:28px 0 12px;color:#d9b36a}}.sub{{color:#a3a19b;max-width:70ch;margin-top:6px}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:26px 22px;align-items:end}}figure svg{{display:block}}figcaption{{margin-top:8px;font-size:12.5px;color:#bdbab2}}figcaption b{{display:block;color:#e7e5df;font-size:13.5px}}.l{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:22px 18px}}.l svg{{display:block;width:100%;height:96px}}.l p{{margin-top:7px;font-size:12.5px;color:#cfccc4}}.l i{{color:#a3a19b;font-style:normal}}.l div{{min-width:0}}</style></head><body><h1>Marcas e embalagens</h1><p class="sub">{len(MARCAS)} marcas e {len(ART)} artes de produto. Arte plana, para o Materiais dobrar, encher e amassar. Preço fica só na tabela da economia.</p>{S}<h2>Todas as marcas</h2>{B}</body></html>''')
print(len(MARCAS),'marcas',len(ART),'embalagens; sem produto ainda:',sum(not v for v in U_.values())); print('ERROS',*er,sep='\n '); sys.exit(bool(er))
