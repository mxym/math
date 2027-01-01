#include<bits/stdc++.h>
using namespace std;using U=uint32_t;const U all=(1u<<26)-1,ox=((1u<<10)-1)<<6,oy=((1u<<10)-1)<<16;int pc(U a){return __builtin_popcount(a);}U bit(int i){return 1u<<i;}int F[26],G[26],A[2][26];U K[26],E[26],pm[2],nm[2],splus[2],sminus[2],fr;vector<U> opts[10];long long tt=0,sol=0;int cap=1000000,orb;map<int,long long> cnt;
bool node(int i,U lo,U hi){if(pc(lo)>14)return false;
 for(int a=0;a<2;a++){
  int d=A[a][i],pa=pc(lo&pm[a]),px=pc(hi&pm[a]),na=pc(lo&nm[a]),nx=pc(hi&nm[a]);
  if(d==1){int j=(i<2);if(pa>j||px<j||na>j+6)return false;}
  else if(d==-1){if(pa>3||px<2||na>1||max(pa,na+2)>px)return false;}
  else{if(pa>3||px<max(0,na-2))return false;}
  // field G or F is entirely in K, so the height bounds on its exterior are two-sided.
  int v=a?G[i]:F[i];int h1=pc(lo&splus[a]),h2=pc(lo&sminus[a]);
  if(!v&&(max(h1,h2)>min({2,pc(hi&splus[a]),pc(hi&sminus[a])})))return false;
 }
 return true;}
bool paircheck(int i,U row,U *adj,int s=0){for(int j=0;j<26;j++)if(i!=j&&(row&adj[j])&&pc(row&adj[j])>2-!!(row&bit(j)))return false;return true;}
void dfs(U pending){
 if(++tt>cap)return;
 if(!pending){sol++;cout<<"CORE "<<orb<<" "<<sol;for(auto x:E)cout<<" "<<x;cout<<endl;int x=0;for(int i=0;i<26;i++)if((fr&bit(i))&&((pm[0]>>i)&1))x+=pc(E[i]&pm[1]&fr);cnt[x]++;
 return;}
 int best=-1;vector<U>b;
 for(int j=0;j<10;j++)if(pending&bit(j)){int i=6+j;vector<U> vv;
  for(U m:opts[j]){
   U row=K[i]|m;if(!paircheck(i,row,E))continue;bool ok=true;
   for(int k=16;k<26;k++){U lo=E[k]|((m&bit(k))?bit(i):0);U hi=lo|(((pending^bit(j))<<6));if(!node(k,lo,hi)){ok=false;break;}
    for(int l=16;l<k;l++)if((m&bit(k))&&(m&bit(l))&&pc(E[k]&E[l])>=2-!!(K[k]&bit(l))){ok=false;break;}if(!ok)break;}
   if(ok)vv.push_back(m);
  }
  if(vv.empty())return;if(best<0||vv.size()<b.size())best=j,b=move(vv);
 }
 int i=6+best;
 for(U m:b){E[i]=K[i]|m;for(U s=m;s;s&=s-1)E[__builtin_ctz(s)]|=bit(i);dfs(pending^bit(best));for(U s=m;s;s&=s-1)E[__builtin_ctz(s)]^=bit(i);E[i]=K[i];if(tt>cap)return;}
}
int main(int argc,char**argv){int lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):144;if(argc>3)cap=atoi(argv[3]);string st;
 while(cin>>st){for(auto&k:K)cin>>k;for(auto&k:F)cin>>k;for(auto&k:G)cin>>k;int x;fr=0;for(int k=0;k<8;k++){cin>>x;fr|=bit(x);}if(orb<lo||orb>=hi){orb++;continue;}tt=sol=0;cnt.clear();copy_n(K,26,E);
 for(int a=0;a<2;a++){splus[a]=sminus[a]=pm[a]=nm[a]=0;for(int i=0;i<26;i++){int v=a?G[i]:F[i];if(v>0)splus[a]|=bit(i);if(v<0)sminus[a]|=bit(i);int w=(i==a?3:0)-int(!!(K[a]&bit(i)))+(a?1:-1)*(F[i]+G[i]);A[a][i]=w;if(w==1)pm[a]|=bit(i);else if(w==-1)nm[a]|=bit(i);else if(w!=0)abort();}if(pc(pm[a])!=6)abort();}
 for(int j=0;j<10;j++){int i=j+6;opts[j].clear();for(int s=0;s<1024;s++){U m=s<<16,lo0=K[i]|m;if(node(i,lo0,lo0)&&paircheck(i,lo0,K))opts[j].push_back(m);}}
 dfs(1023);cout<<orb<<" nodes "<<tt<<" charts "<<sol<<" cap "<<(tt>cap)<<" hist";for(auto [e,n]:cnt)cout<<" "<<e<<":"<<n;cout<<endl;orb++;}
}
