#include<bits/stdc++.h>
using namespace std;
#ifndef PARTNERS
#define PARTNERS 7
#endif
constexpr int K=PARTNERS;static_assert(K==6||K==7||K==8);
using U=uint64_t;int pc(U v){return __builtin_popcountll(v);}int lo(U v){return __builtin_ctzll(v);}
struct Rec{int p,m;array<int8_t,64>a;};struct G{int p,m;vector<array<int8_t,64>> as;};
int D[16],H[8],cap[64],P,Q,mi[64],Y[K],X[K],pins,src;vector<G>M[8][8];G*chosen[K];int hp[8],sv[64],mn[K+1][64],mx[K+1][64];long long terms[5]{};
const array<int8_t,64>* picks[K]; void joins(int l){if(l==K){terms[4]++;cout<<"SOL";for(int j=0;j<K;j++){cout<<" "<<X[j]<<" "<<Y[j]+8<<" "<<chosen[j]->p<<" "<<chosen[j]->m;for(int z:*picks[j])cout<<" "<<z;}cout<<"\n";return;}for(auto&s:chosen[l]->as){bool ok=true;for(int j=0;j<64&&ok;j++)if(sv[j]+s[j]+mn[l+1][j]>0||sv[j]+s[j]+mx[l+1][j]<mi[j])ok=false;if(!ok)continue;picks[l]=&s;for(int j=0;j<64;j++)sv[j]+=s[j];joins(l+1);for(int j=0;j<64;j++)sv[j]-=s[j];}}
void enumg(int l){if(l==K){terms[1]++;for(int i=0;i<8;i++)if(hp[i]<(K==8?3:2)||hp[i]>3||(hp[i]==3&&(H[i]&pins)))return;int tt=accumulate(hp,hp+8,0); if(K==7 && (tt>21 || tt<20))return;terms[2]++;for(int k=K-1;k>=0;k--)for(int j=0;j<64;j++){int l=7,h=-7;for(auto&s:chosen[k]->as){l=min(l,int(s[j]));h=max(h,int(s[j]));}mn[k][j]=mn[k+1][j]+l;mx[k][j]=mx[k+1][j]+h;}for(int j=0;j<64;j++)if(mn[0][j]>0||mx[0][j]<mi[j])return;terms[3]++;joins(0);return;}
for(auto&u:M[X[l]][Y[l]]){chosen[l]=&u;for(int i=0;i<8;i++)hp[i]+=(u.m>>i&1)-(u.p>>i&1);enumg(l+1);for(int i=0;i<8;i++)hp[i]-=(u.m>>i&1)-(u.p>>i&1);}}
int main(){for(auto&z:D)cin>>z;for(auto&z:H)cin>>z;for(auto&z:cap)cin>>z;int n;cin>>n;map<pair<int,int>,set<array<int8_t,64>>> tmp[8][8];
for(int i=0;i<n;i++){int x,y,p,m,w;U a,b,c,d;cin>>x>>y>>p>>m>>w>>a>>b>>c>>d;array<int8_t,64>s;for(int j=0;j<64;j++)s[j]=int(a>>j&1)+int(b>>j&1)-int(c>>j&1)-int(d>>j&1);tmp[x][y-8][{p,m}].insert(s);}
for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(auto&[v,s]:tmp[i][j])M[i][j].push_back({v.first,v.second,{s.begin(),s.end()}});
for(P=0;P<256;P++)if(pc(P)==8-K)for(Q=0;Q<256;Q++)if(pc(Q)==8-K){bool ok=true;pins=P|(Q<<8);for(int i=0;i<8;i++)if(P>>i&1 && (D[i]&pins))ok=false;if(!ok)continue;int a=0,b=0;for(int i=0;i<8;i++){if(!(P>>i&1))X[a++]=i;if(!(Q>>i&1))Y[b++]=i;}for(int j=0;j<64;j++)mi[j]=((P>>(j/8)|Q>>(j%8))&1)?0:-cap[j];do{bool match=true;for(int i=0;i<K;i++)if(M[X[i]][Y[i]].empty())match=false;if(match){terms[0]++;enumg(0);}}while(next_permutation(Y,Y+K));}
for(auto n:terms)cout<<n<<" ";cout<<"\n";}
