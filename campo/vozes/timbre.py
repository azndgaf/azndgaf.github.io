#!/usr/bin/env python3
"""Mapa de timbre: quanto uma voz se parece com a outra. Usa o Resemblyzer (Apache 2.0), que reconhece quem fala, mais altura e brilho.
uso: timbre.py lista.json raiz saida.json     lista: [{arq, caminho, voz, nome}]"""
import collections, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import medida as M
import torch
from resemblyzer import VoiceEncoder, preprocess_wav
L = json.load(open(sys.argv[1], encoding='utf-8')); G = collections.defaultdict(list)
for t in L: G[t['voz']].append(t)
_l = torch.load; torch.load = lambda *a, **k: _l(*a, **{**k, 'weights_only': False})      # so o arquivo de pesos que vem dentro do pacote, em formato antigo
enc = VoiceEncoder('cpu', verbose=False); torch.load = _l; E = {}; R = {}; T = {}
for v, ts in G.items():
    ts = sorted(ts, key=lambda t: -len(t['texto']))[:24]; X = [M.abre(os.path.join(sys.argv[2], t['caminho']), 16000) for t in ts]; meia = len(X) // 2
    f = [a[0] for a in map(M.altura, X) if a]; e = lambda xs: enc.embed_utterance(preprocess_wav(np.concatenate(xs), 16000)); E[v] = e(X)
    S = np.abs(np.fft.rfft(np.concatenate(X))) ** 2; fr = np.fft.rfftfreq(sum(map(len, X)), 1 / 16000)
    R[v] = {'nome': ts[0]['nome'], 'altura': round(float(np.median(f))), 'brilho': round(float((fr * S).sum() / S.sum())), 'consigo': round(float(e(X[:meia]) @ e(X[meia:])), 3) if meia > 2 else None}
vs = list(E)
for a in vs:
    p = sorted(((float(E[a] @ E[b]), R[b]['nome']) for b in vs if b != a), reverse=True)[:3]; R[a]['parecidas'] = [[n, round(s, 3)] for s, n in p]
json.dump(R, open(sys.argv[3], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); np.savez(sys.argv[3].replace('.json', '.npz'), ids=np.array(vs), e=np.array([E[v] for v in vs]))
for v in sorted(R, key=lambda v: R[v]['altura']): print(R[v]['altura'], R[v]['brilho'], R[v]['consigo'], R[v]['nome'][:26], R[v]['parecidas'][:2])
