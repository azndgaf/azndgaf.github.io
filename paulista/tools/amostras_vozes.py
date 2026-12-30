#!/usr/bin/env python3
"""Amostras de voz para o Victor aprovar de ouvido antes de gastar o lote (recado AC).
Sempre: confere a chave, mostra os creditos, lista as vozes brasileiras da conta e da biblioteca (nao gasta nada).
So com CONFIRMAR=sim: grava 5 vozes masculinas + 5 femininas dizendo a mesma frase e 2 dialogos completos.
NUNCA adiciona voz a conta: o escritorio sorteia narrador entre as vozes da conta, e voz nova mudaria os videos."""
import base64, json, os, sys, time, urllib.error, urllib.parse, urllib.request

API = 'https://api.elevenlabs.io'
CHAVE = os.environ.get('ELEVENLABS_API_KEY', '')
SAIDA = os.environ.get('SAIDA') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'voz')
CONFIRMAR = os.environ.get('CONFIRMAR', '').lower() == 'sim'
FRASE = 'Nossa, esse ônibus não vem nunca, meu. Já faz uns vinte minutos que eu tô aqui, ó.'
DIALOGOS = [
    {'id': 'colegas_reuniao', 'titulo': 'Dois colegas, reunião de sexta', 'quem': ['m', 'm'], 'falas': [
        (0, 'Mano, cê viu o e-mail do chefe?'), (1, 'Vi não. Que que foi?'), (0, 'Reunião sexta. Cinco da tarde.'), (1, '[incrédulo] Sexta? Cinco? Ah, não, meu.'),
        (0, 'Pois é. E é presencial, tá?'), (1, '[suspira] Eu vou ficar doente sexta.'), (0, '[ri] Cê ficou doente na última, lembra?'), (1, 'Então, tipo... eu tenho a saúde frágil, né.'),
        (0, 'Frágil. Sei. Bora almoçar que eu tô morrendo de fome.'), (1, 'Bora. Mas hoje é por quilo, que o mês tá longo.')]},
    {'id': 'amigas_audio', 'titulo': 'Duas amigas, o áudio de quatro minutos', 'quem': ['f', 'f'], 'falas': [
        (0, 'Aí ele falou que ia ligar.'), (1, 'E ligou?'), (0, 'Mandou áudio. De quatro minutos.'), (1, '[espantada] Nossa. Cê ouviu?'),
        (0, 'No dobro da velocidade, né.'), (1, '[ri] E aí, falou o quê?'), (0, 'Então... nada. Quatro minutos de "é que assim, sabe, tipo".'), (1, 'Ai, amiga. Bloqueia.'),
        (0, '[hesitante] É... mas ele é legal, vai.'), (1, '[suspira] Tá. Então responde com um áudio de cinco.')]},
]

if not CHAVE:
    print('Falta o segredo ELEVENLABS_API_KEY.'); sys.exit(1)
if os.environ.get('MODO') == 'jeito' or (os.environ.get('MODO') or '').startswith('fila-'):   # falas por jeito de falar (recado EK 4): programa proprio
    import runpy
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vozes_jeito.py'), run_name='__main__'); sys.exit(0)
if (os.environ.get('MODO') or '').startswith('campo-'):   # filas do Diretor de Vozes (campo/vozes): roda a copia revisada de grava.py, guardada em paulista/tools/vozes_campo
    import json, runpy, shutil, subprocess
    AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vozes_campo'); TR = os.path.join(os.environ['SAIDA'], 'campo'); os.makedirs(TR, exist_ok=True); shutil.copytree(AQ, TR, dirs_exist_ok=True)
    ped = json.load(open(os.path.join(TR, 'filas', 'PEDIDO-%d.json' % int(os.environ['MODO'][6:])), encoding='utf-8'))
    if os.environ.get('CONFIRMAR', '').lower() != 'sim': ped['confirmar'] = 'nao'
    json.dump(ped, open(os.path.join(TR, 'PEDIDO.json'), 'w', encoding='utf-8')); subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'numpy'], check=True)
    os.environ['ORIGINAIS'] = os.path.join(TR, 'originais'); sys.exit(subprocess.run([sys.executable, '-u', os.path.join(TR, 'grava.py')]).returncode)
