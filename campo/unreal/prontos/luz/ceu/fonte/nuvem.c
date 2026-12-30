// Assa um céu de nuvem visto do chão, em volume, na meia esfera. Tudo nosso, sem foto e sem biblioteca.
//   gcc -O3 -march=native -ffast-math -fopenmp nuvem.c -o nuvem -lm ;  ./nuvem TIPO LARG ALT saida.raw
// u = azimute / 360 (0 = +X da casca, cresce para +Y) ; altura do ceu em graus = 90 * (1 - v)^(1/0.7)
// saida: 8 floats por ponto: luz do sol vinda de +X, +Y, -X, -Y (na altura LADO do tipo), de cima, ceu de cima, luz da cidade por baixo, cobertura
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float F;
#define N 128
static int PAS=260;
static F PW[N*N*N], WD[N*N*N], PL[N*N*N];
static inline unsigned h3(int x,int y,int z,int s){unsigned h=x*374761393u+y*668265263u+z*2147483647u+s*1274126177u;h=(h^(h>>13))*1274126177u;h^=h>>16;h*=2246822519u;return h^(h>>13);}
static inline F rnd(int x,int y,int z,int s){return (h3(x,y,z,s)&0xffffff)/16777216.f;}
static inline F sm(F t){return t*t*t*(t*(t*6-15)+10);}
static inline F lim(F x){return x<0?0:x>1?1:x;}
static inline F degrau(F a,F b,F x){x=lim((x-a)/(b-a));return x*x*(3-2*x);}
static inline F mist(F a,F b,F t){return a+(b-a)*t;}
static F grad(int x,int y,int z,int s,F a,F b,F c){unsigned h=h3(x,y,z,s)%12;static const signed char G[12][3]={{1,1,0},{-1,1,0},{1,-1,0},{-1,-1,0},{1,0,1},{-1,0,1},{1,0,-1},{-1,0,-1},{0,1,1},{0,-1,1},{0,1,-1},{0,-1,-1}};return G[h][0]*a+G[h][1]*b+G[h][2]*c;}
static F perlin(F x,F y,F z,int P,int s){int X=floorf(x),Y=floorf(y),Z=floorf(z);F a=x-X,b=y-Y,c=z-Z,u=sm(a),v=sm(b),w=sm(c),r[8];for(int i=0;i<8;i++){int dx=i&1,dy=(i>>1)&1,dz=i>>2;r[i]=grad(((X+dx)%P+P)%P,((Y+dy)%P+P)%P,((Z+dz)%P+P)%P,s,a-dx,b-dy,c-dz);}
  return mist(mist(mist(r[0],r[1],u),mist(r[2],r[3],u),v),mist(mist(r[4],r[5],u),mist(r[6],r[7],u),v),w);}
static F worley(F x,F y,F z,int P,int s){int X=floorf(x),Y=floorf(y),Z=floorf(z);F m=9;for(int k=-1;k<2;k++)for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){int a=((X+i)%P+P)%P,b=((Y+j)%P+P)%P,c=((Z+k)%P+P)%P;F dx=X+i+rnd(a,b,c,s)-x,dy=Y+j+rnd(a,b,c,s+7)-y,dz=Z+k+rnd(a,b,c,s+13)-z,d=dx*dx+dy*dy+dz*dz;if(d<m)m=d;}return 1-fminf(1,sqrtf(m));}
static void ruidos(){
#pragma omp parallel for schedule(dynamic,2)
  for(int k=0;k<N;k++)for(int j=0;j<N;j++)for(int i=0;i<N;i++){F x=(F)i/N,y=(F)j/N,z=(F)k/N,p=0,a=1,t=0;for(int o=0;o<6;o++){int f=4<<o;p+=a*perlin(x*f,y*f,z*f,f,o);t+=a;a*=.55f;}p=p/t;
    F w=worley(x*4,y*4,z*4,4,1)*.625f+worley(x*8,y*8,z*8,8,2)*.25f+worley(x*16,y*16,z*16,16,3)*.125f, d=worley(x*8,y*8,z*8,8,4)*.55f+worley(x*16,y*16,z*16,16,5)*.28f+worley(x*32,y*32,z*32,32,6)*.17f;
    F pn=lim(p*1.5f+.5f); PL[(k*N+j)*N+i]=pn; PW[(k*N+j)*N+i]=lim(mist(w,1,pn*.62f)*1.02f-.12f); WD[(k*N+j)*N+i]=d;}}
