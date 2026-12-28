// Encaixa o som novo no jogo. Um comando; nada muda no jogo sem ?som=novo no endereço.
//   node campo/som/ligar-som.mjs PASTA/paulista          (muda no lugar; --ver só confere)
//   com --padrao o som novo já vem ligado, e ?som=velho volta ao de antes
//   com --base=../som/ não copia os 59 MB: a página lê os arquivos desse endereço. É o que serve para campo/previa
// Os arquivos ficam em PASTA/som, fora de assets/, porque a prévia busca na main tudo o que está em assets/ e não está na lista dela
// Cada troca é por texto. Se a versão nova tiver mudado um trecho, diz qual e NÃO GRAVA NADA. Rodar duas vezes não faz mal.
// Funciona antes ou depois de ligar-rua, ligar-anima e ligar-vozes. Com a rua viva ligada, usa as buzinas, batidas e sirenes dela.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), SIS = path.join(AQUI, '../sistemas'), arg = process.argv.slice(2), P = path.resolve(arg.find((a) => !a.startsWith('--')) || 'paulista'), VER = arg.includes('--ver'), PADRAO = arg.includes('--padrao'), BASE = (arg.find((a) => a.startsWith('--base=')) || '').slice(7).replace(/([^/])$/, '$1/');
const FM = path.join(P, 'js/main.js'), FD = path.join(P, 'js/dirigir.js'), sai = (m) => { console.error('NÃO GRAVEI NADA. ' + m); process.exit(1); };
for (const f of [FM, FD, path.join(P, 'js/som_pneu.js')]) if (!fs.existsSync(f)) sai('Não achei ' + f); let m = fs.readFileSync(FM, 'utf8'), d = fs.readFileSync(FD, 'utf8'); const ja = m.includes('criaSomDoJogo'), v = (m.match(/shared\.js\?v=(\d+)/) || [0, '65'])[1];
const NOVO = "get('som') === 'novo'", SEMPRE = "get('som') !== 'velho'";

const TM = [
  ['variáveis do som', 'soundOn = true, vozes = null; const snd = {};', (t) => t + `\n// som novo (campo/som): módulo e arquivos só descem com a chave ligada. Até ele ficar pronto, ou se falhar, toca o de antes\nlet SOM = null; const SOM_M = !STILL && new URLSearchParams(location.search).${PADRAO ? SEMPRE : NOVO} ? import('./som/jogo.js?v=${v}') : null; if (SOM_M) SOM_M.catch(() => {});\nlet somNovo = false; const quadroSom = () => { somNovo = !!SOM && SOM.quadro({ fly }); };`],
  ['começo do som', 'rua = montaRua(AC, geral); master = rua.entrada;', (t) => t + "\n    if (SOM_M) SOM_M.then((M) => { SOM = window.__som = M.criaSomDoJogo({ AC, destino: geral, voz: saidas().voz, life, dirigir, camera, P, U, situacao, PARK, vendedores, leve: matchMedia('(pointer: coarse)').matches }); }).catch((e) => console.warn('O som novo não abriu; fica o de antes:', e));"],
  ['quadro do som', 'dirigir.audio(AC, master, soundOn, geral, camera.position);', (t) => "if (somNovo){ if (SOM.calando){ dirigir.audio(AC, master, false, geral, camera.position); for (const k of ['rainHi', 'rainMid', 'city', 'tires', 'wind', 'propGain']) snd[k].gain.setTargetAtTime(0, AC.currentTime, .3); } return; }\n  snd.city.gain.setTargetAtTime(.5, AC.currentTime, .3); " + t],
  // updateAudio roda 4 vezes por segundo, junto com o letreiro; motor e passo precisam de todo quadro
  ['quadro do jogo', 'update(dt, t); const c1 = performance.now(); gpuBegin();', (t) => t.replace('update(dt, t);', 'update(dt, t); if (SOM) quadroSom();')],
  ['trovão', 'function thunder(){\n  if (!AC) return;', (t) => t + ' if (SOM && SOM.trovao(U.time.value - boltT)) return;'] ];
const TD = [['fila de batidas (dirigir.js)', 'carregar, maisPerto, get pronto(){ return !!mundo; },', (t) => t + ' get sons(){ return sons; }, get fisSom(){ return meu && meu.fis; },']];

