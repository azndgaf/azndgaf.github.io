// assa.c: simula fumaça e fogo em 3D e grava os quadros numa textura (8 x 8 quadros). Roda uma vez, fora do jogo.
//   gcc -O3 -march=native -ffast-math -fopenmp assa.c -lm -o /tmp/assa && /tmp/assa fumaca /tmp/fumaca.raw && /tmp/assa fogo /tmp/fogo.raw && python3 assa.py
// fumaca: R = luz da direita, G = luz da esquerda, B = luz de cima, A = quanto tapa.   fogo: R = brilho, G = calor, B = fuligem, A = 255
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 112
#define S 128
#define I(x,y,z) ((z)*N*N+(y)*N+(x))
typedef float F; static F *u,*v,*w,*u0,*v0,*w0,*d,*d0,*t,*t0,*p,*p0,*dv,*cx,*cy,*cz,*cm; static F *al(){ return calloc(N*N*N,sizeof(F)); }
static inline F lim(F x,F a,F b){ return x<a?a:x>b?b:x; }
static inline F am(const F*a,F x,F y,F z){ x=lim(x,0,N-1.001f); y=lim(y,0,N-1.001f); z=lim(z,0,N-1.001f); int i=x,j=y,k=z; F a1=x-i,b=y-j,c=z-k; const F*q=a+I(i,j,k);
  return ((q[0]*(1-a1)+q[1]*a1)*(1-b)+(q[N]*(1-a1)+q[N+1]*a1)*b)*(1-c)+((q[N*N]*(1-a1)+q[N*N+1]*a1)*(1-b)+(q[N*N+N]*(1-a1)+q[N*N+N+1]*a1)*b)*c; }
static F *tA,*tB;
static void leva(F*o,const F*a,F dt){ // MacCormack com limite: guarda o detalhe fino
#pragma omp parallel for
  for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){ int i=I(x,y,z); tA[i]=am(a,x-dt*u0[i],y-dt*v0[i],z-dt*w0[i]); }
#pragma omp parallel for
  for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){ int i=I(x,y,z); F b=am(tA,x+dt*u0[i],y+dt*v0[i],z+dt*w0[i]); F r=tA[i]+.5f*(a[i]-b); F X=lim(x-dt*u0[i],0,N-1.001f),Y=lim(y-dt*v0[i],0,N-1.001f),Z=lim(z-dt*w0[i],0,N-1.001f); const F*q=a+I((int)X,(int)Y,(int)Z); F mi=1e9,ma=-1e9; int of[8]={0,1,N,N+1,N*N,N*N+1,N*N+N,N*N+N+1}; for(int e=0;e<8;e++){ F s=q[of[e]]; if(s<mi)mi=s; if(s>ma)ma=s; } o[i]=(r<mi||r>ma)?tA[i]:r; } }
static void redemoinho(F e,F dt){
#pragma omp parallel for
  for(int z=1;z<N-1;z++)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++){ int i=I(x,y,z); cx[i]=.5f*(w[i+N]-w[i-N]-v[i+N*N]+v[i-N*N]); cy[i]=.5f*(u[i+N*N]-u[i-N*N]-w[i+1]+w[i-1]); cz[i]=.5f*(v[i+1]-v[i-1]-u[i+N]+u[i-N]); cm[i]=sqrtf(cx[i]*cx[i]+cy[i]*cy[i]+cz[i]*cz[i]); }
#pragma omp parallel for
  for(int z=2;z<N-2;z++)for(int y=2;y<N-2;y++)for(int x=2;x<N-2;x++){ int i=I(x,y,z); F a=cm[i+1]-cm[i-1],b=cm[i+N]-cm[i-N],c=cm[i+N*N]-cm[i-N*N],l=1.f/(sqrtf(a*a+b*b+c*c)+1e-5f); a*=l;b*=l;c*=l; u[i]+=dt*e*(b*cz[i]-c*cy[i]); v[i]+=dt*e*(c*cx[i]-a*cz[i]); w[i]+=dt*e*(a*cy[i]-b*cx[i]); } }
static void incompressivel(int it,int topo){
#pragma omp parallel for
  for(int z=1;z<N-1;z++)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++){ int i=I(x,y,z); dv[i]=.5f*(u[i+1]-u[i-1]+v[i+N]-v[i-N]+w[i+N*N]-w[i-N*N]); }
  for(int k=0;k<it;k++){
#pragma omp parallel for
    for(int z=1;z<N-1;z++)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++){ int i=I(x,y,z); p0[i]=(p[i-1]+p[i+1]+p[i-N]+p[i+N]+p[i-N*N]+p[i+N*N]-dv[i])/6.f; }
    F*q=p;p=p0;p0=q; for(int z=0;z<N;z++)for(int x=0;x<N;x++){ p[I(x,0,z)]=p[I(x,1,z)]; p[I(x,N-1,z)]=0; } }
