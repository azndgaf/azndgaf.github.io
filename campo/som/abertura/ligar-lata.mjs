#!/usr/bin/env node
// Liga a lata nova, com os três disparos, na abertura ao vivo (?abertura=nova).   node campo/som/abertura/ligar-lata.mjs PASTA/paulista [--ver]
// Rode depois do campo/marca/ligar-abertura.mjs. Por que existe: a abertura tocava pedaços do fx-abertura por posição (21,42 e 22,4 s), e esse arquivo mudou com o filme novo; a batida saía errada.
// Não grava nada se o texto não for o esperado. Pode rodar de novo.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url'; import { execFileSync } from 'node:child_process';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), P = process.argv[2], VER = process.argv.includes('--ver'), sai = (t) => { console.error(t); process.exit(1); };
if (!P) sai('Uso: node ligar-lata.mjs PASTA/paulista'); const D = path.join(P, 'js/abertura/marca/abertura/cinema'), F = path.join(D, 'som.js'); if (!fs.existsSync(F)) sai('Falta ' + F + '. Rode antes o campo/marca/ligar-abertura.mjs. Nada foi gravado.');
const s = fs.readFileSync(F, 'utf8'), VELHO = /  \{ t: 17\.44, arq: AB, [^}]*\}, \{ t: 23\.10, arq: AB, [^}]*\},\n/, NOVO = "  { t: 17.0, arq: S + 'lata-viva.mp3', vol: 1 }, { t: 23.10, arq: S + 'chuva-asfalto.mp3', dura: 2.1, vol: .22, sobe: .02, desce: .25, chuva: true },\n";
const ja = s.includes('lata-viva.mp3'), n = (s.match(new RegExp(VELHO, 'g')) || []).length; if (!ja && n !== 1) sai(`A linha da lata em js/abertura/marca/abertura/cinema/som.js mudou (achei ${n}). Nada foi gravado.`);
if (VER){ console.log(ja ? 'A lata nova já está ligada.' : 'Tudo no lugar para ligar a lata.'); process.exit(0); }
if (!ja){ const novo = s.replace(VELHO, () => NOVO), T = F + '.novo.mjs'; fs.writeFileSync(T, novo); try { execFileSync(process.execPath, ['--check', T], { stdio: 'pipe' }); } catch (e){ fs.unlinkSync(T); sai('A troca não passou na sintaxe. Nada foi gravado.'); } fs.renameSync(T, F); }
fs.mkdirSync(path.join(D, 'sons'), { recursive: true }); fs.copyFileSync(path.join(AQUI, 'lata-viva.mp3'), path.join(D, 'sons/lata-viva.mp3')); console.log(ja ? 'A lata nova já estava ligada: atualizei o som.' : 'Lata nova ligada na abertura: batida em 17,44, disparos em 18,20, 19,72 e 21,28, guia em 24,43.');
