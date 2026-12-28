import html
def pagina(cart,mont,traseira,zoom,total):
    c=[]
    for car,f,pp in cart:
        c.append(f'''<article id="{car['id']}"><header><p>{html.escape(mont[car['montadora']]['nome'])} · {car['ano']}</p><h2>{html.escape(f['nome'])} <span>{html.escape(f['versao'])}</span></h2></header>
<div class="corpo">{traseira(car,f,pp)}<div class="lado"><div class="z">{zoom(car,f,pp)}</div><p class="pq">{html.escape(f['porque'])}</p></div></div></article>''')
    ind=''.join(f'<a href="#{car["id"]}">{html.escape(f["nome"])}</a>' for car,f,_ in cart)
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nomes e plaquinhas</title>
<style>:root{{color-scheme:dark}}*{{box-sizing:border-box;margin:0}}body{{background:#101113;color:#e7e5df;font:15px/1.5 system-ui,sans-serif;padding:28px clamp(16px,4vw,56px) 80px}}
h1{{font-size:26px;font-weight:650;letter-spacing:-.01em}}.sub{{color:#a3a19b;max-width:64ch;margin:6px 0 18px}}nav{{display:flex;flex-wrap:wrap;gap:4px 16px;margin-bottom:26px}}nav a{{color:#d9b36a;text-decoration:none}}nav a:hover,nav a:focus-visible{{text-decoration:underline}}
article{{border-top:1px solid #2b2d31;padding:22px 0 30px}}header p{{color:#a3a19b;font-size:13px}}h2{{font-size:27px;font-weight:680;letter-spacing:-.015em;line-height:1.2;margin-bottom:14px}}h2 span{{font-weight:400;color:#bdbab2}}
.corpo{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:center}}.tras{{width:100%;max-height:440px;background:#1b1d20}}.z{{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end}}figure svg{{display:block;width:calc(var(--w)*1.25px);max-width:100%;height:auto}}figcaption{{font-size:12px;color:#a3a19b;margin-top:4px}}.pq{{margin-top:16px;max-width:60ch;color:#cfccc4}}
@media(max-width:820px){{.corpo{{grid-template-columns:1fr}}}}</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="cr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbfcfd"/><stop offset=".45" stop-color="#c3c8cc"/><stop offset=".55" stop-color="#83898e"/><stop offset="1" stop-color="#e3e6e8"/></linearGradient></defs></svg>
<h1>Nomes e plaquinhas</h1><p class="sub">{len(cart)} de {total} carros. Tampa traseira esquemática, feita com as medidas do catálogo; as letras são o contorno que vai para o relevo, em escala.</p><nav>{ind}</nav>{''.join(c)}</body></html>'''
