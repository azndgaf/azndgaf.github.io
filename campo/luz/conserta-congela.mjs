// O jogo congelava de vez: um erro num quadro matava o laço. Três travas. Uso: node campo/luz/conserta-congela.mjs <pasta paulista>
// Pode rodar de novo. Rode DEPOIS do ligar-obra e do ligar da Luz. Explicação em campo/luz/CONGELA.md
import { readFileSync, writeFileSync } from 'node:fs';
const P = process.argv[2]; if (!P){ console.error('diga a pasta paulista'); process.exit(1); }
const novo = {}, falta = []; function troca(arq, de, para, marca){ const f = `${P}/${arq}`, t = novo[f] ?? readFileSync(f, 'utf8'); if (t.includes(marca)){ console.log('já estava:', arq); return; } if (t.split(de).length !== 2){ falta.push(`${arq}: o trecho mudou`); return; } novo[f] = t.replace(de, () => para); }
// 1) quem saiu da cena some da sombra no mesmo quadro, não até 1 s depois
troca('js/luz/sombra.js', 'let v = e.o.visible && e.o.layers.mask !== 0, a = e.o.parent; while (v && a){ v = a.visible; a = a.parent; } e.p.visible = v &&',
  'let v = e.o.visible && e.o.layers.mask !== 0, a = e.o; while (a.parent){ a = a.parent; v = v && a.visible; } e.p.visible = v && a === this.scene /* saiu da cena, sai da sombra já */ &&', 'saiu da cena, sai da sombra já');
// 2) a Obra tira a malha na hora, mas só devolve a memória 3 s depois, quando ninguém mais aponta para ela
const alvo = 'm.geometry.dispose(); } for (const m of [F.so, F.sr]) if (m){ grupo.remove(m); if (m.userData.espelho) grupo.remove(m.userData.espelho); m.geometry.dispose(); }';
troca('obra/js/carga.js', alvo, 'depois(m.geometry); } for (const m of [F.so, F.sr]) if (m){ grupo.remove(m); if (m.userData.espelho) grupo.remove(m.userData.espelho); depois(m.geometry); }', 'depois(m.geometry)');
troca('obra/js/carga.js', '  function solta(s, f){', '  const depois = (g) => setTimeout(() => g.dispose(), 3000);      // a sombra e o reflexo ainda podem apontar para ela por um instante\n  function solta(s, f){', 'const depois = (g)');
// 3) um quadro que falha é pulado e avisado; o jogo segue
troca('js/main.js', 'function loop(now){', `let falhas = 0; function loop(now){ try { quadro(now); } catch (e){ falhas++; window.__falhas = falhas; if (falhas < 6 || falhas % 600 === 0) console.error('quadro pulado', falhas, e); U.time.value += 1 / 60; requestAnimationFrame(loop); } }
function quadro(now){`, 'function quadro(now){');
if (falta.length){ console.error('NADA GRAVADO:\n' + falta.join('\n')); process.exit(1); } for (const f in novo){ writeFileSync(f, novo[f]); console.log('gravado:', f.split('/').slice(-3).join('/')); }
