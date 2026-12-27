#!/usr/bin/env python3
"""Lote de vozes dos pedestres: gera as conversas completas e as falas curtas de paulista/data/falas.json
com as vozes aprovadas em paulista/data/vozes.json (ElevenLabs) e grava em Opus, com manifesto.
Sempre imprime o total de caracteres e o credito que resta. Sem CONFIRMAR=sim nao gera nada. Se nao couber, para e diz quanto falta.
Cada arquivo guarda o hash de texto + vozes + modelo: o que ja foi gerado nunca e gerado de novo."""
import base64, hashlib, json, os, subprocess, sys, time, urllib.error, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(AQUI, '..', 'data')
SAIDA = os.environ.get('SAIDA') or os.path.join(AQUI, '..', 'assets', 'voz')
API = 'https://api.elevenlabs.io'
CHAVE = os.environ.get('ELEVENLABS_API_KEY', '')
CONFIRMAR = os.environ.get('CONFIRMAR', '').lower() == 'sim'
LIMITE = int(os.environ.get('LIMITE_CARACTERES', '60000'))
MAX = int(os.environ.get('MAX_FALAS', '0') or 0)   # 0 = tudo; N = so os N primeiros itens de cada tipo (teste)
if not CHAVE:
    print('Falta o segredo ELEVENLABS_API_KEY.'); sys.exit(1)


