#!/usr/bin/env python3
"""Mede as previas publicas das vozes candidatas, sem chave e sem gastar credito: lingua, altura, brilho, fundo e a impressao da voz (Resemblyzer), para nao escolher duas parecidas."""
import json, os, subprocess, sys, urllib.request
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import medida as M
import timbre_base as T
from faster_whisper import WhisperModel
w = WhisperModel('small', device='cpu', compute_type='int8'); R = {}
for c in json.load(open(os.path.join(AQUI, 'filas', 'candidatas.json'), encoding='utf-8')):
    if c['id'] in R: continue
    try:
        with urllib.request.urlopen(urllib.request.Request(c['previa'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as f: open('/tmp/p.mp3', 'wb').write(f.read())
        x = M.abre('/tmp/p.mp3')[:M.SR * 40]; y = M.abre('/tmp/p.mp3', 16000)[:16000 * 40]; seg, inf = w.transcribe(y, beam_size=2); m = M.mede(x)
        R[c['id']] = {'nome': c['nome'], 'para': c['para'], 'fala': inf.language, 'ouvido': ' '.join(s.text.strip() for s in seg)[:160], 'altura': M.altura(y), 'brilho': m['centro'], 'fundo': m['fundo'], 'agudo': m['agudo'], 'd': m['d'], 'e': [round(float(v), 4) for v in T.impressao(y)]}
    except Exception as e: R[c['id']] = {'nome': c['nome'], 'para': c['para'], 'erro': str(e)[:160]}      # noqa: BLE001
    print(c['para'], c['nome'], {k: v for k, v in R[c['id']].items() if k not in ('e', 'nome', 'para')}, flush=True)
json.dump(R, open(os.path.join(AQUI, 'previas.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
