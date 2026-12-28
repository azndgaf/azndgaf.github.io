// tecido: posição (PBD) com corpo que se move, dobra pelo vértice oposto e atrito relativo ao corpo
#include <math.h>
#include <stdlib.h>
#include <string.h>
static int*cab=0,*prox=0,*per=0;static int GX,GY,GZ,NP=0;static float g0[3];static const float gc=.018f;
void tec_corpo(int nb,const float*b){ float mx[3]={-9,-9,-9};g0[0]=g0[1]=g0[2]=9;for(int i=0;i<nb;i++)for(int k=0;k<3;k++){float a=b[3*i+k];if(a<g0[k])g0[k]=a;if(a>mx[k])mx[k]=a;}for(int k=0;k<3;k++)g0[k]-=.05f;GX=(mx[0]-g0[0]+.05f)/gc+1;GY=(mx[1]-g0[1]+.05f)/gc+1;GZ=(mx[2]-g0[2]+.05f)/gc+1;free(cab);free(prox);cab=malloc(4*(size_t)GX*GY*GZ);prox=malloc(4*nb);memset(cab,-1,4*(size_t)GX*GY*GZ);for(int i=0;i<nb;i++){int A=(b[3*i]-g0[0])/gc,B=(b[3*i+1]-g0[1])/gc,C=(b[3*i+2]-g0[2])/gc;size_t c=((size_t)A*GY+B)*GZ+C;prox[i]=cab[c];cab[c]=i;} }
void tec_zera(int n){free(per);per=malloc(4*n);memset(per,-1,4*n);NP=n;}
// bm: quanto cada ponto do corpo anda por passo
void tec_anda(int n,float*x,float*v,const float*im,int ne,const int*e,const float*L,const float*K,const float*Kc,const float*b,const float*bn,const float*bm,const float*mar,const int*ti,const float*tl,int passos,int it,float dt,float grav,float atr,float am){
 float*p=malloc(12*(size_t)n);
 for(int t=0;t<passos;t++){ for(int i=0;i<n;i++)for(int k=0;k<3;k++){if(im[i]>0)v[3*i+k]=v[3*i+k]*am-(k==1?grav*dt:0);else v[3*i+k]=0;p[3*i+k]=x[3*i+k]+v[3*i+k]*dt;}
  for(int q=0;q<it;q++){ for(int j=0;j<ne;j++){int a=e[2*j],c=e[2*j+1];float d0=p[3*c]-p[3*a],d1=p[3*c+1]-p[3*a+1],d2=p[3*c+2]-p[3*a+2];float l=sqrtf(d0*d0+d1*d1+d2*d2)+1e-9f,w=im[a]+im[c];if(w<=0)continue;float f=(l<L[j]?Kc[j]:K[j])*(l-L[j])/l/w,fa=f*im[a],fc=f*im[c];p[3*a]+=d0*fa;p[3*a+1]+=d1*fa;p[3*a+2]+=d2*fa;p[3*c]-=d0*fc;p[3*c+1]-=d1*fc;p[3*c+2]-=d2*fc;}
   // o pano não estica mais que o molde até onde está preso
   if(q%3==2)for(int i=0;i<n;i++)if(ti[i]>=0&&im[i]>0){float*P=p+3*i;const float*Q=p+3*ti[i];float a=P[0]-Q[0],c=P[1]-Q[1],d=P[2]-Q[2],l=sqrtf(a*a+c*c+d*d);if(l>tl[i]){float f=tl[i]/l;P[0]=Q[0]+a*f;P[1]=Q[1]+c*f;P[2]=Q[2]+d*f;}}
   if(q%4==3||q==it-1){int cheio=q==3||q==it-1;for(int i=0;i<n;i++){if(im[i]<=0)continue;float*P=p+3*i;int be=per[i];float bd=9;if(be>=0){float a=P[0]-b[3*be],c=P[1]-b[3*be+1],d=P[2]-b[3*be+2];bd=a*a+c*c+d*d;}
     if(cheio&&t%2==0){int A=floorf((P[0]-g0[0])/gc),B=floorf((P[1]-g0[1])/gc),C=floorf((P[2]-g0[2])/gc);for(int u=-2;u<3;u++)for(int w=-2;w<3;w++)for(int z=-2;z<3;z++){int a=A+u,c=B+w,d=C+z;if(a<0||c<0||d<0||a>=GX||c>=GY||d>=GZ)continue;for(int j=cab[((size_t)a*GY+c)*GZ+d];j>=0;j=prox[j]){float X=P[0]-b[3*j],Y=P[1]-b[3*j+1],Z=P[2]-b[3*j+2],l=X*X+Y*Y+Z*Z;if(l<bd){bd=l;be=j;}}}per[i]=be;}
     if(be>=0&&bd<.0049f){const float*N=bn+3*be;float d=(P[0]-b[3*be])*N[0]+(P[1]-b[3*be+1])*N[1]+(P[2]-b[3*be+2])*N[2];if(d<mar[i]){float m=mar[i]-d;P[0]+=N[0]*m;P[1]+=N[1]*m;P[2]+=N[2]*m;float r[3];for(int k=0;k<3;k++)r[k]=x[3*i+k]+bm[3*be+k]-P[k];float s=r[0]*N[0]+r[1]*N[1]+r[2]*N[2];float at=fmin(1.f,atr*(1+m*200));for(int k=0;k<3;k++)P[k]+=(r[k]-N[k]*s)*at;}}}}
  }
  for(int i=0;i<3*n;i++){float w=(p[i]-x[i])/dt;v[i]=w>2?2:w<-2?-2:w;x[i]=p[i];} }
 free(p);}
