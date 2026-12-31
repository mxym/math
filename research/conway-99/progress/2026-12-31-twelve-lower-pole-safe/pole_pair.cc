// All charge-two, norm-22 fields are admissible.
#include<bits/stdc++.h>
using namespace std;
bool deny(int q,int n){q=abs(q);return n<11*q||(q==0&&(n>0&&n<14||n==16||n==24||n==26))||(q==1&&n<=21)||(q==2&&(n==24||n==28||n==30));}
int main(){int n,K;while(cin>>n>>K){vector<int>axes={0,1,2,3},qq(K);for(int h=8;h<K;h++)axes.push_back(h);int A=axes.size();for(int k=0;k<K;k++)qq[k]=1+(k>=4&&k<8);
 int G[12][12]{},S[150][12]{},N[150],P[8],at[150];fill(at,at+150,-1);for(int i=0;i<K;i++)for(int j=0;j<K;j++)cin>>G[i][j];for(int i=0;i<n;i++){cin>>N[i];for(int j=0;j<K;j++)cin>>S[i][j];for(int j=0;j<A;j++)if(S[i][axes[j]]==3){P[j]=i;at[i]=j;assert(N[i]==1);}}
struct F{int q,n;vector<int>z;};vector<F>forms;int rc=1;for(int i=0;i<K;i++)rc*=3;bool done=false;
for(int ct=0;ct<rc;ct++){int v[12]={},q=0,g=0,nleaf=0,r=ct;for(int k=0;k<K;k++){v[k]=r%3-1;r/=3;q+=qq[k]*v[k];if(k>=8)nleaf+=abs(v[k]);}if(q<0||nleaf>2)continue;for(int k=0;k<K;k++)for(int l=0;l<K;l++)g+=v[k]*v[l]*G[k][l];if(deny(q,g)){done=true;break;}
 if(g>75&&(g>100||g-11*q>12))continue;
 F f{q,g,vector<int>(n)};for(int i=0;i<n;i++)f.z[i]=inner_product(v,v+K,S[i],0);for(int i=0;i<n&&!done;i++)for(int s:{-1,1}){int nn=g+23+2*s*(7*f.z[i]+2*q),q2=q+s;
 if(deny(q2,nn)){done=true;break;}int mm=11*q2,rr=nn;auto take=[&](int k){mm+=k;rr-=k*k;};for(int j=0;j<A;j++)take(f.z[P[j]]+s*S[i][axes[j]]);if(at[i]<0)take(f.z[i]+3*s);if(rr<abs(mm)){done=true;break;}}
 if(done)break;forms.push_back(f);}
 if(done){cout<<"FIELD\n";continue;}
 sort(forms.begin(),forms.end(),[](auto&a,auto&b){return a.n<b.n;});int E[150][150]{};for(int i=0;i<n;i++)for(int j=0;j<=i;j++){E[i][j]=3;if(i==j&&N[i]<2)continue;for(int h=0;h<A;h++)for(int e=0;e<2;e++)if((i==P[h]&&S[j][axes[h]]!=-e)||(j==P[h]&&S[i][axes[h]]!=-e))E[i][j]&=~(1<<e);}
 for(auto&f:forms){for(int i=0;i<n&&!done;i++)for(int j=0;j<=i&&!done;j++)if(i!=j||N[i]>=2){
 for(int e=0;e<2;e++)if(E[i][j]>>e&1){bool ok=true;for(int a:{-1,1})for(int b:{-1,1})if(ok){int nn=f.n+46+2*a*b*(2-7*e)+14*(a*f.z[i]+b*f.z[j])+4*f.q*(a+b),q=f.q+a+b;if(deny(q,nn)){ok=false;continue;}int mm=11*q,rr=nn;auto take=[&](int t){mm+=t;rr-=t*t;};for(int k=0;k<A;k++)take(f.z[P[k]]+a*S[i][axes[k]]+b*S[j][axes[k]]);
 if(at[i]<0)take(f.z[i]+3*a-e*b);if(at[j]<0)take(f.z[j]+3*b-e*a);ok=rr>=abs(mm);}if(!ok)E[i][j]&=~(1<<e);}
 if(!E[i][j])done=true;}
 if(done)break;}
 if(done){cout<<"PAIR\n";continue;}for(int i=0;i<n;i++)for(int j=0;j<=i;j++)cout<<E[i][j];cout<<"\n";}}
