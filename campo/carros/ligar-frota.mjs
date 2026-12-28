// Põe os nossos dez carros no trânsito e tira os cinco modelos de fora que ocupavam as vagas de hatch e sedã.
// Uso: node campo/carros/ligar-frota.mjs PASTA/paulista      (depois do encaixa.mjs do Dano e ANTES do ligar-fisica.mjs)
// SUV, ônibus, micro e moto continuam os de antes até termos os nossos. Se um trecho mudou, avisa e não grava nada.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AQUI = path.dirname(fileURLToPath(import.meta.url)), D = path.join(AQUI, 'frota'), R = process.argv[2], le = (f) => fs.readFileSync(path.join(R, f), 'utf8');
const nossos = JSON.parse(fs.readFileSync(path.join(D, 'frota.json'), 'utf8')), velha = JSON.parse(le('assets/carros/carros.json')), SAI = ['fiat-uno', 'honda-civic', 'hyundai-hb20', 'vw-voyage', 'renault-logan'];
const lista = [...nossos.map((m) => ({ ...(velha.find((v) => v.id === m.id) || {}), ...m })), ...velha.filter((v) => !SAI.includes(v.id) && !nossos.some((m) => m.id === v.id))];
const sai = {}, falta = [], troca = (f, de, por, nome) => { const s = sai[f] ?? le(f); if (s.includes(por)) return; if (!s.includes(de)) return falta.push(`${f}: ${nome} (o trecho mudou)`); sai[f] = s.replace(de, () => por); };
// idade: quanto cada modelo costuma estar gasto na rua
troca('js/cars.js', "'tor-quintal': .3 }", "'tor-quintal': .3, 'tor-caixote': .62, 'tor-terceirao': .38, 'druida': .3, 'racha': .22, '421': .1, 'bijuteria': .08, 'chaveco': .68, 'fiasco-um': .55, 'grisalho': .07 }", 'idade');
// modelo cheio: um de cada vez, primeiro o que está mais perto do jogador, com folga entre eles
troca('js/cars.js', "for (let k = 0; k < modelos.length; k++) if (modelos[k].info.nosso){ const t = await fazCheio(scene, modelos[k].info, chaveDe); await t.aquece(renderer, camera); cheios.push({ k, t, donos: [] }); } return cheios.length; }",
  "const fila = new Set(modelos.map((m, k) => k).filter((k) => modelos[k].info.nosso)), dist = (k) => { let q = 1e9; for (const c of carros) if (c.model === k){ const x = c.x - camera.position.x, z = c.z - camera.position.z; q = Math.min(q, x * x + z * z); } return q; }; while (fila.size){ const k = [...fila].sort((a, b) => dist(a) - dist(b))[0]; fila.delete(k); try { const t = await fazCheio(scene, modelos[k].info, chaveDe); await t.aquece(renderer, camera); cheios.push({ k, t, donos: [] }); } catch (e) { console.warn('Modelo cheio de ' + modelos[k].info.id, e); } await new Promise((ok) => setTimeout(ok, 700)); } return cheios.length; }", 'fila do modelo cheio');
troca('js/motor_som.js', "MOTOR_DE = { 'tor-quintal': ['popular', .984],", "MOTOR_DE = { 'tor-quintal': ['popular', .984], 'tor-caixote': ['gasto', .97], 'tor-terceirao': ['popular', .99], 'druida': ['popular', 1.02], 'racha': ['popular', 1.04], '421': ['popular', 1], 'bijuteria': ['popular', 1.01], 'chaveco': ['gasto', .93], 'fiasco-um': ['gasto', 1.03], 'grisalho': ['popular', .92],", 'som do motor');
if (falta.length){ console.error('NADA GRAVADO:\n' + falta.join('\n')); process.exit(1); }
for (const m of nossos) for (const p of 'abc') fs.copyFileSync(path.join(D, `${m.id}.${p}.pac`), path.join(R, 'assets/carros', `${m.id}.${p}.pac`));
fs.writeFileSync(path.join(R, 'assets/carros/carros.json'), JSON.stringify(lista)); for (const f in sai) fs.writeFileSync(path.join(R, f), sai[f]);
console.log(`frota ligada: ${nossos.length} carros nossos no trânsito, ${lista.length - nossos.length} modelos de fora (SUV, ônibus, moto).`);