if os.environ.get('MODO') == 'musica':   # teste das nossas duas letras (campo/musica): roda a copia revisada de compor.py. Nunca sobrescreve o que ja foi gerado
    import shutil, subprocess
    if os.environ.get('CONFIRMAR', '').lower() != 'sim': print('Sem confirmar = sim, nao gero musica.'); sys.exit(0)
    AQ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'musica_campo'); TR = os.path.join(os.environ['SAIDA'], 'campo', 'musica'); os.makedirs(os.path.join(TR, 'nossas'), exist_ok=True)
    shutil.copy(os.path.join(AQ, 'compor.py'), TR); shutil.copy(os.path.join(AQ, 'nossas', 'PEDIDO.json'), '/tmp/PEDIDO.json')
    for f in os.listdir(os.path.join(AQ, 'nossas')):
        if f.endswith('.plano.json'): shutil.copy(os.path.join(AQ, 'nossas', f), os.path.join(TR, 'nossas'))
    sys.exit(subprocess.run([sys.executable, '-u', os.path.join(TR, 'compor.py')]).returncode)
if (os.environ.get('MODO') or '').startswith('jogador'):   # voz do nosso personagem (recado CV): programa proprio
    import runpy
    runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'voz_jogador.py'), run_name='__main__'); sys.exit(0)


