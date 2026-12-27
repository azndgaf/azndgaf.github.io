#!/usr/bin/env python3
"""Baixa do Poly Haven (CC0) os arquivos de paulista/assets/lista.json, ja em tamanho de web,
e grava paulista/assets/manifest.json com origem, autores e licenca de cada arquivo.
Roda no GitHub Actions (workflow paulista-assets). So usa a biblioteca padrao do Python."""
import hashlib, json, os, sys, time, urllib.parse, urllib.request

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
API = 'https://api.polyhaven.com'
lista = json.load(open(os.path.join(RAIZ, 'lista.json'), encoding='utf-8'))
UA = lista['user_agent']


def get(url, binario=False):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    for tentativa in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                d = r.read()
                return d if binario else json.loads(d.decode('utf-8'))
        except Exception as e:  # noqa: BLE001
            print(f'  falhou ({e}); tentativa {tentativa + 1} de 3', flush=True)
            time.sleep(4)
    return None


def chave(d, nomes):
    """acha uma chave do dicionario sem depender de maiusculas"""
    baixo = {k.lower(): k for k in d}
    for n in nomes:
        if n in baixo:
            return baixo[n]
    return None


def escolher(item):
    for slug in item['tentar']:
        arq = get(f'{API}/files/{slug}')
        if isinstance(arq, dict) and arq and 'error' not in arq and 'message' not in arq:
            return slug, arq
        print(f'  {slug}: nao existe', flush=True)
    cats = urllib.parse.quote(item['categorias'])
    todos = get(f"{API}/assets?t={item['tipo']}&c={cats}") or {}
    for slug in sorted(todos, key=lambda s: -todos[s].get('download_count', 0)):
        arq = get(f'{API}/files/{slug}')
        if isinstance(arq, dict) and arq:
            print(f'  reserva pela categoria: {slug}', flush=True)
            return slug, arq
    return None, None


def baixar(url, destino, md5=None):
    dados = get(url, binario=True)
    if dados is None:
        return None
    if md5 and hashlib.md5(dados).hexdigest() != md5:
        print(f'  md5 nao confere em {url}', flush=True)
        return None
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, 'wb') as f:
        f.write(dados)
    return len(dados)


manifesto, falhas = [], []
for item in lista['itens']:
    print(f"== {item['pasta']}", flush=True)
    slug, arq = escolher(item)
    if not slug:
        falhas.append(item['pasta'])
        continue
    info = get(f'{API}/info/{slug}') or {}
    res, pasta, feitos = item['res'], os.path.join(RAIZ, item['pasta']), []
    if item['tipo'] == 'hdris':
        quero = [('hdri', ['hdri'], ['hdr'])]
    else:
        quero = [('cor', ['diffuse', 'diff', 'col', 'color'], ['jpg']), ('normal', ['nor_gl', 'normal'], ['jpg']),
                 ('arm', ['arm'], ['jpg']), ('rugosidade', ['rough'], ['jpg']), ('ao', ['ao'], ['jpg'])]
    for nome, chaves, formatos in quero:
        k = chave(arq, chaves)
        if not k:
            continue
        if nome in ('rugosidade', 'ao') and any(f['mapa'] == 'arm' for f in feitos):
            continue  # o mapa arm ja traz oclusao, rugosidade e metal
        r = arq[k].get(res) or arq[k].get('2k') or {}
        fmt = chave(r, formatos)
        if not fmt:
            continue
        ext = fmt.lower()
        n = baixar(r[fmt]['url'], os.path.join(pasta, f'{nome}.{ext}'), r[fmt].get('md5'))
        if n:
            feitos.append({'mapa': nome, 'arquivo': f"{item['pasta']}/{nome}.{ext}", 'bytes': n, 'url': r[fmt]['url']})
            print(f'  {nome}.{ext}: {n // 1024} KB', flush=True)
    if not feitos:
        falhas.append(item['pasta'])
        continue
    manifesto.append({'pasta': item['pasta'], 'id': slug, 'nome': info.get('name', slug), 'origem': f'https://polyhaven.com/a/{slug}',
                      'autores': sorted((info.get('authors') or {}).keys()), 'licenca': 'CC0 1.0 (Poly Haven)', 'resolucao': res, 'arquivos': feitos})

with open(os.path.join(RAIZ, 'manifest.json'), 'w', encoding='utf-8') as f:
    json.dump({'gerado_por': 'tools/baixar_assets.py', 'fonte': 'Poly Haven, https://polyhaven.com (assets em CC0)', 'itens': manifesto, 'falhas': falhas}, f, ensure_ascii=False, indent=2)
print('feitos:', len(manifesto), 'falhas:', falhas, flush=True)
sys.exit(0)
