#!/usr/bin/env python3
"""Baixa do Sketchfab os candidatos de paulista/data/candidatos_sketchfab.json, um por vez, guardando o original em cache,
e grava uma ficha de auditoria de cada um (licenca, autor, endereco, faces, nomes das pecas, materiais, texturas, medidas).
MODO=teste: so confere o token e pede o link de download de um modelo (nao baixa nada).
MODO=baixar: baixa os modelos das CATEGORIAS pedidas (no maximo MAXIMO por rodada), converte para GLB e audita.
So entra CC BY, CC BY-SA ou CC0. O token vem do segredo SKETCHFAB_TOKEN e nunca e impresso."""
import json, os, re, struct, subprocess, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request, zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..')
API = 'https://api.sketchfab.com/v3'
TOKEN = os.environ.get('SKETCHFAB_TOKEN', '')
MODO = os.environ.get('MODO', 'teste')
CATS = [c.strip() for c in os.environ.get('CATEGORIAS', 'onibus,motos').split(',') if c.strip()]
MAXIMO = int(os.environ.get('MAXIMO', '6') or 6)
MAX_FACES = int(os.environ.get('MAX_FACES', '300000') or 300000)
CACHE = os.environ.get('CACHE', '/tmp/sketchfab-cache')
LIVRES = {'by': 'CC BY 4.0', 'by-sa': 'CC BY-SA 4.0', 'cc0': 'CC0'}
if not TOKEN:
    print('Falta o segredo SKETCHFAB_TOKEN.'); sys.exit(1)


