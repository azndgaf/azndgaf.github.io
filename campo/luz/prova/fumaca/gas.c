// Simulador de gás da Luz: ar incompressível em malha deslocada, empuxo em escala real, combustão com expansão, vorticidade e pressão por multigrade.
// gcc -O3 -march=native -ffast-math -fopenmp gas.c -o gas -lm ; ./gas motor|chama|jato saida.raw NX NY NZ quadros
// Unidades: metro, segundo, calor = (T - Tar)/Tar. Sai por quadro: densidade, calor, reação, vx, vy, vz (float16 não: float32, NZ*NY*NX cada).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef float F; static int NX, NY, NZ; static F H; static long N;
#define I(i,j,k) ((i)+(long)NX*((j)+(long)NY*(k)))
#define LACO _Pragma("omp parallel for schedule(static)") for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++)
static inline int cl(int a,int b,int c){return a<b?b:a>c?c:a;}
static inline F am(const F*q,F x,F y,F z){ x=x>0?(x<NX-1.001f?x:NX-1.001f):0;y=y>0?(y<NY-1.001f?y:NY-1.001f):0;z=z>0?(z<NZ-1.001f?z:NZ-1.001f):0; int i=x,j=y,k=z;F a=x-i,b=y-j,c=z-k;long p=I(i,j,k),X=1,Y=NX,Z=(long)NX*NY;
  return (1-c)*((1-b)*((1-a)*q[p]+a*q[p+X])+b*((1-a)*q[p+Y]+a*q[p+X+Y]))+c*((1-b)*((1-a)*q[p+Z]+a*q[p+X+Z])+b*((1-a)*q[p+Y+Z]+a*q[p+X+Y+Z])); }
static unsigned char*S; /* 1 = chapa, motor, cabine */ static F*u,*v,*w,*t1,*t2,*t3,*d,*T,*f,*R,*P,*D,*cx,*cy,*cz,*cm; F*novo(void){return calloc(N,sizeof(F));}
// velocidade no ponto (malha deslocada: u na face esquerda, v na da frente, w na de baixo)
static inline void vel(F x,F y,F z,F*o){o[0]=am(u,x+.5f,y,z);o[1]=am(v,x,y+.5f,z);o[2]=am(w,x,y,z+.5f);}
static void leva(F*q,F*tmp,F*volta,F dt,F ox,F oy,F oz,int aberto){ F s=dt/H; // MacCormack com limite: não borra e não estoura
  LACO{F a[3];F x=i-ox,y=j-oy,z=k-oz;vel(x,y,z,a);F b[3];vel(x-.5f*s*a[0],y-.5f*s*a[1],z-.5f*s*a[2],b);F X=i-s*b[0],Y=j-s*b[1],Z=k-s*b[2];tmp[I(i,j,k)]=(aberto&&(X<0||Y<0||X>NX-1||Y>NY-1||Z>NZ-1))?0:am(q,X,Y,Z);}
  LACO{F a[3];F x=i-ox,y=j-oy,z=k-oz;vel(x,y,z,a);F b[3];vel(x+.5f*s*a[0],y+.5f*s*a[1],z+.5f*s*a[2],b);volta[I(i,j,k)]=am(tmp,i+s*b[0],j+s*b[1],k+s*b[2]);}
  F*n=malloc(N*sizeof(F)); LACO{long p=I(i,j,k);F a[3];F x=i-ox,y=j-oy,z=k-oz;vel(x,y,z,a);F b[3];vel(x-.5f*s*a[0],y-.5f*s*a[1],z-.5f*s*a[2],b);F X=i-s*b[0],Y=j-s*b[1],Z=k-s*b[2];F r=tmp[p]+.5f*(q[p]-volta[p]);if(X<1||Y<1||Z<0||X>NX-2||Y>NY-2||Z>NZ-2){n[p]=tmp[p];continue;}int a0=X,b0=Y,c0=cl((int)Z,0,NZ-2);F lo=1e9,hi=-1e9;for(int e=0;e<8;e++){F g=q[I(a0+(e&1),b0+((e>>1)&1),c0+(e>>2))];if(g<lo)lo=g;if(g>hi)hi=g;}n[p]=(r<lo||r>hi)?tmp[p]:r;}
  memcpy(q,n,N*sizeof(F));free(n); }
