"""Confere nome contra as bases. Uso: BASES=/pasta python3 confere.py "Nome,Outro"
A pasta das bases não vai para o repositório; de onde baixar está no LEIA.md."""
import json,re,sys,os,unicodedata,html
D=os.environ.get('BASES','/home/claude/dados/')
def n(s):
    s=unicodedata.normalize('NFD',html.unescape(str(s))); s=''.join(c for c in s if unicodedata.category(c)!='Mn').upper()
    return re.sub(r'[^A-Z0-9]+',' ',s).strip()
B={'senatran':[],'autoevolution':[],'global':[],'logos':[]}
def carrega():
    if B['senatran']: return
    for l in open(D+'senatran.tsv'): k,v=l.rstrip('\n').rsplit('\t',1); B['senatran'].append((n(k),k,int(v)))
    for a in json.load(open(D+'auto/automobiles.json')): t=re.sub(r'\s*Photos,.*','',html.unescape(a['name'])); B['autoevolution'].append((n(t),t,0))
    for m,X in json.load(open(D+'global-car-models/data/models.json')).items(): B['global']+=[(n(m),m,0)]+[(n(x),m+' '+x,0) for x in X]
    for x in json.load(open(D+'car-logos-dataset/logos/data.json')): B['logos'].append((n(x['name']),x['name'],0))
def confere(nome):
    """palavra inteira, sem acento, com e sem espaço"""
    carrega(); q=n(nome); qs=q.replace(' ',''); out={}
    for b,X in B.items():
        h=[x for x in X if f' {q} ' in f' {x[0]} ' or (qs!=q and f' {qs} ' in f' {x[0]} ')]
        if h: h.sort(key=lambda x:-x[2]); out[b]=[len(h),[f'{x[1]} ({x[2]})' if x[2] else x[1] for x in h[:4]]]
    return out
if __name__=='__main__':
    for x in ' '.join(sys.argv[1:]).split(','): r=confere(x); print(f'{x:18}',r or 'livre')
