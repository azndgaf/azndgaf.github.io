// pano: XPBD de passo curto. costura, trama, dobra, corpo em campo de distancia, pano contra pano.
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float F;
static inline F amostra(const F*g,int X,int Y,int Z,const F*o,F c,const F*p,F*n){
 F fx=(p[0]-o[0])/c,fy=(p[1]-o[1])/c,fz=(p[2]-o[2])/c;
 if(fx<1||fy<1||fz<1||fx>X-3||fy>Y-3||fz>Z-3)return 1;
 int i=fx,j=fy,k=fz;F a=fx-i,b=fy-j,d=fz-k;
 #define G(I,J,K) g[((size_t)(i+I)*Y+(j+J))*Z+(k+K)]
 F c00=G(0,0,0)*(1-d)+G(0,0,1)*d,c01=G(0,1,0)*(1-d)+G(0,1,1)*d,c10=G(1,0,0)*(1-d)+G(1,0,1)*d,c11=G(1,1,0)*(1-d)+G(1,1,1)*d;
 F c0=c00*(1-b)+c01*b,c1=c10*(1-b)+c11*b;
 if(n){n[0]=c1-c0;n[1]=(c01-c00)*(1-a)+(c11-c10)*a;
  F e0=(G(0,0,1)-G(0,0,0))*(1-b)+(G(0,1,1)-G(0,1,0))*b,e1=(G(1,0,1)-G(1,0,0))*(1-b)+(G(1,1,1)-G(1,1,0))*b;n[2]=e0*(1-a)+e1*a;
  F l=sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2])+1e-9f;n[0]/=l;n[1]/=l;n[2]/=l;}
 return c0*(1-a)+c1*a;}
