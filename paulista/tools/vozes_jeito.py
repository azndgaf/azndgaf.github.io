#!/usr/bin/env python3
"""Falas por jeito (recado EK 4): grava paulista/tools/vozes_jeito.json em SAIDA/jeito/. Chamado por amostras_vozes.py com MODO=jeito. MODO=fila-<nome> grava paulista/tools/filas/<nome>.json (fila do Diretor de Vozes) em SAIDA/<nome>/.
Imprime total de caracteres e credito antes; guarda 5% do plano; sem CONFIRMAR=sim nao gera nada. Nunca adiciona voz a conta. O que ja existe com o mesmo texto e voz nao e gerado de novo."""
import base64, hashlib, json, os, re, subprocess, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); API = 'https://api.elevenlabs.io'; CHAVE = os.environ.get('ELEVENLABS_API_KEY', ''); MODELO = 'eleven_v4'
NOME = os.environ.get('MODO', 'jeito'); NOME = re.sub(r'[^a-z0-9_-]', '', NOME[5:]) if NOME.startswith('fila-') else 'jeito'; FILA = os.path.join(AQUI, 'vozes_jeito.json') if NOME == 'jeito' else os.path.join(AQUI, 'filas', NOME + '.json')
assert NOME, 'fila sem nome'
SAIDA = os.path.join(os.environ.get('SAIDA') or os.path.join(AQUI, '..', 'assets', 'voz'), NOME); CONFIRMAR = os.environ.get('CONFIRMAR', '').lower() == 'sim'
LIMITE = int(os.environ.get('LIMITE_CARACTERES', '60000')); MAX = int(os.environ.get('MAX_FALAS', '0') or 0); FIM = time.time() + 23 * 60
if not CHAVE: print('Falta o segredo ELEVENLABS_API_KEY.'); sys.exit(1)


def req(caminho, corpo=None, binario=False):
    r = urllib.request.Request(API + caminho, data=json.dumps(corpo).encode() if corpo is not None else None, headers={'xi-api-key': CHAVE, 'Content-Type': 'application/json'})
    for n in range(5):
        try:
            with urllib.request.urlopen(r, timeout=180) as f: d = f.read()
            return d if binario else json.loads(d.decode('utf-8'))
        except urllib.error.HTTPError as e:
            m = e.read().decode('utf-8', 'replace')[:260]
            if e.code in (429, 500, 502, 503) and n < 4: time.sleep(3 * (n + 1)); continue
            raise RuntimeError(f'{e.code} {m}') from None


def plano():
    s = req('/v1/user').get('subscription', {}); lim = int(s.get('character_limit', 0)); return lim, lim - int(s.get('character_count', 0)), s.get('next_character_count_reset_unix')


os.makedirs(SAIDA, exist_ok=True); MAN = os.path.join(SAIDA, NOME + '.json'); man = json.load(open(MAN, encoding='utf-8')) if os.path.exists(MAN) else {}
marca = lambda t: hashlib.sha1((MODELO + json.dumps([t['vozes'], t['linhas']], ensure_ascii=False)).encode()).hexdigest()[:12]
uma = lambda t: t if 'vozes' in t else {'arq': os.path.basename(t['arq']), 'vozes': [t['voz']], 'linhas': [[0, t['texto']]]}      # a fila do Vozes pode vir como {arq, voz, texto}
tarefas = [t for t in map(uma, json.load(open(FILA, encoding='utf-8'))) if not (man.get(t['arq'], {}).get('h') == marca(t) and os.path.exists(os.path.join(SAIDA, t['arq'])))]
if MAX: tarefas = [t for t in tarefas if len(t['vozes']) == 1][::max(1, len(tarefas) // MAX)][:MAX] + [t for t in tarefas if len(t['vozes']) > 1][:1]
total = sum(len(x) for t in tarefas for _, x in t['linhas'])
try: lim, cred, vira = plano()
except Exception as e: print('A CHAVE NAO FUNCIONOU:', e); sys.exit(1)
print(f"Arquivos a gerar: {len(tarefas)}. TOTAL DE CARACTERES: {total}. CREDITO QUE RESTA: {cred} de {lim}. Reserva de 5%: {lim // 20}. Virada: {time.strftime('%d/%m/%Y %H:%M UTC', time.gmtime(vira)) if vira else '?'}", flush=True)
if total > cred - lim // 20: print('NAO CABE com a reserva. Nada foi gerado.'); sys.exit(1)
if total > LIMITE: print(f'Passa do limite de seguranca ({LIMITE}). Nada foi gerado.'); sys.exit(1)
if not CONFIRMAR: print('NADA FOI GERADO (so conferencia).'); sys.exit(0)
trava = threading.Lock(); feitos = [0, 0, 0]


def faz(t):
    if time.time() > FIM: feitos[2] += 1; return
    dest = os.path.join(SAIDA, t['arq']); tr = None
    try:
        if len(t['vozes']) == 1: mp3 = req(f"/v1/text-to-speech/{t['vozes'][0]}?output_format=mp3_44100_128", {'text': t['linhas'][0][1], 'model_id': MODELO, 'language_code': 'pt'}, True)
        else:
            r = req('/v1/text-to-dialogue/with-timestamps?output_format=mp3_44100_128', {'inputs': [{'text': x, 'voice_id': t['vozes'][q]} for q, x in t['linhas']], 'model_id': MODELO, 'language_code': 'pt'}); mp3 = base64.b64decode(r['audio_base64'])
            tr = [[s['dialogue_input_index'], round(s['start_time_seconds'], 2), round(s['end_time_seconds'], 2)] for s in (r.get('voice_segments') or []) if s.get('dialogue_input_index') is not None]
        open(dest + '.mp3', 'wb').write(mp3)
        e = subprocess.run(['ffmpeg', '-hide_banner', '-i', dest + '.mp3', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
        I = re.findall(r'I:\s+(-?[\d.]+) LUFS', e); P = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e); D = re.findall(r'Duration: (\d+):(\d+):([\d.]+)', e)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', dest + '.mp3', '-ac', '1', '-c:a', 'libopus', '-b:a', '40k', dest], check=True); os.remove(dest + '.mp3')
        lu = float(I[-1]) if I else -20.; pk = float(P[-1]) if P else -3.; g = min(10 ** ((-20 - max(lu, -45)) / 20), 10 ** ((3 - pk) / 20), 4)      # meta de -20 LUFS (campo/som/DIRECAO.md), pico ate 3 dB acima, que o limitador do jogo segura
        with trava:
            man[t['arq']] = {'h': marca(t), 'g': round(g, 2), 'd': round(int(D[0][0]) * 3600 + int(D[0][1]) * 60 + float(D[0][2]), 2) if D else 0, **({'tr': tr} if tr else {})}; feitos[0] += 1
            if feitos[0] % 40 == 0: print(feitos[0], 'prontos', flush=True); json.dump(man, open(MAN, 'w', encoding='utf-8'), separators=(',', ':'))
    except Exception as e:  # noqa: BLE001
        feitos[1] += 1; print('  FALHOU', t['arq'], str(e)[:200], flush=True)


with ThreadPoolExecutor(3) as ex: list(ex.map(faz, tarefas))
json.dump(man, open(MAN, 'w', encoding='utf-8'), separators=(',', ':'))
print(f'Gerados: {feitos[0]}. Falhas: {feitos[1]}. Ficaram para outra rodada por tempo: {feitos[2]}.')
try: print('CREDITO QUE RESTA DEPOIS:', plano()[1])
except Exception: pass  # noqa: BLE001