def req(caminho, corpo=None, binario=False):
    r = urllib.request.Request(API + caminho, data=json.dumps(corpo).encode() if corpo is not None else None, headers={'xi-api-key': CHAVE, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=300) as f:
            d = f.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {e.read().decode('utf-8', 'replace')[:260]}") from None
    return d if binario else json.loads(d.decode('utf-8'))


def livres(mostra=False):
    s = req('/v1/user').get('subscription', {})
    if mostra:   # plano, situacao e ate quando vale o credito (recado CE): so campos da assinatura, nada da chave
        fim = s.get('next_character_count_reset_unix')
        print('ASSINATURA:', {k: s.get(k) for k in ('tier', 'status', 'character_limit', 'character_count', 'billing_period', 'character_refresh_period')},
              '| proxima virada do credito:', time.strftime('%d/%m/%Y %H:%M UTC', time.gmtime(fim)) if fim else 'nao informada')
    return int(s.get('character_limit', 0)) - int(s.get('character_count', 0))


falas = json.load(open(os.path.join(DADOS, 'falas.json'), encoding='utf-8'))
vz = json.load(open(os.path.join(DADOS, 'vozes.json'), encoding='utf-8'))
MODELO = vz.get('modelo', 'eleven_v4')
VOZES = [v for v in vz['vozes'] if str(v.get('estado', 'aprovada')).startswith(('aprovada', 'mantida')) and 'observacao' not in v]   # so o elenco aprovado; pendentes e a narradora infantil ficam de fora
os.makedirs(SAIDA, exist_ok=True)
man_path = os.path.join(SAIDA, 'manifest.json')
man = json.load(open(man_path, encoding='utf-8')) if os.path.exists(man_path) else {'arquivos': {}}
man['modelo'] = MODELO
uso = {v['id']: 0 for v in VOZES}


def escolher(pedidos):
    """Uma voz para cada falante: sexo sempre bate; depois sotaque pedido, idade pedida e a voz menos usada. Nunca repete voz na mesma conversa."""
    fora = []
    for p in pedidos:
        ops = [v for v in VOZES if v['sexo'] == p['sexo'] and v['id'] not in {x['id'] for x in fora}] or [v for v in VOZES if v['id'] not in {x['id'] for x in fora}]
        ops.sort(key=lambda v: (-(bool(p.get('sotaque')) and v['sotaque'] == p['sotaque']), -(v['idade'] == p.get('idade', v['idade'])), uso[v['id']]))
        fora.append(ops[0]); uso[ops[0]['id']] += 1
    return fora


tarefas = []


def tarefa(nome, tipo, contexto, vozes, linhas, extra=None):
    h = hashlib.sha1((MODELO + '|' + '|'.join(v['id'] for v in vozes) + '|' + json.dumps(linhas, ensure_ascii=False)).encode()).hexdigest()[:16]
    ja = man['arquivos'].get(nome)
    if ja and os.path.exists(os.path.join(SAIDA, nome)) and (ja.get('hash') == h or ja.get('texto') == [list(x) for x in linhas]):
        return   # ja gravado com este texto: nao gera de novo, mesmo que o elenco de vozes tenha mudado depois
    tarefas.append({'arquivo': nome, 'tipo': tipo, 'contexto': contexto, 'vozes': vozes, 'linhas': linhas, 'hash': h, **(extra or {})})


conversas = falas.get('conversas', [])[:MAX or None]
for c in conversas:   # conversa completa: uma voz por falante, escolhida pelo personagem
    tarefa(f"conversa_{c['id']}.opus", 'conversa', c.get('contexto', []), escolher(c['quem']), c['falas'], {'titulo': c.get('titulo', ''), 'id': c['id']})
curtas = falas['falas'][:MAX or None]
for k, f in enumerate(curtas):
    if f.get('partes'):   # dupla curta: duas vozes, em duas versoes com sexos trocados
        for var, sexos in enumerate([('m', 'f'), ('f', 'm')]):
            quem = sorted({p['quem'] for p in f['partes']})
            vs = escolher([{'sexo': sexos[i % 2]} for i in range(len(quem))])
            tarefa(f"{f['id']}_{var}.opus", f['tipo'], f.get('contexto', []), vs, [[quem.index(p['quem']), p['texto']] for p in f['partes']], {'id': f['id']})
    else:                 # fala sozinha: uma versao em voz de homem e uma em voz de mulher, para combinar com quem fala no jogo
        for sexo in ('m', 'f'):
            tarefa(f"{f['id']}_{sexo}.opus", f['tipo'], f.get('contexto', []), escolher([{'sexo': f.get('sexo', sexo), 'idade': f.get('idade', 'adulto' if k % 2 else 'jovem')}]), [[0, f['texto']]], {'id': f['id']})

total = sum(len(t) for x in tarefas for _, t in x['linhas'])
try:
    cred = livres(True)
except Exception as e:  # noqa: BLE001
    print('A CHAVE NAO FUNCIONOU:', e); sys.exit(1)
print(f"Conversas: {len(conversas)}. Falas curtas: {len(curtas)}. Arquivos a gerar: {len(tarefas)} (os ja gerados ficam de fora).")
print(f"TOTAL DE CARACTERES DESTA RODADA: {total}. CREDITO QUE RESTA: {cred}.")
print('Uso por voz nesta rodada: ' + ', '.join(f"{v['nome'].split(' - ')[0]}={uso[v['id']]}" for v in VOZES))
if total > cred:
    print(f"NAO CABE: faltam {total - cred} caracteres de credito. Nada foi gerado."); sys.exit(1)
if total > LIMITE:
    print(f"O total passa do limite de seguranca ({LIMITE}). Nada foi gerado; aumente o campo limite se for isso mesmo."); sys.exit(1)
if not CONFIRMAR:
    print('NADA FOI GERADO (so conferencia). Para gerar, rode com confirmar = sim.'); sys.exit(0)


def opus(mp3, destino):
    tmp = destino + '.mp3'
    open(tmp, 'wb').write(mp3)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ac', '1', '-c:a', 'libopus', '-b:a', '40k', destino], check=True)
    os.remove(tmp)


feitos = 0
for t in tarefas:
    destino, trechos = os.path.join(SAIDA, t['arquivo']), None
    try:
        if len(t['vozes']) == 1:
            opus(req(f"/v1/text-to-speech/{t['vozes'][0]['id']}?output_format=mp3_44100_128", {'text': t['linhas'][0][1], 'model_id': MODELO, 'language_code': 'pt'}, binario=True), destino)
        else:
            corpo = {'inputs': [{'text': tx, 'voice_id': t['vozes'][q]['id']} for q, tx in t['linhas']], 'model_id': MODELO, 'language_code': 'pt'}
            r = req('/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128', corpo)
            opus(base64.b64decode(r['audio_base64']), destino)
            trechos = [{'quem': s.get('dialogue_input_index') is not None and t['linhas'][s['dialogue_input_index']][0], 'fala': s.get('dialogue_input_index'), 'ini': round(s['start_time_seconds'], 2), 'fim': round(s['end_time_seconds'], 2)} for s in (r.get('voice_segments') or [])]
    except Exception as e:  # noqa: BLE001
        print('  FALHOU', t['arquivo'], e, flush=True); continue
    man['arquivos'][t['arquivo']] = {'id': t.get('id'), 'tipo': t['tipo'], 'titulo': t.get('titulo'), 'contexto': t['contexto'], 'vozes': [v['nome'] for v in t['vozes']], 'sexos': [v['sexo'] for v in t['vozes']], 'sotaques': [v['sotaque'] for v in t['vozes']],
                                    'texto': t['linhas'], 'trechos': trechos, 'hash': t['hash']}
    feitos += 1; print('  ok', t['arquivo'], [v['nome'].split(' - ')[0] for v in t['vozes']], flush=True)
    json.dump(man, open(man_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    time.sleep(.4)
print(f"Gerados nesta rodada: {feitos} de {len(tarefas)}.")
try:
    print('CREDITO QUE RESTA DEPOIS:', livres())
except Exception:  # noqa: BLE001
    pass
