// Carro de nos e hastes (mesma ideia dos simuladores de corpo mole). Autoria nossa.
// feixe carro.bin saida.bin vx vy obst param... ; tudo em metros, quilos, segundos. Frente = -y, cima = +z.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <chrono>
#include <cstring>
#include <algorithm>
using namespace std; typedef float F;
struct V{F x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,F s){return{a.x*s,a.y*s,a.z*s};} static inline F dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
struct Haste{int a,b;F L0,L,k,c,fy,rompe;int viva,tipo;};
int main(int n,char**v){
  FILE*f=fopen(v[1],"rb"); int N,B; fread(&N,4,1,f); fread(&B,4,1,f); vector<V>p(N),p0,vel(N),fo(N); vector<F>m(N); vector<int>g(N); fread(p.data(),12,N,f); fread(m.data(),4,N,f); fread(g.data(),4,N,f);
  vector<Haste>h(B); for(auto&q:h){ fread(&q.a,4,1,f);fread(&q.b,4,1,f);fread(&q.k,4,1,f);fread(&q.fy,4,1,f);fread(&q.rompe,4,1,f);fread(&q.tipo,4,1,f); V d=p[q.b]-p[q.a]; q.L0=q.L=sqrt(dot(d,d)); q.viva=1; F mr=m[q.a]*m[q.b]/(m[q.a]+m[q.b]); q.c=.045f*2*sqrt(q.k*mr);} fclose(f); p0=p;
  F vx=atof(v[3]),vy=atof(v[4]); const char*ob=v[5]; F a1=n>6?atof(v[6]):0,a2=n>7?atof(v[7]):0,a3=n>8?atof(v[8]):0; F T=n>9?atof(v[9]):.22f, dt=n>10?atof(v[10]):1e-4f; for(auto&q:vel)q={vx,vy,0};
  // obstaculo: parede y=a1 com normal +y | poste centro(a1,a2) raio a3 | bloco (carro) massa a3 vindo parado, face em y=a1, meia largura a2 em volta de x | lado: bloco em x
  bool par=!strcmp(ob,"parede"),pos=!strcmp(ob,"poste"),tr=!strcmp(ob,"tras"),la=!strcmp(ob,"lado"),qi=!strcmp(ob,"quina"),te=!strcmp(ob,"teto"); V bp={0,0,0},bv={0,0,0}; F bm=1100; F kc=6e5f; if(tr){bp.y=a1;bv.y=-a2;} if(la){bp.x=a1;bv.x=a2;} if(te){bp.z=a1;bv.z=-a2;}
  F E0=0; for(int i=0;i<N;i++)E0+=.5f*m[i]*dot(vel[i],vel[i]); F Fmax=0; int passos=T/dt; auto t0=chrono::steady_clock::now();
  const F cel=.055f; unordered_map<long long,vector<int>>gr; vector<pair<int,int>>pares; 
  for(int s=0;s<passos;s++){
    for(int i=0;i<N;i++)fo[i]={0,0,-9.81f*m[i]};
    for(auto&q:h){ if(!q.viva)continue; V d=p[q.b]-p[q.a]; F L=sqrt(dot(d,d))+1e-9f; V u=d*(1/L); F e=L-q.L; F fe=q.k*e;
      // plastico: passou do escoamento, o comprimento de repouso anda; endurece perto do fim do curso
      F r=q.L/q.L0, fy=q.fy*(r<.45f?1+ (0.45f-r)*14:1); if(fe>fy){ q.L=L-fy/q.k; fe=fy; } else if(fe<-fy){ q.L=L+fy/q.k; fe=-fy; }
      if(q.L>q.L0*(1+q.rompe)){ q.viva=0; continue; }
      F vr=dot(vel[q.b]-vel[q.a],u); F ft=fe+max(-fy,min(fy,q.c*vr)); V w=u*ft; fo[q.a]=fo[q.a]+w; fo[q.b]=fo[q.b]-w; }
    // contato entre pecas diferentes
    if(s%20==0){ gr.clear(); for(int i=0;i<N;i++){ long long k=((long long)floor(p[i].x/cel)+512)<<40|((long long)floor(p[i].y/cel)+512)<<20|((long long)floor(p[i].z/cel)+512); gr[k].push_back(i);} pares.clear();
      for(int i=0;i<N;i++){ long long a=floor(p[i].x/cel)+512,b=floor(p[i].y/cel)+512,c=floor(p[i].z/cel)+512; for(int dx=-1;dx<2;dx++)for(int dy=-1;dy<2;dy++)for(int dz=-1;dz<2;dz++){ auto it=gr.find((a+dx)<<40|(b+dy)<<20|(c+dz)); if(it==gr.end())continue; for(int j:it->second) if(j>i&&g[i]!=g[j]){ V d0=p0[i]-p0[j]; if(dot(d0,d0)>.0036f) pares.push_back({i,j}); } } } }
    for(auto&q:pares){ V d=p[q.second]-p[q.first]; F r2=dot(d,d); const F R=.040f; if(r2<R*R&&r2>1e-10f){ F r=sqrt(r2); V u=d*(1/r); F vr=dot(vel[q.second]-vel[q.first],u); F mm=min(m[q.first],m[q.second]); F ft=mm*2.0e6f*(R-r)*.4f-mm*700*vr; if(ft>0){ fo[q.first]=fo[q.first]-u*ft; fo[q.second]=fo[q.second]+u*ft; } } }
    V fb={0,0,0}; F Ft=0;
    auto toca=[&](int i,V nrm,F pen,V vo){ F kk=m[i]*1.2e6f; V vr=vel[i]-vo; F vn=dot(vr,nrm); F fn=kk*pen-m[i]*1500*vn; if(fn<0)fn=0; V vt=vr-nrm*vn; F s_=sqrt(dot(vt,vt))+1e-4f; V w=nrm*fn-vt*(min(.45f*fn,m[i]*2000*s_)/s_); fo[i]=fo[i]+w; fb=fb-w; Ft+=fn; };
    for(int i=0;i<N;i++){ V q=p[i]; if(q.z<.02f){ F pen=.02f-q.z; F fn=m[i]*4e5f*pen-m[i]*400*vel[i].z; if(fn>0){ fo[i].z+=fn; F s_=sqrt(vel[i].x*vel[i].x+vel[i].y*vel[i].y)+1e-3f; F at=min(.7f*fn,m[i]*1000*s_)/s_; fo[i].x-=vel[i].x*at; fo[i].y-=vel[i].y*at; } }
      if(par&&q.y<a1&&!(a3!=0&&(a3>0?q.x<a2:q.x>a2))) toca(i,{0,1,0},a1-q.y,{0,0,0});
      if(qi){ F ca=cos(a2),sa=sin(a2); V nn={sa,ca,0}; F d=(q.x)*nn.x+(q.y-a1)*nn.y; if(d<0)toca(i,nn,-d,{0,0,0}); }
      if(te&&q.z>.6f){ F sa=sin(a3),ca=cos(a3); F d=q.z*ca+q.x*sa-bp.z; if(d>0)toca(i,{-sa,0,-ca},d,bv); }
      if(pos){ F dx=q.x-a1,dy=q.y-a2,r=sqrt(dx*dx+dy*dy); if(r<a3)toca(i,{dx/r,dy/r,0},a3-r,{0,0,0}); }
      if(tr&&q.z>.28f&&q.z<.80f&&fabs(q.x-a3)<.80f){ F u=fabs(q.x-a3)/.80f; F rec=.11f*u*u*u+(q.z>.60f?(q.z-.60f)*1.1f:0)+(q.z<.36f?(.36f-q.z)*.8f:0); F d=q.y-bp.y-rec; if(d>0)toca(i,{0,-1,0},d,bv);} 
      if(la){ F s_=a2<0?1:-1; F u=fabs(q.y-a3)/.80f; F rec=.12f*u*u*u+(q.z>.60f?(q.z-.60f)*1.1f:0)+(q.z<.36f?(.36f-q.z)*.8f:0); F d=(q.x-bp.x)*s_-rec; if(d>0&&d<.5f&&u<1&&q.z>.26f&&q.z<.80f) toca(i,{-s_,0,0},d,bv); } }
    if(te){ bv.z+=(fb.z/bm-9.81f)*dt; bp.z+=bv.z*dt; }
    if(tr||la){ bv=bv+fb*(dt/bm); bp=bp+bv*dt; bv.z=0; bp.z=0; if(tr)bv.x=0; else bv.y=0; }
    Fmax=max(Fmax,Ft); for(int i=0;i<N;i++){ vel[i]=vel[i]+fo[i]*(dt/m[i]); F s2=dot(vel[i],vel[i]); if(s2>6400)vel[i]=vel[i]*(80/sqrt(s2)); p[i]=p[i]+vel[i]*dt; }
    if(s%(passos/8)==0){ F E=0; V c={0,0,0},vm={0,0,0}; F M=0; for(int i=0;i<N;i++){E+=.5f*m[i]*dot(vel[i],vel[i]);c=c+p[i]*m[i];vm=vm+vel[i]*m[i];M+=m[i];} fprintf(stderr,"t %.3f  v %.1f km/h  E %.1f kJ  F %.0f kN  y %.3f\n",s*dt,sqrt(dot(vm,vm))/M*3.6,E/1000,Ft/1000,c.y/M); }
  }
  double ms=chrono::duration<double,milli>(chrono::steady_clock::now()-t0).count(); int mor=0; for(auto&q:h)mor+=!q.viva; fprintf(stderr,"nos %d hastes %d rompidas %d  Fmax %.0f kN  %d passos em %.0f ms (%.3f ms por passo)\n",N,B,mor,Fmax/1000,passos,ms,ms/passos);
  f=fopen(v[2],"wb"); fwrite(&N,4,1,f); fwrite(p.data(),12,N,f); vector<int>vi(B); for(int i=0;i<B;i++)vi[i]=h[i].viva; fwrite(&B,4,1,f); fwrite(vi.data(),4,B,f); fclose(f); }
