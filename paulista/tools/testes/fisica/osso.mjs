// Lê o esqueleto de um avatar (GLB do Rocketbox convertido) e grava a posição de cada junta na pose de descanso, em metros, com y para cima
import fs from 'node:fs'; import * as THREE from '/home/claude/paulista/node_modules/three/build/three.module.js';
const le = (arq) => { const b = fs.readFileSync(arq), n = b.readUInt32LE(12), j = JSON.parse(b.slice(20, 20 + n).toString('utf8')); return j; };
const mundo = (j) => { const M = new Array(j.nodes.length), pai = new Array(j.nodes.length).fill(-1); j.nodes.forEach((n, i) => (n.children || []).forEach((c) => { pai[c] = i; }));
  const loc = (n) => { const m = new THREE.Matrix4(); if (n.matrix) m.fromArray(n.matrix); else m.compose(new THREE.Vector3(...(n.translation || [0, 0, 0])), new THREE.Quaternion(...(n.rotation || [0, 0, 0, 1])), new THREE.Vector3(...(n.scale || [1, 1, 1]))); return m; };
  const w = (i) => M[i] || (M[i] = pai[i] < 0 ? loc(j.nodes[i]) : w(pai[i]).clone().multiply(loc(j.nodes[i]))); j.nodes.forEach((n, i) => w(i)); return { M, pai }; };
const fora = {};
for (const nome of process.argv.slice(2)){ const j = le(`/home/claude/paulista/assets/pessoas/${nome}.glb`), { M, pai } = mundo(j), P = {};
  j.nodes.forEach((n, i) => { if (/^Bip01/.test(n.name || '')){ const v = new THREE.Vector3().setFromMatrixPosition(M[i]); P[(n.name.replace(/^Bip01[ _]?/, '') || 'Raiz').replace(/ /g, '_')] = [+v.x.toFixed(4), +v.y.toFixed(4), +v.z.toFixed(4)]; } });
  fora[nome] = P; const k = Object.keys(P); console.log(nome, k.length, 'ossos;', k.slice(0, 70).join(' ')); }
fs.writeFileSync('/home/claude/fis/ossos.json', JSON.stringify(fora));
const p = fora[process.argv[2]]; for (const n of ['Pelvis', 'Spine', 'Spine1', 'Spine2', 'Neck', 'Head', 'HeadNub', 'L_Clavicle', 'L_UpperArm', 'L_Forearm', 'L_Hand', 'L_Finger2', 'L_Thigh', 'L_Calf', 'L_Foot', 'L_Toe0', 'L_Toe0Nub', 'R_UpperArm', 'R_Thigh']) console.log(n.padEnd(12), p[n]);