// multigrade: lados e teto abertos (pressão zero), chão fechado
typedef struct{int x,y,z;F h;F*p,*b,*r;}M; static M m[8]; static int nm;
static void suave(M*g,int vezes,int volta){int X=g->x,Y=g->y,Z=g->z;F h2=g->h*g->h;F*p=g->p,*b=g->b;long sy=X,sz=(long)X*Y;
  for(int q=0;q<vezes*2;q++){
  #pragma omp parallel for schedule(static)
  for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=(j+k+q+volta)&1;i<X;i+=2){long c=i+sy*j+sz*k;F s=0,n=0; if(i>0)s+=p[c-1];n++;if(i<X-1)s+=p[c+1];n++;if(j>0)s+=p[c-sy];n++;if(j<Y-1)s+=p[c+sy];n++;if(k>0){s+=p[c-sz];n++;}if(k<Z-1)s+=p[c+sz];n++; p[c]=(s-h2*b[c])/n;}}}
static void resto(M*g){int X=g->x,Y=g->y,Z=g->z;F i2=1/(g->h*g->h);F*p=g->p;long sy=X,sz=(long)X*Y;
  #pragma omp parallel for schedule(static)
  for(int k=0;k<Z;k++)for(int j=0;j<Y;j++)for(int i=0;i<X;i++){long c=i+sy*j+sz*k;F s=0,n=0;if(i>0)s+=p[c-1];n++;if(i<X-1)s+=p[c+1];n++;if(j>0)s+=p[c-sy];n++;if(j<Y-1)s+=p[c+sy];n++;if(k>0){s+=p[c-sz];n++;}if(k<Z-1)s+=p[c+sz];n++;g->r[c]=g->b[c]-(s-n*p[c])*i2;}}
static void ciclo(int l){M*g=&m[l];if(l==nm-1){suave(g,20,0);suave(g,20,1);return;}suave(g,3,0);resto(g);M*c=&m[l+1];long nc=(long)c->x*c->y*c->z;memset(c->p,0,nc*sizeof(F));
  for(int k=0;k<c->z;k++)for(int j=0;j<c->y;j++)for(int i=0;i<c->x;i++){F s=0;for(int e=0;e<8;e++)s+=g->r[(2*i+(e&1))+(long)g->x*((2*j+((e>>1)&1))+(long)g->y*(2*k+(e>>2)))];c->b[i+(long)c->x*(j+(long)c->y*k)]=s*.125f;}
  ciclo(l+1);for(int k=0;k<g->z;k++)for(int j=0;j<g->y;j++)for(int i=0;i<g->x;i++)g->p[i+(long)g->x*(j+(long)g->y*k)]+=c->p[(i>>1)+(long)c->x*((j>>1)+(long)c->y*(k>>1))]*1.f;suave(g,3,1);}
