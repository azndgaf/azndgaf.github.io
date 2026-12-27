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

# ---------- ambientCG (CC0): baixa o pacote 1K-JPG de cada material e extrai cor, normal (GL), rugosidade e AO
import io, zipfile
ACG = 'https://ambientcg.com/api/v2/full_json'


def acg_zip(asset):
    try:
        cats = asset['downloadFolders']['default']['downloadFiletypeCategories']['zip']['downloads']
    except Exception as e:  # noqa: BLE001
        print('  estrutura inesperada:', list(asset.keys())[:12], e, flush=True)
        return None
    for d in cats:
        if d.get('attribute') == '1K-JPG':
            return d.get('downloadLink') or d.get('fullDownloadPath')
    return None


for item in lista.get('ambientcg', []):
    print(f"== {item['pasta']} (ambientCG)", flush=True)
    achado = None
    for aid in item['ids']:
        r = get(f'{ACG}?id={aid}&include=downloadData')
        fa = (r or {}).get('foundAssets') or []
        if fa and acg_zip(fa[0]):
            achado = fa[0]
            break
        print(f'  {aid}: nao encontrado', flush=True)
    if not achado:
        r = get(f"{ACG}?type=Material&q={urllib.parse.quote(item['busca'])}&sort=Popular&limit=5&include=downloadData")
        for a in (r or {}).get('foundAssets') or []:
            if acg_zip(a):
                achado = a
                print(f"  reserva pela busca: {a.get('assetId')}", flush=True)
                break
    if not achado:
        if r is not None:
            print('  resposta:', str(r)[:400], flush=True)
        falhas.append(item['pasta'])
        continue
    dados = get(acg_zip(achado), binario=True)
    if not dados:
        falhas.append(item['pasta'])
        continue
    pasta, feitos = os.path.join(RAIZ, item['pasta']), []
    os.makedirs(pasta, exist_ok=True)
    try:
        z = zipfile.ZipFile(io.BytesIO(dados))
        for nome in z.namelist():
            base = nome.lower()
            alvo = 'cor.jpg' if '_color.' in base else 'normal.jpg' if '_normalgl.' in base else 'rugosidade.jpg' if '_roughness.' in base else 'ao.jpg' if '_ambientocclusion.' in base else 'metal.jpg' if '_metalness.' in base else 'emissao.jpg' if '_emission.' in base else None
            if alvo:
                b = z.read(nome)
                open(os.path.join(pasta, alvo), 'wb').write(b)
                feitos.append({'mapa': alvo[:-4], 'arquivo': f"{item['pasta']}/{alvo}", 'bytes': len(b), 'url': acg_zip(achado)})
                print(f'  {alvo}: {len(b) // 1024} KB', flush=True)
    except Exception as e:  # noqa: BLE001
        print('  zip invalido:', e, flush=True)
    if feitos:
        manifesto.append({'pasta': item['pasta'], 'id': achado.get('assetId'), 'nome': achado.get('displayName') or achado.get('assetId'), 'origem': f"https://ambientcg.com/view?id={achado.get('assetId')}",
                          'autores': ['ambientCG (Lennart Demes)'], 'licenca': 'CC0 1.0 (ambientCG)', 'resolucao': '1k', 'arquivos': feitos})
    else:
        falhas.append(item['pasta'])

with open(os.path.join(RAIZ, 'manifest.json'), 'w', encoding='utf-8') as f:
    json.dump({'gerado_por': 'tools/baixar_assets.py', 'fonte': 'Poly Haven (https://polyhaven.com) e ambientCG (https://ambientcg.com), assets em CC0', 'itens': manifesto, 'falhas': falhas}, f, ensure_ascii=False, indent=2)
print('feitos:', len(manifesto), 'falhas:', falhas, flush=True)
sys.exit(0)
