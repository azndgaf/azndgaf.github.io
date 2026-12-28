// Traçador de caminho mínimo para as salas atrás do vidro. gcc -O3 -march=native -ffast-math -fopenmp salas.c -o salas -lm
// entrada: cena.txt (prim por linha) e texturas .rgb 1024x1024; saída: 512x512 float rgb
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct{float x,y,z;}V;
static inline V v(float a,float b,float c){V r={a,b,c};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);} static inline V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V norm(V a){return mul(a,1.f/sqrtf(dot(a,a)));}
typedef struct{int t;V c,h;float cs,sn;V cor;float em,brilho;int tex;float esc;V lo,hi;}P;   // t 0 caixa, 1 elipsoide, 2 cilindro em pé
typedef struct{V lo,hi;int a,n,e,d;}N;
P*pr;int np;N*no;int nn;int*ix;unsigned char*tx[32];static float L2[256];
static float W,H,D,AMB[3];
static int ax;static float cc(int i){V a=pr[i].lo,b=pr[i].hi;return ax==0?a.x+b.x:ax==1?a.y+b.y:a.z+b.z;}
static int cmp(const void*a,const void*b){float x=cc(*(int*)a),y=cc(*(int*)b);return x<y?-1:x>y;}
int build(int a,int n){int k=nn++;V lo=v(1e9,1e9,1e9),hi=v(-1e9,-1e9,-1e9);for(int i=a;i<a+n;i++){P*p=&pr[ix[i]];lo.x=fminf(lo.x,p->lo.x);lo.y=fminf(lo.y,p->lo.y);lo.z=fminf(lo.z,p->lo.z);hi.x=fmaxf(hi.x,p->hi.x);hi.y=fmaxf(hi.y,p->hi.y);hi.z=fmaxf(hi.z,p->hi.z);}
 no[k].lo=lo;no[k].hi=hi;no[k].a=a;no[k].n=n;if(n>3){V e=sub(hi,lo);ax=e.x>e.y&&e.x>e.z?0:e.y>e.z?1:2;qsort(ix+a,n,sizeof(int),cmp);int m=n/2;no[k].n=0;int l=build(a,m);int r=build(a+m,n-m);no[k].e=l;no[k].d=r;}return k;}
typedef struct{float t;V n;int p;float u,w;}Hit;
static void isect(int i,V o,V d,Hit*h){P*p=&pr[i];V q=sub(o,p->c);V O=v(q.x*p->cs-q.z*p->sn,q.y,q.x*p->sn+q.z*p->cs),R=v(d.x*p->cs-d.z*p->sn,d.y,d.x*p->sn+d.z*p->cs);V n;float t;
 if(p->t==0){V iv=v(1/R.x,1/R.y,1/R.z);float a=(-p->h.x-O.x)*iv.x,b=(p->h.x-O.x)*iv.x,c=(-p->h.y-O.y)*iv.y,e=(p->h.y-O.y)*iv.y,f=(-p->h.z-O.z)*iv.z,g=(p->h.z-O.z)*iv.z;
  float ta=fminf(a,b),tb=fminf(c,e),tc=fminf(f,g),t0=fmaxf(ta,fmaxf(tb,tc)),t1=fminf(fmaxf(a,b),fminf(fmaxf(c,e),fmaxf(f,g)));if(t1<t0||t1<1e-4f)return;t=t0;if(t<1e-4f)return;if(t>=h->t)return;
  n=t0==ta?v(R.x>0?-1:1,0,0):t0==tb?v(0,R.y>0?-1:1,0):v(0,0,R.z>0?-1:1);V P0=add(O,mul(R,t));if(t0==ta){h->u=P0.z;h->w=P0.y;}else if(t0==tb){h->u=P0.x;h->w=P0.z;}else{h->u=P0.x;h->w=P0.y;}}
 else if(p->t==1){V Oh=v(O.x/p->h.x,O.y/p->h.y,O.z/p->h.z),Rh=v(R.x/p->h.x,R.y/p->h.y,R.z/p->h.z);float A=dot(Rh,Rh),B=dot(Oh,Rh),C=dot(Oh,Oh)-1,q2=B*B-A*C;if(q2<0)return;t=(-B-sqrtf(q2))/A;if(t<1e-4f||t>=h->t)return;V P0=add(Oh,mul(Rh,t));n=norm(v(P0.x/p->h.x,P0.y/p->h.y,P0.z/p->h.z));h->u=P0.x;h->w=P0.y;}
 else{float A=R.x*R.x+R.z*R.z,B=O.x*R.x+O.z*R.z,C=O.x*O.x+O.z*O.z-p->h.x*p->h.x,q2=B*B-A*C;float best=1e9;if(q2>0){t=(-B-sqrtf(q2))/A;float y=O.y+t*R.y;if(t>1e-4f&&fabsf(y)<=p->h.y){best=t;n=norm(v(O.x+t*R.x,0,O.z+t*R.z));}}
  float ty=((R.y>0?-p->h.y:p->h.y)-O.y)/R.y;if(ty>1e-4f&&ty<best){float x=O.x+ty*R.x,z=O.z+ty*R.z;if(x*x+z*z<=p->h.x*p->h.x){best=ty;n=v(0,R.y>0?-1:1,0);}}if(best>=h->t)return;t=best;h->u=0;h->w=0;}
 h->t=t;h->p=i;h->n=v(n.x*p->cs+n.z*p->sn,n.y,-n.x*p->sn+n.z*p->cs);}