// ---------- confere tudo antes de escrever qualquer coisa
// reprovados no teste cego que o jogo não chama: não viajam. Da ficha vai só o que o som.js lê
const FORA = ['parque-folhas', 'metro-dentro', 'helicoptero-passa'], CAMPOS = ['id', 'arquivo', 'tipo', 'evento', 'motor', 'carga', 'giro', 'forca', 'loop', 'ini', 'fim', 'ganho', 'corte', 'banco', 'etapa'];
const lista = JSON.parse(fs.readFileSync(path.join(AQUI, 'jogo.json'), 'utf8')).filter((a) => !FORA.includes(a.evento || a.id)), FICHA = Buffer.from(JSON.stringify(lista.map((a) => Object.fromEntries(CAMPOS.filter((k) => a[k] !== undefined).map((k) => [k, a[k]]))))), bancos = JSON.parse(fs.readFileSync(path.join(AQUI, 'bancos.json'), 'utf8')), arqs = [...new Set([...lista.map((a) => a.arquivo), ...Object.values(bancos).map((b) => b.arquivo).filter(Boolean)])], SOLTOS = ['jogo.json', 'bancos.json', 'carros-som.json', 'motor-grao.js', 'CREDITOS.md'];
const MOD = [[AQUI, 'som.js'], [AQUI, 'rua-eventos.js'], [path.join(AQUI, 'jogo'), 'jogo.js'], [path.join(AQUI, 'jogo'), 'quebra.js'], [path.join(AQUI, 'jogo'), 'vida.js'], [SIS, 'escuta.js'], [SIS, 'base.js'], [SIS, 'mapa.js']], falta = [];
for (const f of [...arqs, ...SOLTOS]) if (!fs.existsSync(path.join(AQUI, f))) falta.push('arquivo campo/som/' + f); for (const [de, f] of MOD) if (!fs.existsSync(path.join(de, f))) falta.push('módulo ' + f);
const troca = (s, T) => { for (const [nome, de, para] of T){ const n = s.split(de).length - 1; if (n !== 1){ falta.push(`${nome}${n ? ` (aparece ${n} vezes)` : ''}`); continue; } s = s.replace(de, () => para(de)); } return s; };
if (!ja) m = troca(m, TM); else if (PADRAO) m = m.replace(NOVO, SEMPRE); if (!d.includes('get fisSom()')) d = troca(d, TD);
if (falta.length) sai('O jogo ou o pacote mudou nestes pontos: ' + falta.join('; ') + '.\nAvise o Som no mural, com a versão do jogo.');
const mods = MOD.map(([de, f]) => [f, fs.readFileSync(path.join(de, f), 'utf8').replace(/from '(\.\.?\/[a-z0-9_-]+\.js)'/g, `from '$1?v=${v}'`).replace("BASE = 'som/'", () => `BASE = ${JSON.stringify(BASE || 'som/')}`)]), tmp = fs.mkdtempSync(path.join(process.env.TMPDIR || '/tmp', 'ligar-som-'));
try { for (const [f, s] of [['main.js', m], ['dirigir.js', d], ...mods]){ const C = path.join(tmp, f.replace(/\.js$/, '.mjs')); fs.writeFileSync(C, s); try { execFileSync('node', ['--check', C], { stdio: 'pipe' }); } catch (e){ falta.push(f + ': ' + String(e.stderr).slice(0, 300)); } } } finally { fs.rmSync(tmp, { recursive: true, force: true }); }
if (falta.length) sai('Ficaria com erro de sintaxe em ' + falta.join('\n'));
const mb = (l) => (l.reduce((s, f) => s + (f === 'jogo.json' ? FICHA.length : fs.statSync(path.join(AQUI, f)).size), 0) / 1048576).toFixed(1), peso = mb([...arqs, ...SOLTOS]);
if (VER){ console.log(ja ? `O som novo já está ligado${m.includes(SEMPRE) ? ' por padrão' : ''}. Pacote: ${arqs.length} arquivos, ${peso} MB.` : `Tudo no lugar: ${TM.length} trocas em main.js e 1 em dirigir.js. Pacote: ${arqs.length} arquivos, ${peso} MB.`); process.exit(0); }

// ---------- grava
const J = path.join(P, 'js/som'), A = path.join(P, 'som'); fs.mkdirSync(J, { recursive: true }); for (const [f, s] of mods) fs.writeFileSync(path.join(J, f), s);
let copiou = 0; if (!BASE) for (const f of [...arqs, ...SOLTOS]){ const de = path.join(AQUI, f), para = path.join(A, f), b = f === 'jogo.json' ? FICHA : fs.readFileSync(de); if (fs.existsSync(para) && fs.statSync(para).size === b.length && fs.readFileSync(para).equals(b)) continue; fs.mkdirSync(path.dirname(para), { recursive: true }); fs.writeFileSync(para, b); copiou++; }
// tira de som/arquivos o que saiu da lista. Só mexe nessa pasta, que é deste comando
let tirou = 0; const quer = new Set(arqs.map((f) => path.join(A, f))), anda = (p) => { if (fs.existsSync(p)) for (const e of fs.readdirSync(p, { withFileTypes: true })){ const q = path.join(p, e.name); if (e.isDirectory()) anda(q); else if (!quer.has(q)){ fs.unlinkSync(q); tirou++; } } }; if (!BASE) anda(path.join(A, 'arquivos'));
fs.writeFileSync(FD, d); fs.writeFileSync(FM, m);
const FC = path.join(P, 'CREDITOS.md'); if (fs.existsSync(FC)){ const c = fs.readFileSync(FC, 'utf8'); if (!c.includes('som/CREDITOS.md')) fs.writeFileSync(FC, c.replace(/\n*$/, '\n') + '\n**Som novo da rua, dos carros e dos passos:** gravações reais, todas CC0. Autor e página de cada arquivo em `som/CREDITOS.md`.\n'); }
console.log(`${ja ? 'O som novo já estava ligado: atualizei o pacote.' : `Som novo ligado: ${TM.length} trocas em main.js, 1 em dirigir.js e os módulos em js/som/.`} ${BASE ? `Arquivos lidos de ${BASE}, nada copiado.` : `${copiou} arquivos copiados, ${tirou} retirados, ${peso} MB.`} ${m.includes(SEMPRE) ? 'Já vem ligado; ?som=velho volta ao de antes.' : 'Abra com ?som=novo.'}`);
