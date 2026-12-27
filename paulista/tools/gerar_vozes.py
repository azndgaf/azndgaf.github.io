#!/usr/bin/env python3
"""Gera as falas de paulista/data/falas.json no ElevenLabs e grava em Opus em paulista/assets/voz/.
Sem CONFIRMAR=sim so lista as vozes escolhidas e o total de caracteres (nao gasta credito).
Cada fala guarda o hash do texto + voz: o que ja foi gerado nunca e gerado de novo."""
import hashlib, json, os, subprocess, sys, time, urllib.error, urllib.request

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SAIDA = os.environ.get('SAIDA') or os.path.join(RAIZ, 'assets', 'voz')   # no repositorio do escritorio: SAIDA=paulista-vozes
API = 'https://api.elevenlabs.io'
CHAVE = os.environ.get('ELEVENLABS_API_KEY', '')
MODELO = 'eleven_multilingual_v2'
CONFIRMAR = os.environ.get('CONFIRMAR', '').lower() == 'sim'
LIMITE = int(os.environ.get('LIMITE_CARACTERES', '60000'))
MAX_FALAS = int(os.environ.get('MAX_FALAS', '0') or 0)   # 3 = so as tres primeiras falas (teste da chave); 0 = todas

if not CHAVE:
    print('Falta o segredo ELEVENLABS_API_KEY (Settings > Secrets and variables > Actions).')
    sys.exit(1)


