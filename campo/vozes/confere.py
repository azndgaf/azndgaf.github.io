#!/usr/bin/env python3
"""Confere cada fala gravada: transcreve com o Whisper aberto (MIT, faster-whisper), compara com o texto pedido e mede o som. Nao usa a chave e nao gasta credito.
uso: confere.py lista.json saida.json [--parte i/n]     lista: [{arq, caminho, voz, texto}]"""
import json, os, re, sys, time, unicodedata
from difflib import SequenceMatcher
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import medida as M
# grafias que o ouvido nao separa: girias e contracoes viram a mesma palavra dos dois lados antes de comparar
IGUAL = {'ce': 'voce', 'oce': 'voce', 'ocê': 'voce', 'ta': 'esta', 'to': 'estou', 'tao': 'estao', 'tava': 'estava', 'tamo': 'estamos', 'tamos': 'estamos', 'teve': 'esteve', 'pra': 'para', 'pro': 'para o', 'pros': 'para os', 'pras': 'para as', 'ne': 'nao e', 'num': 'nao',
         'memo': 'mesmo', 'mermo': 'mesmo', 'ai': 'ai', 'oh': 'o', 'ow': 'o', 'ou': 'o', 'eh': 'e', 'ah': 'a', 'hein': 'em', 'hem': 'em', 'ein': 'em', 'mo': 'mor', 'moh': 'mor', 'orra': 'ora', 'oxi': 'oxe', 'oxente': 'oxente', 'uai': 'uai', 'cinquenta': '50', 'cadê': 'cade'}
NUM = {'zero': '0', 'um': '1', 'uma': '1', 'dois': '2', 'duas': '2', 'tres': '3', 'quatro': '4', 'cinco': '5', 'seis': '6', 'sete': '7', 'oito': '8', 'nove': '9', 'dez': '10', 'onze': '11', 'doze': '12', 'quinze': '15', 'vinte': '20', 'trinta': '30', 'quarenta': '40', 'cem': '100', 'cento': '100', 'mil': '1000'}
semtag = lambda t: re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', ' ', t)).strip()


def normal(t):
    t = unicodedata.normalize('NFD', semtag(t).lower()); t = ''.join(c for c in t if unicodedata.category(c) != 'Mn'); t = re.sub(r'(\d)[.,](\d)', r'\1\2', t)
    return [y for w in re.findall(r'[a-z0-9]+', t) for y in NUM.get(w, IGUAL.get(w, w)).split()]


def som(p):      # escrita pelo som, para "coro" e "corou", "vou" e "vo", "mano" e "manu" nao virarem erro
    s = ''.join(p); s = re.sub(r'(.)\1+', r'\1', s)
    for a, b in (('ch', 'x'), ('lh', 'li'), ('nh', 'ni'), ('qu', 'k'), ('ss', 's'), ('ce', 'se'), ('ci', 'si'), ('c', 'k'), ('ou', 'o'), ('ei', 'e'), ('z', 's'), ('u', 'o'), ('h', ''), ('y', 'i'), ('w', 'o'), ('l', 'o'), ('e', 'i'), ('n', 'm'), ('r', '')): s = s.replace(a, b)
    return re.sub(r'(.)\1+', r'\1', s)


def bate(pedido, ouvido):
    a, b = normal(pedido), normal(ouvido); c = SequenceMatcher(None, som(a), som(b), autojunk=False).ratio() if a and b else 0.
    dif = [[' '.join(a[i:j]), ' '.join(b[k:l])] for op, i, j, k, l in SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op != 'equal']
    return round(c, 3), dif


def julga(t, m):
    ruim = []; n = len(semtag(t['texto'])); vel = n / max(.2, m['d'] - m['antes'] - m['depois'])
    som_so = t.get('ev') == 'reacao'      # grito, tosse, riso: nao tem palavra para conferir
    if som_so: n = 0; ruim += ['falou demais'] if m['d'] > 5 else []
    if n and m['texto'] < .8: ruim.append('texto')
    elif not som_so and any(len(a) > 3 and len(b) > 3 and SequenceMatcher(None, som([a]), som([b])).ratio() < .6 for a, b in m['dif']): ruim.append('palavra trocada')
    tags = [normal(x) for x in re.findall(r'\[([^\]]*)\]', t['texto'])]; ouv = normal(m['ouvido']); ped = normal(t['texto'])
    if any(len(w) > 3 and w in ouv and w not in ped for tg in tags for w in tg): ruim.append('leu a marca')
    if 'c' in m['corta']: ruim.append('corta o começo')
    if 'f' in m['corta']: ruim.append('corta o fim')
    if m['estoura'] > 20: ruim.append('estoura')
    if m['fundo'] > -18 and m['d'] > 1.5: ruim.append('fundo alto')
    if n > 12 and not 5 < vel < 27: ruim.append('ritmo')
    if m['lufs'] < -45: ruim.append('baixo demais')
    return ruim, round(vel, 1)


if __name__ == '__main__':
    from faster_whisper import WhisperModel
    L = json.load(open(sys.argv[1], encoding='utf-8')); sai = sys.argv[2]; i, n = (int(x) for x in sys.argv[4].split('/')) if '--parte' in sys.argv else (0, 1); L = L[i::n]
    w = WhisperModel(os.environ.get('WHISPER', 'large-v3-turbo'), device='cpu', compute_type='int8', cpu_threads=os.cpu_count()); R = {}; t0 = time.time()
    for k, t in enumerate(L):
        try:
            x = M.abre(t['caminho']); m = M.mede(x); y = M.abre(t['caminho'], 16000); m['altura'] = M.altura(y)
            seg, _ = w.transcribe(y, language='pt', beam_size=5, condition_on_previous_text=False, without_timestamps=True, no_speech_threshold=None, log_prob_threshold=None); m['ouvido'] = ' '.join(s.text.strip() for s in seg)
            m['texto'], m['dif'] = bate(t['texto'], m['ouvido']); m['reprova'], m['vel'] = julga(t, m); m['pedido'] = t['texto']; m['voz'] = t['voz']; R[t['arq']] = m
        except Exception as e: R[t['arq']] = {'erro': str(e)[:200], 'reprova': ['não abriu'], 'pedido': t['texto'], 'voz': t['voz']}      # noqa: BLE001
        if k % 25 == 0: print(k, len(L), round(time.time() - t0), 's', flush=True)
    json.dump(R, open(sai, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
