#include <bits/stdc++.h>
using namespace std;using M=uint64_t;using W=uint32_t;using V=vector<int>;int pc(M x){return __builtin_popcountll(x);}int bit(M x){return __builtin_ctzll(x);}
int wr[40],sg[40],idx[6][18],loc[6][40],k[40]={};struct R{array<W,18>a;array<int,6>key;bool live;int e;};vector<R>ds[6];V share[6][6];int epos=-1,eneg=-1;
void init(){int n=0;for(int x=0;x<8;x++){int sz=4-pc(x)%2,np=(x==1||x==2)?1:2;for(int j=0;j<sz;j++){sg[n]=j<np?1:-1;wr[n++]=x;}}for(int i=0;i<3;i++)for(int j=0;j<4;j++){wr[n]=8+i;sg[n++]=0;}}
pair<M,bool> key(int f,int g,R const&r){M h=0;int pos=0;for(int i:share[f][g]){int li=loc[f][i];for(int j:share[f][g])if(i<j){if(r.a[li]>>loc[f][j]&1)h|=1ull<<pos;pos++;}}
if((f/2)!=(g/2)){
 for(int i:share[f][g]){int li=loc[f][i];auto m=r.a[li];int d=0,c=0;for(W w=m;w;w&=w-1){int v=idx[f][bit(w)];if(v>=28)d++;else if(sg[v]==-sg[i]&&(wr[v]^wr[i])==(1<<(g/2)))c++;}
 // Symmetric normalization: use (d_f+k_i, c_g) from face f and (c_f, d_g+k_i) from face g, ordered by actual split id.
 if(c<k[i]||d+k[i]>2)return {0,0}; // any Hamming-one opposite cell has <=2 sites.
 int L=(f<g?d+k[i]:c),R=(f<g?c:d+k[i]);h|=(M)(L+3*R)<<pos;pos+=4;
 }}
 return {h,1};}
void run(int ep,int en){epos=ep;eneg=en;fill(k,k+40,0);for(int p:{ep,en})if(p>=0){k[p/28]=k[p%28]=1;}
 for(int f=0;f<6;f++)for(auto&r:ds[f]){r.live=true;if((ep<0&&r.e>8)||(ep>=0&&r.e<2))r.live=false;}// rank: total8/10; with total10 and others<=4 each every component>=2.
 for(int f=0;f<6;f++)for(int g=f+1;g<6;g++){map<M,int>m;int nx=0;for(auto&r:ds[f])if(r.live){auto [h,ok]=key(f,g,r);if(!ok){r.live=false;continue;}auto t=m.emplace(h,nx);if(t.second)nx++;r.key[g]=t.first->second;}
 for(auto&r:ds[g])if(r.live){auto[h,ok]=key(g,f,r);if(!ok||!m.count(h)){r.live=false;continue;}r.key[f]=m[h];}}
 for(int it=0;it<25;it++){int cnt=0;for(int f=0;f<6;f++)for(int g=0;g<6;g++)if(f!=g){set<int>s;for(auto&r:ds[g])if(r.live)s.insert(r.key[f]);for(auto&r:ds[f])if(r.live&&!s.count(r.key[g])){r.live=0;cnt++;}}if(!cnt)break;}
 cout<<ep<<" "<<en;for(int i=0;i<6;i++){int c=0;for(auto&r:ds[i])c+=r.live;cout<<" "<<c;}cout<<endl;}
int main(int argc,char** argv){init();for(int f=0;f<6;f++){string file="face"+to_string(f)+".bin";ifstream s(file,ios::binary);s.read((char*)idx[f],72);int n;s.read((char*)&n,4);ds[f].resize(n);fill(loc[f],loc[f]+40,-1);for(int i=0;i<18;i++)loc[f][idx[f][i]]=i;for(auto&r:ds[f]){s.read((char*)r.a.data(),72);int sum=0;for(int i=14;i<18;i++)sum+=pc(r.a[i]>>14);r.e=sum/2;}}
 for(int f=0;f<6;f++)for(int g=0;g<6;g++)for(int v=0;v<40;v++)if(loc[f][v]>=0&&loc[g][v]>=0)share[f][g].push_back(v);
 if(argc==3)run(atoi(argv[1]),atoi(argv[2]));else{run(-1,-1);for(int a=0;a<4;a++)for(int b=0;b<4;b++){auto first=[](int x,int t){for(int i=0;i<28;i++)if(wr[i]==x&&sg[i]==t)return i;abort();};run(first(a,1)*28+first(7-a,1),first(b,-1)*28+first(7-b,-1));}}}
