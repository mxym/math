#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;using P=pair<int,int>;using W=vector<vector<P>>;U b(int i){return 1ULL<<i;}int pc(U v){return __builtin_popcountll(v);}
using VV=vector<int>;
struct GG{int h,seq;U G[26];};int ff[144][2][26]{};vector<GG> gs;
W matching(U Z[],VV a,VV c,bool self){
 W out;VV l,r;for(int j:a){int deg=0;for(int k:c)if(Z[j]&b(k))deg++;if(deg>1||(!deg&&j<26))return out;if(!deg)l.push_back(j);}
 if(self){if(l.size()%2)return out;function<void(VV,vector<P>)> run=[&](VV x,vector<P> v){if(x.empty()){out.push_back(move(v));return;}int i=x.back();x.pop_back();for(int k:x){VV y=x;y.erase(find(y.begin(),y.end(),k));auto w=v;w.push_back({i,k});run(move(y),move(w));}};run(l,{});}
 else{for(int j:c){int d=0;for(int k:a)if(Z[j]&b(k))d++;if(d>1||(!d&&j<26))return out;if(!d)r.push_back(j);}if(r.size()!=l.size())return out;
 do{vector<P> v;for(int i=0;i<l.size();i++)v.push_back({l[i],r[i]});out.push_back(move(v));}while(next_permutation(r.begin(),r.end()));}return out;
}
long long nd=0,nv=0;
int main(int argc,char**argv){
 ifstream f("near26hosts.raw");string l,s;for(int i=0;i<144;i++){getline(f,l);istringstream z(l);z>>s;int t;for(int j=0;j<26;j++)z>>t;
 for(auto& w:ff[i])for(int&a:w)z>>a;}
 ifstream f2("near26.complete");while(getline(f2,l))if(l.substr(0,5)=="CORE "){GG k;istringstream z(l);z>>s>>k.h>>k.seq;for(U&v:k.G)z>>v;gs.push_back(k);}assert(gs.size()==971);
 int t0=argc>1?atoi(argv[1]):0,t1=argc>2?atoi(argv[2]):971;int ci=0,rid=-1;
 while(getline(cin,l)){for(char&c:l)if(!isdigit(c))c=' ';istringstream z(l);int id,h,seq;z>>id>>h>>seq;if(id<t0||id>=t1)continue;
 if(id!=rid){if(rid>=0)cerr<<rid<<" total "<<ci<<" "<<nd<<" "<<nv<<endl;rid=id;ci=0;}ci++;
 assert(gs[id].h==h&&gs[id].seq==seq);
 U K[39]{};copy_n(gs[id].G,26,K);for(int j=26;j<39;j++){z>>K[j];for(int i=0;i<26;i++)if(K[j]&b(i))K[i]|=b(j);}int hts[2][39];U pos[4]{},neg[4]{};VV aa,bb;
 for(int i=0;i<39;i++){if(i>1){if(K[i]&1&&!(K[i]&2))aa.push_back(i);if(K[i]&2&&!(K[i]&1))bb.push_back(i);}for(int t=0;t<2;t++){
 int x=i<26?ff[h][t][i]:0;if(x>0)pos[t]|=b(i);if(x<0)neg[t]|=b(i);
 int v=(i==t?3:0)-!!(K[t]&b(i))+(t?1:-1)*(i<26?ff[h][0][i]+ff[h][1][i]:0);if(v==1)pos[2+t]|=b(i);else if(v==-1)neg[2+t]|=b(i);else if(v)abort();}}
 assert(aa.size()==12&&bb.size()==12&&pc(pos[2])==6&&pc(pos[3])==6&&pc(neg[2])==17&&pc(neg[3])==17&&pc(K[0])==14&&pc(K[1])==14);
 W wa=matching(K,aa,aa,true),wb=matching(K,bb,bb,true),wc=matching(K,aa,bb,false);vector<pair<int,vector<P>>> ops;vector<W> ws={wa,wb,wc};
 auto good=[&](int k){
 for(int i=0;i<39;i++){
 if(pc(K[i])>14)return false;
 for(int j=0;j<i;j++)if(pc(K[i]&K[j])>2-!!(K[i]&b(j)))return false;
 if(k!=3)continue;
 for(int t=0;t<4;t++){int nq=(t>=2),v=!!(pos[t]&b(i))-!!(neg[t]&b(i));
 int a=pc(K[i]&pos[t]),bb=pc(K[i]&neg[t]);if(bb-a!=2*nq+4*v)return false;
 if(nq&&(v>0?a!=int(i<2):v<0?bb>1:a>3))return false;
 if(!nq&&(v>0? a!=0:v<0?bb!=0:a>2))return false;}}
 return true;};
 if(!good(0))continue;
 for(int t=0;t<2;t++){U hi=0;for(int i=0;i<39;i++){if((pos[t]|neg[t])&b(i))continue;
 if(pc(K[i]&pos[t])==2)hi|=b(i);}if(pc(hi)>8){ws[0].clear();break;}
 for(int i=0;i<39;i++)if((hi&b(i))&&(K[i]&hi)){ws[0].clear();break;}}
 vector<P> added;
 auto dfs=[&](auto&&self,int k)->void{if(k==3){nv++;cout<<id<<" "<<h<<" "<<seq<<" "<<ci;for(U n:K)cout<<" "<<n;cout<<"\n";return;}
 for(auto &w:ws[k]){nd++;for(auto [i,j]:w)K[i]|=b(j),K[j]|=b(i);
 if(good(k+1))self(self,k+1);for(auto [i,j]:w)K[i]^=b(j),K[j]^=b(i);}};dfs(dfs,0);
 }cerr<<"FULL "<<nd<<" "<<nv<<endl;
}
