#include <math.h>
/* ortografica: V em px (x,y,z prof menor=perto) N normais ; saida z, n, id */
void ras(int nv,float*V,float*N,int*B,int nf,int*F,int W,int H,float*Z,float*O,int*I){
 for(int i=0;i<W*H;i++){Z[i]=1e9;I[i]=-1;}
 for(int f=0;f<nf;f++){int a=F[3*f],b=F[3*f+1],c=F[3*f+2];float*A=V+3*a,*Bv=V+3*b,*C=V+3*c;
  float x0=fminf(A[0],fminf(Bv[0],C[0])),x1=fmaxf(A[0],fmaxf(Bv[0],C[0])),y0=fminf(A[1],fminf(Bv[1],C[1])),y1=fmaxf(A[1],fmaxf(Bv[1],C[1]));
  float d=(Bv[0]-A[0])*(C[1]-A[1])-(C[0]-A[0])*(Bv[1]-A[1]);if(fabsf(d)<1e-9)continue;
  for(int y=(int)fmaxf(0,ceilf(y0));y<=y1&&y<H;y++)for(int x=(int)fmaxf(0,ceilf(x0));x<=x1&&x<W;x++){
   float u=((x-A[0])*(C[1]-A[1])-(C[0]-A[0])*(y-A[1]))/d,v=((Bv[0]-A[0])*(y-A[1])-(x-A[0])*(Bv[1]-A[1]))/d;
   if(u<-1e-4||v<-1e-4||u+v>1.0001)continue;float w=1-u-v,z=w*A[2]+u*Bv[2]+v*C[2];int k=y*W+x;
   if(z<Z[k]){Z[k]=z;I[k]=B[a];for(int j=0;j<3;j++)O[3*k+j]=w*N[3*a+j]+u*N[3*b+j]+v*N[3*c+j];}}}}
