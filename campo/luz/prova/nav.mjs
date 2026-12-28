// navegador sem tela + servidor de arquivos, com three e jolt vindos do npm
import http from 'http'; import fs from 'fs'; import path from 'path';
import { createRequire } from 'module';
const pw = createRequire('/opt/npm-tools/node_modules/')('playwright');
const MT = { '.html':'text/html', '.js':'text/javascript', '.mjs':'text/javascript', '.json':'application/json', '.webp':'image/webp', '.jpg':'image/jpeg', '.png':'image/png', '.wasm':'application/wasm' };
export function serve(root, port){ return new Promise((ok) => { const s = http.createServer((q, r) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); let f = p; if (f.endsWith('/')) f += 'index.html';
  fs.readFile(f, (e, b) => { if (e){ r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': MT[path.extname(f)] || 'application/octet-stream', 'access-control-allow-origin': '*' }); r.end(b); }); }).listen(port, () => ok(s)); }); }
export async function abre({ w = 960, h = 540 } = {}){
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-watchdog'] });
  const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  await c.route(/cdn\.jsdelivr\.net\/npm\/([^@/]+)@[^/]+\/(.*)/, (r) => { const m = r.request().url().match(/npm\/([^@/]+)@[^/]+\/([^?]*)/); const f = '/home/claude/trab/node_modules/' + m[1] + '/' + m[2]; fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: MT[path.extname(f)] || 'application/octet-stream', headers: { 'access-control-allow-origin': '*' } }) : r.fulfill({ status: 404, body: '' }); });
  await c.route(/fonts\.g|open-meteo/, (r) => r.abort());
  return { b, c };
}