def req(caminho, corpo=None, binario=False):
    r = urllib.request.Request(API + caminho, data=json.dumps(corpo).encode() if corpo is not None else None,
                               headers={'xi-api-key': CHAVE, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg' if binario else 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=180) as f:
            d = f.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"ElevenLabs respondeu {e.code}: {e.read().decode('utf-8', 'replace')[:300]}") from None
    return d if binario else json.loads(d.decode('utf-8'))


def creditos():
    s = req('/v1/user').get('subscription', {})
    return s.get('tier', '?'), int(s.get('character_limit', 0)) - int(s.get('character_count', 0)), s.get('next_character_count_reset_unix')


dados = json.load(open(os.path.join(RAIZ, 'data', 'falas.json'), encoding='utf-8'))
os.makedirs(SAIDA, exist_ok=True)
man_path = os.path.join(SAIDA, 'manifest.json')
man = json.load(open(man_path, encoding='utf-8')) if os.path.exists(man_path) else {'modelo': MODELO, 'vozes': [], 'arquivos': {}}

try:
    plano, livres, zera = creditos()
    print(f"CHAVE OK. Plano: {plano}. Creditos livres: {livres} caracteres." + (f" Zeram em {time.strftime('%d/%m/%Y', time.gmtime(zera))}." if zera else ''))
except Exception as e:  # noqa: BLE001
    print('A CHAVE NAO FUNCIONOU (vencida, apagada ou sem permissao de leitura da conta):', e)
    sys.exit(1)

# ---------- vozes da conta: pelo menos 6 masculinas e 6 femininas, de preferencia marcadas como portugues do Brasil
vozes = req('/v1/voices').get('voices', [])


def nota(v):
    rot = {k: str(x).lower() for k, x in (v.get('labels') or {}).items()}
    txt = ' '.join(rot.values()) + ' ' + ' '.join(str(l.get('language', '')) + ' ' + str(l.get('accent', '')) for l in (v.get('verified_languages') or []))
    return (2 if ('brazil' in txt or 'pt-br' in txt) else 1 if ('portug' in txt or ' pt' in ' ' + txt) else 0), rot.get('gender', ''), rot.get('age', '')


escolha = {'male': [], 'female': []}
for v in sorted(vozes, key=lambda v: -nota(v)[0]):
    n, sexo, idade = nota(v)
    if sexo in escolha and len(escolha[sexo]) < 6:
        escolha[sexo].append({'id': v['voice_id'], 'nome': v.get('name'), 'sexo': sexo, 'idade': idade, 'pt': n})
print('Vozes na conta:', len(vozes))
for sexo in escolha:
    print(f"  {sexo}: " + ', '.join(f"{v['nome']} ({v['idade'] or 'idade ?'}, pt={v['pt']})" for v in escolha[sexo]))
    if len(escolha[sexo]) < 6:
        print(f"  AVISO: so ha {len(escolha[sexo])} vozes '{sexo}' na conta. Adicione vozes em portugues do Brasil pela biblioteca do ElevenLabs e rode de novo.")
todas = escolha['male'] + escolha['female']
if not todas:
    print('Nenhuma voz com sexo marcado na conta.')
    sys.exit(1)

# ---------- lista do que falta gerar
tarefas = []
k = 0
for f in (dados['falas'][:MAX_FALAS] if MAX_FALAS else dados['falas']):
    partes = f.get('partes') or [{'quem': '', 'texto': f['texto']}]
    for variante in range(int(dados.get('vozes_por_fala', 2))):
        dupla = {}
        for i, p in enumerate(partes):
            # numa dupla, cada pessoa (A, B) fica com uma voz, diferente da outra
            if p['quem'] not in dupla:
                dupla[p['quem']] = todas[(k + len(dupla) * 5) % len(todas)]
                k += 1
            voz = dupla[p['quem']]
            texto = p['texto'].replace('...', ' <break time="1.0s" /> ') if f['tipo'] == 'telefone' else p['texto']
            h = hashlib.sha1((voz['id'] + '|' + MODELO + '|' + texto).encode()).hexdigest()[:16]
            nome = f"{f['id']}_{variante}_{i}.opus"
            ja = man['arquivos'].get(nome)
            if ja and ja.get('hash') == h and os.path.exists(os.path.join(SAIDA, nome)):
                continue
            tarefas.append({'arquivo': nome, 'fala': f['id'], 'tipo': f['tipo'], 'contexto': f.get('contexto', []), 'quem': p['quem'], 'voz': voz, 'texto': texto, 'hash': h})

total = sum(len(t['texto']) for t in tarefas)
print(f"Falas no arquivo: {len(dados['falas'])}" + (f' (teste: so as {MAX_FALAS} primeiras)' if MAX_FALAS else '') + f". Arquivos a gerar: {len(tarefas)}. TOTAL DE CARACTERES (creditos): {total}. Livres na conta: {livres}.")
if total > livres:
    print('NAO HA CREDITO SUFICIENTE na conta para esta rodada.')
    sys.exit(1)
if not CONFIRMAR:
    print('Nada foi gerado. Para gerar, rode o workflow de novo com confirmar = sim.')
    sys.exit(0)
if total > LIMITE:
    print(f'O total passa do limite de seguranca ({LIMITE}). Aumente o campo limite ao rodar, se for isso mesmo.')
    sys.exit(1)

for t in tarefas:
    try:
        mp3 = req(f"/v1/text-to-speech/{t['voz']['id']}?output_format=mp3_44100_96", {'text': t['texto'], 'model_id': MODELO, 'voice_settings': {'stability': 0.45, 'similarity_boost': 0.75, 'style': 0.25}}, binario=True)
    except Exception as e:  # noqa: BLE001
        print('  falhou', t['arquivo'], e, flush=True)
        continue
    tmp = os.path.join(SAIDA, '_tmp.mp3')
    open(tmp, 'wb').write(mp3)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ac', '1', '-c:a', 'libopus', '-b:a', '32k', os.path.join(SAIDA, t['arquivo'])], check=True)
    os.remove(tmp)
    man['arquivos'][t['arquivo']] = {'fala': t['fala'], 'tipo': t['tipo'], 'contexto': t['contexto'], 'quem': t['quem'], 'voz': t['voz']['nome'], 'sexo': t['voz']['sexo'], 'hash': t['hash']}
    print('  ok', t['arquivo'], t['voz']['nome'], flush=True)
    time.sleep(0.4)
man['vozes'] = todas
json.dump(man, open(man_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Gerados nesta rodada:', sum(1 for t in tarefas if t['arquivo'] in man['arquivos']), 'de', len(tarefas))
try:
    print('Creditos livres depois:', creditos()[1])
except Exception:  # noqa: BLE001
    pass
