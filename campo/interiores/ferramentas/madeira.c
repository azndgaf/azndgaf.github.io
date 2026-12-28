// Desenha madeira a partir do corte de um tronco: anel de crescimento, fibra, poro e raio. Sai em 4 mapas de N x N (brilho, normal x, normal y, rugosidade), um embaixo do outro.
// gcc -O3 -march=native -ffast-math madeira.c -lm -o madeira && ./madeira 0|1 semente saida.gray      (0 = corte radial, veio reto; 1 = corte tangencial, veio de catedral)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 1024
#define B 160
#define G (N+B)
static float H[G][G], L[G][G], R[G][G], S[G][G], O[G][G];
static unsigned h2(int x,int y,int s){ unsigned h=x*374761393u+y*668265263u+s*2246822519u; h=(h^(h>>13))*1274126177u; return h^(h>>16); }
static float rn(int x,int y,int s){ return (h2(x,y,s)&0xffffff)/16777215.f; }
static float vn(float x,float y,int s){ int i=floorf(x),j=floorf(y); float a=x-i,b=y-j; a=a*a*a*(a*(a*6-15)+10); b=b*b*b*(b*(b*6-15)+10); float p=rn(i,j,s),q=rn(i+1,j,s),r=rn(i,j+1,s),t=rn(i+1,j+1,s); return p+(q-p)*a+(r-p)*b+(p-q-r+t)*a*b; }
static float fb(float x,float y,int s){ return vn(x,y,s)*.55f+vn(x*2.03f,y*2.03f,s+1)*.27f+vn(x*4.1f,y*4.1f,s+2)*.13f+vn(x*8.3f,y*8.3f,s+3)*.05f; }
static unsigned se; static float ra(void){ se=se*1664525u+1013904223u; return (se>>8)/16777216.f; }
static float ss(float a,float b,float x){ x=(x-a)/(b-a); x=x<0?0:x>1?1:x; return x*x*(3-2*x); }
int main(int c,char**v){ int tipo=atoi(v[1]),s=atoi(v[2]); se=s*77+5; const float M=.5f; // metros no quadro
  for(int j=0;j<G;j++) for(int i=0;i<G;i++){ float u=i*M/N, w=j*M/N; float on=(fb(u*2.2f,w*5,s)-.5f)*.030f+(fb(u*7,w*22,s+9)-.5f)*.004f, r;
    if(tipo){ float d=.018f+.055f*fb(u*1.6f,w*1.1f,s+20); float x=w-.27f+on*1.6f; r=sqrtf(x*x*1.0f+d*d)*1.0f+.012f*(u-.25f); } else r=w+on+.02f*sinf(u*3+s);
    float esp=tipo?.0062f:.0044f; float k=r/esp+1.4f*fb(r*40,3.3f,s+31); float f=k-floorf(k); int an=floorf(k); float tom=.35f+.65f*rn(an,7,s+4); float ane=powf(f,3.2f)*(1-ss(.94f,1.f,f))*tom;
    float fi=(vn(u*9,w*1500,s+40)-.5f)*.6f+(vn(u*25,w*3000,s+41)-.5f)*.4f+(vn(u*4,w*420,s+42)-.5f)*.7f; float man=fb(u*3,w*12,s+50)-.5f;
    float lu=.60f-.34f*ane*(tipo?1.f:.75f)+.13f*fi+.22f*man+.10f*(fb(u*1.3f,w*60,s+60)-.5f); 
    float cha=0; if(!tipo){ cha=ss(.60f,.78f,vn(u*70,w*260,s+70))*ss(.35f,.65f,fb(u*8,w*9,s+71)); lu+=.07f*cha; } // raio medular
    L[j][i]=lu; H[j][i]=-.18f*ane+.10f*fi; R[j][i]=.50f+.10f*ane-.10f*cha+.05f*fi; O[j][i]=f; }
  // poros: risquinhos escuros no sentido da fibra, mais juntos no começo do anel
  int np=tipo?52000:44000; for(int k=0;k<np;k++){ float x=ra()*G,y=ra()*G; if(O[(int)y][(int)x]>.55f && ra()<.75f) continue; float l=(3+18*ra()*ra())*N/M*.0006f+2, a=.35f+.55f*ra(), e=.45f+.5f*ra(), di=(ra()-.5f)*.03f; for(float t=-l;t<=l;t+=.7f){ float X=x+t,Y=y+t*di,w=a*(1-t*t/(l*l)); int i0=X,j0=Y; for(int j=j0-1;j<=j0+2;j++) for(int i=i0;i<=i0+1;i++){ if(i<0||j<0||i>=G||j>=G) continue; float d=(j-Y)/e; float q=w*expf(-d*d)*(1-fabsf(i-X)*.5f); if(q>0&&q>S[j][i]) S[j][i]=q; } } }
  for(int j=0;j<G;j++) for(int i=0;i<G;i++){ float p=S[j][i]; L[j][i]-=.30f*p; H[j][i]-=1.1f*p; R[j][i]+=.28f*p; }
  // emenda: mistura cruzada nas bordas
  float (*T[3])[G]={L,H,R}; for(int t=0;t<3;t++){ float (*A)[G]=T[t]; double m=0; for(int j=0;j<G;j++) for(int i=0;i<G;i++) m+=A[j][i]; m/=G*(double)G;
    for(int j=0;j<B;j++){ float w=(j+.5f)/B,a=sqrtf(w),b=sqrtf(1-w); for(int i=0;i<G;i++) A[j][i]=m+(A[j][i]-m)*a+(A[j+N][i]-m)*b; } for(int i=0;i<B;i++){ float w=(i+.5f)/B,a=sqrtf(w),b=sqrtf(1-w); for(int j=0;j<G;j++) A[j][i]=m+(A[j][i]-m)*a+(A[j][i+N]-m)*b; } }
  FILE*f=fopen(v[3],"wb"); unsigned char*o=malloc(N*N*4); 
  #define U8(x) ((x)<0?0:(x)>1?255:(unsigned char)((x)*255+.5f))
  double m=0; for(int j=0;j<N;j++) for(int i=0;i<N;i++) m+=L[j][i]; m/=N*(double)N;
  for(int j=0;j<N;j++) for(int i=0;i<N;i++){ int k=j*N+i; float hx=H[j][(i+1)%N]-H[j][(i+N-1)%N], hy=H[(j+1)%N][i]-H[(j+N-1)%N][i]; float nx=-hx*.55f, ny=-hy*.55f; float l=1/sqrtf(1+nx*nx+ny*ny); o[k]=U8(L[j][i]-m+.5f); o[N*N+k]=U8(nx*l*.5f+.5f); o[2*N*N+k]=U8(ny*l*.5f+.5f); o[3*N*N+k]=U8(R[j][i]); }
  fwrite(o,1,N*N*4,f); fclose(f); return 0; }