#pragma omp parallel for
  for(int z=1;z<N-1;z++)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++){ int i=I(x,y,z); u[i]-=.5f*(p[i+1]-p[i-1]); v[i]-=.5f*(p[i+N]-p[i-N]); w[i]-=.5f*(p[i+N*N]-p[i-N*N]); }
  for(int z=0;z<N;z++)for(int x=0;x<N;x++) if(v[I(x,0,z)]<0||1) v[I(x,0,z)]=0; }
static F h3(int x,int y,int z){ unsigned q=x*374761393u+y*668265263u+z*2147483647u; q=(q^(q>>13))*1274126177u; return ((q^(q>>16))&0xffffff)/16777215.f; }
static F ru(F x,F y,F z){ int i=floorf(x),j=floorf(y),k=floorf(z); F a=x-i,b=y-j,c=z-k; a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);
#define H(e,f,g) h3(i+e,j+f,k+g)
  return ((H(0,0,0)*(1-a)+H(1,0,0)*a)*(1-b)+(H(0,1,0)*(1-a)+H(1,1,0)*a)*b)*(1-c)+((H(0,0,1)*(1-a)+H(1,0,1)*a)*(1-b)+(H(0,1,1)*(1-a)+H(1,1,1)*a)*b)*c; }
static F fb(F x,F y,F z){ return ru(x,y,z)*.5f+ru(x*2.1f,y*2.1f,z*2.1f)*.28f+ru(x*4.3f,y*4.3f,z*4.3f)*.15f+ru(x*8.7f,y*8.7f,z*8.7f)*.07f; }
static void passo(F dt,F red,int it){ F*q; 
#define T(a,b) q=a;a=b;b=q;
  T(u,u0) T(v,v0) T(w,w0) T(d,d0) T(t,t0) leva(u,u0,dt); leva(v,v0,dt); leva(w,w0,dt); leva(d,d0,dt); leva(t,t0,dt); redemoinho(red,dt); incompressivel(it,1); }
