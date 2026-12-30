#define main oldmain
#include "front17.cpp"
#undef main
int wmasks[8]{};
#include "split.hpp"
int main(int ac,char**v){assert(ac==5);int from=atoi(v[3]),to=atoi(v[4]),h=0;for(int i=0;i<8;i++)for(int j=0;j<v[1][i]-'0';j++)c[h++]=i;assert(h==N);for(int s=1;s<8;s++){int w=0;for(int i=0;i<N;i++)if(pop(c[i]&s)%2)w|=1<<i;wmasks[s]=w;int n=pop(w);if(n==6||n==8||n==10)word.push_back(w);}col={(1<<N)-1};L hi,m,lo;FILE*f=fopen(v[2],"r");assert(f);assert(fscanf(f,"%llu%llu%llu",&hi,&m,&lo)==3);U kn( (X(m)<<64)|lo,hi);Set F;int i=0;while(fscanf(f,"%llu%llu%llu",&hi,&m,&lo)==3){if(i>=to)break;if(i++<from)continue;U g((X(m)<<64)|lo,hi);auto re=lift(g,word);Split ss(F,re);ss.run(g,kn);fprintf(stderr,"ID %d nodes%lld raw%lld ok%lld unique%zu\n",i-1,ss.nodes,ss.raw,ss.ok,F.size());}vector<U>out(F.begin(),F.end());sort(out.begin(),out.end());for(U g:out)print(g);fprintf(stderr,"DONE %d %d %zu\n",from,to,F.size());}
