// Mãos com osso dos protagonistas. Nomes e eixos do Biped: X ao longo do osso, Y para a palma, Z dobra (giro positivo fecha).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
const BASE = new URL('./protagonistas/', import.meta.url).href, G = Math.PI / 180;
/** { raiz, malhas: {L,R}, osso(lado,nome), capsulas } · capsulas[osso] = { comprimento, raio, polpa } em metros */
export async function criaMaos(nome){ const g = await new GLTFLoader().loadAsync(BASE + nome + '_maos.glb'), raiz = g.scene, O = {}, malhas = {}; let capsulas = null;
  raiz.traverse((o) => { if (o.isBone) O[o.name] = o; if (o.isSkinnedMesh){ malhas[o.name.slice(-1)] = o; o.frustumCulled = false; o.material = new THREE.MeshStandardMaterial({ color: nome === 'ela' ? 0xa87c62 : 0xb58b74, roughness: .55 }); } if (o.userData.capsulas) capsulas = o.userData.capsulas; });
  for (const o of Object.values(O)) o.userData.q0 = o.quaternion.clone();
  return { raiz, malhas, capsulas, osso: (l, n) => O[`Bip01_${l}_${n}`] }; }
/** poses de prova, em graus a partir da mão aberta: por dedo [base, meio, ponta, abrir]; polegar [oposição, base, ponta] */
export const POSES = { aberta: { d: [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]], p: [0, 0, 0] }, solta: { d: [[18, 24, 12], [22, 30, 15], [26, 34, 17], [30, 36, 18]], p: [10, 12, 12] }, punho: { d: [[78, 98, 58], [82, 100, 60], [84, 98, 60], [86, 94, 58]], p: [34, 38, 52] }, cilindro: { d: [[42, 58, 34], [46, 60, 36], [48, 60, 36], [50, 56, 34]], p: [24, 18, 30] }, pinca: { d: [[48, 46, 24], [30, 40, 20], [32, 42, 22], [34, 42, 22]], p: [26, 8, 22] }, aponta: { d: [[4, 6, 3], [80, 98, 58], [82, 98, 58], [84, 94, 56]], p: [32, 34, 44] } };
const e = new THREE.Euler(), q = new THREE.Quaternion();
export function poeMao(m, lado, pose, k = 1){ const P = typeof pose === 'string' ? POSES[pose] : pose, s = lado === 'L' ? 1 : -1, gira = (n, z, y = 0) => { const o = m.osso(lado, n); o.quaternion.copy(o.userData.q0).multiply(q.setFromEuler(e.set(0, y * G, z * G * k))); };
  for (let d = 0; d < 4; d++){ gira('Finger' + (d + 1), P.d[d][0]); gira(`Finger${d + 1}1`, P.d[d][1]); gira(`Finger${d + 1}2`, P.d[d][2]); } gira('Finger0', P.p[0]); gira('Finger01', P.p[1]); gira('Finger02', P.p[2]); }