def req(caminho, corpo=None, binario=False):
    r = urllib.request.Request(API + caminho, data=json.dumps(corpo).encode() if corpo is not None else None, headers={'xi-api-key': CHAVE, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=240) as f:
            d = f.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {e.read().decode('utf-8', 'replace')[:260]}") from None
    return d if binario else json.loads(d.decode('utf-8'))


# ---------- 1. chave e creditos
try:
    s = req('/v1/user').get('subscription', {})
    livres = int(s.get('character_limit', 0)) - int(s.get('character_count', 0))
    print(f"CHAVE OK. Plano: {s.get('tier')}. Status: {s.get('status')}. Creditos livres: {livres} de {s.get('character_limit')}. Vozes usadas na conta: {s.get('voice_slots_used', '?')} de {s.get('voice_limit', '?')}.")
except Exception as e:  # noqa: BLE001
    print('A CHAVE NAO FUNCIONOU:', e); sys.exit(1)

# ---------- 2. modelos (usa o mais novo que a conta enxerga)
try:
    modelos = [m['model_id'] for m in req('/v1/models') if m.get('can_do_text_to_speech', True)]
except Exception as e:  # noqa: BLE001
    modelos = []; print('nao listou modelos:', e)
print('Modelos:', ', '.join(modelos))
MODELO = next((m for p in ('eleven_v4', 'eleven_v3') for m in modelos if m == p), None) or next((m for m in modelos if 'v4' in m or 'v3' in m), 'eleven_multilingual_v2')
print('Modelo escolhido:', MODELO)

# ---------- 3. vozes brasileiras: da conta e da biblioteca
SOTAQUES = {'interior': ('interior', 'caipira', 'countryside'), 'nordestino': ('nordest', 'northeast', 'north-east', 'baian', 'bahia', 'pernambuc', 'cear', 'recife', 'paraib', 'maranh', 'sergip', 'alagoa', 'potiguar'), 'paulistano': ('paulist', 'são paulo', 'sao paulo'), 'carioca': ('carioca', 'rio de janeiro'), 'mineiro': ('mineir', 'minas'), 'gaúcho': ('gaúch', 'gauch', 'rio grande do sul')}


def sotaque(txt):
    t = txt.lower()
    return next((k for k, ps in SOTAQUES.items() if any(p in t for p in ps)), '')


def br(txt):
    t = txt.lower()
    return ('brazil' in t or 'brasil' in t or 'pt-br' in t) and 'portugal' not in t and 'european' not in t


conta = []
for v in req('/v1/voices').get('voices', []):
    rot = {k: str(x) for k, x in (v.get('labels') or {}).items()}
    txt = ' '.join(rot.values()) + ' ' + ' '.join(f"{l.get('language')} {l.get('locale')} {l.get('accent')}" for l in (v.get('verified_languages') or [])) + ' ' + str(v.get('description') or '')
    conta.append({'id': v['voice_id'], 'nome': v.get('name'), 'sexo': rot.get('gender', '').lower(), 'idade': rot.get('age', ''), 'cat': v.get('category'), 'br': br(txt), 'sotaque': sotaque(txt + ' ' + str(v.get('name'))), 'origem': 'conta', 'previa': v.get('preview_url')})
print(f"Vozes na conta: {len(conta)}; brasileiras pelo rotulo: {sum(v['br'] for v in conta)}")
for v in conta:
    print(f"  conta | {v['nome']} | {v['sexo']} {v['idade']} | {v['cat']} | br={v['br']} {v['sotaque']}")

bib = []
for sexo in ('male', 'female'):
    for pag in range(3):
        q = {'page_size': 100, 'language': 'pt', 'gender': sexo, 'page': pag}
        try:
            d = req('/v1/shared-voices?' + urllib.parse.urlencode(q))
        except Exception as e:  # noqa: BLE001
            print('biblioteca falhou:', e); break
        for v in d.get('voices', []):
            txt = f"{v.get('accent')} {v.get('locale')} {v.get('description')} {v.get('name')}"
            if not br(f"{v.get('accent')} {v.get('locale')}"):
                continue
            bib.append({'id': v['voice_id'], 'dono': v.get('public_owner_id'), 'nome': v.get('name'), 'sexo': sexo, 'idade': v.get('age') or '', 'cat': v.get('category'), 'uso': v.get('use_case') or '', 'sotaque': sotaque(txt), 'origem': 'biblioteca',
                        'previa': v.get('preview_url'), 'popular': int(v.get('usage_character_count_1y') or 0), 'descr': (v.get('description') or '')[:160]})
        if not d.get('has_more'):
            break
print(f"Vozes brasileiras na biblioteca (idioma pt, sotaque/local do Brasil): {len(bib)} | por sotaque: " + ', '.join(f"{k or 'sem marca'}={sum(1 for v in bib if v['sotaque'] == k)}" for k in ['', *SOTAQUES]))


def escolher(sexo, n=5):
    """So voz nativa do Brasil (as vozes prontas da conta sao estrangeiras e ficam de fora). Maioria paulistana, mais um nordestino,
    um do interior ou mineiro e um carioca, com idades diferentes; dentro de cada sotaque, conversa antes de narracao e as mais usadas."""
    cands = [v for v in conta if v['br'] and v['sexo'] == sexo and v['cat'] != 'premade'] + sorted([v for v in bib if v['sexo'] == sexo], key=lambda v: (-('convers' in v['uso'] or 'social' in v['uso']), -v['popular']))
    fora, vistos = [], set()
    for alvo in (('paulistano',), ('paulistano',), ('nordestino',), ('interior', 'mineiro'), ('carioca',), ('',), ('',), ('',), ('',), ('',)):
        if len(fora) >= n:
            break
        ops = [v for v in cands if v['id'] not in vistos and v['nome'] not in {x['nome'] for x in fora} and (not alvo[0] or v['sotaque'] in alvo)]
        ops.sort(key=lambda v: v['idade'].replace('-', '_') in {x['idade'].replace('-', '_') for x in fora})   # idade ainda nao usada primeiro
        if ops:
            fora.append(ops[0]); vistos.add(ops[0]['id'])
    return fora


# ---------- MODO=extras: so as amostras novas pedidas depois da aprovacao (mulher nordestina, idoso, idosa, crianca)
if os.environ.get('MODO') == 'extras':
    FORA = {'Buzunga - Calm', 'Scheila - Serious and Direct'}   # fora do elenco por decisao do Victor (recado CB)
    usadas = {v['id'] for v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'vozes.json'), encoding='utf-8'))['vozes']}
    pop = lambda L: sorted([v for v in L if v['nome'] not in FORA and v['id'] not in usadas], key=lambda v: (-('convers' in v['uso'] or 'social' in v['uso']), -v['popular']))
    def busca(termos, sexo=None):
        """Procura na biblioteca por palavra (o filtro por sotaque do ElevenLabs so tem 'brazilian'); so volta voz marcada como do Brasil."""
        achadas = {}
        for t in termos:
            q = {'page_size': 50, 'language': 'pt', 'search': t}
            if sexo:
                q['gender'] = sexo
            try:
                d = req('/v1/shared-voices?' + urllib.parse.urlencode(q))
            except Exception as e:  # noqa: BLE001
                print('  busca falhou', t, e); continue
            for v in d.get('voices', []):
                if br(f"{v.get('accent')} {v.get('locale')}") and v['voice_id'] not in achadas:
                    txt = f"{v.get('description')} {v.get('name')}"
                    achadas[v['voice_id']] = {'id': v['voice_id'], 'nome': v.get('name'), 'sexo': v.get('gender') or sexo or '', 'idade': v.get('age') or '', 'uso': v.get('use_case') or '', 'sotaque': sotaque(txt), 'origem': 'biblioteca', 'previa': v.get('preview_url'), 'popular': int(v.get('usage_character_count_1y') or 0), 'descr': (v.get('description') or '')[:160]}
        return list(achadas.values())
    nord = [v for v in busca(['nordestina', 'nordeste', 'northeast', 'baiana', 'pernambucana', 'cearense', 'bahia', 'recife', 'paraibana'], 'female') if v['sotaque'] == 'nordestino']
    # crianca: so vale voz descrita como de crianca; narradora adulta de conteudo infantil nao conta
    eh_crianca = lambda v: any(p in (v['descr'] + ' ' + v['nome']).lower() for p in ('child voice', "child's voice", 'voz de criança', 'voz infantil', 'little boy', 'little girl', 'menino de', 'menina de', 'years old boy', 'years old girl', 'year-old boy', 'year-old girl', 'kid voice'))
    cri = [v for v in busca(['criança', 'child', 'menino', 'menina', 'kid', 'infantil']) if eh_crianca(v)]
    print('  candidatas a voz de crianca vistas (so entram as descritas como crianca):', len(cri))
    grupos = [('mulher nordestina', pop(nord)[:2]), ('homem idoso', pop([v for v in bib if v['sexo'] == 'male' and v['idade'] == 'old'])[:2]),
              ('mulher idosa', pop([v for v in bib if v['sexo'] == 'female' and v['idade'] == 'old'])[:2]), ('voz de criança (pela descrição da biblioteca)', pop(cri)[:2])]
    ex_path = os.path.join(SAIDA, 'amostras', 'extras.json'); os.makedirs(os.path.dirname(ex_path), exist_ok=True)
    ex = {'frase': FRASE, 'modelo': MODELO, 'grupos': []}
    total = len(FRASE) * sum(len(g) for _, g in grupos)
    print(f"TOTAL DE CARACTERES das amostras novas: {total}. Livres: {livres}.")
    for nome, vs in grupos:
        print(f"  {nome}: " + ('; '.join(f"{v['nome']} ({v['idade']}, {v['sotaque'] or 'brasileiro'}) {v['descr'][:110]}" for v in vs) or 'NENHUMA ENCONTRADA'))
        g = {'grupo': nome, 'vozes': []}
        for i, v in enumerate(vs):
            item = {'nome': v['nome'], 'sexo': v['sexo'], 'idade': v['idade'], 'sotaque': v['sotaque'], 'id': v['id'], 'descr': v['descr'], 'previa': v.get('previa'), 'arquivo': None}
            if CONFIRMAR and total <= livres:
                arq = f"amostras/extra_{len(ex['grupos'])}_{i}.mp3"
                try:
                    open(os.path.join(SAIDA, arq), 'wb').write(req(f"/v1/text-to-speech/{v['id']}?output_format=mp3_44100_96", {'text': FRASE, 'model_id': MODELO, 'language_code': 'pt'}, binario=True)); item['arquivo'] = arq; print('   ok', arq, flush=True)
                except Exception as e:  # noqa: BLE001
                    item['erro'] = str(e)[:200]; print('   FALHOU', v['nome'], e, flush=True)
            g['vozes'].append(item)
        ex['grupos'].append(g)
    json.dump(ex, open(ex_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Gerado de verdade.' if CONFIRMAR else 'NADA FOI GERADO (so conferencia).'); sys.exit(0)

# ---------- MODO=mais: mais 20 vozes para escolher (10 homens, 10 mulheres), diferentes das que ja estao na pagina, variando idade, timbre e energia
if os.environ.get('MODO') == 'mais':
    ja = {v['id'] for v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'vozes.json'), encoding='utf-8'))['vozes']}
    ex_old = os.path.join(SAIDA, 'amostras', 'extras.json')
    if os.path.exists(ex_old):
        ja |= {v['id'] for g in json.load(open(ex_old, encoding='utf-8'))['grupos'] for v in g['vozes']}
    TIMBRE = {'grave': ('deep', 'grave', 'low-pitched', 'baritone', 'bass'), 'rouco': ('raspy', 'rouc', 'husky', 'gravel'), 'suave': ('soft', 'suave', 'gentle', 'calm', 'smooth', 'velvet'), 'agudo': ('high-pitched', 'agud', 'bright', 'light voice'), 'energico': ('energetic', 'energ', 'upbeat', 'lively', 'vibrant', 'enthusias')}
    def timbre(v):
        t = (v['descr'] + ' ' + v['nome']).lower()
        return next((k for k, ps in TIMBRE.items() if any(p in t for p in ps)), 'neutro')
    def idade(v):
        return v['idade'].replace('-', '_') or 'sem idade'
    def pega(sexo, n=10):
        cands = sorted([v for v in bib if v['sexo'] == sexo and v['id'] not in ja], key=lambda v: (-('convers' in v['uso'] or 'social' in v['uso'] or 'character' in v['uso']), -v['popular']))
        fora, nomes = [], set()
        # primeiro uma de cada combinacao idade x timbre que existir, depois completa com as mais usadas
        for alvo_i in ('young', 'middle_aged', 'old'):
            for alvo_t in ('grave', 'rouco', 'suave', 'agudo', 'energico', 'neutro'):
                v = next((v for v in cands if idade(v) == alvo_i and timbre(v) == alvo_t and v['nome'] not in nomes), None)
                if v and len(fora) < n and sum(1 for x in fora if idade(x) == alvo_i) < (4 if alvo_i != 'old' else 2):
                    fora.append(v); nomes.add(v['nome'])
        for v in cands:
            if len(fora) < n and v['nome'] not in nomes:
                fora.append(v); nomes.add(v['nome'])
        return fora
    sel = {'male': pega('male'), 'female': pega('female')}
    total = len(FRASE) * sum(len(x) for x in sel.values())
    print(f"TOTAL DE CARACTERES das 20 amostras: {total}. Livres: {livres}.")
    out = {'frase': FRASE, 'modelo': MODELO, 'vozes': []}
    for sexo, vs in sel.items():
        for i, v in enumerate(vs):
            item = {'nome': v['nome'], 'sexo': sexo, 'idade': v['idade'], 'sotaque': v['sotaque'], 'timbre': timbre(v), 'id': v['id'], 'descr': v['descr'], 'arquivo': None}
            print(f"  {sexo} | {v['nome']} | {v['idade']} | {timbre(v)} | {v['sotaque'] or 'brasileiro'}")
            if CONFIRMAR and total <= livres:
                arq = f"amostras/mais_{sexo[0]}{i + 1}.mp3"
                try:
                    open(os.path.join(SAIDA, arq), 'wb').write(req(f"/v1/text-to-speech/{v['id']}?output_format=mp3_44100_96", {'text': FRASE, 'model_id': MODELO, 'language_code': 'pt'}, binario=True)); item['arquivo'] = arq
                except Exception as e:  # noqa: BLE001
                    item['erro'] = str(e)[:200]; print('   FALHOU', v['nome'], e, flush=True)
                time.sleep(.4)
            out['vozes'].append(item)
    os.makedirs(os.path.join(SAIDA, 'amostras'), exist_ok=True)
    json.dump(out, open(os.path.join(SAIDA, 'amostras', 'mais.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    try:
        s2 = req('/v1/user').get('subscription', {}); print('Creditos livres depois:', int(s2.get('character_limit', 0)) - int(s2.get('character_count', 0)))
    except Exception:  # noqa: BLE001
        pass
    print(f"Geradas: {sum(1 for x in out['vozes'] if x['arquivo'])} de {len(out['vozes'])}." if CONFIRMAR else 'NADA FOI GERADO (so conferencia).'); sys.exit(0)

amostra = {'male': escolher('male'), 'female': escolher('female')}
for sexo, vs in amostra.items():
    for v in vs:
        print(f"  escolhida | {sexo} | {v['nome']} | {v['idade']} | {v['sotaque'] or 'brasileiro'} | {v['origem']} | {v.get('descr', '')[:90]}")

os.makedirs(os.path.join(SAIDA, 'amostras'), exist_ok=True)
man = {'modelo': MODELO, 'frase': FRASE, 'gerado': CONFIRMAR, 'creditos_livres': livres, 'vozes': [], 'dialogos': [],
       'candidatas': [{k: v[k] for k in ('nome', 'sexo', 'idade', 'sotaque', 'previa', 'descr', 'id')} for v in sorted(bib, key=lambda v: -v['popular'])[:60]]}
total = len(FRASE) * sum(len(v) for v in amostra.values()) + sum(len(t) for d in DIALOGOS for _, t in d['falas'])
print(f"TOTAL DE CARACTERES das amostras: {total}. Livres: {livres}.")
if CONFIRMAR and total > livres:
    print('NAO HA CREDITO para as amostras.'); CONFIRMAR = False

for sexo, vs in amostra.items():
    for i, v in enumerate(vs):
        item = {'nome': v['nome'], 'sexo': sexo, 'idade': v['idade'], 'sotaque': v['sotaque'], 'origem': v['origem'], 'id': v['id'], 'previa': v.get('previa'), 'arquivo': None}
        if CONFIRMAR:
            nome = f"amostras/voz_{sexo[0]}{i + 1}.mp3"
            try:
                open(os.path.join(SAIDA, nome), 'wb').write(req(f"/v1/text-to-speech/{v['id']}?output_format=mp3_44100_96", {'text': FRASE, 'model_id': MODELO, 'language_code': 'pt'}, binario=True))
                item['arquivo'] = nome; print('  ok', nome, v['nome'], flush=True)
            except Exception as e:  # noqa: BLE001
                item['erro'] = str(e)[:200]; print('  FALHOU', v['nome'], v['origem'], e, flush=True)
            time.sleep(.5)
        man['vozes'].append(item)

ok = {s: [x for x in man['vozes'] if x['sexo'] == s and x['arquivo']] for s in ('male', 'female')}
for d in DIALOGOS:
    item = {'id': d['id'], 'titulo': d['titulo'], 'texto': [[q, t] for q, t in d['falas']], 'arquivo': None, 'vozes': []}
    if CONFIRMAR:
        pool = {'m': ok['male'], 'f': ok['female']}
        try:
            vz = [pool[s][k % len(pool[s])] for k, s in enumerate(d['quem'])]
            if vz[0]['id'] == vz[1]['id']:
                raise RuntimeError('so ha uma voz que funcionou para este dialogo')
            item['vozes'] = [x['nome'] for x in vz]
            corpo = {'inputs': [{'text': t, 'voice_id': vz[q]['id']} for q, t in d['falas']], 'model_id': MODELO if ('v3' in MODELO or 'v4' in MODELO) else 'eleven_v3', 'language_code': 'pt'}
            nome = f"amostras/dialogo_{d['id']}.mp3"
            try:  # com tempos: cada trecho diz de qual voz e, para o jogo tocar a fala saindo da pessoa certa
                r = req('/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_96', corpo)
                open(os.path.join(SAIDA, nome), 'wb').write(base64.b64decode(r['audio_base64'])); item['trechos'] = r.get('voice_segments')
            except Exception as e1:  # noqa: BLE001
                print('  sem tempos:', e1)
                open(os.path.join(SAIDA, nome), 'wb').write(req('/v1/text-to-dialogue?output_format=mp3_44100_96', corpo, binario=True))
            item['arquivo'] = nome; print('  ok', nome, item['vozes'], flush=True)
        except Exception as e:  # noqa: BLE001
            item['erro'] = str(e)[:240]; print('  FALHOU dialogo', d['id'], e, flush=True)
    man['dialogos'].append(item)

json.dump(man, open(os.path.join(SAIDA, 'amostras', 'amostras.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
try:
    s = req('/v1/user').get('subscription', {})
    print('Creditos livres depois:', int(s.get('character_limit', 0)) - int(s.get('character_count', 0)))
except Exception:  # noqa: BLE001
    pass
print('Gerado de verdade.' if CONFIRMAR else 'NADA FOI GERADO (so conferencia). Para gravar as amostras, rode com confirmar = sim.')
