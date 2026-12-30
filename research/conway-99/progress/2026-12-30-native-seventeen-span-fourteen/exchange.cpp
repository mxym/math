#define main previousmain
#include "front.cpp"
#undef main
int main(int ac,char**av){assert(ac==2);FILE*f=fopen(av[1],"r");assert(f);Set db;L h,l;while(fscanf(f,"%llu%llu",&h,&l)==2)db.insert(U(h)<<64|l);fclose(f);col={65535};int id,M;while(scanf("%d %llu %llu %d",&id,&h,&l,&M)==4){U g=U(h)<<64|l;assert(db.count(g));printf("%d %d",id,M);for(int s=0;s<M;s++){int m;assert(scanf("%d",&m)==1);bool ok=true;for(int j=0;j<16&&ok;j++){U q=g;for(int k=0;k<16;k++)if(j!=k&&((q>>pos(j,k)^(m>>k))&1))q^=U(1)<<pos(j,k);if(psd(q,0)&&!db.count(can.run(q,false)))ok=false;}printf(" %d",ok);}printf("\n");}}