// x n*3; w massa inversa; e: ne*2, L, C (compliancia), Cc (compliancia na compressao); s: costuras; 
// uv n*2 e pn painel, para nao colidir vizinho de molde
void sim(int n,F*x,F*v,const F*w,int ne,const int*e,const F*L,const F*C,const F*Cc,int ns,const int*s,const F*sL,
 const F*g,int X,int Y,int Z,const F*o,F c,const F*marg,F atr,F grav,F amort,int quadros,int sub,F esp,const F*uv,const int*pn,F rampa,F vmax,const F*alvo,const F*kalvo,int auto_,const F*vento){
 F dt=1.f/60/sub;F*p=malloc(n*12);int HS=1;while(HS<n*2)HS<<=1;int*hh=malloc(HS*4),*hn=malloc(n*4);
 int mp=n*24;int*par=malloc(mp*8);
 for(int q=0;q<quadros;q++){
  int np=0;
  if(auto_){F r=esp*1.6f;memset(hh,-1,HS*4);
   #define H(a,b,d) (((unsigned)((a)*73856093)^(unsigned)((b)*19349663)^(unsigned)((d)*83492791))&(HS-1))
   for(int i=0;i<n;i++){int a=floorf(x[3*i]/r),b=floorf(x[3*i+1]/r),d=floorf(x[3*i+2]/r);unsigned h=H(a,b,d);
    for(int u=-1;u<2;u++)for(int t=-1;t<2;t++)for(int z=-1;z<2;z++){unsigned k=H(a+u,b+t,d+z);for(int j=hh[k];j>=0;j=hn[j]){
      F X0=x[3*i]-x[3*j],Y0=x[3*i+1]-x[3*j+1],Z0=x[3*i+2]-x[3*j+2];if(X0*X0+Y0*Y0+Z0*Z0>r*r)continue;
      if(pn[i]==pn[j]){F U=uv[2*i]-uv[2*j],V=uv[2*i+1]-uv[2*j+1];if(U*U+V*V<esp*esp*4)continue;}
      if(np<mp){par[2*np]=i;par[2*np+1]=j;np++;}}}
    hn[i]=hh[h];hh[h]=i;}}
  F sr=rampa>0?fminf(1,(q+1)/rampa):1;
  for(int t=0;t<sub;t++){
   for(int i=0;i<n;i++){if(w[i]<=0){for(int k=0;k<3;k++)p[3*i+k]=x[3*i+k];continue;}
    for(int k=0;k<3;k++){v[3*i+k]*=(1-amort*dt);} v[3*i+2]-=grav*dt; if(vento)for(int k=0;k<3;k++)v[3*i+k]+=vento[k]*dt;
    F l=sqrtf(v[3*i]*v[3*i]+v[3*i+1]*v[3*i+1]+v[3*i+2]*v[3*i+2]);if(l>vmax)for(int k=0;k<3;k++)v[3*i+k]*=vmax/l;
    for(int k=0;k<3;k++)p[3*i+k]=x[3*i+k]+v[3*i+k]*dt;}
   F id=1/(dt*dt);
   for(int jj=0;jj<ne;jj++){int j=(t&1)?ne-1-jj:jj;int a=e[2*j],b=e[2*j+1];F W=w[a]+w[b];if(W<=0)continue;F d0=p[3*b]-p[3*a],d1=p[3*b+1]-p[3*a+1],d2=p[3*b+2]-p[3*a+2];
     F l=sqrtf(d0*d0+d1*d1+d2*d2)+1e-9f;F f=l-L[j];F al=(f>0?C[j]:Cc[j])*id;f=f/(W+al)/l;
     p[3*a]+=w[a]*f*d0;p[3*a+1]+=w[a]*f*d1;p[3*a+2]+=w[a]*f*d2;p[3*b]-=w[b]*f*d0;p[3*b+1]-=w[b]*f*d1;p[3*b+2]-=w[b]*f*d2;}
   for(int j=0;j<ns;j++){int a=s[2*j],b=s[2*j+1];F W=w[a]+w[b];if(W<=0)continue;F d0=p[3*b]-p[3*a],d1=p[3*b+1]-p[3*a+1],d2=p[3*b+2]-p[3*a+2];
     F l=sqrtf(d0*d0+d1*d1+d2*d2)+1e-9f;F al=sL[j]*(1-sr)*(1-sr);F f=(l-al);if(f<0)continue;F mx=vmax*dt*1.5f;if(f>mx&&sr<1)f=mx;f=f/W/l;
     p[3*a]+=w[a]*f*d0;p[3*a+1]+=w[a]*f*d1;p[3*a+2]+=w[a]*f*d2;p[3*b]-=w[b]*f*d0;p[3*b+1]-=w[b]*f*d1;p[3*b+2]-=w[b]*f*d2;}
   if(alvo)for(int i=0;i<n;i++)if(kalvo[i]>0&&w[i]>0)for(int k=0;k<3;k++)p[3*i+k]+=(alvo[3*i+k]-p[3*i+k])*kalvo[i];
   for(int j=0;j<np;j++){int a=par[2*j],b=par[2*j+1];F W=w[a]+w[b];if(W<=0)continue;F d0=p[3*b]-p[3*a],d1=p[3*b+1]-p[3*a+1],d2=p[3*b+2]-p[3*a+2];
     F l=d0*d0+d1*d1+d2*d2;if(l>=esp*esp)continue;l=sqrtf(l)+1e-9f;F f=(l-esp)/W/l*.5f;
     p[3*a]+=w[a]*f*d0;p[3*a+1]+=w[a]*f*d1;p[3*a+2]+=w[a]*f*d2;p[3*b]-=w[b]*f*d0;p[3*b+1]-=w[b]*f*d1;p[3*b+2]-=w[b]*f*d2;
     // atrito pano com pano
     for(int k=0;k<3;k++){F ra=p[3*a+k]-x[3*a+k],rb=p[3*b+k]-x[3*b+k],m=(ra-rb)*.15f;p[3*a+k]-=m*w[a]/W;p[3*b+k]+=m*w[b]/W;}}
   if(g)for(int i=0;i<n;i++){if(w[i]<=0)continue;F N[3];F d=amostra(g,X,Y,Z,o,c,p+3*i,N);if(d<marg[i]){F m=marg[i]-d;F lim=.004f;if(m>lim)m=lim;for(int k=0;k<3;k++)p[3*i+k]+=N[k]*m;
      F r[3],rn=0;for(int k=0;k<3;k++){r[k]=p[3*i+k]-x[3*i+k];rn+=r[k]*N[k];}F tl=0;for(int k=0;k<3;k++){r[k]-=rn*N[k];tl+=r[k]*r[k];}tl=sqrtf(tl)+1e-12f;F q0=fminf(1,atr*(m+dt*dt*grav*.6f)/tl);for(int k=0;k<3;k++)p[3*i+k]-=r[k]*q0;}}
   for(int i=0;i<3*n;i++){v[i]=(p[i]-x[i])/dt;x[i]=p[i];}
  }}
 free(p);free(hh);free(hn);free(par);}
