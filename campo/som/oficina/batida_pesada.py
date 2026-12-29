#!/usr/bin/env python3
"""Batida de carro refeita (Victor, 29/12: "parece que o carro e de porcelana"). Causa medida: vinha de lata de lixo, balde e grade, com menos de 15% da energia abaixo de 120 Hz e agudo demais.
Regra: carro pesa uma tonelada. Primeiro o soco grave, depois a chapa que amassa e NAO tine (tinta, massa e forro abafam), por ultimo o caco e a peca solta, baixos e atrasados. So gravacao CC0 que ja estava em fonte/."""
import os, subprocess, sys, numpy as np
from scipy.signal import butter, sosfilt, resample
A = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(A, '../fonte/'); S = 48000
def le(n): return np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', n if '/' in n else F + n + '.flac', '-ac', '1', '-ar', str(S), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float)
def filtro(y, lo=None, hi=None):
    if lo: y = sosfilt(butter(2, lo, 'high', fs=S, output='sos'), y)
    if hi: y = sosfilt(butter(2, hi, 'low', fs=S, output='sos'), y)
    return y
def golpes(y, n=6, gap=.35):   # comeco dos golpes mais fortes
    h = 480; e = np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]); d = np.maximum(0, e[1:] - e[:-1]); o = []
    for i in np.argsort(-d):
        if all(abs(i - j) * h > gap * S for j in o): o.append(i)
        if len(o) == n: break
    return [max(0, (i) * h - 200) / S for i in sorted(o, key=lambda i: -d[i])]
def pega(y, t, dur, passo=1., cai=None, lo=None, hi=None):   # trecho tocado mais devagar (peso maior), com queda propria
    k = y[int(t * S):int((t + dur * passo) * S)]; k = resample(k, int(len(k) / passo)) if passo != 1 else k.copy(); k = filtro(k, lo, hi); k /= max(1e-6, abs(k).max()); x = np.arange(len(k)) / S
    if cai: k *= np.exp(-x / cai)
    f = min(len(k), int(.04 * S)); k[-f:] *= np.linspace(1, 0, f); return k
def junta(*c):
    y = np.zeros(int(max(t + len(k) / S for t, _, k in c) * S) + 10)
    for t, g, k in c: i = int(t * S); y[i:i + len(k)] += k * 10 ** (g / 20)
    return y
clank, crash, cvidro, sucata, conc = map(le, ('fs151624', 'fs237375', 'fs592388', 'fs587443', 'fs755522')); grade = [le(n) for n in ('2358', '2359', '2360')]; chapa = [le(n) for n in ('1774', '1776', '1778')]; porta = [le(os.path.join(A, f'../arquivos/carro/porta-bate-antiga-{i}.flac')) for i in (1, 2, 4)]
g = {k: golpes(v) for k, v in dict(crash=crash, cvidro=cvidro, clank=clank, conc=conc).items()}; gs = golpes(sucata, 14); gp = [golpes(p, 2)[0] for p in porta]; gg = [golpes(p, 2)[0] for p in grade]; gc = [golpes(p, 2)[0] for p in chapa]
def fecha(y, arq, pico=-1.5, agudo=6500):
    y = filtro(y, 28); y = y - .22 * filtro(y, None, 95) + .5 * filtro(y, 160, 1500); a = filtro(y, 4200); y = y - .35 * a; y = filtro(y, None, agudo) * .85 + y * .15
    y /= abs(y).max(); y = np.tanh(y * 1.9) / np.tanh(1.9); y /= abs(y).max(); y *= 10 ** (pico / 20); f = int(.15 * S); y[-f:] *= np.linspace(1, 0, f) ** 2
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ar', str(S), '-ac', '1', '-i', '-', '-sample_fmt', 's16', os.path.join(A, '../arquivos/batida', arq + '.flac')], input=y.astype('f4').tobytes(), check=True)
    P = abs(np.fft.rfft(y)) ** 2; q = np.fft.rfftfreq(len(y), 1 / S); b = lambda a, c: 100 * P[(q >= a) & (q < c)].sum() / P.sum(); print(f'{arq:18s} {len(y)/S:4.2f}s  <120 {b(20,120):3.0f}%  120-400 {b(120,400):3.0f}%  400-2k {b(400,2000):3.0f}%  >2k {b(2000,24000):3.0f}%')
