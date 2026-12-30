"""Junta as cenas de filme.js num mp4 com som. uso: junta.py pasta_quadros saida.mp4"""
import sys, os, json, base64, subprocess, numpy as np; A = os.path.abspath(os.path.dirname(__file__)); FR, SAI = sys.argv[1:3]; ORDEM = 'giro tiros lento recarga trava peles'.split(); SR = 48000
S = {k: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], input=base64.b64decode(v), capture_output=True, check=True).stdout, np.float32) for k, v in json.loads(open(A + '/../../ver/sons.js').read().split('=', 1)[1]).items()}
D = [json.load(open(f'{FR}/{c}.json')) for c in ORDEM]; tot = sum(d['dur'] for d in D); L = np.zeros(int((tot + 3) * SR), np.float32); t0 = 0
for d in D:
    fim = int((t0 + d['dur']) * SR); cena = np.zeros_like(L)
    for t, n, v, tom, q, k in d['som']:
        if t + q > d['dur']: continue
        r = tom * (max(.32, k ** .4) if k < .9 else 1); x = S[n]; y = np.interp(np.arange(0, len(x), r), np.arange(len(x)), x).astype(np.float32); i = int((t0 + t + q) * SR); y = y[:len(L) - i]; cena[i:i + len(y)] += y * v
    c = int(.12 * SR); cena[fim:fim + c] *= np.linspace(1, 0, c); cena[fim + c:] = 0; L += cena; t0 += d['dur']
r = np.random.default_rng(1); e = r.standard_normal((2, int(.5 * SR))) * np.exp(-np.arange(int(.5 * SR)) / SR / .09) * .012; f = np.fft.rfft(L, len(L) * 2); st = np.stack([L + np.fft.irfft(f * np.fft.rfft(x, len(L) * 2))[:len(L)] for x in e]) # sala pequena
st = np.tanh(st * 1.1)[:, :int(tot * SR)]; st *= .89 / np.abs(st).max(); st.T.astype(np.float32).tofile('/tmp/v9.f32'); open('/tmp/v9.txt', 'w').write(''.join(f"file '{FR}/{c}/{q}'\nduration {1/30:.8f}\n" for c in ORDEM for q in sorted(os.listdir(f'{FR}/{c}'))))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-r', '30', '-f', 'concat', '-safe', '0', '-i', '/tmp/v9.txt', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '/tmp/v9.f32', '-r', '30', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,fade=in:0:8', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAI], check=True); print(tot, 's', os.path.getsize(SAI) // 1024, 'KB')
