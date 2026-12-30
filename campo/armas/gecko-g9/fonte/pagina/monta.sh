#!/bin/sh
# Monta ver.html. WEB é uma pasta com: npm i three esbuild @fontsource/chakra-petch
WEB=${WEB:-/home/claude/obra/web}; D=$(cd "$(dirname "$0")" && pwd); cd "$D"
NODE_PATH=$WEB/node_modules $WEB/node_modules/.bin/esbuild app.js --bundle --minify --target=es2020 --format=iife --outfile=../../ver/app.js --log-level=warning
python3 - "$WEB" <<'P'
import sys, base64, io, os; sys.path.insert(0, '..'); import arte, numpy as np; from PIL import Image
g = np.asarray(arte.gato(900, 1.1), np.float32); g = g / g.max(); a = Image.fromarray((g * 255).astype('uint8')).resize((176, 176), Image.LANCZOS); im = Image.new('RGBA', a.size, (23, 25, 27, 0)); im.putalpha(a); b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
f = open(sys.argv[1] + '/node_modules/@fontsource/chakra-petch/files/chakra-petch-latin-600-normal.woff2', 'rb').read(); h = open('ver.base.html').read().replace('%FONTE%', base64.b64encode(f).decode()).replace('%GATO%', base64.b64encode(b.getvalue()).decode()); open('../../ver.html', 'w').write(h)
P
