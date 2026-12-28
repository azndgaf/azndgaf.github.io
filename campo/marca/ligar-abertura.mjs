// Liga a abertura nova, ao vivo dentro do jogo, atrás de ?abertura=nova. Sem isso no endereço nada muda.
//   node campo/marca/ligar-abertura.mjs PASTA/paulista          (depois do ligar-interface; --ver só confere; --padrao liga para toda placa dedicada, e aí ?abertura=velha volta)
// Placa integrada, celular e desenho por processador ficam sempre com o vídeo de hoje. Se um trecho do jogo mudou, diz qual e NÃO GRAVA NADA. Rodar de novo só atualiza a pasta js/abertura/.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const CAMPO = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..'), P = path.resolve(process.argv.slice(2).find((a) => !a.startsWith('--')) || 'paulista'), VER = process.argv.includes('--ver'), PADRAO = process.argv.includes('--padrao'), sai = (m) => { console.error('NÃO GRAVEI NADA. ' + m); process.exit(1); };
const A = {}, le = (f) => { if (!fs.existsSync(path.join(P, f))) sai('Não achei ' + path.join(P, f)); return A[f] ??= fs.readFileSync(path.join(P, f), 'utf8'); }, falta = [], troca = (f, nome, de, para) => { const s = le(f), n = s.split(de).length - 1; if (n !== 1) falta.push(`${nome} (${f}, aparece ${n} vezes)`); else A[f] = s.replace(de, () => para); };
const v = (le('js/main.js').match(/shared\.js\?v=(\d+)/) || [0, '0'])[1], forte = le('js/placa.js').match(/export const FORTE = (\(\(\) => \{[\s\S]*?\}\)\(\));/); if (!forte) sai('O teste de placa (FORTE) mudou em js/placa.js.');
const QUER = `const nova = ${PADRAO ? "q.get('abertura') !== 'velha'" : "q.get('abertura') === 'nova'"};`;
if (!le('index.html').includes('__cinemaPede')){
  troca('index.html', 'começo da abertura', "|| q.get('abertura') === '0') return;", `|| q.get('abertura') === '0') return;
  // abertura ao vivo (campo/marca/abertura): só em placa dedicada; as outras seguem no vídeo
  ${QUER} /*fim da escolha*/ if (nova && ${forte[1]}){ window.__cinemaPede = true; const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = 'js/abertura/marca/abertura/cinema/cinema.css?v=${v}'; document.head.append(l);
    const e = document.createElement('div'); e.id = 'cinema'; e.className = 'carga'; e.style.background = '#000'; e.innerHTML = '<div class="arte"></div><div class="arte"></div><div class="veu"></div><video muted playsinline preload="auto" src="assets/abertura/filme.mp4" aria-hidden="true"></video><div class="preto"></div><p class="diz">Carregando</p><div class="barra"><i></i></div><button class="comeca" type="button" hidden>Começar</button><button class="pula" type="button" hidden>Pular</button>'; document.body.classList.add('abrindo'); document.body.append(e);
    const L = ['motoboy', 'policial', 'elevado', 'boobies', 'rio', 'fuga', 'metro', 'farol', 'pixador', 'domino', 'feirante', 'boteco'].sort(() => Math.random() - .5), a = e.querySelectorAll('.arte'); let i = 0; const muda = () => { if (!e.classList.contains('carga')) return; const n = a[i % 2], o = a[(i + 1) % 2], im = new Image(), u = 'assets/abertura/arte-' + L[i % L.length] + '.webp'; im.onload = () => { n.style.backgroundImage = 'url(' + u + ')'; n.style.animation = 'none'; n.offsetWidth; n.style.animation = ''; n.classList.add('on'); o.classList.remove('on'); }; im.src = u; i++; setTimeout(muda, 7000); }; muda();
    let m = 0; e.addEventListener('pointermove', () => { e.classList.add('mexe'); clearTimeout(m); m = setTimeout(() => e.classList.remove('mexe'), 2200); });
    addEventListener('keydown', (k) => { if (window.__cinema && window.__cinema.tecla) window.__cinema.tecla(k); }, true);
    window.__cinemaFim = new Promise((ok) => { window.__cinemaAcaba = ok; }); return; }`);
  troca('js/abertura.js', 'fim da abertura', ": Promise.resolve('sem abertura');", ": window.__cinemaFim || Promise.resolve('sem abertura');");
  troca('js/abertura.js', 'calar a música', 'export function cala(){', 'export function cala(){ if (window.__cinema) window.__cinema.cala();');
  troca('js/main.js', 'câmera do cinema', 'if (MISSAO) MISSAO.filma(camera, dt);', 'if (MISSAO) MISSAO.filma(camera, dt); if (window.__cinema) window.__cinema.filma(dt);');
  troca('js/main.js', 'nascimento do cinema', 'window.__abre = ABRE;', `window.__abre = ABRE;
// abertura ao vivo (js/abertura, de campo/marca/abertura): nasce só quando o index.html pediu, ou à mão em teste com __abreCinema()
window.__abreCinema = async () => { await life.carsReady; const [M, S] = await Promise.all([import('./abertura/marca/abertura/cinema/cinema.js?v=${v}'), import('./shared.js?v=${v}')]);
  const VOL = await Promise.all([import('./anima/aovolante.js?v=${v}'), import('./anima/volante-dados.js?v=${v}')]).catch(() => null), C = window.__cinema = M.criaCinema({ THREE, S, renderer, scene, camera, life, luz, env, U, P, tela: document.getElementById('cinema'), agora: () => performance.now() / 1000, anima: () => import('./anima/anima.js?v=${v}'), banco: () => import('./anima/jogo.js?v=${v}').then((m) => m.abrePerto()),
    pronto: () => !!tudoPronto && ensaio.ok && !$('vela') && (!life.cars.ligaCheio || Q.get('cheio') === '0' || window.__cheio !== undefined || performance.now() - tudoPronto > 60000), limpos: () => guarda.limpos, firme: (id) => !augusta || augusta.firme || id === 'neblina' || id === 'barreira', progresso: () => Math.min(1, (window.__cargaTotal || 0) * .8 + .2 * (window.__ensaio || 0)), quieto: (b) => { UI.quieto = b; },
    guardaPose: () => { const s = [P.x, P.y, P.z, yaw, pitch, fly]; fly = true; window.__cinemaPose = s; return s; }, volta: () => { const s = window.__cinemaPose; if (!s) return; P.set(s[0], s[1], s[2]); yaw = lastYaw = s[3]; pitch = s[4]; fly = s[5]; vel.set(0, 0, 0); roll = 0; camera.fov = FOV0; camera.updateProjectionMatrix(); },
    // o motorista de corpo inteiro só nasce depois que o corpo do jogador chegou: peço já, escondido
    corpo: () => { if (!corpo && window.__jogavel) carregaCorpo(); return !!corpo; },
    obras: () => ({ masp: obra, augusta: augusta && augusta.obra, padaria: () => augusta && augusta.padaria }),
    larga: (c) => { const m = window.__tomar && window.__tomar.motoristas; if (m && m.rua.has(c)) m.larga(c); },
    // quem está ao volante no plano de dentro: duas mãos no aro, e a cabeça sai da frente da lente
    motorista: (c, dentro) => { const m = window.__tomar && window.__tomar.motoristas, o = m && m.rua.get(c); if (!o) return; if (!o.cinema && VOL){ o.cinema = true; o.m = VOL[0].novoMotorista(o.ator, { carro: VOL[1].cabineDe(o.info), raiz: o.raiz, estilo: 'duas_maos', semente: 5 }); }
      o.ator.rig.traverse((x) => { if (!x.isSkinnedMesh) return; const i = x.material.map && x.material.map.image, n = String(i && (i.currentSrc || i.src) || ''); if (!/_(head|opacity)\\./i.test(n)) return; if (dentro){ if (x.userData.vis0 === undefined) x.userData.vis0 = x.visible; x.visible = false; } else if (x.userData.vis0 !== undefined){ x.visible = x.userData.vis0; delete x.userData.vis0; } }); } });
  return C; };
if (window.__cinemaPede) window.__abreCinema().then((C) => C.acabou.then(window.__cinemaAcaba)).catch((e) => { console.error('A abertura ao vivo não abriu; o jogo segue sem ela:', e); const t = document.getElementById('cinema'); if (t) t.remove(); window.__cinema = null; window.__cinemaAcaba('erro'); });
if (window.__cinemaPede) window.__cinemaFim.then(() => document.body.classList.remove('abrindo'));`);
} else A['index.html'] = le('index.html').replace(/const nova = [^;]*;(?= \/\*fim da escolha\*\/)/, () => QUER);
// a lousa da padaria vira peça que se esconde (uma linha em obra/js/carga.js e um script comum no index.html)
if (fs.existsSync(path.join(P, 'obra/js/carga.js'))){ if (!le('obra/js/carga.js').includes('__naCelula')) troca('obra/js/carga.js', 'chegada da malha da Obra', 'function recebe(r){ voando--;', 'function recebe(r){ voando--; if (window.__naCelula) window.__naCelula(r);'); if (!le('index.html').includes('cinema/lousa.js')){ const m = le('index.html').match(/<script type="importmap"|<script type="module"/); if (!m) falta.push('primeiro módulo (index.html)'); else A['index.html'] = le('index.html').replace(m[0], () => `<script src="js/abertura/marca/abertura/cinema/lousa.js?v=${v}"></script>\n${m[0]}`); } }
if (falta.length) sai('Estes trechos mudaram:\n  ' + falta.join('\n  ')); if (VER){ console.log('Tudo no lugar. Nada foi gravado (--ver).'); process.exit(0); }
// leva só o que a abertura usa, com as mesmas pastas do campo
const D = path.join(P, 'js/abertura'), copia = (f, para = f) => { const a = path.join(CAMPO, f), b = path.join(D, para); if (!fs.existsSync(a)) sai('Falta no campo: ' + f); fs.mkdirSync(path.dirname(b), { recursive: true }); let d = fs.readFileSync(a); if (/\.js$/.test(f)) d = d.toString().replace(/((?:from |import\()'\.[^']*?\.js)'/g, `$1?v=${v}'`); fs.writeFileSync(b, d); };
fs.rmSync(D, { recursive: true, force: true });
for (const f of ['cinema.js', 'pecas.js', 'planos.js', 'som.js', 'lousa.js', 'cinema.css', 'letras.json']) copia('marca/abertura/cinema/' + f);
for (const f of fs.readdirSync(path.join(CAMPO, 'marca/abertura/cinema/sons'))) copia('marca/abertura/cinema/sons/' + f);
for (const f of ['asen', 'sao-paulo']) for (const t of ['', '-tempo']) copia(`marca/abertura/pixo/${f}${t}.webp`);
for (const p of [400, 600]) copia(`marca/interface/fontes/libre-franklin-latin-${p}-normal.woff2`);
for (const f of ['anima/parkour.js', 'anima/clipes/clipes.json', 'anima/clipes/parkour-m.glb', 'anima/clipes/parkour-f.glb', 'parkour/decide.js', 'parkour/movimentos.json', 'fisica/parkour.js', 'fisica/nucleo.js', 'fisica/pisos.js']) copia(f);
if (fs.existsSync(path.join(CAMPO, 'menu/abertura/filme.mp4'))) fs.copyFileSync(path.join(CAMPO, 'menu/abertura/filme.mp4'), path.join(P, 'assets/abertura/filme.mp4'));
for (const f in A) fs.writeFileSync(path.join(P, f), A[f]);
let n = 0; const soma = (d) => { for (const e of fs.readdirSync(d, { withFileTypes: true })) e.isDirectory() ? soma(path.join(d, e.name)) : n += fs.statSync(path.join(d, e.name)).size; }; soma(D);
console.log(`Abertura ao vivo ligada em ?abertura=nova${PADRAO ? ' (padrão nas placas dedicadas)' : ''}. Pasta js/abertura: ${(n / 1e6).toFixed(1)} MB.`);