static unsigned char *img; static void poe(int qd,int x,int y,F r,F g,F b,F a){ int X=(qd%8)*S+x,Y=(qd/8)*S+y; unsigned char*o=img+(Y*8*S+X)*4; o[0]=lim(r,0,1)*255+.5f;o[1]=lim(g,0,1)*255+.5f;o[2]=lim(b,0,1)*255+.5f;o[3]=lim(a,0,1)*255+.5f; }
int main(int c,char**a){ F**L[]={&u,&v,&w,&u0,&v0,&w0,&d,&d0,&t,&t0,&p,&p0,&dv,&cx,&cy,&cz,&cm,&tA,&tB}; for(int i=0;i<19;i++) *L[i]=al(); img=calloc(64*S*S,4); int fogo=!strcmp(a[1],"fogo"); F m=N/2.f;
  if(!fogo){ // um novelo: nasce denso e enrolado, cresce e desfia
    for(int z=1;z<N-1;z++)for(int y=1;y<N-1;y++)for(int x=1;x<N-1;x++){ F X=(x-m)/N,Y=(y-m)/N,Z=(z-m)/N,r=sqrtf(X*X+Y*Y+Z*Z),n=fb(X*7+9,Y*7+3,Z*7+5); int i=I(x,y,z); F q=lim((.245f+.20f*(n-.5f)-r)*26,0,1); d[i]=q*(.7f+.6f*n); t[i]=q; F s=9; u[i]=(fb(X*s+1,Y*s+40,Z*s)-.5f)*34*q+X*46*q; v[i]=(fb(X*s+21,Y*s,Z*s+7)-.5f)*34*q+Y*40*q; w[i]=(fb(X*s,Y*s+9,Z*s+31)-.5f)*34*q+Z*46*q; }
    incompressivel(60,1); F *lr=al(),*ll=al(),*lt=al();
    for(int qd=0;qd<64;qd++){ // luz
      F k=.19f; 
#pragma omp parallel for
      for(int z=0;z<N;z++){ for(int y=0;y<N;y++){ F s=0; for(int x=N-1;x>=0;x--){ int i=I(x,y,z); s+=d[i]; lr[i]=.86f*expf(-k*s)+.14f*expf(-k*.22f*s); } s=0; for(int x=0;x<N;x++){ int i=I(x,y,z); s+=d[i]; ll[i]=.86f*expf(-k*s)+.14f*expf(-k*.22f*s); } } for(int x=0;x<N;x++){ F s=0; for(int y=N-1;y>=0;y--){ int i=I(x,y,z); s+=d[i]; lt[i]=.86f*expf(-k*s)+.14f*expf(-k*.22f*s); } } }
      F my=0,ms=0; for(int z=0;z<N;z++)for(int y=0;y<N;y++)for(int x=0;x<N;x++){ F q=d[I(x,y,z)]; my+=q*y; ms+=q; } my=my/(ms+1e-6f)-m;
#pragma omp parallel for
      for(int y=0;y<S;y++)for(int x=0;x<S;x++){ F X=(x+.5f)/S*N-.5f,Y=(S-1-y+.5f)/S*N-.5f+my,T=1,R=0,G=0,B=0; for(int z=0;z<N;z++){ F q=am(d,X,Y,z); if(q<.002f) continue; F e=1-expf(-q*.17f); R+=T*e*am(lr,X,Y,z); G+=T*e*am(ll,X,Y,z); B+=T*e*am(lt,X,Y,z); T*=1-e; } F A=1-T; F rx=(x+.5f)/S*2-1,ry=(y+.5f)/S*2-1,bo=lim((1-sqrtf(rx*rx+ry*ry))*7,0,1); F ia=A>1e-4f?1/A:0; poe(qd,x,y,R*ia,G*ia,B*ia,A*bo); }
      for(int s=0;s<2;s++){ F dt=.5f; for(int i=0;i<N*N*N;i++){ v[i]+=dt*t[i]*.10f; F q=1-dt*.012f; u[i]*=q;v[i]*=q;w[i]*=q; d[i]=fmaxf(0,d[i]*(1-dt*.010f)-dt*.0022f); t[i]*=1-dt*.03f; } passo(dt*.42f,.42f,28); } fprintf(stderr,"."); } }
  else { int G=80; unsigned char *tmp=calloc(G*S*S,3); F tt=0; int aq=130;
    for(int qd=-aq;qd<G;qd++){ for(int s=0;s<2;s++){ F dt=.5f; tt+=dt;
#pragma omp parallel for
        for(int z=1;z<N-1;z++)for(int y=1;y<9;y++)for(int x=1;x<N-1;x++){ F X=(x-m)/N,Z=(z-m)/N,r=sqrtf(X*X*1.0f+Z*Z*1.5f),n=fb(X*11+3,tt*.11f,Z*11+8),q=lim((.21f*(.5f+n)-r)*22,0,1)*lim((9-y)/3.f,0,1); int i=I(x,y,z); if(q>0){ t[i]=fmaxf(t[i],q*(.75f+.5f*n)); d[i]=fmaxf(d[i],q); u[i]+=dt*(fb(X*9,tt*.13f,Z*9+50)-.5f)*1.6f*q; w[i]+=dt*(fb(X*9+70,tt*.13f,Z*9)-.5f)*1.6f*q; } }
#pragma omp parallel for
        for(int i=0;i<N*N*N;i++){ F T=t[i]; v[i]+=dt*T*1.05f; t[i]=fmaxf(0,T-dt*(.0065f+.026f*T*T*T*T+.012f*(1-T)*(T>0.02f))); d[i]=fmaxf(0,d[i]-dt*.012f); F q=1-dt*.010f; u[i]*=q;v[i]*=q;w[i]*=q; }
        passo(dt,.36f,26); }
      if(qd<0){ if(qd%10==0) fprintf(stderr,","); continue; }
#pragma omp parallel for
      for(int y=0;y<S;y++)for(int x=0;x<S;x++){ F X=(x+.5f)/S*N-.5f,Y=(S-1-y+.5f)/S*N+1.f,E=0,H=0,T=1,A=1; for(int z=0;z<N;z++){ F q=am(t,X,Y,z); if(q>.06f){ F e=lim((q-.16f)*1.9f,0,1); e*=e; E+=A*e*.085f; H+=A*e*.085f*q; A*=1-e*.030f; } F dd=am(d,X,Y,z); T*=1-lim(dd*.05f*(1-q),0,1); } F bx=lim((1-fabsf((x+.5f)/S*2-1))*9,0,1)*lim((y+.5f)/S*9,0,1); H=E>1e-4f?H/E:0; E*=bx; unsigned char*o=tmp+(qd*S*S+y*S+x)*3; o[0]=lim(sqrtf(E*.55f),0,1)*255; o[1]=lim(H,0,1)*255; o[2]=lim((1-T)*bx,0,1)*255; }
      fprintf(stderr,"."); }
    for(int qd=0;qd<64;qd++)for(int y=0;y<S;y++)for(int x=0;x<S;x++){ F k=qd<16?(qd+.5f)/16.f:1; unsigned char*A=tmp+(qd*S*S+y*S+x)*3,*B=qd<16?tmp+((qd+64)*S*S+y*S+x)*3:A; F q[3]; for(int e=0;e<3;e++) q[e]=(A[e]*k+B[e]*(1-k))/255.f; poe(qd,x,y,q[0],q[1],q[2],1); } }
  FILE*f=fopen(a[2],"wb"); fwrite(img,4,64*S*S,f); fclose(f); fprintf(stderr,"\n"); }