static inline F le(const F*V,F x,F y,F z){x*=N;y*=N;z*=N;int X=floorf(x),Y=floorf(y),Z=floorf(z);F a=x-X,b=y-Y,c=z-Z;X&=N-1;Y&=N-1;Z&=N-1;int X1=(X+1)&(N-1),Y1=((Y+1)&(N-1))*N,Z1=((Z+1)&(N-1))*N*N;Y*=N;Z*=N*N;
  return mist(mist(mist(V[Z+Y+X],V[Z+Y+X1],a),mist(V[Z+Y1+X],V[Z+Y1+X1],a),b),mist(mist(V[Z1+Y+X],V[Z1+Y+X1],a),mist(V[Z1+Y1+X],V[Z1+Y1+X1],a),b),c);}
// ruido grande sem repetir: duas leituras giradas e em escalas que nao casam
static inline F grande(F x,F y,F e,F s){F a=le(PL,x*e+s,y*e+s*.7f,s*.31f),X=.819f*x-.574f*y,Y=.574f*x+.819f*y,b=le(PL,X*e*1.73f+.4f+s,Y*e*1.73f+.1f,s*.77f+.5f);return a*.6f+b*.4f;}
typedef struct{F b,t,cob,sig,forma,mordida,det,longe,passo,lado,seco;int tipo;} Q;      // km
static Q q; static _Thread_local F LG=0;   // LG: quilometros ate a camera, tira o detalhe miudo do longe
// densidade de uma camada de cumulo: fundo reto, topo em couve
static inline F cumulo(F x,F y,F z,F b,F t,F cob,F e,F mord,F ed,int fino,F sem){
  if(z<b-.06f||z>t)return 0; F g=grande(x,y,.055f,sem),c=lim(cob+(g-.5f)*1.5f); F cel=le(PW,x*.17f+sem,y*.17f,.37f+sem); c=lim(c*1.05f+(cel-.62f)*.75f*(1-fabsf(c-.5f)*1.2f)); if(c<=.02f)return 0;
  F T=b+(t-b)*(.25f+.75f*c), h=(z-b)/(T-b); if(h>1)return 0; F perfil=degrau(-.03f,.07f,h)*(1-degrau(.45f,1.f,h)*.95f);
  F s=le(PW,x*e,y*e,z*e*1.15f+sem)*.72f+le(PW,(.8f*x-.6f*y)*e*2.17f,(.6f*x+.8f*y)*e*2.17f,z*e*2.3f)*.28f, d=(s*perfil-(1-c)*.92f)/(.08f+.92f*c)*1.55f; if(d<=0)return 0; if(d>1)d=1;
  mord*=1-degrau(12,55,LG)*.9f; if(fino){F w=le(WD,x*ed+z*.13f,y*ed,z*ed)*.62f+le(WD,(.6f*x+.8f*y)*ed*3.1f,(-.8f*x+.6f*y)*ed*3.1f,z*ed*3.1f)*.38f; w=mist(1-w,w,lim(h*4)); d=(d-w*mord*(1-d*.75f))/(1-w*mord*.55f);} return d>0?d*mist(.55f,1.15f,lim(h*1.6f)):0;}
// fiapo de gelo: fibra comprida no rumo do vento, penteada e com gancho na ponta. Ruido exato, sem grade
static inline F p2(F x,F y,int k){return perlin(x,y,.37f+k*.21f,4096,40+k)*1.25f+.5f;}
static inline F fiapo(F x,F y,F z,F b,F t,F cob,F sem){if(z<b||z>t)return 0;int k=(int)(sem*100);F h=(z-b)/(t-b),X=.906f*x+.423f*y,Y=-.423f*x+.906f*y;Y+=(p2(X*.035f,Y*.05f,k)-.5f)*7.f+(1-h)*(1-h)*1.8f;X+=(p2(X*.03f,Y*.06f,k+1)-.5f)*9;
  F f=p2(X*.05f,Y*.42f,k+4)*.36f+p2(X*.11f,Y*1.1f,k+5)*.28f+p2(X*.24f,Y*2.6f,k+6)*.2f+p2(X*.6f,Y*5.5f,k+7)*.16f;
  F m=p2(X*.030f,Y*.085f,k+2)*.55f+p2(X*.085f,Y*.24f,k+3)*.45f+(f-.5f)*.75f,c=lim((m-(1-cob))*1.7f);if(c<=0)return 0;return c*c*(.25f+1.1f*lim((f-.33f)*2.6f))*1.5f*sinf(3.1416f*h);}
