// Motorista nos carros e ônibus e piloto na moto: um avatar de verdade (Rocketbox, MIT) posto sentado por cálculo (pernas e braços levados até pedais, estribos, volante e guidão)
// e "congelado" numa malha sem esqueleto, que é desenhada por instância junto de cada veículo perto da câmera. Custa como um objeto parado, não como uma pessoa animada.
import { THREE, std } from './shared.js?v=59';

// medidas em metros a partir do quadril: [para a frente, para cima, para o lado]. recl = inclinação do tronco (positivo deita para trás). Estimadas; ajuste por modelo em carros.json ("banco").
export const POSES = {
  carro: { recl: .24, pe: [.80, -.20, .13], mao: [.44, .50, .17], esc: .96 },
  onibus: { recl: .10, pe: [.50, -.42, .16], mao: [.46, .40, .22], esc: .98 },
  moto: { recl: -.24, pe: [.12, -.52, .21], mao: [.60, .24, .30], esc: .97, capacete: true },
};
// onde fica o quadril de quem dirige, no espaço do modelo (x para a frente a partir do meio, y do chão, z negativo = lado esquerdo)
export function banco(info){
  if (info.banco) return info.banco;
  if (info.tipo === 4) return [-.30, .80, 0];
  if (info.tipo === 3) return info.len > 9 ? [info.len / 2 - 1.6, 1.52, -.80] : [info.len / 2 - 1.45, 1.06, -.62];
  return [info.len / 2 - 2.12, Math.min(.5, info.alt * .3), -.36];
}

const va = new THREE.Vector3(), vb = new THREE.Vector3(), vc = new THREE.Vector3(), d1 = new THREE.Vector3(), d2 = new THREE.Vector3(), qd = new THREE.Quaternion(), qw = new THREE.Quaternion(), qp = new THREE.Quaternion();
// gira o osso para que a direção dele (até o filho) passe a apontar para "para", tudo em coordenadas do mundo
function aponta(osso, filho, para){
  osso.getWorldPosition(va); filho.getWorldPosition(vb); d1.copy(vb).sub(va).normalize(); d2.copy(para).sub(va).normalize();
  qd.setFromUnitVectors(d1, d2); osso.getWorldQuaternion(qw); osso.parent.getWorldQuaternion(qp);
  osso.quaternion.copy(qp.invert().multiply(qd).multiply(qw)); osso.updateMatrixWorld(true);
}
// dois ossos (coxa e canela, ou braço e antebraço) levam a ponta até o alvo; "polo" diz para que lado o joelho ou o cotovelo dobra
export function alcanca(a, b, c, alvo, polo){
  a.getWorldPosition(va); b.getWorldPosition(vb); c.getWorldPosition(vc); const la = va.distanceTo(vb), lb = vb.distanceTo(vc), pa = va.clone();
  const dir = alvo.clone().sub(pa), dist = Math.min(dir.length(), (la + lb) * .995); dir.normalize();
  const k = (la * la - lb * lb + dist * dist) / (2 * dist), h = Math.sqrt(Math.max(0, la * la - k * k)), perp = polo.clone().addScaledVector(dir, -polo.dot(dir)).normalize();
  const dobra = pa.clone().addScaledVector(dir, k).addScaledVector(perp, h), ponta = pa.clone().addScaledVector(dir, dist);
  aponta(a, b, dobra); aponta(b, c, ponta);
}

