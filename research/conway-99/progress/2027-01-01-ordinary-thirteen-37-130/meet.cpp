#include <bits/stdc++.h>
using namespace std;using W=uint64_t;
struct tip{int a,b,c,g,h[5];};
const int w[]={0,6,12,20,26,32,40};const int wd[]={6,6,8,6,6,8,4};int lim[7];int read(W x,int k){return(x>>w[k])&((1ULL<<wd[k])-1);}bool check(W x){for(int j=0;j<7;j++)if(read(x,j)>lim[j])return false;return true;}
W enc(tip t){W h=0;for(int j=0;j<5;j++)h|=(W)t.h[j]<<w[j];return h|((W)t.b<<w[5])|((W)(!t.b)<<w[6]);}
int main(){int nq,np,H[5];cin>>nq>>np;for(int&j:H)cin>>j;vector<tip>Q(nq),P(np);for(auto V:{&Q,&P})for(auto &x:*V){cin>>x.a>>x.b>>x.c>>x.g;for(int&j:x.h)cin>>j;}
 for(int j=0;j<5;j++)lim[j]=2*H[j];lim[5]=46;lim[6]=1;set<W>A;for(auto t:P)for(auto u:P)if(t.a+u.a<=18&&check(enc(t)+enc(u)))A.insert(enc(t)+enc(u));unordered_set<W>B,C;
 for(auto x:A)for(auto y:A)if(y>=x&&check(x+y))B.insert(x+y);
 for(auto x:A)for(auto y:B)if(check(x+y))C.insert(x+y);
 vector<int>live;for(int k=0;k<nq;k++){auto q=Q[k];bool yes=false;for(int z=0;z<=1;z++){W tg=(W)(46-q.b)<<w[5]|(W)z<<w[6];for(int j=0;j<5;j++)tg|=(W)(2*H[j]-q.h[j])<<w[j];for(W x:C)if(([&](){for(int j=0;j<7;j++)if(read(x,j)>read(tg,j))return false;return true;})()&&C.count(tg-x)){yes=1;break;}if(yes)break;}if(yes)live.push_back(k);}
 cout<<nq<<" "<<np<<" "<<A.size()<<" "<<B.size()<<" "<<C.size()<<" live "<<live.size()<<":";for(int x:live)cout<<" "<<x;cout<<"\n";
}