// lençol: camada cheia, com gomo por baixo
static inline F lencol(F x,F y,F z,F b,F t,F cob,F rel,int fino,F sem){F g=grande(x,y,.045f,sem),c1=le(PW,x*.115f+sem,y*.115f,.21f),c2=le(PW,(.8f*x+.6f*y)*.29f,(-.6f*x+.8f*y)*.29f+sem,.63f);F B=b+(t-b)*rel*(1-(c1*.62f+c2*.38f))*1.15f+(g-.5f)*(t-b)*.5f,T=t-(t-b)*.25f*(1-g);if(z<B-.05f||z>T)return 0;F h=(z-B)/fmaxf(.05f,T-B);F fura=lim((cob-(1-g)*.75f-(1-c1)*.35f)*4+.35f);if(fura<=0)return 0;
  F d=degrau(-.12f,.30f,h)*(1-degrau(.7f,1,h))*fura*(.35f+.65f*le(PW,x*.31f,y*.31f,z*.6f+sem));if(fino){F w=le(WD,x*.62f,y*.62f,z*.9f)*.6f+le(WD,x*1.9f,y*1.9f+sem,z*2.1f)*.4f;d-=w*.42f*(1-d)*(1-lim(h*1.4f)*.6f);}return d>0?d*1.2f:0;}
static inline F dens(F x,F y,F z,int fino){
  switch(q.tipo){
  case 0: return fiapo(x,y,z,7.6f,8.5f,.55f,.11f)*.05f+cumulo(x,y,z,1.25f,1.85f,.20f,.30f,.5f,1.2f,fino,.63f);                          // limpo com fiapo
  case 1: return cumulo(x,y,z,1.15f,2.75f,.335f,.25f,.55f,.95f,fino,.27f)+(z>7?fiapo(x,y,z,8.f,8.8f,.44f,.42f)*.04f:0);                  // algodao de verao
  case 2: return lencol(x,y,z,.85f,1.85f,1.3f,.95f,fino,.18f);                                                                        // nublado com relevo
  case 3: { x-=40;y-=70; F r=sqrtf(x*x+y*y)+1e-3f, ax=(x*.94f+y*.34f)/r, D=mist(60,4.6f,degrau(-.35f,.75f,ax))+(grande(x,y,.11f,.9f)-.5f)*5; F k=1-degrau(D-1.6f,D+1.2f,r); if(k<=0&&z<6)return 0;      // chumbo; a fresta fica para o lado +X
      F a=lencol(x,y,z,.55f,2.5f,1.7f,.80f,fino,.52f)*k, f=z<1.f?cumulo(x*1.1f,y*.8f,z,.34f,.85f,.44f,.42f,.6f,1.5f,fino,.71f)*.8f*k:0; return a>f?a:f; }
  case 4: { F a=fiapo(x,y,z,7.4f,8.4f,.60f,.35f)*.05f; if(z>3.2f&&z<4.7f){F X=.77f*x+.64f*y,Y=-.64f*x+.77f*y,o=.5f+.5f*sinf(X*2.1f+(le(PL,x*.05f,y*.05f,.3f)-.5f)*16);a+=cumulo(X*1.9f,Y*1.05f,z,3.4f,4.5f,.36f,.36f,.5f,1.3f,fino,.83f)*(.45f+.55f*o)*.55f;} return a+(z<2.6f?cumulo(x,y,z,1.3f,2.4f,.19f,.24f,.5f,.9f,fino,.05f):0); }      // fogo de fim de tarde
  default: return lencol(x,y,z,.8f,1.5f,.80f,.85f,fino,.66f); } }                                                                        // noite de cidade, com buraco