static void parede(void){if(!S)return;LACO{long p=I(i,j,k),z=(long)NX*NY;if(S[p]||(i>0&&S[p-1]))u[p]=0;if(S[p]||(j>0&&S[p-NX]))v[p]=0;if(S[p]||(k>0&&S[p-z]))w[p]=0;}}
static void projeta(const F*fonte){F ih=1/H;parede();
  LACO{long p=I(i,j,k);F a=i<NX-1?u[p+1]:u[p],b=j<NY-1?v[p+NX]:v[p],c=k<NZ-1?w[p+(long)NX*NY]:w[p];m[0].b[p]=(a-u[p]+b-v[p]+c-w[p])*ih-(fonte?fonte[p]:0);}
  // gradiente conjugado com a multigrade de ajudante: não diverge
  static F*X,*r,*s,*A;if(!X){X=novo();r=novo();s=novo();A=novo();}
  #define Z (m[0].p)
  LACO{long p=I(i,j,k);if(S&&S[p])m[0].b[p]=0;r[p]=-m[0].b[p];X[p]=0;}double rz=0,r0=0;for(long p=0;p<N;p++)r0+=(double)r[p]*r[p];double alvo=r0*1e-5;
  for(int q=0;q<(S?40:14)&&r0>1e-9;q++){memcpy(m[0].b,r,N*4);for(long p=0;p<N;p++)m[0].b[p]=-r[p];memset(Z,0,N*4);ciclo(0);if(S)for(long p=0;p<N;p++)if(S[p])Z[p]=0;double nz=0;
    #pragma omp parallel for reduction(+:nz)
    for(long p=0;p<N;p++)nz+=(double)r[p]*Z[p];
    F be=q?nz/rz:0;rz=nz;for(long p=0;p<N;p++)s[p]=Z[p]+be*s[p];
    double sA=0;F i2=1/(H*H);long sy=NX,sz=(long)NX*NY;
    #pragma omp parallel for reduction(+:sA)
    for(int k=0;k<NZ;k++)for(int j=0;j<NY;j++)for(int i=0;i<NX;i++){long c=I(i,j,k);F t=0,n=4;if(i>0)t+=s[c-1];if(i<NX-1)t+=s[c+1];if(j>0)t+=s[c-sy];if(j<NY-1)t+=s[c+sy];if(k>0){t+=s[c-sz];n++;}if(k<NZ-1)t+=s[c+sz];n++;if(S){if(S[c]){A[c]=0;continue;}if(i>0&&S[c-1])n--;if(i<NX-1&&S[c+1])n--;if(j>0&&S[c-sy])n--;if(j<NY-1&&S[c+sy])n--;if(k>0&&S[c-sz])n--;if(k<NZ-1&&S[c+sz])n--;}A[c]=(n*s[c]-t)*i2;sA+=(double)A[c]*s[c];}
    F al=rz/(sA+1e-30);double rr=0;
    #pragma omp parallel for reduction(+:rr)
    for(long p=0;p<N;p++){X[p]+=al*s[p];r[p]-=al*A[p];rr+=(double)r[p]*r[p];}
    if(rr<alvo)break;}
  memcpy(Z,X,N*4);
  if(S)LACO{long p=I(i,j,k);if(S[p])m[0].p[p]=0;}
  LACO{long p=I(i,j,k);F c=m[0].p[p];u[p]-=(c-(i>0?m[0].p[p-1]:0))*ih;v[p]-=(c-(j>0?m[0].p[p-NX]:0))*ih;if(k>0)w[p]-=(c-m[0].p[p-(long)NX*NY])*ih;else w[p]=0;}parede();}
