#include <bits/stdc++.h>
using namespace std;using W=uint64_t;const W Y21=(1u<<21)-1;int pc(W w){return __builtin_popcountll(w);}
int n=35,R[35][35];W adj[35],ok[35],P,M,Q,T,all=(1ull<<35)-1;
vector<W> yt;
void inity(){
 for(int k=0;k<1<<5;k++)if(pc(k)<=3)for(int l=0;l<1<<16;l++)if(pc(l)==pc(k)+2){
 W w=W(k)|(W(l)<<5);bool v=true;for(int i=0;i<21&&v;i++)if(pc(w&adj[i]&Y21)>2-((w>>i)&1))v=false;
 for(W z=w;z&&v;z&=z-1){int i=__builtin_ctzll(z);for(W p=z&(z-1);p;p&=p-1){int j=__builtin_ctzll(p);if(pc(adj[i]&adj[j]&Y21)>=2-(adj[i]>>j&1)){v=false;break;}}}
 if(v)yt.push_back(w);
 }
}
vector<W> ext;void go(W w,W v,int f,int g){
 if(!f&&!g && pc(w&P)<=3 && pc(w&Q)<=3 && pc(w)<=14){
  bool yes=true; for(int i=0;i<n&&yes;i++)if(pc(w&adj[i])>2-(w>>i&1))yes=false;
  if(yes)ext.push_back(w);
 }
 for(;v;v&=v-1){int j=__builtin_ctzll(v);W q=v&-v;
 go(w|q,v&~(q+q-1)&ok[j],f+!!(q&P)-!!(q&M),g+!!(q&Q)-!!(q&T));}
}
#include "ps35both.inc"
#include "pair35.inc"
#include "ranges35.inc"
#include "rootgac.inc"
#include "onion35.inc"
int main(int ac,char**av){long long idx=0,sum=0;int dep=ac>1?atoi(av[1]):0;bool dump=true;string s;
 while(cin>>s){assert(s.size()==n);P=M=Q=T=0;for(int i=0;i<n;i++){int z=s[i]-'0',f=z/3-1,g=z%3-1;W q=1ull<<i;if(f>0)P|=q;if(f<0)M|=q;if(g>0)Q|=q;if(g<0)T|=q;cin>>adj[i];}
 if(!idx)inity();++idx;
 W usable=0;for(int i=0;i<n;i++){ok[i]=0;if(pc(adj[i])<14)usable|=1ull<<i;
 for(int j=0;j<n;j++)if(i!=j){R[i][j]=2-(adj[i]>>j&1)-pc(adj[i]&adj[j]);if(R[i][j]>0)ok[i]|=1ull<<j;assert(R[i][j]>=0);}}
 ext.clear();for(W w:yt){if(w&~usable)continue;W v=usable&all&~Y21;bool yes=true;for(W z=w;z;z&=z-1){int i=__builtin_ctzll(z);if((w&~(1ull<<i))&~ok[i]){yes=false;break;}v&=ok[i];}
 if(yes)go(w,v,pc(w&P)-pc(w&M),pc(w&Q)-pc(w&T));}
 bool cpos=pscut(0)&&pscut(1);W deg=0,avail[35]={};for(W w:ext){deg|=w;for(W z=w;z;z&=z-1)avail[__builtin_ctzll(z)]|=w;}
 bool yes=cpos&&(deg==usable);for(int i=0;i<n&&yes;i++)if(ok[i]&~avail[i])yes=false;
 if(yes)yes=gac(0);if(yes)yes=step2();if(yes)yes=gac(0);if(yes)yes=!prove35(dep,false,idx);if(yes)yes=rowcover(120);sum+=yes;
 if(dump&&!yes){cout<<idx<<" 0 0\n";continue;} if(dump){cout<<idx<<" "<<yes<<" "<<ext.size();for(W w:ext)cout<<" "<<w;cout<<"\n";}
 else if(yes){cout<<s;for(int i=0;i<n;i++)cout<<" "<<adj[i];cout<<"\n";}
 if(idx%10000==0)cerr<<idx<<" "<<sum<<"\n";
 }cerr<<"TOTAL "<<idx<<" "<<sum<<"\n";}
