#include <bits/stdc++.h>
using namespace std;using U=uint32_t;
int pc(U x){return __builtin_popcount(x);}int lo(U x){return __builtin_ctz(x);}U b(int i){return U(1)<<i;}
int main(){string line;long long all[3]={},keep[3]={};while(getline(cin,line)){if(line.substr(0,2)!="F ")continue;
 stringstream s(line);char F;int typ,id,p,n,x0,y0,d,e,k;s>>F>>typ>>id>>p>>n>>x0>>y0>>d>>e>>k>>hex;
 U f[12],g[12]={},x[2]={U(x0&4095),U(x0>>12)},y[2]={U(y0&4095),U(y0>>12)};for(int i=0;i<12;i++){s>>f[i];for(U t=f[i];t;t&=t-1)g[lo(t)]|=b(i);}vector<U> ends(k);for(auto&v:ends)s>>v;
 U a=0,c=0;for(int i=0;i<12;i++){if(!(p&b(i))&&(f[i]&n))a|=b(i);if(!(n&b(i))&&(g[i]&p))c|=b(i);}
 assert(pc(a)==pc(y[0])+pc(y[1])&&pc(c)==pc(x[0])+pc(x[1]));
 // Generate in the lexicographic order of combinations, for literal cross-comparison.
 auto ds=[](U m,int k){vector<U>out;function<void(U,int,U)> dfs=[&](U left,int k,U v){if(k==0){out.push_back(v);return;}while(pc(left)>=k){U j=left&-left;left^=j;dfs(left,k-1,v|j);}};dfs(m,k,0);return out;};
 for(U a0:ds(a,pc(y[0])))for(U c0:ds(c,pc(x[0]))){all[typ]++;U A[28];
 for(int i=0;i<12;i++){A[i]=f[i]<<12;A[12+i]=g[i];}
 for(int j=0;j<2;j++){A[24+j]=x[j]|((j?(c^c0):c0)<<12)|U((d>>(2*j))&3)<<26;
 A[26+j]=(y[j]<<12)|(j?(a^a0):a0)|U((d>>j)&1)<<24|U((d>>(j+2))&1)<<25;}
 for(int j=24;j<28;j++)for(U t=A[j]&0xffffff;t;t&=t-1)A[lo(t)]|=b(j);
 bool ok=true;for(int i=0;i<28&&ok;i++)for(int j=0;j<i;j++)if(pc(A[i]&A[j])+bool(A[i]&b(j))>2){ok=false;break;}
 if(!ok)continue;keep[typ]++;cout<<"G "<<dec<<typ<<" "<<p<<" "<<n<<hex;for(auto z:A)cout<<" "<<z;for(auto z:ends)cout<<" "<<z;cout<<"\n";}
 }for(int t=0;t<3;t++)cerr<<all[t]<<" "<<keep[t]<<"\n";}

