#include <bits/stdc++.h>
using namespace std;using U=uint64_t;int pc(U v){return __builtin_popcountll(v);}U bt(int i){return 1ull<<i;}using X=array<U,46>;using Sh=array<int,18>;
int w[46][14],o[2][18];U W[14][2],rr[2];vector<Sh> boards;long long cnt[5];bool vet(const X&A){
 for(int i=0;i<46;i++)for(int j=0;j<i;j++)if(pc(A[i]&A[j])>2-((A[i]>>j)&1))return 0;
 for(int r=0;r<14;r++){int tr=0;for(int i=0;i<46;i++){int a=pc(A[i]&W[r][0]),b=pc(A[i]&W[r][1]),s=w[i][r];if(s>0&&(a||b>4)||s<0&&(b||a>4)||!s&&max(a,b)>(r<6?2:3))return 0;if(!s&&max(a,b)==3)tr++;}if(r>=6&&tr>1)return 0;}return 1;
}
int main(){ifstream f("tri024boards.dat");int n;f>>n;boards.resize(n);for(auto&B:boards)for(int&v:B)f>>v;int e;while(cin>>e){cnt[0]++;for(int k=0;k<2;k++){rr[k]=0;for(int&v:o[k]){cin>>v;rr[k]|=bt(v);}}memset(W,0,sizeof W);for(int v=0;v<46;v++)for(int k=0;k<14;k++){int&t=w[v][k];cin>>t;if(t)W[k][t<0]|=bt(v);}
 X A={},bad={};while(e--){int i,j;cin>>i>>j;A[i]|=bt(j);A[j]|=bt(i);}
 for(int i=0;i<46;i++)for(int k=0;k<14;k++)if(w[i][k])bad[i]|=W[k][w[i][k]<0];bool ok=1;for(int i=0;i<46;i++)if(A[i]&bad[i])ok=0;if(!ok||!vet(A))continue;cnt[1]++;
 vector<X> cs[2];for(int L=0;L<2;L++){
  int want[18]={},forb[18]={};for(int i=0;i<18;i++)for(int j=0;j<18;j++){if((A[o[L][i]]>>o[L][j])&1)want[i]|=1<<j;if((bad[o[L][i]]>>o[L][j])&1)forb[i]|=1<<j;}
  for(auto&B:boards){bool b=0;for(int i=0;i<18;i++)if((B[i]&forb[i])||(want[i]&~B[i])){b=1;break;}if(b)continue;X M=A;for(int i=0;i<18;i++)for(int m=B[i];m;m&=m-1)M[o[L][i]]|=bt(o[L][__builtin_ctz(m)]);if(vet(M))cs[L].push_back(M);}
 }
 if(cs[0].empty()||cs[1].empty())continue;cnt[2]++;bool pass=0;for(auto&b:cs[0])for(auto&c:cs[1]){X g=A;bool no=0;for(int i=0;i<46;i++){if((rr[0]>>i&1)&&(rr[1]>>i&1)&&((b[i]^c[i])&rr[0]&rr[1])){no=1;break;}g[i]|=b[i]|c[i];}if(no||!vet(g))continue;pass=1;cnt[4]++;}if(pass)cnt[3]++;
 }for(auto a:cnt)cout<<a<<" ";cout<<endl;}
