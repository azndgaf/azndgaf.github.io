// Liga pano.js numa pessoa do Gente (vestida por campo/personagem/jogo.js). Só este arquivo conhece o Three.js.
//   const pano = new PanoPessoa(raiz, { semente });          depois de vestePessoa e antes do primeiro quadro
//   vida.passo(dt, {...}); pano.passo(dt, { vento: Vector3 | [x,y,z], chuva: 0..1 });   sempre por último
import * as THREE from 'three';
import { preparaPano, pesosCabelo, pesosRoupa, Pano, OSSOS, N, SETORES, NIVEIS, iBarra, iManga, iTopo } from './pano.js';
// A mecha gira inteira: a largura dela acompanha a direção do fio, senão com vento forte vira uma corda chata.
const FUNC = `attribute vec4 aFio;uniform vec3 uFio[${N}],uRep[${SETORES * (NIVEIS + 1)}];
vec3 fD(int s,int k){return k<1?vec3(0.):uFio[s*${NIVEIS}+k-1];}
vec3 fioDe(vec4 w,vec3 p){vec3 topo=uFio[${iTopo}]*w.w;if(w.z<.001)return topo;int a=int(w.x),b=a==${SETORES - 1}?0:a+1;float f=fract(w.x);f=f*f*(3.-2.*f);int k=min(int(w.y),${NIVEIS - 1});float t=w.y-float(k);
vec3 d0=mix(fD(a,k),fD(b,k),f),d1=mix(fD(a,k+1),fD(b,k+1),f),r0=mix(uRep[a*${NIVEIS + 1}+k],uRep[b*${NIVEIS + 1}+k],f),r1=mix(uRep[a*${NIVEIS + 1}+k+1],uRep[b*${NIVEIS + 1}+k+1],f),d=mix(d0,d1,t),c=p-mix(r0,r1,t),e0=normalize(r1-r0+vec3(0.,-1e-4,0.)),e1=normalize(r1+d1-r0-d0+vec3(0.,-1e-4,0.));
float q=max(dot(e0,e1),-.6);vec3 v=cross(e0,e1),g=c*q+cross(v,c)+v*dot(v,c)/(1.+q)-c;return d+g*smoothstep(0.,1.,w.y)*w.z+topo;}`;
const FUNP = `attribute vec2 aPano;uniform vec3 uFio[${N}];uniform vec2 uOnda;
vec3 panoDe(vec2 w,vec3 p){if(w.x>99.)return uFio[${iManga}+int(w.x-99.5)]*w.y;float a=floor(w.x),f=w.x-a;f=f*f*(3.-2.*f);vec3 d=mix(uFio[${iBarra}+int(a)],uFio[${iBarra}+int(mod(a+1.,${SETORES}.))],f);
float o=sin(uOnda.x*11.+p.y*31.+w.x*4.4)*.6+sin(uOnda.x*17.3-p.y*19.+w.x*7.9)*.4;return (d*(w.y*w.y*.35+w.y*.65)+normalize(vec3(p.x,0.,p.z)+1e-5)*max(o,-.3)*uOnda.y*w.y);}`;
const poe = (s, u, tipo) => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + (tipo === 'cabelo' ? FUNC : FUNP)).replace('#include <skinning_vertex>', `#include <skinning_vertex>\ntransformed+=${tipo === 'cabelo' ? 'fioDe(aFio,transformed)' : 'panoDe(aPano,position)'};`); };
export class PanoPessoa {
  constructor(raiz, { semente = 1, preso = false } = {}) {
    this.raiz = raiz; const g = (n) => raiz.getObjectByName('Bip01_' + n.replace(' ', '_')) || raiz.getObjectByName('Bip01 ' + n), m = {}; raiz.traverse((o) => { if (o.isSkinnedMesh) { const k = o.material.name || o.name.replace(/_\d+$/, ''); m[k] ??= o; } });
    for (const o of raiz.children) if (o.isSkinnedMesh) m[o.name] ??= o;
    this.ossos = OSSOS.map(g); const falta = OSSOS.filter((_, i) => !this.ossos[i]); if (falta.length) throw new Error('pano: faltam ossos: ' + falta.join(', '));
    const qual = m.roupa || m.cabelo || m.cabeca, sk = qual.skeleton, B = new Float64Array(OSSOS.length * 16), t = new THREE.Matrix4();
    this.ossos.forEach((o, i) => { const k = sk.bones.indexOf(o); if (k >= 0) t.copy(sk.boneInverses[k]).invert(); else { raiz.updateMatrixWorld(true); t.copy(raiz.matrixWorld).invert().multiply(o.matrixWorld); } B.set(t.elements, i * 16); });
    const pos = (o) => o ? o.geometry.attributes.position.array : null, solto = m.roupa?.geometry.attributes._solto?.array;
    this.ficha = preparaPano({ cabelo: pos(m.cabelo), cabeca: pos(m.cabeca), roupa: pos(m.roupa), solto, ossos: B }); this.vivo = new Pano(this.ficha, { semente, preso });
    this.u = { uFio: { value: Array.from({ length: N }, () => new THREE.Vector3()) }, uRep: { value: Array.from({ length: SETORES * (NIVEIS + 1) }, () => new THREE.Vector3()) }, uOnda: { value: new THREE.Vector2() } }; this.M = new Float64Array(OSSOS.length * 16); this.inv = new THREE.Matrix3(); this.t = 0; this.w = [0, 0, 0];
    this.nuca = raiz.getObjectByName('Cabelo_Nuca') || raiz.getObjectByName('Cabelo Nuca'); this.franja = raiz.getObjectByName('Cabelo_Franja') || raiz.getObjectByName('Cabelo Franja'); this.nq = this.nuca?.quaternion.clone(); this.fq = this.franja?.quaternion.clone();
    if (m.cabelo) this._liga(m.cabelo, 'cabelo', 'aFio', pesosCabelo(this.ficha, pos(m.cabelo), pos(m.cabeca)), 4);
    if (m.roupa && solto) this._liga(m.roupa, 'roupa', 'aPano', pesosRoupa(this.ficha, pos(m.roupa), solto), 2);
  }
  _liga(o, tipo, nome, dados, n) {
    o.geometry.setAttribute(nome, new THREE.BufferAttribute(dados, n)); const m = o.material, antes = m.onBeforeCompile, chave = m.customProgramCacheKey(), u = this.u;
    m.onBeforeCompile = (s, r) => { antes.call(m, s, r); poe(s, u, tipo); }; m.customProgramCacheKey = () => chave + '+pano'; m.needsUpdate = true;
    const d = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: tipo === 'cabelo' ? m.map : null, alphaTest: tipo === 'cabelo' ? .3 : 0, side: THREE.DoubleSide }); // a sombra acompanha
    d.onBeforeCompile = (s) => poe(s, u, tipo); d.customProgramCacheKey = () => 'pano-sombra-' + tipo; o.customDepthMaterial = d;
  }
  passo(dt, { vento = null, chuva = 0 } = {}) {
    const R = this.raiz; if (this.nuca) this.nuca.quaternion.copy(this.nq); if (this.franja) this.franja.quaternion.copy(this.fq); R.userData.balanco?.uBal.value.set(0, 0, 0); R.userData.balanco?.uVe.value.set(0, 0, 0); // o que era de vida.js passa para cá
    R.updateMatrixWorld(true); for (let i = 0; i < this.ossos.length; i++) this.M.set(this.ossos[i].matrixWorld.elements, i * 16);
    const w = this.w; if (vento) { if (vento.isVector3) vento.toArray(w); else { w[0] = vento[0]; w[1] = vento[1]; w[2] = vento[2]; } } else w[0] = w[1] = w[2] = 0;
    const D = this.vivo.passo(dt, this.M, { vento: w, chuva }), U = this.u.uFio.value; this.inv.setFromMatrix4(R.matrixWorld).invert();
    for (let i = 0; i < N; i++) U[i].set(D[i * 3], D[i * 3 + 1], D[i * 3 + 2]).applyMatrix3(this.inv);
    const P = this.u.uRep.value, r = this.vivo.r0, z = this.vivo.raiz0, mi = this.mi ??= new THREE.Matrix4(); mi.copy(R.matrixWorld).invert(); for (let s = 0; s < SETORES; s++) { if (!this.ficha.compr[s]) continue; P[s * (NIVEIS + 1)].fromArray(z, s * 3).applyMatrix4(mi); for (let k = 0; k < NIVEIS; k++) P[s * (NIVEIS + 1) + k + 1].fromArray(r, (s * NIVEIS + k) * 3).applyMatrix4(mi); }
    const v = Math.hypot(w[0], w[2]); this.t = (this.t + dt * (.35 + v * .09)) % 1000; this.u.uOnda.value.set(this.t, Math.min(.011, v * .0011) * (1 - .85 * this.vivo.molhado));
  }
}
