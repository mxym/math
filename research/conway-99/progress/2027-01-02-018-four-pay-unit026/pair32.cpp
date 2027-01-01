#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;int pc(U x){return __builtin_popcountll(x);} U b(int x){return U(1)<<x;}
struct Ch{int id;array<int,8> f;array<int,4>g;};U A[18];const U P=511,N=511*512,ALL=(1ULL<<18)-1;
struct St{U B[34]={},p[4],m[4],bound[4]={2,3,2,3};int n=0;vector<int>X[2];
 U height(U a,U x,int k){return ((p[k]|m[k])&x)?0:b(pc(p[k]&a));}
 bool row(U a,int x){
  for(int k=0;k<4;k++){int u=pc(a&p[k]),v=pc(a&m[k]),s=int((p[k]>>x)&1)-int((m[k]>>x)&1);if(v-u!=4*s)return false;if(s==1&&u||s==-1&&v||!s&&u>bound[k])return false;}return true;
 }
 bool eq(int x,U a,int y,U t){bool e=(a>>y)&1;if(e!=bool(t>>x&1)||pc(a&t)>2-e)return false;
  for(int k=0;k<4;k++){U lo=b(bound[k]);if((k%2||e)&&(height(a,b(x),k)&height(t,b(y),k)&lo))return false;}return true;}
 void add(int i,int j){B[i]|=b(j);B[j]|=b(i);}
 vector<U> opts[32];U fixed=0,sol[32]={};long long visits=0;
 bool rec(){
  visits++;U all=(1ULL<<32)-1;if(fixed==all)return true;
  int v=-1;vector<U>best;
  for(U u=all^fixed;u;u&=u-1){int x=__builtin_ctzll(u);vector<U> good;
   for(auto a:opts[x]){
    bool ok=true;for(U z=fixed;z;z&=z-1){int y=__builtin_ctzll(z);if(!eq(x,a,y,sol[y])){ok=false;break;}}
    if(ok){good.push_back(a);if(v>=0&&good.size()>=best.size())break;}
   }
   if(!good.size())return false;if(v<0||good.size()<best.size()){v=x;best=move(good);if(best.size()==1)break;}
  }
  fixed|=b(v);for(U a:best){sol[v]=a;if(rec())return true;}fixed^=b(v);return false;
 }
 bool local(){
  U ex=0;for(int i:{0,1})for(int v:X[i])ex|=b(v);fixed=((1ULL<<32)-1)^ex;
  for(U x=fixed;x;x&=x-1){int v=__builtin_ctzll(x);sol[v]=B[v];if(!row(B[v],v))return false;for(U z=x&(x-1);z;z&=z-1){int y=__builtin_ctzll(z);if(!eq(v,B[v],y,B[y]))return false;}}
  for(int i:{0,1})for(int v:X[i])for(int u=0;u<64;u++){U a=B[v];for(int j=0;j<6;j++)if(u>>j&1)a|=b(X[1-i][j]);if(!row(a,v))continue;
   bool ok=true;for(U z=fixed;z;z&=z-1){int y=__builtin_ctzll(z);if(!eq(v,a,y,sol[y])){ok=false;break;}}if(ok)opts[v].push_back(a);}
  return rec();
 }
};
long long gg=0,cl=0;
bool test(const Ch &x,const Ch &y,U h,U k){
 for(int s=0;s<4;s++)for(int t=4;t<8;t++)if(x.f[s]==y.f[t])for(int a=4;a<8;a++)if(x.g[s]>>(a-4)&1)for(int z=0;z<4;z++)if(y.g[z]>>(t-4)&1&&x.f[a]==y.f[z]){
  St st;int p[2][8],l=26;bool ok=true;
  for(int i=0;i<8;i++){p[0][i]=18+i;p[1][i]=i==t?18+s:(i==z?18+a:l++);}
  assert(l==32);for(int j=0;j<18;j++)st.B[j]=A[j];
  for(int o=0;o<2;o++){const auto &c=o==1?y:x;U H=o==1?k:h,pp=(H&P),mm=(H&N);
   for(int i=0;i<8;i++){int v=p[o][i];if(o==0?i!=s&&i!=a:i!=t&&i!=z)st.X[o].push_back(v);
    (i<4?pp:mm)|=b(v);for(int u=c.f[i];u;u&=u-1)st.add(v,__builtin_ctz(u));
    if(i<4)for(int j=0;j<4;j++)if(c.g[i]>>j&1)st.add(v,p[o][4+j]);}
   st.p[2*o]=pp;st.m[2*o]=mm;st.p[2*o+1]=(P^(H&P))|(mm&~ALL);st.m[2*o+1]=(N^(H&N))|(pp&~ALL);
  }
  for(int j=0;j<32&&ok;j++)for(int i=0;i<j;i++)if(pc(st.B[j]&st.B[i])>2-int(st.B[j]>>i&1)){ok=false;break;}
  if(ok){gg++;if(st.local()){cl++;return true;}}
 }
 return false;
}
int main(){int k,ii,jj,n[2];U h[2];while(cin>>k>>ii>>jj){
 for(U&a:A)cin>>a;vector<Ch>C[2];for(int j:{0,1}){cin>>h[j]>>n[j];C[j].resize(n[j]);for(auto&c:C[j]){cin>>c.id;for(int&f:c.f)cin>>f;for(int&g:c.g)cin>>g;}}
 gg=cl=0;for(auto&x:C[0])for(auto&y:C[1])if(test(x,y,h[0],h[1]))cout<<x.id<<" "<<y.id<<"\n";
 cerr<<k<<" "<<ii<<" "<<jj<<" "<<n[0]<<" "<<n[1]<<" "<<gg<<" "<<cl<<endl;cout<<"DONE\n";
}}
