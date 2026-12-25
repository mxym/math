#include <bits/stdc++.h>
using namespace std;static_assert(sizeof(unsigned long)>=8);using M=uint64_t;int pc(M v){return __builtin_popcountll(v);}M bit(int i){return 1UL<<i;}
struct C{
 M E[35],hp[2]{};vector<M> f;vector<int> h;int opt,n;vector<vector<uint8_t>> conflict,mate;long nodes=0,cover=0,match=0,surv=0;int lastPrime=0;
 int rt(vector<int>set,int pa[],int mod){int row[35],col[35];iota(row,row+35,0);
   int A[35][35];for(int i=0;i<35;i++)for(int j=0;j<35;j++){int n=0,e=0;for(int k=0;k<14;k++)if(f[set[k]]>>i&1){n+=f[set[k]]>>j&1;e+=f[set[pa[k]]]>>j&1;}
    int v=24*(i==j)+2-8*int(E[i]>>j&1)-3*n-e;A[i][j]=(v+10*mod)%mod;}
   int r=0;for(int j=0;j<35;j++){int i=r;while(i<35&&!A[i][j])i++;if(i==35)continue;col[r]=j;swap(row[i],row[r]);for(int k=j;k<35;k++)swap(A[i][k],A[r][k]);int iv=1;while(iv*A[r][j]%mod!=1)iv++;
   for(i=r+1;i<35;i++)if(A[i][j]){int s=A[i][j]*iv%mod;for(int k=j;k<35;k++)A[i][k]=(A[i][k]+mod*mod-s*A[r][k])%mod;}if(++r>30){cout<<"MINOR "<<mod;for(auto v:E)cout<<' '<<v;for(int i=0;i<14;i++)cout<<' '<<f[set[i]];for(int i=0;i<14;i++)cout<<' '<<pa[i];for(int i=0;i<31;i++)cout<<' '<<row[i];for(int i=0;i<31;i++)cout<<' '<<col[i];cout<<'\n';return r;}}return r;
 }
 bool matchrec(int rem,const vector<int>&S,int pa[]){
  if(!rem){match++;if(rt(S,pa,5)>30||rt(S,pa,11)>30)return false;surv++;return true;}int i0=-1,B=15,opts=0;for(int i=0;i<14;i++)if(rem>>i&1){int m=0;for(int j=0;j<14;j++)if(i!=j&&(rem>>j&1)&&mate[S[i]][S[j]])m|=1<<j;if(pc(m)<B){B=pc(m);opts=m;i0=i;}}if(!B)return false;
  while(opts){int j=__builtin_ctz(opts);opts&=opts-1;pa[i0]=j;pa[j]=i0;if(matchrec(rem^(1<<i0)^(1<<j),S,pa))return true;}return false;
 }
 bool dfs(vector<int>R,vector<int>S,array<int,38>D){nodes++;int branch=-1;
  while(1){int ct[38]{};vector<uint8_t>need(n),ban(n);
   for(int i:R){ct[0]++;ct[1+h[i]]++;for(M v=f[i];v;v&=v-1)ct[3+__builtin_ctzll(v)]++;}
   for(int j=0;j<38;j++)if(D[j]<0||D[j]>ct[j])return false;
   if(R.empty()){if(S.size()!=14)return false;cover++;int pa[14]={};return matchrec((1<<14)-1,S,pa);}
   int slack=999;branch=-1;M on=0,off=0;for(int j=0;j<38;j++){if(D[j]&&D[j]==ct[j])on|=bit(j);if(!D[j])off|=bit(j);}
   for(int i:R){M x=(f[i]<<3)|1|bit(1+h[i]);need[i]=bool(x&on);ban[i]=bool(x&off);}
   for(int i:S){int m=0,last=-1;for(int j:S)m+=mate[i][j];for(int j:R)if(!ban[j]&&mate[i][j]){m++;last=j;if(m>=2)break;}if(!m)return false;if(m==1&&last>=0)need[last]=1;}
   for(int i:R)if(!ban[i]){bool ok=false;for(int j:S)if(mate[i][j]){ok=true;break;}if(!ok)for(int j:R)if(!ban[j]&&mate[i][j]){ok=true;break;}if(!ok)ban[i]=1;}
   bool changed=false;for(int i:R)if(need[i]){if(ban[i])return false;for(int j:R)if(conflict[i][j])ban[j]=1;}
   vector<int>N;for(int i:R){if(need[i]){if(ban[i])return false;D[0]--;D[1+h[i]]--;for(M v=f[i];v;v&=v-1)D[3+__builtin_ctzll(v)]--;S.push_back(i);changed=true;}else if(ban[i])changed=true;else N.push_back(i);}
   if(changed){R=move(N);continue;}int target=-1;for(int j=0;j<38;j++)if(D[j]&&ct[j]-D[j]<slack){slack=ct[j]-D[j];target=j;}
   for(int i:R)if(((f[i]<<3)|1|bit(1+h[i]))>>target&1){branch=i;break;}break;
  }
  if(branch<0)abort();R.erase(find(R.begin(),R.end(),branch));vector<int>N;for(int j:R)if(!conflict[j][branch])N.push_back(j);auto D0=D;S.push_back(branch);D[0]--;D[1+h[branch]]--;for(M v=f[branch];v;v&=v-1)D[3+__builtin_ctzll(v)]--;if(dfs(move(N),S,D))return true;S.pop_back();return dfs(move(R),move(S),D0);
 }
 bool go(){n=f.size();for(int i=0;i<35;i++){M Q=7|(255UL<<9),P=7|(255UL<<22),B=504;int q=int(Q>>i&1)-(i>=3&&i<9||i>=17&&i<22),w=int(P>>i&1)-(i>=3&&i<9||i>=30&&i<35),g=4*q+5*w+3*int(B>>i&1)-3*int(Q>>i&1)-3*int(P>>i&1)-pc(B&E[i])+pc(P&E[i])+pc(Q&E[i])-2;if(g==1)hp[0]|=bit(i);if(g+q-w==1)hp[1]|=bit(i);}
 conflict.assign(n,vector<uint8_t>(n));mate.assign(n,vector<uint8_t>(n));vector<M>saturated(n);
 for(int i=0;i<n;i++)for(int j=0;j<35;j++)if(pc(E[j]&f[i])+int(f[i]>>j&1)>=2)saturated[i]|=bit(j);
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){M c=f[i]&f[j],u=f[i]|f[j];conflict[i][j]=conflict[j][i]=pc(c)>1;bool good=!c&&!(saturated[i]&f[j])&&!(saturated[j]&f[i]);
 if(h[i]&&h[j]&&((u&(hp[0]|hp[1]))||!(u&bit(21))||!(u&bit(34))))good=false;mate[i][j]=mate[j][i]=good;}
 vector<int>R;for(int i=0;i<n;i++){if(h[i]&&((opt&&pc(f[i]&(bit(21)|bit(34)))!=1)||pc(f[i]&hp[0])>1||pc(f[i]&hp[1])>1))continue;R.push_back(i);}
 array<int,38>D;D.fill(2);D[0]=14;D[1]=10;D[2]=4;return dfs(move(R),{},D);}
};
int main(int ac,char**av){ifstream mf(av[1]),lf(av[2]);int opt=atoi(av[3]);string m,l;long N=0,within=0,survive=0,nodes=0,cover=0,match=0;
 while(getline(mf,m)){if(!getline(lf,l))return 2;stringstream q(m),r(l);string w;q>>w;int t;for(int i=0;i<6;i++)q>>t;C c;c.opt=opt;for(auto&v:c.E)q>>v;int id,n,z,p,mi,y,v;r>>id>>n>>z>>p>>mi>>y>>v;if(id!=N++)return 3;if(mi<2||z<10||p<4||y<2||v<2)continue;
 M u;while(r>>u){c.f.push_back(u>>1);c.h.push_back(u&1);}within++;if(c.go()){cout<<m<<endl;survive++;}nodes+=c.nodes;cover+=c.cover;match+=c.match;
 }cerr<<"complete board count "<<N<<" with elementary supply "<<within<<" search nodes "<<nodes<<" covers before pairing "<<cover<<" matched "<<match<<" not excluded "<<survive<<endl;}
