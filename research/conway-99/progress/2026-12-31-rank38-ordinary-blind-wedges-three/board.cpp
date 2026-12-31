#include<bits/stdc++.h>
using namespace std;using U=unsigned long long;
int pc(U x){return __builtin_popcountll(x);}using V=vector<int>;
template<class K>void each(U m,K f){while(m){int i=__builtin_ctzll(m);f(i);m&=m-1;}}
U nat[16],h[8],a[25],F[16],K[58],occ1,occ2;int loc[16],hs[16],sorder[16],hole[64][17],countsols=0,leaves=0;
bool early=1;int block[16][8];vector<pair<int,int>> op[16]; 
#include "rtchk.inc"
bool calc(int j){
 if(j==16){leaves++;if(!canonical41())return false;countsols++;int s=chk41();nsC[1-s]++;if(s==1){surv++;if(show)cout<<" live("<<countsols<<","<<nmol<<")";}return capN&&countsols>=capN;}
 int s=sorder[j],sh=s/8;auto &o=op[s];for(auto [y,id]:o){U uh=U(y)<<35;if(id>=64?occ2>>(id-64)&1:occ1>>id&1)continue;
 bool ok=1;each(y,[&](int z){if(block[sh][z])ok=0;});if(!ok)continue;
 U old=K[s];K[s]|=uh;each(y,[&](int z){K[35+z]|=1ull<<s;});int changed[7],n=1;changed[0]=s;each(y,[&](int z){changed[n++]=35+z;});
 for(int e=0;e<n&&ok;e++){int k=changed[e];for(int v=0;v<41;v++)if(v!=k&&pc(K[v]&K[k])>2-int(K[v]>>k&1)){ok=0;break;}}
 if(ok){each(y,[&](int z){block[sh][z]++;});U&occ=id>=64?occ2:occ1;occ^=1ull<<(id%64);
 if(calc(j+1))return true;
 occ^=1ull<<(id%64);each(y,[&](int z){block[sh][z]--;});}
 K[s]=old;each(y,[&](int z){K[35+z]&=~(1ull<<s);});
 }return false;
}
int solve(){
 countsols=leaves=surv=0;memset(nsC,0,sizeof nsC);
 U m=(1u<<19)-1,T=a[8];fill(K,K+41,0);fill(hs,hs+16,0);for(int i=0;i<16;i++)K[i]=nat[i];for(int i=0;i<25;i++)K[16+i]=a[i]<<16;
 for(int x=0;x<8;x++){K[16+x]|=h[x];each(h[x],[&](int f){K[f]|=1ull<<(16+x);hs[f]|=1<<x;});}
 for(int i=0;i<41;i++)for(int j=0;j<i;j++)if(pc(K[i]&K[j])>2-int(K[i]>>j&1))return -1;
 for(auto &v:op)v.clear();int id=0;each(T,[&](int i){each(T&~((2ull<<i)-1),[&](int j){if((a[i]>>j&1)||pc(a[i]&a[j])!=1)return;
 U both=1ull<<i|1ull<<j,xb=both&m,y=(both>>19)&63;
 for(int s=0;s<16;s++)if((hs[s]&T)==xb){bool ok=1;for(int z=0;z<6;z++)if(pc(K[s]&K[35+z])+pc((y<<35)&K[35+z])>2-int(y>>z&1))ok=0;if(ok)op[s].push_back({int(y),id});}ss84[id]=both;id++;});});assert(id==74);
 occ1=occ2=0;memset(block,0,sizeof block);iota(sorder,sorder+16,0);sort(sorder,sorder+16,[&](int x,int y){return op[x].size()<op[y].size();});
 countsols=0;leaves=0;surv=0;memset(nsC,0,sizeof nsC);calc(0);return countsols;
}
int main(int ac,char**av){ios::sync_with_stdio(0);if(ac>1)capN=atoi(av[1]);ifstream f("blinddecks.dat");for(U &v:nat)f>>v;int jd,t,ph;while(cin>>jd>>t>>ph){for(U&v:a)cin>>v;for(U&v:h)cin>>v;cout<<jd<<" "<<ph;for(auto z:h)cout<<" "<<z;int n0=solve();cout<<" "<<n0<<" "<<surv;for(int i=0;i<12;i++)cout<<" "<<nsC[i];cout<<endl;}}

