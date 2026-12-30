# A casca do rolo: relevo fininho de tinta que se repete a cada 32 cm (0,31 mm por ponto). Uma textura só, para toda parede pintada da casa. python3 casca_do_rolo.py
import numpy as np; from PIL import Image
import os; P_ = os.environ.get('CASA_DIR', '/tmp/p/'); n = 1024; T_ = .32; r = np.random.default_rng(17); f = np.fft.fftfreq(n, T_ / n); FX, FY = np.meshgrid(f, f); F = np.hypot(FX, FY)
def banda(c, w, ex=1., s=None): w_ = np.fft.fft2(r.normal(size=(n, n))); k = np.exp(-((np.log(np.hypot(FX, FY * ex) + 1e-6) - np.log(c)) / w) ** 2); a = np.fft.ifft2(w_ * k).real; return a / a.std()
def lim(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
g = banda(330, .42, 1.35); casca = lim(-.35, 1.7, g) ** 1.15      # o rolo puxa a tinta: gomos de 3 mm, mais compridos na vertical
fio = lim(1.1, 2.4, banda(210, .30, 3.2)); areia = lim(2.0, 3.0, banda(900, .35)); largo = banda(38, .5); poro = lim(2.1, 2.9, banda(620, .3)); h = casca * (.80 + .16 * largo) + .35 * fio + .55 * areia - .45 * poro * (1 - casca) + .10 * largo      # em décimos de milímetro
mm = h * .115; e = T_ / n * 1000; dx = (np.roll(mm, -1, 1) - np.roll(mm, 1, 1)) / (2 * e); dy = (np.roll(mm, -1, 0) - np.roll(mm, 1, 0)) / (2 * e); N = np.stack([-dx, dy, np.ones_like(dx)], -1); N /= np.linalg.norm(N, axis=2, keepdims=True); im = lambda a, m: Image.fromarray(np.clip(a * 255 + .5, 0, 255).astype(np.uint8)).save(P_ + m, quality=93)
im(N * .5 + .5, 'T_pm_rolo_normal.jpg'); hh = (h - np.percentile(h, .1)) / (np.percentile(h, 99.9) - np.percentile(h, .1)); im(np.stack([hh, .5 + .16 * (1 - casca) - .10 * fio + .05 * largo, .5 + 0 * h], -1), 'T_pm_rolo_mascara.jpg'); print('altura de ponta a ponta', round(float((np.percentile(h, 99.9) - np.percentile(h, .1)) * .115), 3), 'mm')