// devolve as peças [{ geo, mat }] de um avatar sentado na pose pedida, com o quadril na origem e o eixo x para a frente do veículo
export function sentar(grupo, pose){
  const rig = grupo.rig, B = (n) => rig.getObjectByName(n), ossos = []; rig.traverse((o) => { if (o.isBone) ossos.push([o, o.quaternion.clone(), o.position.clone()]); });
  grupo.mixer.setTime(0); rig.updateMatrixWorld(true);
  const pel = B('Bip01_Pelvis') || B('Bip01'), P0 = pel.getWorldPosition(new THREE.Vector3());
  const R = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -pose.recl), Ri = R.clone().invert();
  // do espaço do veículo [frente, cima, lado direito] para o do avatar (frente = +z, esquerda = +x), já desfazendo a inclinação do tronco
  const alvo = (o, lado) => new THREE.Vector3(-o[2] * lado, o[1], o[0]).applyQuaternion(Ri).add(P0), polo = (x, y, z) => new THREE.Vector3(x, y, z).applyQuaternion(Ri);
  for (const [L, lado] of [['L', -1], ['R', 1]]){
    alcanca(B(`Bip01_${L}_Thigh`), B(`Bip01_${L}_Calf`), B(`Bip01_${L}_Foot`), alvo(pose.pe, lado), polo(-lado * .12, .8, 1));
    alcanca(B(`Bip01_${L}_UpperArm`), B(`Bip01_${L}_Forearm`), B(`Bip01_${L}_Hand`), alvo(pose.mao, lado), polo(-lado * .7, -1, -.1));
  }
  rig.updateMatrixWorld(true);
  const cabeca = (B('Bip01_Head') || pel).getWorldPosition(new THREE.Vector3()), v = new THREE.Vector3(), pecas = [];
  const paraVeiculo = (p) => { p.sub(P0).applyQuaternion(R).multiplyScalar(pose.esc); return p.set(p.z, p.y, -p.x); };
  for (const m of grupo.meshes){
    const src = m.geometry, pos = src.attributes.position, out = new Float32Array(pos.count * 3);
    for (let i = 0; i < pos.count; i++){ v.fromBufferAttribute(pos, i); m.applyBoneTransform(i, v); v.applyMatrix4(m.matrixWorld); paraVeiculo(v); out[i * 3] = v.x; out[i * 3 + 1] = v.y; out[i * 3 + 2] = v.z; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(out, 3)); g.setAttribute('uv', src.attributes.uv.clone()); if (src.index) g.setIndex(src.index.clone()); g.computeVertexNormals();
    pecas.push({ geo: g, mat: m.material });
  }
  if (pose.capacete){
    // capacete fechado com viseira escura, no lugar da cabeça do piloto
    const c = paraVeiculo(cabeca.clone().add(new THREE.Vector3(0, .1, .01).applyQuaternion(Ri)));
    const casco = new THREE.SphereGeometry(.132, 18, 14); casco.scale(1.14, 1.06, 1); casco.translate(c.x, c.y, c.z); pecas.push({ geo: casco, mat: std({ color: [0x15161a, 0x6e1014, 0xcfd2d6, 0x1c2e52][grupo.avatar % 4], roughness: .22, metalness: .25 }) });
    // viseira: uma fatia de esfera virada para a frente (na esfera do three.js o ângulo pi aponta para +x)
    const vis = new THREE.SphereGeometry(.1345, 16, 8, Math.PI * .68, Math.PI * .64, Math.PI * .36, Math.PI * .24); vis.scale(1.14, 1.06, 1); vis.translate(c.x, c.y, c.z); pecas.push({ geo: vis, mat: std({ color: 0x050607, roughness: .04, metalness: .8 }) });
    // baú de entrega em parte das motos: caixa lisa, sem marca
    if (grupo.avatar % 2 === 0){ const bau = new THREE.BoxGeometry(.46, .42, .46); bau.translate(-.52, .30, 0); pecas.push({ geo: bau, mat: std({ color: [0x9a1a16, 0x1f6b3a, 0x2a2c30][grupo.avatar % 3], roughness: .6 }) }); }
  }
  for (const [o, q, p] of ossos){ o.quaternion.copy(q); o.position.copy(p); } rig.updateMatrixWorld(true);
  return pecas;
}

// três pessoas diferentes para dirigir (roupa comum, nada de uniforme de cozinha ou hospital), cada uma nas três poses
export function fazMotoristas(people){
  const comum = new Set(['adulto', 'negócios', 'entrega', 'esporte']), nota = (x) => (x.uso === 'rua' || x.uso === 'social' ? 2 : 0) + (comum.has(x.tipo) ? 1 : 0), ordem = people.avatares.map((a, i) => i).sort((a, b) => nota(people.avatares[b]) - nota(people.avatares[a])).slice(0, 3);      // quem dirige veste roupa comum de rua ou social: uniforme, roupa de treino e traje tradicional não entram no sorteio de motorista e piloto enquanto houver alternativa
  const def = { carro: [], onibus: [], moto: [] };
  for (const a of ordem){ const g = people.groups.find((x) => x.avatar === a && x.idle) || people.groups.find((x) => x.avatar === a); for (const k of Object.keys(def)) def[k].push(sentar(g, POSES[k])); }
  return def;
}
