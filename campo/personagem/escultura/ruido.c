// ruído de gradiente e células (poro) em 3D para esculpir ponto a ponto
#include <math.h>
#include <stdint.h>
static inline uint32_t h(int x,int y,int z,uint32_t s){uint32_t a=x*374761393u+y*668265263u+z*2147483647u+s*1274126177u;a=(a^(a>>13))*1274126177u;a^=a>>16;a*=2246822519u;return a^(a>>13);}
static inline float g(uint32_t a,float x,float y,float z){float u=((a&1023)/511.5f-1),v=(((a>>10)&1023)/511.5f-1),w=(((a>>20)&1023)/511.5f-1);return u*x+v*y+w*z;}
#define F(t) (t*t*t*(t*(t*6-15)+10))
void grad(int n,const float*p,float*o,uint32_t s){
#pragma omp parallel for
 for(int i=0;i<n;i++){float x=p[3*i],y=p[3*i+1],z=p[3*i+2];int X=floorf(x),Y=floorf(y),Z=floorf(z);x-=X;y-=Y;z-=Z;float u=F(x),v=F(y),w=F(z),r=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++)r+=(a?u:1-u)*(b?v:1-v)*(c?w:1-w)*g(h(X+a,Y+b,Z+c,s),x-a,y-b,z-c);o[i]=r;}}
// f1, f2 e sorteio da célula
void cel(int n,const float*p,float*f1,float*f2,float*id,uint32_t s){
#pragma omp parallel for
 for(int i=0;i<n;i++){int X=floorf(p[3*i]),Y=floorf(p[3*i+1]),Z=floorf(p[3*i+2]);float a1=9,a2=9,q=0;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++){uint32_t k=h(X+a,Y+b,Z+c,s);float dx=X+a+(k&1023)/1023.f-p[3*i],dy=Y+b+((k>>10)&1023)/1023.f-p[3*i+1],dz=Z+c+((k>>20)&1023)/1023.f-p[3*i+2],d=dx*dx+dy*dy+dz*dz;if(d<a1){a2=a1;a1=d;q=(h(X+a,Y+b,Z+c,s+7)&4095)/4095.f;}else if(d<a2)a2=d;}f1[i]=sqrtf(a1);f2[i]=sqrtf(a2);id[i]=q;}}
