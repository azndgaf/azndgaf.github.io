// Fios em Alembic com os atributos que o Groom da Unreal lê. grava_groom entrada.bin saida.abc
#include <Alembic/AbcGeom/All.h>
#include <Alembic/AbcCoreOgawa/All.h>
#include <cstdio>
#include <vector>
using namespace Alembic::AbcGeom;
int main(int c,char**v){
  FILE*f=fopen(v[1],"rb"); int32_t ng; if(!f||fread(&ng,4,1,f)!=1) return 1;
  OArchive arq=CreateArchiveWithInfo(Alembic::AbcCoreOgawa::WriteArchive(),v[2],"Cr1me Hed1ondo grava_groom","fio a fio, cm, eixos da Unreal");
  OXform topo(arq.getTop(),"groom");
  { auto u=topo.getSchema().getUserProperties(); OInt16Property a(u,"groom_version_major"),b(u,"groom_version_minor"); a.set(1); b.set(5); OStringProperty t(u,"groom_tool"); t.set("Cr1me Hed1ondo"); }
  int id=0;
  for(int g=0;g<ng;g++){
    char nome[33]={0}; int32_t h[4]; if(fread(nome,1,32,f)!=32||fread(h,4,4,f)!=4) return 2;   // fios, pontos por fio, grupo, e' guia?
    size_t n=h[0],k=h[1]; std::vector<V3f> P(n*k),C(n); std::vector<float> L(n*k); std::vector<V2f> U(n); std::vector<int32_t> M(n);
    if(fread(P.data(),12,n*k,f)!=n*k||fread(L.data(),4,n*k,f)!=n*k||fread(U.data(),8,n,f)!=n||fread(C.data(),12,n,f)!=n||fread(M.data(),4,n,f)!=n) return 3;
    std::vector<int32_t> nv(n,(int32_t)k),gid(n,h[2]),gi(n),guia(n,h[3]); for(size_t i=0;i<n;i++) gi[i]=id++;
    OCurves o(topo,nome); auto&s=o.getSchema();
    OFloatGeomParam::Sample w(FloatArraySample(L.data(),L.size()),kVertexScope);
    OCurvesSchema::Sample am(P3fArraySample(P.data(),P.size()),Int32ArraySample(nv.data(),nv.size()),kLinear,kNonPeriodic,w,OV2fGeomParam::Sample(),ON3fGeomParam::Sample(),kNoBasis); s.set(am);
    auto ar=s.getArbGeomParams();
    OInt32GeomParam a(ar,"groom_group_id",false,kUniformScope,1); a.set(OInt32GeomParam::Sample(Int32ArraySample(gid.data(),n),kUniformScope));
    OInt32GeomParam b(ar,"groom_id",false,kUniformScope,1); b.set(OInt32GeomParam::Sample(Int32ArraySample(gi.data(),n),kUniformScope));
    OInt32GeomParam d(ar,"groom_guide",false,kUniformScope,1); d.set(OInt32GeomParam::Sample(Int32ArraySample(guia.data(),n),kUniformScope));
    OInt32GeomParam mm(ar,"groom_clumpid",false,kUniformScope,1); mm.set(OInt32GeomParam::Sample(Int32ArraySample(M.data(),n),kUniformScope));
    OFloatGeomParam e(ar,"groom_width",false,kVertexScope,1); e.set(OFloatGeomParam::Sample(FloatArraySample(L.data(),L.size()),kVertexScope));
    OV2fGeomParam r(ar,"groom_root_uv",false,kUniformScope,1); r.set(OV2fGeomParam::Sample(V2fArraySample(U.data(),n),kUniformScope));
    OC3fGeomParam q(ar,"groom_color",false,kUniformScope,1); q.set(OC3fGeomParam::Sample(C3fArraySample((C3f*)C.data(),n),kUniformScope));
    printf("%s %zu fios x %zu\n",nome,n,k);
  } return 0; }
