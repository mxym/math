#include <bits/stdc++.h>
using namespace std;using B=unsigned __int128;using U=unsigned;
B bit(int i){return B(1)<<i;}int pc(B w){return __builtin_popcountll((uint64_t)w)+__builtin_popcountll(w>>64);}int idx(B w){return (uint64_t)w?__builtin_ctzll((uint64_t)w):64+__builtin_ctzll(w>>64);}
int lab[84][2],orbit[168][16];vector<int>slots[8][8];U G[34][24];int arms[2][14],binlabel[2][7]={{1,2,4,7,5,6,3},{3,7,1,5,2,6,4}};
struct ticket{B lo[86]{},hi[86]{},p[2]{},n[2]{};int no;};vector<ticket>T;
set<tuple<B,B>> ass;set<int>freeTwin[128];
void arm(int h,int z,int tno){
 int v=1-z;int id[24][2]{};for(int k=0;k<14;k++)id[arms[z][k]][k/7]=binlabel[k/7][k%7];
 const auto&t=T[tno];int ids[24]{};
 for(auto&o:orbit){vector<int>cand[24];for(int i=0;i<24;i++){
   if(id[i][0]||id[i][1]){cand[i].push_back(id[i][0]?o[id[i][0]]-1:6+o[8+id[i][1]]);continue;}
   int a=0,b=0;for(int k=0;k<14;k++)if(G[h][i]>>arms[z][k]&1)(k<7?a:b)=o[(k/7*8)+binlabel[k/7][k%7]];
   if(!a&&!b)cand[i]={i==8+10*v?84:85};else if(a&&b)cand[i]=slots[a][b];else abort();
  }
  auto go=[&](auto&&go,int i,B used)->void{
   if(i==24){B gp=0,gn=0;for(int k=0;k<14;k++)(k<7?gp:gn)|=bit(ids[arms[v][k]]);
    for(int j=0;j<84;j++)if(!((gp|gn)>>j&1)){
     int a=pc(t.lo[j]&gp),b=pc(t.lo[j]&gn);if(a>1||b>1||a>pc(t.hi[j]&gn)||b>pc(t.hi[j]&gp))return;
    }
    for(int a:freeTwin[tno]){int b=a+1;if(pair<int,int>{int(gp>>a&1),int(gn>>a&1)}>pair<int,int>{int(gp>>b&1),int(gn>>b&1)}){
     B mask=bit(a)|bit(b);if((gp>>a^gp>>b)&1)gp^=mask;if((gn>>a^gn>>b)&1)gn^=mask;}}
    ass.insert({gp,gn});return;}
   auto&cs=cand[i];for(int x:cs)if(!(used>>x&1)){bool ok=true;for(int k=0;k<i;k++){int y=ids[k];int a=t.lo[x]>>y&1,b=t.hi[x]>>y&1,c=G[h][i]>>k&1;if(a>c||c>b){ok=false;break;}}
    if(ok){ids[i]=x;go(go,i+1,used|bit(x));}
    if(cs.size()==2&&freeTwin[tno].count(cs[0])&&!(used>>cs[0]&1)&&!(used>>cs[1]&1))break;
   }
  };go(go,0,0);
 }
}
int main(int ac,char**av){
 {ifstream in(av[1]);for(auto&r:lab){in>>r[0]>>r[1];}for(int i=14;i<84;i++)slots[lab[i][0]][lab[i][1]].push_back(i);}
 {ifstream in(av[2]);string s;while(in>>s){if(s!="CASE"){getline(in,s);continue;}ticket t;in>>t.no;
 for(int a=0;a<2;a++)for(int i=0,j;i<16;i++){in>>j;(i<8?t.p[a]:t.n[a])|=bit(j);}
 for(int i=0;i<84;i++){in>>s;if(s.size()!=84)abort();for(int j=0;j<84;j++){if(s[j]=='1')t.lo[i]|=bit(j);if(s[j]!='0')t.hi[i]|=bit(j);}}
 for(int i=14;i<84;i++)for(int j:{84,85}){t.hi[i]|=bit(j);t.hi[j]|=bit(i);}T.push_back(t);
 }if(T.size()!=128)abort();}
 {ifstream in(av[3]);for(int i=0,id;i<34;i++){in>>id;if(id!=i)abort();for(U&j:G[i])in>>j;}}
 {ifstream in(av[4]);for(auto&r:orbit)for(int&i:r)in>>i;}
 for(int z=0;z<2;z++){auto&f=arms[z];int j=10*z;int r[]={0,1,4+j,5+j,6+j,7+j,8+j,2,3,9+j,10+j,11+j,12+j,13+j};copy(r,r+14,f);}

 int num=0,k,cl; set<int>classes; ifstream sel(av[5]);
 while(sel>>k>>cl){int p[84],j;for(int&n:p)sel>>n;for(int i=0;i<17;i++){sel>>j;int x=find(p,p+84,j)-p,y=find(p,p+84,j+1)-p;assert(abs(x-y)==1);int a=min(x,y);freeTwin[k].insert(a);
  for(int v=0;v<84;v++)if(v!=a&&v!=a+1)assert(!((T[k].lo[v]>>a^T[k].lo[v]>>(a+1))&1)&&!((T[k].hi[v]>>a^T[k].hi[v]>>(a+1))&1));
  for(B z:{T[k].p[0],T[k].n[0],T[k].p[1],T[k].n[1]})assert(!((z>>a^z>>(a+1))&1));
 }if(!classes.insert(cl).second)continue;
 for(int h=0;h<34;h++)for(int z:{0,1}){ass.clear();arm(h,z,k);int key=h*1000000+z*10000;
  for(auto [p,n]:ass){cout<<k<<" "<<(uint64_t)p<<" "<<(uint64_t)(p>>64)<<" "<<(uint64_t)n<<" "<<(uint64_t)(n>>64)<<" "<<key<<"\n";num++;}}
 cerr<<"ticket "<<k<<" cls "<<cl<<" cumulative "<<num<<endl;
 }assert(classes.size()==16);cerr<<"complete charts 34 oriented 68 tickets "<<classes.size()<<" candidates "<<num<<endl;
}
