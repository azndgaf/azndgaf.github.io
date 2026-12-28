// desenha triângulos no quadro do UV: at (por vértice, k canais) -> o (W*W*k), m (máscara). gcc -O3 -march=native -ffast-math -shared -fPIC raster.c -o raster.so -lm
#include <math.h>
void raster(long nt,const int*T,const float*uv,const float*at,int k,int W,float*o,unsigned char*m){
 for(long t=0;t<nt;t++){const float*p=uv+t*6;float x0=p[0]*W-.5f,y0=p[1]*W-.5f,x1=p[2]*W-.5f,y1=p[3]*W-.5f,x2=p[4]*W-.5f,y2=p[5]*W-.5f;float d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0);if(fabsf(d)<1e-9f)continue;
  int ax=ceilf(fminf(x0,fminf(x1,x2))-.02f),bx=floorf(fmaxf(x0,fmaxf(x1,x2))+.02f),ay=ceilf(fminf(y0,fminf(y1,y2))-.02f),by=floorf(fmaxf(y0,fmaxf(y1,y2))+.02f);if(ax<0)ax=0;if(ay<0)ay=0;if(bx>=W)bx=W-1;if(by>=W)by=W-1;
  const float*A=at+(long)T[t*3]*k,*B=at+(long)T[t*3+1]*k,*C=at+(long)T[t*3+2]*k;
  for(int y=ay;y<=by;y++)for(int x=ax;x<=bx;x++){float b=((x-x0)*(y2-y0)-(x2-x0)*(y-y0))/d,c=((x1-x0)*(y-y0)-(x-x0)*(y1-y0))/d,a=1-b-c;if(a<-.01f||b<-.01f||c<-.01f)continue;long q=(long)y*W+x;m[q]=1;float*O=o+q*k;for(int i=0;i<k;i++)O[i]=a*A[i]+b*B[i]+c*C[i];}}}