static void tipo(int k){Q T[6]={{1.2f,8.5f,0,55,0,0,0,110,.10f,22,0,0},{1.1f,8.8f,0,34,0,0,0,90,.07f,24,0,1},{.6f,1.9f,0,8.5f,0,0,0,60,.05f,24,0,2},{.32f,2.55f,0,9,0,0,0,70,.06f,14,0,3},{1.25f,8.4f,0,42,0,0,0,120,.08f,3.5f,0,4},{.6f,1.55f,0,11,0,0,0,60,.05f,24,0,5}};q=T[k];}
static inline F espalha(F t){return (expf(-t)+.5f*expf(-t*.28f)+.27f*expf(-t*.07f))*.565f;}      // luz que rebate muitas vezes dentro da nuvem
static F tau(F x,F y,F z,const F*d,F ini,F cresce,int n){F s=0,p=ini,a=ini*.5f;for(int i=0;i<n;i++){F X=x+d[0]*a,Y=y+d[1]*a,Z=z+d[2]*a;if(Z>q.t||Z<q.b)break;s+=dens(X,Y,Z,i<2)*p;a+=p*.5f;p*=cresce;a+=p*.5f;}return s*q.sig;}
int main(int c,char**a){int K=atoi(a[1]),W=atoi(a[2]),H=atoi(a[3]);F v0=0;if(c>5)PAS=atoi(a[5]);ruidos();tipo(K);F*O=calloc((size_t)W*H*8,4);F e=q.lado*.0174533f,D[5][3]={{cosf(e),0,sinf(e)},{0,cosf(e),sinf(e)},{-cosf(e),0,sinf(e)},{0,-cosf(e),sinf(e)},{.12f,.08f,.989f}};const F R=6371;
#pragma omp parallel for schedule(dynamic,2)
  for(int j=0;j<H;j++)for(int i=0;i<W;i++){F az=(i+.5f)/W*6.2831853f,el=1.5707963f*powf(1-(j+.5f)/H,1/.7f),d[3]={cosf(el)*cosf(az),cosf(el)*sinf(az),sinf(el)};F cs=cosf(el),sn=d[2];
    #define ATE(h) (2*(h)/(sn+sqrtf(sn*sn+2*cs*cs*(h)/R)))
    F s0=ATE(q.b),s1=ATE(q.t);if(s1>q.longe)s1=q.longe;F T=1,A[7]={0};unsigned r=h3(i,j,3,9);F jt=(r&0xffff)/65536.f,s=s0;int vazio=0;
    F ps=fmaxf(q.passo,(s1-s0)/PAS);if(s0<s1)for(s=s0+ps*jt;s<s1&&T>.012f;){LG=s;F z=s*sn+s*s*cs*cs/(2*R),x=d[0]*s+40,y=d[1]*s+70;if(K==0||K==1||K==4){F g0=K==4?4.75f:K==0?1.95f:2.85f,g1=K==1?8.f:7.4f;if(K==0)g1=7.6f;if(z>g0&&z<g1){s=ATE(g1)+ps*.3f;if(s>=s1)break;continue;}if(K==4&&z>2.45f&&z<3.4f){s=ATE(3.4f)+ps*.3f;continue;}}
      F p=ps*(z>7?2.2f:1)*fmaxf(1,s*.012f);F n=dens(x,y,z,1);if(n>.0008f){F ext=n*q.sig,al=1-expf(-ext*p),w=T*al;F li=.10f*fmaxf(1,s*.02f);for(int k=0;k<5;k++){F t=tau(x,y,z,D[k],li*(z>7?2:1),1.75f,6);A[k]+=w*espalha(t)*(1-.35f*expf(-ext*.25f)*(z<7));}
        static const F U[3]={0,0,1},B[3]={0,0,-1};F tu=tau(x,y,z,U,.12f,1.9f,4),tb=tau(x,y,z,B,.08f,1.9f,4);A[5]+=w*(.18f+.82f*expf(-tu*.30f));A[6]+=w*(.12f+.88f*expf(-tb*.45f));T*=1-al;}
      s+=p;}
    F al=1-T;F*o=O+((size_t)j*W+i)*8;if(al>1e-4f)for(int k=0;k<7;k++)o[k]=A[k]/al;if(al>.985f)al=1;o[7]=al;}
  FILE*f=fopen(a[4],"wb");fwrite(O,4,(size_t)W*H*8,f);fclose(f);return 0;}
