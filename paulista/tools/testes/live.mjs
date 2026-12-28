import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', fail = process.argv[2] === 'fail';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8767);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
const calls = [];
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('https://api.open-meteo.com/')){ calls.push(u); if (fail) return route.abort();
    return route.fulfill({ contentType: 'application/json', headers: { 'access-control-allow-origin': '*' }, body: JSON.stringify({ latitude: -23.5, longitude: -46.625, timezone: 'America/Sao_Paulo',
      current: { time: '2026-12-27T15:30', interval: 900, temperature_2m: 22.6, relative_humidity_2m: 88, apparent_temperature: 24.1, is_day: 1, precipitation: 0.6, weather_code: 61, cloud_cover: 96, wind_speed_10m: 14.2, wind_direction_10m: 150, wind_gusts_10m: 31 },
      hourly: { time: ['2026-12-27T13:00', '2026-12-27T14:00', '2026-12-27T15:00', '2026-12-27T16:00'], precipitation: [0, 0.4, 1.2, 0.8] } }) }); }
  if (u.startsWith('http://localhost:8767')) return route.continue(); return route.abort(); });
await page.addInitScript(() => { window.__STILL__ = true; const RealDate = Date; const off = new RealDate('2026-12-27T18:31:00Z').getTime() - RealDate.now();
  window.Date = class extends RealDate { constructor(...a){ if (a.length) super(...a); else super(RealDate.now() + off); } static now(){ return RealDate.now() + off; } }; });
await page.goto('http://localhost:8767/index.html');
await page.waitForFunction(() => window.__ready === true, null, { timeout: 150000 });
await page.evaluate(() => { document.getElementById('start').style.display = 'none'; document.body.classList.add('in'); document.querySelector('#modes [data-m="vivo"]').click(); });
await page.waitForTimeout(1500);
await page.evaluate(() => window.__frame(5, [-16, 1.75, -19.5, -2.72, .12]));
console.log(await page.evaluate(() => [document.getElementById('wx').innerText, JSON.stringify(window.__dbg.env.state, (k, v) => typeof v === 'number' ? +v.toFixed(3) : v)].join('\n')));
console.log(calls.join('\n'));
await page.screenshot({ path: path.join(dir, 'out', fail ? 'live_fail.png' : 'live_ok.png') });
await browser.close(); srv.close();
