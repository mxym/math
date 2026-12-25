#include<bits/stdc++.h>
using namespace std;int ns[9]={4,5,7,7,6,6,1,14,49},ca[7]={0,0,4,5,11,11,1};int G[7][7],F[7][9],z[12],wp[7],wk;string why;int low[5]={0,23,28,33,46};int m2(int n,int s){int q=s/n,r=s%n;if(r<0){r+=n;q--;}return (n-r)*q*q+r*(q+1)*(q+1);}int fold(int a){return (a+256)/9-28;} // 256=28*9+4
bool no(int a,int n){int k=fold(a);n+=99*k*k-22*a*k;a=abs(a-9*k);return n<low[a]||a==0&&(n>0&&n<22||n==24)||a==1&&(n==25||n==27)||a==3&&(n==35||n==37);}
bool check(){int ns0=0;array<int,9>unique{};bool have=false;for(int A=-2;A<=2;A++)for(int B=-2;B<=2;B++)for(int P=-1;P<=1;P++)for(int Q=-1;Q<=1;Q++)for(int x0=-2;x0<=2;x0++){
 int w[]={0,0,A,B,P,Q,x0};bool sign=false;for(int i=2;i<7;i++)if(w[i]){sign=w[i]>0;break;}if(!sign)continue;
 int a=0,n0=0,gq=0,gw=0;for(int i=2;i<7;i++){a+=w[i]*ca[i];gq+=w[i]*G[i][0];gw+=w[i]*G[i][1];for(int j=2;j<7;j++)n0+=w[i]*w[j]*G[i][j];}
 int k=fold(a);n0+=-22*k*a+99*k*k;a-=9*k;int sg=a<0?-1:1,aa=abs(a);int base[9];for(int j=0;j<9;j++){base[j]=k*ns[j];for(int i=2;i<7;i++)base[j]+=w[i]*F[i][j];}
 for(int q=-8;q<=8;q++)for(int r=-8;r<=8;r++){int n=n0+22*(q*q+r*r)+18*q*r+2*(q*gq+r*gw);if(n>70)continue;
 int f[9];bool bad=no(aa,n);why="shell";int l=0,tot=0;for(int i=0;i<9;i++){f[i]=sg*(base[i]+q*F[0][i]+r*F[1][i]);l+=m2(ns[i],f[i]);tot+=f[i];}assert(tot==-11*aa);
 if(!bad&&l>n){bad=true;why="energy";}
 if(!bad){int s=f[6];if(no(aa+1,n+23+2*(7*s+2*aa))||no(aa-1,n+23-2*(7*s+2*aa))){bad=true;why="center-shift";}}
 if(!bad){int Jlo=-10,Jhi=10;while(Jhi>0&&no(aa-1,n+23-2*(7*Jhi+2*aa)))Jhi--;while(Jlo<0&&no(aa+1,n+23+2*(7*Jlo+2*aa)))Jlo++;for(int i=0;i<9;i++)if(f[i]>ns[i]*Jhi||f[i]<ns[i]*Jlo){bad=true;why="coordinate";}}
 if(!bad&&aa==1&&n==23){int s=0;for(int i=0;i<9;i++)s+=(f[i]>0);if(s>=2||f[6]==1){array<int,9>arr;copy(f,f+9,arr.begin());if(have&&arr!=unique){bad=true;why="2-extra";}else{have=true;unique=arr;}}}
 if(bad){w[0]=q;w[1]=r;copy(w,w+7,wp);wk=k;return false;}
 }}return true;}
int main(){int N;cin>>N;map<string,int>hist;map<vector<int>,int>words;long ok=0;for(int t=0;t<N;t++){for(int&v:z)cin>>v;for(auto&r:G)for(int&v:r)cin>>v;for(auto&r:F)for(int&v:r)cin>>v;if(check()){ok++;for(int v:z)cout<<v<<' ';cout<<'\n';}else{hist[why]++;words[vector<int>(wp,wp+7)]++;}}cerr<<"pass "<<ok<<" / "<<N<<endl;for(auto [s,n]:hist)cerr<<s<<" "<<n<<endl;for(auto[w,n]:words){for(int v:w)cerr<<v<<" ";cerr<<n<<endl;}}
