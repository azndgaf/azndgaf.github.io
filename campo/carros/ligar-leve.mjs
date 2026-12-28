// Carro mais leve no trânsito: troca de nível mais cedo e sombra feita com o modelo médio.
// Uso: node campo/carros/ligar-leve.mjs PASTA/paulista   (depois do ligar-frota e do conserta-congela). Pode rodar de novo.
import { readFileSync, writeFileSync } from 'node:fs';
const P = process.argv[2], novo = {}, falta = []; if (!P){ console.error('diga a pasta paulista'); process.exit(1); }
function troca(arq, de, para, marca){ const f = `${P}/${arq}`, t = novo[f] ?? readFileSync(f, 'utf8'); if (t.includes(marca)){ console.log('já estava:', arq); return; } if (t.split(de).length !== 2){ falta.push(`${arq}: o trecho mudou (${marca})`); return; } novo[f] = t.replace(de, () => para); }
troca('js/cars.js', 'DEGRAU = [45, 120, 350], FAIXA = 10', 'DEGRAU = [26, 80, 240], FAIXA = 8', 'DEGRAU = [26, 80, 240]');
troca('js/cars.js', '  const modelos = lista.map((m, k) => {', `  // sombra do modelo de perto (44 mil triângulos) desenhada com a forma do médio (11 mil), com os dados por carro do de perto
  const sombraLeve = (N) => { const a = N[0].op, b = N[1].op; if (!a || !b) return; const g = new THREE.BufferGeometry(); for (const n in b.geometry.attributes) g.setAttribute(n, b.geometry.attributes[n].isInstancedBufferAttribute ? a.geometry.attributes[n] : b.geometry.attributes[n]); g.setIndex(b.geometry.index); a.userData.geoSombra = g; };
  const modelos = lista.map((m, k) => {`, 'const sombraLeve = ');
troca('js/cars.js', "chegaPerto(raizB){ niveis[0] = nivel('perto', 0, raizB); }", "chegaPerto(raizB){ niveis[0] = nivel('perto', 0, raizB); sombraLeve(niveis); }", 'sombraLeve(niveis); }');
troca('js/cars.js', "    let letreiro = null; const lt = m.letreiro", "    sombraLeve(niveis); let letreiro = null; const lt = m.letreiro", 'sombraLeve(niveis); let letreiro');
troca('js/luz/sombra.js', 'if (e.p.geometry !== e.o.geometry) e.p.geometry = e.o.geometry;', 'const gs = e.o.userData.geoSombra || e.o.geometry; if (e.p.geometry !== gs) e.p.geometry = gs;', 'e.o.userData.geoSombra');
if (falta.length){ console.error('NADA GRAVADO:\n' + falta.join('\n')); process.exit(1); } for (const f in novo){ writeFileSync(f, novo[f]); console.log('gravado:', f.split('/').slice(-2).join('/')); }
