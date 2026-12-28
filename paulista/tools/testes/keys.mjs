import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8769);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 900, height: 506 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ERR_FAILED')) console.log('[error]', t.slice(0, 500)); });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8769')) return route.continue(); return route.abort(); });
const T = async (label) => console.log(label, '|', await page.evaluate(() => [document.getElementById('place').innerText.replace(/\n/g, ' / '), document.getElementById('wx-t').textContent, document.getElementById('stats').textContent, document.getElementById('toast').textContent].join(' | ')));
await page.goto('http://localhost:8769/index.html?entrar=1&mouse=livre&debug=1&x=-88&z=-15.5&yaw=28.6&pitch=3&modo=seca&q=med&res=100');
await page.waitForTimeout(6000); await T('url');
console.log((await page.innerText('#dbg')).split('\n').slice(0, 8).join('\n'));
await page.keyboard.down('ArrowLeft'); await page.waitForTimeout(1500); await page.keyboard.up('ArrowLeft'); await page.waitForTimeout(600);
console.log('yaw depois da seta:', await page.evaluate(() => document.getElementById('dbg').textContent.match(/yaw [-\d.]+/)[0]));
await page.keyboard.press('KeyL'); await page.waitForTimeout(1500); await T('L');
await page.keyboard.press('KeyP'); await page.keyboard.press('KeyP'); await page.waitForTimeout(800); await T('P P');
await page.keyboard.press('KeyC'); await page.waitForTimeout(1200); await T('C');
await page.click('#modes [data-m="noite"]'); await page.waitForTimeout(1500); await T('clique Noite');
await page.keyboard.press('Digit9'); await page.waitForTimeout(600); await T('9'); await page.keyboard.press('KeyT'); await page.waitForTimeout(600); await T('T');
await page.keyboard.press('Digit4'); await page.keyboard.press('KeyU'); await page.waitForTimeout(500); console.log('url:', page.url().split('8769')[1]);
await page.screenshot({ path: 'out/keys1.png' });
if (process.argv[2] === 'diag'){ await page.keyboard.press('Shift+KeyB'); await page.waitForFunction(() => window.__diag, null, { timeout: 260000 }); console.log(await page.innerText('#bench')); }
if (process.argv[2] === 'bench'){ await page.keyboard.press('KeyB'); await page.waitForFunction(() => window.__bench, null, { timeout: 200000 }); console.log(await page.innerText('#bench')); await page.screenshot({ path: 'out/bench.png' }); }
await browser.close(); srv.close();
