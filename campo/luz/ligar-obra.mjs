// Liga tudo de uma vez na cópia do jogo: a luz, o MASP novo da Obra (?masp=novo) e o acerto entre os dois.
//   node campo/luz/ligar-obra.mjs PASTA/paulista
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { novidades } from './novidades.mjs';
const A = path.dirname(fileURLToPath(import.meta.url)), P = path.resolve(process.argv[2] || 'paulista'), F = P + '/js/main.js', roda = (f) => console.log(execFileSync('node', [f, P]).toString().trim());
if (!fs.readFileSync(F, 'utf8').includes('window.__luz = luz')) roda(path.join(A, 'ligar.mjs')); roda(path.join(A, '../obra/ferramentas/ligar-masp.mjs')); let s = fs.readFileSync(F, 'utf8'); const falta = [], troca = (n, a, b) => { if (!s.includes(a)) falta.push(n); else s = s.replace(a, () => b); };
if (!s.includes('vesteLuz')){
troca('material', 'try { await o.aquece(renderer, camera); } catch {}', "(await import('./luz/obra.js')).vesteLuz(THREE, o); luzObra = await (await fetch(new URL('./luz/masp-luzes.json', import.meta.url))).json(); try { await o.aquece(renderer, camera); } catch {}");
troca('variável', 'let obra = null, obraTrocas = -1, obraFirme = false;', 'let obra = null, obraTrocas = -1, obraFirme = false, luzObra = null;');
troca('postes velhos', "caixas: await (await fetch('obra/dados/masp-caixas.json')).json() }); }", "caixas: await (await fetch('obra/dados/masp-caixas.json')).json() }); for (let i = lamps.length - 1; i >= 0; i--) if (lamps[i][0] > -112 && lamps[i][0] < 200) lamps.splice(i, 1); for (const l of await (await fetch(new URL('./luz/masp-luzes.json', import.meta.url))).json()) if (l.dir && l.y > 8.5) S.halos.push(Object.assign([l.x, l.y - .12, l.z, 1, .97, .9, 2.6, 0], { semLuz: true })); }");
troca('luzes', 'obraFirme = true; scene.updateMatrixWorld(true);', "obraFirme = true; luz.fixa('obra', luzObra); scene.updateMatrixWorld(true);");
troca('noite', 'noite: 1 - U.day.value, molha', 'noite: U.lampOn.value, molha');
troca('sombra', 'for (const c of luz.sombra.casc) c.pronto = false;', 'for (const c of luz.sombra.casc) if (!c.vivo) c.pronto = false;');
}
fs.mkdirSync(path.join(P, 'js/luz'), { recursive: true });
execFileSync('node', [path.join(A, 'prova/luzes-obra.mjs'), 'masp', path.join(P, 'js/luz/masp-luzes.json')]);      // as luzes saem da Obra na hora: poste que muda de lugar leva a luz e o halo junto
if (falta.length){ console.error('NÃO GRAVEI o acerto. Não achei: ' + falta.join('; ')); process.exit(1); } const T = path.join(P, 'js/.confere.mjs'); fs.writeFileSync(T, s); try { execFileSync('node', ['--check', T]); } catch (e){ console.error('NÃO GRAVEI: main.js ficaria com erro de sintaxe'); process.exit(1); } finally { fs.unlinkSync(T); }
fs.writeFileSync(F, s); const n = novidades(P); if (n.erro){ console.error('NÃO GRAVEI as novidades da luz: ' + n.erro.join('; ')); process.exit(1); }
execFileSync('node', [path.join(A, 'prova/luzes-obra.mjs'), 'masp', path.join(P, 'js/luz/masp-luzes.json')]);      // de novo, por cima da cópia guardada
console.log('Luz em dia. Trocas novas: ' + (n.feitas.join(', ') || 'nenhuma, já estavam'));
