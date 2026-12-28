// Nitidez na placa dedicada: resolução nativa da tela (antes o Ultra parava em 2,07 milhões de pixels, 1080p) e MSAA 4x (antes desligado).
// Medido na RTX 2060 (Direção, 28/12): frente do MASP com chuva, rua cheia, 2957 x 1168 com MSAA 4x: 163 quadros, pior 12,2 ms.
// Se a placa não aguentar, o ajuste automático desce a resolução até perto da de antes, depois desliga o MSAA, e só então troca o preset.
// Uso: node campo/luz/ligar-nitidez.mjs PASTA/paulista
import fs from 'node:fs'; import path from 'node:path';
const f = path.join(process.argv[2], 'js/main.js'); let s = fs.readFileSync(f, 'utf8'); const falta = [];
const troca = (de, por, nome) => { if (s.includes(por)) return; if (!s.includes(de)) return falta.push(nome); s = s.replace(de, () => por); };
troca('type: THREE.HalfFloatType, samples: 0 })', "type: THREE.HalfFloatType, samples: PLACA.tipo === 'dedicada' && new URLSearchParams(location.search).get('msaa') !== '0' ? 4 : 0 })", 'MSAA');
troca('window.__placa = PLACA; const RES_MIN = PLACA.integrada ? .6 : .78;', "if (PLACA.tipo === 'dedicada'){ QUAL.ultra.budget = 4.9e6; QUAL.ultra.refl = 1280; } window.__placa = PLACA; const RES_MIN = PLACA.integrada ? .6 : PLACA.tipo === 'dedicada' ? .66 : .78;", 'teto de pixels');
troca("else if (!manualQ && quality !== 'low'){ const from = quality;", "else if (composer.renderTarget1.samples){ for (const k of ['renderTarget1', 'renderTarget2']){ composer[k].samples = 0; composer[k].dispose(); } }\n        else if (!manualQ && quality !== 'low'){ const from = quality;", 'ordem do ajuste automático');
if (falta.length){ console.error('NADA GRAVADO, trecho mudou: ' + falta.join(', ')); process.exit(1); }
fs.writeFileSync(f, s); console.log('nitidez ligada: nativa + MSAA 4x na placa dedicada (?msaa=0 desliga)');
