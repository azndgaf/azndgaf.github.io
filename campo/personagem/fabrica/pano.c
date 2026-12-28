// simulação de tecido por posição (PBD): fio, dobra, gravidade, colisão com o corpo
#include <math.h>
#include <stdlib.h>
#include <string.h>
static int*cab,*prox;static int GX,GY,GZ;static float g0[3],gc;
static inline int cel(float x,float y,float z){int a=(x-g0[0])/gc,b=(y-g0[1])/gc,c=(z-g0[2])/gc;if(a<0)a=0;if(b<0)b=0;if(c<0)c=0;if(a>=GX)a=GX-1;if(b>=GY)b=GY-1;if(c>=GZ)c=GZ-1;return (a*GY+b)*GZ+c;}
// x: n*3 (entra e sai) ; body: nb pontos com normal e folga
void simula(int n,float*x,const float*im,int ne,const int*e,const float*L,const float*K,int nb,const float*b,const float*bn,const float*mar,int passos,int it,float grav,float atr,float ruido){
 float mx[3]={-9,-9,-9};g0[0]=g0[1]=g0[2]=9;for(int i=0;i<nb;i++)for(int k=0;k<3;k++){if(b[3*i+k]<g0[k])g0[k]=b[3*i+k];if(b[3*i+k]>mx[k])mx[k]=b[3*i+k];}
 gc=.022f;for(int k=0;k<3;k++)g0[k]-=.05f;GX=(mx[0]-g0[0]+.05f)/gc+1;GY=(mx[1]-g0[1]+.05f)/gc+1;GZ=(mx[2]-g0[2]+.05f)/gc+1;cab=malloc(sizeof(int)*(size_t)GX*GY*GZ);prox=malloc(sizeof(int)*nb);memset(cab,-1,sizeof(int)*(size_t)GX*GY*GZ);for(int i=0;i<nb;i++){int c=cel(b[3*i],b[3*i+1],b[3*i+2]);prox[i]=cab[c];cab[c]=i;}
 float*v=calloc(n*3,4),*p=malloc(n*12);int*per=malloc(n*4);memset(per,-1,n*4);unsigned s=7;float dt=1/60.f;
 for(int t=0;t<passos;t++){float am=ruido*(t<passos*.4?1:0);
  for(int i=0;i<n;i++)for(int k=0;k<3;k++){s=s*1664525u+1013904223u;float r=((s>>8)&0xffff)/65535.f-.5f;if(im[i]>0){v[3*i+k]=v[3*i+k]*.965f+(k==1?-grav*dt:0)+r*am;}else v[3*i+k]=0;p[3*i+k]=x[3*i+k]+v[3*i+k]*dt;}
  for(int q=0;q<it;q++){ for(int j=0;j<ne;j++){int a=e[2*j],c=e[2*j+1];float d[3]={p[3*c]-p[3*a],p[3*c+1]-p[3*a+1],p[3*c+2]-p[3*a+2]};float l=sqrtf(d[0]*d[0]+d[1]*d[1]+d[2]*d[2])+1e-9f,w=im[a]+im[c];if(w<=0)continue;float k=K[j]; if(l<L[j])k*=.35f; float f=k*(l-L[j])/l/w;for(int m=0;m<3;m++){p[3*a+m]+=d[m]*f*im[a];p[3*c+m]-=d[m]*f*im[c];}}
   if(q%3==2||q==it-1)for(int i=0;i<n;i++){float*P=p+3*i;int best=per[i];float bd=9;if(best>=0){float a=P[0]-b[3*best],c=P[1]-b[3*best+1],d=P[2]-b[3*best+2];bd=a*a+c*c+d*d;}
     if(q==2||q==it-1){int A=(P[0]-g0[0])/gc,B=(P[1]-g0[1])/gc,C=(P[2]-g0[2])/gc;for(int u=-2;u<3;u++)for(int w=-2;w<3;w++)for(int z=-2;z<3;z++){int a=A+u,c=B+w,d=C+z;if(a<0||c<0||d<0||a>=GX||c>=GY||d>=GZ)continue;for(int j=cab[(a*GY+c)*GZ+d];j>=0;j=prox[j]){float X=P[0]-b[3*j],Y=P[1]-b[3*j+1],Z=P[2]-b[3*j+2],l=X*X+Y*Y+Z*Z;if(l<bd){bd=l;best=j;}}}per[i]=best;}
     if(best>=0&&im[i]>0){const float*N=bn+3*best;float d=(P[0]-b[3*best])*N[0]+(P[1]-b[3*best+1])*N[1]+(P[2]-b[3*best+2])*N[2];if(d<mar[i]&&bd<.0036f){float m=mar[i]-d;for(int k=0;k<3;k++)P[k]+=N[k]*m; // atrito
        for(int k=0;k<3;k++)P[k]+=(x[3*i+k]+N[k]*0-P[k]+N[k]*((P[0]-x[3*i])*N[0]+(P[1]-x[3*i+1])*N[1]+(P[2]-x[3*i+2])*N[2]))*atr;}}}
  }
  for(int i=0;i<3*n;i++){v[i]=(p[i]-x[i])/dt;if(v[i]>1.5f)v[i]=1.5f;if(v[i]<-1.5f)v[i]=-1.5f;x[i]=p[i];}
 }free(cab);free(prox);free(v);free(p);free(per);}
