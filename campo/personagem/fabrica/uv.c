#include <math.h>
#include <stdint.h>
#include <string.h>
// rasteriza no espaço da textura: atributo A (k por vértice) -> o (H*W*k), m = coberto
void uvr(int W,int H,int nt,const float*uv,const float*A,int k,float*o,uint8_t*m){
 for(int i=0;i<nt;i++){const float*a=uv+6*i,*b=a+2,*c=a+4;float ax=a[0]*W-.5f,ay=(1-a[1])*H-.5f,bx=b[0]*W-.5f,by=(1-b[1])*H-.5f,cx=c[0]*W-.5f,cy=(1-c[1])*H-.5f;
  float ar=(bx-ax)*(cy-ay)-(by-ay)*(cx-ax);if(fabsf(ar)<1e-12)continue;int x0=floorf(fminf(ax,fminf(bx,cx))-1),x1=ceilf(fmaxf(ax,fmaxf(bx,cx))+1),y0=floorf(fminf(ay,fminf(by,cy))-1),y1=ceilf(fmaxf(ay,fmaxf(by,cy))+1);
  if(x0<0)x0=0;if(y0<0)y0=0;if(x1>=W)x1=W-1;if(y1>=H)y1=H-1; float t1=.6f/sqrtf(fabsf(ar)+1.f);
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float u=((x-ax)*(cy-ay)-(y-ay)*(cx-ax))/ar,v=((bx-ax)*(y-ay)-(by-ay)*(x-ax))/ar,w=1-u-v;float mi=fminf(u,fminf(v,w));if(mi<-t1)continue;int q=y*W+x;int in=mi>=0;if(m[q]==2&&!in)continue;if(m[q]==1&&!in)continue;m[q]=in?2:1;
   for(int j=0;j<k;j++)o[q*k+j]=w*A[(3*i)*k+j]+u*A[(3*i+1)*k+j]+v*A[(3*i+2)*k+j];}}}
static inline uint32_t h(int x,int y,int z){uint32_t n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return n^(n>>16);}
static float vn(float x,float y,float z){int i=floorf(x),j=floorf(y),k=floorf(z);x-=i;y-=j;z-=k;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
#define H_(a,b,c) ((h(i+a,j+b,k+c)&0xffffff)/16777216.f)
 float a=H_(0,0,0)+(H_(1,0,0)-H_(0,0,0))*x,b=H_(0,1,0)+(H_(1,1,0)-H_(0,1,0))*x,c=H_(0,0,1)+(H_(1,0,1)-H_(0,0,1))*x,d=H_(0,1,1)+(H_(1,1,1)-H_(0,1,1))*x;a+=(b-a)*y;c+=(d-c)*y;return a+(c-a)*z;}
void fbm(int n,const float*p,float f,int oct,float g,float*o){for(int i=0;i<n;i++){float s=0,a=1,t=0,q=f;for(int k=0;k<oct;k++){s+=a*vn(p[3*i]*q+17.3f*k,p[3*i+1]*q+9.1f*k,p[3*i+2]*q+3.7f*k);t+=a;a*=g;q*=2.03f;}o[i]=s/t-.5f;}}
// Worley 3D: d1,d2,id
void wor(int n,const float*p,float f,float jit,float*o){for(int i=0;i<n;i++){float x=p[3*i]*f,y=p[3*i+1]*f,z=p[3*i+2]*f;int a=floorf(x),b=floorf(y),c=floorf(z);float d1=9,d2=9;uint32_t id=0;for(int k=-1;k<2;k++)for(int l=-1;l<2;l++)for(int m=-1;m<2;m++){uint32_t q=h(a+k,b+l,c+m);float u=a+k+.5f+jit*(((q&1023)/1023.f)-.5f)-x,v=b+l+.5f+jit*((((q>>10)&1023)/1023.f)-.5f)-y,w=c+m+.5f+jit*((((q>>20)&1023)/1023.f)-.5f)-z;float d=u*u+v*v+w*w;if(d<d1){d2=d1;d1=d;id=q;}else if(d<d2)d2=d;}o[3*i]=sqrtf(d1);o[3*i+1]=sqrtf(d2);o[3*i+2]=((id*2654435761u)>>8)/16777216.f;}}
