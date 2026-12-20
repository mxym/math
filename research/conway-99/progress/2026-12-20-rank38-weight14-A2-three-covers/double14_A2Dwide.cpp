#include<bits/stdc++.h>
using namespace std;using U=uint64_t;long long tails=0, poolsum=0;int pc(U x){return __builtin_popcountll(x);}int bt(U x,int j){return x>>j&1;}int ct(U x){return __builtin_ctzll(x);}
bool screen(vector<U>&G,const vector<U>& base,const array<U,3>&sup,const array<U,3>&D,int n,int &words,vector<U>&out){
 int cap[60][60]{},co[60][60]{};U ban[60]{},W[60]{};for(int i=0;i<n;i++)for(int j=0;j<n;j++){cap[i][j]=(i==j)?14-pc(G[i]):2-bt(G[i],j)-pc(G[i]&G[j]);if(cap[i][j]<0)return 0;if(!cap[i][j])ban[i]|=1ull<<j;}
 U Deli=((1ull<<n)-1)^((1ull<<21)-1);int tot=0;
 auto run=[&](auto&&me,U z,U rem,U ones,U twos)->void{
 // ones,two are old vertices already seeing >=1 or >=2 neighbors of z or affected by z selfadjacent-slot.
 int h=pc(z),ub=(h>=3)?1:99-n;for(U a=z;a;a&=a-1)for(U b=a;b;b&=b-1)ub=min(ub,cap[ct(a)][ct(b)]);if(!ub)return;
 for(U a=z;a;a&=a-1)for(U b=a;b;b&=b-1)co[ct(a)][ct(b)]+=ub;
 tot+=ub;words++;out.push_back(z);
 while(rem){int a=ct(rem);rem&=rem-1;U effect=G[a]|(1ull<<a);if(effect&twos)continue;me(me,z|(1ull<<a),rem&~ban[a],ones|effect,twos|(effect&ones));}};
 for(U m:base){U rem=Deli;U once=0,two=0;bool yes=true;for(U t=m;t;t&=t-1){int a=ct(t);if(ban[a]&m){yes=false;break;}rem&=~ban[a];U ef=G[a]|(1ull<<a);if(ef&two){yes=false;break;}two|=ef&once;once|=ef;}if(yes)run(run,m,rem,once,two);}
 if(tot<99-n)return 0;for(int a=0;a<21;a++)for(int b=a;b<21;b++)if(co[a][b]<cap[a][b])return 0;return true;
}
int main(int argc,char**av){int start=argc>1?atoi(av[1]):4,end=argc>2?atoi(av[2]):7,lim=argc>3?atoi(av[3]):1000000;ifstream f("double14-A2forms.tsv");int id,C[21];while(f>>id){for(auto&c:C)f>>c;vector<U>G0(21);for(U&g:G0)f>>g;if(id<start||id>=end)continue;array<U,3>p{},D0{};for(int h=0;h<3;h++){for(int i=0;i<21;i++)if(C[i]/2!=h)p[h]|=1ull<<i;for(int i=0;i<21;i++)if(C[i]/2==h&&pc(G0[i]&p[h])==4)D0[h]|=1ull<<i;}
 ifstream b("double14-A2words-"+to_string(id)+".tsv");vector<U>free;U a;int u,c1,c2,c3;while(b>>a>>u>>c1>>c2>>c3)if(pc(a&p[0])!=4&&pc(a&p[1])!=4&&pc(a&p[2])!=4)free.push_back(a);
 ifstream fi("double14-A2covers-"+to_string(id)+".tsv");ofstream out("double14-A2Dwidepre-"+to_string(id)+".tsv");int ix,n;ofstream bn("double14-A2Dwide-"+to_string(id)+".bin",ios::binary);int visit=0,pass=0,mini=INT_MAX,mx=0;set<int>cov;long long num=0;string line;while(visit<lim&&getline(fi,line)){ix=visit;stringstream ss(line);vector<U>g=G0,vm;U a;while(ss>>a)vm.push_back(a);int n=vm.size();vector<int>es(n);auto D=D0;for(int j=0;j<n;j++){g.push_back(vm[j]|(U(es[j])<<21));for(int k=0;k<21;k++)if(bt(vm[j],k))g[k]|=1ull<<(21+j);for(int h=0;h<3;h++)if(pc(vm[j]&p[h])==4)D[h]|=1ull<<(21+j);}
 int sz=0;vector<U>ans;if(screen(g,free,p,D,21+n,sz,ans)){int n0=g.size(),n1=ans.size();bn.write((char*)&visit,4);bn.write((char*)&ix,4);bn.write((char*)&n0,4);bn.write((char*)&n1,4);bn.write((char*)g.data(),8*n0);bn.write((char*)ans.data(),8*n1);pass++;cov.insert(ix);out<<visit<<" "<<ix<<" "<<sz<<"\n";}
 num+=sz;mini=min(mini,sz);mx=max(mx,sz);visit++;}
 cout<<id<<" graphs "<<visit<<" pass "<<pass<<" covers "<<cov.size()<<" word-range "<<mini<<":"<<mx<<" total "<<num<<endl;
}}
