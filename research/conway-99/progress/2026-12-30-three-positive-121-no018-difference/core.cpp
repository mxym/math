#include <bits/stdc++.h>
using namespace std;using M=uint32_t;int pc(M x){return __builtin_popcount(x);}int bit(int i){return 1<<i;}
int ad[22],P[2],mask[3],olo[3],ng[2],rr[2];int n1=0,n2=0,n3=0,n4=0,n5=0;unsigned long long stage[7]={};map<tuple<int,int,int>,int> counts;constexpr int U=511;
bool valid(int n){for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(pc(ad[i]&ad[j])>2-((ad[i]>>j)&1))return false;return true;}
int main(int argc,char**argv){
 vector<int>two,three;for(int m=0;m<=U;m++)if(pc(m)==2)two.push_back(m);else if(pc(m)==3)three.push_back(m);
 int row=0,r[9];
 while(cin>>r[0]){for(int i=1;i<9;i++)cin>>r[i];int co[9]={};for(int i=0;i<9;i++)for(int j=0;j<9;j++)if(r[i]&bit(j))co[j]|=bit(i);for(int i=0;i<9;i++){ad[i]=r[i]<<9;ad[9+i]=co[i];}vector<pair<int,int>> L[4];
 for(int h:{2,3}){auto&ls=(h==2?two:three);for(int a:ls)for(int b:ls){bool ok=true;
 for(int i=0;i<9;i++)if(a&bit(i)){int n=pc(r[i]&b);if(n>1||h==3&&n!=1)ok=false;
 for(int j=0;j<i;j++)if(a&bit(j)&&pc(r[i]&r[j])>=2)ok=false;}
 for(int i=0;i<9;i++)if(b&bit(i)){int n=pc(co[i]&a);if(n>1||h==3&&n!=1)ok=false;
 for(int j=0;j<i;j++)if(b&bit(j)&&pc(co[i]&co[j])>=2)ok=false;}
 if(ok)L[h].push_back({a,b});}}
 for(int a:two)for(int b:two){int ind=0;for(int i=0;i<9;i++)if(a&bit(i))ind|=(r[i]&b);if(ind)continue;stage[0]++;
 // Required O neighbor multiplicities at every unshared sign site; E_Y,F+ and E_Z,F- receive a single main endpoint each.
 for(int ai=0;ai<9;ai++)if(a&bit(ai))for(int bi=0;bi<9;bi++)if(b&bit(bi)){
 int tar[18]={},ones=0,twos=0;for(int i=0;i<9;i++){
 tar[i]=(a&bit(i))?(i==ai):2-pc(r[i]&b);tar[i+9]=(b&bit(i))?(i==bi):2-pc(co[i]&a);}
 for(int i=0;i<18;i++){if(tar[i]>0)ones|=bit(i);if(tar[i]==2)twos|=bit(i);}
 vector<int> V[4];for(int h:{2,3})for(auto[x,y]:L[h]){int m=x|(y<<9);if(!(m&~ones))V[h].push_back(m);}
 for(int t:V[3])for(int i=0;i<V[2].size();i++){int u=V[2][i];if((u&t)&~twos)continue;if(pc(u&t)>2)continue;
 int w=0;bool ok=true;for(int j=0;j<18;j++){int rem=tar[j]-((u>>j)&1)-((t>>j)&1);if(rem<0||rem>1)ok=false;if(rem==1)w|=bit(j);}if(!ok||w<=u||!binary_search(V[2].begin(),V[2].end(),w,[](int x,int y){return make_pair(x&511,x>>9)<make_pair(y&511,y>>9);}))continue;
 stage[1]++;int O[]={t,u,w};int root[]={-1,-1};for(int j=0;j<3;j++){if(O[j]&bit(ai))root[0]=j;if(O[j]&bit(9+bi))root[1]=j;ad[18+j]=O[j];}
 for(int j=0;j<18;j++){ad[j]&=(1<<18)-1;for(int g=0;g<3;g++)if(O[g]&bit(j))ad[j]|=bit(18+g);}
 if(!valid(21))continue;stage[2]++;
 int pos[2]={a|(7<<18),(b<<9)|(7<<18)},neg[2]={(U^b)<<9,U^a},roots[2]={bit(ai)|bit(18+root[0]),bit(9+bi)|bit(18+root[1])};
 // For each positive pair the known common neg/cap counts are upper-bounded by the true 121 types. All three shared positives are independent.
 for(int s=0;s<2;s++)for(int i=0;i<21;i++)if(pos[s]&bit(i))for(int j=0;j<i;j++)if(pos[s]&bit(j)){
 int E=(bit(i)|bit(j))&roots[s];int dn=pc(E)==1?2:1;int cm=ad[i]&ad[j];if(pc(cm&neg[s])>dn||pc(cm&~neg[s])>2-((ad[i]>>j)&1)-dn)ok=false;}
 if(!ok)continue;stage[3]++;
 // Remaining nine common negatives, each with two neighbors in each positive shore and zero other named neighbors (all other named sites negative in one parent).
 vector<int> types;for(int h=1;h<8;h++){int k=pc(h);if(k>2)continue;for(int ia=a;;ia=(ia-1)&a){if(pc(ia)==2-k)for(int ib=b;;ib=(ib-1)&b){if(pc(ib)==2-k)types.push_back((h<<18)|ia|(ib<<9));if(!ib)break;}if(!ia)break;}}
 types.push_back(a|(b<<9));int needp[2][21][21]{};int left[21]{};for(int s=0;s<2;s++)for(int i=0;i<21;i++)if(pos[s]&bit(i)){left[i]=6+!!(roots[s]&bit(i))-pc(ad[i]&neg[s]);for(int j=0;j<i;j++)if(pos[s]&bit(j)){int e=pc((bit(i)|bit(j))&roots[s]);int dn=e==1?2:1;needp[s][i][j]=dn-pc(ad[i]&ad[j]&neg[s]);}}
 // Common-positive pair requires same unfilled negative count from either parent.
 for(int i=18;i<21;i++)for(int j=18;j<i;j++)if(needp[0][i][j]!=needp[1][i][j])ok=false;
 if(!ok)continue;stage[4]++;
 vector<int> k2;for(int i=18;i<21;i++)for(int j=18;j<i;j++)for(int n=0;n<needp[0][i][j];n++)k2.push_back(bit(i)|bit(j));
 int h2=k2.size(),h0=h2-4,h1=9-h0-h2;if(h0<0||h0>1||h1<0)continue;stage[5]++;
 vector<int> v8;for(int m:types)if(pc(m& (7<<18))==1)v8.push_back(m);
 for(int n=0;n<h0;n++)k2.push_back(a|(b<<9));
 auto chk=[&](vector<int>const&v,bool full){for(int s=0;s<2;s++)for(int i=0;i<21;i++)if(pos[s]&bit(i)){
 int c=pc(ad[i]&neg[s]);for(int m:v)c+=(m>>i)&1;if(c>6+!!(roots[s]&bit(i))||(full&&c!=6+!!(roots[s]&bit(i))))return false;
 for(int j=0;j<i;j++)if(pos[s]&bit(j)){int n=0;for(int m:v)n+=((m>>i)&(m>>j)&1);if(n>needp[s][i][j]||full&&n!=needp[s][i][j])return false;}
 }for(int i=0;i<v.size();i++){for(int j=0;j<i;j++)if(pc(v[i]&v[j])>2)return false;
 for(int j=0;j<21;j++)if(pc(v[i]&ad[j])>2-((v[i]>>j)&1))return false;}
 for(int i=0;i<21;i++)for(int j=0;j<i;j++){int n=pc(ad[i]&ad[j]);for(int m:v)n+=((m>>i)&(m>>j)&1);if(n>2-((ad[i]>>j)&1))return false;}
 return true;};bool yes=false;long long nt=0;
 auto dfs=[&](auto&&self,int start,int k)->void{if(!chk(k2,k==0))return;if(!k){yes=true;nt++;cout<<row<<" "<<a<<" "<<b<<" "<<ai<<" "<<bi<<" "<<t<<" "<<u<<" "<<w;for(int v:k2)cout<<" "<<v;cout<<"\n";return;}for(int i=start;i<v8.size();i++){k2.push_back(v8[i]);self(self,i,k-1);k2.pop_back();}};dfs(dfs,0,h1);
 if(yes){stage[6]++;counts[{row,root[0],root[1]}]++;}
 }}}
 row++;}
 for(auto&[k,n]:counts){auto [r,i,j]=k;cerr<<"board "<<r<<" "<<i<<" "<<j<<" "<<n<<"\n";}cerr<<"rows "<<row;for(auto s:stage)cerr<<" "<<s;cerr<<endl;
}
