#!/usr/bin/env python3
"""Confere sem credito: duracao, volume e o que o Whisper entende da letra. Nao substitui ouvido."""
import difflib, json, pathlib, re, subprocess, unicodedata
from faster_whisper import WhisperModel
A = pathlib.Path(__file__).resolve().parent / 'nossas'; R = A / 'resultado.json'; res = json.loads(R.read_text('utf8')); m = WhisperModel('large-v3', device='cpu', compute_type='int8')
lim = lambda t: re.findall(r'[a-z0-9]+', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
for n, f in res['faixas'].items():
    if 'ouvido' in f: continue
    c = str(A / f'{n}.mp3'); d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', c], capture_output=True, text=True).stdout)
    lu = subprocess.run(['ffmpeg', '-hide_banner', '-i', c, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[-1]
    s, i = m.transcribe(c, language='pt', beam_size=5, condition_on_previous_text=False); s = [[round(x.start, 1), x.text.strip()] for x in s]
    pl = json.loads((A / f'{n}.plano.json').read_text('utf8')); letra = ' '.join(re.sub(r'\[.*?\]|\{.*?\}', ' ', k['text']) for k in pl['chunks']); a, b = lim(letra), lim(' '.join(x[1] for x in s))
    f['ouvido'] = {'segundos': round(d, 1), 'lufs': float(re.search(r'I:\s*(-?[\d.]+)', lu)[1]), 'pico': float(re.search(r'Peak:\s*(-?[\d.]+)', lu)[1]), 'palavras_da_letra': len(a), 'achadas_em_ordem': sum(x.size for x in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()), 'transcricao': s}
    R.write_text(json.dumps(res, ensure_ascii=False, indent=1), 'utf8'); print(n, f['ouvido'])
