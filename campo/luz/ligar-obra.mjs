// Liga tudo de uma vez na cópia do jogo: a luz, o MASP novo da Obra (?masp=novo) e o acerto entre os dois.
//   node campo/luz/ligar-obra.mjs PASTA/paulista
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const A = path.dirname(fileURLToPath(import.meta.url)), P = path.resolve(process.argv[2] || 'paulista'), F = P + '/js/main.js', roda = (f) => console.log(execFileSync('node', [f, P]).toString().trim());
if (!fs.readFileSync(F, 'utf8').includes('window.__luz = luz')) roda(path.join(A, 'ligar.mjs')); roda(path.join(A, '../obra/ferramentas/ligar-masp.mjs')); let s = fs.readFileSync(F, 'utf8'); if (s.includes('vesteLuz')){ console.log('acerto já feito'); process.exit(0); } const falta = [], troca = (n, a, b) => { if (!s.includes(a)) falta.push(n); else s = s.replace(a, () => b); };
troca('material', 'try { await o.aquece(renderer, camera); } catch {}', "(await import('./luz/obra.js')).vesteLuz(THREE, o); luzObra = await (await fetch(new URL('./luz/masp-luzes.json', import.meta.url))).json(); try { await o.aquece(renderer, camera); } catch {}");
troca('variável', 'let obra = null, obraTrocas = -1, obraFirme = false;', 'let obra = null, obraTrocas = -1, obraFirme = false, luzObra = null;');
troca('postes velhos', "caixas: await (await fetch('obra/dados/masp-caixas.json')).json() }); }", "caixas: await (await fetch('obra/dados/masp-caixas.json')).json() }); for (let i = lamps.length - 1; i >= 0; i--) if (lamps[i][0] > -112 && lamps[i][0] < 200) lamps.splice(i, 1); }");
troca('luzes', 'obraFirme = true; scene.updateMatrixWorld(true);', "obraFirme = true; luz.fixa('obra', luzObra); scene.updateMatrixWorld(true);");
troca('noite', 'noite: 1 - U.day.value, molha', 'noite: U.lampOn.value, molha');
troca('sombra', 'for (const c of luz.sombra.casc) c.pronto = false;', 'for (const c of luz.sombra.casc) if (!c.vivo) c.pronto = false;');
if (falta.length){ console.error('NÃO GRAVEI o acerto. Não achei: ' + falta.join('; ')); process.exit(1); } fs.writeFileSync(F, s); console.log('Luz e Obra acertadas: ' + 6 + ' trocas.');