def soco(i, fundo, c): return pega(porta[i], gp[i], .5, fundo, c, None, 260)                       # porta de caminhao e carro, bem mais lenta: o corpo do carro
def corpo(i, c): return pega(clank, g['clank'][i % len(g['clank'])], .5, .62, c, None, 900)
def lata(i, p, c, hi=2600): return pega(chapa[i], gc[i], .7, p, c, 90, hi)                          # chapa grande e abafada
def amassa(i, d, p, hi=4200): return pega(crash, g['crash'][i % len(g['crash'])], d, p, d * .55, 60, hi)
for i in range(3):
    v = 1 + .05 * (i - 1)
    fecha(junta((0, 0, soco(i, .62 * v, .09)), (.004, -5, corpo(i, .10)), (.006, -11, lata(i, .55 * v, .06, 1500))), f'batida-1-{i+1}', -4)
    fecha(junta((0, -3, soco(i, .52 * v, .13)), (.003, -3, corpo(i + 1, .16)), (.008, -7, lata(i, .50 * v, .12, 2000)), (.02, -8, amassa(i, .6, .8 * v, 2600))), f'batida-2-{i+1}', -3)
    fecha(junta((0, -4, soco(i, .46 * v, .18)), (.0, -5, corpo(i, .22)), (.006, 1, amassa(i, 1.3, .72 * v)), (.03, -8, lata(i, .45 * v, .2)), (.34, -17, pega(sucata, gs[i], .9, .8, .4, 150, 3800))), f'batida-3-{i+1}', -2)
    fecha(junta((0, -5, soco(i, .42 * v, .24)), (.0, -5, corpo(i + 1, .28)), (.004, 2, amassa(i, 1.6, .66 * v)), (.05, -6, lata((i + 1) % 3, .42 * v, .26)), (.09, -15, pega(cvidro, g['cvidro'][0], 1.1, .9, .5, 500, 7000)), (.42, -15, pega(sucata, gs[3 + i], 1.3, .75, .6, 130, 3800))), f'batida-4-{i+1}', -1.5, 7500)
    fecha(junta((0, -4, soco(i, .36 * v, .32)), (.0, -4, corpo(i, .36)), (.0, 3, amassa(i, 2.0, .60 * v)), (.12, -3, amassa(i + 1, 1.3, .55 * v, 3000)), (.06, -5, lata((i + 2) % 3, .38 * v, .34)), (.10, -13, pega(cvidro, g['cvidro'][0], 1.5, .85, .7, 450, 7500)), (.55, -13, pega(sucata, gs[6 + i], 1.8, .7, .9, 120, 4000)), (1.3, -19, pega(sucata, gs[9 + i], 1.4, .8, .7, 200, 4000))), f'batida-5-{i+1}', -1, 8000)
    fecha(junta((0, -4, soco(i, .44 * v, .2)), (.0, -5, corpo(i, .2)), (.004, 0, amassa(i, 1.2, .70 * v)), (.02, -6, pega(conc, g['conc'][i % len(g['conc'])], 1.0, .75, .35, 60, 3500)), (.3, -18, pega(sucata, gs[i + 5], .9, .8, .4, 150, 3500))), f'bate-concreto-{i+1}', -2)
    fecha(junta((0, -3, soco(i, .50 * v, .16)), (.0, -4, corpo(i + 2, .2)), (.004, -4, amassa(i, 1.0, .75 * v, 3500)), (.0, -9, pega(grade[i], gg[i], .9, .42, .30, 70, 1400))), f'bate-poste-{i+1}', -2)
    fecha(junta((0, 0, soco(i, .80 * v, .07)), (.003, -7, pega(le('1266'), (golpes(le('1266'), 3) * 3)[i], .35, .7, .05, 120, 1600))), f'bate-plastico-{i+1}', -5)
