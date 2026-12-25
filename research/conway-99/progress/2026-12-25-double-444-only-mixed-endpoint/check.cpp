#include <iostream>
#include <algorithm>
#include <array>
#include <vector>
#include <cstring>
using namespace std;using U=unsigned long long;using B=array<U,60>;int pc(U x){return __builtin_popcountll(x);}
U b(int i){return U(1)<<i;}
vector<array<int,16>> decks;int f[2][60],g[60],lab[2][16],ms[2]={195,60};U G,P,T[2],fs[2],fp[2],must8;B core;int si,fi;
bool good(const B&a){
 for(int i=0;i<60;i++){
 if(pc(a[i])>14||pc(a[i]&G)>8)return false;
 if(g[i]&&pc(a[i]&G&(g[i]>0?P:~P))>2)return false;
 if(g[i]&&pc(a[i]&G&(g[i]>0?~P:P))>6)return false;
 for(int t=0;t<2;t++){
 if(pc(a[i]&G)+2*pc(a[i]&T[t])>8+12*int(i<8&&(ms[t]>>i&1)))return false;
 if((must8&b(i)) && (a[i]&T[t]))return false;
 }
 for(int j=0;j<i;j++)if(pc(a[i]&a[j])>2-int(a[i]>>j&1))return false;
 }return true;
}
long long stages[5]{};int shared[2];void lift(B a,int s){
 if(s==2){stages[4]++;if(fi==20){for(auto u:a) cerr<<u<<" ";cerr<<"\n";}return;}
 int x=shared[s];int cnt=pc(a[x]&G);if(cnt<7||cnt>8)return;
 U cand=cnt==8?1:((G&~(fs[0]|fs[1])) & (g[x]>0?~P:P));
 for(U c=cand;c;c&=c-1){int v=__builtin_ctzll(c);B aa=a;
 if(cnt<8){aa[x]|=b(v);aa[v]|=b(x);}
 if(!good(aa))continue;
 bool ok=true;for(int h=0;h<8;h++)if(pc(aa[h]&aa[x])!=2-int(aa[x]>>h&1))ok=false;
 if(ok)lift(aa,s+1);
 }
}
int main(){
 int n;cin>>n;decks.resize(n);for(auto&w:decks)for(auto&x:w)cin>>x;
 core={};int t=8;for(int i=0;i<8;i++){core[i]|=b(i^4);for(int j=i+1;j<8;j++){
 for(int k=0;k<1+(j!=i+4);k++,t++){core[t]=b(i)|b(j);core[i]|=b(t);core[j]|=b(t);}
 }}
 for(int h=0;cin>>g[0];h++){
 fi=h;for(int i=1;i<60;i++)cin>>g[i];for(auto &v:f)for(int&x:v)cin>>x;
 for(auto &l:lab)for(int&x:l)cin>>x;
 T[0]=T[1]=G=P=must8=0;fp[0]=fp[1]=fs[0]=fs[1]=0;
 for(int v=0;v<60;v++){if(g[v])G|=b(v);if(g[v]>0)P|=b(v);
 for(int i=0;i<2;i++){if(f[i][v])fs[i]|=b(v);if(f[i][v]>0)fp[i]|=b(v);
 if(v>=8&&pc(core[v]&ms[i])==2)T[i]|=b(v);}
 if(f[0][v]&&f[1][v])must8|=b(v);
 }
 vector<pair<int,B>> L[2];
 for(int j=0;j<2;j++)for(int id=0;id<n;id++){B a=core;
 for(int i=0;i<16;i++)for(int k=0;k<16;k++)if(decks[id][i]>>k&1)a[lab[j][i]]|=b(lab[j][k]);
 if(good(a))L[j].push_back({id,a});}
 int nfull=0;fill(stages,stages+5,0);shared[0]=__builtin_ctzll(must8);shared[1]=__builtin_ctzll(must8&(must8-1));for(auto&x:L[0])for(auto&y:L[1]){
 B a;bool ok=true;
 for(int v=0;v<60;v++){if((must8&b(v))&&((x.second[v]^y.second[v])&must8))ok=false;
 a[v]=x.second[v]|y.second[v];}if(!ok||!good(a))continue;nfull++;stages[pc(a[shared[0]]&must8)]++;lift(a,0);}
 cout<<h<<' '<<L[0].size()<<' '<<L[1].size()<<' '<<nfull<<" "<<stages[0]<<" "<<stages[1]<<" "<<stages[4]<<endl;
 }
}