static F hs(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return((n^(n>>16))&0xffff)/65535.f;}
static F ru(F x,F y,F z){int i=floorf(x),j=floorf(y),k=floorf(z);F a=x-i,b=y-j,c=z-k;a=a*a*(3-2*a);b=b*b*(3-2*b);c=c*c*(3-2*c);F s=0;for(int e=0;e<8;e++)s+=hs(i+(e&1),j+((e>>1)&1),k+(e>>2))*((e&1)?a:1-a)*((e&2)?b:1-b)*((e&4)?c:1-c);return s;}
// ruído de tabela (64 de lado, repete): o sopro usa quatro leituras por célula
static F*TB;static F rt(F x,F y,F z){x*=2;y*=2;z*=2;int i=floorf(x),j=floorf(y),k=floorf(z);F a=x-i,b=y-j,c=z-k;F s=0;for(int e=0;e<8;e++)s+=TB[((i+(e&1))&63)+64*(((j+((e>>1)&1))&63)+64*((k+(e>>2))&63))]*((e&1)?a:1-a)*((e&2)?b:1-b)*((e&4)?c:1-c);return s;}
int main(int n,char**a){TB=malloc(64*64*64*4);for(int k=0;k<64;k++)for(int j=0;j<64;j++)for(int i=0;i<64;i++){F s=0;F x=i*.5f,y=j*.5f,z=k*.5f;int X=x,Y=y,W=z;F fx=x-X,fy=y-Y,fz=z-W;for(int e=0;e<8;e++)s+=hs((X+(e&1))&31,(Y+((e>>1)&1))&31,(W+(e>>2))&31)*((e&1)?fx:1-fx)*((e&2)?fy:1-fy)*((e&4)?fz:1-fz);TB[i+64*(j+64*k)]=s;}
char q=a[1][0];int pl=q=='p';if(pl)q='m';      // p: a coluna preta de um carro inteiro queimando, 4,5 x 9 m
  NX=atoi(a[3]);NY=atoi(a[4]);NZ=atoi(a[5]);int NF=atoi(a[6]);N=(long)NX*NY*NZ;
  F larg=pl?4.5f:q=='b'?3.2f:(q=='f'||q=='x'||q=='a')?2.3f:q=='j'?1.2f:q=='c'?3.2f:2.8f;H=larg/NX;F**L[]={&u,&v,&w,&t1,&t2,&t3,&d,&T,&f,&R,&P,&D,&cx,&cy,&cz,&cm};for(int i=0;i<16;i++)*L[i]=novo();
  {int x=NX,y=NY,z=NZ;F h=H;for(nm=0;nm<7;){long c=(long)x*y*z;m[nm]=(M){x,y,z,h,calloc(c,4),calloc(c,4),calloc(c,4)};nm++;if((x|y|z)&1||x<10||y<10)break;x/=2;y/=2;z/=2;h*=2;}}
  int cof=q=='f'||q=='x'||q=='a'||q=='b';
  if(q=='b'){S=calloc(N,1);    // cabine: assoalho, lataria até o peitoril, teto e colunas; os vidros já estouraram. x = 0 entre os bancos, frente em +x
    LACO{F x=(i+.5f)*H-larg/2,y=(j+.5f)*H-larg/2,z=(k+.5f)*H,ay=fabsf(y);int so=0;F e=1.6f*H,xf=.62f+(1.40f-z)*.85f,xt=-1.05f-(1.40f-z)*.35f;      // xf: vidro da frente inclinado; xt: vidro de trás
      if(z>.24f&&z<.24f+e&&x>-1.35f&&x<1.05f&&ay<.76f)so=1; if(ay>.76f-e&&ay<.76f&&z>.24f&&z<.93f&&x>-1.45f&&x<1.05f)so=1;
      if(x>1.05f-e&&x<1.05f&&ay<.76f&&z>.24f&&z<.95f)so=1; if(x>-1.45f&&x<-1.45f+e&&ay<.76f&&z>.24f&&z<.95f)so=1;
      if(z>1.40f&&z<1.40f+e&&x<.62f&&x>-1.05f&&ay<.64f)so=1;                                          // teto
      F yp=.76f-(z-.93f)*.25f; if(z>=.93f&&z<=1.41f&&ay>yp-e&&ay<yp&&(fabsf(x-xf)<.05f||fabsf(x+.10f)<.055f||fabsf(x-xt)<.07f))so=1;      // colunas
      if(x>.95f&&x<2.f&&ay<.76f&&z>.24f&&z<.90f)so=1;                                                 // cofre, tapado
      if(ay>.12f&&ay<.62f&&x>-.42f&&x<-.24f&&z>.40f&&z<1.05f)so=1;                                    // encostos
      S[I(i,j,k)]=so;}}
  else if(cof){S=calloc(N,1);F ang=q=='f'?0:q=='x'?.40f:1.15f;
    LACO{F x=(i+.5f)*H-larg/2+.15f,y=(j+.5f)*H-larg/2,z=(k+.5f)*H,ay=fabsf(y);int so=0;F zh=.885f-.13f*x;      // altura do capô fechado
      if(ay>.655f&&ay<.655f+2.2f*H&&fabsf(x)<.52f&&z>.55f&&z<zh)so=1;                                      // para-lama; embaixo dele é caixa de roda, aberta
      if(x>.50f&&x<.50f+2.f*H&&ay<.70f&&z>.28f&&z<zh){so=1;if(ay<.40f&&z>.48f&&z<.72f&&((int)(z/H))%3)so=0;}   // frente, com a grade entre barras
      if(x<-.555f&&x>-1.25f&&ay<.68f&&z>.25f&&z<.93f+fmaxf(0,-.60f-x)*.75f)so=1;                             // corta-fogo, para-brisa e cabine
      if(fabsf(x)<.30f&&ay<.34f&&z>.34f&&z<.62f)so=1;                                                       // motor
      F dx=x+.49f,dz=z-(.885f+.0637f),c0=cosf(ang-.13f),s0=sinf(ang-.13f);if(q=='f'){c0=cosf(-.13f);s0=sinf(-.13f);}F l=dx*c0+dz*s0,e=-dx*s0+dz*c0;if(l>0&&l<1.0f&&fabsf(e)<H*.95f&&ay<.655f-H*.9f)so=1;
      if(q=='f'&&fabsf(e)<H*.95f&&l>-.06f&&l<1.0f&&ay<.66f){F on=.5f+.5f*sinf(x*11.f+(y>0?1.3f:4.1f))*cosf(x*4.7f+1);if(ay>=.655f-H*.9f&&on<.46f)so=1;if(l<=0&&.5f+.5f*sinf(y*9.f+.7f)<.35f)so=1;}   // a chapa encosta em alguns pontos: a fresta não é contínua
      // capô, preso atrás
      S[I(i,j,k)]=so;}}
  FILE*o=fopen(a[2],"wb");int fogo=q=='c'||cof;int SUB=fogo?3:2;F dt=1.f/24/SUB,g=9.81f,vort=fogo?.34f:q=='j'?.22f:.26f;F tm=0;
  for(int fr=0;fr<NF;fr++){for(int s=0;s<SUB;s++,tm+=dt){
    // a boca: manchas que andam, para a coluna nascer em golfadas
    LACO{F x=(i+.5f)*H-larg/2,y=(j+.5f)*H-larg/2,z=(k+.5f)*H;long p=I(i,j,k);F ex,ey,z0,zz,esc;if(q=='m'){ex=.50f;ey=.12f;z0=.08f;zz=.20f;esc=5;if(pl){ex=1.05f;ey=.62f;z0=.10f;zz=.45f;esc=2.4f;}}else if(q=='b'){F q1=(x-.70f)/.22f,q2=(x+.10f)/.62f;int pa=x>.46f;x=pa?q1*.5f:q2*.5f;ex=.5f;ey=.60f;z0=pa?.70f:.42f;zz=pa?.98f:.62f;esc=5;}else if(cof){x+=.15f;ex=.40f;ey=.40f;z0=.40f;zz=.70f;esc=5;}else if(q=='c'){ex=.60f;ey=.46f;z0=.06f;zz=.19f;esc=4;}else{ex=.055f;ey=.055f;z0=.03f;zz=.10f;esc=14;}
      if(z<z0||z>zz)continue;F r=fmaxf(fabsf(x)/ex,fabsf(y)/ey);if(q!='m')r=sqrtf(x*x/(ex*ex)+y*y/(ey*ey));if(r>1.15f)continue;F e=fminf(1,(1.15f-r)*4);F m1=ru(x*esc+9,y*esc,tm*2.1f),m2=ru(x*esc*2.3f,y*esc*2.3f+5,tm*4.3f);F gol=.75f+.5f*ru(3,tm*1.7f,0);F b=e*fmaxf(0,(m1*.65f+m2*.35f)*2.2f-.62f)*gol;
      if(q=='m'){d[p]+=b*dt*(pl?14:9);T[p]+=(b*(pl?1.5f:.95f)-T[p])*fminf(1,dt*14)*(b>.02f);w[p]+=((pl?1.8f:.55f)*b-w[p])*fminf(1,dt*7)*(b>.02f);}
      else if(fogo){if(S&&S[p])continue;F po=q=='b'?.62f:q=='f'?.24f:q=='x'?.55f:q=='a'?.85f:1;f[p]=fminf(1.4f*po,f[p]+b*dt*13*po);T[p]=fmaxf(T[p],b*.9f);w[p]+=(.45f*b-w[p])*fminf(1,dt*5)*(b>.02f);}
      else{F pul=.72f+.28f*sinf(tm*38)*.0f+.3f*(ru(tm*6,1,2)-.5f);d[p]+=b*dt*22*pul;T[p]=fmaxf(T[p],.22f*b);w[p]+=(2.1f*pul-w[p])*fminf(1,dt*30)*e;}}
    // combustão: precisa de ar. O miolo cheio de combustível queima devagar; a borda, onde o ar entra, queima forte
    memset(R,0,N*4);if(fogo)LACO{long p=I(i,j,k);if(f[p]<1e-3f){f[p]=0;continue;}F ar=1-fminf(.86f,f[p]*.8f),tx=2.5f*ar*(.35f+.65f*fminf(1,T[p]));F qe=f[p]*(1-expf(-dt*tx));f[p]-=qe;T[p]+=qe*9.5f;d[p]+=qe*1.0f;R[p]=qe/dt;}
    if(S)LACO{long p=I(i,j,k);if(S[p])d[p]=T[p]=f[p]=0;}
    // esfria: radiação (quarta potência) e mistura. Fumaça some por diluição; vapor evapora
    LACO{long p=I(i,j,k);F c=1+T[p];T[p]-=dt*(.16f*T[p]+(fogo?.0045f:.011f)*(c*c*c*c-1));if(T[p]<0)T[p]=0;d[p]*=expf(-dt*(q=='j'?.95f+1.6f*fmaxf(0,1-d[p]*2):.10f));if(d[p]<1e-4f)d[p]=0;}
    LACO{if(!k)continue;long p=I(i,j,k),z=p-(long)NX*NY;F t=.5f*(T[p]+T[z]);w[p]+=dt*(g*t/(1+t*.55f)-(q=='m'?.012f:.06f)*(d[p]+d[z])*.5f);}
    // sopro do ambiente: o ar da rua nunca está parado, e é ele que rasga a coluna
    {F am0=q=='c'?5.5f:cof?2.5f:q=='j'?1.6f:2.2f,es=q=='j'?5.f:2.1f;LACO{long p=I(i,j,k);F m=fminf(1,(d[p]+T[p])*3);if(m<.02f)continue;F x=i*H*es,y=j*H*es,z=k*H*es-tm*2.2f*es*.5f,tt=tm*1.3f;F a=rt(x+tt,y,z)-.5f,b=rt(x+31,y+tt,z+7)-.5f,c=rt(x*2.3f,y*2.3f+tt*2,z*2.3f)-.5f,e=rt(x*2.3f+9,y*2.3f,z*2.3f+tt*2)-.5f;u[p]+=dt*am0*m*(a*(fogo?1.05f:2)+c*1.8f);v[p]+=dt*am0*m*(b*(fogo?1.05f:2)+e*1.8f);}}
    // vorticidade: devolve o giro miúdo que a malha come
    LACO{F e[3],h[3],l[3];long p=I(i,j,k);F ih=.5f/H;int X0=cl(i-1,0,NX-1),X1=cl(i+1,0,NX-1),Y0=cl(j-1,0,NY-1),Y1=cl(j+1,0,NY-1),Z0=cl(k-1,0,NZ-1),Z1=cl(k+1,0,NZ-1);(void)e;(void)h;(void)l;cx[p]=ih*(w[I(i,Y1,k)]-w[I(i,Y0,k)]-v[I(i,j,Z1)]+v[I(i,j,Z0)]);cy[p]=ih*(u[I(i,j,Z1)]-u[I(i,j,Z0)]-w[I(X1,j,k)]+w[I(X0,j,k)]);cz[p]=ih*(v[I(X1,j,k)]-v[I(X0,j,k)]-u[I(i,Y1,k)]+u[I(i,Y0,k)]);cm[p]=sqrtf(cx[p]*cx[p]+cy[p]*cy[p]+cz[p]*cz[p]);}
    LACO{if(i<1||j<1||k<1||i>NX-2||j>NY-2||k>NZ-2)continue;long p=I(i,j,k),z=(long)NX*NY;F gx=cm[p+1]-cm[p-1],gy=cm[p+NX]-cm[p-NX],gz=cm[p+z]-cm[p-z],q1=1/(sqrtf(gx*gx+gy*gy+gz*gz)+1e-4f);gx*=q1;gy*=q1;gz*=q1;F K=vort*H*dt*fminf(1,(d[p]+T[p])*4)*8;u[p]+=K*(gy*cz[p]-gz*cy[p]);v[p]+=K*(gz*cx[p]-gx*cz[p]);w[p]+=K*(gx*cy[p]-gy*cx[p]);}
    if(fogo)LACO{long p=I(i,j,k);D[p]=R[p]*1.1f;}      // gás que queima incha
    projeta(fogo?D:NULL);
    memcpy(t1,u,N*4);memcpy(t2,v,N*4);memcpy(t3,w,N*4);{F*U=u,*V=v,*W=w;static F*A,*B;if(!A){A=novo();B=novo();}F*x=novo(),*y=novo(),*z=novo();memcpy(x,u,N*4);memcpy(y,v,N*4);memcpy(z,w,N*4);leva(x,A,B,dt,.5f,0,0,0);leva(y,A,B,dt,0,.5f,0,0);leva(z,A,B,dt,0,0,.5f,0);leva(d,A,B,dt,0,0,0,1);leva(T,A,B,dt,0,0,0,1);if(fogo)leva(f,A,B,dt,0,0,0,1);free(U);free(V);free(W);u=x;v=y;w=z;}
  } fwrite(d,4,N,o);fwrite(T,4,N,o);fwrite(R,4,N,o);LACO{F b[3];vel(i,j,k,b);long p=I(i,j,k);cx[p]=b[0];cy[p]=b[1];cz[p]=b[2];}fwrite(cx,4,N,o);fwrite(cy,4,N,o);fwrite(cz,4,N,o);
  if(fr%12==0){double sd=0;F md=0,mt=0,mw=0;F rr=0;LACO{long p=I(i,j,k);F a=i<NX-1?u[p+1]:u[p],b=j<NY-1?v[p+NX]:v[p],c=k<NZ-1?w[p+(long)NX*NY]:w[p];m[0].r[p]=(i&&j&&k&&i<NX-1&&j<NY-1&&k<NZ-1)?(a-u[p]+b-v[p]+c-w[p])/H-D[p]:0;}for(long p=0;p<N;p++){sd+=d[p];if(d[p]>md)md=d[p];if(T[p]>mt)mt=T[p];if(w[p]>mw)mw=w[p];if(fabsf(m[0].r[p])>rr)rr=fabsf(m[0].r[p]);}printf("%d dens %.2f total %.3f calor %.2f sobe %.2f m/s resto %.2f\n",fr,md,sd*H*H*H,mt,mw,rr);fflush(stdout);}}
  fclose(o);return 0;}
