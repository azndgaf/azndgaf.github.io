// Conserta o andar torto das pessoas da rua. Uso: node campo/anima/conserta-passo.mjs <pasta paulista>
// Pode rodar de novo sem estragar. Explicação em campo/anima/ANDAR-TORTO.md
import { readFileSync, writeFileSync } from 'node:fs';
const P = process.argv[2]; if (!P){ console.error('diga a pasta paulista'); process.exit(1); }
function troca(arq, de, para, marca){ const f = `${P}/${arq}`; let t = readFileSync(f, 'utf8'); if (t.includes(marca)){ console.log('já estava:', arq); return; } const n = t.split(de).length - 1; if (n !== 1){ console.error(`ERRO em ${arq}: esperava 1 trecho, achei ${n}`); process.exitCode = 1; return; } writeFileSync(f, t.replace(de, () => para)); console.log('gravado:', arq); }
// 1) só é apoio o pé que está parado no mundo: baixo E andando para trás na velocidade do corpo
troca('js/gente.js', '      tb.push({ clipe: cl, dur, D, T, v: D / dur, C, ap });',
`      if (minY){ const velho = ap.slice(), z = (r, c) => C[((r + NF) % NF) * 12 + c * 2 + 1];      // pé baixo que ainda vai para a frente não é apoio: travar ali puxava as pernas para trás
        for (let r = 0; r < NF; r++) for (let s = 0; s < 2; s++){ const c = velho[r * 2 + s]; if (c >= 0 && Math.abs((z(r + 1, c) - z(r - 1, c)) / 2 * NF + D) > .3 * D) ap[r * 2 + s] = -1; } }
      tb.push({ clipe: cl, dur, D, T, v: D / dur, C, ap });`, 'não é apoio: travar ali');
// 2) na faixa o corpo não é mais puxado a 4 m/s para alcançar a regra: no máximo 25% acima do passo da pessoa
troca('js/rua/jogo.js', 'mz = (g.lad ? 5 : Math.abs(p.z) > 14.4 ? 1.1 : 4) * dt', 'mz = /* passo de gente */ Math.max(1.1, v * 1.25) * dt', '/* passo de gente');
// 3) de perto, o Ator: desde 28/12 17h o conserto mora no anima.js da Animação (_linha) e chega com o ligar-anima.mjs
if (!readFileSync(`${P}/js/anima/anima.js`, 'utf8').includes('_linha(){')) { console.error('js/anima/anima.js é antigo: rode node campo/anima/ligar-anima.mjs ' + P); process.exitCode = 1; }