static Hit trace(V o,V d){Hit h;h.t=1e8;h.p=-1;int st[64],s=0;st[s++]=0;V iv=v(1/d.x,1/d.y,1/d.z);while(s){N*n=&no[st[--s]];float a=(n->lo.x-o.x)*iv.x,b=(n->hi.x-o.x)*iv.x,c=(n->lo.y-o.y)*iv.y,e=(n->hi.y-o.y)*iv.y,f=(n->lo.z-o.z)*iv.z,g=(n->hi.z-o.z)*iv.z;
 float t0=fmaxf(fminf(a,b),fmaxf(fminf(c,e),fminf(f,g))),t1=fminf(fmaxf(a,b),fminf(fmaxf(c,e),fmaxf(f,g)));if(t1<t0||t1<0||t0>h.t)continue;if(n->n){for(int i=0;i<n->n;i++)isect(ix[n->a+i],o,d,&h);}else{st[s++]=n->e;st[s++]=n->d;}}return h;}
static inline unsigned rn(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return*s;} static inline float rf(unsigned*s){return (rn(s)>>8)*(1.f/16777216.f);}
int main(int c,char**g){FILE*f=fopen(g[1],"r");int spp=atoi(g[3]);for(int i=0;i<256;i++){float s=i/255.f;L2[i]=s<=.04045f?s/12.92f:powf((s+.055f)/1.055f,2.4f);}
 if(fscanf(f,"%f %f %f %f %f %f %d",&W,&H,&D,AMB,AMB+1,AMB+2,&np)!=7)return 1;pr=calloc(np,sizeof(P));ix=malloc(np*4);no=calloc(np*2+4,sizeof(N));
 for(int i=0;i<np;i++){P*p=&pr[i];float a;if(fscanf(f,"%d %f %f %f %f %f %f %f %f %f %f %f %f %d %f",&p->t,&p->c.x,&p->c.y,&p->c.z,&p->h.x,&p->h.y,&p->h.z,&a,&p->cor.x,&p->cor.y,&p->cor.z,&p->em,&p->brilho,&p->tex,&p->esc)!=15)return 2;
  p->cs=cosf(a);p->sn=sinf(a);float ex=fabsf(p->cs)*p->h.x+fabsf(p->sn)*(p->t==2?p->h.x:p->h.z),ez=fabsf(p->sn)*p->h.x+fabsf(p->cs)*(p->t==2?p->h.x:p->h.z);if(p->t==2)ex=ez=p->h.x;p->lo=v(p->c.x-ex,p->c.y-p->h.y,p->c.z-ez);p->hi=v(p->c.x+ex,p->c.y+p->h.y,p->c.z+ez);ix[i]=i;
  if(p->tex>=0&&!tx[p->tex]){char n[256];sprintf(n,"%s/t%02d.rgb",g[4],p->tex);FILE*q=fopen(n,"rb");tx[p->tex]=malloc(1024*1024*3);if(!q||fread(tx[p->tex],1,1024*1024*3,q)==0)return 3;fclose(q);}}
 build(0,np);int S=512;float*im=calloc(S*S*4,4);int*lz=malloc(np*4),nl=0;for(int i=0;i<np;i++)if(pr[i].em>1)lz[nl++]=i;
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<S;y++)for(int x=0;x<S;x++){unsigned s=(y*S+x)*2654435761u+12345u;s|=1;V a=v(0,0,0);float zz=0;for(int k=0;k<spp;k++){
  V pe=v(((x+rf(&s))/S-.5f)*W,(1-(y+rf(&s))/S)*H,0),o=v(0,H*.5f,W),d=norm(sub(pe,o));o=add(pe,mul(d,1e-3f));V th=v(1,1,1),L=v(0,0,0);
  int esp=1;for(int b=0;b<6;b++){Hit h=trace(o,d);if(b==0){Hit g=h;V oo=o;for(int e=0;e<12&&g.p>=0&&(pr[g.p].em>1||(pr[g.p].t==2&&pr[g.p].h.x<.012f));e++){oo=add(oo,mul(d,g.t+2e-3f));g=trace(oo,d);}zz+=fminf(g.p<0?D:-(oo.z+d.z*g.t),D);}if(h.p<0){L=add(L,had(th,v(AMB[0],AMB[1],AMB[2])));break;}P*p=&pr[h.p];V al=p->cor;if(p->tex>=0){int u=(int)floorf(h.u/p->esc*1024)&1023,w=(int)floorf(h.w/p->esc*1024)&1023;unsigned char*q=tx[p->tex]+3*(w*1024+u);al=had(al,v(L2[q[0]]*4,L2[q[1]]*4,L2[q[2]]*4));}
   if(p->em>0){if(p->em<=1||esp)L=add(L,had(th,mul(al,b==0?fminf(p->em,3.f):fminf(p->em,8.f))));if(p->em>1)break;}
   V n=h.n;o=add(add(o,mul(d,h.t)),mul(n,1e-3f));float co=-dot(n,d),fr=p->brilho*(.06f+.94f*powf(1-fmaxf(co,0),5));if(rf(&s)<fr){d=add(d,mul(n,2*co));V j=v(rf(&s)-.5f,rf(&s)-.5f,rf(&s)-.5f);d=norm(add(d,mul(j,.06f)));if(dot(d,n)<=0)break;esp=1;}
   else{th=had(th,al);esp=0;
    if(nl){P*l=&pr[lz[(int)(rf(&s)*nl)%nl]];V q,ln;float ar;V vc=sub(l->c,o);
     if(l->t==1){V dd=norm(mul(vc,-1));V e=norm(v(rf(&s)-.5f,rf(&s)-.5f,rf(&s)-.5f));if(dot(e,dd)<0)e=mul(e,-1);ln=e;q=add(l->c,had(e,l->h));ar=6.2832f*l->h.x*l->h.x;}
     else{float ax=l->h.y*l->h.z,ay=l->h.x*l->h.z,az=l->h.x*l->h.y,u=rf(&s)*2-1,w=rf(&s)*2-1;if(ay>=ax&&ay>=az){float g=vc.y>0?-1:1;ln=v(0,g,0);q=add(l->c,v(u*l->h.x,g*l->h.y,w*l->h.z));ar=4*ay;}else if(ax>=az){float g=vc.x>0?-1:1;ln=v(g,0,0);q=add(l->c,v(g*l->h.x,u*l->h.y,w*l->h.z));ar=4*ax;}else{float g=vc.z>0?-1:1;ln=v(0,0,g);q=add(l->c,v(u*l->h.x,w*l->h.y,g*l->h.z));ar=4*az;}}
     V dl=sub(q,o);float d2=dot(dl,dl),dd=sqrtf(d2);dl=mul(dl,1/dd);float c1=dot(dl,n),c2=-dot(dl,ln);if(c1>0&&c2>0){Hit hs=trace(o,dl);if(hs.p==(int)(l-pr)||hs.t>dd-2e-3f)L=add(L,had(th,mul(l->cor,l->em*c1*c2*ar*nl/(3.14159f*fmaxf(d2,.02f)))));}}
    float r1=6.2831853f*rf(&s),r2=rf(&s),r=sqrtf(r2);V t=fabsf(n.y)>.9f?v(1,0,0):v(0,1,0);V u=norm(v(t.y*n.z-t.z*n.y,t.z*n.x-t.x*n.z,t.x*n.y-t.y*n.x)),w=v(n.y*u.z-n.z*u.y,n.z*u.x-n.x*u.z,n.x*u.y-n.y*u.x);d=add(add(mul(u,r*cosf(r1)),mul(w,r*sinf(r1))),mul(n,sqrtf(1-r2)));}
   float m=fmaxf(th.x,fmaxf(th.y,th.z));if(b>2){if(rf(&s)>m)break;th=mul(th,1/m);}}
  float q=fmaxf(L.x,fmaxf(L.y,L.z));if(q>6)L=mul(L,6/q);a=add(a,L);}
  float*q=im+4*(y*S+x);q[0]=a.x/spp;q[1]=a.y/spp;q[2]=a.z/spp;q[3]=zz/spp/D;}
 f=fopen(g[2],"wb");fwrite(im,4,S*S*4,f);fclose(f);return 0;}
