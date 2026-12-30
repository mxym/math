#include<bits/stdc++.h>
using namespace std;int pc(int k){return __builtin_popcount((unsigned)k);}int A[12],e,pop[4096],dem[12],cap[12][12];long long nodes,fin,extend,dups;int n4,n6;vector<int>chosen,opts;
int quota(int m,int i){return 2-((m>>i)&1)-pc(m&A[i]);}
bool rowf(int m){int Q[12],D=14-pc(m);for(int a=0;a<12;a++)Q[a]=quota(m,a);
 vector<int>G;array<vector<int>,12>inc;for(int z=1;z<4096;z++){if(pop[z]<=0||pc(z&m)>1)continue;bool ok=true;for(int k=z;k;k&=k-1)if(!Q[__builtin_ctz((unsigned)k)]){ok=false;break;}if(!ok)continue;
 for(int k=0;k<pop[z]-(m==z);k++)G.push_back(z);}
 // physical two same nonzero neighbor masks size>=2 cannot be two neighbors here if already share their support pair (two common O and this row).
 sort(G.begin(),G.end());G.erase(unique(G.begin(),G.end()),G.end());for(int i=0;i<(int)G.size();i++)for(int k=G[i];k;k&=k-1)inc[__builtin_ctz((unsigned)k)].push_back(i);vector<unsigned char>off(G.size());int used=0;
 auto rec=[&](auto&&self,int d,int left)->bool{
  if(!left)return d<=D&&D-d<=pop[0]-(m==0);
  if(d>=D)return false;
  int q=-1,best=100000; vector<int>cand;
  for(int j=0;j<12;j++)if(Q[j]){vector<int>ls;for(int h:inc[j])if(!off[h]){bool ok=true;for(int k=G[h];k;k&=k-1)if(!Q[__builtin_ctz((unsigned)k)]){ok=false;break;}if(ok)ls.push_back(h);}if((int)ls.size()<Q[j])return false;if((int)ls.size()<best){best=ls.size();q=j;cand=move(ls);}}assert(q>=0);
  vector<int>tr;for(int i:cand){int z=G[i];off[i]=1;tr.push_back(i);for(int k=z;k;k&=k-1)Q[__builtin_ctz((unsigned)k)]--;bool ok=self(self,d+1,left-pc(z));for(int k=z;k;k&=k-1)Q[__builtin_ctz((unsigned)k)]++;if(ok){for(int h:tr)off[h]=0;return true;}}for(int h:tr)off[h]=0;return false;};
 return rec(rec,0,accumulate(Q,Q+12,0));
}
bool full(){
 memset(pop,0,sizeof pop);for(int w:chosen)pop[w]++;for(int i=0;i<12;i++)for(int j=0;j<i;j++)pop[(1<<i)|(1<<j)]=cap[i][j];pop[0]=87-accumulate(pop,pop+4096,0);if(pop[0]<0)return false;
 for(int i=0;i<12;i++){int k=0;for(int m=0;m<4096;m++)if(m>>i&1)k+=pop[m];if(k+pc(A[i])!=14)return false;}
 fin++;for(int w:chosen)if(!rowf(w))return false;
 for(int w=0;w<4096;w++)if(pop[w]&&pc(w)<=2&&!rowf(w))return false;
 return true;
}
bool ok(int z){int h=pc(z)==6?2:1;for(int k=z;k;k&=k-1){int i=__builtin_ctz((unsigned)k);if(dem[i]<h)return false;for(int j=0;j<i;j++)if((z>>j&1)&&!cap[i][j])return false;}for(int v:chosen)if(pc(z&v)>2)return false;return true;}
void mark(int z,int a){int h=pc(z)==6?2:1;for(int k=z;k;k&=k-1){int i=__builtin_ctz((unsigned)k);dem[i]-=h*a;for(int j=0;j<i;j++)if(z>>j&1)cap[i][j]-=a;}}
int budget=200000;
void search(vector<int> const &ls,int a4,int a6,bool all){if((!all&&extend)||nodes>=budget)return;nodes++;if(!a4&&!a6){if(accumulate(dem,dem+12,0)==0&&full())extend++;return;}
 vector<int>good,by[12];for(int z:ls)if((pc(z)==6?a6:a4)&&ok(z)){good.push_back(z);for(int k=z;k;k&=k-1)by[__builtin_ctz((unsigned)k)].push_back(z);}
 int b=-1;for(int i=0;i<12;i++)if(dem[i]){int v=0;for(int z:by[i])v+=pc(z)==6?2:1;if(v<dem[i])return;if(b<0||by[i].size()<by[b].size())b=i;}
 if(b<0)return;
 for(int z:by[b]){chosen.push_back(z);mark(z,1);vector<int>rest;for(int w:good)if(!(w>>b&1)||w>z)rest.push_back(w);search(rest,a4-(pc(z)==4),a6-(pc(z)==6),all);mark(z,-1);chosen.pop_back();if((!all&&extend)||nodes>=budget)return;}
}
int main(int argc,char**argv){bool all=argc>1;int id;while(cin>>id){for(int &v:A)cin>>v;int h=0,j=0;e=0;iota(dem,dem+12,0);for(int a=0;a<12;a++){int v=pc(A[a]);e+=v/2;h+=(v==4);j+=(v==6);int d=4-v/2;for(int b=0;b<12;b++)if(A[a]>>b&1)d-=pc(A[b])/2-1;dem[a]=d;for(int b=0;b<a;b++)cap[a][b]=2-(A[a]>>b&1)-pc(A[a]&A[b]);}
 vector<int> V;for(int z=1;z<4096;z++)if(pc(z)==4||pc(z)==6){bool f=true;for(int a=0;a<12;a++)if(quota(z,a)<0)f=false;if(f)V.push_back(z);}
 for(int b=j;b<=3;b++){if(j&&b!=1)continue;n6=b-j;n4=12-e/4-3*b-h;if(n4<0)continue;nodes=fin=extend=0;search(V,n4,n6,all);cout<<id<<" "<<b<<" "<<nodes<<" "<<fin<<" "<<extend<<" "<<(nodes>=budget)<<endl;}}
}
