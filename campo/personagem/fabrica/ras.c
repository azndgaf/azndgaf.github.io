// desenho rápido de malha para conferir forma (só ferramenta, não vai para o jogo)
#include <math.h>
#include <stdlib.h>
// p: xyz em pixels (z maior = mais perto), n: normal, c: cor
void ras(int W,int H,int nt,const int*t,const float*p,const float*n,const float*c,float*img,float*zb,int*id){
 for(int i=0;i<nt;i++){const float*A=p+3*t[3*i],*B=p+3*t[3*i+1],*C=p+3*t[3*i+2];
  float ar=(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0]); if(fabsf(ar)<1e-9)continue;
  int x0=floorf(fminf(A[0],fminf(B[0],C[0]))),x1=ceilf(fmaxf(A[0],fmaxf(B[0],C[0]))),y0=floorf(fminf(A[1],fminf(B[1],C[1]))),y1=ceilf(fmaxf(A[1],fmaxf(B[1],C[1])));
  if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float u=((x-A[0])*(C[1]-A[1])-(y-A[1])*(C[0]-A[0]))/ar,v=((B[0]-A[0])*(y-A[1])-(B[1]-A[1])*(x-A[0]))/ar,w=1-u-v;
   if(u<-1e-4||v<-1e-4||w<-1e-4)continue; float z=w*A[2]+u*B[2]+v*C[2]; int k=y*W+x; if(z<=zb[k])continue; zb[k]=z; id[k]=i;
   float N[3],K[3];for(int j=0;j<3;j++){N[j]=w*n[3*t[3*i]+j]+u*n[3*t[3*i+1]+j]+v*n[3*t[3*i+2]+j];K[j]=w*c[3*t[3*i]+j]+u*c[3*t[3*i+1]+j]+v*c[3*t[3*i+2]+j];}
   float l=sqrtf(N[0]*N[0]+N[1]*N[1]+N[2]*N[2])+1e-9;for(int j=0;j<3;j++)N[j]/=l;
   float d1=fmaxf(0,N[0]*-.55f+N[1]*.5f+N[2]*.67f),d2=fmaxf(0,N[0]*.8f+N[1]*.1f+N[2]*.3f),h=powf(fmaxf(0,N[0]*-.3f+N[1]*.28f+N[2]*.91f),30);
   for(int j=0;j<3;j++)img[3*k+j]=K[j]*(.10f+.75f*d1+.18f*d2)+.06f*h; } } }
