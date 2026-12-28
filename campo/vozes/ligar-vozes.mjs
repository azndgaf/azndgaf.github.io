// Encaixa no jogo as vozes gravadas em campo/vozes.
//   node campo/vozes/ligar-vozes.mjs PASTA/paulista [--ver]        (--ver só confere)
// Leva só o que já foi gravado e passou na conferência: polícia, loja, trânsito e balcão (assets/voz/campo/), e, quando existirem, conversas, telefone e pregão (assets/voz/jeito/ e data/falas_jeito.json).
// Troca trechos por texto em js/main.js e js/falas.js. Se um trecho mudou, diz qual e não grava NADA. Pode rodar de novo a cada leva: só atualiza.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const V = path.dirname(fileURLToPath(import.meta.url)), P = path.resolve(process.argv.slice(2).find((a) => !a.startsWith('--')) || 'paulista'), VER = process.argv.includes('--ver'), falta = [], le = (c, d) => fs.existsSync(c) ? JSON.parse(fs.readFileSync(c, 'utf8')) : d;
for (const f of ['js/main.js', 'js/falas.js', 'data/falas_jeito.json', 'assets/voz/jeito/jeito.json']) if (!fs.existsSync(`${P}/${f}`)) falta.push('arquivo ' + f); if (falta.length){ console.error('NÃO GRAVEI. Falta em ' + P + ': ' + falta.join('; ')); process.exit(1); }
const txt = { main: fs.readFileSync(P + '/js/main.js', 'utf8'), falas: fs.readFileSync(P + '/js/falas.js', 'utf8') };
const troca = (arq, nome, de, para, marca) => { if (txt[arq].includes(marca)) return; const n = typeof de === 'string' ? txt[arq].split(de).length - 1 : (txt[arq].match(new RegExp(de.source, de.flags.replace('g', '') + 'g')) || []).length; if (n !== 1){ falta.push(`${arq}.js: ${nome} (${n ? n + ' vezes' : 'não achei'})`); return; } txt[arq] = txt[arq].replace(de, para); };
// ---------- js/falas.js: abre três portas para o módulo novo
troca('falas', 'filtro das conversas', 'D.cenas.filter((c, k) => (k0', () => 'D.cenas.filter((c, k) => (!filtroCena || filtroCena(c)) && (k0', '(!filtroCena || filtroCena(c))');
troca('falas', 'variável do filtro', '  let ritmado = false;', (m) => '  // filtroCena: campo/vozes diz se a conversa cabe no lugar\n' + m, '// filtroCena: campo/vozes');
troca('falas', 'declaração do filtro', 'let D = null, G = null;', (m) => m + ' let filtroCena = null;', 'let filtroCena = null;');
troca('falas', 'quem já falou com outra voz', 'if (!n || p.crianca || falando(p) || !som().ligado) return null;', () => 'if (!n || p.crianca || p.soCampo || falando(p) || !som().ligado) return null;', 'p.soCampo');
troca('falas', 'o que o módulo exporta', '  return { pronto, est, dele,', () => '  return { toca, vozesPerto, set filtroCena(f){ filtroCena = f; }, pronto, est, dele,', 'return { toca, vozesPerto,');
// ---------- js/main.js
troca('main', 'importação', /^import \{ fazFalas, NOMES \} from '\.\/falas\.js(\?v=[^']*)?';\n/m, (m, v = '') => m + `import { fazCampo } from './vozes_campo.js${v}';\n`, 'import { fazCampo }');
troca('main', 'criação', 'window.__falas = falas;', (m) => m + ` const vozCampo = fazCampo({ life, falas, sit: () => situacao(), ligado: () => !!AC && soundOn && AC.state === 'running', ocupado: () => dialogo.aberto !== null && dialogo.aberto !== undefined, jogador: () => ({ x: P.x, z: P.z, ape: !fly && !dirigir.dirigindo }) }); window.__vozCampo = vozCampo;`, 'window.__vozCampo');
troca('main', 'passo', 'falas.atualiza(dt, entered && !semRua);', (m) => m + ' vozCampo.atualiza(dt, entered && !semRua);', 'vozCampo.atualiza(');
troca('main', 'motorista da batida', /falas\.motorista\(c\)(?=; \}, 900)/, () => 'vozCampo.motorista(c) || falas.motorista(c)', 'vozCampo.motorista(');
troca('main', 'quem viu o atropelamento', 'setTimeout(() => falas.viu(c.x, c.z), 1300)', () => 'setTimeout(() => vozCampo.viu(c.x, c.z) || falas.viu(c.x, c.z), 1300)', 'vozCampo.viu(');
// a versão do módulo acompanha a do jogo
{ const v = (txt.main.match(/falas\.js(\?v=[^']*)/) || [])[1]; if (v) txt.main = txt.main.replace(/vozes_campo\.js(\?v=[^']*)?'/, `vozes_campo.js${v}'`); }
// ---------- gravações: só entra o que existe e passou
const G = le(V + '/gravado.json', {}), M = le(V + '/medidas.json', {}), K = le(V + '/conversas.json', { conversas: [], soltas: [] }), limpa = (t) => t.replace(/\[[^\]]*\]/g, '').replace(/\s+/g, ' ').trim(), passou = (a) => fs.existsSync(`${V}/${a}`) && M[a] && M[a].h === G[a].h && !(M[a].reprova || []).length;
const copias = [], fora = [], F = []; for (const [a, g] of Object.entries(G)){ if (!/^(policia|balcao)\//.test(a)) continue; if (!passou(a)){ fora.push(a); continue; } const sx = (a.match(/_(m|f)(_|\.)/) || [])[1]; F.push({ arq: a, ev: g.ev, sit: g.sit, n: g.n, jeito: g.jeito, sx, voz: g.quem, forca: g.forca, g: g.g, d: g.d, t: limpa(g.linhas[0][1]) }); copias.push([a, 'assets/voz/campo/' + a]); }
const D = le(P + '/data/falas_jeito.json'), J = le(P + '/assets/voz/jeito/jeito.json'); let nC = 0, nS = 0; const conv = [];
for (const c of K.conversas){ const a = `conversa/${c.id}.opus`; if (!G[a]) continue; if (!passou(a)){ fora.push(a); continue; } if (!D.jeitos[c.a] || !D.jeitos[c.b]) continue; const x = { id: c.id, onde: c.onde, a: c.a, b: c.b, sexos: c.sexos, falas: c.falas.map(limpa) }; J[c.id + '.opus'] = { h: G[a].h, g: G[a].g, d: G[a].d, tr: G[a].tr }; copias.push([a, `assets/voz/jeito/${c.id}.opus`]); nC++;
  if (['rua', 'comida', 'museu'].includes(c.onde)){ const k = D.cenas.findIndex((q) => q.id === c.id); if (k < 0) D.cenas.push(x); else D.cenas[k] = x; } else conv.push(x); }
for (const s of K.soltas){ const q = [...s.sexos].map((sx) => [sx, `${s.jeito}_${sx}_${s.sit}_${s.k}.opus`]).filter(([, a]) => G['solta/' + a]); const ok = q.filter(([, a]) => passou('solta/' + a) || (fora.push('solta/' + a), false)); if (!ok.length) continue;
  const jt = D.jeitos[s.jeito], L = jt && (jt.falas[s.sit] = jt.falas[s.sit] || []); if (!L || L.length < s.k || (L[s.k] && L[s.k].t !== limpa(s.t))){ falta.push(`falas_jeito.json: ${s.jeito}/${s.sit} posição ${s.k} já tem outra fala`); continue; } L[s.k] = { t: limpa(s.t) }; for (const [, a] of ok){ const g = G['solta/' + a]; J[a] = { h: g.h, g: g.g, d: g.d }; copias.push(['solta/' + a, 'assets/voz/jeito/' + a]); nS++; } }
if (falta.length){ console.error('NÃO GRAVEI NADA. Mudou no jogo:\n  ' + falta.join('\n  ')); process.exit(1); }
const mb = copias.reduce((t, [a]) => t + fs.statSync(`${V}/${a}`).size, 0) / 1e6; console.log(`${F.length} falas de papel, ${nC} conversas, ${nS} de telefone e pregão; ${mb.toFixed(1)} MB${fora.length ? `; ${fora.length} de fora, esperando regravação: ${fora.join(', ')}` : ''}`);
if (VER){ console.log('confere, nada foi gravado'); process.exit(0); }
for (const [a, b] of copias){ fs.mkdirSync(path.dirname(`${P}/${b}`), { recursive: true }); fs.copyFileSync(`${V}/${a}`, `${P}/${b}`); } fs.mkdirSync(P + '/assets/voz/campo', { recursive: true });
fs.writeFileSync(P + '/assets/voz/campo/campo.json', JSON.stringify({ sobre: 'Vozes do campo: falas por papel e conversas no lugar. Gerado por campo/vozes/ligar-vozes.mjs, não editar.', falas: F, conversas: conv })); if (nC || nS){ fs.writeFileSync(P + '/data/falas_jeito.json', JSON.stringify(D)); fs.writeFileSync(P + '/assets/voz/jeito/jeito.json', JSON.stringify(J)); }
fs.copyFileSync(V + '/jogo/vozes_campo.js', P + '/js/vozes_campo.js'); fs.writeFileSync(P + '/js/main.js', txt.main); fs.writeFileSync(P + '/js/falas.js', txt.falas); console.log('ligado em ' + P);