def api(caminho, auth=False):
    r = urllib.request.Request(caminho if caminho.startswith('http') else API + caminho, headers={'User-Agent': 'paulista-ao-vivo/1.0 (github.com/azndgaf)', **({'Authorization': 'Token ' + TOKEN} if auth else {})})
    try:
        with urllib.request.urlopen(r, timeout=120) as f:
            return f.status, {k.lower(): v for k, v in f.headers.items()}, json.loads(f.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        corpo = e.read().decode('utf-8', 'replace')[:300]
        return e.code, {k.lower(): v for k, v in e.headers.items()}, {'erro': corpo}


def limites(h):
    return {k: v for k, v in h.items() if re.search(r'rate|retry|limit|quota', k)}


def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')[:40]


def achar(nome, autor, prefixo):
    """O levantamento guardou so o comeco do uid: procura pelo nome e pelo autor ate achar o uid inteiro."""
    for q in ({'q': nome, 'user': autor}, {'q': nome}, {'user': autor}):
        st, _, d = api('/search?' + urllib.parse.urlencode({'type': 'models', 'downloadable': 'true', 'count': 24, **q}))
        for m in (d.get('results') or []):
            if m.get('uid', '').startswith(prefixo):
                return m['uid']
    return None


cand = json.load(open(os.path.join(RAIZ, 'data', 'candidatos_sketchfab.json'), encoding='utf-8'))
st, h, eu = api('/me', auth=True)
if st != 200:
    print(f'O TOKEN NAO FUNCIONOU: resposta {st} {eu.get("erro", "")[:160]}'); sys.exit(1)
print(f"TOKEN OK. Conta: {eu.get('account', '?')}. Cabecalhos de limite em /me: {limites(h) or 'nenhum'}")

if MODO == 'teste':
    nome, autor, pre, _ = cand['motos'][0]
    uid = achar(nome, autor, pre)
    print('Modelo de teste:', nome, '| uid inteiro achado:', bool(uid))
    if uid:
        st, h, d = api(f'/models/{uid}/download', auth=True)
        print(f"Pedido do link de download: resposta {st}. Formatos: {[k for k in d if k != 'erro']}. Tamanho do glTF: {(d.get('gltf') or {}).get('size')} bytes. Validade do link: {(d.get('gltf') or {}).get('expires')} s.")
        print('Cabecalhos de limite no download:', limites(h) or 'nenhum (a API nao informa o limite na resposta)')
        if st != 200:
            print('Corpo:', d.get('erro'))
    sys.exit(0)

# ---------- baixar, converter e auditar
aud_path = os.path.join(RAIZ, 'data', 'auditoria_modelos.json')
aud = json.load(open(aud_path, encoding='utf-8')) if os.path.exists(aud_path) else {}
os.makedirs(CACHE, exist_ok=True)
saida = os.path.join(RAIZ, 'assets', 'veiculos', 'bruto'); os.makedirs(saida, exist_ok=True)
feitos = 0
for cat in CATS:
    for nome, autor, pre, faces in cand.get(cat, []):
        s = slug(nome)
        if s in aud and aud[s].get('estado') in ('ok', 'recusado') or feitos >= MAXIMO or faces > MAX_FACES:
            continue
        uid = achar(nome, autor, pre)
        if not uid:
            aud[s] = {'nome': nome, 'autor': autor, 'categoria': cat, 'estado': 'nao achado'}; print('  nao achei o uid de', nome); continue
        st, _, info = api(f'/models/{uid}')
        lic = (info.get('license') or {}).get('slug', '')
        ficha = {'nome': info.get('name', nome), 'autor': (info.get('user') or {}).get('displayName') or autor, 'usuario': (info.get('user') or {}).get('username') or autor, 'categoria': cat, 'uid': uid,
                 'endereco': info.get('viewerUrl'), 'licenca': LIVRES.get(lic, lic or '?'), 'faces': info.get('faceCount'), 'vertices': info.get('vertexCount'), 'descricao': (info.get('description') or '')[:300], 'etiquetas': [t.get('name') for t in (info.get('tags') or [])][:12]}
        if lic not in LIVRES:
            ficha['estado'] = 'recusado'; ficha['motivo'] = f'licenca {lic!r} nao e CC BY, CC BY-SA nem CC0'; aud[s] = ficha; print('  RECUSADO pela licenca:', nome, lic); continue
        zp = os.path.join(CACHE, uid + '.zip')
        if not os.path.exists(zp):
            st, h, d = api(f'/models/{uid}/download', auth=True)
            if st != 200 or 'gltf' not in d:
                ficha['estado'] = f'download recusado ({st})'; ficha['motivo'] = str(d.get('erro'))[:200]; ficha['limites'] = limites(h); aud[s] = ficha; print('  download recusado', nome, st, limites(h)); 
                if st == 429:
                    break
                continue
            urllib.request.urlretrieve(d['gltf']['url'], zp); time.sleep(2)
        pasta = os.path.join(CACHE, uid); os.makedirs(pasta, exist_ok=True)
        with zipfile.ZipFile(zp) as z:
            z.extractall(pasta)
        gl = next((os.path.join(dp, f) for dp, _, fs in os.walk(pasta) for f in fs if f.endswith('.gltf')), None)
        if not gl:
            ficha['estado'] = 'sem gltf no pacote'; aud[s] = ficha; continue
        j = json.load(open(gl, encoding='utf-8'))
        acc = j.get('accessors', [])
        tris = sum((acc[p['indices']]['count'] if 'indices' in p else acc[p['attributes']['POSITION']]['count']) // 3 for m in j.get('meshes', []) for p in m['primitives'] if p.get('mode', 4) == 4)
        nos = [n.get('name', '') for n in j.get('nodes', []) if 'mesh' in n]
        imgs = [(i.get('uri') or i.get('name') or '') for i in j.get('images', [])]
        ficha.update({'pacote_mb': round(os.path.getsize(zp) / 1048576, 1), 'triangulos': tris, 'pecas': len(nos), 'nomes_de_pecas': nos[:60], 'materiais': [m.get('name', '') for m in j.get('materials', [])][:40], 'texturas': len(imgs), 'nomes_de_textura': imgs[:30], 'animacoes': len(j.get('animations', [])), 'extensoes': j.get('extensionsUsed', [])})
        # sinais de origem em jogo: nomes de pecas tipicos de mod (GTA, BeamNG, Assetto, Forza)
        texto = ' '.join(nos + ficha['materiais'] + imgs + [ficha['descricao']] + [str(t) for t in ficha['etiquetas']]).lower()
        ficha['sinais_de_jogo'] = sorted({p for p in ('_ok', '_dam', 'chassis_vlo', 'wheel_lf_dummy', 'door_lf', 'bump_front', 'etk', 'beamng', 'gta', 'forza', 'assetto', 'vehshare', 'vehicle_generic', 'proton bus', 'omsi', 'ets2', 'euro truck', 'rip', 'extracted') if p in texto})
        destino = os.path.join(saida, s + '.glb')
        r = subprocess.run(['npx', '--yes', '@gltf-transform/cli@4', 'optimize', gl, destino, '--compress', 'meshopt', '--texture-compress', 'webp', '--texture-size', '1024', '--simplify', 'false', '--flatten', 'false', '--join', 'false', '--instance', 'false', '--palette', 'false'], capture_output=True, text=True)
        if r.returncode != 0 or not os.path.exists(destino):
            ficha['estado'] = 'conversao falhou'; ficha['motivo'] = (r.stderr or r.stdout)[-300:]; aud[s] = ficha; print('  conversao falhou', nome, ficha['motivo'][-160:]); continue
        ficha['glb_mb'] = round(os.path.getsize(destino) / 1048576, 1); ficha['arquivo'] = f'assets/veiculos/bruto/{s}.glb'; ficha['estado'] = 'ok'; aud[s] = ficha; feitos += 1
        print(f"  ok {nome} | {ficha['licenca']} | {tris} tri | {len(nos)} pecas | {len(imgs)} texturas | pacote {ficha['pacote_mb']} MB -> glb {ficha['glb_mb']} MB | sinais de jogo: {ficha['sinais_de_jogo'] or 'nenhum'}", flush=True)
        json.dump(aud, open(aud_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(aud, open(aud_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'Baixados e convertidos nesta rodada: {feitos}.')
