# folha de contato e vídeo a partir dos quadros
import glob, subprocess, sys; from PIL import Image
D = '../'; Q = '/tmp/w/saco/q/'
for c, ks in (('cai', None), ('encosta', None), ('chute', None), ('carro', None)):
    f = sorted(glob.glob(Q + c + '/*.jpg')); n = 12; f2 = [f[round(k * (len(f) - 1) / (n - 1))] for k in range(n)]; im = Image.new('RGB', (4 * 480, 3 * 270))
    for k, p in enumerate(f2): im.paste(Image.open(p).resize((480, 270), Image.LANCZOS), ((k % 4) * 480, k // 4 * 270))
    im.save(D + f'quadros-{c}.jpg', quality=88)
    with open(Q + c + '.txt', 'w') as t:
        for p in f + [f[-1]] * 10: t.write(f"file '{p}'\nduration {1 / 24}\n")
open(Q + 'tudo.txt', 'w').write(''.join(open(Q + c + '.txt').read() for c in ('cai', 'encosta', 'chute', 'carro')))
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', Q + 'tudo.txt', '-r', '24', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', D + 'saco-simulado.mp4'], check=True)
